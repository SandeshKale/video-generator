// Devanagari gate + safe-zone audit: at 0.1 s steps collect every visible overlay/caption text with its box; writes qa/onscreen-text.txt and prints safe-zone breaches.
import { createRequire } from 'module'; import { pathToFileURL } from 'url'; import path from 'path'; import fs from 'fs';
const { chromium } = createRequire(import.meta.url)(process.env.PW || 'playwright');
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(path.resolve('site/index.html')).href); await p.waitForFunction(() => window.__ready === true);
const seen = new Map(); const bad = []; const dur = await p.evaluate(() => window.__reelDurationSec);
for (let t = 0; t < dur; t += 0.1) {
  const r = await p.evaluate(async t => { await window.__seek(t); const out = [];
    document.querySelectorAll('#ov > *, #cap, #cred, .ph.box').forEach(e => { const cs = getComputedStyle(e); if (cs.display === 'none' || +cs.opacity < .5 || !e.innerText.trim()) return; const bb = e.getBoundingClientRect(); out.push([e.id === 'cap' ? 'CAP' : 'OV', e.innerText.replace(/\s+/g, ' ').trim(), Math.round(bb.left), Math.round(bb.top), Math.round(bb.right), Math.round(bb.bottom)]); });
    return out; }, t);
  for (const [k, s, l, tp, rt, bt] of r) { if (!seen.has(k + '|' + s)) seen.set(k + '|' + s, t.toFixed(1)); if (l < 148 || rt > 920 || tp < 145 || (k === 'OV' && bt > 1275) || (k === 'CAP' && bt > 1500)) bad.push(`${t.toFixed(1)} ${k} [${l},${tp},${rt},${bt}] ${s.slice(0, 40)}`); }
}
fs.mkdirSync('qa', { recursive: true }); fs.writeFileSync('qa/onscreen-text.txt', [...seen].map(([k, t]) => `${t}s\t${k}`).join('\n') + '\n');
console.log('strings', seen.size, 'breaches', bad.length); { const m = new Map(); bad.forEach(x => { const q = x.split(' ').slice(1).join(' ').replace(/\[[^\]]*\]\s*/, ''); const e = m.get(q) || { n: 0, f: x.split(' ')[0], l: 0, box: '' }; e.n++; e.l = x.split(' ')[0]; if (!e.box) e.box = (x.match(/\[[^\]]*\]/) || [''])[0]; m.set(q, e); }); [...m].forEach(([q, e]) => console.log(e.n + 'x', e.f + '..' + e.l + 's', e.box, q)); } await b.close();
