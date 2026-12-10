// usage: bun tools/extent.mjs -> per-MG-shot content bbox (excl. ticker/caption/chrome) at settled time
import { chromium } from 'playwright'; import { pathToFileURL } from 'node:url'; import path from 'node:path';
const root = path.resolve(import.meta.dirname, '..');
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1920}});
await p.goto(pathToFileURL(path.join(root,'site/index.html')).href); await p.waitForFunction(()=>window.__ready===true);
await p.evaluate(()=>{window.__rec=true});
const S=await p.evaluate(()=>K.S), CL=await p.evaluate(()=>Object.keys(K.CLIPS).map(Number));
for(let n=1;n<=24;n++){ if(CL.includes(n)) continue;
  const t=S[n]-0.35; const R=await p.evaluate(t=>{window.__seek(t);return window.__REC.map(r=>Object.assign({},r))},t);
  const c=R.filter(r=>!r.cap&&r.y0>=200&&!(r.y0>1190&&r.y1<1290)&&r.y0<1300&&r.shot===n&&r.x1-r.x0<1000);
  if(!c.length){console.log(n,'none');continue;}
  console.log(n,'y',Math.min(...c.map(r=>r.y0))|0,Math.max(...c.map(r=>r.y1))|0,'x',Math.min(...c.map(r=>r.x0))|0,Math.max(...c.map(r=>r.x1))|0);
}
await b.close();
