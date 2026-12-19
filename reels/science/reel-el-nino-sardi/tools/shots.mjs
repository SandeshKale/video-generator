// usage: node tools/shots.mjs t1,t2,... [outprefix]  -> qa/shots/<prefix>_<t>.png (1080x1920) via file://
import { chromium } from 'playwright'; import path from 'node:path'; import fs from 'node:fs'; import { pathToFileURL } from 'node:url';
const R = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'); const ts = process.argv[2].split(',').map(Number); const pre = process.argv[3] || 's';
fs.mkdirSync(R + '/qa/shots', { recursive: true });
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto(pathToFileURL(R + '/site/index.html').href); await p.waitForFunction('window.__ready===true', null, { timeout: 60000 });
for (const t of ts) { await p.evaluate(t => window.__seek(t), t); await p.waitForTimeout(60); await p.screenshot({ path: `${R}/qa/shots/${pre}_${String(t).replace('.', '_')}.png` }); }
console.log('errors:', errs.slice(0, 6)); await b.close();
