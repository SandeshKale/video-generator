// dumps every cue(i, word-time) the page asks for -> site/keys.json (used by make_bnd.py to place cuts near the words the overlays hang on)
import { chromium } from 'playwright'; import { pathToFileURL } from 'node:url'; import fs from 'node:fs';
const R = new URL('..', import.meta.url).pathname;
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
pg.on('pageerror', e => console.log('PAGEERR', e.message));
await pg.goto(pathToFileURL(R + 'site/index.html').href); await pg.waitForFunction(() => window.__ready === true, null, { timeout: 60000 });
for (let t = 0; t <= 60; t += 0.5) await pg.evaluate(t => window.__seek(t), t);
const all = await pg.evaluate(() => window.__cueAll); const m = {};
all.forEach(([i, w]) => { (m[i] = m[i] || new Set()).add(w); });
const out = {}; Object.keys(m).forEach(i => out[i] = [...m[i]].sort((a, b) => a - b));
fs.writeFileSync(R + 'site/keys.json', JSON.stringify(out)); console.log(JSON.stringify(out));
await br.close();
