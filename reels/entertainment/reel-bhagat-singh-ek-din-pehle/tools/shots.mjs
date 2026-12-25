// usage: bun tools/shots.mjs <outdir> <port> t1 t2 ...   (screenshots over a local http server of site/, scale 0.5)
import { chromium } from 'playwright'; import fs from 'node:fs';
const out = process.argv[2], port = process.argv[3]; fs.mkdirSync(out, { recursive: true }); const ts = process.argv.slice(4).map(Number);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: .5 });
p.on('pageerror', e => console.log('PAGEERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
await p.goto(`http://127.0.0.1:${port}/index.html`);
await p.waitForFunction('window.__ready===true', null, { timeout: 90000 });
for (const t of ts) { await p.evaluate(t => window.__seek(t), t); await p.screenshot({ path: `${out}/t${t.toFixed(2).padStart(6, '0')}.png` }); }
console.log('miss', JSON.stringify(await p.evaluate(() => window.__miss)));
await b.close();
