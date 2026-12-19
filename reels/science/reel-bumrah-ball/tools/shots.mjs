// usage: bun tools/shots.mjs outdir t1 t2 ...   (stills of the page at given times; prints page errors)
import { chromium } from 'playwright'; import path from 'node:path'; import fs from 'node:fs';
const [out, ...ts] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on('pageerror', e => console.log('PAGEERROR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
await p.goto('file://' + path.resolve('site/index.html')); await p.waitForFunction(() => window.__ready === true, null, { timeout: 30000 });
for (const t of ts) { await p.evaluate(t => window.__seek(t), +t); await p.screenshot({ path: `${out}/t${(+t).toFixed(2).padStart(6, '0')}.png` }); }
console.log('shots', JSON.stringify(await p.evaluate(() => window.__shots().map(x => +x.toFixed(2)))));
await b.close();
