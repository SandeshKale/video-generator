// eyes-on frames: bun tools/shots.mjs <outdir> t1 t2 ...
import { chromium } from 'playwright'; import { serveDir } from '../../../../scripts/static-server.mjs';
const R = new URL('..', import.meta.url).pathname; const [out, ...rest] = process.argv.slice(2); const ts = rest.map(Number);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
pg.on('pageerror', e => console.log('PAGEERR', e.message)); pg.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
const srv = await serveDir(R + 'site'); const base = srv.url || ('http://127.0.0.1:' + (srv.port || srv.server?.address().port) + '/'); await pg.goto(base + '/index.html'); await pg.waitForFunction(() => window.__ready === true, null, { timeout: 60000 });
for (const t of ts) { await pg.evaluate(t => window.__seek(t), t); await pg.screenshot({ path: `${out}/f_${t.toFixed(2)}.png` }); }
await br.close(); (srv.close || srv.server?.close)?.call(srv.server ? srv.server : srv); process.exit(0);
