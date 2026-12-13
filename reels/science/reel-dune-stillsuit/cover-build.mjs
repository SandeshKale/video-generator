// Cover: standalone composition (not a video frame). bun cover-build.mjs -> cover.html + cover.png (1080x1920; grid crop = y 240-1680)
// "Sand Ledger": one big number (99.92%), a thimble, a 6,600 mL bar with a 1-pixel gold sliver, title <= 5 words.
import { chromium } from 'playwright'; import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const here = import.meta.dirname; const F = '../../../assets/fonts';
const prof = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(here, '../../../assets/brand/nerdlogic-profile.jpg')).toString('base64');
const ff = (fam, w, file, ur) => `@font-face{font-family:'${fam}';font-weight:${w};src:url('${F}/${file}') format('woff2');${ur?`unicode-range:${ur};`:''}font-display:block}`;
const DEV='U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF', LAT='U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC,U+2122,U+2212';
const grid = [...Array(9)].map((_, i) => `<i style="left:${150 + i * 96}px;top:240px;width:2px;height:1440px"></i>`).join('') + [...Array(16)].map((_, i) => `<i style="left:150px;top:${240 + i * 96}px;width:768px;height:2px"></i>`).join('');
const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>
${ff('Yatra',400,'yatra-one/yatra-one-devanagari-400-normal.woff2',DEV)}${ff('Yatra',400,'yatra-one/yatra-one-latin-400-normal.woff2',LAT)}${ff('Anton',400,'anton/anton-latin-400-normal.woff2')}${ff('Mukta',800,'mukta/mukta-devanagari-800-normal.woff2',DEV)}${ff('Mukta',800,'mukta/mukta-latin-800-normal.woff2',LAT)}
html,body{margin:0}#c{position:relative;width:1080px;height:1920px;overflow:hidden;background:#efe0bf;font-family:Yatra,Anton,sans-serif}
#c>i{position:absolute;background:#d2b87e;opacity:.6}
.sun{position:absolute;left:-120px;top:1180px;width:1320px;height:1320px;border-radius:50%;background:#e6d3a8}
.sun2{position:absolute;left:180px;top:1400px;width:720px;height:720px;border-radius:50%;background:#d7bf8b}
.tag{position:absolute;left:150px;top:300px;font:800 44px Mukta;letter-spacing:.04em;color:#a63a10}
.num{position:absolute;left:0;right:0;top:790px;text-align:center;font:400 252px/1 Anton;color:#d8501c;letter-spacing:-6px;text-shadow:10px 10px 0 #241711}
.bar{position:absolute;left:150px;top:620px;width:768px;height:78px;border-radius:14px;background:#1b78c8;box-shadow:0 8px 0 #145a99}
.sl{position:absolute;left:150px;top:620px;width:6px;height:78px;background:#f0b323}
.lab{position:absolute;left:150px;top:560px;font:800 34px Mukta;color:#4b3427}
.arrow{position:absolute;left:150px;top:712px;font:800 34px Mukta;color:#a63a10}
.title{position:absolute;left:60px;width:960px;top:1180px;text-align:center;white-space:nowrap;font:400 92px/1.05 Yatra;color:#241711}
.title b{background:#f0b323;color:#241711;padding:0 24px;display:inline-block;border-radius:16px;box-shadow:0 8px 0 #c48a08;font-weight:400}
.chip{position:absolute;left:150px;top:1450px;width:170px;height:170px;border-radius:50%;border:10px solid #b4f000;outline:7px solid #1a0f09;background:url(${prof}) center/cover}
.hand{position:absolute;left:365px;top:1476px;font:800 50px Mukta;color:#241711}
svg{position:absolute;left:630px;top:292px;width:270px;height:185px}
</style></head><body><div id="c">${grid}
<div class="sun"></div><div class="sun2"></div>
<div class="tag">// ड्यून का स्टिलसूट</div>
<svg width="380" height="260" viewBox="0 0 380 260"><g transform="translate(190,130)"><path d="M-108,100 L-88,-38 Q-84,-104 0,-104 Q84,-104 88,-38 L108,100 Z" fill="#c48a08"/><path d="M-108,100 L-88,-38 Q-84,-104 0,-104 Q84,-104 88,-38 L108,100 Z" fill="#f0b323" transform="translate(-6,-6)"/><rect x="-122" y="58" width="244" height="44" rx="12" fill="#c48a08"/><g fill="#c48a08"><circle cx="-44" cy="-36" r="9"/><circle cx="0" cy="-44" r="9"/><circle cx="44" cy="-36" r="9"/><circle cx="-62" cy="4" r="9"/><circle cx="-18" cy="0" r="9"/><circle cx="26" cy="0" r="9"/><circle cx="68" cy="4" r="9"/></g></g></svg>
<div class="lab">रोज़ का पानी ≈ 6,600 mL</div><div class="bar"></div><div class="sl"></div><div class="arrow">↑ 5 mL = 1 अंगुश्ताना</div>
<div class="num">99.92%</div>
<div class="title">ड्यून का सूट: <b>मुमकिन?</b></div>
<div class="chip"></div><div class="hand">nerdlogic.co</div></div></body></html>`;
fs.writeFileSync(path.join(here, 'cover.html'), html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(path.join(here, 'cover.html')).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
await p.screenshot({ path: path.join(here, 'cover.png') }); await b.close(); console.log('cover.png');
