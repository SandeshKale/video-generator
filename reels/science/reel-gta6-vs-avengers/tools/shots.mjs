// usage: bun tools/shots.mjs <outdir> t1 t2 ...  (overlay over a mid-grey/clip-ish backdrop for checking)
import { chromium } from 'playwright';
import { pathToFileURL } from 'node:url';
import path from 'node:path';
const [out, ...ts] = process.argv.slice(2);
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(path.resolve('site/index.html')).href);
await p.waitForFunction(() => window.__ready === true);
await p.evaluate(() => document.body.classList.add('preview'));
for (const t of ts) { await p.evaluate(x => window.__seek(x), +t); await p.screenshot({ path: `${out}/o_${(+t).toFixed(2)}.png` }); }
console.log(await p.evaluate(() => window.__miss.join(',')));
await b.close();
