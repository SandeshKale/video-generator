// usage: bun tools/shots.mjs <outdir> t1 t2 ...   (screenshots of site/index.html at given times, 0.5 scale)
import { chromium } from 'playwright'; import { pathToFileURL } from 'url'; import path from 'path'; import fs from 'fs';
const R = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'); const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox', '--force-color-profile=srgb'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() !== 'log') errs.push(m.text()); });
await p.goto(pathToFileURL(R + '/site/index.html').href); await p.waitForFunction(() => window.__ready === true, null, { timeout: 60000 });
for (const t of process.argv.slice(3).map(Number)) { await p.evaluate(t => window.__seek(t), t); await p.screenshot({ path: `${out}/t${t.toFixed(2).padStart(6, '0')}.png` }); }
console.log('errors:', [...new Set(errs)].slice(0, 10)); await b.close();
