// usage: bun tools/shots.mjs t1,t2,... [outprefix]
import { chromium } from '/home/user/video-generator/node_modules/playwright/index.mjs';
import { pathToFileURL } from 'node:url'; import path from 'node:path';
const R = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const ts = (process.argv[2] || '0').split(',').map(Number), pre = process.argv[3] || 'qa/s';
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on('pageerror', e => console.log('PAGEERR', e.message)); p.on('console', m => { if (m.type() == 'error') console.log('CONSOLE', m.text()) });
await p.goto(pathToFileURL(R + '/site/index.html').href); await p.waitForFunction('window.__ready===true', null, { timeout: 20000 });
for (const t of ts) { await p.evaluate(t => window.__seek(t), t); await p.screenshot({ path: `${R}/${pre}_${String(t).replace('.', '_')}.png` }); }
await b.close();
