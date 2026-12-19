// usage: bun tools/shots2.mjs outdir t1 t2 ...  (screenshots the page at given times; prints page errors)
function require_path(){ return process.env.PW || 'playwright'; }
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)(require_path()); import { pathToFileURL } from 'url'; import path from 'path'; import fs from 'fs';
const [out, ...ts] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on('pageerror', e => console.log('PAGEERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
await p.goto(pathToFileURL(path.resolve('site/index.html')).href); await p.waitForFunction(() => window.__ready === true, null, { timeout: 30000 });
for (const t of ts) { await p.evaluate(t => window.__seek(+t), t); await p.screenshot({ path: `${out}/t${(+t).toFixed(2).padStart(6, '0')}.png` }); }
await b.close();
