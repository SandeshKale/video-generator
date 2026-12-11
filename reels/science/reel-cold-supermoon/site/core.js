// Core helpers: flat night-poster palette, easing, text/shape primitives (with a bounding-box recorder for the lint), moon discs, distance ribbon, odometer.
(function(){
var W=1080,H=1920,CX=534;
var cv=document.getElementById('c'),ctx=cv.getContext('2d');
var C={night:'#0d1230',night2:'#151a44',night3:'#1e2560',night4:'#2a3380',ice:'#9fdcff',iceS:'#5aa9e6',lav:'#a9a4e8',lavS:'#7e78c9',ember:'#ff7d5c',emberS:'#d9553a',sun:'#ffc84a',sunS:'#f2a12f',cream:'#fff4e2',creamS:'#f0dcc0',mist:'#98a0d8',ink:'#0a0e26',text:'#eef1ff',lime:'#b4f000',mint:'#4fe0b0'};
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
var FB=',Mukta,sans-serif';
function fontOf(f,w,sz){return w+' '+sz+'px '+f+(f==='AZ'?',monospace':FB);}
// text: y is the vertical centre
function T(s,x,y,o){
  o=o||{}; var f=o.f||'Mukta',w=o.w||700,sz=o.s||40,al=o.a||'left';
  ctx.save(); ctx.font=fontOf(f,w,sz); if(o.ls) ctx.letterSpacing=o.ls+'px';
  var tw=ctx.measureText(s).width;
  if(o.mw&&tw>o.mw){ sz=sz*o.mw/tw; ctx.font=fontOf(f,w,sz); tw=ctx.measureText(s).width; }
  ctx.textAlign='left'; ctx.textBaseline='middle';
  var x0=al==='center'?x-tw/2:al==='right'?x-tw:x;
  if(o.sh){ ctx.shadowColor='rgba(4,6,24,.75)'; ctx.shadowBlur=12; ctx.shadowOffsetY=3; }
  ctx.fillStyle=o.c||C.text; ctx.fillText(s,x0,y);
  ctx.restore();
  rec('t',s,x0,y-sz*.55,x0+tw,y+sz*.55,o);
  return {w:tw,x0:x0,s:sz};
}
function measure(s,f,w,sz){ctx.save();ctx.font=fontOf(f,w,sz);var m=ctx.measureText(s).width;ctx.restore();return m;}
function rrect(x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.lineTo(x+w-r,y);ctx.quadraticCurveTo(x+w,y,x+w,y+r);ctx.lineTo(x+w,y+h-r);ctx.quadraticCurveTo(x+w,y+h,x+w-r,y+h);ctx.lineTo(x+r,y+h);ctx.quadraticCurveTo(x,y+h,x,y+h-r);ctx.lineTo(x,y+r);ctx.quadraticCurveTo(x,y,x+r,y);ctx.closePath();}
// flat panel: solid fill, one shade step (a lower strip), no outline, no shadow
function card(x,y,w,h,o){
  o=o||{}; var r=o.r==null?26:o.r; ctx.save(); rrect(x,y,w,h,r); ctx.fillStyle=o.shade||C.night3; ctx.fill(); ctx.save(); rrect(x,y,w,h,r); ctx.clip(); ctx.fillStyle=o.fill||C.night2; rrect(x,y,w,h-(o.step==null?10:o.step),r); ctx.fill(); ctx.restore();
  if(o.edge){ rrect(x,y,w,h,r); ctx.lineWidth=o.bw||4; ctx.strokeStyle=o.edge; ctx.stroke(); }
  ctx.restore(); rec('card','',x,y,x+w,y+h,o);
}
// transform wrapper: pop in about (cx,cy)
function X(cx,cy,sc,rot,alpha,fn){ctx.save();ctx.translate(cx,cy);ctx.rotate((rot||0)*Math.PI/180);ctx.scale(sc,sc);ctx.translate(-cx,-cy);ctx.globalAlpha*=alpha;fn();ctx.restore();}
function pop(t,t0,d){var p=u(t,t0,d||.32);return {p:p,s:p<=0?0:ob(p),a:clamp(p*5)};}
// label chip: solid rounded pill
function chip(txt,x,y,o){
  o=o||{}; var sz=o.s||38, f=o.f||'Mukta', w=o.w||800; var tw=measure(txt,f,w,sz); var pw=o.pw==null?26:o.pw, h=o.h||sz*1.6;
  ctx.save(); rrect(x,y,tw+pw*2,h,h/2); ctx.fillStyle=o.shade||C.sunS; ctx.fill(); ctx.save(); rrect(x,y,tw+pw*2,h,h/2); ctx.clip(); ctx.fillStyle=o.fill||C.sun; rrect(x,y,tw+pw*2,h-6,h/2); ctx.fill(); ctx.restore(); ctx.restore();
  T(txt,x+pw,y+h/2-2,{f:f,w:w,s:sz,c:o.c||C.ink});
  rec('card','',x,y,x+tw+pw*2,y+h,o); return tw+pw*2;
}
// ---- moon discs: two hard glow rings + base + one shade step + maria (flat) ----
function moon(cx,cy,r,o){
  o=o||{}; var base=o.base||C.cream, sh=o.shade||C.creamS, rings=o.rings==null?2:o.rings, rc=o.ring||C.night3;
  ctx.save();
  for(var i=rings;i>=1;i--){ ctx.beginPath(); ctx.arc(cx,cy,r*(1+.16*i),0,7); ctx.fillStyle=i===2?(o.ring2||C.night2):(o.ring1||C.night3); ctx.fill(); }
  ctx.beginPath(); ctx.arc(cx,cy,r,0,7); ctx.fillStyle=sh; ctx.fill();
  ctx.save(); ctx.beginPath(); ctx.arc(cx,cy,r,0,7); ctx.clip(); ctx.beginPath(); ctx.arc(cx-r*.1,cy-r*.1,r,0,7); ctx.fillStyle=base; ctx.fill();
  if(!o.plain){ ctx.fillStyle=o.maria||'rgba(150,130,110,.38)'; [[-.28,-.2,.3,.22,.4],[.18,-.32,.22,.18,-.3],[.12,.12,.34,.26,.2],[-.3,.34,.2,.14,.1],[.42,.28,.16,.12,0]].forEach(function(m){ ctx.beginPath(); ctx.ellipse(cx+m[0]*r,cy+m[1]*r,m[2]*r,m[3]*r,m[4],0,7); ctx.fill(); }); }
  ctx.restore(); ctx.restore();
}
// ---- distance ribbon (the through-line): 350,000 - 410,000 km, markers appear when introduced ----
var RB={x0:150,x1:918,y:262,k0:350000,k1:410000};
function kx(km){return RB.x0+(km-RB.k0)/(RB.k1-RB.k0)*(RB.x1-RB.x0);}
function ribbon(t,m,hot){ // m: {ice:t0, avg:t0, apo:t0, gap:t0}; hot: which marker pulses
  var y=RB.y, a=1;
  ctx.save(); rrect(RB.x0,y-5,RB.x1-RB.x0,10,5); ctx.fillStyle=C.night4; ctx.fill();
  [350000,370000,390000,410000].forEach(function(k){ ctx.fillStyle=C.night4; ctx.fillRect(kx(k)-2,y-14,4,28); });
  var items=[['ice',356740,C.ice,'356,740 km'],['avg',384400,C.lav,'384,400 km'],['apo',406000,C.ember,'~406,000 km']];
  if(m.gap!=null&&u(t,m.gap,.4)>0){ var g=eo(u(t,m.gap,.5)); ctx.fillStyle=C.sun; ctx.globalAlpha=.9; rrect(kx(356740),y-8,(kx(384400)-kx(356740))*g,16,8); ctx.fill(); ctx.globalAlpha=1; }
  items.forEach(function(it){ var t0=m[it[0]]; if(t0==null) return; var p=pop(t,t0,.34); if(p.p<=0) return; var x=kx(it[1]); var pulse=hot===it[0]?(1+.18*Math.sin(t*7)):1;
    X(x,y,p.s*pulse,0,p.a,function(){ ctx.beginPath(); ctx.arc(x,y,13,0,7); ctx.fillStyle=it[2]; ctx.fill(); ctx.beginPath(); ctx.arc(x,y,13,0,7); ctx.lineWidth=5; ctx.strokeStyle=C.night; ctx.stroke(); });
    X(x,y,1,0,p.a,function(){ var lw=it[3].length*14.4+20, lx=it[0]==='apo'?x-8-lw+9:(it[0]==='avg'?x-lw/2-28:x-lw/2); ctx.fillStyle='rgba(8,11,34,.74)'; rrect(lx,y+17,lw,36,10); ctx.fill(); T(it[3],it[0]==='apo'?x-8:(it[0]==='avg'?x-28:x),y+36,{f:'AZ',w:500,s:24,c:it[2],a:it[0]==='apo'?'right':'center',ov:0}); }); });
  ctx.restore();
}
// ---- odometer (flat cells) ----
function odo(cx,cy,v,nd,cw,ch,o){
  o=o||{}; var dec=o.dec||0; var sz=o.s||ch*.84; var pw=Math.pow(10,dec); var vv=v*pw; var vi=Math.floor(vv), frac=vv-vi;
  var ncomma=o.comma===false?0:Math.floor((nd-1)/3); var commaW=cw*.4; var dotW=dec?cw*.42:0; var total=nd*cw+ncomma*commaW+dotW; var x=cx-total/2; var digs=[];
  for(var k=nd-1;k>=0;k--){ var p=Math.pow(10,k); var d=Math.floor(vi/p)%10; var fk=(k===0||((vi+1)%p===0))?frac:0; digs.push({k:k,d:d,f:clamp(fk),show:vi>=p||k<=dec}); }
  digs.forEach(function(g){
    ctx.save(); rrect(x,cy-ch/2,cw-8,ch,12); ctx.fillStyle=o.cell||C.cream; ctx.fill(); ctx.clip();
    if(g.show){ [0,1].forEach(function(j){ var dd=(g.d+j)%10; var yy=cy-(g.f)*ch+j*ch; ctx.fillStyle=o.ink||C.ink; ctx.font='800 '+sz+'px Baloo,Mukta,sans-serif'; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText(String(dd),x+(cw-8)/2,yy+ch*.04); }); }
    ctx.restore(); x+=cw;
    if(dec&&g.k===dec){ ctx.fillStyle=o.cc||C.text; ctx.beginPath(); ctx.arc(x+dotW/2-4,cy+ch*.36,7,0,7); ctx.fill(); x+=dotW; }
    else if(!dec||g.k>dec){ if(g.k%3===0&&g.k>0&&!dec){ T(',',x+commaW/2-2,cy+ch*.2,{f:'Baloo',w:800,s:sz,c:o.cc||C.text,a:'center',ov:1}); x+=commaW; } }
  });
  rec('card','',cx-total/2,cy-ch/2,cx+total/2,cy+ch/2,o);
}
function arrow(x0,y0,x1,y1,col,w,head){ctx.save();ctx.strokeStyle=col;ctx.fillStyle=col;ctx.lineWidth=w||10;ctx.lineCap='round';var a=Math.atan2(y1-y0,x1-x0),h=head||26;ctx.beginPath();ctx.moveTo(x0,y0);ctx.lineTo(x1-Math.cos(a)*h*.6,y1-Math.sin(a)*h*.6);ctx.stroke();ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x1-Math.cos(a-.45)*h,y1-Math.sin(a-.45)*h);ctx.lineTo(x1-Math.cos(a+.45)*h,y1-Math.sin(a+.45)*h);ctx.closePath();ctx.fill();ctx.restore();}
// headline: lines of segments [{t,k}], keyed segment on an ice block (rises from below its baseline)
function head(lines,t,t0,o){
  o=o||{}; var S=o.s||112,y0=o.y||360,cx=o.cx||CX,mw=o.mw||768,lh=o.lh||1.04; var gap=S*.24,pad=18;
  var wd=lines.map(function(l){var s=0;l.forEach(function(g,i){s+=measure(g.t,'Baloo',800,S)+(g.k?pad*2:0)+(i?gap:0)});return s;});
  var mx=Math.max.apply(0,wd), sc=Math.min(1,mw/mx);
  lines.forEach(function(l,i){
    var p=ob(u(t,t0+i*.09,.3)),a=clamp(u(t,t0+i*.09,.12)); if(p<=0) return;
    var yy=y0+i*S*lh*sc, x=cx-wd[i]*sc/2;
    X(cx,yy,1,0,a,function(){ctx.save();ctx.translate(0,(1-clamp(p,0,1))*46);ctx.translate(x,yy);ctx.scale(sc,sc);
      var xx=0; l.forEach(function(g,j){ if(j) xx+=gap; var w=measure(g.t,'Baloo',800,S);
        if(g.k){ ctx.fillStyle=g.sh||C.iceS; rrect(xx,-S*.5,w+pad*2,S*1.04,20); ctx.fill(); ctx.fillStyle=g.c||C.ice; rrect(xx,-S*.5,w+pad*2,S*.98,20); ctx.fill(); xx+=pad; }
        T(g.t,xx,S*.02,{f:'Baloo',w:800,s:S,c:g.k?C.ink:C.text,sh:!g.k}); xx+=w+(g.k?pad:0); }); ctx.restore();});
  });
}
// seeded stars (static dots; a few sparkles breathe)
var STARS=[]; (function(){ var s=7; function r(){ s=(s*16807)%2147483647; return s/2147483647; } for(var i=0;i<140;i++) STARS.push([r()*W,r()*H,.8+r()*1.9,r()]); })();
function ground(t,tone){
  ctx.fillStyle=tone||C.night; ctx.fillRect(0,0,W,H);
  // two hard-edged concentric moon-glow rings drifting very slowly (flat, no gradient)
  var gx=CX+Math.sin(t*.08)*40, gy=1180+Math.cos(t*.07)*30;
  ctx.beginPath(); ctx.arc(gx,gy,980,0,7); ctx.fillStyle=C.night2; ctx.fill(); ctx.beginPath(); ctx.arc(gx,gy,640,0,7); ctx.fillStyle=C.night3; ctx.globalAlpha=.55; ctx.fill(); ctx.globalAlpha=1;
  STARS.forEach(function(s,i){ var c=i%3===0?C.cream:(i%3===1?C.mist:C.ice); ctx.fillStyle=c; ctx.globalAlpha=.35+.35*s[3]; ctx.beginPath(); ctx.arc(s[0],s[1],s[2],0,7); ctx.fill(); });
  ctx.globalAlpha=1;
  for(var k=0;k<7;k++){ var sx=STARS[k*17][0], sy=STARS[k*17][1], b=1+.16*Math.sin(t*1.9+k*2.1), L=14*b; ctx.fillStyle=C.cream; ctx.globalAlpha=.7; ctx.beginPath(); ctx.moveTo(sx,sy-L); ctx.lineTo(sx+3,sy-3); ctx.lineTo(sx+L,sy); ctx.lineTo(sx+3,sy+3); ctx.lineTo(sx,sy+L); ctx.lineTo(sx-3,sy+3); ctx.lineTo(sx-L,sy); ctx.lineTo(sx-3,sy-3); ctx.closePath(); ctx.fill(); }
  ctx.globalAlpha=1;
  // slow scan arc: a thin ring that expands from the glow centre every 3.4 s (ambient, flat)
  [0,.5].forEach(function(o){ var ph=(t/2.6+o)%1; ctx.strokeStyle=C.ice; ctx.globalAlpha=.3*(1-ph); ctx.lineWidth=7; ctx.beginPath(); ctx.arc(gx,gy,260+ph*900,0,7); ctx.stroke(); }); ctx.globalAlpha=1;
  // ambient light band crossing the whole frame every 2.4 s (behind all content; keeps every settled hold alive)
  [0,.5].forEach(function(o){ var bp=(t/3.0+o)%1, bxx=-520+bp*(W+1040); ctx.save(); var bg2=ctx.createLinearGradient(bxx-260,0,bxx+260,0); bg2.addColorStop(0,'rgba(159,220,255,0)'); bg2.addColorStop(.5,'rgba(159,220,255,.10)'); bg2.addColorStop(1,'rgba(159,220,255,0)');
    ctx.fillStyle=bg2; ctx.beginPath(); ctx.moveTo(bxx-260+220,0); ctx.lineTo(bxx+260+220,0); ctx.lineTo(bxx+260-220,H); ctx.lineTo(bxx-260-220,H); ctx.closePath(); ctx.fill(); ctx.restore(); });
}
function scrim(){
  var g=ctx.createLinearGradient(0,0,0,640); g.addColorStop(0,'rgba(8,10,34,.82)'); g.addColorStop(1,'rgba(8,10,34,0)'); ctx.fillStyle=g; ctx.fillRect(0,0,W,640);
  g=ctx.createLinearGradient(0,1150,0,1860); g.addColorStop(0,'rgba(8,10,34,0)'); g.addColorStop(.36,'rgba(8,10,34,.74)'); g.addColorStop(.62,'rgba(8,10,34,.66)'); g.addColorStop(1,'rgba(8,10,34,0)'); ctx.fillStyle=g; ctx.fillRect(0,1150,W,710);
}
window.K={W:W,H:H,CX:CX,ctx:ctx,C:C,clamp:clamp,u:u,eo:eo,eio:eio,ob:ob,lerp:lerp,T:T,measure:measure,card:card,rrect:rrect,X:X,pop:pop,chip:chip,odo:odo,moon:moon,ribbon:ribbon,kx:kx,RB:RB,arrow:arrow,head:head,ground:ground,scrim:scrim,REC:REC,CUR:CUR};
})();
