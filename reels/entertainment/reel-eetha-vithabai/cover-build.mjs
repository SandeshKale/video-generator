// Cover for reel-eetha-vithabai: standalone composition (not a frame). Run: PW=/opt/node-tools/node_modules/playwright node cover-build.mjs
import { createRequire } from 'module'; import path from 'path'; import fs from 'fs'; import { fileURLToPath, pathToFileURL } from 'url';
const { chromium } = createRequire(import.meta.url)(process.env.PW || 'playwright');
const R = path.dirname(fileURLToPath(import.meta.url));
const b64 = f => fs.readFileSync(f).toString('base64');
const font = (n, f, w) => `@font-face{font-family:${n};font-weight:${w};src:url(data:font/woff2;base64,${b64(f)})}`;
const FD = R + '/site/fonts/';
const prof = 'data:image/jpeg;base64,' + b64(R + '/site/profile.jpg');
// ghungroo cord: bells hang on a swinging curve (static design)
const bells = []; for (let i = 0; i < 9; i++) { const x = 130 + i * 102, y = 360 + Math.sin(i / 8 * Math.PI) * 90; bells.push(`<g transform="translate(${x} ${y})"><path d="M0 0 L0 34" stroke="#1A0E1F" stroke-width="6"/><circle cx="0" cy="68" r="34" fill="#F2A81D" stroke="#1A0E1F" stroke-width="7"/><path d="M-22 70 Q0 84 22 70" stroke="#1A0E1F" stroke-width="5" fill="none"/><circle cx="-11" cy="54" r="8" fill="#FFE6A8"/></g>`); }
const html = `<!DOCTYPE html><html><head><meta charset=utf-8><style>
${font('RZ', FD + 'rozha-one-devanagari-400-normal.woff2', 400)}${font('RL', FD + 'rozha-one-latin-400-normal.woff2', 400)}${font('MK', FD + 'mukta-devanagari-800-normal.woff2', 800)}${font('ML', FD + 'mukta-latin-800-normal.woff2', 800)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:#E0245E;overflow:hidden}
#c{position:absolute;inset:0;background:#E0245E;overflow:hidden}
.rays{position:absolute;left:-600px;top:-300px;width:2280px;height:2280px;background:repeating-conic-gradient(from 0deg at 50% 46%,rgba(246,231,200,.12) 0 6deg,transparent 6deg 15deg)}
.glow{position:absolute;left:90px;top:330px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(242,168,29,.85) 0,rgba(242,168,29,0) 66%)}
.tk{position:absolute;left:100px;width:880px;background:#F6E7C8;color:#1A0E1F;-webkit-mask:radial-gradient(circle 34px at 0 50%,#0000 33px,#000 34px) left/51% 100% no-repeat,radial-gradient(circle 34px at 100% 50%,#0000 33px,#000 34px) right/51% 100% no-repeat;mask:radial-gradient(circle 34px at 0 50%,#0000 33px,#000 34px) left/51% 100% no-repeat,radial-gradient(circle 34px at 100% 50%,#0000 33px,#000 34px) right/51% 100% no-repeat}
.w{position:absolute;left:100px;width:880px;filter:drop-shadow(0 22px 22px rgba(26,14,31,.55))}
.w .tk{position:relative;left:0;width:100%}.w1{top:920px;height:340px}.w2{top:1260px;height:250px}
.t1{height:100%;display:flex;align-items:center;justify-content:center;font-family:RZ,RL;font-size:236px;line-height:1.9;padding-top:36px;padding-bottom:0;box-shadow:inset 0 0 0 8px #F6E7C8,inset 0 0 0 14px #1A0E1F;}
.t2{height:100%;background:#1A0E1F;color:#F2A81D;display:flex;align-items:center;justify-content:center;font-family:RZ,RL;font-size:118px;line-height:1;padding-bottom:14px;white-space:nowrap;box-shadow:inset 0 0 0 8px #1A0E1F,inset 0 0 0 12px #F2A81D}
.chip{position:absolute;left:790px;top:1545px;width:170px;height:170px;border-radius:50%;border:11px solid #F2A81D;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.5);background:#1A0E1F}
.chip img{width:100%;height:100%;object-fit:cover}
svg{position:absolute;left:0;top:0}
</style></head><body><div id=c><div class=rays></div><div class=glow></div>
<svg width=1080 height=1920 viewBox="0 0 1080 1920">
 <defs><filter id=sh x=-20% y=-20% width=140% height=140%><feDropShadow dx=0 dy=18 stdDeviation=14 flood-color="#1A0E1F" flood-opacity=.5/></filter></defs>
 <!-- film strip arcing over the bells -->
 <g transform="rotate(-6 540 560)" filter="url(#sh)"><rect x="40" y="520" width="1000" height="200" fill="#1A0E1F"/>
  ${Array.from({ length: 17 }, (_, i) => `<rect x="${58 + i * 58}" y="534" width="30" height="26" rx="5" fill="#F6E7C8"/><rect x="${58 + i * 58}" y="680" width="30" height="26" rx="5" fill="#F6E7C8"/>`).join('')}
  <rect x="70" y="580" width="270" height="96" fill="#F2A81D"/><rect x="368" y="580" width="270" height="96" fill="#0E8C8F"/><rect x="666" y="580" width="270" height="96" fill="#F6E7C8"/><rect x="964" y="580" width="60" height="96" fill="#8F88FF"/></g>
 <path d="M60 330 C 330 520, 760 520, 1020 330" stroke="#1A0E1F" stroke-width="10" fill="none" opacity="0"/>
 <g filter="url(#sh)" transform="translate(0 -40)">${bells.join('')}</g>
</svg>
<div class="w w1"><div class="tk t1">ईथा</div></div>
<div class="w w2"><div class="tk t2">किसकी कहानी?</div></div>
<div class=chip><img src="${prof}"></div>
</div></body></html>`;
fs.writeFileSync(R + '/cover.html', html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(R + '/cover.html').href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
await p.screenshot({ path: R + '/cover.png' }); await b.close(); console.log('cover.png');
