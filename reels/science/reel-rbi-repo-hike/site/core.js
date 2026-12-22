// Core helpers: palette, easing, text/card primitives (with a bounding-box recorder for the lint), odometer, icons.
(function(){
var W=1080,H=1920,CX=534;
var cv=document.getElementById('c'),ctx=cv.getContext('2d');
var C={ground:'#0d2b25',ground2:'#081b17',paper:'#f3ead2',paper2:'#e2d5b0',text:'#f4eedc',amber:'#ffb21f',red:'#ff5442',green:'#35d07f',lime:'#b4f000',muted:'#9fb5ab',ink:'#10201b',shadow:'#04100d',rule:'rgba(16,32,27,.13)'};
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
// text: y is the vertical centre
function T(s,x,y,o){
  o=o||{}; var f=o.f||'Hind',w=o.w||600,sz=o.s||40,al=o.a||'left';
  ctx.save(); ctx.font=w+' '+sz+'px '+f+(f==='JBM'?',monospace':',Hind,sans-serif');
  if(o.ls) ctx.letterSpacing=o.ls+'px';
  var tw=ctx.measureText(s).width;
  if(o.mw&&tw>o.mw){ sz=sz*o.mw/tw; ctx.font=w+' '+sz+'px '+f+(f==='JBM'?',monospace':',Hind,sans-serif'); tw=ctx.measureText(s).width; }
  ctx.textAlign='left'; ctx.textBaseline='middle';
  var x0=al==='center'?x-tw/2:al==='right'?x-tw:x;
  if(o.sh){ ctx.shadowColor='rgba(0,0,0,.55)'; ctx.shadowBlur=14; ctx.shadowOffsetY=4; }
  if(o.hs){ ctx.fillStyle=o.hsc||C.shadow; ctx.fillText(s,x0+o.hs,y+o.hs); }
  if(o.st){ ctx.lineJoin='round'; ctx.lineWidth=o.st; ctx.strokeStyle=o.stc||C.ink; ctx.strokeText(s,x0,y); }
  ctx.fillStyle=o.c||C.text; ctx.fillText(s,x0,y);
  ctx.restore();
  rec('t',s,x0,y-sz*.55,x0+tw,y+sz*.55,o);
  return {w:tw,x0:x0,s:sz};
}
function measure(s,f,w,sz){ctx.save();ctx.font=w+' '+sz+'px '+f+',Hind,sans-serif';var m=ctx.measureText(s).width;ctx.restore();return m;}
function path(pts){ctx.beginPath();pts.forEach(function(p,i){i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1])});ctx.closePath();}
// clip-corner ledger card (top-right corner cut), hard offset shadow, ink border
function card(x,y,w,h,o){
  o=o||{}; var cut=o.cut==null?26:o.cut, sh=o.sh==null?10:o.sh;
  var pts=[[x,y],[x+w-cut,y],[x+w,y+cut],[x+w,y+h],[x,y+h]];
  ctx.save();
  if(sh){ ctx.translate(sh,sh); path(pts); ctx.fillStyle=C.shadow; ctx.globalAlpha*=.9; ctx.fill(); ctx.translate(-sh,-sh); ctx.globalAlpha/=.9; }
  path(pts); ctx.fillStyle=o.fill||C.paper; ctx.fill();
  if(o.rules!==false && (o.fill||C.paper)===C.paper){ ctx.save(); path(pts); ctx.clip(); ctx.strokeStyle=C.rule; ctx.lineWidth=2; for(var yy=y+58;yy<y+h;yy+=58){ctx.beginPath();ctx.moveTo(x,yy);ctx.lineTo(x+w,yy);ctx.stroke();} ctx.strokeStyle='rgba(255,84,66,.35)'; ctx.beginPath();ctx.moveTo(x+46,y);ctx.lineTo(x+46,y+h);ctx.stroke(); ctx.restore(); }
  path(pts); ctx.lineWidth=o.bw||5; ctx.strokeStyle=o.stroke||C.ink; ctx.lineJoin='miter'; ctx.stroke();
  ctx.restore();
  rec('card','',x,y,x+w+sh,y+h+sh,o);
}
function rrect(x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.lineTo(x+w-r,y);ctx.quadraticCurveTo(x+w,y,x+w,y+r);ctx.lineTo(x+w,y+h-r);ctx.quadraticCurveTo(x+w,y+h,x+w-r,y+h);ctx.lineTo(x+r,y+h);ctx.quadraticCurveTo(x,y+h,x,y+h-r);ctx.lineTo(x,y+r);ctx.quadraticCurveTo(x,y,x+r,y);ctx.closePath();}
// transform wrapper: pop in about (cx,cy)
function X(cx,cy,sc,rot,alpha,fn){ctx.save();ctx.translate(cx,cy);ctx.rotate((rot||0)*Math.PI/180);ctx.scale(sc,sc);ctx.translate(-cx,-cy);ctx.globalAlpha*=alpha;fn();ctx.restore();}
function pop(t,t0,d){var p=u(t,t0,d||.32);return {p:p,s:p<=0?0:ob(p),a:clamp(p*5)};}
// tab chip (flag shape): label chip
function chip(txt,x,y,o){
  o=o||{}; var sz=o.s||38, f=o.f||'Hind', w=o.w||600; var tw=measure(txt,f,w,sz); var pw=o.pw==null?24:o.pw, h=o.h||sz*1.55;
  var pts=[[x,y],[x+tw+pw*2,y],[x+tw+pw*2+h*.35,y+h/2],[x+tw+pw*2,y+h],[x,y+h]];
  ctx.save(); ctx.translate(5,5); path(pts); ctx.fillStyle=C.shadow; ctx.fill(); ctx.translate(-5,-5);
  path(pts); ctx.fillStyle=o.fill||C.amber; ctx.fill(); ctx.lineWidth=4; ctx.strokeStyle=C.ink; ctx.stroke(); ctx.restore();
  T(txt,x+pw,y+h/2,{f:f,w:w,s:sz,c:o.c||C.ink});
  rec('card','',x,y,x+tw+pw*2+h*.35,y+h,o);
  return tw+pw*2+h*.35;
}
// odometer
function odo(cx,cy,v,nd,cw,ch,o){
  o=o||{}; var sz=o.s||ch*.86; var ncomma=Math.floor((nd-1)/3); var commaW=cw*.42; var total=nd*cw+ncomma*commaW; var x=cx-total/2;
  var vi=Math.floor(v), frac=v-vi;
  var digs=[]; for(var k=nd-1;k>=0;k--){
    var p=Math.pow(10,k); var d=Math.floor(vi/p)%10;
    var fk=(k===0||((vi+1)%p===0))?frac:0; // a place rolls only while every lower place is carrying
    fk=clamp(fk); var show=vi>=p||k===0; digs.push({k:k,d:d,f:fk,show:show});
  }
  digs.forEach(function(g,i){
    var cxx=x; ctx.save(); rrect(cxx,cy-ch/2,cw-8,ch,10); ctx.fillStyle=o.cell||C.paper; ctx.fill(); ctx.lineWidth=4; ctx.strokeStyle=C.ink; ctx.stroke(); ctx.clip();
    if(g.show){ [0,1].forEach(function(j){ var dd=(g.d+j)%10; var yy=cy-(g.f)*ch+j*ch; ctx.fillStyle=o.ink||C.ink; ctx.font='700 '+sz+'px Khand,Hind,sans-serif'; ctx.textAlign='center'; ctx.textBaseline='middle'; ctx.fillText(String(dd),cxx+(cw-8)/2,yy+ch*.04); }); }
    ctx.restore();
    x+=cw; if(g.k%3===0&&g.k>0){ T(',',x+commaW/2-2,cy+ch*.18,{f:'Khand',w:700,s:sz,c:o.cc||C.text,a:'center',ov:1}); x+=commaW; }
  });
  rec('card','',cx-total/2,cy-ch/2,cx+total/2,cy+ch/2,o);
}
// icons (centre cx,cy; size s)
function iconBank(cx,cy,s,col){ctx.save();ctx.translate(cx,cy);ctx.scale(s/100,s/100);ctx.fillStyle=col;ctx.strokeStyle=C.ink;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-48,-14);ctx.lineTo(0,-50);ctx.lineTo(48,-14);ctx.closePath();ctx.fill();ctx.stroke();[-34,-12,12,34].forEach(function(x){ctx.fillRect(x-7,-8,14,44);ctx.strokeRect(x-7,-8,14,44)});ctx.fillRect(-50,40,100,10);ctx.strokeRect(-50,40,100,10);ctx.restore();}
function iconHouse(cx,cy,s,col){ctx.save();ctx.translate(cx,cy);ctx.scale(s/100,s/100);ctx.fillStyle=col;ctx.strokeStyle=C.ink;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-50,-4);ctx.lineTo(0,-48);ctx.lineTo(50,-4);ctx.lineTo(38,-4);ctx.lineTo(38,44);ctx.lineTo(-38,44);ctx.lineTo(-38,-4);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle=C.ink;ctx.fillRect(-10,12,20,32);ctx.restore();}
function iconRupee(cx,cy,s,col){ctx.save();ctx.translate(cx,cy);ctx.beginPath();ctx.arc(0,0,s/2,0,7);ctx.fillStyle=col;ctx.fill();ctx.lineWidth=s*.06;ctx.strokeStyle=C.ink;ctx.stroke();ctx.restore();T('₹',cx,cy+s*.02,{f:'Khand',w:700,s:s*.62,c:C.ink,a:'center'});}
function coin(cx,cy,r,col){ctx.save();ctx.beginPath();ctx.arc(cx,cy,r,0,7);ctx.fillStyle=col||C.amber;ctx.fill();ctx.lineWidth=4;ctx.strokeStyle=C.ink;ctx.stroke();ctx.beginPath();ctx.arc(cx,cy,r*.7,0,7);ctx.lineWidth=2;ctx.stroke();ctx.restore();T('₹',cx,cy+1,{f:'Khand',w:700,s:r*1.1,c:C.ink,a:'center'});}
function arrow(x0,y0,x1,y1,col,w,head){ctx.save();ctx.strokeStyle=col;ctx.fillStyle=col;ctx.lineWidth=w||10;ctx.lineCap='round';var a=Math.atan2(y1-y0,x1-x0),h=head||26;ctx.beginPath();ctx.moveTo(x0,y0);ctx.lineTo(x1-Math.cos(a)*h*.6,y1-Math.sin(a)*h*.6);ctx.stroke();ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x1-Math.cos(a-.45)*h,y1-Math.sin(a-.45)*h);ctx.lineTo(x1-Math.cos(a+.45)*h,y1-Math.sin(a+.45)*h);ctx.closePath();ctx.fill();ctx.restore();}
// headline: lines of segments [{t,k}], keyed segment on an amber block
function head(lines,t,t0,o){
  o=o||{}; var S=o.s||118,y0=o.y||330,cx=o.cx||CX,mw=o.mw||768,lh=o.lh||1.02; var gap=S*.26,pad=16;
  var wd=lines.map(function(l){var s=0;l.forEach(function(g,i){s+=measure(g.t,'Khand',700,S)+(g.k?pad*2:0)+(i?gap:0)});return s;});
  var mx=Math.max.apply(0,wd), sc=Math.min(1,mw/mx);
  lines.forEach(function(l,i){
    var p=ob(u(t,t0+i*.09,.3)),a=clamp(u(t,t0+i*.09,.12)); if(p<=0) return;
    var yy=y0+i*S*lh*sc, x=cx-wd[i]*sc/2;
    var sh=(1-u(t,t0+i*.09,.35))*5*Math.sin(t*90);
    X(cx,yy,1,0,a,function(){ctx.save();ctx.translate(sh,(1-clamp(p,0,1))*46);ctx.translate(x,yy);ctx.scale(sc,sc);
      var xx=0; l.forEach(function(g,j){ if(j) xx+=gap; var w=measure(g.t,'Khand',700,S);
        if(g.k){ ctx.save(); ctx.translate(6,6); ctx.fillStyle=C.shadow; ctx.fillRect(xx,-S*.56,w+pad*2,S*1.12); ctx.restore(); ctx.fillStyle=g.c||C.amber; ctx.fillRect(xx,-S*.56,w+pad*2,S*1.12); ctx.lineWidth=4; ctx.strokeStyle=C.ink; ctx.strokeRect(xx,-S*.56,w+pad*2,S*1.12); xx+=pad; }
        T(g.t,xx,S*.04,{f:'Khand',w:700,s:S,c:g.k?C.ink:C.text,hs:g.k?0:5,hsc:C.shadow}); xx+=w+(g.k?pad:0); }); ctx.restore();});
  });
}
// ground for MG shots
function ground(t,tone){
  ctx.fillStyle=tone||C.ground; ctx.fillRect(0,0,W,H);
  var g=ctx.createRadialGradient(CX,520,60,CX,700,1100); g.addColorStop(0,'rgba(255,178,31,.10)'); g.addColorStop(1,'rgba(0,0,0,0)'); ctx.fillStyle=g; ctx.fillRect(0,0,W,H);
  ctx.strokeStyle='rgba(244,238,220,.055)'; ctx.lineWidth=2; var off=(t*14)%64; for(var y=-64+off;y<H;y+=64){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke();}
  var by=((t*.42)%1.4-.2)*H, bg=ctx.createLinearGradient(0,by-170,0,by+170); bg.addColorStop(0,'rgba(255,214,120,0)'); bg.addColorStop(.5,'rgba(255,214,120,.085)'); bg.addColorStop(1,'rgba(255,214,120,0)'); ctx.fillStyle=bg; ctx.fillRect(0,by-170,W,340); // ledger scan band (ambient)
  ctx.strokeStyle='rgba(255,178,31,.10)'; ctx.beginPath();ctx.moveTo(110,0);ctx.lineTo(110,H);ctx.stroke(); ctx.beginPath();ctx.moveTo(970,0);ctx.lineTo(970,H);ctx.stroke();
}
function scrim(){
  var g=ctx.createLinearGradient(0,0,0,600); g.addColorStop(0,'rgba(5,16,13,.80)'); g.addColorStop(1,'rgba(5,16,13,0)'); ctx.fillStyle=g; ctx.fillRect(0,0,W,600);
  g=ctx.createLinearGradient(0,1150,0,1860); g.addColorStop(0,'rgba(5,16,13,0)'); g.addColorStop(.36,'rgba(5,16,13,.72)'); g.addColorStop(.62,'rgba(5,16,13,.66)'); g.addColorStop(1,'rgba(5,16,13,0)'); ctx.fillStyle=g; ctx.fillRect(0,1150,W,710);
}
window.K={W:W,H:H,CX:CX,ctx:ctx,C:C,clamp:clamp,u:u,eo:eo,eio:eio,ob:ob,lerp:lerp,T:T,measure:measure,card:card,rrect:rrect,X:X,pop:pop,chip:chip,odo:odo,iconBank:iconBank,iconHouse:iconHouse,iconRupee:iconRupee,coin:coin,arrow:arrow,head:head,ground:ground,scrim:scrim,path:path,REC:REC,CUR:CUR};
})();
