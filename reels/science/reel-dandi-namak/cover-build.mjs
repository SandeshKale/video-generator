// Cover for reel-dandi-namak: standalone composition (never a video frame). Run: PW=/opt/node-tools/node_modules/playwright node cover-build.mjs
import { createRequire } from 'module'; import path from 'path'; import fs from 'fs'; import { fileURLToPath, pathToFileURL } from 'url';
const { chromium } = createRequire(import.meta.url)(process.env.PW || 'playwright');
const R = path.dirname(fileURLToPath(import.meta.url));
const b64 = f => fs.readFileSync(f).toString('base64');
const font = (n, f, w, st = 'normal') => `@font-face{font-family:${n};font-weight:${w};font-style:${st};src:url(data:font/woff2;base64,${b64(f)})}`;
const FD = path.resolve(R, '../../../assets/fonts/');
const prof = 'data:image/jpeg;base64,' + b64(R + '/site/profile.jpg');
const html = `<!DOCTYPE html><html><head><meta charset=utf-8><style>
${font('BD', FD + '/baloo-2/baloo-2-devanagari-800-normal.woff2', 800)}${font('BL', FD + '/baloo-2/baloo-2-latin-800-normal.woff2', 800)}${font('SE', FD + '/special-elite/special-elite-latin-400-normal.woff2', 400)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:#B5452B;overflow:hidden}
#c{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 55%,#C9573A 0,#B5452B 55%,#8F3420 100%);overflow:hidden}
canvas{position:absolute;left:0;top:0}
.t1{position:absolute;left:0;width:1080px;top:440px;text-align:center;font-family:BD,BL;font-weight:800;font-size:232px;line-height:1.05;color:#FBF8F0;text-shadow:0 10px 0 #1D1712,0 14px 40px rgba(0,0,0,.45)}
.t1 span{display:inline-block;background:#E3A93B;color:#1D1712;padding:0 34px;margin-top:8px;text-shadow:none;transform:rotate(-2deg);box-shadow:10px 10px 0 #1D1712}
.dt{position:absolute;left:0;width:1080px;top:1330px;text-align:center;font-family:SE;font-size:52px;letter-spacing:.08em;color:#FBF8F0;text-shadow:0 4px 0 #1D1712}
.chip{position:absolute;left:440px;top:1415px;width:200px;height:200px;border-radius:50%;border:10px solid #E3A93B;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.5);background:#1D1712}
.chip img{width:100%;height:100%;object-fit:cover}
.tag{position:absolute;left:0;width:1080px;top:300px;text-align:center;font-family:SE;font-size:46px;letter-spacing:.14em;color:#FBF8F0;text-shadow:0 4px 0 #1D1712}
.hd{position:absolute;left:0;width:1080px;top:1640px;text-align:center;font-family:BD,BL;font-weight:800;font-size:54px;color:#FBF8F0;text-shadow:0 5px 0 #1D1712}
</style></head><body><div id=c><canvas id=cv width=1080 height=1920></canvas>
<div class=t1>एक चुटकी<br><span>नमक</span></div>
<div class=tag>THE DANDI MARCH · 1930</div><div class=dt>ABOUT 385 KM · 24 DAYS</div><div class=chip><img src="${prof}"></div><div class=hd>nerdlogic.co</div></div>
<script>
const cv=document.getElementById('cv'),g=cv.getContext('2d');
function h(n){const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)}
// salt mound: thousands of outlined crystals piled in a dome, lit from the upper left
const cx=540,base=1250,W=760,Hh=360;
g.fillStyle='rgba(29,23,18,.35)';g.beginPath();g.ellipse(cx+20,base+14,W*.62,46,0,0,7);g.fill();
const pts=[];
for(let i=0;i<9000;i++){const u=(h(i*1.7)*2-1),vv=h(i*3.1);const top=Math.pow(1-u*u,.55)*Hh;const y=base-vv*top;const x=cx+u*W*.5*(1-.2*vv)+(h(i*5.3)-.5)*20;pts.push([x,y,vv,i])}
pts.sort((a,b)=>a[1]-b[1]);
for(const [x,y,v,i] of pts){const s=6+h(i*7.7)*11,rot=h(i*9.1)*3.14;const lit=Math.max(0,Math.min(1,.55+ (cx-x)/W*.35 + (1-v)*.0 + (h(i*2.2)-.5)*.3 + v*.15));
 const c=Math.round(222+33*lit);g.save();g.translate(x,y);g.rotate(rot);g.fillStyle='rgb('+c+','+(c-3)+','+(c-14)+')';g.strokeStyle='rgba(29,23,18,.3)';g.lineWidth=1.1;g.beginPath();g.rect(-s/2,-s/2*.8,s,s*.8);g.fill();g.stroke();g.restore()}
for(let k=0;k<70;k++){const u=(h(k*8.8)*2-1),vv=.15+h(k*6.6)*.8;const top=Math.pow(1-u*u,.55)*Hh;const x=cx+u*W*.5*(1-.2*vv),y=base-vv*top;g.save();g.translate(x,y);g.fillStyle='#FFFFFF';g.globalAlpha=.95;g.beginPath();const r=3+h(k*3.3)*4;g.moveTo(0,-r*2);g.lineTo(r*.5,-r*.5);g.lineTo(r*2,0);g.lineTo(r*.5,r*.5);g.lineTo(0,r*2);g.lineTo(-r*.5,r*.5);g.lineTo(-r*2,0);g.lineTo(-r*.5,-r*.5);g.closePath();g.fill();g.restore()}
// a pinch of salt falling from above the mound (gold-edged grains)
for(let k=0;k<12;k++){const x=cx+(h(k*4.1)-.5)*120+ (k%2?18:-18),y=base-Hh-14-k*7,s=9+h(k*2.9)*8;g.save();g.translate(x,y);g.rotate(h(k)*3);g.fillStyle='#FBF8F0';g.strokeStyle='#1D1712';g.lineWidth=2.5;g.fillRect(-s/2,-s/2,s,s);g.strokeRect(-s/2,-s/2,s,s);g.restore()}
</script></body></html>`;
fs.writeFileSync(R + '/cover.html', html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(R + '/cover.html').href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
await p.screenshot({ path: R + '/cover.png' }); await b.close(); console.log('cover.png');
