// Purpose-built cover (not a frame grab): reframed controller plate from clip 01's last frame (blurred, graded),
// title lockup and a to-scale bar pair built for the cover. Grid-safe content in y 420-1500, x 90-990.
// usage (from the reel folder): bun cover/cover-build.mjs
import { chromium } from 'playwright';
import { pathToFileURL } from 'node:url';
import path from 'node:path'; import fs from 'node:fs';
const F = '../site/fonts/';
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:B;font-weight:800;src:url(${F}baloo-2-devanagari-800-normal.woff2)}
@font-face{font-family:BL;font-weight:800;src:url(${F}baloo-2-latin-800-normal.woff2)}
@font-face{font-family:I;font-weight:800;src:url(${F}inter-latin-800-normal.woff2)}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#1a1004}
.plate{position:absolute;left:-120px;top:0;width:1320px;height:1920px;background:url(vault_src.png) center/cover;filter:saturate(1.1) contrast(1.06)}
.bp{position:absolute;left:520px;top:840px;width:420px;height:520px;border-radius:30px;background:rgba(14,8,2,.78)}
.top{position:absolute;inset:0;background:linear-gradient(180deg,#140b02 0%,#140b02 22%,rgba(20,11,2,.75) 36%,rgba(20,11,2,0) 52%)}
.t{position:absolute;font-family:BL,B,I;font-weight:800;line-height:.95;-webkit-text-stroke:6px #120a02;paint-order:stroke fill;text-shadow:0 8px 24px rgba(0,0,0,.55)}
.bars{position:absolute;left:560px;top:880px;width:320px;height:500px}
.b{position:absolute;bottom:60px;width:120px;border-radius:14px 14px 4px 4px;box-shadow:0 0 0 5px #120a02}
.v{position:absolute;width:200px;text-align:center;font:800 46px BL,I;color:#fff;-webkit-text-stroke:5px #120a02;paint-order:stroke fill}
.chip{position:absolute;left:600px;top:1400px;display:flex;align-items:center;gap:12px}
</style></head><body>
<div class="plate"></div><div class="top"></div>
<div class="t" style="left:90px;top:270px;font-size:160px;color:#f3f0e8">GTA 6</div>
<div class="t" style="left:90px;top:430px;font-size:210px;color:#ffc23d">एक दिन</div>
<div class="t" style="left:90px;top:640px;font-size:150px;color:#f3f0e8">&gt; <span style="color:#b9adff">Endgame</span></div>
<div class="bp"></div><div class="bars">
 <div class="b" style="left:20px;height:${2.94*95}px;background:linear-gradient(180deg,#c9bfff,#6f5ce6)"></div>
 <div class="b" style="left:160px;height:${3.79*95}px;background:linear-gradient(180deg,#ffe9a8,#e09a12)"></div>
 <div class="v" style="left:-40px;top:${500-2.94*95-112}px;color:#d9d1ff">$2.94B</div>
 <div class="v" style="left:120px;top:${500-3.79*95-112}px;color:#ffd46b">$3.79B</div>
</div>
<div class="chip"><img src="../site/profile.jpg" style="width:92px;height:92px;border-radius:50%;box-shadow:0 0 0 4px #120a02,0 0 0 8px #b4f000"></div>
</body></html>`;
fs.writeFileSync('cover/cover.html', html);
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(path.resolve('cover/cover.html')).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
await p.screenshot({ path: 'cover.png' }); await b.close(); console.log('cover.png');
