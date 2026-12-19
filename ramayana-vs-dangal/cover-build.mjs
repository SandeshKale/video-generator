// Cover (grid-first: content inside the central 3:4, y 420-1500): both TMDB posters + the two figures, title "रामायण vs दंगल" (3 tokens). Same palette/fonts as the reel.
import { chromium } from 'playwright'; import fs from 'node:fs'; import { dirname, join } from 'node:path'; import { fileURLToPath } from 'node:url';
const D = dirname(fileURLToPath(import.meta.url)), S = join(D, 'site'), b64 = p => fs.readFileSync(p).toString('base64');
const font = (fam, w, f) => `@font-face{font-family:${fam};font-weight:${w};src:url(data:font/woff2;base64,${b64(join(S, 'fonts', f))});font-display:block}`;
const img = n => 'data:image/jpeg;base64,' + b64(join(S, 'img', n + '.jpg'));
const html = `<!doctype html><meta charset=utf-8><style>${font('NotoDev', 700, 'noto-sans-devanagari-devanagari-700-normal.woff2')}${font('InterL', 800, 'inter-latin-800-normal.woff2')}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#0D0B0F;position:relative;font-family:NotoDev,InterL}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse at 22% 52%,rgba(255,154,46,.34),rgba(13,11,15,0) 50%),radial-gradient(ellipse at 80% 52%,rgba(52,209,191,.30),rgba(13,11,15,0) 50%)}
.title{position:absolute;left:0;width:1080px;top:430px;text-align:center;font-weight:700;font-size:112px;line-height:1.2;color:#F2ECE0;text-shadow:2px 0 #0A0709,-2px 0 #0A0709,0 2px #0A0709,0 -2px #0A0709,0 8px 24px rgba(0,0,0,.6)}
.title i{font:800 66px InterL;font-style:normal}.r{color:#FF9A2E}.d{color:#34D1BF}
.p{position:absolute;top:610px;width:372px;height:558px;background-size:cover;background-position:center;box-shadow:0 22px 60px rgba(0,0,0,.7)}
.n{position:absolute;top:1215px;width:372px;text-align:center;font:800 84px/1 InterL,NotoDev;letter-spacing:-.02em;text-shadow:2px 0 #0A0709,-2px 0 #0A0709,0 2px #0A0709,0 -2px #0A0709,0 6px 20px rgba(0,0,0,.6)}
.u{position:absolute;top:1315px;width:372px;text-align:center;font-weight:700;font-size:48px;text-shadow:1.5px 0 #0A0709,-1.5px 0 #0A0709,0 1.5px #0A0709,0 -1.5px #0A0709}
.vs{position:absolute;left:490px;top:1225px;width:100px;text-align:center;font:800 54px InterL;color:#F2ECE0;text-shadow:2px 0 #0A0709,-2px 0 #0A0709,0 2px #0A0709,0 -2px #0A0709}
.face{position:absolute;left:480px;top:1400px;width:120px;height:120px;border-radius:50%;border:6px solid #b4f000;box-shadow:0 0 0 7px #0D0B0F;overflow:hidden}.face img{width:100%;height:100%;object-fit:cover}
</style><div class=glow></div><div class=title><span class=r>रामायण</span> <i>vs</i> <span class=d>दंगल</span></div>
<div class=p style="left:150px;background-image:url(${img('ramayana-poster')});border:5px solid #FF9A2E;transform:rotate(-3deg)"></div><div class=p style="left:558px;background-image:url(${img('dangal-poster')});border:5px solid #34D1BF;transform:rotate(3deg)"></div>
<div class="n r" style="left:150px">₹1,855</div><div class="u r" style="left:150px">करोड़</div><div class=vs>vs</div><div class="n d" style="left:558px">₹2,070</div><div class="u d" style="left:558px">करोड़</div>
<div class=face><img src="${img('profile')}"></div></html>`;
fs.writeFileSync(join(D, 'cover.html'), html);
const br = await chromium.launch(), p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + join(D, 'cover.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500); await p.screenshot({ path: join(D, 'cover.jpg'), type: 'jpeg', quality: 93 }); await br.close(); console.log('cover ok');
