// Cover: two to-scale bars (GTA 6 one day $3.79B vs Endgame lifetime $2.94B), 5 words, constant structure. bun cover-build.mjs -> cover.png + cover.jpg
import { chromium } from 'playwright'; import { readFileSync, writeFileSync } from 'node:fs'; import { pathToFileURL } from 'node:url';
const R = new URL('.', import.meta.url).pathname, F = R + '../../../assets/fonts/', b64 = p => readFileSync(p).toString('base64');
const ff = (fam, w, file, ur) => `@font-face{font-family:'${fam}';font-weight:${w};src:url(data:font/woff2;base64,${b64(F + file)}) format('woff2');unicode-range:${ur};font-display:block}`;
const DV = 'U+0900-097F,U+200C-200D', LT = 'U+0000-00FF,U+2013-2014,U+2212,U+00D7';
const logo = b64(R + '../../../assets/brand/nerdlogic-profile.jpg');
const H = 540, h2 = Math.round(H * 2.94 / 3.79);
const html = `<!doctype html><html><head><meta charset="utf-8"><style>${ff('Teko', 700, 'teko/teko-latin-700-normal.woff2', LT)}${ff('Teko', 700, 'teko/teko-devanagari-700-normal.woff2', DV)}${ff('Mukta', 800, 'mukta/mukta-devanagari-800-normal.woff2', DV)}${ff('Mukta', 800, 'mukta/mukta-latin-800-normal.woff2', LT)}
*{margin:0;padding:0}body{width:1080px;height:1920px;overflow:hidden;background:#0A1410;position:relative;font-family:Mukta}
.g{position:absolute;inset:0;background-image:linear-gradient(#10261c 2px,transparent 2px),linear-gradient(90deg,#10261c 2px,transparent 2px);background-size:90px 90px}
.t1{position:absolute;left:0;right:0;top:250px;text-align:center;font:700 230px/0.95 Teko;color:#F3F7EE}.t1b{position:absolute;left:0;right:0;top:470px;text-align:center;font:700 150px/1.3 Teko;color:#F3F7EE}
.t1 b{color:#2BE08A}
.bar{position:absolute;bottom:528px;width:300px;border-radius:20px 20px 0 0;display:flex;align-items:flex-start;justify-content:center;font:700 92px/1 Teko;color:#0A1410;padding-top:22px}
.b1{left:210px;height:${H}px;background:#2BE08A;box-shadow:0 0 0 6px #0A1410,0 0 60px #2BE08A55}.b2{left:570px;height:${h2}px;background:#FFC93C}
.l{position:absolute;bottom:440px;width:340px;text-align:center;font:800 46px/1.1 Mukta;color:#F3F7EE}
.base{position:absolute;left:150px;right:150px;bottom:520px;height:8px;background:#1B3A2C;border-radius:4px}
.q{position:absolute;left:0;right:0;top:690px;text-align:center;font:800 70px/1.1 Mukta;color:#FFC93C}
.chip{position:absolute;left:150px;top:1560px;display:flex;align-items:center;gap:20px;font:700 64px Teko;color:#F3F7EE}.chip i{width:110px;height:110px;border-radius:50%;border:6px solid #B4F000;background:url(data:image/jpeg;base64,${logo}) center/cover;display:block}
</style></head><body><div class="g"></div>
<div class="t1"><b>GTA 6</b></div><div class="t1b">1 दिन</div><div class="q">Endgame से ज़्यादा?</div>
<div class="base"></div><div class="bar b1">$3.79B</div><div class="bar b2">$2.94B</div>
<div class="l" style="left:190px">GTA 6 · एक दिन</div><div class="l" style="left:550px">Endgame · पूरी उम्र</div>
<div class="chip"><i></i>nerdlogic.co</div></body></html>`;
writeFileSync(R + 'cover.html', html);
const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
await pg.goto(pathToFileURL(R + 'cover.html').href); await pg.evaluate(() => document.fonts.ready);
await pg.screenshot({ path: R + 'cover.png' }); await pg.screenshot({ path: R + 'cover.jpg', type: 'jpeg', quality: 93 }); await br.close(); console.log('cover');
