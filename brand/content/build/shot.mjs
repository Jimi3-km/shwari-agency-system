// Screenshot of the live Shwari booking page on a phone viewport, for the "A free website" post.
import { createRequire } from 'node:module';
import { readdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import os from 'node:os';
const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(join(here, '../../../tools/leadgen/'));
const puppeteer = require('puppeteer-core');
const cacheDir = join(os.homedir(), '.cache/puppeteer/chrome');
const chrome = process.env.CHROME || (() => { const v = readdirSync(cacheDir).sort().pop(); return join(cacheDir, v, 'chrome-win64/chrome.exe'); })();
const b = await puppeteer.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] });
const p = await b.newPage();
await p.setViewport({ width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
await p.goto('https://ai.tryavora.space/b/shwari', { waitUntil: 'networkidle2', timeout: 60000 });
await new Promise(r => setTimeout(r, 2500));
await p.screenshot({ path: join(here, 'html/phone-shwari.png') });
await b.close();
console.log('ok');
