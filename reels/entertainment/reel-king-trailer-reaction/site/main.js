(function(){
var k=K,rrect=k.rrect,ctx=k.ctx,C=k.C,T=k.T,u=k.u,clamp=k.clamp,CX=k.CX,S=k.S,SC=k.SC,CLIPS=k.CLIPS,W=k.W,H=k.H,NS=k.NS;
window.__reelDurationSec=60; window.__ready=false;
var PAGES=[];
var SZ=44, MAXW=760, CAPF='Mukta', CAPW=700;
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
      T(tk[0],x,y0+li*60,{f:CAPF,w:CAPW,s:SZ,c:cur?C.ember:C.bone,sh:1,cap:1}); x+=w+sp;}); });
}
function chrome(t,n){
  if(n===NS) return;
  ctx.fillStyle=C.rose; ctx.beginPath(); ctx.arc(160,176,8,0,7); ctx.fill();
  T('KING · ट्रेलर रिएक्शन',182,176,{f:'Mukta',w:800,s:32,c:C.bone,sh:1,mw:420});
  // date plate (through-line object): 24 DEC ticket stub, blinking dot
  var bl=((t*1.2)%1)<.6; ctx.save(); ctx.fillStyle=C.ember; rrect(716,148,202,56,12); ctx.fill(); ctx.restore();
  T('24 DEC',817,178,{f:'Bebas',w:400,s:46,c:C.ink,a:'center',ls:3,mw:150}); if(bl){ ctx.fillStyle=C.ink; ctx.beginPath(); ctx.arc(738,176,6,0,7); ctx.fill(); }
  k.rec&&0;
  k.ledger(t,n);
}
function aiTag(n){ if(n===NS) return; T('AI VIDEO · ILLUSTRATIVE · NOT FROM THE FILM',150,230,{f:'Mukta',w:800,s:28,c:'#f4ecdc',sh:1,mw:768,ls:1}); }
function wipe(t){ // hard cut punctuation: a thin ember slab sweeps across each cut
  for(var i=1;i<S.length-1;i++){ var tb=S[i], p=u(t,tb-.05,.2); if(p>0&&p<1){ var x=-300+1700*p, w=180, sk=120;
    ctx.save(); ctx.fillStyle=C.ember; ctx.beginPath(); ctx.moveTo(x,0); ctx.lineTo(x+w,0); ctx.lineTo(x+w-sk,H); ctx.lineTo(x-sk,H); ctx.closePath(); ctx.fill(); ctx.fillStyle=C.rose; ctx.beginPath(); ctx.moveTo(x+w-50,0); ctx.lineTo(x+w,0); ctx.lineTo(x+w-sk,H); ctx.lineTo(x+w-sk-50,H); ctx.closePath(); ctx.fill(); ctx.restore(); } }
}
window.__seek=function(t){
  k.REC.length=0; k.CUR.rec=!!window.__rec; ctx.setTransform(1,0,0,1,0,0); ctx.globalAlpha=1; ctx.clearRect(0,0,W,H);
  var i=0; for(var q=0;q<NS;q++){ if(t>=S[q]-1e-6) i=q; } var n=i+1; k.CUR.shot=n; k.CUR.t=t; k.CUR.hot=null;
  k.CUR.dark=true; if(!CLIPS[n]) k.ground(t,C.ink); else k.scrim();
  SC[n](t,t-S[i]);
  chrome(t,n); captions(t); wipe(t); aiTag(n);
  ctx.clearRect(W-1,H-1,1,1); // keeps every PNG RGBA (a transparent corner pixel)
  window.__REC=k.REC;
};
var F=['400 40px Rozha','400 40px Bebas','700 40px Mukta','800 40px Mukta'];
Promise.all(F.map(function(f){return Promise.all([document.fonts.load(f,'आ₹अ'),document.fonts.load(f,'A1₹%')])})).then(function(){return window.__pimg.decode()}).then(function(){buildPages();window.__seek(0);window.__ready=true;});
})();
