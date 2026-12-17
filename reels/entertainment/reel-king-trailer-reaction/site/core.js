// Core helpers: "Sand Ledger" palette (Bauhaus flat shapes on desert paper), easing, text/shape primitives (with a bounding-box recorder for the lint),
// thimble / bottle / drop icons, recovery-scale ribbon (the through-line), odometer.
(function(){
var W=1080,H=1920,CX=534;
var cv=document.getElementById('c'),ctx=cv.getContext('2d');
var C={paper:'#efe0bf',paper2:'#e6d3a8',paper3:'#d7bf8b',grid:'#d2b87e',ink:'#241711',ink2:'#4b3427',inkS:'#6b5242',blue:'#1b78c8',blueS:'#145a99',blueL:'#9fd0ee',orange:'#d8501c',orangeS:'#a63a10',gold:'#f0b323',goldS:'#c48a08',cream:'#fff6e0',creamS:'#ecd9ac',text:'#fbf3df',lime:'#b4f000',green:'#2f8a57',dark:'#1a0f09'};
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
function fontOf(f,w,sz){return w+' '+sz+'px '+f+(f==='AZ'?',monospace':FB);}
// text: y is the vertical centre; o.sh adds a soft dark shadow (use over footage)
function T(s,x,y,o){
  o=o||{}; var f=o.f||'Mukta',w=o.w||700,sz=o.s||40,al=o.a||'left';
  ctx.save(); ctx.font=fontOf(f,w,sz); if(o.ls) ctx.letterSpacing=o.ls+'px';
  var tw=ctx.measureText(s).width;
  if(o.mw&&tw>o.mw){ sz=sz*o.mw/tw; ctx.font=fontOf(f,w,sz); tw=ctx.measureText(s).width; }
  ctx.textAlign='left'; ctx.textBaseline='middle';
  var x0=al==='center'?x-tw/2:al==='right'?x-tw:x;
  if(o.sh){ ctx.shadowColor='rgba(20,10,4,.82)'; ctx.shadowBlur=12; ctx.shadowOffsetY=3; }
  ctx.fillStyle=o.c||C.ink; ctx.fillText(s,x0,y);
  ctx.restore();
  rec('t',s,x0,y-sz*.55,x0+tw,y+sz*.55,o);
  return {w:tw,x0:x0,s:sz};
}
function measure(s,f,w,sz){ctx.save();ctx.font=fontOf(f,w,sz);var m=ctx.measureText(s).width;ctx.restore();return m;}
function rrect(x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.lineTo(x+w-r,y);ctx.quadraticCurveTo(x+w,y,x+w,y+r);ctx.lineTo(x+w,y+h-r);ctx.quadraticCurveTo(x+w,y+h,x+w-r,y+h);ctx.lineTo(x+r,y+h);ctx.quadraticCurveTo(x,y+h,x,y+h-r);ctx.lineTo(x,y+r);ctx.quadraticCurveTo(x,y,x+r,y);ctx.closePath();}
// flat panel: solid fill, one shade step (a lower strip), optional ink edge
function card(x,y,w,h,o){
  o=o||{}; var r=o.r==null?20:o.r; ctx.save(); rrect(x,y,w,h,r); ctx.fillStyle=o.shade||C.creamS; ctx.fill(); ctx.save(); rrect(x,y,w,h,r); ctx.clip(); ctx.fillStyle=o.fill||C.cream; rrect(x,y,w,h-(o.step==null?10:o.step),r); ctx.fill(); ctx.restore();
  if(o.edge){ rrect(x,y,w,h,r); ctx.lineWidth=o.bw||5; ctx.strokeStyle=o.edge; ctx.stroke(); }
  ctx.restore(); rec('card','',x,y,x+w,y+h,o);
}
function X(cx,cy,sc,rot,alpha,fn){ctx.save();ctx.translate(cx,cy);ctx.rotate((rot||0)*Math.PI/180);ctx.scale(sc,sc);ctx.translate(-cx,-cy);ctx.globalAlpha*=alpha;fn();ctx.restore();}
function pop(t,t0,d){var p=u(t,t0,d||.32);return {p:p,s:p<=0?0:ob(p),a:clamp(p*5)};}
// label chip: solid rounded pill
function chip(txt,x,y,o){
  o=o||{}; var sz=o.s||38, f=o.f||'Mukta', w=o.w||800; var tw=measure(txt,f,w,sz); var pw=o.pw==null?26:o.pw, h=o.h||sz*1.6;
  ctx.save(); rrect(x,y,tw+pw*2,h,h/2); ctx.fillStyle=o.shade||C.goldS; ctx.fill(); ctx.save(); rrect(x,y,tw+pw*2,h,h/2); ctx.clip(); ctx.fillStyle=o.fill||C.gold; rrect(x,y,tw+pw*2,h-6,h/2); ctx.fill(); ctx.restore(); ctx.restore();
  T(txt,x+pw,y+h/2-2,{f:f,w:w,s:sz,c:o.c||C.ink});
  rec('card','',x,y,x+tw+pw*2,y+h,o); return tw+pw*2;
}
// ---- icons (flat) ----
function thimble(cx,cy,s,o){ // s = height; gold cap with a rim band and a dimple grid
  o=o||{}; var w=s*.78, top=cy-s/2, bot=cy+s/2; ctx.save();
  ctx.fillStyle=o.shade||C.goldS; ctx.beginPath(); ctx.moveTo(cx-w/2,bot); ctx.lineTo(cx-w*.42,top+s*.3); ctx.quadraticCurveTo(cx-w*.4,top,cx,top); ctx.quadraticCurveTo(cx+w*.4,top,cx+w*.42,top+s*.3); ctx.lineTo(cx+w/2,bot); ctx.closePath(); ctx.fill();
  ctx.save(); ctx.clip(); ctx.fillStyle=o.fill||C.gold; ctx.fillRect(cx-w,top,w*1.1,s); ctx.restore();
  ctx.fillStyle=o.shade||C.goldS; rrect(cx-w*.56,bot-s*.2,w*1.12,s*.2,s*.05); ctx.fill();
  ctx.fillStyle=o.dot||C.goldS; for(var r=0;r<3;r++)for(var q=0;q<4-r%2;q++){ ctx.beginPath(); ctx.arc(cx-w*.27*(3-r%2)/2+q*w*.27*(r%2?1:1)+(r%2?w*.0:0)-w*.05,top+s*(.3+r*.17),s*.035,0,7); ctx.fill(); }
  ctx.restore();
}
function bottle(cx,by,h,fill,o){ // by = baseline, h = height
  o=o||{}; var w=h*.44; ctx.save();
  ctx.fillStyle=o.shade||C.blueS; rrect(cx-w/2,by-h*.72,w,h*.72,w*.28); ctx.fill();
  ctx.fillStyle=fill||C.blue; rrect(cx-w/2,by-h*.72,w,h*.72-5,w*.28); ctx.fill();
  ctx.fillStyle=fill||C.blue; rrect(cx-w*.2,by-h*.9,w*.4,h*.2,5); ctx.fill();
  ctx.fillStyle=C.ink; rrect(cx-w*.24,by-h,w*.48,h*.12,4); ctx.fill();
  ctx.fillStyle='rgba(255,255,255,.35)'; rrect(cx-w*.3,by-h*.62,w*.12,h*.4,4); ctx.fill();
  ctx.restore();
}
function drop(cx,cy,s,fill){ ctx.save(); ctx.fillStyle=fill||C.blue; ctx.beginPath(); ctx.moveTo(cx,cy-s); ctx.bezierCurveTo(cx+s*.2,cy-s*.5,cx+s*.62,cy-s*.05,cx+s*.62,cy+s*.34); ctx.arc(cx,cy+s*.34,s*.62,0,Math.PI,false); ctx.bezierCurveTo(cx-s*.62,cy-s*.05,cx-s*.2,cy-s*.5,cx,cy-s); ctx.fill(); ctx.restore(); }
// ---- recovery-scale ribbon (the through-line): 96% ... 100% ----
var RB={x0:184,x1:884,y:262,k0:96,k1:100};
function rx(p){return RB.x0+(p-RB.k0)/(RB.k1-RB.k0)*(RB.x1-RB.x0);}
function ribbon(t,m,hot,dark){ // m: {iss:t0, suit:t0}
  var y=RB.y; ctx.save();
  if(dark){ ctx.fillStyle='rgba(26,15,9,.62)'; rrect(150,y-30,768,96,22); ctx.fill(); }
  var base=dark?C.text:C.ink;
  T('रिकवरी स्केल: % पानी लौटा',168,y-34,{f:'Mukta',w:800,s:26,c:dark?'rgba(251,243,223,.92)':C.ink2,mw:330,sh:dark});
  ctx.fillStyle=dark?'rgba(251,243,223,.35)':C.paper3; rrect(RB.x0,y-5,RB.x1-RB.x0,10,5); ctx.fill();
  [96,97,98,99,100].forEach(function(p){ ctx.fillStyle=dark?C.text:C.inkS; ctx.fillRect(rx(p)-2,y-13,4,26); T(p+'%',rx(p),y+36,{f:'AZ',w:700,s:22,c:base,a:'center'}); });
  if(m.iss!=null&&u(t,m.iss,.3)>0){ var g=eo(u(t,m.iss+.1,.7)); ctx.fillStyle=C.blue; rrect(RB.x0,y-7,(rx(98)-RB.x0)*g,14,7); ctx.fill(); }
  if(m.suit!=null&&u(t,m.suit,.3)>0){ var g2=eo(u(t,m.suit+.1,.8)); ctx.fillStyle=C.orange; rrect(rx(98),y-7,(rx(99.92)-rx(98))*g2,14,7); ctx.fill(); }
  var it=[['iss',98,C.blue,'ISS 98%'],['suit',99.92,C.orange,'ज़रूरी 99.92%']];
  it.forEach(function(q){ var t0=m[q[0]]; if(t0==null) return; var p=pop(t,t0,.34); if(p.p<=0) return; var x=rx(q[1]); var pulse=hot===q[0]?(1+.2*Math.sin(t*7)):1;
    X(x,y,p.s*pulse,0,p.a,function(){ ctx.beginPath(); ctx.arc(x,y,15,0,7); ctx.fillStyle=q[2]; ctx.fill(); ctx.lineWidth=5; ctx.strokeStyle=dark?C.dark:C.paper; ctx.stroke(); });
    X(x,y,1,0,p.a,function(){ T(q[3],q[0]==='suit'?x+14:x,y-34,{f:'Mukta',w:800,s:28,c:q[0]==='suit'?(dark?'#ff9d6a':C.orangeS):(dark?C.blueL:C.blueS),a:q[0]==='suit'?'right':'center',ov:0}); }); });
  ctx.restore();
}
// ---- odometer (flat cells) ----
function odo(cx,cy,v,nd,cw,ch,o){
  o=o||{}; var dec=o.dec||0; var sz=o.s||ch*.9; var pw=Math.pow(10,dec); var vv=v*pw; var vi=Math.floor(vv), frac=vv-vi;
  var ncomma=o.comma===false?0:Math.floor((nd-1)/3); var commaW=cw*.4; var dotW=dec?cw*.42:0; var total=nd*cw+ncomma*commaW+dotW; var x=cx-total/2; var digs=[];
  for(var k=nd-1;k>=0;k--){ var p=Math.pow(10,k); var d=Math.floor(vi/p)%10; var fk=(k===0||((vi+1)%p===0))?frac:0; digs.push({k:k,d:d,f:clamp(fk),show:vi>=p||k<=dec}); }
  digs.forEach(function(g){
    ctx.save(); rrect(x,cy-ch/2,cw-8,ch,12); ctx.fillStyle=o.cell||C.cream; ctx.fill(); ctx.clip();
    if(g.show){ [0,1].forEach(function(j){ var dd=(g.d+j)%10; var yy=cy-(g.f)*ch+j*ch; ctx.fillStyle=o.ink||C.ink; ctx.font='700 '+sz+'px Teko,Mukta,sans-serif'; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText(String(dd),x+(cw-8)/2,yy+ch*.03); }); }
    ctx.restore(); x+=cw;
    if(dec&&g.k===dec){ ctx.fillStyle=o.cc||C.ink; ctx.beginPath(); ctx.arc(x+dotW/2-4,cy+ch*.36,7,0,7); ctx.fill(); x+=dotW; }
    else if(!dec||g.k>dec){ if(g.k%3===0&&g.k>0&&!dec){ T(',',x+commaW/2-2,cy+ch*.2,{f:'Teko',w:700,s:sz,c:o.cc||C.ink,a:'center',ov:1}); x+=commaW; } }
  });
  rec('card','',cx-total/2,cy-ch/2,cx+total/2,cy+ch/2,o);
}
function arrow(x0,y0,x1,y1,col,w,head){ctx.save();ctx.strokeStyle=col;ctx.fillStyle=col;ctx.lineWidth=w||10;ctx.lineCap='round';var a=Math.atan2(y1-y0,x1-x0),h=head||26;ctx.beginPath();ctx.moveTo(x0,y0);ctx.lineTo(x1-Math.cos(a)*h*.6,y1-Math.sin(a)*h*.6);ctx.stroke();ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x1-Math.cos(a-.45)*h,y1-Math.sin(a-.45)*h);ctx.lineTo(x1-Math.cos(a+.45)*h,y1-Math.sin(a+.45)*h);ctx.closePath();ctx.fill();ctx.restore();}
// headline: lines of segments [{t,k}]; keyed segment on a coloured block (rises from below its baseline). Display face Yatra One (400).
function head(lines,t,t0,o){
  o=o||{}; var S=o.s||104,y0=o.y||400,cx=o.cx||CX,mw=o.mw||768,lh=o.lh||1.1; var gap=S*.22,pad=18; var dk=CUR.dark;
  var wd=lines.map(function(l){var s=0;l.forEach(function(g,i){s+=measure(g.t,'Yatra',400,S)+(g.k?pad*2:0)+(i?gap:0)});return s;});
  var mx=Math.max.apply(0,wd), sc=Math.min(1,mw/mx);
  lines.forEach(function(l,i){
    var p=ob(u(t,t0+i*.09,.3)),a=clamp(u(t,t0+i*.09,.12)); if(p<=0) return;
    var yy=y0+i*S*lh*sc, x=cx-wd[i]*sc/2;
    X(cx,yy,1,0,a,function(){ctx.save();ctx.translate(0,(1-clamp(p,0,1))*46);ctx.translate(x,yy);ctx.scale(sc,sc);
      var xx=0; l.forEach(function(g,j){ if(j) xx+=gap; var w=measure(g.t,'Yatra',400,S);
        if(g.k){ ctx.fillStyle=g.sh||C.goldS; rrect(xx,-S*.52,w+pad*2,S*1.12,18); ctx.fill(); ctx.fillStyle=g.c||C.gold; rrect(xx,-S*.52,w+pad*2,S*1.06,18); ctx.fill(); xx+=pad; }
        T(g.t,xx,S*.02,{f:'Yatra',w:400,s:S,c:g.k?C.ink:(dk?C.text:C.ink),sh:dk&&!g.k}); xx+=w+(g.k?pad:0); }); ctx.restore();});
  });
}
// ground for paper (MG) shots: sand paper, construction grid, ambient light bands + a slow sun-disc (keeps every settled hold alive)
function ground(t,tone){
  ctx.fillStyle=tone||C.paper; ctx.fillRect(0,0,W,H);
  if(tone){ [0,.5].forEach(function(o){ var bp=(t/3.0+o)%1, bxx=-520+bp*(W+1040); var g=ctx.createLinearGradient(bxx-240,0,bxx+240,0); g.addColorStop(0,'rgba(180,240,0,0)'); g.addColorStop(.5,'rgba(180,240,0,.10)'); g.addColorStop(1,'rgba(180,240,0,0)'); ctx.fillStyle=g; ctx.beginPath(); ctx.moveTo(bxx-20,0); ctx.lineTo(bxx+460,0); ctx.lineTo(bxx+20,H); ctx.lineTo(bxx-460,H); ctx.closePath(); ctx.fill(); }); return; }
  ctx.strokeStyle=C.grid; ctx.lineWidth=2; ctx.globalAlpha=.55;
  for(var x=150;x<=918;x+=96){ ctx.beginPath(); ctx.moveTo(x,140); ctx.lineTo(x,1536); ctx.stroke(); }
  for(var y=140;y<=1536;y+=96){ ctx.beginPath(); ctx.moveTo(150,y); ctx.lineTo(918,y); ctx.stroke(); }
  ctx.globalAlpha=1;
  // big flat sun semicircle sinking slowly behind the grid (bauhaus shape; motion = slow rise/fall)
  var sy=1740+Math.sin(t*.35)*26; ctx.fillStyle=C.paper2; ctx.beginPath(); ctx.arc(CX+Math.sin(t*.2)*30,sy,520,Math.PI,0); ctx.fill();
  ctx.fillStyle=C.paper3; ctx.beginPath(); ctx.arc(CX+Math.sin(t*.2)*30,sy,330,Math.PI,0); ctx.fill();
  // two ambient light bands crossing the frame (behind all content)
  [0,.5].forEach(function(o){ var bp=(t/3.0+o)%1, bxx=-520+bp*(W+1040); ctx.save(); var bg2=ctx.createLinearGradient(bxx-240,0,bxx+240,0); bg2.addColorStop(0,'rgba(255,248,228,0)'); bg2.addColorStop(.5,'rgba(255,248,228,.42)'); bg2.addColorStop(1,'rgba(255,248,228,0)');
    ctx.fillStyle=bg2; ctx.beginPath(); ctx.moveTo(bxx-240+220,0); ctx.lineTo(bxx+240+220,0); ctx.lineTo(bxx+240-220,H); ctx.lineTo(bxx-240-220,H); ctx.closePath(); ctx.fill(); ctx.restore(); });
}
// scrim on footage shots: top and bottom darkening so cream text reads (soft, not a box)
function scrim(){
  var g=ctx.createLinearGradient(0,0,0,700); g.addColorStop(0,'rgba(26,15,9,.80)'); g.addColorStop(1,'rgba(26,15,9,0)'); ctx.fillStyle=g; ctx.fillRect(0,0,W,700);
  g=ctx.createLinearGradient(0,1130,0,1860); g.addColorStop(0,'rgba(26,15,9,0)'); g.addColorStop(.36,'rgba(26,15,9,.72)'); g.addColorStop(.62,'rgba(26,15,9,.64)'); g.addColorStop(1,'rgba(26,15,9,0)'); ctx.fillStyle=g; ctx.fillRect(0,1130,W,730);
}
window.K={W:W,H:H,CX:CX,ctx:ctx,C:C,clamp:clamp,u:u,eo:eo,eio:eio,ob:ob,lerp:lerp,T:T,measure:measure,card:card,rrect:rrect,X:X,pop:pop,chip:chip,thimble:thimble,bottle:bottle,drop:drop,odo:odo,ribbon:ribbon,rx:rx,RB:RB,arrow:arrow,head:head,ground:ground,scrim:scrim,REC:REC,CUR:CUR};
})();
