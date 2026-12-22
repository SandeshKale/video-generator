// Cover for reel-kailash: vector, to-scale hero (no video frame). Run: bun cover-build.mjs
import { writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
const { chromium } = await import('/home/user/video-generator/node_modules/playwright/index.mjs');
const here = dirname(fileURLToPath(import.meta.url));

// to-scale geometry: 8849 m -> 620 px, so 6638 m -> 465 px; gap 2211 m -> 155 px
const BASE = 1520, K = 480 / 8849;
const hE = Math.round(8849 * K), hK = Math.round(6638 * K);
const yE = BASE - hE, yK = BASE - hK;
const eX = 700, kX = 330;
const peak = (cx, top, hw, jag) => {
  // jagged silhouette: points from left base to peak to right base
  const pts = [[cx - hw, BASE]];
  const n = jag.length;
  for (let i = 0; i < n; i++) {
    const f = (i + 1) / (n + 1);
    pts.push([cx - hw + (hw * f), BASE - (BASE - top) * f + jag[i]]);
  }
  pts.push([cx, top]);
  for (let i = n - 1; i >= 0; i--) {
    const f = (i + 1) / (n + 1);
    pts.push([cx + hw - (hw * f) + (hw*0.06), BASE - (BASE - top) * f - jag[n - 1 - i] * 0.8]);
  }
  pts.push([cx + hw + hw * 0.06, BASE]);
  return pts.map(p => p.map(v => v.toFixed(1)).join(',')).join(' ');
};
const polyE = peak(eX, yE, 330, [18, -10, 22, -8, 14, -6]);
const polyK = peak(kX, yK, 285, [10, -6, 12, -4]);   // Kailash: cleaner pyramid
const contours = [0.2, 0.4, 0.6, 0.8].map(f => `<path d="M0 ${BASE - 480 * f} Q 270 ${BASE - 480 * f - 30} 540 ${BASE - 480 * f} T 1080 ${BASE - 480 * f}" fill="none" stroke="#EAF4F8" stroke-opacity=".07" stroke-width="2"/>`).join('');

const html = `<!doctype html><meta charset=utf-8><style>
@font-face{font-family:'Tk';font-weight:700;src:url(site/fonts/noto-sans-devanagari-devanagari-700-normal.woff2) format('woff2');unicode-range:U+0900-097F,U+200C-200D,U+25CC;font-display:block}
@font-face{font-family:'Tk';font-weight:700;src:url(site/fonts/teko-latin-700-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F,U+2212;font-display:block}
:root{--ink:#0C1722;--ice:#EAF4F8;--sa:#F6A21E;--cy:#3CC4E8;--rd:#E2452B}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--ink);font-family:'Tk',sans-serif;color:var(--ice)}
#c{position:absolute;left:0;top:0;width:1080px;height:1920px;
 background:radial-gradient(900px 700px at 330px 1000px,rgba(246,162,30,.38),transparent 70%),radial-gradient(800px 600px at 760px 900px,rgba(60,196,232,.22),transparent 70%),linear-gradient(180deg,#14283b 0%,#0C1722 55%,#08111a 100%)}
svg{position:absolute;left:0;top:0}
.title{position:absolute;left:90px;top:410px;width:900px;font-weight:700;font-size:230px;line-height:1.02;letter-spacing:-2px;color:#FFE3A6;text-shadow:0 8px 28px rgba(0,0,0,.65),0 2px 6px rgba(0,0,0,.8)}
.badge{position:absolute;left:90px;top:895px;height:96px;padding:0 30px;display:flex;align-items:center;background:var(--rd);color:#FFF3EC;font-weight:700;font-size:78px;letter-spacing:.5px;border-radius:10px;box-shadow:0 6px 0 #8f2412,0 14px 30px rgba(0,0,0,.5);transform:rotate(-2deg);transform-origin:left center}
.logo{position:absolute;left:810px;top:1330px;width:160px;height:160px;border-radius:50%;border:6px solid var(--ice);overflow:hidden;box-shadow:0 0 0 6px var(--sa),0 12px 30px rgba(0,0,0,.6)}
.logo img{width:100%;height:100%;object-fit:cover;display:block}
</style><div id=c>
<svg width=1080 height=1920 viewBox="0 0 1080 1920">
 <defs>
  <linearGradient id=gE x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#8fe3f7"/><stop offset=.5 stop-color="#3CC4E8"/><stop offset=1 stop-color="#17728d"/></linearGradient>
  <linearGradient id=gK x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#FFD58A"/><stop offset=.45 stop-color="#F6A21E"/><stop offset=1 stop-color="#a45d08"/></linearGradient>
 </defs>
 ${contours}
 <polygon points="${polyE}" fill="url(#gE)"/>
 <polygon points="${polyK}" fill="url(#gK)" stroke="#FFE3A6" stroke-width="3" stroke-linejoin="round"/>
 <!-- snow caps -->
 <polygon points="${eX-70},${yE+90} ${eX},${yE} ${eX+66},${yE+84} ${eX+30},${yE+70} ${eX},${yE+105} ${eX-34},${yE+72}" fill="#EAF4F8" opacity=".92"/>
 <polygon points="${kX-62},${yK+82} ${kX},${yK} ${kX+60},${yK+80} ${kX+28},${yK+66} ${kX},${yK+98} ${kX-30},${yK+66}" fill="#FFF8EA" opacity=".95"/>
 <rect x="0" y="${BASE}" width="1080" height="300" fill="#08111a"/>
 <!-- gap: dashed level line from Everest summit, red bracket over Kailash summit -->
 <line x1="${kX}" y1="${yE}" x2="${eX-8}" y2="${yE}" stroke="#E2452B" stroke-width="6" stroke-dasharray="22 14"/>
 <line x1="${kX+8}" y1="${yE+6}" x2="${kX+8}" y2="${yK-6}" stroke="#E2452B" stroke-width="8"/>
 <polygon points="${kX+8},${yE+4} ${kX-6},${yE+30} ${kX+22},${yE+30}" fill="#E2452B"/>
 <polygon points="${kX+8},${yK-4} ${kX-6},${yK-30} ${kX+22},${yK-30}" fill="#E2452B"/>
 <circle cx="${kX}" cy="${yK}" r="12" fill="#FFF3EC" stroke="#E2452B" stroke-width="5"/>
</svg>
<div class=title>अछूता<br>कैलाश</div>
<div class=badge>2,200 मीटर छोटा</div>
<div class=logo><img src="site/img/nerd.jpg"></div>
</div>`;
writeFileSync(resolve(here, 'cover.html'), html);
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(resolve(here, 'cover.html')).href);
await p.evaluate(async () => { await Promise.all(['700 230px Tk','700 78px Tk'].map(f => document.fonts.load(f, 'अछूता कैलाश 2,200 मीटर छोटा'))); await document.fonts.ready; });
await p.waitForTimeout(400);
const r = await p.evaluate(() => ['.title', '.badge', '.logo'].map(s => { const b = document.querySelector(s).getBoundingClientRect(); return [s, Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)].join(' '); }));
console.log(r.join('\n'));
await p.screenshot({ path: resolve(here, 'cover.png') });
await b.close();
