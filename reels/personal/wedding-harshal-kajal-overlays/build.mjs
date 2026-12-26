// Wedding invitation text-placement overlays: Harshal + Kajal.
// usage (from this folder):  bun build.mjs
// Writes scenes.html, overlays/*.png (full), layers/text/*.png, layers/deco/*.png, sprites/*.png,
// qa/verify.json.  Transparent 1080x1920 PNGs; every pixel inside x 150-918 / y 140-1536.
// All wording comes from the SCENES table below; qa/verify.json compares each scene's rendered text
// with brief-text.json (the family's wording, verbatim), so a wording change is caught.
import { chromium } from 'playwright';
import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';

const HERE = path.dirname(new URL(import.meta.url).pathname);
const W = 1080, H = 1920;
const KEEP_SEP = true;            // keep the family's "—" / ";" separators as small gold glyphs (set false to drop them)

// ---------- tiny seeded RNG so petals are reproducible ----------
function rng(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }

// ---------- SVG parts (all absolute 1080x1920 coordinates) ----------
const DEFS = `<defs>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0b0"/><stop offset=".45" stop-color="#e8b73e"/><stop offset="1" stop-color="#9a6a14"/></linearGradient>
<linearGradient id="goldH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9a6a14"/><stop offset=".5" stop-color="#fff0b0"/><stop offset="1" stop-color="#9a6a14"/></linearGradient>
<linearGradient id="maroon" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7d1828"/><stop offset="1" stop-color="#47091a"/></linearGradient>
<radialGradient id="mari" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#ffd25a"/><stop offset=".55" stop-color="#f59a14"/><stop offset="1" stop-color="#c25a05"/></radialGradient>
<radialGradient id="mari2" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#ffb347"/><stop offset=".6" stop-color="#e8710c"/><stop offset="1" stop-color="#a8420a"/></radialGradient>
<linearGradient id="leaf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6bb25a"/><stop offset="1" stop-color="#1d5a2c"/></linearGradient>
<linearGradient id="petalG" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#d9640c"/><stop offset=".6" stop-color="#ffaa1f"/><stop offset="1" stop-color="#ffd877"/></linearGradient>
<linearGradient id="petalR" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#b3213f"/><stop offset="1" stop-color="#f37b94"/></linearGradient>
<linearGradient id="lotus" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#d4456b"/><stop offset=".7" stop-color="#f7a1b6"/><stop offset="1" stop-color="#fff0f3"/></linearGradient>
<radialGradient id="flame" cx=".5" cy=".7" r=".6"><stop offset="0" stop-color="#fffbe0"/><stop offset=".5" stop-color="#ffc83a"/><stop offset="1" stop-color="#ef6a0c"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#ffd36b" stop-opacity=".75"/><stop offset=".5" stop-color="#ffa931" stop-opacity=".25"/><stop offset="1" stop-color="#ff9a2a" stop-opacity="0"/></radialGradient>
<linearGradient id="clay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6c256"/><stop offset="1" stop-color="#a8581a"/></linearGradient>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2"/></filter>
</defs>`;

const PETAL = 'M0,0 C13,-10 15,-36 0,-52 C-15,-36 -13,-10 0,0Z';
const LEAF = 'M0,0 C15,-8 17,-36 0,-56 C-17,-36 -15,-8 0,0Z';

