// Renders every page listed in manifest.json to PNG with Chrome (puppeteer-core from tools/leadgen).
// Usage: node render_suite.mjs   (set CHROME to a chrome.exe path if the default cache lookup fails)
import { createRequire } from 'node:module';
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import os from 'node:os';

const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(join(here, '../../../tools/leadgen/'));
const puppeteer = require('puppeteer-core');
const cacheDir = join(os.homedir(), '.cache/puppeteer/chrome');
const chrome = process.env.CHROME || (() => { const v = readdirSync(cacheDir).sort().pop(); return join(cacheDir, v, 'chrome-win64/chrome.exe'); })();
const manifest = JSON.parse(readFileSync(join(here, process.env.MANIFEST || 'manifest.json'), 'utf8'));

const browser = await puppeteer.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox', '--allow-file-access-from-files'] });
const page = await browser.newPage();
for (const m of manifest) {
  await page.setViewport({ width: m.w, height: m.h, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(join(here, m.html)).href, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  if (m.transparent) await page.evaluate(() => { document.documentElement.style.background = 'transparent'; });
  const out = resolve(here, m.out);
  mkdirSync(dirname(out), { recursive: true });
  const jpg = out.endsWith('.jpg');
  writeFileSync(out, await page.screenshot(jpg ? { type: 'jpeg', quality: 92, clip: { x: 0, y: 0, width: m.w, height: m.h } } : { type: 'png', omitBackground: m.transparent, clip: { x: 0, y: 0, width: m.w, height: m.h } }));
}
console.log('rendered', manifest.length);
await browser.close();
