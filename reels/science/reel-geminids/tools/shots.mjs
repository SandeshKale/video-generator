// usage: bun tools/shots.mjs outdir t1 t2 ... [--ev]   (serves site/ over http, screenshots at the given times)
import { chromium } from 'playwright'; import path from 'node:path'; import fs from 'node:fs';
import { serveDir } from '../../../../scripts/static-server.mjs';
const R = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'); const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
const srv = await serveDir(path.join(R, 'site'));
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); const errs = [];
p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'warning' || m.type() === 'error') errs.push(m.text()); });
await p.goto(srv.url + '/index.html'); await p.waitForFunction(() => window.__ready === true, null, { timeout: 60000 });
for (const t of process.argv.slice(3).filter(x => x !== '--ev')) { await p.evaluate(t => window.__seek(+t), t); await p.screenshot({ path: `${out}/t${(+t).toFixed(2).padStart(6, '0')}.png` }); }
if (process.argv.includes('--ev')) fs.writeFileSync(path.join(R, 'audio/events.json'), JSON.stringify(await p.evaluate(() => window.EV)));
console.log('errors:', errs.slice(0, 10)); await b.close(); await srv.close();
