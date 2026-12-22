// Cover: standalone composition (not a video frame). bun cover-build.mjs -> cover.html + cover.png (1080x1920; grid crop = y 240-1680)
import { chromium } from 'playwright'; import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const here = import.meta.dirname; const F = '../../../assets/fonts';
const prof = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(here, '../../../assets/brand/nerdlogic-profile.jpg')).toString('base64');
const ff = (fam, w, file, ur) => `@font-face{font-family:'${fam}';font-weight:${w};src:url('${F}/${file}') format('woff2');${ur?`unicode-range:${ur};`:''}font-display:block}`;
const DEV='U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF', LAT='U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC,U+2122,U+2212';
const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>
${ff('Khand',700,'khand/khand-devanagari-700-normal.woff2',DEV)}${ff('Khand',700,'khand/khand-latin-700-normal.woff2',LAT)}
${ff('Hind',600,'hind/hind-devanagari-600-normal.woff2',DEV)}${ff('Hind',600,'hind/hind-latin-600-normal.woff2',LAT)}
html,body{margin:0}#c{position:relative;width:1080px;height:1920px;overflow:hidden;background:#ffb21f;font-family:Khand,Hind,sans-serif}
.rules{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(16,32,27,.10) 0 3px,transparent 3px 64px)}
.glow{position:absolute;left:-200px;top:300px;width:1480px;height:1100px;background:radial-gradient(closest-side,rgba(255,244,205,.75),rgba(255,178,31,0));}
.slip{position:absolute;left:120px;top:500px;width:840px;height:560px;background:#f3ead2;border:7px solid #10201b;box-shadow:16px 16px 0 #04100d;transform:rotate(-4deg);clip-path:polygon(0 0,calc(100% - 64px) 0,100% 64px,100% 100%,0 100%)}
.slip:before{content:'';position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(16,32,27,.13) 0 2px,transparent 2px 70px)}
.slip:after{content:'';position:absolute;left:64px;top:0;bottom:0;width:3px;background:rgba(255,84,66,.45)}
.lab{position:absolute;left:110px;top:44px;font:600 54px Hind;color:#10201b}
.num{position:absolute;left:0;right:0;top:110px;text-align:center;font:700 250px/1 Khand;white-space:nowrap;color:#ff5442;letter-spacing:-4px;text-shadow:8px 8px 0 #10201b}
.sub{position:absolute;left:110px;bottom:40px;font:600 46px Hind;color:#40524b}
.title{position:absolute;left:90px;width:900px;top:1170px;background:#10201b;box-shadow:14px 14px 0 #04100d;padding:10px 0 30px;text-align:center;transform:rotate(1.5deg)}
.title span{display:block;font:700 170px/1.05 Khand;color:#f4eedc}.title b{color:#10201b;background:#ffb21f;padding:0 26px;display:inline-block;margin-top:8px}
.chip{position:absolute;left:790px;top:1520px;width:150px;height:150px;border-radius:50%;border:10px solid #b4f000;outline:6px solid #10201b;box-shadow:8px 8px 0 #04100d;background:url(${prof}) center/cover}
</style></head><body><div id="c"><div class="rules"></div><div class="glow"></div>
<div class="slip"><div class="num">+₹1,595</div><div class="sub">₹50 लाख · 20 साल</div></div>
<div class="title"><span>EMI कितनी</span><span><b>बढ़ेगी?</b></span></div>
<div class="chip"></div></div></body></html>`;
fs.writeFileSync(path.join(here, 'cover.html'), html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(path.join(here, 'cover.html')).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
await p.screenshot({ path: path.join(here, 'cover.png') }); await b.close(); console.log('cover.png');
