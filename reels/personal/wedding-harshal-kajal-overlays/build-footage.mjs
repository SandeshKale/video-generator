// FOOTAGE EDITION of the overlay system (generated from build.mjs pieces): text pages + cartouche plates for use OVER the supplied clips.
// Wedding invitation text-placement overlays: Harshal + Kajal  (v2 "Royal Paper-Cut Arch").
// usage (from this folder):  bun build.mjs
// Writes scenes.html, overlays/*.png (full), layers/<name>/*.png (text, deco, glow, back, frame, toran, petals-back,
// lights, petals-front), sprites/*.png, qa/verify.json.  Transparent 1080x1920 PNGs; every visible pixel inside x 150-918 / y 140-1536.
// All wording is in SC below; qa/verify.json compares each scene's rendered text with brief-text.json (the family's wording, verbatim).
//
// Visual language (mined from the repo's strongest reels): reel-dev-deepawali's stacked paper sheets at real depth with baked soft
// shadows and warm backlight bleed; reel-vaikuntha-ekadashi's diya on a scalloped gold rule; reel-sone-ki-lanka's metal-reading gold
// (multi-stop foil with hard specular bands) plus a grain pass; reel-surya-tilak's marigold garlands and diya light.
import { chromium } from 'playwright';
import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';

const HERE = path.dirname(new URL(import.meta.url).pathname);
const W = 1080, H = 1920;
const KEEP_SEP = true;            // keep the family's "—" / ";" separators as small gold marks

function rng(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }

// ---------- shared defs ----------
const DEFS = `<defs>
<linearGradient id="foil" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6e4208"/><stop offset=".13" stop-color="#c9962f"/><stop offset=".27" stop-color="#fff4be"/><stop offset=".37" stop-color="#e3b445"/><stop offset=".5" stop-color="#8c5b12"/><stop offset=".62" stop-color="#d6a53a"/><stop offset=".74" stop-color="#fff0b0"/><stop offset=".86" stop-color="#c28a28"/><stop offset="1" stop-color="#6b3f08"/></linearGradient>
<linearGradient id="foilV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6c8"/><stop offset=".3" stop-color="#e8b73e"/><stop offset=".6" stop-color="#a8741a"/><stop offset=".82" stop-color="#e9c25a"/><stop offset="1" stop-color="#7a4d0c"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0b0"/><stop offset=".45" stop-color="#e8b73e"/><stop offset="1" stop-color="#9a6a14"/></linearGradient>
<linearGradient id="ivory" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fdf4de"/><stop offset=".55" stop-color="#f1deb4"/><stop offset="1" stop-color="#dcc08a"/></linearGradient>
<radialGradient id="silk" cx=".5" cy=".36" r=".9"><stop offset="0" stop-color="#8f2236"/><stop offset=".5" stop-color="#641226"/><stop offset="1" stop-color="#34070f"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".72"><stop offset=".55" stop-color="#1a0005" stop-opacity="0"/><stop offset="1" stop-color="#1a0005" stop-opacity=".55"/></radialGradient>
<linearGradient id="topLight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".22"/><stop offset=".35" stop-color="#ffd9a0" stop-opacity="0"/><stop offset=".8" stop-color="#ffb347" stop-opacity="0"/><stop offset="1" stop-color="#ffb347" stop-opacity=".22"/></linearGradient>
<radialGradient id="mari" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#ffd25a"/><stop offset=".55" stop-color="#f59a14"/><stop offset="1" stop-color="#c25a05"/></radialGradient>
<radialGradient id="mari2" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#ffb347"/><stop offset=".6" stop-color="#e8710c"/><stop offset="1" stop-color="#a8420a"/></radialGradient>
<linearGradient id="leaf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6bb25a"/><stop offset="1" stop-color="#1d5a2c"/></linearGradient>
<linearGradient id="petalG" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#d9640c"/><stop offset=".6" stop-color="#ffaa1f"/><stop offset="1" stop-color="#ffd877"/></linearGradient>
<linearGradient id="petalR" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#b3213f"/><stop offset="1" stop-color="#f37b94"/></linearGradient>
<linearGradient id="lotus" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#d4456b"/><stop offset=".7" stop-color="#f7a1b6"/><stop offset="1" stop-color="#fff0f3"/></linearGradient>
<radialGradient id="flame" cx=".5" cy=".7" r=".6"><stop offset="0" stop-color="#fffbe0"/><stop offset=".5" stop-color="#ffc83a"/><stop offset="1" stop-color="#ef6a0c"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#ffd36b" stop-opacity=".75"/><stop offset=".5" stop-color="#ffa931" stop-opacity=".25"/><stop offset="1" stop-color="#ff9a2a" stop-opacity="0"/></radialGradient>
<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffcf70" stop-opacity=".55"/><stop offset=".55" stop-color="#ff9f3a" stop-opacity=".2"/><stop offset="1" stop-color="#ff8a1f" stop-opacity="0"/></radialGradient>
<linearGradient id="clay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6c256"/><stop offset="1" stop-color="#a8581a"/></linearGradient>
<pattern id="brocade" width="44" height="52" patternUnits="userSpaceOnUse"><path d="M22,3 L40,26 L22,49 L4,26Z" fill="none" stroke="#f3cf7c" stroke-opacity=".11" stroke-width="1.3"/><path d="M22,13 L32,26 L22,39 L12,26Z" fill="none" stroke="#f3cf7c" stroke-opacity=".08" stroke-width="1"/><circle cx="22" cy="26" r="2.4" fill="#f3cf7c" fill-opacity=".14"/><circle cx="0" cy="0" r="2" fill="#f3cf7c" fill-opacity=".1"/><circle cx="44" cy="0" r="2" fill="#f3cf7c" fill-opacity=".1"/><circle cx="0" cy="52" r="2" fill="#f3cf7c" fill-opacity=".1"/><circle cx="44" cy="52" r="2" fill="#f3cf7c" fill-opacity=".1"/></pattern>
<pattern id="jaali" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M15,2 L28,15 L15,28 L2,15Z" fill="none" stroke="#9a6a14" stroke-opacity=".28" stroke-width="1"/><circle cx="15" cy="15" r="2" fill="#9a6a14" fill-opacity=".22"/></pattern>
<filter id="sheet" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="7" stdDeviation="5" flood-color="#14000a" flood-opacity=".6"/></filter>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="blurF" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="2.6"/></filter>
<filter id="dropS" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="4" stdDeviation="2.6" flood-color="#14000a" flood-opacity=".55"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 1  0 0 0 0 .93  0 0 0 0 .8  0 0 0 .9 -.34"/></filter>
</defs>`;

