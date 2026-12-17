// eyes-on frames: bun tools/shots.mjs <outdir> t1 t2 ...
import { chromium } from 'playwright'; import { pathToFileURL } from 'node:url';
const R = new URL('..', import.meta.url).pathname; const [out, ...rest] = process.argv.slice(2); const ts = rest.map(Number);
const br = await chromium.launch({ executablePath: process.env.CHROME || '/opt/pw-browsers/chromium', args: ['--no-sandbox'] }); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
pg.on('pageerror', e => console.log('PAGEERR', e.message)); pg.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
await pg.goto(pathToFileURL(R + 'site/index.html').href + (process.env.QS || '')); await pg.waitForFunction(() => window.__ready === true, null, { timeout: 60000 });
for (const t of ts) { await pg.evaluate(t => window.__seek(t), t); await pg.screenshot({ path: `${out}/f_${t.toFixed(2)}.png` }); }
await br.close();
