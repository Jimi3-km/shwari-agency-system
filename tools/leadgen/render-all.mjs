// node render-all.mjs   -> renders ad.mp4 for each lead folder that has brief.json and no ad.mp4 (about 3 minutes each, one at a time)
import { readdirSync, existsSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
const repo = resolve(fileURLToPath(new URL('.', import.meta.url)), '../..');
const OUT = resolve(process.env.OUTREACH_DIR || join(repo, 'outreach'));
const maker = process.env.MAKE_AD || join(repo, 'tools/client-ads/make-ad.mjs');
for (const d of readdirSync(OUT)) {
  const dir = join(OUT, d);
  if (!existsSync(join(dir, 'brief.json')) || existsSync(join(dir, 'ad.mp4')) || d.startsWith('_')) continue;
  console.log('rendering', d);
  try { execFileSync('node', [maker, dir], { stdio: 'inherit' }); console.log('done', d); } catch (e) { console.log('FAILED', d, e.message.slice(0, 80)); }
}
