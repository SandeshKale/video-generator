// Cover: standalone composition (not a video frame). bun cover-build.mjs -> cover.html + cover.png (1080x1920; grid crop = y 240-1680)
// "Light Table": a transmitted slide of deep sea water cut by a prism spectrum, 4-word title, nerdlogic chip bottom-right (clear of the view badge).
import { chromium } from 'playwright'; import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url';
const here = import.meta.dirname; const F = '../../../assets/fonts';
const prof = 'data:image/jpeg;base64,' + fs.readFileSync(path.join(here, '../../../assets/brand/nerdlogic-profile.jpg')).toString('base64');
const ff = (fam, w, file) => `@font-face{font-family:'${fam}';font-weight:${w};src:url('${F}/${file}') format('woff2');font-display:block}`;
const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>
${ff('Anton',400,'anton/anton-latin-400-normal.woff2')}${ff('Yatra',400,'yatra-one/yatra-one-devanagari-400-normal.woff2')}${ff('YatraL',400,'yatra-one/yatra-one-latin-400-normal.woff2')}${ff('Chivo',700,'chivo-mono/chivo-mono-latin-700-normal.woff2')}
html,body{margin:0}#c{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(ellipse at 50% 38%,#f3f7fa 0,#e3ebf2 55%,#c9d6e2 100%);font-family:Anton,sans-serif}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(15,27,45,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(15,27,45,.05) 2px,transparent 2px);background-size:48px 48px}
.slide{position:absolute;left:130px;top:290px;width:820px;height:740px;border:14px solid #0b1424;box-shadow:0 30px 60px rgba(15,27,45,.4);overflow:hidden;background:linear-gradient(#bfe0f5 0,#e9f5fc 24%,#1d7fd8 25%,#0a4a8a 62%,#04224a 100%)}
.sun{position:absolute;left:600px;top:70px;width:100px;height:100px;border-radius:50%;background:#ffd25a;box-shadow:0 0 60px #ffd25a}
.beam{position:absolute;left:-60px;top:330px;width:560px;height:20px;background:linear-gradient(90deg,rgba(255,255,255,0),#fff);transform:rotate(-12deg);transform-origin:left center;filter:blur(1px)}
.spec{position:absolute;left:420px;top:285px;width:560px;height:150px;transform:rotate(10deg);transform-origin:left center;background:linear-gradient(180deg,#6a4cff 0 14%,#0a63d1 14% 28%,#19b6e3 28% 42%,#2fb36a 42% 57%,#f2c230 57% 71%,#ff8a1f 71% 86%,#e0362c 86% 100%);clip-path:polygon(0 38%,100% 0,100% 100%,0 62%);opacity:.95}
.prism{position:absolute;left:372px;top:262px;width:0;height:0;border-left:62px solid transparent;border-right:62px solid transparent;border-bottom:108px solid rgba(255,255,255,.88);filter:drop-shadow(0 10px 18px rgba(0,0,0,.35));transform:rotate(18deg)}
.mk{position:absolute;width:56px;height:56px;border:7px solid #0a63d1}
.t1{position:absolute;left:0;right:0;top:1118px;text-align:center;font:400 175px/1.1 Yatra,YatraL,Anton;color:#0f1b2d;letter-spacing:-2px}
.t1 b{background:#0a63d1;color:#f4f8fb;padding:0 24px;display:inline-block;font-weight:400}
.t2{position:absolute;left:0;right:0;top:1300px;text-align:center;font:400 175px/1.1 Yatra,YatraL,Anton;color:#0f1b2d}
.tag{position:absolute;left:110px;top:1000px;background:#ff8a1f;color:#0f1b2d;font:700 38px Chivo,monospace;padding:12px 24px;letter-spacing:2px}
.chip{position:absolute;left:790px;top:1500px;width:150px;height:150px;x:0;border-radius:50%;border:10px solid #b4f000;outline:7px solid #0f1b2d;background:url(${prof}) center/cover}
</style></head><body><div id="c"><div class="grid"></div>
<div class="slide"><div class="sun"></div><div class="beam"></div><div class="spec"></div><div class="prism"></div></div>
<div class="mk" style="left:100px;top:270px;border-right:0;border-bottom:0"></div><div class="mk" style="left:924px;top:270px;border-left:0;border-bottom:0"></div><div class="mk" style="left:100px;top:1040px;border-right:0;border-top:0"></div><div class="mk" style="left:924px;top:1040px;border-left:0;border-top:0"></div>
<div class="tag">1928 · 28 FEB</div>
<div class="t1">समुद्र <b>नीला</b></div><div class="t2">क्यों है?</div>
<div class="chip"></div></div></body></html>`;
fs.writeFileSync(path.join(here, 'cover.html'), html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(path.join(here, 'cover.html')).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
await p.screenshot({ path: path.join(here, 'cover.png') }); await b.close(); console.log('cover.png');
