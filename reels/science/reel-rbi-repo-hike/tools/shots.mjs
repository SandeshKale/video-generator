// usage: bun tools/shots.mjs outdir t1 t2 ...  -> opaque preview PNGs (composited over base.mp4 frames when available)
import { chromium } from 'playwright'; import { pathToFileURL } from 'node:url'; import path from 'node:path'; import fs from 'node:fs';
const root = path.resolve(import.meta.dirname, '..'); const out = process.argv[2]; fs.mkdirSync(out,{recursive:true});
const ts = process.argv.slice(3).map(Number);
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('PAGEERR',e.message)); p.on('console',m=>{if(m.type()==='error')console.log('CONSOLE',m.text())});
await p.goto(pathToFileURL(path.join(root,'site/index.html')).href); await p.waitForFunction(()=>window.__ready===true,null,{timeout:30000});
for (const t of ts) { await p.evaluate(t=>window.__seek(t), t); await p.screenshot({path:`${out}/ov_${t.toFixed(2)}.png`, omitBackground:true}); }
await b.close();
