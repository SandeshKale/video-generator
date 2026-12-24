// usage: bun tools/lint.mjs [step=0.25]  -> safe-zone / overlap lint of recorded text + card boxes at sampled times
import { chromium } from 'playwright'; import { pathToFileURL } from 'node:url'; import path from 'node:path';
const root = path.resolve(import.meta.dirname, '..'); const step = Number(process.argv[2]||.25);
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1920}});
await p.goto(pathToFileURL(path.join(root,'site/index.html')).href); await p.waitForFunction(()=>window.__ready===true);
await p.evaluate(()=>{window.__rec=true});
const SAFE={x0:150,x1:918,y0:140,y1:1536}; const found=new Map(); const cnt=new Map(); let n=0;
const S=await p.evaluate(()=>K.S);
for (let t=0;t<60;t+=step){
  const sh=S.findIndex((s,i)=>t>=s&&t<S[i+1]); const loc=t-S[sh];
  if(loc<.6 && t>.1) continue; // let entrance transients settle
  const R=await p.evaluate(t=>{window.__seek(t);return window.__REC.map(r=>Object.assign({},r))},t); n++;
  for(const r of R){
    if(r.ov) continue;
    if(r.x0<SAFE.x0-2||r.x1>SAFE.x1+14||r.y0<SAFE.y0-2||r.y1>SAFE.y1+2){ const key=`SAFE shot${r.shot} "${r.s}" ${r.k} yband${Math.round(r.y0/60)} (e.g. x${r.x0|0}-${r.x1|0} y${r.y0|0}-${r.y1|0})`; cnt.set(key,(cnt.get(key)||0)+1); if(!found.has(key)) found.set(key,t); }
  }
  const T=R.filter(r=>r.k==='t'&&!r.ov);
  for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i],c=T[j];
    const ox=Math.min(a.x1,c.x1)-Math.max(a.x0,c.x0), oy=Math.min(a.y1,c.y1)-Math.max(a.y0,c.y0);
    if(ox>6&&oy>10){const key=`TEXT-OVERLAP shot${a.shot} "${a.s}" x "${c.s}"`; if(!found.has(key)) found.set(key,t);} }
  const C=R.filter(r=>r.k==='card'&&!r.ov);
  for(const a of T){ if(a.y0>1300&&a.y1<1500) continue; for(const c of C){ // text partly overlapping a card edge it is not inside
    const inx=a.x0>=c.x0-4&&a.x1<=c.x1+4&&a.y0>=c.y0-6&&a.y1<=c.y1+6; const ox=Math.min(a.x1,c.x1)-Math.max(a.x0,c.x0), oy=Math.min(a.y1,c.y1)-Math.max(a.y0,c.y0);
    if(!inx&&ox>6&&oy>10){const key=`TEXT-CARD shot${a.shot} "${a.s}" crosses card x${c.x0|0}-${c.x1|0} y${c.y0|0}-${c.y1|0}`; if(!found.has(key)) found.set(key,t);} } }
  for(const r of R){ if(!r.cap&&!r.ov&&r.y1>1318&&r.y0<1492){ const key=`CAPBAND shot${r.shot} "${r.s}" ${r.k}`; cnt.set(key,(cnt.get(key)||0)+1); if(!found.has(key)) found.set(key,t);} }
  // caption band vs content
  const cap=T.filter(r=>r.y0>1300&&r.y1<1500&&r.s&&r.x0>=150); 
}
let nf=0; for(const [k,t] of found){ if((cnt.get(k)||1)<3 && k.startsWith('SAFE')) continue; nf++; console.log(`t=${t.toFixed(2)} x${cnt.get(k)||1}  ${k}`);} console.log(`samples=${n} findings=${nf}`);
await b.close();
