// stills of the page at given times: bun tools/shots.mjs out_dir t1 t2 ...
import { chromium } from 'playwright'; import path from 'path'; import fs from 'fs';
const dir = process.argv[2]; fs.mkdirSync(dir, { recursive: true });
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on('pageerror', e => console.log('PAGEERR', e.message));
await p.goto('file://' + path.resolve('site/index.html')); await p.waitForFunction(() => window.__ready === true, null, { timeout: 60000 });
console.log('miss', JSON.stringify(await p.evaluate(() => window.__ws.slice(0, 20))));
for (const t of process.argv.slice(3)) { await p.evaluate(t => window.__seek(+t), t); await p.screenshot({ path: `${dir}/t${String(t).padStart(5, '0')}.png` }); }
await b.close();
