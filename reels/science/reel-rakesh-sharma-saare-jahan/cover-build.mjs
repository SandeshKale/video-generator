// Standalone cover for reel-rakesh-sharma-saare-jahan: a drafted helmet visor holding a real NASA Blue Marble globe (India turned to camera), 4 words.
// Layout follows the April cover pack (badge y262-352, hero y420-1080, title block y1110-1470, logo chip centre 900,1565).  Run: bun cover-build.mjs  (needs a local http server for the texture: it starts its own)
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const { chromium } = await import(process.env.PW || 'playwright');
const D = path.dirname(new URL(import.meta.url).pathname);
const srv = http.createServer((q, r) => { const f = path.join(D, decodeURIComponent(q.url.split('?')[0]).replace(/^\//, '')); fs.readFile(f, (e, b) => { if (e) { r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': f.endsWith('.html') ? 'text/html; charset=utf-8' : f.endsWith('.jpg') ? 'image/jpeg' : f.endsWith('.woff2') ? 'font/woff2' : 'application/octet-stream' }); r.end(b); } }); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const port = srv.address().port;
const html = `<!doctype html><meta charset=utf-8><style>
@font-face{font-family:Hd;font-weight:800;font-display:block;src:url(cover-assets/mukta-devanagari-800-normal.woff2);unicode-range:U+0900-097F}
@font-face{font-family:Hd;font-weight:800;font-display:block;src:url(cover-assets/anton-latin-400-normal.woff2);unicode-range:U+0020-007F}
@font-face{font-family:Lb;font-weight:600;font-display:block;src:url(cover-assets/hind-devanagari-600-normal.woff2)}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#12306e;font-family:Hd,Lb}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(231,240,249,.10) 2px,transparent 2px),linear-gradient(90deg,rgba(231,240,249,.10) 2px,transparent 2px),linear-gradient(rgba(231,240,249,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(231,240,249,.05) 1px,transparent 1px);background-size:120px 120px,120px 120px,24px 24px,24px 24px}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse at 46% 36%,rgba(60,110,200,.35),rgba(10,24,70,.55) 70%)}
.badge{position:absolute;left:90px;top:262px;width:330px;height:80px;border-radius:45px;background:rgba(0,0,0,.6);color:#fff;font:700 36px/80px Lb,Hd;text-align:center}
canvas{position:absolute}svg{position:absolute;left:0;top:0}
.tb{position:absolute;left:90px;top:1110px;width:810px;height:360px;background:#0B1E3F;border:4px solid #E7F0F9;display:flex;align-items:center;justify-content:center;text-align:center;color:#FFF6E5}
.tb div{font:800 150px/1.14 Hd;letter-spacing:0}
.chip{position:absolute;left:826px;top:1491px;width:148px;height:148px;border-radius:50%;border:6px solid #FF9933;overflow:hidden;background:#0D1116}.chip img{width:100%;height:100%}
.stamp{position:absolute;left:640px;top:340px;padding:10px 20px;border:8px solid #D8352A;color:#D8352A;font:800 64px/1 Hd;transform:rotate(-8deg);background:rgba(231,240,249,.92)}
</style><div class=grid></div><div class=vig></div>
<canvas id=cv width=620 height=620 style="left:200px;top:460px;width:620px;height:620px"></canvas>
<svg width=1080 height=1920 id=sv></svg>
<div class=badge>ड्रॉइंग · NASA इमेज</div>
<div class=tb><div>सारे जहाँ<br>से अच्छा</div></div>
<div class=chip><img src=cover-assets/nerdlogic-profile.jpg></div>
<script>
const IND=[[68.2,23.7],[70,21],[72.8,19],[73.5,15.5],[74.8,12.5],[76.3,9.5],[77.5,8.1],[78.2,8.9],[80.3,13.2],[80.2,15.8],[82.3,16.7],[85,19.7],[87,21.5],[89,22],[88.5,25.5],[92,25.5],[93.2,26.5],[92,28],[88,27.5],[84,28.5],[80.3,30.2],[78.5,32.5],[77,35],[74.5,34.5],[74,32],[71,28],[69.5,26.5]];
const im=new Image();im.onload=()=>{const c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;const x=c.getContext('2d');x.drawImage(im,0,0);const d=x.getImageData(0,0,c.width,c.height).data,tw=c.width,th=c.height;
 const cv=document.getElementById('cv'),g=cv.getContext('2d'),W=620,R=238,out=g.createImageData(W,W),od=out.data,lon0=78,lat0=24,sl=Math.sin(lat0*Math.PI/180),cl=Math.cos(lat0*Math.PI/180);
 for(let y=0;y<W;y++)for(let x2=0;x2<W;x2++){const nx=(x2-W/2)/R,ny=(W/2-y)/R,r2=nx*nx+ny*ny,o=(y*W+x2)*4;if(r2>1){continue}const nz=Math.sqrt(1-r2),y1=ny*cl+nz*sl,z1=nz*cl-ny*sl,lat=Math.asin(y1),lon=lon0*Math.PI/180+Math.atan2(nx,z1);const fu=((lon/(2*Math.PI)+.5)%1+1)%1*tw,fv=(.5-lat/Math.PI)*th,xi=Math.min(tw-1,Math.floor(fu)),yi=Math.min(th-1,Math.floor(fv)),i=(yi*tw+xi)*4,k=1.1*(.45+.55*Math.pow(nz,.6));for(let q=0;q<3;q++)od[o+q]=Math.min(255,d[i+q]*k);od[o+3]=255}
 g.putImageData(out,0,0);
 const P=(lo,la)=>{const a=lo*Math.PI/180,b=la*Math.PI/180,l0=lon0*Math.PI/180,p0=lat0*Math.PI/180;const X=Math.cos(b)*Math.sin(a-l0),Y=Math.cos(p0)*Math.sin(b)-Math.sin(p0)*Math.cos(b)*Math.cos(a-l0);return[510+X*R,770-Y*R]};
 const sv=document.getElementById('sv'),NS='http://www.w3.org/2000/svg';const el=(t,a)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);sv.appendChild(e);return e};
 // helmet visor drawn around the globe
 el('path',{d:'M510,420 Q850,420 880,780 Q892,1010 700,1090 H320 Q130,1010 140,780 Q170,420 510,420Z',fill:'none',stroke:'#E7F0F9','stroke-width':9,'stroke-linejoin':'round'});
 el('path',{d:'M215,640 Q215,520 400,520 H620 Q805,530 805,690 V900 Q805,1020 650,1020 H370 Q215,1020 215,880Z',fill:'rgba(5,16,50,.25)',stroke:'#E7F0F9','stroke-width':6});
 el('path',{d:'M250,600 Q290,545 400,548 H560',fill:'none',stroke:'#E7F0F9','stroke-width':3,opacity:.7});
 el('circle',{cx:690,cy:600,r:7,fill:'#E7F0F9'});
 el('path',{d:IND.map((q,i)=>(i?'L':'M')+P(q[0],q[1]).map(v=>v.toFixed(1)).join(',')).join('')+'Z',fill:'none',stroke:'#E7F0F9','stroke-width':5,'stroke-linejoin':'round'});
 document.body.dataset.ok=1};im.src='cover-assets/bluemarble2k.jpg';
</script>`;
fs.writeFileSync(path.join(D, 'cover.html'), html);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(`http://127.0.0.1:${port}/cover.html`); await p.waitForFunction('document.body.dataset.ok==="1"', null, { timeout: 60000 }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
await p.screenshot({ path: path.join(D, 'cover.png') }); await b.close(); srv.close(); console.log('cover.png');
