// Renders the logo SVGs to PNG with Chrome (via tools/leadgen's puppeteer-core).
// Usage: node render.mjs   (set CHROME to a chrome.exe path if the default cache lookup fails)
import { createRequire } from 'node:module';
import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import os from 'node:os';

const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(join(here, '../../tools/leadgen/'));
const puppeteer = require('puppeteer-core');
const cacheDir = join(os.homedir(), '.cache/puppeteer/chrome');
const chrome = process.env.CHROME || (() => { const v = readdirSync(cacheDir).sort().pop(); return join(cacheDir, v, 'chrome-win64/chrome.exe'); })();

const jobs = [
  ['shwari-agents-logo.svg', 1760, 448, '#F6F5F1'],
  ['shwari-agents-logo-dark.svg', 1760, 448, null],
  ['shwari-agents-logo-mono.svg', 1760, 448, '#F6F5F1'],
  ['shwari-mark.svg', 1024, 1024, '#F6F5F1'],
  ['shwari-mark-dark.svg', 1024, 1024, null],
];
const browser = await puppeteer.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] });
const page = await browser.newPage();
for (const [file, w, h, bg] of jobs) {
  const svg = readFileSync(join(here, file), 'utf8');
  await page.setViewport({ width: w, height: h });
  await page.setContent(`<html><body style="margin:0;background:${bg || 'transparent'}">${svg.replace('<svg ', `<svg width="${w}" height="${h}" `)}</body></html>`);
  const png = await page.screenshot({ type: 'png', omitBackground: !bg });
  writeFileSync(join(here, file.replace('.svg', '.png')), png);
  console.log('wrote', file.replace('.svg', '.png'));
}
await browser.close();
