// dump window.EV + scene boundaries (BND/TRK) from the page -> audio/events.json
import { chromium } from 'playwright'; import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
const root = path.resolve(import.meta.dirname, '../site'); const mime = { '.html': 'text/html', '.js': 'text/javascript', '.woff2': 'font/woff2', '.jpg': 'image/jpeg', '.webm': 'video/webm', '.css': 'text/css' };
const srv = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/^\/$/, '/index.html')); if (!fs.existsSync(p)) { r.writeHead(404); return r.end() } r.writeHead(200, { 'content-type': mime[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r) }).listen(0);
const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto('http://127.0.0.1:' + srv.address().port + '/index.html'); await pg.waitForFunction('window.__ready===true', null, { timeout: 100000 });
const d = await pg.evaluate(() => ({ EV: window.EV, BND: window.BND, TRK: window.TRK }));
fs.writeFileSync(path.resolve(import.meta.dirname, '../audio/events.json'), JSON.stringify(d)); console.log('events', d.EV.length, 'bnd', d.BND.length); await b.close(); srv.close();
