// Cover for reel-gukesh-shannon: standalone composition (not a frame). Run: PW=/opt/node-tools/node_modules/playwright node cover-build.mjs
import { createRequire } from 'module'; import path from 'path'; import fs from 'fs'; import { fileURLToPath, pathToFileURL } from 'url';
const { chromium } = createRequire(import.meta.url)(process.env.PW || 'playwright');
const R = path.dirname(fileURLToPath(import.meta.url));
const b64 = f => fs.readFileSync(f).toString('base64');
const font = (n, f, w, st = 'normal') => `@font-face{font-family:${n};font-weight:${w};font-style:${st};src:url(data:font/woff2;base64,${b64(f)})}`;
const FD = R + '/site/fonts/', AD = R + '/../../../assets/fonts/anton/';
const anton = fs.readdirSync(AD).find(x => /latin-400-normal\.woff2$/.test(x));
const prof = 'data:image/jpeg;base64,' + b64(R + '/site/profile.jpg');
const html = `<!DOCTYPE html><html><head><meta charset=utf-8><style>
${font('BD', FD + 'baloo-2-devanagari-800-normal.woff2', 800)}${font('BL', FD + 'baloo-2-latin-800-normal.woff2', 800)}${font('AN', AD + anton, 400)}${font('JM', FD + 'jetbrains-mono-latin-700-normal.woff2', 700)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:#5EE0FF;overflow:hidden}
#c{position:absolute;inset:0;background:#5EE0FF;overflow:hidden}
.chk{position:absolute;inset:0;background-image:conic-gradient(rgba(10,11,13,.07) 25%,transparent 0 50%,rgba(10,11,13,.07) 0 75%,transparent 0);background-size:180px 180px;transform:skewY(-6deg) scale(1.3);transform-origin:50% 50%}
.glow{position:absolute;left:140px;top:380px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(238,233,221,.95) 0,rgba(238,233,221,0) 68%)}
.slab{position:absolute;left:90px;width:900px;background:#0A0B0D;color:#EEE9DD;clip-path:polygon(0 22px,22px 0,calc(100% - 22px) 0,100% 22px,100% calc(100% - 22px),calc(100% - 22px) 100%,22px 100%,0 calc(100% - 22px))}
.t1{top:1130px;height:250px;display:flex;align-items:center;justify-content:center;font-family:BD,BL;font-weight:800;font-size:228px;line-height:1;padding-bottom:20px;text-shadow:0 8px 0 #FF4D5E}
.t2{top:1400px;height:200px;background:#FF4D5E;color:#0A0B0D;display:flex;align-items:center;justify-content:center;font-family:AN;font-size:200px;line-height:1;letter-spacing:.01em;padding-top:6px}
.t2 sup{font-size:.55em;vertical-align:.62em;line-height:0}
.chip{position:absolute;left:792px;top:1408px;width:190px;height:190px;border-radius:50%;border:11px solid #A6FF00;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.5);background:#0A0B0D}
.chip img{width:100%;height:100%;object-fit:cover}
svg{position:absolute;left:0;top:0}
</style></head><body><div id=c><div class=chk></div><div class=glow></div>
<svg width=1080 height=1920 viewBox="0 0 1080 1920">
 <defs><filter id=sh x=-20% y=-20% width=140% height=140%><feDropShadow dx=0 dy=22 stdDeviation=18 flood-color="#0A0B0D" flood-opacity=.45/></filter></defs>
 <ellipse cx=470 cy=1112 rx=300 ry=34 fill="#0A0B0D" opacity=.35 />
 <g transform="translate(250 430)" filter="url(#sh)">
  <path d="M220 120 C150 120 118 185 140 250 C86 282 108 326 168 338 C136 450 108 560 86 650 L74 690 L366 690 L354 650 C332 560 304 450 272 338 C332 326 354 282 300 250 C322 185 290 120 220 120 Z" fill="#0A0B0D"/>
  <rect x=40 y=688 width=360 height=64 rx=18 fill="#0A0B0D"/>
  <rect x=70 y=620 width=300 height=22 rx=11 fill="#26292f"/>
  <path d="M168 338 C190 352 250 352 272 338" stroke="#26292f" stroke-width=14 fill=none stroke-linecap=round />
  <rect x=194 y=20 width=52 height=120 rx=12 fill="#0A0B0D"/><rect x=152 y=52 width=136 height=44 rx=12 fill="#0A0B0D"/>
 </g>
 <g transform="translate(655 300) rotate(20)" filter="url(#sh)">
  <path d="M0 150 L-26 18 L64 84 L120 -10 L176 84 L266 18 L240 150 Z" fill="#FFC247"/>
  <rect x=-6 y=150 width=252 height=34 rx=12 fill="#FFC247"/><rect x=-6 y=150 width=252 height=10 fill="#e0a21d"/>
  <circle cx=-26 cy=14 r=15 fill="#FF4D5E"/><circle cx=120 cy=-14 r=15 fill="#FF4D5E"/><circle cx=266 cy=14 r=15 fill="#FF4D5E"/>
 </g>
 <g stroke="#0A0B0D" stroke-width=10 stroke-linecap=round opacity=.8><path d="M556 470 l-62 36"/><path d="M582 530 l-70 20"/><path d="M548 410 l-50 58"/></g>
</svg>
<div class="slab t1">ताज गया</div>
<div class="slab t2"><span>10<sup>120</sup></span></div>
<div class=chip><img src="${prof}"></div>
</div></body></html>`;
fs.writeFileSync(R + '/cover.html', html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(R + '/cover.html').href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
await p.screenshot({ path: R + '/cover.png' }); await b.close(); console.log('cover.png');
