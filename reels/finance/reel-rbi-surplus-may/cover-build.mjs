// Static cover (not a video frame): bright mint ground, one huge coin + bank, <=5 words. Run: bun cover-build.mjs
import { chromium } from '/home/user/video-generator/node_modules/playwright/index.mjs';
import { readFileSync, writeFileSync } from 'node:fs'; import { dirname, join } from 'node:path'; import { fileURLToPath, pathToFileURL } from 'node:url';
const D = dirname(fileURLToPath(import.meta.url)); const F = join(D, 'site/fonts');
const icon = n => { const s = readFileSync('/home/user/may/assets/icons/tabler/' + n + '.svg', 'utf8'); return s.replace(/<path d="M0 0h24v24H0z"[^>]*\/>/, ''); };
const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'Nt';font-weight:800;src:url(file://${F}/noto-sans-devanagari-devanagari-700-normal.woff2);unicode-range:U+0900-097F,U+20B9;font-display:block}
@font-face{font-family:'Nt';font-weight:800;src:url(file://${F}/inter-latin-800-normal.woff2);unicode-range:U+0000-00FF;font-display:block}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#4FE3A0;font-family:'Nt';position:relative}
.rule{position:absolute;left:0;width:1080px;height:2px;background:rgba(6,32,27,.10)}
.pg{position:absolute;left:132px;top:0;width:3px;height:1920px;background:rgba(255,107,87,.55)}
.big{position:absolute;left:0;width:1080px;text-align:center;color:#06201B;font-weight:800;white-space:nowrap}
.coin{position:absolute;left:290px;top:430px;width:500px;height:500px;border-radius:50%;background:radial-gradient(circle at 34% 30%,#FFE08A 0%,#FFB62E 55%,#D98A00 100%);border:14px solid #06201B;box-shadow:0 30px 60px rgba(6,32,27,.45),inset 0 0 0 18px rgba(255,255,255,.18);display:flex;align-items:center;justify-content:center}
.coin svg{width:300px;height:300px;stroke:#06201B;stroke-width:1.8;fill:none;stroke-linecap:round;stroke-linejoin:round}
.sm{position:absolute;border-radius:50%;background:radial-gradient(circle at 34% 30%,#FFE08A,#FFB62E 60%,#D98A00);border:8px solid #06201B}
.chip{position:absolute;left:330px;top:1560px;width:420px;height:84px;border-radius:42px;background:#06201B;color:#4FE3A0;font:800 40px/84px 'Nt';text-align:center;letter-spacing:.04em}
</style></head><body>
<div class="pg"></div>${Array.from({length:30},(_,i)=>`<div class="rule" style="top:${i*64+20}px"></div>`).join('')}
<div class="sm" style="left:170px;top:520px;width:120px;height:120px;transform:rotate(-12deg)"></div><div class="sm" style="left:810px;top:600px;width:90px;height:90px"></div><div class="sm" style="left:220px;top:880px;width:70px;height:70px"></div><div class="sm" style="left:800px;top:900px;width:130px;height:130px;transform:rotate(14deg)"></div>
<div class="coin">${icon('currency-rupee')}</div>
<div class="big" style="top:1010px;font-size:250px;line-height:1.0">₹2.87</div>
<div class="big" style="top:1235px;font-size:120px;line-height:1.1">लाख करोड़</div>
<div class="big" style="top:1392px;font-size:104px;line-height:1.1;color:#fff5d6;-webkit-text-stroke:0;background:#06201B;width:640px;left:220px;border-radius:24px;padding:8px 0;">कहाँ से?</div>
</body></html>`;
writeFileSync(join(D, 'cover.html'), html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(join(D, 'cover.html')).href); await p.waitForTimeout(500); await p.screenshot({ path: join(D, 'cover.png') }); await b.close(); console.log('cover.png');