function petal(x, y, rot, s, fill = 'url(#petalG)', op = 1) {
  return `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${rot.toFixed(0)}) scale(${s.toFixed(2)})" opacity="${op}"><path d="${PETAL}" fill="${fill}"/><path d="M0,-4 C1,-20 1,-34 0,-46" stroke="#fff3c9" stroke-opacity=".55" stroke-width="1.6" fill="none"/></g>`;
}
function marigold(x, y, r, fill = 'url(#mari)') {
  let s = `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)})">`;
  for (let i = 0; i < 10; i++) s += `<ellipse cx="0" cy="${-r * .62}" rx="${r * .32}" ry="${r * .46}" fill="${fill}" transform="rotate(${i * 36})"/>`;
  s += `<circle r="${r * .34}" fill="#c0500a"/><circle r="${r * .18}" fill="#ffe08a"/></g>`;
  return s;
}
function leaf(x, y, rot, s) {
  return `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${rot}) scale(${s})"><path d="${LEAF}" fill="url(#leaf)" stroke="#133d1d" stroke-width="1.4"/><path d="M0,-4 L0,-48" stroke="#c9e8b3" stroke-opacity=".7" stroke-width="1.6"/></g>`;
}
function bell(x, y, s = 1) {
  return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-9,0 Q-11,-16 0,-18 Q11,-16 9,0 Z" fill="url(#gold)" stroke="#6b4408" stroke-width="1.2"/><circle cx="0" cy="3" r="3.4" fill="#ffe9a0" stroke="#6b4408" stroke-width="1"/></g>`;
}

// toran: marigold garland swag with hanging mango leaves + bells, y 150..~375, x 150..918
function toran() {
  const P0 = [176, 152], P1 = [534, 288], P2 = [892, 152];
  const B = t => [(1 - t) ** 2 * P0[0] + 2 * (1 - t) * t * P1[0] + t * t * P2[0], (1 - t) ** 2 * P0[1] + 2 * (1 - t) * t * P1[1] + t * t * P2[1]];
  let s = `<path d="M${P0} Q${P1} ${P2}" fill="none" stroke="url(#gold)" stroke-width="5" stroke-linecap="round"/>`;
  const n = 46;
  for (let i = 0; i <= n; i++) { const [x, y] = B(i / n); s += marigold(x, y + 3, 12.5, i % 2 ? 'url(#mari)' : 'url(#mari2)'); }
  for (let k = 1; k <= 9; k++) {
    const t = k / 10, [x, y] = B(t), len = 58 + 46 * Math.sin(Math.PI * t);
    s += `<line x1="${x}" y1="${y + 12}" x2="${x}" y2="${y + len}" stroke="url(#gold)" stroke-width="3"/>`;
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
  g += `<ellipse cx="0" cy="3" rx="22" ry="5" fill="url(#gold)"/></g>`;
  return g;
}
function diya(cx, cy, s = 1, glow = true) {
  let g = `<g transform="translate(${cx} ${cy}) scale(${s})">`;
  if (glow) g += `<circle cx="0" cy="-34" r="78" fill="url(#glow)"/>`;
  g += `<path d="M-44,-4 Q-42,32 0,36 Q42,32 44,-4 Q0,10 -44,-4Z" fill="url(#clay)" stroke="#6e3a10" stroke-width="2"/>`;
  g += `<ellipse cx="0" cy="-4" rx="44" ry="8" fill="#7a3a0c" stroke="url(#gold)" stroke-width="3"/>`;
  g += `<path d="M-30,10 Q0,22 30,10" stroke="#fff0b0" stroke-opacity=".7" stroke-width="2.4" fill="none"/>`;
  g += `<path d="M0,-8 C-15,-30 -7,-50 0,-70 C7,-50 15,-30 0,-8Z" fill="url(#flame)"/><path d="M0,-12 C-6,-26 -3,-38 0,-48 C3,-38 6,-26 0,-12Z" fill="#fffbe6" opacity=".9"/></g>`;
  return g;
}
function rings(cx, cy, s = 1) {
  const a = [-26, 0], b = [26, 0], r = 46;
  let g = `<g transform="translate(${cx} ${cy}) scale(${s})" fill="none">`;
  g += `<circle cx="${a[0]}" cy="0" r="${r}" stroke="url(#gold)" stroke-width="10"/><circle cx="${b[0]}" cy="0" r="${r}" stroke="url(#gold)" stroke-width="10"/>`;
  g += `<g><clipPath id="rc"><rect x="-80" y="-4" width="160" height="70"/></clipPath><circle cx="${a[0]}" cy="0" r="${r}" stroke="url(#gold)" stroke-width="10" clip-path="url(#rc)"/></g>`;
  g += `<circle cx="${a[0]}" cy="0" r="${r - 5}" stroke="#fff3c4" stroke-opacity=".55" stroke-width="1.6"/><circle cx="${b[0]}" cy="0" r="${r - 5}" stroke="#fff3c4" stroke-opacity=".55" stroke-width="1.6"/>`;
  g += `<path d="M0,-66 l11,12 l-11,14 l-11,-14Z" fill="#fff6d8" stroke="#9a6a14" stroke-width="2"/></g>`;
  return g;
}
function medallion(cx, cy, kind) {
  let g = `<circle cx="${cx}" cy="${cy}" r="66" fill="url(#maroon)" stroke="url(#gold)" stroke-width="7"/><circle cx="${cx}" cy="${cy}" r="55" fill="none" stroke="#fff0c0" stroke-opacity=".65" stroke-width="1.8"/>`;
  g += `<circle cx="${cx}" cy="${cy}" r="48" fill="none" stroke="url(#gold)" stroke-width="1.6" stroke-dasharray="2 5"/>`;
  if (kind === 'lotus') g += lotus(cx, cy + 22, .72);
  else if (kind === 'lotus2') g += lotus(cx, cy + 22, .72, 'url(#petalG)', '#8a4306');
  else if (kind === 'diya') g += diya(cx, cy + 22, .56, false);
  else if (kind === 'rings') g += rings(cx, cy + 4, .62);
  else if (kind === 'bloom') g += marigold(cx, cy, 38);
  return g;
}
function cornerFlower(x, y, rot) {
  let g = `<g transform="translate(${x} ${y}) rotate(${rot})">`;
  for (let i = 0; i < 5; i++) g += `<g transform="rotate(${-10 + i * 22})"><path d="M0,0 C8,-7 9,-22 0,-34 C-9,-22 -8,-7 0,0Z" fill="url(#gold)" stroke="#7a5010" stroke-width=".8"/></g>`;
  g += `<circle r="4" fill="#fff0b0"/></g>`;
  return g;
}
// maroon plaque with double gold border and corner flowers; x,w fixed (inside the 150-918 safe zone)
const PX = 168, PW = 732;
function plaque(y, h) {
  let g = `<rect x="${PX}" y="${y}" width="${PW}" height="${h}" rx="30" fill="url(#maroon)" fill-opacity=".9" stroke="url(#gold)" stroke-width="8"/>`;
  g += `<rect x="${PX + 16}" y="${y + 16}" width="${PW - 32}" height="${h - 32}" rx="20" fill="none" stroke="#fff0c0" stroke-opacity=".6" stroke-width="1.8"/>`;
  g += `<rect x="${PX + 24}" y="${y + 24}" width="${PW - 48}" height="${h - 48}" rx="15" fill="none" stroke="url(#gold)" stroke-width="1.5" stroke-dasharray="1 7" stroke-linecap="round"/>`;
  g += cornerFlower(PX + 34, y + 34, 135) + cornerFlower(PX + PW - 34, y + 34, 225) + cornerFlower(PX + 34, y + h - 34, 45) + cornerFlower(PX + PW - 34, y + h - 34, -45);
  return g;
}
// bottom band: scalloped gold line, diyas, marigold chain.  y 1440..1530
function bottomBand(kind) {
  let g = `<path d="M168,1438 H900" stroke="url(#gold)" stroke-width="3"/>`;
  for (let x = 168; x <= 888; x += 24) g += `<path d="M${x},1438 q12,16 24,0" fill="none" stroke="url(#gold)" stroke-width="2.4"/>`;
  const xs = kind === 'two' ? [334, 734] : [224, 379, 534, 689, 844];
  xs.forEach(x => { g += diya(x, 1484, .48, true); });
  for (let x = 182; x <= 886; x += 22) g += marigold(x, 1516, 7.5, x % 44 ? 'url(#mari)' : 'url(#mari2)');
  return g;
}
function scatterPetals(seed, n, boxes) {
  const r = rng(seed); let g = '';
  for (let i = 0; i < n; i++) {
    const b = boxes[Math.floor(r() * boxes.length)];
    g += petal(b[0] + r() * b[2], b[1] + r() * b[3], r() * 360, .42 + r() * .35, r() < .22 ? 'url(#petalR)' : 'url(#petalG)', .88);
  }
  return g;
}

// ---------- scenes (wording lives here; the family's text is checked against brief-text.json) ----------
const SEP = KEEP_SEP ? '<div class="sep">—</div>' : '<div class="sep">◆</div>';
const SC = [
  { id: 's01', slug: 'ganesh-invocation', py: 640, ph: 560, med: 'lotus', band: 'five', seed: 11,
    html: `<div class="fit gold r" data-max="86" data-min="58">॥ श्री गणेशाय नमः ॥</div>` },
  { id: 's02', slug: 'deities', py: 560, ph: 760, med: 'diya', band: 'five', seed: 12,
    html: `<div class="fit gold y" data-max="60" data-min="44">॥ श्री खंडोबा प्रसन्न ॥</div><div class="rule"></div><div class="fit gold y" data-max="60" data-min="44">॥ श्री तुळजाभवानी प्रसन्न ॥</div><div class="rule"></div><div class="fit gold y" data-max="60" data-min="44">॥ श्री येमाई प्रसन्न ॥</div>` },
  { id: 's03', slug: 'couplet', py: 520, ph: 840, med: 'lotus', band: 'five', seed: 13,
    html: `<div class="fit gold t" data-max="62" data-min="44">प्रथम पूजा गणरायाची ।</div><div class="fit gold t" data-max="62" data-min="44">अर्धांगिनी पार्वती शंकराची ॥</div><div class="rule"></div><div class="fit cream t" data-max="58" data-min="42">यावे विवाह सोहळ्याला</div><div class="fit cream t" data-max="58" data-min="42">विनंती जाधवर परिवाराची</div>` },
  { id: 's04', slug: 'groom', py: 470, ph: 900, med: 'bloom', band: 'five', seed: 14,
    html: `<div class="fit gold r" data-max="120" data-min="80">चि. हर्षल</div><div class="fit cream m q" data-max="46" data-min="36">(M.B.A., B.Tech.)</div>${SEP}<div class="cream m p">सौ. सुरेखा व श्री. हनुमंत<br>ज्ञानदेव जाधवर,</div><div class="cream m p">रा. चुंब ता. बार्शी,<br>जि. सोलापूर</div><div class="gold y rel">यांचे सुपुत्र</div>` },
  { id: 's05', slug: 'bride', py: 470, ph: 900, med: 'lotus', band: 'five', seed: 15,
    html: `<div class="fit gold r" data-max="104" data-min="64">चि. सौ. कां. काजल</div><div class="fit cream m q" data-max="46" data-min="36">(B.E.)</div>${SEP}<div class="cream m p">सौ. रंजना व श्री. राजेंद्र<br>मधुकर भडांगे,</div><div class="cream m p">रा. संगमनेर,<br>जि. अहिल्यानगर</div><div class="gold y rel">यांची सुकन्या</div>` },
  { id: 's06', slug: 'muhurat', py: 470, ph: 900, med: 'rings', band: 'five', seed: 16,
    html: `<div class="fit gold y" data-max="66" data-min="48">॥ यांचा शुभ विवाह ॥</div><div class="cream m p">मिती माघ कृष्ण ८ शके १९४८,</div><div class="fit gold y" data-max="68" data-min="46">रविवार दि. २८/०२/२०२७</div><div class="fit cream m p2" data-max="52" data-min="40">रोजी दुपारी १२ वा. ११ मि.</div><div class="cream m p">या शुभ मुहूर्तावर</div>` },
  { id: 's07', slug: 'shubh-mangal-savdhan', py: 640, ph: 600, med: 'rings', band: 'five', seed: 17, burst: true,
    html: `<div class="fit gold r" data-max="110" data-min="70">शुभ मंगल</div><div class="fit gold r" data-max="120" data-min="70">सावधान</div>`.replace('</div><div class="fit gold r" data-max="120"', ' </div><div class="fit gold r" data-max="120"') },
  { id: 's08', slug: 'pre-events', py: 470, ph: 930, med: 'diya2', band: 'five', seed: 18,
    html: `<div class="card"><div class="fit gold r" data-max="76" data-min="54">साखरपुडा</div>${SEP}<div class="cream m p3">शनिवार दि. २७/०२/२०२७,</div><div class="cream m p3">वेळ: सायंकाळी ७ वाजता${KEEP_SEP ? '<span class="semi">;</span>' : ''}</div></div><div class="card"><div class="fit gold r" data-max="76" data-min="54">हळदी समारंभ</div>${SEP}<div class="cream m p3">शनिवार दि. २७/०२/२०२७,</div><div class="cream m p3">वेळ: सायंकाळी ९ वाजता</div></div>` },
  { id: 's09', slug: 'venue', py: 470, ph: 900, med: 'lotus2', band: 'five', seed: 19,
    html: `<div class="fit gold r" data-max="92" data-min="60">विवाह स्थळ</div>${SEP}<div class="fit gold y" data-max="66" data-min="48">पंकज लॉन्स,</div><div class="cream m p">लोणी रोड, समनापूर,</div><div class="cream m p">ता. संगमनेर, जि. अहिल्यानगर - ४२२६०५</div>` },
  { id: 's10', slug: 'closing', py: 620, ph: 640, med: 'diya', band: 'five', seed: 20, burst: true,
    html: `<div class="fit gold r" data-max="132" data-min="80">जरूर या!</div>${SEP}<div class="fit cream m p" data-max="52" data-min="40">समस्त जाधवर परिवार</div>` },
];
SC.forEach(s => s.slug = `${s.id.slice(1)}-${s.slug}`);

const FONT = (fam, file, weight = 400) => `@font-face{font-family:'${fam}';src:url('../../../assets/fonts/${file}') format('woff2');font-weight:${weight};font-display:block;unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}
`;
const FONTL = (fam, file, weight = 400) => `@font-face{font-family:'${fam}';src:url('../../../assets/fonts/${file}') format('woff2');font-weight:${weight};font-display:block;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212}
`;
const CSS = `
${FONT('Rozha', 'rozha-one/rozha-one-devanagari-400-normal.woff2')}${FONTL('Rozha', 'rozha-one/rozha-one-latin-400-normal.woff2')}
${FONT('Tiro', 'tiro-devanagari-hindi/tiro-devanagari-hindi-devanagari-400-normal.woff2')}${FONTL('Tiro', 'tiro-devanagari-hindi/tiro-devanagari-hindi-latin-400-normal.woff2')}
${FONT('Mukta', 'mukta/mukta-devanagari-700-normal.woff2', 700)}${FONTL('Mukta', 'mukta/mukta-latin-700-normal.woff2', 700)}
${FONT('Yatra', 'yatra-one/yatra-one-devanagari-400-normal.woff2')}${FONTL('Yatra', 'yatra-one/yatra-one-latin-400-normal.woff2')}
html,body{margin:0;background:transparent}
.scene{position:absolute;left:0;top:0;width:${W}px;height:${H}px;display:none;overflow:hidden}
.scene.on{display:block}
.deco{position:absolute;left:0;top:0}
.txt{position:absolute;left:${PX}px;width:${PW}px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;box-sizing:border-box;padding:96px 56px 40px}
body.L-text .deco{visibility:hidden}
body.L-deco .txt{visibility:hidden}
.fit{white-space:nowrap;line-height:1.28;max-width:100%}
.gold{background:linear-gradient(180deg,#fff3bd 0%,#f3c24a 48%,#b37a16 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 3px 5px rgba(30,0,8,.7)) drop-shadow(0 0 1px rgba(30,0,8,.9));padding:2px 8px}
.cream{color:#fff3d6;filter:drop-shadow(0 2px 4px rgba(30,0,8,.75))}
.r{font-family:'Rozha',serif}.y{font-family:'Yatra',serif}.t{font-family:'Tiro',serif}.m{font-family:'Mukta',sans-serif;font-weight:700}
.p{font-size:44px;line-height:1.38;margin:6px 0}.p2{font-size:50px;line-height:1.3;margin:4px 0}.p3{font-size:46px;line-height:1.36}
.q{margin-top:-6px}
.rel{font-size:54px;margin-top:10px}
.sep{font-family:'Rozha',serif;font-size:42px;line-height:1;color:#f0c24a;margin:12px 0;filter:drop-shadow(0 2px 3px rgba(30,0,8,.7))}
.semi{font-family:'Rozha',serif;color:#f0c24a;margin-left:2px}
.rule{width:340px;height:3px;background:linear-gradient(90deg,transparent,#e8b73e,transparent);margin:16px 0}
.card{display:flex;flex-direction:column;align-items:center;margin:14px 0 22px}
`;

function sceneHtml(s) {
  const toranSvg = `<svg class="deco" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg">
${toran()}
${plaque(s.py, s.ph)}
${medallion(540, s.py, s.med === 'diya2' ? 'diya' : s.med)}
${scatterPetals(s.seed, s.burst ? 26 : 12, s.burst ? [[200, 400, 60, 1000], [820, 400, 60, 1000], [210, 1372, 660, 30]] : [[196, 380, 40, 120], [836, 380, 40, 120], [210, 1372, 660, 30]])}
${s.burst ? rings(250, s.py + s.ph + 66, .6) + rings(830, s.py + s.ph + 66, .6) : ''}
${bottomBand(s.band)}
</svg>`;
  return `<section class="scene" id="${s.id}">${toranSvg}<div class="txt" style="top:${s.py}px;height:${s.ph}px">${s.html}</div></section>`;
}

const HTML = `<!doctype html><html lang="mr"><head><meta charset="utf-8"><title>Wedding overlays</title><style>${CSS}</style></head><body><svg id="gdefs" width="0" height="0" style="position:absolute" xmlns="http://www.w3.org/2000/svg">${DEFS}</svg>${SC.map(sceneHtml).join('\n')}<script>
window.fitAll=function(){document.querySelectorAll('.fit').forEach(function(e){var max=+e.dataset.max,min=+e.dataset.min,avail=e.parentElement.clientWidth-112;e.style.fontSize=max+'px';var f=max;while(e.scrollWidth>avail&&f>min){f-=2;e.style.fontSize=f+'px'}e.dataset.fs=f;});};
</script></body></html>`;
fs.writeFileSync(path.join(HERE, 'scenes.html'), HTML);

// ---------- sprites (petals, glow, sparkle) ----------
const SPRITES = {
  'petal-marigold-a': `<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="-48 -60 96 72">${DEFS}${petal(0, 4, 0, 1.05)}</svg>`,
  'petal-marigold-b': `<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="-48 -60 96 72">${DEFS}${petal(0, 4, 0, 1.05, 'url(#petalG)')}</svg>`,
  'petal-rose': `<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="-48 -60 96 72">${DEFS}${petal(0, 4, 0, 1.05, 'url(#petalR)')}</svg>`,
  'marigold-bloom': `<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="-48 -48 96 96">${DEFS}${marigold(0, 0, 40)}</svg>`,
  'glow': `<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="-128 -128 256 256">${DEFS}<circle r="128" fill="url(#glow)"/></svg>`,
  'sparkle': `<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="-48 -48 96 96"><defs><radialGradient id="sg"><stop offset="0" stop-color="#fffbe6"/><stop offset=".4" stop-color="#ffe08a" stop-opacity=".9"/><stop offset="1" stop-color="#ffd25a" stop-opacity="0"/></radialGradient></defs><circle r="26" fill="url(#sg)"/><path d="M0,-46 Q3,-3 46,0 Q3,3 0,46 Q-3,3 -46,0 Q-3,-3 0,-46Z" fill="#fff6d0"/></svg>`,
  'shimmer-band': `<svg xmlns="http://www.w3.org/2000/svg" width="320" height="1920" viewBox="0 0 320 1920"><defs><linearGradient id="sb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff8dc" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><rect width="320" height="1920" fill="url(#sb)"/></svg>`,
};

// ---------- render ----------
const norm = t => t.replace(/\s+/g, ' ').trim();
const brief = JSON.parse(fs.readFileSync(path.join(HERE, 'brief-text.json'), 'utf8'));
for (const d of ['overlays', 'layers/text', 'layers/deco', 'sprites', 'qa']) fs.mkdirSync(path.join(HERE, d), { recursive: true });

const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox', '--force-color-profile=srgb'] });
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await page.goto(pathToFileURL(path.join(HERE, 'scenes.html')).href);
await page.evaluate(async () => {
  const faces = ["400 40px Rozha", "400 40px Tiro", "700 40px Mukta", "400 40px Yatra"];
  for (const f of faces) { await document.fonts.load(f, 'श्री खंडोबा ळ्य ॥ ०१२३४५६७८९'); await document.fonts.load(f, 'M.B.A., B.Tech. ()—;/-!'); }
  await document.fonts.ready;
});
const report = { generated_by: 'build.mjs', keep_separators: KEEP_SEP, scenes: [], page_errors: errs, issues: [] };
for (const s of SC) {
  await page.evaluate(id => { document.querySelectorAll('.scene').forEach(e => e.classList.toggle('on', e.id === id)); window.fitAll(); }, s.id);
  await page.evaluate(() => document.fonts.ready);
  const info = await page.evaluate(id => {
    const sc = document.getElementById(id), txt = sc.querySelector('.txt'), tb = txt.getBoundingClientRect();
    const leaves = [...txt.querySelectorAll('.fit,.p,.p2,.p3,.rel,.sep,.semi,.q,.rule')].map(e => { const r = e.getBoundingClientRect(); return { cls: e.className, t: e.textContent.trim(), x0: r.left, x1: r.right, y0: r.top, y1: r.bottom, fs: parseFloat(getComputedStyle(e).fontSize), sw: e.scrollWidth, cw: e.clientWidth }; });
    // text extent from a Range over all text nodes (tight glyph boxes, not line boxes)
    const rg = document.createRange(); rg.selectNodeContents(txt); const rb = rg.getBoundingClientRect();
    return { text: txt.innerText, box: [tb.left, tb.top, tb.right, tb.bottom], ext: [rb.left, rb.top, rb.right, rb.bottom], leaves };
  }, s.id);
  // wording check: rendered text vs the family's wording
  const rendered = norm(info.text.replace(/\n/g, ' '));
  const expected = norm(brief[s.id].join(' '));
  const ok = rendered === expected;
  // layout checks
  const probs = [];
  if (info.ext[0] < 150 || info.ext[2] > 918) probs.push('text outside x 150-918');
  if (info.ext[1] < 140 || info.ext[3] > 1536) probs.push('text outside y 140-1536');
  const pTop = s.py, pBot = s.py + s.ph;
  if (info.ext[1] < pTop + 70) probs.push('text overlaps medallion zone');
  if (info.ext[3] > pBot - 28) probs.push('text too close to plaque bottom');
  if (info.ext[0] < PX + 30 || info.ext[2] > PX + PW - 30) probs.push('text too close to plaque side');
  info.leaves.forEach(l => { if (l.sw > l.cw + 1 && l.cls.includes('fit')) probs.push('overflow: ' + l.t); if (l.cls.includes('fit') && l.fs < 40) probs.push('small type: ' + l.t + ' ' + l.fs); });
  report.scenes.push({ id: s.id, slug: s.slug, wording_exact: ok, expected, rendered, text_extent: info.ext.map(Math.round), plaque: [PX, s.py, PX + PW, pBot], min_font_px: Math.min(...info.leaves.filter(l => l.t).map(l => l.fs)), problems: probs });
  if (!ok) report.issues.push(`${s.id}: wording differs`);
  probs.forEach(p => report.issues.push(`${s.id}: ${p}`));
  for (const [layer, dir] of [['full', 'overlays'], ['text', 'layers/text'], ['deco', 'layers/deco']]) {
    await page.evaluate(l => { document.body.className = l === 'full' ? '' : 'L-' + l; }, layer);
    await page.screenshot({ path: path.join(HERE, dir, `${s.slug}.png`), omitBackground: true, clip: { x: 0, y: 0, width: W, height: H } });
  }
  await page.evaluate(() => { document.body.className = ''; });
}
await browser.close();

// sprites
const b2 = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] });
for (const [name, svg] of Object.entries(SPRITES)) {
  const m = svg.match(/width="(\d+)" height="(\d+)"/); const w = +m[1], h = +m[2];
  const p = await b2.newPage({ viewport: { width: w, height: h } });
  await p.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
  await p.screenshot({ path: path.join(HERE, 'sprites', name + '.png'), omitBackground: true, clip: { x: 0, y: 0, width: w, height: h } });
  await p.close();
}
await b2.close();
fs.writeFileSync(path.join(HERE, 'qa/verify.json'), JSON.stringify(report, null, 1));
console.log(report.scenes.map(s => `${s.id} wording=${s.wording_exact} minFont=${s.min_font_px} ext=${s.text_extent} ${s.problems.join('; ')}`).join('\n'));
console.log('issues:', report.issues.length, report.issues); console.log('page errors:', errs);
