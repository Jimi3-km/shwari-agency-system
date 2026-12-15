// Renders the platform's Open Graph image (1200x630) from the brand fonts and logo SVGs.
// Usage: node platform_assets.mjs <output-dir>
import { createRequire } from 'node:module';
import { readdirSync, readFileSync, mkdirSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import os from 'node:os';

const here = dirname(fileURLToPath(import.meta.url));
const out = resolve(process.argv[2] || '.');
mkdirSync(out, { recursive: true });
const require = createRequire(join(here, '../../../tools/leadgen/'));
const puppeteer = require('puppeteer-core');
const cacheDir = join(os.homedir(), '.cache/puppeteer/chrome');
const chrome = process.env.CHROME || (() => { const v = readdirSync(cacheDir).sort().pop(); return join(cacheDir, v, 'chrome-win64/chrome.exe'); })();

const font = (w) => `data:font/woff;base64,${readFileSync(join(here, '../fonts', `space-grotesk-latin-${w}-normal.woff`)).toString('base64')}`;
const logo = readFileSync(join(here, '../logo/primary-horizontal-reverse.svg'), 'utf8');
const sym = readFileSync(join(here, '../logo/symbol-color.svg'), 'utf8');

const html = `<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:SG;font-weight:500;src:url(${font(500)})}
@font-face{font-family:SG;font-weight:700;src:url(${font(700)})}
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;background:#14151F;color:#F6F5F1;font-family:SG,Arial,sans-serif;position:relative;overflow:hidden}
.glow{position:absolute;inset:0;background:radial-gradient(55% 80% at 88% 0%,#4B3BDBcc,transparent 70%),radial-gradient(40% 60% at 0% 100%,#4B3BDB55,transparent 70%)}
.s{position:absolute;right:-90px;top:70px;width:560px;height:560px;opacity:.09}
.logo{position:absolute;left:72px;top:64px;width:300px}.logo svg{width:300px;height:auto;display:block}
h1{position:absolute;left:72px;top:250px;width:1056px;font-weight:700;font-size:80px;line-height:1.02;letter-spacing:-.03em}
h1 em{font-style:normal;color:#C8F169}
p{position:absolute;left:72px;bottom:64px;font-weight:500;font-size:30px;color:#A9ACC4}
</style><div class="glow"></div>
<svg class="s" viewBox="0 0 100 100"><path d="M63 31 A13 13 0 1 0 50 44 A13 13 0 1 1 42.5 67.65" fill="none" stroke="#F6F5F1" stroke-width="8.5" stroke-linecap="round"/></svg>
<div class="logo">${logo}</div>
<h1>Your customers message.<br><em>Shwari answers.</em></h1>
<p>ai.tryavora.space</p>`;

const b = await puppeteer.launch({ executablePath: chrome, headless: true, args: ['--no-sandbox'] });
const p = await b.newPage();
await p.setViewport({ width: 1200, height: 630, deviceScaleFactor: 1 });
await p.setContent(html, { waitUntil: 'load' });
await p.evaluate(() => document.fonts.ready);
await p.screenshot({ path: join(out, 'og-image.png'), type: 'png' });
await b.close();
console.log('og-image.png');
