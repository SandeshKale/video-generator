// Cover (purpose-built, not a frame): marigold ground, one giant perforated token slip "21 में 1", a row of 21 diyas with one lit.
// Render: bun cover-build.mjs -> cover.png (+ cover.html)
import { readFileSync, writeFileSync } from 'node:fs'; import { pathToFileURL } from 'node:url'; import { chromium } from 'playwright';
const R = new URL('.', import.meta.url).pathname, b64 = p => readFileSync(p).toString('base64');
const ff = (fam, w, f, rng) => `@font-face{font-family:'${fam}';font-weight:${w};src:url(data:font/woff2;base64,${b64(R + 'site/fonts/' + f)}) format('woff2');unicode-range:${rng};font-display:block}`;
const DEV = 'U+0900-097F,U+200C-200D', LAT = 'U+0000-00FF,U+2000-206F,U+2212,U+00D7';
// 21 diyas, only one lit (the chosen one)
function diyas() {
  let s = ''; const n = 21, x0 = 130, x1 = 950, y = 1340;
  for (let i = 0; i < n; i++) {
    const x = x0 + (x1 - x0) * i / (n - 1), lit = i === 13;
    s += `<g transform="translate(${x},${y}) scale(${lit ? 2.3 : 1.5})"><path d="M-17,0 Q0,22 17,0 Z" fill="#2A1650"/>` +
      (lit ? `<circle cx="0" cy="-16" r="34" fill="url(#fl)"/><path d="M0,-34 Q9,-18 0,-6 Q-9,-18 0,-34Z" fill="#FFF1D2"/>` : '') + `</g>`;
  }
  return s;
}
const html = `<!doctype html><html><head><meta charset="utf-8"><style>${ff('Yatra', 400, 'yatra-one-devanagari-400-normal.woff2', DEV)}${ff('Yatra', 400, 'yatra-one-latin-400-normal.woff2', LAT)}${ff('Hind', 700, 'hind-devanagari-700-normal.woff2', DEV)}${ff('Hind', 700, 'hind-latin-700-normal.woff2', LAT)}
*{margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:radial-gradient(ellipse at 50% 38%,#FFC247 0%,#FF9A1F 55%,#E8670E 100%)}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(60,20,90,.22) 3px,transparent 4px);background-size:54px 54px}
.slip{position:absolute;left:90px;top:470px;width:900px;height:640px;background:#FFF1D2;transform:rotate(-3deg);border-radius:34px;box-shadow:0 30px 0 rgba(42,22,80,.35),0 0 0 10px #2A1650;
 -webkit-mask:radial-gradient(circle 26px at 0 50%,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 26px at 100% 50%,transparent 98%,#000) right/51% 100% no-repeat}
.big{position:absolute;left:0;right:0;top:500px;text-align:center;font:400 270px/1 Yatra;color:#2A1650;transform:rotate(-3deg)}
.big b{color:#EE4B3F;font-weight:400}
.sub{position:absolute;left:0;right:0;top:900px;text-align:center;font:700 112px/1 Hind;color:#2A1650;transform:rotate(-3deg);letter-spacing:-1px}
.perf{position:absolute;left:150px;right:150px;top:1030px;height:0;border-top:7px dashed rgba(42,22,80,.45);transform:rotate(-3deg)}
.chip{position:absolute;left:760px;top:1470px;width:150px;height:150px;border-radius:50%;border:8px solid #2A1650;background:url(data:image/jpeg;base64,${b64(R + 'site/img/nerd.jpg')}) center/cover;box-shadow:0 0 0 5px #FFF1D2}
</style></head><body><div class="dots"></div><div class="slip"></div>
<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0"><defs><radialGradient id="fl"><stop offset="0" stop-color="#FFF1D2" stop-opacity=".95"/><stop offset=".45" stop-color="#FFB32C" stop-opacity=".7"/><stop offset="1" stop-color="#FF8A1F" stop-opacity="0"/></radialGradient></defs>${diyas()}</svg>
<div class="big">21 में <b>1</b></div><div class="sub">तिरुपति टोकन</div><div class="perf"></div><div class="chip"></div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] }); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(300);
await pg.screenshot({ path: R + 'cover.png' }); await br.close(); console.log('cover.png');
