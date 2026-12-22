// Purpose-built cover (grid-first rules): one hero object (a gold biscuit with the day's fall cut out of it) + 3 words, inside the 3:4 crop.
// bun cover-build.mjs  -> cover.html + cover.png
import { chromium } from 'playwright'; import { writeFileSync } from 'fs'; import { join, dirname } from 'path'; import { fileURLToPath } from 'url';
const D = dirname(fileURLToPath(import.meta.url));
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'Yatra';src:url(site/fonts/yatra-one-merged-400.ttf);font-display:block}
@font-face{font-family:'Ui';font-weight:600;src:url(site/fonts/inter-latin-600-normal.woff2) format('woff2');font-display:block}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:radial-gradient(90% 60% at 50% 48%,#ffd86b 0%,#f2b632 55%,#c98a12 100%);position:relative;font-family:'Yatra'}
.weave{position:absolute;inset:0;opacity:.12;background:repeating-linear-gradient(0deg,rgba(90,40,0,.5) 0 2px,transparent 2px 8px),repeating-linear-gradient(90deg,rgba(90,40,0,.4) 0 2px,transparent 2px 8px)}
.t1{position:absolute;left:90px;top:430px;font-size:150px;line-height:1;color:#4a0d12}
.t2{position:absolute;left:84px;top:575px;font-size:270px;line-height:1;color:#c0241a;letter-spacing:-.01em}
.t4{position:absolute;left:96px;top:880px;font-size:96px;line-height:1;color:#4a0d12}
.bar{position:absolute;left:160px;top:1020px;width:760px;height:420px}
.chip{position:absolute;left:850px;top:1350px;width:150px;height:150px;border-radius:50%;border:10px solid #b4f000;box-shadow:0 0 0 8px #15090a,0 14px 30px rgba(0,0,0,.45);overflow:hidden;background:#0b1020}
</style></head><body><div class="weave"></div>
<div class="t1">सोना गिरा</div><div class="t4">एक दिन में</div>
<div class="t2">₹2,800</div>
<svg class="bar" viewBox="0 0 760 420">
 <defs><linearGradient id="top" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff2c2"/><stop offset=".5" stop-color="#ffd25e"/><stop offset="1" stop-color="#d99b1c"/></linearGradient>
 <linearGradient id="side" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c98a12"/><stop offset="1" stop-color="#7a4a06"/></linearGradient></defs>
 <ellipse cx="380" cy="395" rx="360" ry="22" fill="rgba(60,20,0,.35)"/>
 <polygon points="70,170 690,170 740,380 20,380" fill="url(#side)"/>
 <polygon points="130,40 630,40 690,170 70,170" fill="url(#top)"/>
 <polygon points="200,70 560,70 600,150 160,150" fill="none" stroke="rgba(120,70,0,.45)" stroke-width="5"/>
 <text x="380" y="128" text-anchor="middle" font-family="Yatra" font-size="54" fill="rgba(110,60,0,.7)">10 ग्राम · 999</text>
 <polygon points="590,40 630,40 690,170 740,380 690,380 645,170" fill="#4a0d12"/>
 <polygon points="586,36 645,170 690,380" fill="none" stroke="#c0241a" stroke-width="10" stroke-linejoin="round"/>
</svg>
<div class="chip"><img src="site/profile.jpg" style="width:100%;height:100%;object-fit:cover"></div>
</body></html>`;
writeFileSync(join(D, 'cover.html'), html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + join(D, 'cover.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
await p.screenshot({ path: join(D, 'cover.png') }); await b.close(); console.log('cover.png');
