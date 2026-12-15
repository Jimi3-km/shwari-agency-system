// node brief.mjs   -> for every researched lead with lead.json: brief.json (ad) and email.json (draft). No model tokens.
import { readFileSync, writeFileSync, existsSync, readdirSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { parse } from '../tracker/csv.mjs';
const repo = resolve(fileURLToPath(new URL('.', import.meta.url)), '../..');
const OUT = resolve(process.env.OUTREACH_DIR || join(repo, 'outreach'));
const sender = existsSync(join(OUT, 'sender.json')) ? JSON.parse(readFileSync(join(OUT, 'sender.json'), 'utf8')) : {};
const short = t => { let s = t.replace(/\(.*?\)/g, '').split(/\s[|\-–—]\s|[|,:]/)[0].replace(/\b\d+\s?(ml|oz|g|fl)\b.*/i, '').trim(); const w = s.split(/\s+/); return w.slice(0, 5).join(' '); };
const money = (p, cc) => { const n = Math.round(parseFloat(p)); return { sym: cc === 'GB' ? '£' : '$', n, word: cc === 'GB' ? 'pounds' : 'dollars' }; };
const spokenDomain = d => d.replace(/^www\./, '').replace(/\./g, ' dot ');
const rows = parse(readFileSync(join(OUT, 'leads.csv'), 'utf8')).rows.filter(r => r.status === 'researched');
for (const r of rows) {
  const dir = join(OUT, r.slug); if (!existsSync(join(dir, 'lead.json'))) continue;
  const L = JSON.parse(readFileSync(join(dir, 'lead.json'), 'utf8')), cc = L.country || 'US';
  const seen = new Set(); const ps = L.services_with_prices.map(s => { const m = s.match(/^(.*) \$([\d.]+)$/); return m && parseFloat(m[2]) >= 5 && parseFloat(m[2]) <= 2000 && !/sticker|postcard|pr box|sheet|gift ?card|shipping|insurance|sample|tip\b|protection/i.test(m[1]) && { title: short(m[1].replace(/^[^A-Za-z0-9]+/, '')), price: money(m[2], cc) }; }).filter(p => p && p.title && !seen.has(p.title.toLowerCase()) && seen.add(p.title.toLowerCase())).slice(0, 3);
  if (ps.length < 2) { console.log(r.slug, 'skipped: not enough priced products'); continue; }
  const domain = L.website.replace(/^https?:\/\//, '');
  const photos = readdirSync(dir).filter(f => /^photo\d\.jpg$/.test(f));
  if (!existsSync(join(dir, 'brief.json'))) writeFileSync(join(dir, 'brief.json'), JSON.stringify({
    business: L.business, country: cc, accent: '#4B3BDB', hook: 'Meet ' + ps[0].title, points: ps.map(p => `${p.title} ${p.price.sym}${p.price.n}`),
    cta: 'Shop now', contact: domain, photos,
    vo: `Meet ${ps[0].title}. It is ${ps[0].price.n} ${ps[0].price.word}. Or try ${ps.slice(1).map(p => p.title + ' for ' + p.price.n + ' ' + p.price.word).join(', and ')}. Shop now at ${spokenDomain(domain)}.` }));
  const addr = cc === 'US' ? (sender.postal || '[POSTAL ADDRESS REQUIRED BEFORE SENDING]') : (sender.postal || '');
  const body = `Hi there,\n\nI came across ${L.business} and ${ps[0].title} (${ps[0].price.sym}${ps[0].price.n}) on your site. I made a 15-second motion ad for it, attached.\n\nWant four like it every month? You pay only after you approve your first full video. The videos are made to your liking: tell me the product, wording, voice or look you would change and I will adjust it before you pay.\n\nEvery package also includes Shwari (ai.tryavora.space): a free website page for your business, plus AI agents that do the work. They answer customers on Instagram, Messenger, web chat and WhatsApp (once Meta approves your account), take orders and bookings, and send invoices. You confirm every payment yourself.\n\n${sender.name || 'James Koikai'}, ${sender.agency || 'Shwari'}${sender.phone ? ', ' + sender.phone : ''}\n${addr ? addr + '\\n' : ''}Reply "no" and I will not email again.`;
  writeFileSync(join(dir, 'email.json'), JSON.stringify({ to: L.email, subject: `a 15-second motion ad for ${L.business}`, body }, null, 1));
  console.log(r.slug, 'brief+email ready', L.email);
}
