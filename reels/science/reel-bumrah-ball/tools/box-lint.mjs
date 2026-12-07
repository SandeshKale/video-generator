// overlay lint for the canvas page: every drawn label/number/tag/card registers its box in window.__boxes.
// checks: safe zone (x 150-918, y 140-1536) for all text and label cards, caption box vs everything else, partial overlaps between labels.
// photo cards (pcard/card7) may run past x 918 (picture only), but no text may. usage: bun tools/box-lint.mjs [step=0.25]
import { chromium } from 'playwright'; import path from 'node:path';
const step = +(process.argv[2] || .25); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + path.resolve('site/index.html')); await p.waitForFunction(() => window.__ready === true);
const dur = await p.evaluate(() => window.__reelDurationSec); const F = [];
const PIC = new Set(['pcard', 'card7', 'strip', 'pitchTop', 'eye', 'dial', 'fixture', 'gun', 'tl']);
const inside = (a, b) => a.x >= b.x - 2 && a.y >= b.y - 2 && a.x + a.w <= b.x + b.w + 2 && a.y + a.h <= b.y + b.h + 2;
const ov = (a, b) => Math.max(0, Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x)) * Math.max(0, Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y));
for (let t = 0; t < dur; t += step) {
  const B = await p.evaluate(t => { window.__seek(t); return window.__boxes; }, t);
  for (const a of B) {
    if (a.kind === 'caption') continue;
    if (!PIC.has(a.k) && (a.x < 148 || a.x + a.w > 920 || a.y < 140 || a.y + a.h > 1536)) F.push([t.toFixed(2), 'SAFE', a.k, a.x, a.y, a.w, a.h]);
  }
  const caps = B.filter(x => x.kind === 'caption');
  for (const c of caps) for (const a of B) if (a.kind !== 'caption' && ov(a, c) > 0) F.push([t.toFixed(2), 'CAPTION', a.k, a.y + a.h, c.y]);
  const L = B.filter(x => x.kind !== 'caption');
  for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) {
    const a = L[i], c = L[j]; if (!ov(a, c) || inside(a, c) || inside(c, a)) continue;
    if (PIC.has(a.k) || PIC.has(c.k)) continue;      // labels drawn on a picture card are meant to sit on it
    if (ov(a, c) < 60) continue; F.push([t.toFixed(2), 'OVERLAP', a.k, c.k, ov(a, c)]);
  }
}
const seen = new Map(); for (const f of F) { const k = f.slice(1, 4).join('|'); if (!seen.has(k)) seen.set(k, [f[0], f[0], f]); else seen.get(k)[1] = f[0]; }
for (const [k, [t0, t1, f]] of seen) console.log(`${t0}-${t1}s`, ...f.slice(1));
console.log('findings:', F.length, 'unique:', seen.size); await b.close();
