(function(){
var k=K,ctx=k.ctx,C=k.C,T=k.T,u=k.u,clamp=k.clamp,CX=k.CX,S=k.S,SC=k.SC,CLIPS=k.CLIPS,W=k.W,H=k.H,NS=k.NS;
window.__reelDurationSec=60; window.__ready=false;
var PAGES=[];
var SZ=46, MAXW=760, CAPF='Mukta', CAPW=700;
function buildPages(){
  TL.sentences.forEach(function(s){
    var toks=s.toks.map(function(x){ return x; }), i=0;
    while(i<toks.length){
      var lines=[[]],w=0,j=i;
      for(;j<toks.length;j++){
        var tw=k.measure(toks[j][0],CAPF,CAPW,SZ), sp=k.measure(' ',CAPF,CAPW,SZ); var cur=lines[lines.length-1];
        var need=(cur.length?sp:0)+tw;
        if(w+need>MAXW&&cur.length){ if(lines.length===2) break; lines.push([]); w=0; cur=lines[1]; need=tw; }
        cur.push(j); w+=need;
        if(/[,।?.!]$/.test(toks[j][0])&&(lines.length===2||j-i>=2)&&lines.length===(lines[1]&&lines[1].length?2:1)&&j-i>=3){ j++; break; }
      }
      if(j===i) j=i+1;
      PAGES.push({toks:toks.slice(i,j),lines:lines.filter(function(l){return l.length}).map(function(l){return l.map(function(x){return x-i})}),a:toks[i][1],b:toks[j-1][2]});
      i=j;
    }
  });
  PAGES.forEach(function(p,i){var nx=PAGES[i+1]; p.end=Math.min(nx?nx.a:99,p.b+.35); });
}
function captions(t){
  var pg=null; for(var i=0;i<PAGES.length;i++){ if(t>=PAGES[i].a-.05&&t<PAGES[i].end){pg=PAGES[i];} } if(!pg) return;
  var sp=k.measure(' ',CAPF,CAPW,SZ), n=pg.lines.length, y0=1395-(n-1)*30;
  pg.lines.forEach(function(ln,li){
    var tw=0; ln.forEach(function(ti,q){tw+=k.measure(pg.toks[ti][0],CAPF,CAPW,SZ)+(q?sp:0)}); var x=CX-tw/2;
    ln.forEach(function(ti){var tk=pg.toks[ti],w=k.measure(tk[0],CAPF,CAPW,SZ); var cur=t>=tk[1]&&t<tk[2]; var past=t>=tk[2];
      var dkc=k.CUR.dark; T(tk[0],x,y0+li*60,{f:CAPF,w:CAPW,s:SZ,c:cur?(dkc?C.gold:C.orangeS):(dkc?C.text:C.ink),sh:dkc,cap:1}); x+=w+sp;}); });
}
function chrome(t,n){
  if(n===NS) return; var dkc=k.CUR.dark;
  ctx.fillStyle=dkc?C.gold:C.orange; ctx.beginPath(); ctx.arc(160,174,8,0,7); ctx.fill();
  T('ड्यून स्टिलसूट · पानी का हिसाब',182,174,{f:'Mukta',w:800,s:30,c:dkc?C.text:C.ink,sh:dkc,mw:600});
  if(CLIPS[n]) T('AI VIDEO · ILLUSTRATIVE',918,174,{f:'AZ',w:700,s:22,mw:330,c:'rgba(251,243,223,.95)',a:'right',sh:1});
  else T('हमारा मॉडल · हिसाब',918,174,{f:'Mukta',w:800,s:24,mw:300,c:C.inkS,a:'right'});
  if(n>=2&&n!==6) k.ribbon(t,k.RBM,k.CUR.hot,dkc);
}
function wipe(t){ // sand-paper slab: a gold band with an ink edge sweeps across the cut
  for(var i=1;i<S.length-1;i++){ var tb=S[i], p=u(t,tb-.11,.26); if(p>0&&p<1){ var x=-420+1920*p, w=300, sk=170;
    ctx.save(); ctx.fillStyle=C.gold; ctx.beginPath(); ctx.moveTo(x,0); ctx.lineTo(x+w,0); ctx.lineTo(x+w-sk,H); ctx.lineTo(x-sk,H); ctx.closePath(); ctx.fill(); ctx.fillStyle=C.ink; ctx.beginPath(); ctx.moveTo(x+w-70,0); ctx.lineTo(x+w,0); ctx.lineTo(x+w-sk,H); ctx.lineTo(x+w-sk-70,H); ctx.closePath(); ctx.fill(); ctx.restore(); } }
}
window.__seek=function(t){
  k.REC.length=0; k.CUR.rec=!!window.__rec; ctx.setTransform(1,0,0,1,0,0); ctx.globalAlpha=1; ctx.clearRect(0,0,W,H);
  var i=0; for(var q=0;q<NS;q++){ if(t>=S[q]-1e-6) i=q; } var n=i+1; k.CUR.shot=n; k.CUR.t=t; k.CUR.hot=null;
  k.CUR.dark=!!CLIPS[n]||n===NS; if(!CLIPS[n]) k.ground(t,n===NS?C.dark:null); else k.scrim();
  SC[n](t,t-S[i]);
  chrome(t,n); captions(t); wipe(t);
  ctx.clearRect(W-1,H-1,1,1); // keeps every PNG RGBA (a transparent corner pixel)
  window.__REC=k.REC;
};
var F=['400 40px Yatra','600 40px Teko','700 40px Teko','700 40px Mukta','800 40px Mukta','500 40px AZ','700 40px AZ'];
Promise.all(F.map(function(f){return Promise.all([document.fonts.load(f,'आ₹अ'),document.fonts.load(f,'A1₹%')])})).then(function(){return window.__pimg.decode()}).then(function(){buildPages();window.__seek(0);window.__ready=true;});
})();
