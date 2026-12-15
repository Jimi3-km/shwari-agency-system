// node enrich.mjs candidates.csv   (columns: domain,name,industry,city,country)
// Visits each business's own public website with Chrome (Puppeteer): published email, store products and prices,
// ad-pixel signals, social links. Writes outreach/<slug>/lead.json and product photos, and a row in leads.csv.
// Uses no model tokens. Polite: obeys robots.txt "Disallow: /", one site at a time, 1.5 s pauses, identifies itself.
import puppeteer from 'puppeteer-core';
import { readFileSync, writeFileSync, mkdirSync, existsSync, readdirSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { homedir } from 'node:os';
import { fileURLToPath } from 'node:url';
import { parse, stringify } from '../tracker/csv.mjs';

const repo = resolve(fileURLToPath(new URL('.', import.meta.url)), '../..');
const OUT = resolve(process.env.OUTREACH_DIR || join(repo, 'outreach'));
const cacheDir = join(homedir(), '.cache/puppeteer/chrome');
const chrome = process.env.CHROME || (() => { const v = readdirSync(cacheDir).sort().pop(); return join(cacheDir, v, 'chrome-win64/chrome.exe'); })();
const UA = 'Mozilla/5.0 (compatible; ShwariLeadResearch/1.0; one visit per site)';
const slugify = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60);
const BAD = /(sentry|wixpress|example\.|domain\.com|yourdomain|shopify|@2x|\.png|\.jpe?g|\.webp|\.gif|\.svg|noreply|no-reply|donotreply|privacy@|abuse@)/i;
const PRI = ['marketing', 'partnership', 'press', 'hello', 'hi@', 'info', 'contact', 'team', 'sales', 'support', 'help', 'care'];
const emailsIn = t => [...new Set((t.match(/[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}/gi) || []).map(e => e.toLowerCase()).filter(e => !BAD.test(e)))];
const rank = e => { const i = PRI.findIndex(p => e.startsWith(p) || e.includes(p)); return i < 0 ? 50 : i; };
const sleep = ms => new Promise(r => setTimeout(r, ms));

