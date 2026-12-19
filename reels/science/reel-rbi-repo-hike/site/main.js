(function(){
var k=K,ctx=k.ctx,C=k.C,T=k.T,u=k.u,clamp=k.clamp,CX=k.CX,S=k.S,SC=k.SC,CLIPS=k.CLIPS,W=k.W,H=k.H;
window.__reelDurationSec=60; window.__ready=false;
var PAGES=[];
function buildPages(){
  var SZ=54, MAXW=760;
  TL.sentences.forEach(function(s){
    var toks=s.toks, i=0;
    while(i<toks.length){
      var lines=[[]],w=0,j=i;
      for(;j<toks.length;j++){
        var tw=k.measure(toks[j][0],'Hind',600,SZ), sp=k.measure(' ','Hind',600,SZ); var cur=lines[lines.length-1];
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
  if(t>=57.5) return;
  var pg=null; for(var i=0;i<PAGES.length;i++){ if(t>=PAGES[i].a-.05&&t<PAGES[i].end){pg=PAGES[i];} } if(!pg) return;
  var SZ=54, sp=k.measure(' ','Hind',600,SZ), n=pg.lines.length, y0=1395-(n-1)*33;
  pg.lines.forEach(function(ln,li){
    var tw=0; ln.forEach(function(ti,q){tw+=k.measure(pg.toks[ti][0],'Hind',600,SZ)+(q?sp:0)}); var x=CX-tw/2;
    ln.forEach(function(ti){var tk=pg.toks[ti],w=k.measure(tk[0],'Hind',600,SZ); var cur=t>=tk[1]&&t<tk[2]; var past=t>=tk[2];
      T(tk[0],x,y0+li*66,{f:'Hind',w:600,s:SZ,c:cur?C.amber:(past?C.text:'rgba(244,238,220,.58)'),sh:1,cap:1}); x+=w+sp;}); });
}
function chrome(t,n){
  if(n===24) return;
  var a=clamp(u(t,.0,.01));
  ctx.fillStyle=C.amber; ctx.beginPath(); ctx.arc(160,174,8,0,7); ctx.fill();
  T('RBI · 4 दिसंबर 2026',182,174,{f:'Hind',w:600,s:32,c:C.text,sh:1,mw:420});
  var fl=u(t,9.62,.5); var v=t<9.62?'5.50%':'6.00%';
  ctx.save(); if(fl>0&&fl<1){ctx.globalAlpha=1;}
  T('REPO '+v,918,174,{f:'JBM',w:700,s:32,c:t<9.62?C.muted:C.amber,a:'right',sh:1}); ctx.restore();
  if(CLIPS[n]) T('AI VIDEO · ILLUSTRATIVE',918,216,{f:'JBM',w:700,s:32,c:'rgba(244,238,220,.95)',a:'right',sh:1});
}
function wipe(t){
  for(var i=1;i<S.length-1;i++){ var tb=S[i], p=u(t,tb-.11,.26); if(p>0&&p<1){ var x=-420+1920*p, w=300, sk=170;
    ctx.save(); ctx.fillStyle=C.amber; ctx.strokeStyle=C.ink; ctx.lineWidth=6; ctx.beginPath(); ctx.moveTo(x,0); ctx.lineTo(x+w,0); ctx.lineTo(x+w-sk,H); ctx.lineTo(x-sk,H); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore(); } }
}
window.__seek=function(t){
  k.REC.length=0; k.CUR.rec=!!window.__rec; ctx.setTransform(1,0,0,1,0,0); ctx.globalAlpha=1; ctx.clearRect(0,0,W,H);
  var i=0; for(var q=0;q<24;q++){ if(t>=S[q]-1e-6) i=q; } var n=i+1; k.CUR.shot=n; k.CUR.t=t;
  if(!CLIPS[n]) k.ground(t,n===24?'#06130f':null); else k.scrim();
  SC[n](t,t-S[i]);
  chrome(t,n); captions(t); wipe(t);
  ctx.clearRect(W-1,H-1,1,1); // keeps every PNG RGBA (a transparent corner pixel)
  window.__REC=k.REC;
};
var F=['700 40px Khand','600 40px Khand','600 40px Hind','500 40px Hind','700 40px JBM','500 40px JBM'];
Promise.all(F.map(function(f){return Promise.all([document.fonts.load(f,'आ₹अ'),document.fonts.load(f,'A1₹%')])})).then(function(){return window.__pimg.decode()}).then(function(){buildPages();window.__seek(0);window.__ready=true;});
})();
