// usage: node tools/shots.mjs t1,t2,... [prefix] -> qa/shots/<prefix>_<t>.png via local http (video needs Range-less static ok)
import { chromium } from 'playwright'; import path from 'node:path'; import fs from 'node:fs'; import http from 'node:http';
const R = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'); const ts = process.argv[2].split(',').map(Number); const pre = process.argv[3] || 's';
const mime = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2', '.webm': 'video/webm' };
const srv = http.createServer((q, r) => { const f = path.join(R, 'site', q.url === '/' ? 'index.html' : decodeURIComponent(q.url.split('?')[0])); try { const d = fs.readFileSync(f); const rg = q.headers.range; if (rg) { const m = /bytes=(\d*)-(\d*)/.exec(rg); const s = +m[1], e = m[2] ? +m[2] : d.length - 1; r.writeHead(206, { 'content-type': mime[path.extname(f)], 'content-range': `bytes ${s}-${e}/${d.length}`, 'accept-ranges': 'bytes', 'content-length': e - s + 1 }); r.end(d.subarray(s, e + 1)); } else { r.writeHead(200, { 'content-type': mime[path.extname(f)] || 'application/octet-stream', 'accept-ranges': 'bytes' }); r.end(d); } } catch { r.writeHead(404); r.end(); } }).listen(0);
fs.mkdirSync(R + '/qa/shots', { recursive: true });
const b = await chromium.launch({ args: ['--no-sandbox'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto(`http://127.0.0.1:${srv.address().port}/`); await p.waitForFunction('window.__ready===true', null, { timeout: 90000 });
for (const t of ts) { await p.evaluate(t => window.__seek(t), t); await p.waitForTimeout(40); await p.screenshot({ path: `${R}/qa/shots/${pre}_${String(t).replace('.', '_')}.png` }); }
console.log('errors:', errs.slice(0, 8)); await b.close(); srv.close();
