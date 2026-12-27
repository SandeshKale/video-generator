// usage: bun stills.mjs <siteDir> t1,t2,...  -> <project>/stills/t.png (for review only)
import { chromium } from 'playwright';
import path from 'node:path'; import fs from 'node:fs';
import { serveDir } from '../../scripts/static-server.mjs';
const site = path.resolve(process.argv[2]), out = path.join(site, '..', 'stills'); fs.mkdirSync(out, { recursive: true });
const srv = await serveDir(site);
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on('pageerror', e => console.log('PAGEERR', e.message));
await p.goto(srv.url + '/'); await p.waitForFunction(() => window.__ready === true, null, { timeout: 30000 });
for (const t of process.argv[3].split(',')) { await p.evaluate(x => window.__seek(+x), t); await p.screenshot({ path: `${out}/${t}.png` }); }
await b.close(); await srv.close();
process.exit(0);
