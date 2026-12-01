// screenshots of the page at given times (default: 3 per shot) + layout lint (safe zone x 150-918, y 140-1536; text-vs-text overlaps; every visible text node dumped for the string audit)
import { chromium } from 'playwright'; import fs from 'node:fs'; import { dirname, join } from 'node:path'; import { fileURLToPath } from 'node:url';
const D = dirname(fileURLToPath(import.meta.url)), R = join(D, '..'), OUT = process.argv[2] || '/tmp/art/rvd'; fs.mkdirSync(OUT, { recursive: true });
const shots = JSON.parse(fs.readFileSync(join(R, 'audio/shots.json'))); const only = process.argv[3] ? process.argv[3].split(',').map(Number) : null;
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('PAGEERROR', e.message));
await p.goto('file://' + join(R, 'site/index.html')); await p.waitForFunction(() => window.__ready === true, null, { timeout: 30000 });
const texts = {}, issues = [];
for (const s of shots) { if (only && !only.includes(s.i)) continue;
  for (const f of [0.12, 0.5, 0.92]) { const t = Math.min(59.99, s.start + s.dur * f); const tt = Math.round(t * 30) / 30;
    await p.evaluate(t => window.__seek(t), tt); await p.waitForTimeout(40);
    const info = await p.evaluate(() => { const sh = [...document.querySelectorAll('.shot')].find(e => e.style.display === 'block'); const out = [];
      sh.querySelectorAll('.t, .tag').forEach(e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); let op = 1, n = e; while (n && n !== document.body) { op *= parseFloat(getComputedStyle(n).opacity); n = n.parentElement; }
        if (op < .5 || r.width === 0) return; const rg = document.createRange(); rg.selectNodeContents(e); const rr = rg.getBoundingClientRect(); out.push({ txt: e.textContent.trim(), x0: rr.left, x1: rr.right, y0: rr.top, y1: rr.bottom, tag: e.className.includes('tag') }); }); return out; });
    for (const e of info) { (texts[s.i] ||= new Set()).add(e.txt); if (e.tag) continue; if (e.x0 < 148 || e.x1 > 920 || e.y0 < 140 || e.y1 > 1536) issues.push(`s${s.i} t=${tt.toFixed(2)} SAFE "${e.txt.slice(0, 24)}" x ${e.x0 | 0}-${e.x1 | 0} y ${e.y0 | 0}-${e.y1 | 0}`); }
    for (let a = 0; a < info.length; a++) for (let c = a + 1; c < info.length; c++) { const A = info[a], B = info[c]; if (A.tag || B.tag) continue; const ox = Math.min(A.x1, B.x1) - Math.max(A.x0, B.x0), oy = Math.min(A.y1, B.y1) - Math.max(A.y0, B.y0); if (ox > 6 && oy > 6) issues.push(`s${s.i} t=${tt.toFixed(2)} OVERLAP "${A.txt.slice(0, 18)}" x "${B.txt.slice(0, 18)}" (${ox | 0}x${oy | 0})`); }
    await p.screenshot({ path: `${OUT}/s${String(s.i).padStart(2, '0')}_${Math.round(f * 100)}.png` }); } }
fs.writeFileSync(join(OUT, 'texts.json'), JSON.stringify(Object.fromEntries(Object.entries(texts).map(([k, v]) => [k, [...v]])), null, 1));
console.log(issues.length ? issues.join('\n') : 'layout lint: 0 issues'); await b.close();