const PETAL = 'M0,0 C13,-10 15,-36 0,-52 C-15,-36 -13,-10 0,0Z';
const LEAF = 'M0,0 C15,-8 17,-36 0,-56 C-17,-36 -15,-8 0,0Z';
const f1 = n => n.toFixed(1);

function petal(x, y, rot, s, fill = 'url(#petalG)', op = 1, blur = false) {
  return `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${rot.toFixed(0)}) scale(${s.toFixed(2)})" opacity="${op}"${blur ? ' filter="url(#blurF)"' : ''}><path d="${PETAL}" fill="${fill}"/><path d="M0,-4 C1,-20 1,-34 0,-46" stroke="#fff3c9" stroke-opacity=".55" stroke-width="1.6" fill="none"/><path d="M-8,-30 C-4,-24 -3,-14 0,-8" stroke="#7a2a05" stroke-opacity=".25" stroke-width="1.2" fill="none"/></g>`;
}
function marigold(x, y, r, fill = 'url(#mari)') {
  let s = `<g transform="translate(${f1(x)} ${f1(y)})">`;
  for (let i = 0; i < 12; i++) s += `<ellipse cx="0" cy="${-r * .66}" rx="${r * .27}" ry="${r * .44}" fill="${fill}" transform="rotate(${i * 30})"/>`;
  for (let i = 0; i < 8; i++) s += `<ellipse cx="0" cy="${-r * .4}" rx="${r * .24}" ry="${r * .34}" fill="url(#mari2)" transform="rotate(${i * 45 + 22})" opacity=".9"/>`;
  s += `<circle r="${r * .3}" fill="#b24a08"/><circle r="${r * .16}" fill="#ffe08a"/></g>`;
  return s;
}
function leaf(x, y, rot, s) {
  return `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${rot}) scale(${s})"><path d="${LEAF}" fill="url(#leaf)" stroke="#133d1d" stroke-width="1.4"/><path d="M0,-4 L0,-48" stroke="#c9e8b3" stroke-opacity=".7" stroke-width="1.6"/></g>`;
}
function bell(x, y, s = 1) {
  return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-9,0 Q-11,-16 0,-18 Q11,-16 9,0 Z" fill="url(#foilV)" stroke="#5a3606" stroke-width="1.2"/><circle cx="0" cy="3" r="3.4" fill="#ffe9a0" stroke="#5a3606" stroke-width="1"/></g>`;
}
// toran: marigold garland swag + hanging mango leaves + bells; sits y 150..~375, x 176..892
function toran() {
  const P0 = [176, 152], P1 = [534, 288], P2 = [892, 152];
  const B = t => [(1 - t) ** 2 * P0[0] + 2 * (1 - t) * t * P1[0] + t * t * P2[0], (1 - t) ** 2 * P0[1] + 2 * (1 - t) * t * P1[1] + t * t * P2[1]];
  let s = `<path d="M${P0} Q${P1} ${P2}" fill="none" stroke="url(#foilV)" stroke-width="5" stroke-linecap="round"/>`;
  s += `<path d="M${P0[0]},${P0[1] - 10} Q${P1[0]},${P1[1] - 12} ${P2[0]},${P2[1] - 10}" fill="none" stroke="url(#foilV)" stroke-width="3.4" stroke-dasharray="1 8" stroke-linecap="round"/>`;
  const n = 46;
  for (let i = 0; i <= n; i++) { const [x, y] = B(i / n); s += marigold(x, y + 3, 12.5, i % 2 ? 'url(#mari)' : 'url(#mari2)'); }
  for (let k = 1; k <= 9; k++) {
    const t = k / 10, [x, y] = B(t), len = 58 + 46 * Math.sin(Math.PI * t);
    s += `<line x1="${x}" y1="${y + 12}" x2="${x}" y2="${y + len}" stroke="url(#foilV)" stroke-width="3"/>`;
    for (let j = 0; j < 3; j++) s += marigold(x, y + 26 + j * 21, 8.5, (j + k) % 2 ? 'url(#mari)' : 'url(#mari2)');
    const ey = y + len;
    s += leaf(x - 9, ey + 4, -26, .62) + leaf(x + 9, ey + 4, 26, .62) + leaf(x, ey + 8, 0, .72) + bell(x, ey + 14, .8);
  }
  return s;
}
function lotus(cx, cy, s = 1, fill = 'url(#lotus)', stroke = '#8a2b46') {
  let g = `<g transform="translate(${cx} ${cy}) scale(${s})">`;
  const row = (n, spread, len, op) => { for (let i = 0; i < n; i++) { const a = -spread / 2 + (spread / (n - 1)) * i; g += `<g transform="rotate(${a})"><path d="M0,0 C18,-12 20,-42 0,-${len} C-20,-42 -18,-12 0,0Z" fill="${fill}" stroke="${stroke}" stroke-width="1.5" opacity="${op}"/></g>`; } };
  row(5, 150, 44, .95); row(3, 80, 56, 1);
  g += `<ellipse cx="0" cy="3" rx="22" ry="5" fill="url(#foilV)"/></g>`;
  return g;
}
function diya(cx, cy, s = 1, glow = true) {
  let g = `<g transform="translate(${cx} ${cy}) scale(${s})">`;
  if (glow) g += `<circle cx="0" cy="-34" r="86" fill="url(#glow)"/>`;
  g += `<path d="M-44,-4 Q-42,32 0,36 Q42,32 44,-4 Q0,10 -44,-4Z" fill="url(#clay)" stroke="#6e3a10" stroke-width="2"/>`;
  g += `<ellipse cx="0" cy="-4" rx="44" ry="8" fill="#7a3a0c" stroke="url(#foilV)" stroke-width="3"/>`;
  g += `<path d="M-30,10 Q0,22 30,10" stroke="#fff0b0" stroke-opacity=".7" stroke-width="2.4" fill="none"/>`;
  g += `<path d="M0,-8 C-15,-30 -7,-50 0,-70 C7,-50 15,-30 0,-8Z" fill="url(#flame)"/><path d="M0,-12 C-6,-26 -3,-38 0,-48 C3,-38 6,-26 0,-12Z" fill="#fffbe6" opacity=".9"/></g>`;
  return g;
}
function rings(cx, cy, s = 1) {
  const a = [-26, 0], b = [26, 0], r = 46;
  let g = `<g transform="translate(${cx} ${cy}) scale(${s})" fill="none">`;
  g += `<circle cx="${a[0]}" cy="0" r="${r}" stroke="#4a2a04" stroke-opacity=".7" stroke-width="14"/><circle cx="${b[0]}" cy="0" r="${r}" stroke="#4a2a04" stroke-opacity=".7" stroke-width="14"/>`;
  g += `<circle cx="${a[0]}" cy="0" r="${r}" stroke="url(#foil)" stroke-width="10"/><circle cx="${b[0]}" cy="0" r="${r}" stroke="url(#foil)" stroke-width="10"/>`;
  g += `<g><clipPath id="rc"><rect x="-80" y="-4" width="160" height="70"/></clipPath><circle cx="${a[0]}" cy="0" r="${r}" stroke="url(#foil)" stroke-width="10" clip-path="url(#rc)"/></g>`;
  g += `<circle cx="${a[0]}" cy="0" r="${r - 5}" stroke="#fff3c4" stroke-opacity=".55" stroke-width="1.6"/><circle cx="${b[0]}" cy="0" r="${r - 5}" stroke="#fff3c4" stroke-opacity=".55" stroke-width="1.6"/>`;
  g += `<path d="M0,-66 l11,12 l-11,14 l-11,-14Z" fill="#fff6d8" stroke="#9a6a14" stroke-width="2"/></g>`;
  return g;
}
function medallion(cx, cy, kind) {
  let g = `<circle cx="${cx}" cy="${cy}" r="70" fill="#2a060d" opacity=".35" transform="translate(0 6)" filter="url(#soft)"/>`;
  g += `<circle cx="${cx}" cy="${cy}" r="68" fill="url(#silk)" stroke="url(#foil)" stroke-width="8"/><circle cx="${cx}" cy="${cy}" r="57" fill="none" stroke="#fbefd5" stroke-opacity=".75" stroke-width="1.8"/>`;
  g += `<circle cx="${cx}" cy="${cy}" r="50" fill="none" stroke="url(#foil)" stroke-width="2" stroke-dasharray="1.5 5.5" stroke-linecap="round"/>`;
  if (kind === 'lotus') g += lotus(cx, cy + 22, .72);
  else if (kind === 'lotus2') g += lotus(cx, cy + 22, .72, 'url(#petalG)', '#8a4306');
  else if (kind === 'diya') g += diya(cx, cy + 22, .56, false);
  else if (kind === 'rings') g += rings(cx, cy + 4, .62);
  else if (kind === 'bloom') g += marigold(cx, cy, 38);
  return g;
}
// cusped (ogee) arch sheet: rounded base, straight sides up to y+ah, S-curves meeting in a point at (cx, y-14)
function archPath(x, y, w, h, ah) {
  const cx = x + w / 2;
  return `M${x},${y + h - 26} Q${x},${y + h} ${x + 26},${y + h} H${x + w - 26} Q${x + w},${y + h} ${x + w},${y + h - 26} V${y + ah} C${x + w},${y + ah - 96} ${cx + 176},${y + 76} ${cx + 34},${y + 14} Q${cx + 10},${y + 3} ${cx},${y - 14} Q${cx - 10},${y + 3} ${cx - 34},${y + 14} C${cx - 176},${y + 76} ${x},${y + ah - 96} ${x},${y + ah} Z`;
}
// filigree scroll for a corner (draws into a ~90x90 cell; mirrored with sx/sy)
function filigree(x, y, sx, sy) {
  let g = `<g transform="translate(${x} ${y}) scale(${sx} ${sy})" fill="none" stroke="url(#foil)" stroke-linecap="round">`;
  const arm = `<path d="M10,6 C30,2 50,2 64,10 C78,18 78,38 64,42 C52,44 46,34 54,28" stroke-width="2.6"/><path d="M26,5 C30,-6 44,-6 46,4 C40,7 32,8 26,5Z" fill="url(#foil)" stroke-width="0"/><circle cx="54" cy="28" r="2.4" fill="url(#foil)" stroke-width="0"/>`;
  g += arm + `<g transform="scale(-1 1) rotate(90)" transform-origin="0 0">${arm}</g>`;
  g += `<path d="M2,2 L12,12" stroke-width="2"/><path d="M0,-8 L9,2 L0,12 L-9,2Z" transform="translate(9 9) scale(.9)" fill="url(#foil)" stroke="#5a3706" stroke-width="1"/><circle cx="9" cy="9" r="2.2" fill="#fff3c4" stroke-width="0"/></g>`;
  return g;
}
// geometry: ivory outer sheet (SX..), maroon sheet (PX..) inset 18 px
const SX = 170, SW = 728, PX = 188, PW = 692, AH = 150;
function ivorySheet(y, h) {
  const d = archPath(SX, y - 22, SW, h + 44, AH + 12);
  let g = `<g filter="url(#sheet)"><path d="${d}" fill="url(#ivory)"/></g>`;
  g += `<path d="${d}" fill="url(#jaali)"/><path d="${d}" fill="none" stroke="#a87a22" stroke-width="2.2"/>`;
  g += `<path d="${archPath(SX + 8, y - 14, SW - 16, h + 28, AH + 8)}" fill="none" stroke="#b98a2c" stroke-opacity=".7" stroke-width="1.2" stroke-dasharray="1 5" stroke-linecap="round"/>`;
  return g;
}
function frame(s) {
  const y = s.py, h = s.ph, cx = PX + PW / 2, id = `plq-${s.id}`;
  const d = archPath(PX, y, PW, h, AH);
  let g = `<defs><clipPath id="${id}"><path d="${d}"/></clipPath></defs>`;
  g += `<g filter="url(#sheet)"><path d="${d}" fill="url(#silk)"/></g>`;
  g += `<g clip-path="url(#${id})">`;
  g += `<rect x="${PX}" y="${y - 20}" width="${PW}" height="${h + 40}" fill="url(#brocade)"/>`;
  g += `<rect x="${PX}" y="${y - 20}" width="${PW}" height="${h + 40}" fill="url(#vig)"/>`;
  g += `<rect x="${PX}" y="${y - 20}" width="${PW}" height="${h + 40}" fill="url(#topLight)"/>`;
  g += `<ellipse cx="${cx}" cy="${y + h * .46}" rx="${PW * .46}" ry="${h * .36}" fill="url(#halo)" opacity=".16"/>`;
  g += `<rect x="${PX}" y="${y - 20}" width="${PW}" height="${h + 40}" filter="url(#grain)" opacity=".5"/>`;
  g += `</g>`;
  g += `<path d="${d}" fill="none" stroke="url(#foil)" stroke-width="8"/>`;
  g += `<path d="${archPath(PX + 13, y + 13, PW - 26, h - 26, AH)}" fill="none" stroke="#fbefd5" stroke-opacity=".7" stroke-width="1.6"/>`;
  g += `<path d="${archPath(PX + 24, y + 24, PW - 48, h - 48, AH)}" fill="none" stroke="url(#foil)" stroke-width="3.2" stroke-dasharray="1 8.5" stroke-linecap="round"/>`;
  const L = PX + 40, R = PX + PW - 40, T = y + AH + 8, Bt = y + h - 40;
  g += filigree(L, T, 1, 1) + filigree(R, T, -1, 1) + filigree(L, Bt, 1, -1) + filigree(R, Bt, -1, -1);
  const fy = y + h - 58;
  g += `<path d="M${cx - 172},${fy} H${cx - 44}" stroke="url(#foil)" stroke-width="2.2"/><path d="M${cx + 44},${fy} H${cx + 172}" stroke="url(#foil)" stroke-width="2.2"/>`;
  g += `<circle cx="${cx - 184}" cy="${fy}" r="3.2" fill="url(#foil)"/><circle cx="${cx + 184}" cy="${fy}" r="3.2" fill="url(#foil)"/>`;
  g += lotus(cx, fy + 10, .5, 'url(#foilV)', '#5a3706');
  g += medallion(cx, y, s.med === 'diya2' ? 'diya' : s.med);
  return g;
}
function halo(s) {
  const cx = 534, cy = s.py + s.ph / 2;
  return `<ellipse cx="${cx}" cy="${cy}" rx="372" ry="${s.ph / 2 + 150}" fill="url(#halo)" opacity=".5"/>`;
}
// bottom band: scalloped foil rule, diyas with glow, marigold chain.  y 1430..1523
function lightsBand() {
  let g = `<path d="M170,1438 H898" stroke="url(#foilV)" stroke-width="3"/>`;
  for (let x = 170; x <= 874; x += 24) g += `<path d="M${x},1438 q12,16 24,0" fill="none" stroke="url(#foilV)" stroke-width="2.4"/>`;
  [224, 379, 534, 689, 844].forEach(x => { g += diya(x, 1484, .48, true); });
  for (let x = 182; x <= 886; x += 22) g += marigold(x, 1516, 7.5, x % 44 ? 'url(#mari)' : 'url(#mari2)');
  return g;
}
// petals in depth tiers: far (small, crisp, dim) and near (large, blurred = out of focus)
function petalsTier(seed, n, boxes, smin, smax, op, blur) {
  const r = rng(seed); let g = '';
  for (let i = 0; i < n; i++) {
    const b = boxes[Math.floor(r() * boxes.length)];
    g += petal(b[0] + r() * b[2], b[1] + r() * b[3], r() * 360, smin + r() * (smax - smin), r() < .22 ? 'url(#petalR)' : 'url(#petalG)', op, blur);
  }
  return g;
}

// ---------- scenes (wording lives here; the family's text is checked against brief-text.json) ----------
const SEP = '<div class="sep">—</div>';
const TALL = { py: 450, ph: 940 };
const SC = [
  { id: 's01', slug: 'ganesh-invocation', py: 640, ph: 560, med: 'lotus', seed: 11,
    html: `<div class="fit gold r" data-max="80" data-min="56">॥ श्री गणेशाय नमः ॥</div>` },
  { id: 's02', slug: 'deities', py: 560, ph: 780, med: 'diya', seed: 12,
    html: `<div class="fit gold y" data-max="54" data-min="42">॥ श्री खंडोबा प्रसन्न ॥</div><div class="rule"></div><div class="fit gold y" data-max="54" data-min="42">॥ श्री तुळजाभवानी प्रसन्न ॥</div><div class="rule"></div><div class="fit gold y" data-max="54" data-min="42">॥ श्री येमाई प्रसन्न ॥</div>` },
  { id: 's03', slug: 'couplet', py: 500, ph: 860, med: 'lotus', seed: 13,
    html: `<div class="fit gold t" data-max="60" data-min="42">प्रथम पूजा गणरायाची ।</div><div class="fit gold t" data-max="60" data-min="42">अर्धांगिनी पार्वती शंकराची ॥</div><div class="rule"></div><div class="fit cream t" data-max="56" data-min="42">यावे विवाह सोहळ्याला</div><div class="fit cream t" data-max="56" data-min="42">विनंती जाधवर परिवाराची</div>` },
  { id: 's04', slug: 'groom', ...TALL, med: 'bloom', seed: 14,
    html: `<div class="fit gold r hon" data-max="50" data-min="44">चि.</div><div class="fit gold r" data-max="112" data-min="76">हर्षल</div><div class="fit cream m q" data-max="44" data-min="36">(M.B.A., B.Tech.)</div>${SEP}<div class="cream m p">सौ. सुरेखा व श्री. हनुमंत<br>ज्ञानदेव जाधवर,</div><div class="cream m p">रा. चुंब ता. बार्शी,<br>जि. सोलापूर</div><div class="gold y rel">यांचे सुपुत्र</div>` },
  { id: 's05', slug: 'bride', ...TALL, med: 'lotus', seed: 15,
    html: `<div class="fit gold r hon" data-max="50" data-min="44">चि. सौ. कां.</div><div class="fit gold r" data-max="112" data-min="76">काजल</div><div class="fit cream m q" data-max="44" data-min="36">(B.E.)</div>${SEP}<div class="cream m p">सौ. रंजना व श्री. राजेंद्र<br>मधुकर भडांगे,</div><div class="cream m p">रा. संगमनेर,<br>जि. अहिल्यानगर</div><div class="gold y rel">यांची सुकन्या</div>` },
  { id: 's06', slug: 'muhurat', ...TALL, med: 'rings', seed: 16,
    html: `<div class="fit gold y" data-max="62" data-min="46">॥ यांचा शुभविवाह ॥</div><div class="cream m p">मिती माघ कृष्ण ८ शके १९४८,</div><div class="fit gold y" data-max="60" data-min="44">रविवार दि. २८/०२/२०२७</div><div class="fit cream m p2" data-max="50" data-min="40">रोजी दुपारी १२ वा. ११ मि.</div><div class="cream m p">या शुभमुहूर्तावर</div>` },
  { id: 's07', slug: 'shubh-mangal-savdhan', py: 640, ph: 620, med: 'rings', seed: 17, burst: true,
    html: `<div class="fit gold r" data-max="104" data-min="68">शुभ मंगल</div><div class="fit gold r" data-max="112" data-min="68">सावधान</div>` },
  { id: 's08', slug: 'pre-events', ...TALL, med: 'diya2', seed: 18,
    html: `<div class="card"><div class="fit gold r" data-max="70" data-min="50">साखरपुडा</div>${SEP}<div class="cream m p3">शनिवार दि. २७/०२/२०२७,</div><div class="cream m p3">वेळ: सायंकाळी ७ वाजता${KEEP_SEP ? '<span class="semi">;</span>' : ''}</div></div><div class="card"><div class="fit gold r" data-max="70" data-min="50">हळदी समारंभ</div>${SEP}<div class="cream m p3">शनिवार दि. २७/०२/२०२७,</div><div class="cream m p3">वेळ: सायंकाळी ९ वाजता</div></div>` },
  { id: 's09', slug: 'venue', ...TALL, med: 'lotus2', seed: 19,
    html: `<div class="fit gold r" data-max="88" data-min="58">विवाहस्थळ</div>${SEP}<div class="fit gold y" data-max="62" data-min="46">पंकज लॉन्स,</div><div class="cream m p">लोणी रोड, समनापूर,</div><div class="cream m p">ता. संगमनेर,<br>जि. अहिल्यानगर - ४२२६०५</div>` },
  { id: 's10', slug: 'closing', py: 600, ph: 660, med: 'diya', seed: 20, burst: true,
    html: `<div class="fit gold r" data-max="124" data-min="80">जरूर या!</div>${SEP}<div class="fit cream m p" data-max="50" data-min="40">समस्त जाधवर परिवार</div>` },
];
SC.forEach(s => s.slug = `${s.id.slice(1)}-${s.slug}`);

const FONT = (fam, file, weight = 400) => `@font-face{font-family:'${fam}';src:url('../../../assets/fonts/${file}') format('woff2');font-weight:${weight};font-display:block;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
`;
const FONTL = (fam, file, weight = 400) => `@font-face{font-family:'${fam}';src:url('../../../assets/fonts/${file}') format('woff2');font-weight:${weight};font-display:block;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212}
`;
const RULE_SVG = `url("data:image/svg+xml;utf8,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' width='360' height='22' viewBox='0 0 360 22'><defs><linearGradient id='a' x1='0' x2='1'><stop offset='0' stop-color='#e5b94e' stop-opacity='0'/><stop offset='1' stop-color='#f6dc8a'/></linearGradient><linearGradient id='b' x1='1' x2='0'><stop offset='0' stop-color='#e5b94e' stop-opacity='0'/><stop offset='1' stop-color='#f6dc8a'/></linearGradient></defs><rect x='0' y='10' width='156' height='2' fill='url(#a)'/><rect x='204' y='10' width='156' height='2' fill='url(#b)'/><path d='M180,1 L190,11 L180,21 L170,11Z' fill='#f6dc8a' stroke='#9a6a14' stroke-width='1'/><circle cx='160' cy='11' r='2.4' fill='#f6dc8a'/><circle cx='200' cy='11' r='2.4' fill='#f6dc8a'/></svg>`)}")`;
const CSS = `
${FONT('Rozha', 'rozha-one/rozha-one-devanagari-400-normal.woff2')}${FONTL('Rozha', 'rozha-one/rozha-one-latin-400-normal.woff2')}
${FONT('Tiro', 'tiro-devanagari-hindi/tiro-devanagari-hindi-devanagari-400-normal.woff2')}${FONTL('Tiro', 'tiro-devanagari-hindi/tiro-devanagari-hindi-latin-400-normal.woff2')}
${FONT('Mukta', 'mukta/mukta-devanagari-700-normal.woff2', 700)}${FONTL('Mukta', 'mukta/mukta-latin-700-normal.woff2', 700)}
${FONT('Yatra', 'yatra-one/yatra-one-devanagari-400-normal.woff2')}${FONTL('Yatra', 'yatra-one/yatra-one-latin-400-normal.woff2')}
html,body{margin:0;background:transparent}
.scene{position:absolute;left:0;top:0;width:${W}px;height:${H}px;display:none;overflow:hidden}
.scene.on{display:block}
.deco{position:absolute;left:0;top:0}
.txt{position:absolute;left:${PX}px;width:${PW}px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-sizing:border-box;padding:150px 56px 118px}
/* layer isolation for exports: body.only-X shows just that layer; only-text just the text; only-deco everything but text */
body[class*="only-"] .lyr{visibility:hidden}
body.only-glow .lyr-glow,body.only-back .lyr-back,body.only-frame .lyr-frame,body.only-toran .lyr-toran,body.only-petals-back .lyr-petals-back,body.only-lights .lyr-lights,body.only-petals-front .lyr-petals-front{visibility:visible}
body.only-deco .lyr{visibility:visible}
body[class*="only-"]:not(.only-text) .txt{visibility:hidden}
.fit{white-space:nowrap;line-height:1.3;max-width:100%}
.gold{background:linear-gradient(105deg,#b88420 0%,#f0cb62 14%,#fff8d2 26%,#ecc055 38%,#b98424 52%,#ecc258 64%,#fff3c0 76%,#d9a233 88%,#b07a1c 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 -1px 0 rgba(255,243,200,.35)) drop-shadow(0 2px 1px rgba(30,0,8,.85)) drop-shadow(0 5px 7px rgba(20,0,6,.55));padding:2px 10px}
.cream{color:#fbefd5;filter:drop-shadow(0 1px 0 rgba(255,255,255,.12)) drop-shadow(0 2px 3px rgba(26,0,8,.85))}
.r{font-family:'Rozha',serif}.y{font-family:'Yatra',serif}.t{font-family:'Tiro',serif}.m{font-family:'Mukta',sans-serif;font-weight:700}
.p{font-size:44px;line-height:1.4;margin:6px 0}.p2{font-size:50px;line-height:1.32;margin:6px 0}.p3{font-size:46px;line-height:1.4}
.q{margin-top:-4px;letter-spacing:.02em}
.rel{font-size:54px;margin-top:16px}
.hon{margin-bottom:-6px}
.sep{display:flex;align-items:center;justify-content:center;gap:16px;font-family:'Rozha',serif;font-size:40px;line-height:1;color:#efc457;margin:14px 0;filter:drop-shadow(0 2px 2px rgba(30,0,8,.8))}
.sep::before,.sep::after{content:"";width:118px;height:2px;background:linear-gradient(90deg,transparent,#e5b94e)}
.sep::after{transform:scaleX(-1)}
.semi{font-family:'Rozha',serif;color:#efc457;margin-left:2px}
.rule{width:360px;height:22px;margin:14px 0;background:${RULE_SVG} center/contain no-repeat}
.card{display:flex;flex-direction:column;align-items:center;margin:18px 0 26px}
`;

