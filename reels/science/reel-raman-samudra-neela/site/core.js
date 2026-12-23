// Core helpers: "Light Table" identity (backlit table, ink type, spectrum rail). Easing, text/shape primitives, bounding-box recorder for the lint.
(function(){
var W=1080,H=1920,CX=534;
var cv=document.getElementById('c'),ctx=cv.getContext('2d');
var C={table:'#e8eef3',table2:'#cfd9e2',ink:'#0f1b2d',ink2:'#22344f',blue:'#0a63d1',blueS:'#074a9e',cyan:'#19b6e3',red:'#e0362c',redS:'#a8251d',amber:'#ff8a1f',amberS:'#c66205',violet:'#6a4cff',green:'#2fb36a',yellow:'#f2c230',slate:'#5f7189',paper:'#fbfaf5',paperS:'#e3dfd0',white:'#f7fafc',lime:'#b4f000',dark:'#0b1424'};
var SP=[C.violet,C.blue,C.cyan,C.green,C.yellow,C.amber,C.red];
var clamp=function(x,a,b){a=a==null?0:a;b=b==null?1:b;return Math.min(b,Math.max(a,x))};
var u=function(t,a,d){return clamp((t-a)/d)};
var eo=function(x){return 1-Math.pow(1-x,3)};
var eio=function(x){return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
var ob=function(x){var c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
var lerp=function(a,b,x){return a+(b-a)*x};
var REC=[]; var CUR={shot:0,rec:false};
function rec(kind,s,x0,y0,x1,y1,o){
  if(!CUR.rec) return; if(ctx.globalAlpha<.4) return;
  var m=ctx.getTransform(); var xs=[],ys=[];
  [[x0,y0],[x1,y0],[x0,y1],[x1,y1]].forEach(function(p){xs.push(m.a*p[0]+m.c*p[1]+m.e);ys.push(m.b*p[0]+m.d*p[1]+m.f)});
  REC.push({k:kind,s:s,x0:Math.min.apply(0,xs),x1:Math.max.apply(0,xs),y0:Math.min.apply(0,ys),y1:Math.max.apply(0,ys),shot:CUR.shot,ov:!!(o&&o.ov),cap:!!(o&&o.cap)});
}
var FB=',Hind,sans-serif';
function fontOf(f,w,sz){return w+' '+sz+'px '+f+FB;}
// text: y is the vertical centre; o.sh adds a soft dark shadow (use over footage)
function T(s,x,y,o){
  o=o||{}; var f=o.f||'Hind',w=o.w||600,sz=o.s||40,al=o.a||'left';
  ctx.save(); ctx.font=fontOf(f,w,sz); if(o.ls) ctx.letterSpacing=o.ls+'px';
  var tw=ctx.measureText(s).width;
  if(o.mw&&tw>o.mw){ sz=sz*o.mw/tw; ctx.font=fontOf(f,w,sz); tw=ctx.measureText(s).width; }
  ctx.textAlign='left'; ctx.textBaseline='middle';
  var x0=al==='center'?x-tw/2:al==='right'?x-tw:x;
  if(o.sh){ ctx.shadowColor='rgba(6,12,24,.9)'; ctx.shadowBlur=10; ctx.shadowOffsetY=2; }
  ctx.fillStyle=o.c||C.ink; ctx.fillText(s,x0,y);
  ctx.restore();
  rec('t',s,x0,y-sz*.55,x0+tw,y+sz*.55,o);
  return {w:tw,x0:x0,s:sz};
}
function measure(s,f,w,sz){ctx.save();ctx.font=fontOf(f,w,sz);var m=ctx.measureText(s).width;ctx.restore();return m;}
function rrect(x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.lineTo(x+w-r,y);ctx.quadraticCurveTo(x+w,y,x+w,y+r);ctx.lineTo(x+w,y+h-r);ctx.quadraticCurveTo(x+w,y+h,x+w-r,y+h);ctx.lineTo(x+r,y+h);ctx.quadraticCurveTo(x,y+h,x,y+h-r);ctx.lineTo(x,y+r);ctx.quadraticCurveTo(x,y,x+r,y);ctx.closePath();}
// prism-cut panel: one corner cut at 30deg (the component language of this reel)
function pcut(x,y,w,h,c){ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+w-c,y);ctx.lineTo(x+w,y+c*1.4);ctx.lineTo(x+w,y+h);ctx.lineTo(x+c,y+h);ctx.lineTo(x,y+h-c*1.4);ctx.closePath();}
// paper card on the light table: flat fill, one shade step at the foot, soft table shadow
function card(x,y,w,h,o){
  o=o||{}; ctx.save(); ctx.shadowColor='rgba(15,27,45,.22)'; ctx.shadowBlur=26; ctx.shadowOffsetY=10; pcut(x,y,w,h,o.c==null?26:o.c); ctx.fillStyle=o.shade||C.paperS; ctx.fill(); ctx.restore();
  ctx.save(); pcut(x,y,w,h,o.c==null?26:o.c); ctx.clip(); ctx.fillStyle=o.fill||C.paper; ctx.fillRect(x,y,w,h-(o.step==null?8:o.step)); ctx.restore();
  if(o.edge){ pcut(x,y,w,h,o.c==null?26:o.c); ctx.lineWidth=o.bw||3; ctx.strokeStyle=o.edge; ctx.stroke(); }
  rec('card','',x,y,x+w,y+h,o);
}
function X(cx,cy,sc,rot,alpha,fn){ctx.save();ctx.translate(cx,cy);ctx.rotate((rot||0)*Math.PI/180);ctx.scale(sc,sc);ctx.translate(-cx,-cy);ctx.globalAlpha*=alpha;fn();ctx.restore();}
function pop(t,t0,d){var p=u(t,t0,d||.32);return {p:p,s:p<=0?0:ob(p),a:clamp(p*5)};}
function chip(txt,x,y,o){
  o=o||{}; var sz=o.s||32, f=o.f||'Hind', w=o.w||600; var tw=measure(txt,f,w,sz); var pw=o.pw==null?22:o.pw, h=o.h||sz*1.7;
  ctx.save(); pcut(x,y,tw+pw*2,h,h*.28); ctx.fillStyle=o.shade||C.blueS; ctx.fill(); ctx.save(); pcut(x,y,tw+pw*2,h,h*.28); ctx.clip(); ctx.fillStyle=o.fill||C.blue; ctx.fillRect(x,y,tw+pw*2,h-5); ctx.restore(); ctx.restore();
  T(txt,x+pw,y+h/2-2,{f:f,w:w,s:sz,c:o.c||C.white,ls:o.ls});
  rec('card','',x,y,x+tw+pw*2,y+h,o); return tw+pw*2;
}
function arrow(x0,y0,x1,y1,col,w,head){ctx.save();ctx.strokeStyle=col;ctx.fillStyle=col;ctx.lineWidth=w||8;ctx.lineCap='round';var a=Math.atan2(y1-y0,x1-x0),h=head||24;ctx.beginPath();ctx.moveTo(x0,y0);ctx.lineTo(x1-Math.cos(a)*h*.6,y1-Math.sin(a)*h*.6);ctx.stroke();ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x1-Math.cos(a-.45)*h,y1-Math.sin(a-.45)*h);ctx.lineTo(x1-Math.cos(a+.45)*h,y1-Math.sin(a+.45)*h);ctx.closePath();ctx.fill();ctx.restore();}
// headline above the slide: Yatra One ink; a keyed segment sits on a blue block (white text)
function head(lines,t,t0,o){
  o=o||{}; var S=o.s||84,y0=o.y||236,cx=o.cx||CX,mw=o.mw||768; var gap=S*.22,pad=16;
  var wd=lines.map(function(l){var s=0;l.forEach(function(g,i){s+=measure(g.t,'Yatra',400,S)+(g.k?pad*2:0)+(i?gap:0)});return s;});
  var mx=Math.max.apply(0,wd), sc=Math.min(1,mw/mx);
  if(o.ink){ var gs=ctx.createLinearGradient(0,0,0,520); gs.addColorStop(0,'rgba(4,10,22,.72)'); gs.addColorStop(1,'rgba(4,10,22,0)'); ctx.fillStyle=gs; ctx.fillRect(0,0,1080,520); }
  lines.forEach(function(l,i){
    var p=ob(u(t,t0+i*.09,.3)),a=clamp(u(t,t0+i*.09,.12)); if(p<=0) return;
    var yy=y0+i*S*1.08*sc, x=cx-wd[i]*sc/2;
    X(cx,yy,1,0,a,function(){ctx.save();ctx.translate(0,(1-clamp(p,0,1))*40);ctx.translate(x,yy);ctx.scale(sc,sc);
      var xx=0; l.forEach(function(g,j){ if(j) xx+=gap; var w=measure(g.t,'Yatra',400,S);
        if(g.k){ var col=g.c||C.blue, sh=g.sh||C.blueS; ctx.fillStyle=sh; pcut(xx,-S*.64,w+pad*2,S*1.26,S*.2); ctx.fill(); ctx.fillStyle=col; pcut(xx,-S*.64,w+pad*2,S*1.2,S*.2); ctx.fill(); xx+=pad; }
        T(g.t,xx,S*.04,{f:'Yatra',w:400,s:S,c:g.k?C.white:(o.ink||C.ink),sh:(!g.k&&!!o.ink)?1:0}); xx+=w+(g.k?pad:0); }); ctx.restore();});
  });
}
window.K={W:W,H:H,CX:CX,ctx:ctx,C:C,SP:SP,clamp:clamp,u:u,eo:eo,eio:eio,ob:ob,lerp:lerp,T:T,measure:measure,card:card,rrect:rrect,pcut:pcut,X:X,pop:pop,chip:chip,arrow:arrow,head:head,REC:REC,CUR:CUR};
})();
