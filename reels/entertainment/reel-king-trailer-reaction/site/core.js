// Core helpers: "Ember Rose" palette (footage-first caption-news), easing, text/shape primitives with a bounding-box recorder for the lint.
(function(){
var W=1080,H=1920,CX=534;
var cv=document.getElementById('c'),ctx=cv.getContext('2d');
var C={ink:'#0d0a0b',ink2:'#1c1416',ember:'#ff5b1f',emberS:'#c23f0f',rose:'#e5254d',roseS:'#a8173a',bone:'#f4ecdc',boneS:'#d9cdb4',smoke:'#8a817a',lime:'#b4f000',dark:'#0d0a0b',text:'#f4ecdc'};
var clamp=function(x,a,b){a=a==null?0:a;b=b==null?1:b;return Math.min(b,Math.max(a,x))};
var u=function(t,a,d){return clamp((t-a)/d)};
var eo=function(x){return 1-Math.pow(1-x,3)};
var eio=function(x){return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
var ob=function(x){var c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
var lerp=function(a,b,x){return a+(b-a)*x};
var REC=[]; var CUR={shot:0,rec:false,dark:false};
function rec(kind,s,x0,y0,x1,y1,o){
  if(!CUR.rec) return; if(ctx.globalAlpha<.4) return;
  var m=ctx.getTransform(); var xs=[],ys=[];
  [[x0,y0],[x1,y0],[x0,y1],[x1,y1]].forEach(function(p){xs.push(m.a*p[0]+m.c*p[1]+m.e);ys.push(m.b*p[0]+m.d*p[1]+m.f)});
  REC.push({k:kind,s:s,x0:Math.min.apply(0,xs),x1:Math.max.apply(0,xs),y0:Math.min.apply(0,ys),y1:Math.max.apply(0,ys),shot:CUR.shot,ov:!!(o&&o.ov),cap:!!(o&&o.cap)});
}
var FB=',Mukta,sans-serif';
function fontOf(f,w,sz){return w+' '+sz+'px '+f+FB;}
// text: y is the vertical centre; o.sh adds a soft dark shadow (use over footage)
function T(s,x,y,o){
  o=o||{}; var f=o.f||'Mukta',w=o.w||700,sz=o.s||40,al=o.a||'left';
  ctx.save(); ctx.font=fontOf(f,w,sz); if(o.ls) ctx.letterSpacing=o.ls+'px';
  var tw=ctx.measureText(s).width;
  if(o.mw&&tw>o.mw){ sz=sz*o.mw/tw; ctx.font=fontOf(f,w,sz); tw=ctx.measureText(s).width; }
  ctx.textAlign='left'; ctx.textBaseline='middle';
  var x0=al==='center'?x-tw/2:al==='right'?x-tw:x;
  if(o.sh){ ctx.shadowColor='rgba(8,4,5,.85)'; ctx.shadowBlur=12; ctx.shadowOffsetY=3; }
  ctx.fillStyle=o.c||C.ink; ctx.fillText(s,x0,y);
  ctx.restore();
  rec('t',s,x0,y-sz*.55,x0+tw,y+sz*.55,o);
  return {w:tw,x0:x0,s:sz};
}
function measure(s,f,w,sz){ctx.save();ctx.font=fontOf(f,w,sz);var m=ctx.measureText(s).width;ctx.restore();return m;}
function rrect(x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.lineTo(x+w-r,y);ctx.quadraticCurveTo(x+w,y,x+w,y+r);ctx.lineTo(x+w,y+h-r);ctx.quadraticCurveTo(x+w,y+h,x+w-r,y+h);ctx.lineTo(x+r,y+h);ctx.quadraticCurveTo(x,y+h,x,y+h-r);ctx.lineTo(x,y+r);ctx.quadraticCurveTo(x,y,x+r,y);ctx.closePath();}
// flat panel: solid fill, one shade step (a lower strip), optional ink edge
function card(x,y,w,h,o){
  o=o||{}; var r=o.r==null?20:o.r; ctx.save(); rrect(x,y,w,h,r); ctx.fillStyle=o.shade||C.boneS; ctx.fill(); ctx.save(); rrect(x,y,w,h,r); ctx.clip(); ctx.fillStyle=o.fill||C.bone; rrect(x,y,w,h-(o.step==null?10:o.step),r); ctx.fill(); ctx.restore();
  if(o.edge){ rrect(x,y,w,h,r); ctx.lineWidth=o.bw||5; ctx.strokeStyle=o.edge; ctx.stroke(); }
  ctx.restore(); rec('card','',x,y,x+w,y+h,o);
}
function X(cx,cy,sc,rot,alpha,fn){ctx.save();ctx.translate(cx,cy);ctx.rotate((rot||0)*Math.PI/180);ctx.scale(sc,sc);ctx.translate(-cx,-cy);ctx.globalAlpha*=alpha;fn();ctx.restore();}
function pop(t,t0,d){var p=u(t,t0,d||.32);return {p:p,s:p<=0?0:ob(p),a:clamp(p*5)};}

function chip(txt,x,y,o){
  o=o||{}; var sz=o.s||38, f=o.f||'Mukta', w=o.w||800; var tw=measure(txt,f,w,sz); var pw=o.pw==null?24:o.pw, h=o.h||sz*1.6;
  ctx.save(); rrect(x,y,tw+pw*2,h,o.sq?10:h/2); ctx.fillStyle=o.shade||C.roseS; ctx.fill(); ctx.save(); rrect(x,y,tw+pw*2,h,o.sq?10:h/2); ctx.clip(); ctx.fillStyle=o.fill||C.rose; rrect(x,y,tw+pw*2,h-5,o.sq?10:h/2); ctx.fill(); ctx.restore(); ctx.restore();
  T(txt,x+pw,y+h/2-2,{f:f,w:w,s:sz,c:o.c||C.bone,ls:o.ls});
  rec('card','',x,y,x+tw+pw*2,y+h,o); return tw+pw*2;
}
function arrow(x0,y0,x1,y1,col,w,head){ctx.save();ctx.strokeStyle=col;ctx.fillStyle=col;ctx.lineWidth=w||10;ctx.lineCap='round';var a=Math.atan2(y1-y0,x1-x0),h=head||26;ctx.beginPath();ctx.moveTo(x0,y0);ctx.lineTo(x1-Math.cos(a)*h*.6,y1-Math.sin(a)*h*.6);ctx.stroke();ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x1-Math.cos(a-.5)*h,y1-Math.sin(a-.5)*h);ctx.lineTo(x1-Math.cos(a+.5)*h,y1-Math.sin(a+.5)*h);ctx.closePath();ctx.fill();ctx.restore();}
// headline: lines of segments [{t,k}]; keyed segment on a rose block. Display face Rozha One (Devanagari + Latin).
function head(lines,t,t0,o){
  o=o||{}; var S=o.s||104,y0=o.y||400,cx=o.cx||CX,mw=o.mw||768,lh=o.lh||1.1; var gap=S*.22,pad=18;
  var wd=lines.map(function(l){var s=0;l.forEach(function(g,i){s+=measure(g.t,'Rozha',400,S)+(g.k?pad*2:0)+(i?gap:0)});return s;});
  var mx=Math.max.apply(0,wd), sc=Math.min(1,mw/mx);
  lines.forEach(function(l,i){
    var p=ob(u(t,t0+i*.09,.3)),a=clamp(u(t,t0+i*.09,.12)); if(p<=0) return;
    var yy=y0+i*S*lh*sc, x=cx-wd[i]*sc/2;
    X(cx,yy,1,0,a,function(){ctx.save();ctx.translate(0,(1-clamp(p,0,1))*46);ctx.translate(x,yy);ctx.scale(sc,sc);
      var xx=0; l.forEach(function(g,j){ if(j) xx+=gap; var w=measure(g.t,'Rozha',400,S);
        if(g.k){ ctx.fillStyle=g.sh||C.roseS; rrect(xx,-S*.54,w+pad*2,S*1.16,16); ctx.fill(); ctx.fillStyle=g.c||C.rose; rrect(xx,-S*.54,w+pad*2,S*1.1,16); ctx.fill(); xx+=pad; }
        T(g.t,xx,S*.02,{f:'Rozha',w:400,s:S,c:g.k?C.bone:C.bone,sh:!g.k}); xx+=w+(g.k?pad:0); }); ctx.restore();});
  });
}
// scrim on footage: top and bottom darkening so bone text reads (soft gradients, not a box)
function scrim(){
  var g=ctx.createLinearGradient(0,0,0,720); g.addColorStop(0,'rgba(8,4,5,.82)'); g.addColorStop(.75,'rgba(8,4,5,.38)'); g.addColorStop(1,'rgba(8,4,5,0)'); ctx.fillStyle=g; ctx.fillRect(0,0,W,720);
  g=ctx.createLinearGradient(0,1000,0,1860); g.addColorStop(0,'rgba(8,4,5,0)'); g.addColorStop(.3,'rgba(8,4,5,.55)'); g.addColorStop(.6,'rgba(8,4,5,.74)'); g.addColorStop(1,'rgba(8,4,5,0)'); ctx.fillStyle=g; ctx.fillRect(0,1000,W,860);
}
// ground for the end card: ink with film-leader grid and two ember light bands
function ground(t,tone){
  ctx.fillStyle=tone||C.ink; ctx.fillRect(0,0,W,H);
  ctx.strokeStyle='rgba(244,236,220,.06)'; ctx.lineWidth=2;
  for(var x=150;x<=918;x+=96){ ctx.beginPath(); ctx.moveTo(x,140); ctx.lineTo(x,1536); ctx.stroke(); }
  for(var y=140;y<=1536;y+=96){ ctx.beginPath(); ctx.moveTo(150,y); ctx.lineTo(918,y); ctx.stroke(); }
  [0,.5].forEach(function(o){ var bp=(t/3.2+o)%1, bxx=-520+bp*(W+1040); var g=ctx.createLinearGradient(bxx-240,0,bxx+240,0); g.addColorStop(0,'rgba(255,91,31,0)'); g.addColorStop(.5,'rgba(255,91,31,.16)'); g.addColorStop(1,'rgba(255,91,31,0)'); ctx.save(); ctx.fillStyle=g; ctx.beginPath(); ctx.moveTo(bxx-240+220,0); ctx.lineTo(bxx+240+220,0); ctx.lineTo(bxx+240-220,H); ctx.lineTo(bxx-240-220,H); ctx.closePath(); ctx.fill(); ctx.restore(); });
}
window.K={W:W,H:H,CX:CX,ctx:ctx,C:C,clamp:clamp,u:u,eo:eo,eio:eio,ob:ob,lerp:lerp,T:T,measure:measure,card:card,rrect:rrect,X:X,pop:pop,chip:chip,arrow:arrow,head:head,ground:ground,scrim:scrim,REC:REC,CUR:CUR};
})();