const input = parse(readFileSync(process.argv[2], 'utf8')).rows.filter(r => r.domain);
const LEADS = join(OUT, 'leads.csv'); mkdirSync(OUT, { recursive: true });
const { head, rows } = existsSync(LEADS) ? parse(readFileSync(LEADS, 'utf8')) : { head: 'business,slug,website,category,city,country,ad_source,ad_seen,ad_date,contact_name,email,email_source,score,status,sent_date,followups,notes'.split(','), rows: [] };
const browser = await puppeteer.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] });
const report = [];
for (const c of input) {
  const domain = c.domain.replace(/^https?:\/\//, '').replace(/\/.*$/, ''), slug = slugify(domain.replace(/\.[a-z.]+$/, '')), base = 'https://' + domain;
  if (rows.some(r => r.slug === slug || (r.website || '').includes(domain))) { report.push([domain, 'already in leads']); continue; }
  const page = await browser.newPage(); await page.setUserAgent(UA); page.setDefaultNavigationTimeout(25000);
  try {
    const robots = await fetch(base + '/robots.txt', { headers: { 'user-agent': UA }, signal: AbortSignal.timeout(8000) }).then(r => r.ok ? r.text() : '').catch(() => '');
    if (/user-agent:\s*\*[\s\S]*?disallow:\s*\/\s*$/im.test(robots.split(/\n\s*\n/).find(b => /user-agent:\s*\*/i.test(b)) || '')) { report.push([domain, 'robots.txt disallows']); continue; }
    await page.goto(base, { waitUntil: 'domcontentloaded' }); await sleep(2500);
    const home = await page.evaluate(() => ({
      title: document.title, site: document.querySelector('meta[property="og:site_name"]')?.content || '', desc: document.querySelector('meta[name="description"]')?.content || '',
      text: document.body.innerText.slice(0, 5000), html: document.documentElement.innerHTML.length < 900000 ? document.documentElement.innerHTML : '',
      fbq: typeof window.fbq === 'function', ttq: !!window.ttq, shopify: !!window.Shopify,
      gads: [...document.scripts].some(s => /googleadservices|["']AW-\d+/.test((s.src || '') + (s.textContent || '').slice(0, 20000))),
      links: [...document.querySelectorAll('a[href]')].map(a => a.href),
      mailto: [...document.querySelectorAll('a[href^="mailto:"]')].map(a => a.href.slice(7).split('?')[0]),
    }));
    let found = new Map(); const add = (list, src) => list.map(e => e.toLowerCase()).filter(e => e.includes('@') && !BAD.test(e)).forEach(e => found.has(e) || found.set(e, src));
    add(home.mailto, base); add(emailsIn(home.text), base);
    const sub = [...new Set(home.links.filter(l => l.startsWith(base) && /contact|about|faq|help/i.test(l)))].slice(0, 3);
    for (const u of sub) { try { await sleep(1500); await page.goto(u, { waitUntil: 'domcontentloaded' }); await sleep(1200); const t = await page.evaluate(() => ({ m: [...document.querySelectorAll('a[href^="mailto:"]')].map(a => a.href.slice(7).split('?')[0]), t: document.body.innerText.slice(0, 6000) })); add(t.m, u); add(emailsIn(t.t), u); } catch {} }
    const mine = [...found.entries()].filter(([e]) => e.endsWith('@' + domain.replace(/^www\./, '')) || /@(gmail|outlook|yahoo|icloud)\./.test(e)).sort((a, b) => rank(a[0]) - rank(b[0]));
    let products = [];
    if (home.shopify) { try { await page.goto(base, { waitUntil: 'domcontentloaded' }); products = await page.evaluate(async () => { const j = await fetch('/products.json?limit=12').then(r => r.json()); return j.products.map(p => ({ title: p.title, price: p.variants?.[0]?.price, image: p.images?.[0]?.src, handle: p.handle })).filter(p => p.title && p.price && p.image); }); } catch {} }
    const pixel = home.fbq || home.ttq || home.gads, priced = products.length >= 3;
    const social = ['instagram.com', 'tiktok.com'].map(d => home.links.find(l => l.includes(d))).filter(Boolean);
    const score = [pixel, priced, mine.length > 0, social.length > 0, products.length >= 6, !!home.desc].filter(Boolean).length;
    const ok = pixel && priced && mine.length > 0;
    const name = (c.name || home.site || home.title).split('|')[0].trim(), dir = join(OUT, slug);
    const rec = { business: name, slug, website: base, category: c.industry || '', city: c.city || '', country: c.country || '',
      ad: { platform: 'site signals', date: '', offer: '', asks_to: '' }, services_with_prices: products.slice(0, 4).map(p => `${p.title} $${p.price}`),
      hours: '', contact_handle: social[0] || '', email: mine[0]?.[0] || '', email_source: mine[0]?.[1] || '', brand_colour: '',
      observation: `Online store (${products.length} products read). Ad signals on site: ${[home.fbq && 'Meta Pixel', home.ttq && 'TikTok Pixel', home.gads && 'Google Ads tag'].filter(Boolean).join(', ') || 'none'}. This shows tracking is installed, not that an ad is live.`,
      description: home.desc, photo_urls: products.slice(0, 3).map(p => p.image) };
    if (ok) { mkdirSync(dir, { recursive: true }); writeFileSync(join(dir, 'lead.json'), JSON.stringify(rec, null, 2));
      for (const [i, u] of rec.photo_urls.entries()) { try { const b = Buffer.from(await (await fetch(u.split('?')[0] + '?width=1080', { signal: AbortSignal.timeout(15000) })).arrayBuffer()); writeFileSync(join(dir, `photo${i + 1}.jpg`), b); } catch {} } }
    rows.push({ business: name, slug, website: base, category: c.industry || '', city: c.city || '', country: c.country || '', ad_source: 'site pixel', ad_seen: pixel ? 'tracking installed' : '', score, email: rec.email, email_source: rec.email_source, status: ok ? 'researched' : (!rec.email ? 'no_email' : 'skipped'), followups: 0, notes: `products ${products.length}; pixel ${pixel}` });
    report.push([domain, ok ? `OK ${rec.email} (${products.length} products, score ${score})` : `skip: email ${!!rec.email}, pixel ${pixel}, products ${products.length}`]);
  } catch (e) { report.push([domain, 'error ' + e.message.slice(0, 60)]); }
  finally { await page.close(); await sleep(1500); }
}
await browser.close();
writeFileSync(LEADS, stringify(head, rows));
console.log(report.map(r => r.join('  ')).join('\n'));
