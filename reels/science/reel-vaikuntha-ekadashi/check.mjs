// Layout lint for the Vaikuntha reel page.  usage: bun check.mjs [step=0.25]
// Samples the page every `step` s and reports, for every visible text leaf / slip under #ov, #sv and #cap:
//   SAFE-X / SAFE-Y  outside x 150-918 or y 140-1536 (decor inside #sv lamps excepted),
//   CAPBAND          intersects the caption plate (y 1338-1480) or the credit line (y 1280-1310) while not being them,
//   OVERLAP          two text leaves overlapping by > 15 % of the smaller box (parent/child pairs ignored),
//   OVERFLOW         text wider than its own box,
// and an occupancy line (share of 90 px safe-area cells holding a foreground element) at every 0.5 s.
import { chromium } from 'playwright'; import { pathToFileURL } from 'url'; import path from 'path';
const R = path.dirname(new URL(import.meta.url).pathname); const step = Number(process.argv[2] || 0.25);
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox', '--force-color-profile=srgb'] });
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); const errs = [];
p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() !== 'log') errs.push(m.text()); });
await p.goto(pathToFileURL(R + '/site/index.html').href); await p.waitForFunction(() => window.__ready === true, null, { timeout: 90000 });
const dur = await p.evaluate(() => window.__reelDurationSec); const found = new Map(); const occ = [];
const probe = () => {
  const vis = e => { for (let n = e; n && n.id !== 'stage'; n = n.parentElement) { const s = getComputedStyle(n); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < 0.08) return false; } return true; };
  const cap = document.getElementById('cap'), cred = document.getElementById('cred'); const out = []; const leaves = [];
  const roots = ['ov', 'sv', 'cap', 'cred'].map(i => document.getElementById(i));
  for (const r of roots) for (const e of r.querySelectorAll('*')) {
    if (!vis(e)) continue; let rc = e.getBoundingClientRect(); if (rc.width < 3 || rc.height < 3) continue;
    const own = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (own) { const rg = document.createRange(); const tn = [...e.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()); rg.setStartBefore(tn[0]); rg.setEndAfter(tn[tn.length - 1]); const r2 = rg.getBoundingClientRect(); if (r2.width > 2) rc = r2; }   // glyph extents, not the box const isSlip = e.classList && (e.classList.contains('slip') || e.classList.contains('chip') || e.classList.contains('card'));
    const isSlip = e.classList && (e.classList.contains('slip') || e.classList.contains('chip') || e.classList.contains('card'));
    if (!own && !isSlip) continue;
    const inCap = !!e.closest('#cap'), inCred = !!e.closest('#cred'); const inSv = !!e.closest('#sv');
    leaves.push({ e, rc, own, inCap, inCred, inSv, name: (e.id ? '#' + e.id : '') + '.' + (e.className && e.className.baseVal === undefined ? String(e.className).split(' ')[0] : '') + ' "' + (e.textContent || '').trim().slice(0, 28) + '"' });
  }
  for (const L of leaves) {
    const { rc, own, inCap, inCred, inSv, name } = L; if (!own) continue;
    if (!inCap && !inCred && (rc.left < 148 || rc.right > 920)) out.push(['SAFE-X', name, Math.round(rc.left) + '..' + Math.round(rc.right)]);
    if (!inCap && !inCred && (rc.top < 138 || rc.bottom > 1538)) out.push(['SAFE-Y', name, Math.round(rc.top) + '..' + Math.round(rc.bottom)]);
    if (!inCap && !inCred && rc.bottom > 1336 && rc.top < 1482) out.push(['CAPBAND', name, Math.round(rc.top) + '..' + Math.round(rc.bottom)]);
    if (!inCap && !inCred && rc.bottom > 1282 && rc.top < 1312) out.push(['CREDBAND', name, Math.round(rc.top) + '..' + Math.round(rc.bottom)]);
    if (L.e.scrollWidth > L.e.clientWidth + 3 && getComputedStyle(L.e).overflow !== 'visible') out.push(['OVERFLOW', name, L.e.scrollWidth + '>' + L.e.clientWidth]);
  }
  const T = leaves.filter(l => l.own && !l.inCap && !l.inCred);
  for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) {
    const a = T[i], c = T[j]; if (a.e.contains(c.e) || c.e.contains(a.e)) continue;
    const x = Math.max(0, Math.min(a.rc.right, c.rc.right) - Math.max(a.rc.left, c.rc.left)), y = Math.max(0, Math.min(a.rc.bottom, c.rc.bottom) - Math.max(a.rc.top, c.rc.top));
    const ar = Math.min(a.rc.width * a.rc.height, c.rc.width * c.rc.height); if (ar > 0 && x * y / ar > 0.15 && !a.e.closest('[data-ov]') && !c.e.closest('[data-ov]')) out.push(['OVERLAP', a.name + '  x  ' + c.name, Math.round(100 * x * y / ar) + '%']);
  }
  const cells = new Set(); for (const L of leaves) { if (L.inCap || L.inCred) continue; const r = L.rc; for (let cx = Math.floor((Math.max(150, r.left) - 150) / 90); cx <= Math.floor((Math.min(918, r.right) - 150) / 90); cx++) for (let cy = Math.floor((Math.max(150, r.top) - 150) / 90); cy <= Math.floor((Math.min(1270, r.bottom) - 150) / 90); cy++) cells.add(cx + ',' + cy); }
  return { out, occ: cells.size / (9 * 12) };
};
for (let t = 0; t <= dur - 0.01; t += step) {
  await p.evaluate(t => window.__seek(t), t); const r = await p.evaluate(probe);
  for (const [k, n, d] of r.out) { const key = k + '|' + n; const f = found.get(key) || { k, n, d, t0: t, t1: t, c: 0 }; f.t1 = t; f.c++; f.d = d; found.set(key, f); }
  if (Math.abs(t * 2 - Math.round(t * 2)) < 1e-6) occ.push([t, r.occ]);
}
const list = [...found.values()]; for (const f of list) console.log(f.k.padEnd(9), f.t0.toFixed(2) + '-' + f.t1.toFixed(2), f.n, f.d);
const low = occ.filter(o => o[1] < 0.3); console.log('findings:', list.length, '| occupancy<30% at:', low.map(o => o[0] + 's(' + Math.round(o[1] * 100) + '%)').join(' ') || 'none', '| mean occupancy', Math.round(100 * occ.reduce((s, o) => s + o[1], 0) / occ.length) + '%');
console.log('page errors:', [...new Set(errs)].slice(0, 8)); await b.close();