// ======================= FOOTAGE EDITION =======================
const FDIR = path.join(HERE, 'footage'); fs.mkdirSync(path.join(FDIR, 'pages'), { recursive: true });
// per scene: where the text sits (so faces/hands stay clear) and how the wording is split into reading pages (child indexes of the scene html)
const LAY = {
  s01: { anchor: ['top', 430], pages: [[0]], toran: true },
  s02: { anchor: ['top', 1000], pages: [[0, 1, 2, 3, 4]], padTop: 62 },
  s03: { anchor: ['bottom', 1518], pages: [[0, 1, 2], [3, 4]], compact: true },
  s04: { anchor: ['bottom', 1518], pages: [[0, 1, 2, 3], [4, 5, 6]], compact: true },
  s05: { anchor: ['bottom', 1518], pages: [[0, 1, 2, 3], [4, 5, 6]], compact: true },
  s06: { anchor: ['mid', 930], pages: [[0, 1, 2, 3, 4]], plate: false },
  s07: { anchor: ['bottom', 1518], pages: [[0, 1]], row: true, compact: true },
  // page 1 (साखरपुडा) sits low over the ring-exchange clip; page 2 (हळदी) sits high over the haldi clip
  s08: { anchor: ['top', 520], anchors: [['bottom', 1518], ['top', 520]], pages: [[0], [1]], compact: [true, false], toran: true },
  s09: { anchor: ['top', 330], pages: [[0, 1, 2, 3, 4]], toran: false },
  s10: { anchor: ['bottom', 1518], pages: [[0, 1, 2]], compact: true },
};
const CSSF = CSS + `
.pg{position:absolute;left:190px;width:700px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-sizing:border-box;padding:40px 56px 38px}
.pg.row{flex-direction:row;gap:26px;flex-wrap:nowrap}
body.only-plate .pg{visibility:hidden}
body.only-ptext #plateSvg{visibility:hidden}
.pg .sep{margin:8px 0}
.pg.compact{padding:62px 44px 22px}.pg.compact .p{font-size:40px;line-height:1.32;margin:2px 0}.pg.compact .rel{font-size:46px;margin-top:6px}
.pg.compact .sep{font-size:30px;margin:2px 0}.pg.compact .sep::before,.pg.compact .sep::after{width:70px}.pg.compact .nm{display:flex;flex-direction:row;align-items:baseline;justify-content:center;gap:16px}.pg.compact .nm div{white-space:nowrap;line-height:1.2}
`;
const norm = t => t.replace(/\s+/g, ' ').trim();
const brief = JSON.parse(fs.readFileSync(path.join(HERE, 'brief-text.json'), 'utf8'));
const FHTML = `<!doctype html><html><head><meta charset="utf-8"><style>${CSSF.replaceAll('../../../assets','../../../../assets')}</style></head><body><svg id="gdefs" width="0" height="0" style="position:absolute" xmlns="http://www.w3.org/2000/svg">${DEFS}</svg>
${SC.map(s => `<div id="src-${s.id}" style="display:none">${s.html}</div>`).join('\n')}
<div id="stage" style="position:absolute;left:0;top:0;width:${W}px;height:${H}px"><div id="plateHost"></div><div class="pg" id="pg"></div></div>
<script>window.fitAll=function(){document.querySelectorAll('.fit').forEach(function(e){var max=+e.dataset.max,min=+e.dataset.min,avail=e.parentElement.clientWidth-112;e.style.fontSize=max+'px';var f=max;while(e.scrollWidth>avail&&f>min){f-=2;e.style.fontSize=f+'px'}e.dataset.fs=f;});};</script></body></html>`;
fs.writeFileSync(path.join(HERE, 'footage/scenes-footage.html'), FHTML);

