// Standalone cover for reel-mangal: a huge flat Mars dot under two hard-edged lock rings on a star field.
// 1080x1920, grid-safe window y240-1680. Words on the cover: "तारा नहीं. मंगल!" + "19 FEB" (5 in total).
// Run: PW=/opt/node-tools/node_modules/playwright/index.mjs bun cover-build.mjs   (or plain `bun cover-build.mjs` where playwright resolves)
import fs from 'node:fs'; import path from 'node:path';
const { chromium } = await import(process.env.PW || 'playwright');
const D = path.dirname(new URL(import.meta.url).pathname);

// deterministic star field (integer hash, no Math.random)
const h = (n) => { n = (n ^ 61) ^ (n >>> 16); n = (n + (n << 3)) | 0; n ^= n >>> 4; n = Math.imul(n, 0x27d4eb2d); n ^= n >>> 15; return (n >>> 0) / 4294967296; };
let stars = '';
const CX = 540, CY = 700;
for (let i = 0; i < 150; i++) {
  const x = h(i * 3 + 1) * 1080, y = h(i * 3 + 2) * 1920, r = 1.6 + h(i * 3 + 3) * 3.4;
  if (Math.hypot(x - CX, y - CY) < 470) continue;          // keep the Mars area clean
  if (y > 1100 && y < 1520 && x > 120 && x < 960) continue; // keep the title area clean
  const c = h(i * 7) > 0.8 ? '#8FE3FF' : '#F2EDE3';
  stars += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="${c}" opacity="${(0.35 + h(i * 11) * 0.5).toFixed(2)}"/>`;
}
// star-trail arcs around a pole off the top-right (flat hairlines)
let trails = '';
for (let k = 0; k < 7; k++) { const R = 560 + k * 150; trails += `<circle cx="1180" cy="-120" r="${R}" fill="none" stroke="#172046" stroke-width="4"/>`; }
// declination ruler ticks (decor, no numerals) on the left edge
let ruler = '';
for (let y = 300; y <= 1500; y += 40) { const big = ((y - 300) / 40) % 5 === 0; ruler += `<rect x="${big ? 96 : 96}" y="${y}" width="${big ? 46 : 26}" height="4" fill="#8C95B5" opacity=".55"/>`; }
// lock ring: dashed circle with 4 gaps, hard butt ends
const ring = (r, w, col, rot) => { const c = 2 * Math.PI * r, seg = c / 4, gap = 70; return `<circle cx="${CX}" cy="${CY}" r="${r}" fill="none" stroke="${col}" stroke-width="${w}" stroke-dasharray="${(seg - gap).toFixed(1)} ${gap}" transform="rotate(${rot} ${CX} ${CY})"/>`; };
const ticks = [0, 90, 270].map((a) => `<rect x="${CX - 5}" y="${CY - 410}" width="10" height="30" fill="#8FE3FF" transform="rotate(${a} ${CX} ${CY})"/>`).join('');

const html = `<!doctype html><meta charset=utf-8><style>
@font-face{font-family:KhandD;font-weight:700;font-display:block;src:url(cover-assets/khand-devanagari-700-normal.woff2)}
@font-face{font-family:KhandL;font-weight:700;font-display:block;src:url(cover-assets/khand-latin-700-normal.woff2)}
@font-face{font-family:Anton;font-display:block;src:url(cover-assets/anton-latin-400-normal.woff2)}
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#070B1A;font-family:KhandD,KhandL}
svg.bg{position:absolute;inset:0}
.t1,.t2{position:absolute;left:0;width:1080px;text-align:center;font:700 220px/1.12 KhandD,KhandL;white-space:nowrap}
.t1{top:1116px;color:#F2EDE3;text-shadow:0 6px 20px rgba(0,0,0,.7)}
.t2{top:1306px;}
.t2 span{display:inline-block;background:#E4572E;color:#F2EDE3;padding:26px 40px 6px;line-height:1.02;text-shadow:none;box-shadow:12px 12px 0 #A83A1E}
.plate{position:absolute;left:150px;top:276px;height:76px;padding:0 30px 0 52px;background:#0E1530;border:4px solid #8C95B5;clip-path:polygon(34px 0,100% 0,100% 100%,0 100%,0 34px);color:#F2EDE3;font:700 52px/70px KhandL;letter-spacing:6px}
.plate i{position:absolute;left:14px;top:30px;width:14px;height:14px;background:#FFC247}
.chip{position:absolute;left:868px;top:1450px;width:118px;height:118px;border-radius:50%;overflow:hidden;border:6px solid #F2EDE3;box-shadow:0 0 0 6px #8FE3FF,0 0 0 11px #070B1A;z-index:3}
.chip img{width:100%;height:100%;object-fit:cover}
</style>
<svg class=bg width=1080 height=1920 viewBox="0 0 1080 1920">
 <rect width=1080 height=1920 fill="#070B1A"/>
 ${trails}${stars}${ruler}
 <defs><clipPath id=m><circle cx="${CX}" cy="${CY}" r="262"/></clipPath></defs>
 <g clip-path="url(#m)">
  <rect x="${CX - 262}" y="${CY - 262}" width="524" height="524" fill="#A83A1E"/>
  <circle cx="${CX - 62}" cy="${CY - 62}" r="262" fill="#E4572E"/>
  <ellipse cx="${CX - 40}" cy="${CY - 228}" rx="104" ry="29" fill="#F2EDE3"/>
  <path d="M ${CX - 226} ${CY + 18} q 82 -45 172 -18 q 82 27 118 -45 q 27 63 -9 118 q -54 54 -127 27 q -82 -27 -154 -9 z" fill="#A83A1E"/>
  <ellipse cx="${CX + 108}" cy="${CY + 135}" rx="52" ry="36" fill="#A83A1E"/>
  <ellipse cx="${CX - 118}" cy="${CY + 158}" rx="31" ry="22" fill="#A83A1E"/>
 </g>
 ${ring(322, 14, '#F2EDE3', -20)}
 ${ring(374, 8, '#8FE3FF', 40)}
 ${ticks}
</svg>
<div class=plate><i></i>19 FEB</div>
<div class=t1>तारा नहीं.</div>
<div class=t2><span>मंगल!</span></div>
<div class=chip><img src="cover-assets/profile.jpg"></div>`;
fs.writeFileSync(D + '/cover.html', html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + D + '/cover.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
await p.screenshot({ path: D + '/cover.png' }); await b.close(); console.log('cover.png');
