// Cover for reel-meerut-1857: standalone composition (never a video frame). Run: PW=/opt/node-tools/node_modules/playwright node cover-build.mjs
import { createRequire } from 'module'; import path from 'path'; import fs from 'fs'; import { fileURLToPath } from 'url';
const { chromium } = createRequire(import.meta.url)(process.env.PW || 'playwright');
const R = path.dirname(fileURLToPath(import.meta.url));
const b64 = f => fs.readFileSync(f).toString('base64');
const font = (n, f, w) => `@font-face{font-family:${n};font-weight:${w};src:url(data:font/woff2;base64,${b64(f)})}`;
const FD = path.resolve(R, '../../../assets/fonts/');
const prof = 'data:image/jpeg;base64,' + b64(R + '/site/profile.jpg');
const html = `<!DOCTYPE html><html><head><meta charset=utf-8><style>
${font('BD', FD + '/baloo-2/baloo-2-devanagari-800-normal.woff2', 800)}${font('BS', FD + '/big-shoulders-display/big-shoulders-display-latin-800-normal.woff2', 800)}${font('CP', FD + '/courier-prime/courier-prime-latin-700-normal.woff2', 700)}${font('IN', FD + '/inter/inter-latin-800-normal.woff2', 800)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:#150C0C;overflow:hidden}
#c{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 52%,#5a2418 0,#2a1210 52%,#150C0C 100%);overflow:hidden}
canvas{position:absolute;left:0;top:0}
.t1{position:absolute;left:0;width:1080px;top:250px;text-align:center;font-family:BD,BS;font-weight:800;font-size:230px;line-height:1.05;color:#FBF3E2;text-shadow:0 10px 0 #150C0C,0 14px 34px rgba(0,0,0,.7)}
.t1 span{display:inline-block;background:#D2A93F;color:#1A1210;padding:0 36px;margin-top:6px;text-shadow:none;transform:rotate(-2deg);box-shadow:10px 10px 0 #150C0C}
.dt{position:absolute;left:0;width:1080px;top:1375px;text-align:center;font-family:CP;font-size:50px;letter-spacing:.1em;color:#FBF3E2;text-shadow:0 4px 0 #150C0C}
.tag{position:absolute;left:0;width:1080px;top:150px;text-align:center;font-family:CP;font-size:42px;letter-spacing:.14em;color:#D2A93F;text-shadow:0 4px 0 #150C0C}
.chip{position:absolute;left:445px;top:1450px;width:190px;height:190px;border-radius:50%;border:10px solid #D2A93F;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.55);background:#150C0C}
.chip img{width:100%;height:100%;object-fit:cover}
.hd{position:absolute;left:0;width:1080px;top:1655px;text-align:center;font-family:BS;font-weight:800;font-size:58px;color:#FBF3E2;text-shadow:0 5px 0 #150C0C}
</style></head><body><div id=c><canvas id=cv width=1080 height=1920></canvas>
<div class=tag>MEERUT · 1857</div><div class=t1>एक<br><span>कारतूस</span></div>
<div class=dt>85 SOLDIERS · 1 EVENING</div><div class=chip><img src="${prof}"></div><div class=hd>nerdlogic.co</div></div>
<script>
const g=document.getElementById('cv').getContext('2d');
function h(n){const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)}
// formation of 85 dots (khaki), five stepping forward in brass, behind a tilted paper cartridge
const COLS=17,DX=40,X0=(1080-(COLS-1)*DX)/2,Y0=1215;
for(let i=0;i<85;i++){const c=i%COLS,r=(i/COLS)|0;let x=X0+c*DX,y=Y0+r*DX*.8;const five=(r==0&&c>=6&&c<=10);if(five)y-=26;g.fillStyle=five?'#D2A93F':'rgba(142,155,82,.9)';g.strokeStyle='rgba(21,12,12,.7)';g.lineWidth=3;g.beginPath();g.arc(x,y,12.5,0,7);g.fill();g.stroke()}
// the cartridge: paper cylinder with ring bands, twisted tip, thread, brass glow
g.save();g.translate(540,985);g.rotate(-.3);
const gl=g.createRadialGradient(0,0,20,0,0,420);gl.addColorStop(0,'rgba(210,169,63,.38)');gl.addColorStop(1,'rgba(210,169,63,0)');g.fillStyle=gl;g.fillRect(-440,-440,880,880);
const W=112,L=330;const gr=g.createLinearGradient(-W,0,W,0);gr.addColorStop(0,'#a8946a');gr.addColorStop(.35,'#e3d3aa');gr.addColorStop(.7,'#cdb98e');gr.addColorStop(1,'#8a7650');
g.fillStyle=gr;g.strokeStyle='#150C0C';g.lineWidth=7;g.beginPath();g.moveTo(-W,-L/2);g.lineTo(-W,L/2);g.quadraticCurveTo(0,L/2+46,W,L/2);g.lineTo(W,-L/2);g.quadraticCurveTo(0,-L/2-36,-W,-L/2);g.closePath();g.fill();g.stroke();
for(let i=0;i<900;i++){g.fillStyle='rgba(90,60,30,'+(.05+h(i)*.1)+')';g.fillRect(-W+h(i*2)*2*W,-L/2+h(i*5)*L,1+h(i*7)*3,1+h(i*11)*9)}
g.strokeStyle='rgba(80,50,30,.6)';g.lineWidth=4;[-70,-25,22].forEach(y=>{g.beginPath();g.moveTo(-W,y);g.quadraticCurveTo(0,y+22,W,y);g.stroke()});
g.fillStyle='#cdb98e';g.strokeStyle='#150C0C';g.lineWidth=6;g.beginPath();g.moveTo(-46,-L/2-10);g.lineTo(-14,-L/2-92);g.lineTo(20,-L/2-74);g.lineTo(46,-L/2-10);g.closePath();g.fill();g.stroke();
g.strokeStyle='#7a3b22';g.lineWidth=9;g.beginPath();g.ellipse(0,-L/2-5,50,13,0,0,7);g.stroke();
g.restore();
// embers rising from the tip
for(let k=0;k<60;k++){const x=470+(h(k*3.1)-.5)*240,y=760-h(k*5.7)*120;g.fillStyle='rgba('+(240-h(k)*40|0)+','+(150-h(k*2)*70|0)+',50,'+(.25+h(k*9)*.6)+')';g.beginPath();g.arc(x,y,2+h(k*7)*5,0,7);g.fill()}
</script></body></html>`;
fs.writeFileSync(R + '/cover.html', html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + R + '/cover.html'); await p.waitForTimeout(1200); await p.screenshot({ path: R + '/cover.png' }); await b.close(); console.log('cover.png');
