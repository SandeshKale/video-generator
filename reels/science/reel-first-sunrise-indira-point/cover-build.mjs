// Cover: grid-first (central 3:4 crop = y 240-1680). Hero = a sun half-risen over water with two clock numbers; title "पहला सूरज / अरुणाचल नहीं?" (4 words). Palette = the reel's own (night ultramarine, gold = first light, ice = later).
import { chromium } from 'playwright'; import fs from 'node:fs'; import { join, dirname } from 'node:path'; import { fileURLToPath } from 'node:url';
const D = dirname(fileURLToPath(import.meta.url)), A = join(D, '../../../assets'), b64 = p => fs.readFileSync(p).toString('base64');
const font = (fam, w, f, ur = '') => `@font-face{font-family:${fam};font-weight:${w};src:url(data:font/woff2;base64,${b64(f)});${ur}font-display:block}`;
const prof = 'data:image/jpeg;base64,' + b64(join(A, 'brand/nerdlogic-profile.jpg'));
const html = `<!doctype html><meta charset=utf-8><style>
${font('Khand', 700, join(A, 'fonts/khand/khand-devanagari-700-normal.woff2'), 'unicode-range:U+0900-097F,U+200C-200D,U+25CC;')}
${font('Khand', 700, join(A, 'fonts/khand/khand-latin-700-normal.woff2'), 'unicode-range:U+0000-00FF;')}
${font('Anton', 400, join(A, 'fonts/anton/anton-latin-400-normal.woff2'))}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Khand;
 background:linear-gradient(to bottom,#1a1f66 0%,#5a2f8a 22%,#c2487a 40%,#ff8a4c 54%,#ffd27a 60%,#ffb347 61%,#0f3a5c 61.2%,#0a2a4a 80%,#07152e 100%)}
.glow{position:absolute;left:140px;top:640px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(255,225,150,.95) 0%,rgba(255,180,90,.55) 34%,rgba(255,140,80,0) 70%)}
.sun{position:absolute;left:340px;top:870px;width:400px;height:400px;border-radius:50%;background:radial-gradient(circle at 50% 45%,#fffbe8 0%,#fff0b8 55%,#ffd06a 100%);box-shadow:0 0 120px 40px rgba(255,200,100,.7)}
.sea{position:absolute;left:0;top:1171px;width:1080px;height:749px;background:linear-gradient(to bottom,#0f3a5c,#07152e 90%)}
.refl{z-index:2;position:absolute;left:440px;top:1176px;width:200px;height:300px;background:linear-gradient(to bottom,rgba(255,225,150,.85),rgba(255,180,90,0));filter:blur(10px)}
.hz{position:absolute;left:0;top:1169px;width:1080px;height:4px;background:#ffe6a8;opacity:.9}
.t1,.t2{position:absolute;left:0;width:1080px;text-align:center;font-weight:700;line-height:1;color:#fff6e6;text-shadow:0 8px 0 rgba(10,12,50,.55),0 0 30px rgba(10,12,50,.5)}
.t1{top:430px;font-size:210px}.t2{top:640px;font-size:150px;color:#1a1030;text-shadow:none}
.t2 span{background:#ffbf3f;padding:0 34px 14px;display:inline-block;transform:rotate(-2deg);box-shadow:0 10px 0 rgba(10,12,50,.35)}
.n{position:absolute;top:1262px;font-family:Anton;font-size:150px;line-height:1;padding:18px 36px 12px;border-radius:26px;letter-spacing:.02em}
.n1{left:70px;background:#ffbf3f;color:#1a1030;transform:rotate(-3deg)}
.n2{right:70px;background:#bcd4ff;color:#0a1230;transform:rotate(3deg)}
.vs{position:absolute;left:0;width:1080px;text-align:center;top:1286px;font-family:Anton;font-size:80px;color:#fff6e6;text-shadow:0 4px 0 rgba(10,12,50,.6)}
.face{position:absolute;right:96px;top:1500px;width:130px;height:130px;border-radius:50%;border:6px solid #b4f000;box-shadow:0 0 0 6px #07152e;overflow:hidden}.face img{width:100%;height:100%;object-fit:cover}
</style><div class=glow></div><div class=sun></div><div class=sea></div><div class=refl></div><div class=hz></div>
<div class=t1>पहला सूरज</div><div class=t2><span>अरुणाचल नहीं?</span></div>
<div class="n n1">5:26</div><div class=vs>VS</div><div class="n n2">5:53</div><div class=face><img src="${prof}"></div></html>`;
fs.writeFileSync(join(D, 'cover.html'), html);
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + join(D, 'cover.html')); await p.waitForTimeout(700); await p.screenshot({ path: join(D, 'cover.png') }); await b.close(); console.log('cover ok');
