// Cover: standalone composition (not a video frame). bun cover-build.mjs -> cover.html + cover.png (1080x1920; grid crop = y 240-1680)
import { chromium } from 'playwright'; import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const here = import.meta.dirname; const F = '../../../assets/fonts';
const prof = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(here, '../../../assets/brand/nerdlogic-profile.jpg')).toString('base64');
const ff = (fam, w, file, ur) => `@font-face{font-family:'${fam}';font-weight:${w};src:url('${F}/${file}') format('woff2');${ur?`unicode-range:${ur};`:''}font-display:block}`;
const DEV='U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF', LAT='U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC,U+2122,U+2212';
const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>
${ff('Baloo',800,'baloo-2/baloo-2-devanagari-800-normal.woff2',DEV)}${ff('Baloo',800,'baloo-2/baloo-2-latin-800-normal.woff2',LAT)}${ff('Anton',400,'anton/anton-latin-400-normal.woff2')}
html,body{margin:0}#c{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0d1230;font-family:Baloo,Anton,sans-serif}
.ring{position:absolute;border-radius:50%;border:6px solid #1c2658}
.moon{position:absolute;left:260px;top:450px;width:560px;height:560px;border-radius:50%;background:#fff4e2;box-shadow:0 0 0 28px #a9a4e8,0 0 0 34px #0d1230,0 0 0 64px #9fdcff}
.moon i{position:absolute;border-radius:50%;background:#e8d9bd}
.avg{position:absolute;left:290px;top:520px;width:500px;height:500px;border-radius:50%;border:10px dashed #0d1230;opacity:.55}
.num{position:absolute;left:0;right:0;top:1075px;text-align:center;font:400 300px/1 Anton;color:#ffc84a;letter-spacing:-4px;text-shadow:10px 10px 0 #05081c}
.title{position:absolute;left:90px;width:900px;top:1390px;text-align:center;white-space:nowrap;font:800 124px/1.05 Baloo;color:#f1f3f8}
.title b{background:#9fdcff;color:#0d1230;padding:0 24px;display:inline-block}
.tag{position:absolute;left:150px;top:380px;font:400 52px Anton;letter-spacing:.14em;color:#9fdcff}
.chip{position:absolute;left:800px;top:1545px;width:150px;height:150px;border-radius:50%;border:10px solid #b4f000;outline:6px solid #05081c;background:url(${prof}) center/cover}
</style></head><body><div id="c">
<div class="ring" style="left:-300px;top:200px;width:1680px;height:1680px"></div><div class="ring" style="left:-60px;top:440px;width:1200px;height:1200px"></div>
<div class="moon"><i style="left:120px;top:110px;width:170px;height:135px"></i><i style="left:340px;top:210px;width:135px;height:190px"></i><i style="left:190px;top:340px;width:160px;height:120px"></i><i style="left:390px;top:80px;width:70px;height:70px"></i></div>
<div class="num">+7.8%</div>
<div class="title">कितना <b>बड़ा</b> चाँद?</div>
<div class="chip"></div></div></body></html>`;
fs.writeFileSync(path.join(here, 'cover.html'), html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(path.join(here, 'cover.html')).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
await p.screenshot({ path: path.join(here, 'cover.png') }); await b.close(); console.log('cover.png');
