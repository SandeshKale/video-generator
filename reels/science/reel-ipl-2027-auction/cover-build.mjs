// Cover (grid-first: key content inside the 1080x1440 grid crop, y 240-1680): two per-slot squares to scale (area = rupees) on a coin photo frame, 3-word title. bun cover-build.mjs -> cover.png/.jpg
import { chromium } from 'playwright'; import { readFileSync, writeFileSync } from 'node:fs'; import { pathToFileURL } from 'node:url';
const R = new URL('.', import.meta.url).pathname, F = R + 'site/fonts/', b64 = p => readFileSync(p).toString('base64');
const ff = (fam, w, file, ur) => `@font-face{font-family:'${fam}';font-weight:${w};src:url(data:font/woff2;base64,${b64(F + file)}) format('woff2');unicode-range:${ur};font-display:block}`;
const DV = 'U+0900-097F,U+200C-200D', LT = 'U+0000-00FF,U+2013-2014,U+2192,U+20B9';
const bg = b64(R + 'cover-src/coins.png'), logo = b64(R + 'site/profile.jpg');
const K = 62, S28 = Math.round(K * Math.sqrt(28)), S18 = Math.round(K * Math.sqrt(18)), S19 = Math.round(K * Math.sqrt(19.75));   // squares to scale: area is the amount
const html = `<!doctype html><html><head><meta charset="utf-8"><style>${ff('Outfit', 800, 'outfit-latin-800-normal.woff2', LT)}${ff('Mukta', 800, 'mukta-devanagari-800-normal.woff2', DV)}${ff('Mukta', 800, 'mukta-latin-800-normal.woff2', LT)}${ff('JB', 700, 'jetbrains-mono-latin-700-normal.woff2', LT)}
*{margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;background:#1A1633;position:relative}
.bg{position:absolute;inset:0;background:url(data:image/png;base64,${bg}) 50% 50%/cover;filter:saturate(1.15) brightness(.92)}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(26,22,51,.55),rgba(26,22,51,0) 30%,rgba(26,22,51,0) 60%,rgba(26,22,51,.7))}
.sq{position:absolute;display:flex;align-items:center;justify-content:center;font:800 150px/1 Outfit;color:#1A1633}
.a{left:70px;top:${960 - S28}px;width:${S28}px;height:${S28}px;background:#BDB2F5}
.a2{left:70px;top:${960 - S18}px;width:${S18}px;height:${S18}px;background:#0FA38B;font-size:150px}
.b{left:${70 + S28 + 50}px;top:${960 - S19}px;width:${S19}px;height:${S19}px;background:#0FA38B;font-size:118px}
.t{position:absolute;left:90px;top:1030px;width:900px;background:#F4EDE0;padding:26px 36px 8px;font:800 124px/1.1 Mukta;color:#1A1633}
.t b{font-weight:800;color:#5B3FE8}
.badge{position:absolute;left:90px;top:440px;background:#F4EDE0;color:#1A1633;font:700 40px/1 JB;padding:12px 18px;letter-spacing:.06em}
.chip{position:absolute;right:90px;top:1500px;display:flex;align-items:center;gap:20px;font:800 56px Outfit;color:#F4EDE0;background:rgba(26,22,51,.92);padding:12px 26px 12px 12px}.chip i{width:96px;height:96px;border-radius:50%;border:6px solid #B4F000;background:url(data:image/jpeg;base64,${logo}) center/cover;display:block}
</style></head><body><div class="bg"></div><div class="sh"></div><div class="badge">IPL 2027</div>
<div class="sq a"></div><div class="sq a2">18</div><div class="sq b">19.75</div><div class="t">पैसा <b>किसे</b> मिला?</div>
<div class="chip"><i></i>nerdlogic.co</div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: R + 'cover.png' }); await pg.screenshot({ path: R + 'cover.jpg', type: 'jpeg', quality: 93 }); await br.close(); console.log('cover');