function plateSvg(x0, y0, x1, y1, kind) {
  const w = x1 - x0, h = y1 - y0, cx = (x0 + x1) / 2;
  if (kind === 'scrim') {   // soft dark scrim only (text straight onto an already-ornate backdrop)
    return `<svg id="plateSvg" class="deco" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg"><ellipse cx="${cx}" cy="${(y0 + y1) / 2}" rx="${w / 2 + 40}" ry="${h / 2 + 50}" fill="#14000a" opacity=".42" filter="url(#blurF)"/></svg>`;
  }
  const r = 26;
  const d = `M${x0 + r},${y0} H${x1 - r} Q${x1},${y0} ${x1},${y0 + r} V${y1 - r} Q${x1},${y1} ${x1 - r},${y1} H${x0 + r} Q${x0},${y1} ${x0},${y1 - r} V${y0 + r} Q${x0},${y0} ${x0 + r},${y0}Z`;
  const ins = (k) => `M${x0 + k + r - 8},${y0 + k} H${x1 - k - r + 8} Q${x1 - k},${y0 + k} ${x1 - k},${y0 + k + r - 8} V${y1 - k - r + 8} Q${x1 - k},${y1 - k} ${x1 - k - r + 8},${y1 - k} H${x0 + k + r - 8} Q${x0 + k},${y1 - k} ${x0 + k},${y1 - k - r + 8} V${y0 + k + r - 8} Q${x0 + k},${y0 + k} ${x0 + k + r - 8},${y0 + k}Z`;
  let g = `<svg id="plateSvg" class="deco" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="pc"><path d="${d}"/></clipPath></defs>`;
  g += `<g filter="url(#sheet)"><path d="${d}" fill="url(#silk)" fill-opacity=".86"/></g>`;
  g += `<g clip-path="url(#pc)"><rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="url(#brocade)"/><rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="url(#vig)"/><rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="url(#topLight)"/><ellipse cx="${cx}" cy="${(y0 + y1) / 2}" rx="${w * .42}" ry="${h * .4}" fill="url(#halo)" opacity=".14"/><rect x="${x0}" y="${y0}" width="${w}" height="${h}" filter="url(#grain)" opacity=".45"/></g>`;
  g += `<path d="${d}" fill="none" stroke="url(#foil)" stroke-width="7"/><path d="${ins(12)}" fill="none" stroke="#fbefd5" stroke-opacity=".7" stroke-width="1.5"/><path d="${ins(22)}" fill="none" stroke="url(#foil)" stroke-width="3" stroke-dasharray="1 8" stroke-linecap="round"/>`;
  g += filigree(x0 + 34, y0 + 36, .5, .5) + filigree(x1 - 34, y0 + 36, -.5, .5) + filigree(x0 + 34, y1 - 36, .5, -.5) + filigree(x1 - 34, y1 - 36, -.5, -.5);
  g += `<g transform="translate(${cx} ${y0}) scale(.62) translate(${-cx} ${-y0})">${medallion(cx, y0, 'bloom')}</g>`;
  return g + `</svg>`;
}

