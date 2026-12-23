(function(){
var k=K,ctx=k.ctx,C=k.C,SP=k.SP,T=k.T,u=k.u,clamp=k.clamp,CX=k.CX,S=k.S,SC=k.SC,CLIPS=k.CLIPS,W=k.W,H=k.H,NS=k.NS;
window.__reelDurationSec=60; window.__ready=false;
var PAGES=[];
var SZ=44, MAXW=760, CAPF='Hind', CAPW=600;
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
        if(/[,।?.!:]$/.test(toks[j][0])&&(lines.length===2||j-i>=2)&&lines.length===(lines[1]&&lines[1].length?2:1)&&j-i>=3){ j++; break; }
      }
      if(j===i) j=i+1;
      if(lines.length===2&&lines[1].length===1&&lines[0].length>2){ lines[1].unshift(lines[0].pop()); }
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
    ln.forEach(function(ti){var tk=pg.toks[ti],w=k.measure(tk[0],CAPF,CAPW,SZ); var cur=t>=tk[1]&&t<tk[2];
      T(tk[0],x,y0+li*60,{f:CAPF,w:CAPW,s:SZ,c:cur?C.blue:C.ink,cap:1}); x+=w+sp;}); });
}
function openWipe(t){ var p=u(t,.0,.5); if(p>0&&p<1){ var x=-340+1760*p, w=300; ctx.save(); var g=ctx.createLinearGradient(x,0,x+w,0); SP.forEach(function(c,q){ g.addColorStop(q/6,c); }); ctx.globalAlpha=.9; ctx.fillStyle=g; ctx.beginPath(); ctx.moveTo(x+90,0); ctx.lineTo(x+w+90,0); ctx.lineTo(x+w-90,H); ctx.lineTo(x-90,H); ctx.closePath(); ctx.fill(); ctx.restore(); } }
function wipe(t){ // slide change: a spectrum band (violet to red) sweeps once across each cut
  for(var i=1;i<S.length-1;i++){ var tb=S[i], p=u(t,tb-.06,.22); if(p>0&&p<1){ var rev=(i%2===0); var x=rev?1420-1760*p:-340+1760*p, w=300;
    ctx.save(); var g=ctx.createLinearGradient(x,0,x+w,0); SP.forEach(function(c,q){ g.addColorStop(rev?1-q/6:q/6,c); }); ctx.globalAlpha=.95; ctx.fillStyle=g; ctx.beginPath(); ctx.moveTo(x+90,0); ctx.lineTo(x+w+90,0); ctx.lineTo(x+w-90,H); ctx.lineTo(x-90,H); ctx.closePath(); ctx.fill(); ctx.restore(); } }
}
window.__seek=function(t){
  k.REC.length=0; k.CUR.rec=!!window.__rec; ctx.setTransform(1,0,0,1,0,0); ctx.globalAlpha=1; ctx.clearRect(0,0,W,H);
  var i=0; for(var q=0;q<NS;q++){ if(t>=S[q]-1e-6) i=q; } var n=i+1; k.CUR.shot=n; k.CUR.t=t;
  k.sweepBand(t);
  SC[n](t,t-S[i]);
  k.eyebrow(t,n); if(n<NS) k.rail(t); captions(t); wipe(t); openWipe(t);
  ctx.clearRect(W-1,H-1,1,1);
  window.__REC=k.REC;
};
var F=['400 40px Yatra','500 40px Chivo','700 40px Chivo','500 40px Hind','600 40px Hind'];
Promise.all(F.map(function(f){return Promise.all([document.fonts.load(f,'आ₹अ'),document.fonts.load(f,'A1₹%')])})).then(function(){return window.__pimg.decode()}).then(function(){buildPages();window.__seek(0);window.__ready=true;});
})();
