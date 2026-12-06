// Purpose-built cover (not a video frame): giant +2.7° over the real NOAA map with the Nino-3.4 box, 4-word title. Renders cover.png (1080x1920; essentials inside the 3:4 centre crop).
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath, pathToFileURL } from 'node:url';
import { chromium } from 'playwright';
const R = path.dirname(fileURLToPath(import.meta.url)); const S = 0.62, MPX = 16.4, EQ = 492.5, X0 = 540 - ((215 - 120) * MPX * S), TOP = 610;
const bx = X0 + (190 - 120) * MPX * S, bw = 50 * MPX * S, by = TOP + (EQ - 5 * MPX) * S, bh = 10 * MPX * S;
const html = `<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:Teko;font-weight:700;src:url(site/fonts/teko-devanagari-700-normal.woff2);unicode-range:U+0900-097F}
@font-face{font-family:Teko;font-weight:700;src:url(site/fonts/teko-latin-700-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F,U+2212,U+00B0}
@font-face{font-family:Mono;font-weight:600;src:url(site/fonts/martian-mono-latin-600-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:linear-gradient(180deg,#081826,#0b2234 55%,#040c14);position:relative;font-family:Teko}
.n{position:absolute;left:0;width:1080px;text-align:center}
.big{top:170px;font-size:440px;line-height:1;background:linear-gradient(180deg,#ffd9a8 0%,#ff9a4a 50%,#ff5a1f 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 10px 24px rgba(0,0,0,.6))}
.map{position:absolute;left:0;top:640px;width:1080px;height:640px;overflow:hidden;border-top:4px solid #9fd4ff;border-bottom:4px solid #9fd4ff}
.map img{position:absolute;left:${X0}px;top:${TOP - 640}px;width:${2788 * S}px}
.box{position:absolute;left:${bx}px;top:${by - 640}px;width:${bw}px;height:${bh}px;border:6px solid #ff7a2f;background:rgba(255,122,47,.12);box-shadow:0 0 30px rgba(255,122,47,.6)}
.eb{top:95px;font:600 34px 'Mono';color:#9fd4ff;letter-spacing:.06em}
.title{top:1300px;font-size:136px;white-space:nowrap;line-height:1;color:#eef3f7;text-shadow:0 6px 18px rgba(0,0,0,.6)}
.title b{color:#9fd4ff;font-weight:700}
.chip{position:absolute;left:0;width:1080px;top:1500px;display:flex;justify-content:center;align-items:center;gap:20px;font-size:64px;color:#eef3f7}
.chip i{width:92px;height:92px;border-radius:50%;background:url(site/profile.jpg) center/cover;border:5px solid #ff7a2f;box-shadow:0 0 0 5px rgba(6,18,29,.9)}
</style><div class="n eb">// PACIFIC · NOV 2026</div><div class="n big">+2.7°</div>
<div class="map"><img src="site/img/sst.png"><div class="box"></div></div>
<div class="n title">एल नीनो वाली <b>सर्दी</b></div><div class="chip"><i></i>nerdlogic.co</div>`;
fs.writeFileSync(R + '/cover.html', html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(R + '/cover.html').href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
await p.screenshot({ path: R + '/cover.png' }); await b.close(); console.log('cover.png');
