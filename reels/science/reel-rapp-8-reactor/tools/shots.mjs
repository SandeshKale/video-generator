// usage: bun tools/shots.mjs <outdir> t1 t2 ...   (screenshots of site/index.html at given times, scale 0.5)
import { chromium } from 'playwright'; import path from 'node:path'; import fs from 'node:fs';
const out = process.argv[2]; fs.mkdirSync(out, { recursive: true }); const ts = process.argv.slice(3).map(Number);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: .5 });
p.on('pageerror', e => console.log('PAGEERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
await p.goto('file://' + path.resolve(path.dirname(new URL(import.meta.url).pathname), '../site/index.html'));
await p.waitForFunction('window.__ready===true', null, { timeout: 60000 });
for (const t of ts) { await p.evaluate(t => window.__seek(t), t); await p.screenshot({ path: `${out}/t${t.toFixed(2).padStart(6, '0')}.png` }); }
await b.close();
