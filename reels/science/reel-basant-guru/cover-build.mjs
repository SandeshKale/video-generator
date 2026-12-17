// Cover for reel-basant-guru: standalone composition (never a video frame). Run: PW=/opt/node-tools/node_modules/playwright node cover-build.mjs
import { createRequire } from 'module'; import path from 'path'; import fs from 'fs'; import { fileURLToPath, pathToFileURL } from 'url';
const { chromium } = createRequire(import.meta.url)(process.env.PW || 'playwright');
const R = path.dirname(fileURLToPath(import.meta.url));
const b64 = f => fs.readFileSync(f).toString('base64');
const font = (n, f, w, st = 'normal') => `@font-face{font-family:${n};font-weight:${w};font-style:${st};src:url(data:font/woff2;base64,${b64(f)})}`;
const FD = path.resolve(R, '../../../assets/fonts/');
const prof = 'data:image/jpeg;base64,' + b64(R + '/site/profile.jpg');
const html = `<!DOCTYPE html><html><head><meta charset=utf-8><style>
${font('ND', FD + '/noto-sans-devanagari/noto-sans-devanagari-devanagari-700-normal.woff2', 700)}${font('IS', FD + '/instrument-serif/instrument-serif-latin-400-italic.woff2', 400, 'italic')}${font('GM', FD + '/geist-mono/geist-mono-latin-600-normal.woff2', 600)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:#070B1F;overflow:hidden}
#c{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,#16205a 0,#0a1030 48%,#070B1F 80%);overflow:hidden}
canvas{position:absolute;left:0;top:0}
.t1{position:absolute;left:0;width:1080px;top:1150px;white-space:nowrap;text-align:center;font-family:ND;font-weight:700;font-size:176px;line-height:1.3;color:#FFF2D2;text-shadow:0 10px 40px rgba(0,0,0,.7)}
.t1 span{color:#F4C20D}
.t2{position:absolute;left:0;width:1080px;top:1420px;text-align:center;font-family:GM;font-weight:600;font-size:40px;letter-spacing:.14em;color:#BFD9FF}
.dt{position:absolute;left:96px;top:292px;background:#F4C20D;color:#070B1F;font-family:GM;font-weight:600;font-size:38px;letter-spacing:.1em;padding:12px 26px}
.chip{position:absolute;left:810px;top:1560px;width:150px;height:150px;border-radius:50%;border:9px solid #F4C20D;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.5);background:#070B1F}
.chip img{width:100%;height:100%;object-fit:cover}
</style></head><body><div id=c><canvas id=cv width=1080 height=1920></canvas>
<div class=dt>10–11 FEB 2027</div>
<div class=t1><span>गुरु</span> आज रात</div>
<div class=t2>JUPITER · CLOSEST OF THE YEAR</div>
<div class=chip><img src="${prof}"></div></div>
<script>
const cv=document.getElementById('cv'),g=cv.getContext('2d');
function h(n){const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)}
for(let i=0;i<190;i++){const x=h(i*1.3)*1080,y=h(i*2.7+4)*1920,r=.6+h(i*5.1)*1.9;g.fillStyle='rgba(255,248,225,'+(.25+h(i*3.3)*.7).toFixed(2)+')';g.beginPath();g.arc(x,y,r,0,7);g.fill()}
// Jupiter: banded disc
const cx=540,cy=700,R0=330;
const gl=g.createRadialGradient(cx,cy,R0*.9,cx,cy,R0*1.5);gl.addColorStop(0,'rgba(232,119,63,.45)');gl.addColorStop(1,'rgba(232,119,63,0)');g.fillStyle=gl;g.beginPath();g.arc(cx,cy,R0*1.5,0,7);g.fill();
g.save();g.beginPath();g.arc(cx,cy,R0,0,7);g.clip();
const bands=[['#E9C9A0',0],['#C8683B',.09],['#F0D8B5',.17],['#B9552C',.27],['#E8B88A',.36],['#C26A3C',.46],['#F1DDBF',.55],['#B64F27',.66],['#E3B07F',.76],['#C46F42',.86],['#E9C9A0',1]];
for(let i=0;i<bands.length-1;i++){const y0=cy-R0+bands[i][1]*2*R0,y1=cy-R0+bands[i+1][1]*2*R0;const lg=g.createLinearGradient(0,y0,0,y1);lg.addColorStop(0,bands[i][0]);lg.addColorStop(1,bands[i+1][0]);g.fillStyle=lg;g.fillRect(cx-R0,y0,2*R0,y1-y0+1)}
for(let k=0;k<500;k++){const y=cy-R0+h(k*3.1)*2*R0,x=cx-R0+h(k*7.7)*2*R0,w=40+h(k*5.3)*160;g.fillStyle='rgba('+(h(k)>.5?'255,240,215':'120,50,25')+','+(.05+h(k*9.1)*.10).toFixed(2)+')';g.beginPath();g.ellipse(x,y,w,2+h(k*2.2)*5,0,0,7);g.fill()}
// Great Red Spot
g.fillStyle='rgba(170,60,35,.95)';g.beginPath();g.ellipse(cx+90,cy+120,72,46,0,0,7);g.fill();g.strokeStyle='rgba(240,200,160,.55)';g.lineWidth=7;g.beginPath();g.ellipse(cx+90,cy+120,86,58,0,0,7);g.stroke();
const sh=g.createRadialGradient(cx-110,cy-120,R0*.2,cx,cy,R0*1.05);sh.addColorStop(0,'rgba(255,255,255,.10)');sh.addColorStop(.6,'rgba(0,0,0,0)');sh.addColorStop(1,'rgba(5,8,25,.75)');g.fillStyle=sh;g.fillRect(cx-R0,cy-R0,2*R0,2*R0);
g.restore();
// four moons on a line + orbit ring with a small Earth (opposition cue)
[[-470,-4,'#BFD9FF',13],[-400,6,'#FFF2D2',11],[430,-2,'#F4C20D',12],[-500,18,'#9BE3B0',9]].forEach(m=>{g.fillStyle=m[2];g.shadowColor=m[2];g.shadowBlur=24;g.beginPath();g.arc(cx+m[0]*.98,cy+m[1]*1.0+0,m[3],0,7);g.fill();g.shadowBlur=0});
g.strokeStyle='rgba(244,194,13,.9)';g.lineWidth=5;g.setLineDash([2,14]);g.beginPath();g.ellipse(cx,cy,470,470,0,0,7);g.stroke();g.setLineDash([]);
g.fillStyle='#4FB3E8';g.strokeStyle='#fff';g.lineWidth=3;g.beginPath();g.arc(cx-470*Math.cos(.62),cy+470*Math.sin(.62),17,0,7);g.fill();g.stroke();
</script></body></html>`;
fs.writeFileSync(R + '/cover.html', html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(R + '/cover.html').href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
await p.screenshot({ path: R + '/cover.png' }); await b.close(); console.log('cover.png');
