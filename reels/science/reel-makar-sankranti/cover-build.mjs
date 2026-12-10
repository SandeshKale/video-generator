// Standalone cover for reel-makar-sankranti: a calendar leaf with 14 struck out and a giant 15. 1080x1920, grid-safe zone y240-1680.
import { chromium } from 'playwright'; import fs from 'node:fs'; import path from 'node:path';
const D = path.dirname(new URL(import.meta.url).pathname);
const html = `<!doctype html><meta charset=utf-8><style>
@font-face{font-family:Anton;src:url(cover-assets/anton.woff2)}
@font-face{font-family:Rozha;src:url(cover-assets/rozha-one-devanagari-400-normal.woff2)}
@font-face{font-family:NotoD;font-weight:700;src:url(cover-assets/noto-sans-devanagari-devanagari-700-normal.woff2)}
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#F0A500;font-family:NotoD}
.rays{position:absolute;inset:-400px;background:repeating-conic-gradient(from 0deg at 540px 1100px,rgba(255,246,224,.20) 0 6deg,rgba(255,246,224,0) 6deg 12deg)}
.sheet{position:absolute;left:130px;top:470px;width:820px;height:760px;background:#FFF6E0;border:10px solid #3B1511;box-shadow:24px 24px 0 #D8351B}
.hdr{position:absolute;left:0;top:0;right:0;height:120px;background:#D8351B;border-bottom:10px solid #3B1511;color:#FFF6E0;font:400 72px/110px Rozha;text-align:center;letter-spacing:1px}
.ring{position:absolute;top:-40px;width:34px;height:80px;border-radius:17px;background:#3B1511}
.n14{position:absolute;left:40px;top:200px;font:400 280px/1 Anton;color:#3B1511;opacity:.55}
.slash{position:absolute;left:18px;top:345px;width:300px;height:22px;background:#1E2A63;transform:rotate(-24deg);border-radius:11px}
.n15{position:absolute;left:290px;top:150px;font:400 540px/1 Anton;color:#D8351B;text-shadow:12px 12px 0 #3B1511;letter-spacing:-6px}
.circ{position:absolute;left:300px;top:240px;width:470px;height:520px;border:20px solid #1E2A63;border-radius:50%;transform:rotate(-8deg);opacity:0}
.ttl{position:absolute;left:90px;top:1250px;width:900px;z-index:2;background:#3B1511;color:#FFF6E0;font:700 104px/1.22 NotoD;text-align:center;padding:22px 20px 30px;border:10px solid #3B1511;box-shadow:16px 16px 0 #1E2A63}
.ttl b{color:#F0A500;font-weight:400}
.face{position:absolute;left:780px;top:1000px;width:200px;height:200px;border-radius:50%;overflow:hidden;border:10px solid #3B1511;box-shadow:0 0 0 8px #F0A500,10px 10px 0 8px #D8351B;z-index:3}
.face img{width:100%;height:100%;object-fit:cover}
.sun{position:absolute;left:760px;top:520px;width:120px;height:120px;border-radius:50%;background:#F0A500;border:8px solid #3B1511;z-index:2}
</style>
<div class=rays></div>
<div class=sheet><div class=ring style="left:150px"></div><div class=ring style="left:636px"></div>
<div class=hdr>जनवरी 2027</div><div class=n14>14</div><div class=slash></div><div class=n15>15</div></div>
<div class=ttl>संक्रांति <b>14</b> नहीं,<br>पंद्रह को!</div>
<div class=face><img src="cover-assets/profile.jpg"></div>`;
fs.writeFileSync(D + '/cover.html', html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + D + '/cover.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
await p.screenshot({ path: D + '/cover.png' }); await b.close(); console.log('cover.png');