const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox', '--force-color-profile=srgb'] });
const pg = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
const errs = []; pg.on('pageerror', e => errs.push(e.message));
await pg.goto(pathToFileURL(path.join(HERE, 'footage/scenes-footage.html')).href);
await pg.evaluate(async () => {
  for (const f of ["400 40px Rozha", "400 40px Tiro", "700 40px Mukta", "400 40px Yatra"]) { await document.fonts.load(f, 'श्री खंडोबा ळ्य ॥ ०१२३४५६७८९'); await document.fonts.load(f, 'M.B.A., B.Tech. ()—;/-!'); }
  await document.fonts.ready;
});
const REP = { scenes: [], issues: [], page_errors: errs }, META = {};
for (const s of SC) {
  const L = LAY[s.id], texts = [], pmeta = [];
  for (let pi = 0; pi < L.pages.length; pi++) {
    const m = await pg.evaluate(({ id, idx, row, compact, padTop }) => {
      const src = document.getElementById('src-' + id), box = document.getElementById('pg');
      box.innerHTML = ''; box.className = 'pg' + (row ? ' row' : '') + (compact ? ' compact' : ''); box.style.top = '0px'; box.style.paddingTop = padTop ? padTop + 'px' : '';
      idx.forEach(i => box.appendChild(src.children[i].cloneNode(true)));
      box.querySelectorAll('.semi').forEach(e => e.remove());   // the run-on ";" separator is not needed when each event has its own page (the printed card has none)
      if (compact) {
        box.querySelectorAll('br').forEach(b => b.replaceWith(document.createTextNode(' ')));
        const set = (e, mx, mn) => { e.dataset.max = mx; e.dataset.min = mn; };
        box.querySelectorAll('.fit').forEach(e => { const c = e.className;
          if (c.includes('hon')) return;
          if (c.includes('gold') && c.includes(' r')) set(e, id === 's10' ? 88 : 80, 56);
          else if (c.includes('q')) set(e, 42, 40);
          else if (c.includes('gold') && c.includes(' t')) set(e, 52, 40);
          else if (c.includes('cream') && c.includes(' t')) set(e, 50, 40);
          else if (c.includes('cream')) set(e, 44, 36); });
        const hon = box.querySelector('.hon'), nxt = hon && hon.nextElementSibling;
        if (hon && nxt) { const w = document.createElement('div'); w.className = 'nm'; hon.before(w); [hon, nxt].forEach((e, k) => { e.classList.remove('fit'); e.style.fontSize = (k ? 82 : 44) + 'px'; e.style.margin = '0'; w.appendChild(e); }); }
      }
      if (row) box.querySelectorAll('.fit').forEach(e => { e.dataset.max = '68'; e.dataset.min = '50'; });
      window.fitAll();
      const h = box.offsetHeight, rg = document.createRange(); rg.selectNodeContents(box);
      const lines = [...box.querySelectorAll('.fit,.p,.p2,.p3,.rel,.sep,.semi,.q')].map(e => { const q = document.createRange(); q.selectNodeContents(e); const r = q.getBoundingClientRect(); return { t: e.textContent.trim(), fs: parseFloat(getComputedStyle(e).fontSize), sw: e.scrollWidth, cw: e.clientWidth, cls: e.className, w: r.width }; });
      return { h, text: box.innerText, lines };
    }, { id: s.id, idx: L.pages[pi], row: !!L.row, compact: Array.isArray(L.compact) ? L.compact[pi] : !!L.compact, padTop: L.padTop || 0 });
    const [kind, v] = L.anchors ? L.anchors[pi] : L.anchor; const hh = m.h;
    let top = kind === 'top' ? v : kind === 'bottom' ? v - hh : v - hh / 2;
    top = Math.round(top);
    const x0 = 170, x1 = 910, y0 = top + 4, y1 = top + hh - 4;
    const plateKind = L.plate === false ? 'scrim' : 'cartouche';
    await pg.evaluate(({ svg, top }) => { document.getElementById('plateHost').innerHTML = svg; document.getElementById('pg').style.top = top + 'px'; }, { svg: plateSvg(x0, y0, x1, y1, plateKind), top });
    await pg.evaluate(() => document.fonts.ready);
    const ext = await pg.evaluate(() => { const b = document.getElementById('pg'), rg = document.createRange(); rg.selectNodeContents(b); const r = rg.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; });
    const pad = 70, clip = { x: 100, y: Math.max(0, y0 - pad), width: 880, height: Math.min(H, y1 + pad) - Math.max(0, y0 - pad) };
    const base = `${s.id}-p${pi + 1}`;
    for (const [cls, name] of [['only-plate', 'plate'], ['only-ptext', 'text']]) {
      await pg.evaluate(c => { document.body.className = c; }, cls);
      await pg.screenshot({ path: path.join(FDIR, 'pages', `${base}-${name}.png`), omitBackground: true, clip });
    }
    await pg.evaluate(() => { document.body.className = ''; });
    texts.push(norm(m.text.replace(/\n/g, ' ')));
    const probs = [];
    if (ext[0] < 150 || ext[2] > 918) probs.push('text outside x 150-918');
    if (ext[1] < 140 || ext[3] > 1536) probs.push('text outside y 140-1536');
    if (y1 + 14 > 1536) probs.push('plate bottom beyond 1536');
    m.lines.forEach(l => { if (l.t && l.cls.includes('fit') && l.sw > l.cw + 1) probs.push('overflow: ' + l.t); if (l.t && l.cls.includes('fit') && l.fs < 40) probs.push('small type ' + l.t); });
    pmeta.push({ page: pi + 1, plate: [x0, y0, x1, y1], text_extent: ext.map(Math.round), clip: [clip.x, clip.y, clip.width, clip.height], files: [`pages/${base}-plate.png`, `pages/${base}-text.png`], text: texts[texts.length - 1], min_font_px: Math.min(...m.lines.filter(l => l.t).map(l => l.fs)), problems: probs });
    probs.forEach(p => REP.issues.push(`${s.id} p${pi + 1}: ${p}`));
  }
  const expected = norm(brief[s.id].join(' ').replace(/;/g, '')), got = norm(texts.join(' '));
  const ok = expected === got; if (!ok) REP.issues.push(`${s.id}: wording differs\n exp ${expected}\n got ${got}`);
  REP.scenes.push({ id: s.id, wording_exact: ok, expected, rendered: got });
  META[s.id] = { slug: s.slug, anchor: L.anchor, toran: !!L.toran, plate: L.plate !== false, pages: pmeta };
}
// toran sprite for scenes with a free top band
await pg.evaluate(svg => { document.getElementById('plateHost').innerHTML = svg; document.getElementById('pg').innerHTML = ''; }, `<svg id="plateSvg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg"><g filter="url(#dropS)">${toran()}</g></svg>`);
await pg.screenshot({ path: path.join(FDIR, 'toran.png'), omitBackground: true, clip: { x: 100, y: 100, width: 880, height: 340 } });
await browser.close();
fs.writeFileSync(path.join(FDIR, 'pages.json'), JSON.stringify(META, null, 1));
fs.writeFileSync(path.join(FDIR, 'verify-footage.json'), JSON.stringify(REP, null, 1));
console.log(REP.scenes.map(x => `${x.id} exact=${x.wording_exact}`).join('\n')); console.log('issues:', REP.issues.length, REP.issues); console.log('page errors:', errs);
