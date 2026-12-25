(function(){
var k=K,ctx=k.ctx,C=k.C,SP=k.SP,T=k.T,u=k.u,clamp=k.clamp,CX=k.CX,X=k.X,pop=k.pop,card=k.card,chip=k.chip,eo=k.eo,eio=k.eio,ob=k.ob,lerp=k.lerp,rrect=k.rrect,pcut=k.pcut,measure=k.measure,arrow=k.arrow;
var SEN={}; TL.sentences.forEach(function(s){SEN[s.id]=s;});
function A(id){return SEN[id].a} function B(id){return SEN[id].b} function TKN(id,i){return SEN[id].toks[i][1]}
// Scenes (voice-aligned, cut 0.1 s before the word). 1,2,3,4,6,8,10,11,12,13,14 carry footage in the slide; 5,7,9 are diagram cards; 15 = end card.
var S=[0,A('g1b')-.1,A('g2a')-.1,A('g2b')-.1,A('g3a')-.1,A('g4a')-.1,A('g5a')-.1,TKN('g5b',1)-.1,A('g7a')-.1,A('g8a')-.1,A('g9a')-.1,A('g10a')-.1,A('g10b')-.1,B('g10b')+.12,TKN('g11a',4)-.1,60];
var NS=15;
var CLIPS={1:1,2:1,3:1,4:1,6:1,8:1,10:1,11:1,12:1,13:1,14:1};
var SX=150,SY=314,SW=768,SH=1000, SC={};
var RL=[.5,.5,.5,.5,.5,.5,.5]; // spectrum rail brightness per colour (the through-line), set by each scene
function setRail(a){ for(var i=0;i<7;i++) RL[i]=a[i]; }
// ---- chrome shared by footage scenes: table shadow, bezel, loupe corner marks, glass sheen, scrims, labels ----
var FULLS={1:1,3:1,4:1,5:1,6:1,7:1,8:1,9:1,10:1,12:1,13:1,14:1}; k.FULLS=FULLS;
function slide(t,loc,n,o){
  o=o||{};
  if(FULLS[n]){ // full-bleed footage scene: footage fills the top 1290 px; bottom scrim, blue baseline, AI tag and source line over the picture
    var gb=ctx.createLinearGradient(0,1010,0,1290); gb.addColorStop(0,'rgba(4,10,22,0)'); gb.addColorStop(1,'rgba(4,10,22,.6)'); ctx.fillStyle=gb; ctx.fillRect(0,1010,1080,280);
    ctx.fillStyle=C.blue; ctx.fillRect(0,1290,1080,10);
    var pw=((t/3.4)%1.5)-.25, cw=-200+1480*pw; ctx.save(); ctx.beginPath(); ctx.rect(0,0,1080,1290); ctx.clip(); var sw=ctx.createLinearGradient(cw-90,0,cw+90,0); sw.addColorStop(0,'rgba(255,255,255,0)'); sw.addColorStop(.5,'rgba(255,255,255,.09)'); sw.addColorStop(1,'rgba(255,255,255,0)'); ctx.fillStyle=sw; ctx.beginPath(); ctx.moveTo(cw-90,0); ctx.lineTo(cw+250,0); ctx.lineTo(cw+90,1290); ctx.lineTo(cw-250,1290); ctx.closePath(); ctx.fill(); ctx.restore();
    T(o.tag||'AI VIDEO · ILLUSTRATIVE',150,1274,{f:'Chivo',w:700,s:24,c:'#f4f8fc',ls:1.5,mw:560,sh:1});
    if(o.src){ var a0=clamp(u(loc,.4,.4)); X(CX,1244,1,0,a0,function(){ T(o.src,150,1244,{f:'Hind',w:600,s:29,c:'#f4f8fc',sh:1,mw:768}); }); }
    return; }
  ctx.save(); ctx.beginPath(); ctx.rect(0,0,1080,1920); ctx.rect(SX,SY,SW,SH); ctx.clip('evenodd'); ctx.shadowColor='rgba(15,27,45,.38)'; ctx.shadowBlur=34; ctx.shadowOffsetY=14; ctx.fillStyle='#0b1424'; ctx.fillRect(SX,SY,SW,SH); ctx.restore();
  ctx.save(); ctx.lineWidth=12; ctx.strokeStyle='#0b1424'; ctx.strokeRect(SX+6,SY+6,SW-12,SH-12); ctx.restore();
  var g=ctx.createLinearGradient(0,SY,0,SY+230); g.addColorStop(0,'rgba(6,12,24,.55)'); g.addColorStop(1,'rgba(6,12,24,0)'); ctx.fillStyle=g; ctx.fillRect(SX,SY,SW,230);
  g=ctx.createLinearGradient(0,SY+SH-250,0,SY+SH); g.addColorStop(0,'rgba(6,12,24,0)'); g.addColorStop(1,'rgba(6,12,24,.62)'); ctx.fillStyle=g; ctx.fillRect(SX,SY+SH-250,SW,250);
  // glass sheen sweeping across the slide (transmitted light), never a wipe
  var p=((t/3.4)%1.5)-.25, cx=SX-200+(SW+400)*p; ctx.save(); ctx.beginPath(); ctx.rect(SX,SY,SW,SH); ctx.clip(); var sg=ctx.createLinearGradient(cx-90,0,cx+90,0); sg.addColorStop(0,'rgba(255,255,255,0)'); sg.addColorStop(.5,'rgba(255,255,255,.11)'); sg.addColorStop(1,'rgba(255,255,255,0)'); ctx.fillStyle=sg; ctx.beginPath(); ctx.moveTo(cx-90,SY); ctx.lineTo(cx+250,SY); ctx.lineTo(cx+90,SY+SH); ctx.lineTo(cx-250,SY+SH); ctx.closePath(); ctx.fill(); ctx.restore();
  // loupe corner marks (signal blue)
  ctx.save(); ctx.strokeStyle=C.blue; ctx.lineWidth=5; ctx.lineCap='square'; var L=46,m=-16; [[SX,SY,-1,-1],[SX+SW,SY,1,-1],[SX,SY+SH,-1,1],[SX+SW,SY+SH,1,1]].forEach(function(c){ var x=c[0]+c[2]*m,y=c[1]+c[3]*m; ctx.beginPath(); ctx.moveTo(x-c[2]*L,y); ctx.lineTo(x,y); ctx.lineTo(x,y-c[3]*L); ctx.stroke(); }); ctx.restore();
  T(o.tag||'AI VIDEO · ILLUSTRATIVE',SX+24,SY+34,{f:'Chivo',w:700,s:25,c:C.white,sh:1,ls:1.5,mw:SW-48});
  if(o.src){ var a=clamp(u(loc,.4,.4)); X(CX,SY+SH-36,1,0,a,function(){ T(o.src,SX+24,SY+SH-36,{f:'Hind',w:600,s:26,c:C.white,sh:1,mw:SW-48}); }); }
}
// MG paper sheet inside the slide window
function sheet(t,loc,tag){
  card(SX+10,SY+4,SW-20,SH-8,{fill:C.paper,shade:C.paperS,edge:C.ink2,bw:3,c:34});
  // light table light: a soft blue-tinted band crosses the paper continuously (pure function of t)
  [0,.5].forEach(function(ph){ var pp=((t/2.6+ph)%1), cx=SX-160+(SW+320)*pp; ctx.save(); ctx.beginPath(); ctx.rect(SX+10,SY+4,SW-20,SH-8); ctx.clip(); var sg=ctx.createLinearGradient(cx-130,0,cx+130,0); sg.addColorStop(0,'rgba(80,130,200,0)'); sg.addColorStop(.5,'rgba(80,130,200,.16)'); sg.addColorStop(1,'rgba(80,130,200,0)'); ctx.fillStyle=sg; ctx.beginPath(); ctx.moveTo(cx-130,SY); ctx.lineTo(cx+230,SY); ctx.lineTo(cx+130,SY+SH); ctx.lineTo(cx-230,SY+SH); ctx.closePath(); ctx.fill(); ctx.restore(); });
  T(tag||'ILLUSTRATIVE DIAGRAM',SX+40,SY+44,{f:'Chivo',w:700,s:25,c:C.slate,ls:1.5,mw:SW-90});
}
function srcline(txt,loc,dark){ var a=clamp(u(loc,.4,.4)); X(CX,SY+SH-36,1,0,a,function(){ T(txt,SX+36,SY+SH-34,{f:'Hind',w:600,s:26,c:dark?C.slate:C.white,sh:!dark,mw:SW-72}); }); }
function photons(pts,t,spd,n,col,r,al){ // dots travelling along a polyline, evenly spaced, looping (pure function of t)
  var L=[],tot=0; for(var i=1;i<pts.length;i++){ var d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]); L.push(d); tot+=d; }
  for(var q=0;q<n;q++){ var f=((t*spd/tot)+q/n)%1, d=f*tot, j=0; while(j<L.length-1&&d>L[j]){ d-=L[j]; j++; } var u2=L[j]?d/L[j]:0;
    var x=pts[j][0]+(pts[j+1][0]-pts[j][0])*u2, y=pts[j][1]+(pts[j+1][1]-pts[j][1])*u2; ctx.save(); ctx.globalAlpha=(al||1)*Math.sin(f*Math.PI)*.95; ctx.fillStyle=col; ctx.shadowColor=col; ctx.shadowBlur=14; ctx.beginPath(); ctx.arc(x,y,r,0,7); ctx.fill(); ctx.restore(); } }
function sweepBand(t){ // ambient: a soft light band crossing the whole table
  var p=((t/4.2)%1.7)-.35, cx=-200+(1080+400)*p; var sg=ctx.createLinearGradient(cx-140,0,cx+140,0); sg.addColorStop(0,'rgba(255,255,255,0)'); sg.addColorStop(.5,'rgba(255,255,255,.22)'); sg.addColorStop(1,'rgba(255,255,255,0)');
  ctx.save(); ctx.beginPath(); ctx.rect(0,0,1080,SY-8); ctx.rect(0,SY+SH+10,1080,1920-(SY+SH+10)); ctx.clip(); ctx.fillStyle=sg; ctx.beginPath(); ctx.moveTo(cx-140,0); ctx.lineTo(cx+360,0); ctx.lineTo(cx+140,1920); ctx.lineTo(cx-360,1920); ctx.closePath(); ctx.fill(); ctx.restore();
}
k.sweepBand=sweepBand;
function eyebrow(t,n){
  if(n===NS) return;
  var bl=((t*1.2)%1)<.6; ctx.fillStyle=FULLS[n]?'#f4f8fc':C.blue; ctx.beginPath(); ctx.arc(162,168,8,0,7); ctx.fill(); if(bl){ ctx.strokeStyle=FULLS[n]?'#f4f8fc':C.blue; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(162,168,15,0,7); ctx.stroke(); }
  T('nerdlogic.co',918,168,{f:'Chivo',w:700,s:28,c:FULLS[n]?'#f4f8fc':C.slate,a:'right',mw:260,sh:FULLS[n]?1:0});
}
k.eyebrow=eyebrow;
function rail(t){ // spectrum rail (through-line): violet to red under the slide
  var x0=150,w=768,y=1330,h=11,sw=w/7;
  for(var i=0;i<7;i++){ ctx.save(); ctx.globalAlpha=.25+.75*RL[i]; ctx.fillStyle=SP[i]; ctx.fillRect(x0+i*sw+(i?2:0),y,sw-(i?2:0)-(i<6?0:0),h); ctx.restore(); }
  for(var j=0;j<7;j++){ if(RL[j]>.9){ var pu=.5+.5*Math.sin(t*5+j); ctx.save(); ctx.globalAlpha=.25*pu; ctx.fillStyle=SP[j]; ctx.fillRect(x0+j*sw-4,y-6,sw+8,h+12); ctx.restore(); } }
}
k.rail=rail;
function stamp(txt,cx,cy,t,t0,rot,col,sz,f){
  var p=ob(u(t,t0,.22)); if(p<=0) return; var shake=(1-u(t,t0,.4))*5*Math.sin(t*80); f=f||'Yatra'; sz=sz||80;
  X(cx+shake,cy,Math.min(p,1.4),rot,clamp(u(t,t0,.08)),function(){ var w=measure(txt,f,400,sz)+56,h=sz*1.3; ctx.save(); ctx.translate(cx-w/2,cy-h/2); ctx.lineWidth=7; ctx.strokeStyle=col; ctx.fillStyle='rgba(251,250,245,.9)'; rrect(0,0,w,h,12); ctx.fill(); ctx.stroke(); ctx.restore(); T(txt,cx,cy+2,{f:f,w:400,s:sz,c:col,a:'center'}); });
}
// ---------------------------------------------------------------- 1 hook: sea
function slamHead(ws,t,o){ // word-synced slam headline: each word lands on its spoken time with an overshoot
  var S=o.s,y=o.y,pad=16,gap=S*.22; var wd=ws.map(function(w){ return k.measure(w.t,'Yatra',400,S)+(w.k?pad*2:0); });
  var tot=wd.reduce(function(a,b){return a+b;},0)+gap*(ws.length-1), sc=Math.min(1,768/tot), x=CX-tot*sc/2;
  ws.forEach(function(w,i){ var ww=wd[i]*sc, p=k.ob(k.u(t,w.at,.2)), x0=x; x+=ww+gap*sc; if(p<=0) return; var sz=1+(1-Math.min(p,1))*.9, al=clamp(u(t,w.at,.07));
    X(x0+ww/2,y,sz,0,al,function(){ ctx.save(); ctx.translate(x0,y); ctx.scale(sc,sc);
      if(w.k){ ctx.fillStyle=C.blueS; k.pcut(0,-S*.64,wd[i],S*1.26,S*.2); ctx.fill(); ctx.fillStyle=C.blue; k.pcut(0,-S*.64,wd[i],S*1.2,S*.2); ctx.fill(); T(w.t,pad,S*.04,{f:'Yatra',w:400,s:S,c:C.white}); }
      else T(w.t,0,S*.04,{f:'Yatra',w:400,s:S,c:'#f4f8fc',sh:1}); ctx.restore(); }); });
}
function flash(t,t0,d,al){ var p=u(t,t0,d); if(p>0&&p<1){ ctx.save(); ctx.globalAlpha=al*(1-p); ctx.fillStyle='#ffffff'; ctx.fillRect(0,0,1080,1290); ctx.restore(); } }
function bandSweep(t,t0,y0,y1){ var p=u(t,t0,.26); if(p>0&&p<1){ var x=-300+1680*p; ctx.save(); ctx.beginPath(); ctx.rect(0,y0,1080,y1-y0); ctx.clip(); var g=ctx.createLinearGradient(x,0,x+260,0); SP.forEach(function(c,q){ g.addColorStop(q/6,c); }); ctx.globalAlpha=.85; ctx.fillStyle=g; ctx.fillRect(x,y0,260,y1-y0); ctx.restore(); } }
SC[1]=function(t,l){ setRail([.3,1,.45,.3,.3,.3,.3]); var V=window.__V||'0';
  if(V!=='0'){ var TN=TKN('g1a',1), d=t-TN; ctx.save(); if(d>0&&d<.32) ctx.translate(9*Math.sin(d*95)*(1-d/.32),6*Math.cos(d*75)*(1-d/.32));
    var gs=ctx.createLinearGradient(0,0,0,520); gs.addColorStop(0,'rgba(4,10,22,.72)'); gs.addColorStop(1,'rgba(4,10,22,0)'); ctx.fillStyle=gs; ctx.fillRect(0,0,1080,520);
    slamHead([{t:'समुद्र',at:.0},{t:'नीला',at:TN,k:1},{t:'क्यों?',at:TKN('g1a',2)}],t,{y:262,s:104});
    bandSweep(t,TN-.02,205,335);
    if(V==='A'){ flash(t,0,.16,.8); for(var q=0;q<44;q++){ var tb=.05+(q%11)*.045, tt=t-tb; if(tt>0&&tt<1.1){ var vx=((q*137)%240)-120, vy=420+((q*61)%360); var px=170+((q*97)%740)+vx*tt*.5, py=1290-vy*tt+620*tt*tt; ctx.save(); ctx.beginPath(); ctx.rect(0,0,1080,1290); ctx.clip(); ctx.globalAlpha=Math.max(0,1-tt/1.1)*.9; ctx.fillStyle='#ffffff'; ctx.beginPath(); ctx.arc(px,py,3+(q%4),0,7); ctx.fill(); ctx.restore(); } } }
    if(V==='B'){ for(var rr=0;rr<7;rr++){ var rp=u(t,rr*.035,.46); if(rp>0&&rp<1){ ctx.save(); ctx.beginPath(); ctx.rect(0,0,1080,1290); ctx.clip(); ctx.globalAlpha=.8*(1-rp); ctx.strokeStyle=SP[rr]; ctx.lineWidth=14; ctx.beginPath(); ctx.arc(540,640,40+rp*700,0,7); ctx.stroke(); ctx.restore(); } } flash(t,TN-.03,.2,.9); }
    slide(t,l,1,{});
    var bn=t-TN; if(bn>0&&bn<.6){ ctx.save(); ctx.globalAlpha=Math.max(0,.9*(1-bn/.6)); ctx.strokeStyle=C.cyan; ctx.lineWidth=12; ctx.beginPath(); ctx.arc(SX+SW/2,SY+520,60+bn*800,0,7); ctx.stroke(); ctx.restore(); }
    var a2=pop(t,.2,.3); X(150,1190,a2.s,0,a2.a,function(){ chip('इस रंग के पीछे एक खोज है',150,1160,{s:34,fill:C.blue,shade:C.blueS}); });
    ctx.restore(); return; }
  k.head([[{t:'समुद्र'},{t:'नीला',k:1},{t:'क्यों?'}]],t,-.4,{y:262,s:104,ink:'#f4f8fc'});
  slide(t,l,1,{});
  var bn=t-TKN('g1a',1); if(bn>0&&bn<.6){ ctx.save(); ctx.globalAlpha=Math.max(0,.9*(1-bn/.6)); ctx.strokeStyle=C.cyan; ctx.lineWidth=12; ctx.beginPath(); ctx.arc(SX+SW/2,SY+520,60+bn*800,0,7); ctx.stroke(); ctx.restore(); }
  var a=pop(t,.2,.3); X(150,1190,a.s,0,a.a,function(){ chip('इस रंग के पीछे एक खोज है',150,1160,{s:34,fill:C.blue,shade:C.blueS}); });
};
// ---------------------------------------------------------------- 2 the Nobel payoff, previewed
SC[2]=function(t,l){ setRail([.3,.4,.3,.3,1,1,.3]); var V2=window.__V||'0'; if(V2!=='0') flash(t,TKN('g1b',6)-.02,.22,.55);
  k.head([[{t:'एक भारतीय,'},{t:'एक नोबेल',k:1,c:C.amberS,sh:'#8a4304'}]],t,A('g1b')-.1+.05,{y:246,s:70});
  slide(t,l,2,{tag:'AI-ANIMATED PORTRAIT · ILLUSTRATIVE'});
  var tn=TKN('g1b',6); // gold burst + flash on the word "नोबेल" (physics: ballistic sparks, gravity)
  var bu=t-tn; if(bu>0&&bu<1.4){ var bx=SX+SW/2,by=SY+SH-170; ctx.save(); ctx.beginPath(); ctx.rect(SX,SY,SW,SH); ctx.clip(); for(var q=0;q<70;q++){ var an=-2.7+q/70*2.24+(q%3)*.04, sp=330+((q*53)%330), px=bx+Math.cos(an)*sp*bu*1.5, py=by+Math.sin(an)*sp*bu+520*bu*bu; ctx.globalAlpha=Math.max(0,1-bu/1.4); ctx.fillStyle=q%2?'#ffd25a':'#ffffff'; ctx.beginPath(); ctx.arc(px,py,7+(q%7),0,7); ctx.fill(); } ctx.globalAlpha=Math.max(0,.9*(1-bu/.3)); ctx.strokeStyle='#ffd25a'; ctx.lineWidth=14; ctx.beginPath(); ctx.arc(bx,by,40+bu*900,0,7); ctx.stroke(); ctx.globalAlpha=Math.max(0,.8*(1-bu/.3)); ctx.fillStyle='#fff'; ctx.fillRect(SX,SY,SW,SH); ctx.restore(); }
  var a=pop(t,TKN('g1b',1)-.05,.3); X(150,1190,a.s,0,a.a,function(){ chip('सी वी रमन · 1930 का नोबेल',150,1160,{s:32,fill:C.ink2,shade:C.ink,mw:700}); });
};
// ---------------------------------------------------------------- 3 the 1921 voyage
SC[3]=function(t,l){ setRail([.3,.5,.4,.3,.3,.3,.3]);
  k.head([[{t:'साल'},{t:'1921',k:1}]],t,A('g2a')-.05,{y:262,s:92,ink:'#f4f8fc'});
  slide(t,l,3,{src:'स्रोत: Wikipedia · सितंबर 1921 की समुद्री यात्रा (टियर B)'});
  // route: England -> Bombay, a ship dot travels along the line while the sentence is spoken
  var t0=TKN('g2a',5)-.05, p=eio(u(t,t0,B('g2a')-t0)); var y=1130,xa=200,xb=880;
  X(CX,y,1,0,clamp(u(t,A('g2a'),.3)),function(){ ctx.save(); ctx.strokeStyle='rgba(247,250,252,.55)'; ctx.lineWidth=5; ctx.setLineDash([2,14]); ctx.lineCap='round'; ctx.beginPath(); ctx.moveTo(xa,y); ctx.lineTo(xb,y); ctx.stroke(); ctx.setLineDash([]); ctx.strokeStyle=C.white; ctx.beginPath(); ctx.moveTo(xa,y); ctx.lineTo(xa+(xb-xa)*p,y); ctx.stroke();
    ctx.fillStyle=C.white; ctx.beginPath(); ctx.arc(xa,y,10,0,7); ctx.fill(); ctx.beginPath(); ctx.arc(xb,y,10,0,7); ctx.fill(); var sx=xa+(xb-xa)*p, bob=3*Math.sin(t*3); ctx.save(); ctx.translate(sx,y-14+bob); ctx.fillStyle=C.white; ctx.shadowColor='rgba(6,12,24,.8)'; ctx.shadowBlur=8;
      ctx.beginPath(); ctx.moveTo(-30,0); ctx.lineTo(30,0); ctx.lineTo(22,16); ctx.lineTo(-22,16); ctx.closePath(); ctx.fill(); ctx.fillRect(-14,-12,26,12); ctx.fillStyle=C.amber; ctx.fillRect(2,-24,10,14);
      for(var sm=0;sm<4;sm++){ var ph=((t*1.3+sm*.25)%1); ctx.globalAlpha=(1-ph)*.7; ctx.fillStyle='#e8eef3'; ctx.beginPath(); ctx.arc(8-ph*26,-28-ph*30,5+ph*9,0,7); ctx.fill(); } ctx.restore(); ctx.restore();
    T('इंग्लैंड',xa-10,y+24,{f:'Hind',w:600,s:28,c:C.white,sh:1}); T('बंबई',xb+10,y+24,{f:'Hind',w:600,s:28,c:C.white,sh:1,a:'right'}); });
};
// ---------------------------------------------------------------- 4 deck, the colour of the sea
SC[4]=function(t,l){ setRail([.3,1,1,.3,.3,.3,.3]);
  k.head([[{t:'भूमध्य'},{t:'सागर',k:1}]],t,A('g2b')-.05,{y:262,s:90,ink:'#f4f8fc'});
  slide(t,l,4,{src:'स्रोत: Wikipedia · रमन ने डेक से समुद्र का रंग देखा (टियर B)'});
  var a=pop(t,TKN('g2b',4)-.05,.3); X(150,1190,a.s,0,a.a,function(){ ctx.fillStyle='#0a4a8a'; pcut(150,1148,92,84,16); ctx.fill(); ctx.lineWidth=4; ctx.strokeStyle=C.white; pcut(150,1148,92,84,16); ctx.stroke(); T('गहरा नीला',262,1190,{f:'Hind',w:600,s:42,c:C.white,sh:1}); });
};
// ---- full-bleed ink backdrop for the diagram scenes: opaque deep-water navy, drifting caustic ribbons and motes (pure function of t) ----
function inkBack(t,o){
  o=o||{}; ctx.save(); ctx.beginPath(); ctx.rect(0,0,1080,1290); ctx.clip();
  var g=ctx.createLinearGradient(0,0,0,1290); g.addColorStop(0,o.c0||'#06172f'); g.addColorStop(1,o.c1||'#0b3a6e'); ctx.fillStyle=g; ctx.fillRect(0,0,1080,1290);
  for(var r=0;r<5;r++){ ctx.beginPath(); for(var x=-20;x<=1100;x+=20){ var y=240+r*230+60*Math.sin(x/170+t*.7+r*1.9)+28*Math.sin(x/61-t*1.3+r); if(x===-20) ctx.moveTo(x,y); else ctx.lineTo(x,y); } ctx.strokeStyle='rgba(120,190,255,'+(.05+.025*Math.sin(t+r))+')'; ctx.lineWidth=46; ctx.stroke(); }
  for(var m=0;m<46;m++){ var mx=((m*173.3+t*(8+m%5*3))%1180)-50, my=(m*97.7+t*(10+m%7*2))%1290; ctx.globalAlpha=.10+.12*((m%4)/3); ctx.fillStyle='#bfe3ff'; ctx.beginPath(); ctx.arc(mx,my,1.5+(m%3),0,7); ctx.fill(); }
  ctx.globalAlpha=1; var v=ctx.createRadialGradient(540,640,300,540,640,980); v.addColorStop(0,'rgba(0,0,0,0)'); v.addColorStop(1,'rgba(2,8,20,.55)'); ctx.fillStyle=v; ctx.fillRect(0,0,1080,1290); ctx.restore();
}
// slow push-in on the art (text is drawn outside so it stays crisp and inside the safe zone)
function pushIn(t,a,b,amt,cx,cy,fn){ var z=1+amt*u(t,a,b-a); ctx.save(); ctx.beginPath(); ctx.rect(0,0,1080,1290); ctx.clip(); ctx.translate(cx,cy); ctx.scale(z,z); ctx.translate(-cx,-cy); fn(); ctx.restore(); }
// ---------------------------------------------------------------- 5 diagram: is the sea a mirror of the sky? (full-bleed picture: the sky above, the sea below, the mirror made visible)
SC[5]=function(t,l){ setRail([.3,1,.8,.3,.3,.3,.3]);
  var ta=A('g3a'), hz=650, sx=240, sy=420;
  var CL=[[0,170,260,84],[.45,300,320,96],[.8,230,200,70],[.2,430,240,80]];
  function clouds(){ CL.forEach(function(c,i){ var cx=((c[0]*1400+t*(14+i*6))%1400)-160; rrect(cx,c[1],c[2],c[3],c[3]/2); ctx.fill(); rrect(cx+c[2]*.2,c[1]-c[3]*.5,c[2]*.5,c[3],c[3]/2); ctx.fill(); }); }
  pushIn(t,S[4],S[5],.05,540,hz,function(){
    var g=ctx.createLinearGradient(0,-80,0,hz); g.addColorStop(0,'#2a78c4'); g.addColorStop(1,'#cfe9f9'); ctx.fillStyle=g; ctx.fillRect(-80,-80,1240,hz+80);
    var sr=clamp(u(t,ta-.12,.3));
    ctx.save(); ctx.translate(sx,sy); ctx.rotate(t*.35); ctx.globalAlpha=.4*sr; ctx.fillStyle='#ffd25a'; for(var rq=0;rq<12;rq++){ ctx.rotate(6.2832/12); ctx.beginPath(); ctx.moveTo(58,-6); ctx.lineTo(120+16*Math.sin(t*2+rq),-1); ctx.lineTo(58,6); ctx.closePath(); ctx.fill(); } ctx.restore();
    ctx.globalAlpha=sr; ctx.fillStyle='#ffd25a'; ctx.beginPath(); ctx.arc(sx,sy,52,0,7); ctx.fill(); ctx.globalAlpha=1;
    ctx.fillStyle='rgba(255,255,255,'+(.92*sr)+')'; clouds();
    g=ctx.createLinearGradient(0,hz,0,1370); g.addColorStop(0,'#2088e2'); g.addColorStop(1,'#04204a'); ctx.fillStyle=g; ctx.fillRect(-80,hz,1240,800);
    // the mirror: sky objects flipped about the horizon, dimmer with depth
    var pm=clamp(u(t,ta+.3,.6));
    ctx.save(); ctx.beginPath(); ctx.rect(-80,hz,1240,620); ctx.clip(); ctx.globalAlpha=.42*pm; ctx.translate(0,2*hz); ctx.scale(1,-1); ctx.fillStyle='rgba(255,255,255,.9)'; clouds(); ctx.fillStyle='#ffd25a'; ctx.beginPath(); ctx.arc(sx,sy,52,0,7); ctx.fill(); ctx.restore();
    for(var q=0;q<10;q++){ ctx.fillStyle='rgba(255,230,150,'+(.55*pm*(1-q/11))+')'; ctx.beginPath(); ctx.ellipse(sx+10*Math.sin(t*2.2+q),hz+24+q*40,110-q*8,5,0,0,7); ctx.fill(); }
    ctx.strokeStyle='rgba(255,255,255,.28)'; ctx.lineWidth=4; for(var kq=0;kq<9;kq++){ ctx.beginPath(); for(var xx=-40;xx<=1120;xx+=14){ var yy=hz+46+kq*66+8*Math.sin(xx/38+t*3.4+kq*1.3); if(xx===-40) ctx.moveTo(xx,yy); else ctx.lineTo(xx,yy); } ctx.stroke(); }
    var hl=((t/2.2)%1.4)-.2; ctx.fillStyle='rgba(255,255,255,.55)'; ctx.fillRect(-80+1240*hl,hz-2,260,4);
    // the borrowed-light ray: sun -> sea -> eye
    var pr=eio(u(t,ta+.7,.9)), pr2=eio(u(t,TKN('g3a',8)-.15,.8)), hx=560, ex=860, ey=330;
    ctx.save(); ctx.lineWidth=9; ctx.lineCap='round'; ctx.strokeStyle='#ffb21a'; ctx.beginPath(); ctx.moveTo(sx,sy); ctx.lineTo(sx+(hx-sx)*pr,sy+(hz-sy)*pr); if(pr2>0) ctx.lineTo(hx+(ex-hx)*pr2,hz+(ey-hz)*pr2); ctx.stroke(); ctx.restore();
    if(pr>.9){ photons([[sx,sy],[hx,hz]],t,220,3,'#fff3c4',10,1); for(var rq2=0;rq2<3;rq2++){ var rf=((t*.7+rq2/3)%1); ctx.save(); ctx.globalAlpha=.75*(1-rf); ctx.strokeStyle='#ffffff'; ctx.lineWidth=4; ctx.beginPath(); ctx.ellipse(hx,hz+8,24+rf*130,7+rf*28,0,0,7); ctx.stroke(); ctx.restore(); } }
    if(pr2>.95){ photons([[hx,hz],[ex,ey]],t,220,3,'#fff3c4',10,1); ctx.fillStyle=C.ink; ctx.beginPath(); ctx.arc(ex,ey,22,0,7); ctx.fill(); ctx.fillStyle=C.white; ctx.beginPath(); ctx.arc(ex+4,ey,7,0,7); ctx.fill(); }
  });
  k.head([[{t:'क्या समुद्र'},{t:'आईना',k:1},{t:'है?'}]],t,ta-.05,{y:246,s:84,ink:'#f4f8fc'});
  slide(t,l,5,{tag:'ILLUSTRATIVE DIAGRAM · तब की सोच',src:'स्रोत: Wikipedia · रैले की व्याख्या, जिस पर रमन ने सवाल उठाया (टियर B)'});
  var p1=pop(t,ta-.05,.3); X(150,600,p1.s,0,p1.a,function(){ chip('आसमान',150,568,{s:34,fill:C.white,shade:'#b9c9d9',c:C.ink}); });
  var p2=pop(t,ta+.15,.3); X(150,1130,p2.s,0,p2.a,function(){ chip('समुद्र',150,1098,{s:34,fill:C.white,shade:'#b9c9d9',c:C.ink}); });
  stamp('शक?',CX,960,t,TKN('g3b',2)-.05,-5,C.red,96);
};
// ---------------------------------------------------------------- 6 prism test
SC[6]=function(t,l){ setRail([1,1,1,1,1,1,1]);
  k.head([[{t:'प्रिज़्म से'},{t:'जाँच',k:1}]],t,A('g4a')-.05,{y:262,s:90,ink:'#f4f8fc'});
  slide(t,l,6,{src:'स्रोत: Wikipedia · जेबी स्पेक्ट्रोस्कोप और निकोल प्रिज़्म (टियर B)'});
  var ta=TKN('g4b',6)-.05; var a=pop(t,ta,.3); X(150,1190,a.s,0,a.a,function(){ var w=chip('सिर्फ़ अक्स नहीं',150,1150,{s:36,fill:C.red,shade:C.redS}); ctx.save(); ctx.strokeStyle=C.white; ctx.lineWidth=7; ctx.lineCap='round'; var cx=150+w+58, cy=1190; ctx.beginPath(); ctx.moveTo(cx-18,cy-18); ctx.lineTo(cx+18,cy+18); ctx.moveTo(cx+18,cy-18); ctx.lineTo(cx-18,cy+18); ctx.stroke(); ctx.restore(); });
};
// ---------------------------------------------------------------- 7 diagram: water molecules scatter light (full-bleed)
SC[7]=function(t,l){ setRail([.3,1,1,.3,.3,.3,.3]);
  inkBack(t,{c0:'#051428',c1:'#0a3568'});
  var a5=A('g5a'), by=720, bx0=110, bx1=520;
  pushIn(t,S[6],S[7],.05,640,720,function(){
    var pb=eio(u(t,TKN('g5a',0)-.05,.7));
    ctx.save(); var gg=ctx.createLinearGradient(bx0,0,bx1,0); gg.addColorStop(0,'rgba(255,214,90,0)'); gg.addColorStop(1,'rgba(255,196,40,.98)'); ctx.fillStyle=gg; ctx.beginPath(); ctx.moveTo(bx0,by-12); ctx.lineTo(bx0+(bx1-bx0)*pb,by-7); ctx.lineTo(bx0+(bx1-bx0)*pb,by+7); ctx.lineTo(bx0,by+12); ctx.closePath(); ctx.fill(); ctx.restore();
    if(pb>.98) photons([[bx0,by],[bx1,by]],t,380,5,'#ffe28a',9,1);
    var M=[[.12,.12],[.55,.1],[.9,.2],[.3,.32],[.72,.38],[.1,.52],[.5,.55],[.88,.62],[.28,.78],[.68,.82],[.45,.95],[.92,.92]];
    var ps=clamp(u(t,TKN('g5a',5)-.15,.55));
    M.forEach(function(m,i){ var mx=480+400*m[0]+8*Math.sin(t*2.1+i*1.7), my=400+640*m[1]+8*Math.cos(t*1.7+i*2.3); var pm=pop(t,a5-.25+.03*i,.22);
      X(mx,my,pm.s,0,pm.a,function(){ ctx.save(); ctx.shadowColor='rgba(224,54,44,.7)'; ctx.shadowBlur=18; ctx.fillStyle=C.red; ctx.beginPath(); ctx.arc(mx,my,30,0,7); ctx.fill(); ctx.restore(); ctx.fillStyle='#dbe7f5'; [[-32,26],[32,26]].forEach(function(o){ ctx.beginPath(); ctx.arc(mx+o[0],my+o[1],15,0,7); ctx.fill(); }); });
      if(ps>0){ for(var r=0;r<8;r++){ var ph=((t*1.4+i*.31+r*.13)%1), ang=r/8*6.2832+i*.7, d1=(30+ph*110)*ps; ctx.save(); ctx.globalAlpha=.85*(1-ph)*ps; ctx.strokeStyle=C.cyan; ctx.lineWidth=6; ctx.lineCap='round'; ctx.beginPath(); ctx.moveTo(mx+Math.cos(ang)*40,my+Math.sin(ang)*40); ctx.lineTo(mx+Math.cos(ang)*(40+Math.max(2,d1*.5)),my+Math.sin(ang)*(40+Math.max(2,d1*.5))); ctx.stroke(); ctx.restore(); } }
    });
  });
  k.head([[{t:'पानी के'},{t:'अणु',k:1}]],t,a5-.05,{y:246,s:90,ink:'#f4f8fc'});
  slide(t,l,7,{tag:'ILLUSTRATIVE DIAGRAM · पैमाना नहीं',src:'स्रोत: Wikipedia · रमन की व्याख्या: जल-अणुओं से प्रकाश का प्रकीर्णन (टियर B)'});
  var pl=clamp(u(t,TKN('g5a',0)-.1,.3)); X(150,by-52,1,0,pl,function(){ T('सूरज की रोशनी',150,by-52,{f:'Hind',w:600,s:32,c:'#ffe28a',sh:1,mw:300}); });
  var pc=pop(t,TKN('g5a',2)-.05,.3); X(CX,1126,pc.s,0,pc.a,function(){ chip('H2O · हर अणु रोशनी बिखेरता है',150,1100,{s:32,fill:C.blue,shade:C.blueS,mw:700}); });
};
// ---------------------------------------------------------------- 8 underwater: red is absorbed, blue is left
SC[8]=function(t,l){ var tr=TKN('g5b',3), tb=TKN('g5b',9);
  var redFade=1-u(t,tr,.7), blueHi=u(t,tb-.4,.5); setRail([.4,.4+.6*blueHi,.5+.5*blueHi,.4*(1-.5*u(t,tr,2)),.35*(1-.6*u(t,tr,1.4)),.35*(1-.8*u(t,tr,1)),.15+.85*redFade]);
  k.head([[{t:'लाल गया,'},{t:'नीला',k:1},{t:'बचा'}]],t,TKN('g5b',1)-.05,{y:262,s:84,ink:'#f4f8fc'});
  slide(t,l,8,{src:'स्रोत: Wikipedia · जल में लाल/नारंगी का अवशोषण (टियर B)',tag:'AI VIDEO · ILLUSTRATIVE'});
  // depth gauge on the right edge of the slide: seven bars sinking to different depths (qualitative, not to scale)
  var bx=688, by=900, bh=230, bw=22;
  X(CX,by,1,0,clamp(u(t,TKN('g5b',1),.4)),function(){ ctx.fillStyle='rgba(6,12,24,.45)'; pcut(bx-30,by-30,bw*7+30+bw*.2*7+34,bh+60,18); ctx.fill();
    for(var i=0;i<7;i++){ var reach=[1,.97,.9,.72,.45,.28,.14][i]; var f=i>=3?(1-u(t,tr,.9)*(1-reach)*1.0):1; var hh=bh*(i<3?[.82,.92,1][i]:f); var x=bx+i*(bw+6); ctx.fillStyle=SP[i]; ctx.fillRect(x,by,bw,hh); }
    T('गहराई',bx-4,by+bh+30,{f:'Hind',w:600,s:30,c:C.white,sh:1}); T('पैमाना नहीं',bx-4,by+bh+62,{f:'Hind',w:500,s:28,c:C.white,sh:1,mw:260}); });
  var a=pop(t,tr,.3); X(150,1190,a.s,0,a.a,function(){ chip('लाल: सबसे पहले सोखा गया',150,1150,{s:34,fill:C.red,shade:C.redS}); });
};
// ---------------------------------------------------------------- 9 diagram: 28 Feb 1928, the Raman effect (full-bleed lab bench + a spectrum reader)
SC[9]=function(t,l){ setRail([.3,.4,.5,.3,.3,1,.3]);
  inkBack(t,{c0:'#0a1530',c1:'#122a58'});
  k.head([[{t:'28 फ़रवरी'},{t:'1928',k:1,c:C.amberS,sh:'#8a4304'}]],t,A('g7a')-.05,{y:246,s:86,ink:'#f4f8fc'});
  var a7=A('g7a'), fx=470, fy=470, fw=330, fh=380, oy=fy+fh*.5, ox=fx+fw*.7;
  var pf=pop(t,a7-.05,.3), pbm=eio(u(t,a7+.3,.7)), ps=clamp(u(t,TKN('g7a',10),.5)), pn=eio(u(t,TKN('g7a',11),.8));
  var RA=[-.7,-.35,.0,.35,.7,1.0];
  pushIn(t,S[8],S[9],.045,600,700,function(){
    X(fx+fw/2,fy+fh/2,pf.s,0,pf.a,function(){ ctx.fillStyle='rgba(120,190,235,.32)'; pcut(fx,fy,fw,fh,60); ctx.fill(); ctx.lineWidth=6; ctx.strokeStyle='#cfe3f6'; pcut(fx,fy,fw,fh,60); ctx.stroke(); });
    if(pf.a>.5){ ctx.save(); ctx.beginPath(); ctx.rect(fx+8,fy+fh*.45,fw-16,fh*.5); ctx.clip(); ctx.strokeStyle='rgba(255,255,255,.7)'; ctx.lineWidth=4; for(var q=0;q<3;q++){ ctx.beginPath(); for(var xx=0;xx<=fw;xx+=10){ var yy=fy+fh*.5+q*26+5*Math.sin(xx/22+t*3+q); if(xx===0) ctx.moveTo(fx+xx,yy); else ctx.lineTo(fx+xx,yy); } ctx.stroke(); } ctx.restore();
      ctx.save(); ctx.beginPath(); ctx.rect(fx+8,fy+fh*.5,fw-16,fh*.47); ctx.clip(); for(var bq=0;bq<7;bq++){ var bph=((t*.35+bq*.143)%1), bxq=fx+40+((bq*97)%(fw-80))+10*Math.sin(t*2+bq), byq=fy+fh*.95-bph*fh*.45; ctx.globalAlpha=.55*Math.sin(bph*Math.PI); ctx.strokeStyle='#ffffff'; ctx.lineWidth=3; ctx.beginPath(); ctx.arc(bxq,byq,6+(bq%3)*3,0,7); ctx.stroke(); } ctx.restore(); }
    ctx.save(); ctx.strokeStyle='#ffb21a'; ctx.lineWidth=11; ctx.lineCap='round'; ctx.shadowColor='rgba(255,178,26,.8)'; ctx.shadowBlur=16; ctx.beginPath(); ctx.moveTo(110,oy); ctx.lineTo(110+(ox-110)*pbm,oy); ctx.stroke(); ctx.restore();
    if(pbm>.98) photons([[110,oy],[ox,oy]],t,380,5,'#ffe28a',9,1);
    if(ps>0){ for(var i=0;i<6;i++){ var d=ps*(150+i*6); ctx.save(); ctx.globalAlpha=.85; ctx.strokeStyle='#ffb21a'; ctx.lineWidth=6; ctx.lineCap='round'; ctx.beginPath(); ctx.moveTo(ox,oy); ctx.lineTo(ox+Math.cos(RA[i]*1.2+.2)*d,oy+Math.sin(RA[i]*1.2+.2)*d); ctx.stroke(); ctx.restore(); }
      var rr=((t*.9)%1); ctx.save(); ctx.globalAlpha=.6*(1-rr)*ps; ctx.strokeStyle='#ffe28a'; ctx.lineWidth=5; ctx.beginPath(); ctx.arc(ox,oy,14+rr*70,0,7); ctx.stroke(); ctx.restore();
      if(ps>.98) for(var ri=0;ri<6;ri++){ var rg=RA[ri]*1.2+.2; photons([[ox,oy],[ox+Math.cos(rg)*(150+ri*6),oy+Math.sin(rg)*(150+ri*6)]],t,150,2,'#fff3c4',5,.85); } }
    if(pn>0){ ctx.save(); ctx.strokeStyle='#ff2e93'; ctx.lineWidth=13; ctx.lineCap='round'; ctx.shadowColor='rgba(255,46,147,.9)'; ctx.shadowBlur=22; ctx.beginPath(); ctx.moveTo(ox,oy); ctx.lineTo(ox+190*pn,oy-270*pn); ctx.stroke(); ctx.restore(); if(pn>.98) photons([[ox,oy],[ox+190,oy-270]],t,220,2,'#fff',9,1); }
  });
  // calendar (top-left): the page turns to 28 and the day is circled
  var pc=pop(t,a7-.1,.3), cx0=150, cy0=330;
  X(cx0+130,cy0+90,pc.s,0,pc.a,function(){ card(cx0,cy0,260,190,{fill:C.white,shade:C.paperS,edge:C.ink2,bw:3,c:18}); ctx.fillStyle=C.red; ctx.fillRect(cx0+4,cy0+4,252,46); T('FEB 1928',cx0+130,cy0+28,{f:'Chivo',w:700,s:28,c:C.white,a:'center'}); T(String(Math.round(1+27*eo(u(t,a7+.1,.9)))),cx0+130,cy0+118,{f:'Chivo',w:700,s:96,c:C.ink,a:'center'}); });
  var pr=u(t,a7+1.0,.4); if(pr>0){ ctx.save(); ctx.strokeStyle=C.red; ctx.lineWidth=7; ctx.beginPath(); ctx.arc(cx0+130,cy0+118,64,-1.2,-1.2+6.28*eo(pr)); ctx.stroke(); ctx.restore(); }
  var rp=((t*.8)%1); if(pc.a>.5){ ctx.save(); ctx.globalAlpha=(1-rp)*.55; ctx.strokeStyle=C.red; ctx.lineWidth=5; ctx.beginPath(); ctx.arc(cx0+130,cy0+118,64+rp*46,0,7); ctx.stroke(); ctx.restore(); }
  T('तरल',fx+fw/2,fy+fh+34,{f:'Hind',w:600,s:32,c:'#cfe3f6',a:'center',sh:1});
  // the reader: a spectrum strip. The old colour is one bright line; the rare new colour is a faint line beside it.
  var sa=clamp(u(t,TKN('g7a',10)-.2,.5)), sy0=920, sh0=90, sx0=150, sw0=768;
  X(CX,sy0+sh0/2,1,0,sa,function(){ ctx.fillStyle='rgba(4,10,22,.85)'; rrect(sx0,sy0,sw0,sh0,14); ctx.fill(); ctx.save(); rrect(sx0,sy0,sw0,sh0,14); ctx.clip(); var g=ctx.createLinearGradient(sx0,0,sx0+sw0,0); SP.forEach(function(c,q){ g.addColorStop(q/6,c); }); ctx.globalAlpha=.22; ctx.fillStyle=g; ctx.fillRect(sx0,sy0,sw0,sh0); ctx.globalAlpha=1;
    var pulse=.85+.15*Math.sin(t*6); ctx.shadowColor='#ffb21a'; ctx.shadowBlur=22; ctx.fillStyle='rgba(255,178,26,'+pulse+')'; ctx.fillRect(400-5,sy0,10,sh0);
    ctx.shadowBlur=0; var sc=((t/2.4)%1.3)-.15; ctx.fillStyle='rgba(255,255,255,.28)'; ctx.fillRect(sx0+sw0*sc,sy0,3,sh0);
    var pl=pn>0?Math.min(1,pn*1.4):0; if(pl>0){ ctx.shadowColor='#ff2e93'; ctx.shadowBlur=18; ctx.fillStyle='rgba(255,46,147,'+(pl*(.8+.2*Math.sin(t*7)))+')'; ctx.fillRect(690-3,sy0,6,sh0); } ctx.restore();
    ctx.strokeStyle='rgba(255,255,255,.3)'; ctx.lineWidth=2; rrect(sx0,sy0,sw0,sh0,14); ctx.stroke(); });
  var tl=clamp(u(t,TKN('g7a',10)+.1,.3)); X(CX,1050,1,0,tl,function(){ T('पुरानी रोशनी',400,1052,{f:'Hind',w:600,s:30,c:'#ffd27a',a:'center',sh:1,mw:230}); });
  var tn=clamp(u(t,TKN('g7a',11)+.2,.3)); X(CX,1050,1,0,tn,function(){ T('नई रेखा',690,1052,{f:'Hind',w:600,s:30,c:'#ff7ab8',a:'center',sh:1,mw:150}); });
  slide(t,l,9,{tag:'ILLUSTRATIVE DIAGRAM · पैमाना नहीं',src:'स्रोत: Wikipedia · रमन व कृष्णन, Nature 1928 (टियर B)'});
  var ln=pop(t,TKN('g7a',12)-.1,.3), lo=1-clamp(u(t,A('g7b')-.25,.2));
  if(lo>0) X(CX,1126,ln.s,0,ln.a*lo,function(){ chip('बहुत कम रोशनी बदलती है रंग',150,1108,{s:32,fill:C.amber,shade:C.amberS,c:C.ink,mw:720}); });
  var tp=pop(t,A('g7b')-.05,.34); X(CX,1150,tp.s,0,tp.a,function(){ card(150,1095,768,124,{fill:C.ink,shade:'#050b16',edge:C.amber,bw:4,c:22}); T('THIS IS CALLED',190,1120,{f:'Chivo',w:700,s:24,c:C.amber,ls:2}); T('रमन प्रभाव',190,1176,{f:'Yatra',w:400,s:62,c:C.white}); T('Raman effect',888,1176,{f:'Chivo',w:500,s:28,c:C.white,a:'right'}); });
};
// ---------------------------------------------------------------- 10 one in ten lakh (rice)
SC[10]=function(t,l){ setRail([.3,.3,.3,.3,.4,1,.3]);
  k.head([[{t:'लगभग दस लाख में'},{t:'एक',k:1,c:C.amberS,sh:'#8a4304'}]],t,A('g8a')-.05,{y:262,s:90,ink:'#f4f8fc'});
  slide(t,l,10,{src:'स्रोत: Wikipedia · "लगभग 10 लाख में एक" (टियर B) · दानों की तुलना हमारी',tag:'AI VIDEO · ILLUSTRATIVE'});
  // dot field: every dot stands for grains (count not to scale); one amber dot lights up on "एक"
  var x0=SX+40,y0=SY+SH-300,cols=40,rows=6,dx=(SW-80)/cols,dy=34; var pa=clamp(u(t,TKN('g8a',4)-.1,.5)); var lit=pop(t,TKN('g8a',9)-.05,.3);
  X(CX,y0,1,0,pa,function(){ for(var r=0;r<rows;r++)for(var c=0;c<cols;c++){ var px=x0+c*dx+dx/2,py=y0+r*dy+dy/2; ctx.fillStyle='rgba(247,250,252,.82)'; ctx.beginPath(); ctx.arc(px,py,6.5,0,7); ctx.fill(); } });
  X(CX,y0+dy*2.5,lit.s,0,lit.a,function(){ var px=x0+31*dx+dx/2,py=y0+3*dy+dy/2; ctx.save(); ctx.shadowColor='rgba(255,138,31,.9)'; ctx.shadowBlur=26; ctx.fillStyle=C.amber; ctx.beginPath(); ctx.arc(px,py,13,0,7); ctx.fill(); ctx.restore(); });
  var cn=u(t,TKN('g8a',4),B('g8a')-TKN('g8a',4)); var val=Math.round(eo(cn)*1000000); var s=String(val).replace(/(\d)(?=(\d\d)+\d$)/g,'$1,').replace(/^(\d+?)(\d{3})$/,'$1,$2'); // lakh grouping below
  function lakh(n){ var s=String(n); if(s.length<=3) return s; var last=s.slice(-3), rest=s.slice(0,-3); return rest.replace(/\B(?=(\d{2})+(?!\d))/g,',')+','+last; }
  X(CX,SY+160,1,0,pa,function(){ T(lakh(val),SX+40,SY+150,{f:'Chivo',w:700,s:84,c:C.white,sh:1,mw:SW-80}); T('प्रकाश-कण : 1',SX+40,SY+226,{f:'Hind',w:600,s:34,c:C.white,sh:1}); });
};
// ---------------------------------------------------------------- 11 1930 Nobel
SC[11]=function(t,l){ setRail([.4,.4,.4,.4,1,1,.4]);
  k.head([[{t:'1930'},{t:'नोबेल',k:1,c:C.amberS,sh:'#8a4304'}]],t,A('g9a')-.05,{y:246,s:92});
  slide(t,l,11,{tag:'AI-ANIMATED PORTRAIT · ILLUSTRATIVE',src:'स्रोत: Wikipedia · 1930, भौतिकी का नोबेल पुरस्कार (टियर B)'});
  var a=pop(t,TKN('g9b',6)-.05,.3); X(150,1190,a.s,0,a.a,function(){ chip('विज्ञान में पहला एशियाई',150,1150,{s:36,fill:C.amber,shade:C.amberS,c:C.ink}); });
};
// ---------------------------------------------------------------- 12 National Science Day
SC[12]=function(t,l){ setRail([.5,1,.5,.5,.5,.5,.5]);
  k.head([[{t:'राष्ट्रीय'},{t:'विज्ञान दिवस',k:1}]],t,A('g10a')-.05,{y:262,s:80,ink:'#f4f8fc'});
  slide(t,l,12,{src:'स्रोत: Wikipedia · 28 फ़रवरी 1928 की खोज की याद में (टियर B)'});
  var a=pop(t,TKN('g10a',1)-.05,.34); X(150,1130,a.s,0,a.a,function(){ card(150,1066,230,136,{fill:C.paper,shade:C.paperS,edge:C.ink2,bw:3,c:16}); ctx.fillStyle=C.red; ctx.fillRect(153,1069,224,34); T('FEB',265,1086,{f:'Chivo',w:700,s:24,c:C.white,a:'center'}); T('28',265,1155,{f:'Chivo',w:700,s:70,c:C.ink,a:'center'}); ctx.fillStyle='rgba(6,12,24,.7)'; pcut(398,1100,170,66,14); ctx.fill(); T('हर साल',483,1134,{f:'Hind',w:600,s:34,c:C.white,a:'center'}); });
};
// ---------------------------------------------------------------- 13 send it to a friend
SC[13]=function(t,l){ setRail([.4,.4,.4,.8,.8,.4,.4]);
  k.head([[{t:'किसे'},{t:'भेजेंगे?',k:1}]],t,A('g10b')-.05,{y:262,s:90,ink:'#f4f8fc'});
  slide(t,l,13,{});
  var tb=TKN('g10b',4)-.1, p=eio(u(t,tb,.8)); var a=pop(t,tb,.3);
  X(150,1190,a.s,0,a.a,function(){ chip('दोस्त को भेजिए',150,1150,{s:36,fill:C.green,shade:'#1f7f4a'}); arrow(560,1190,560+190*(.4+.6*p),1190,C.white,9,30); });
  // paper plane sails across the top of the slide
  var pp=eio(u(t,tb,1.1)); if(pp>0){ var px=SX+60+(SW-160)*pp, py=1060-70*Math.sin(pp*3.14); ctx.save(); ctx.translate(px,py); ctx.rotate(-.35+pp*.5); ctx.fillStyle=C.white; ctx.shadowColor='rgba(6,12,24,.8)'; ctx.shadowBlur=10; ctx.beginPath(); ctx.moveTo(40,0); ctx.lineTo(-30,-22); ctx.lineTo(-12,0); ctx.lineTo(-30,22); ctx.closePath(); ctx.fill(); ctx.restore(); }
};
// ---------------------------------------------------------------- 14 closing sea (loop echo of the hook)
SC[14]=function(t,l){ setRail([.3,1,.5,.3,.3,.3,.3]);
  k.head([[{t:'28 फ़रवरी'},{t:'2027',k:1}]],t,B('g10b')+.12,{y:262,s:88,ink:'#f4f8fc'});
  slide(t,l,14,{});
  var a=pop(t,B('g10b')+.4,.3); X(150,1190,a.s,0,a.a,function(){ chip('राष्ट्रीय विज्ञान दिवस',150,1150,{s:34,fill:C.blue,shade:C.blueS}); });
};
// ---------------------------------------------------------------- 15 end card
var PIMG=new Image(); PIMG.src=window.PROFILE; window.__pimg=PIMG;
SC[15]=function(t,l){ setRail([.7,.7,.7,.7,.7,.7,.7]); var T0=S[14];
  var p=pop(t,T0+.05,.35), R=165, cy=560, pulse=(t*.9)%1;
  X(CX,cy,p.s,0,p.a,function(){ ctx.save(); ctx.shadowColor='rgba(15,27,45,.35)'; ctx.shadowBlur=30; ctx.shadowOffsetY=12; ctx.fillStyle=C.dark; ctx.beginPath(); ctx.arc(CX,cy,R+26,0,7); ctx.fill(); ctx.restore(); ctx.save(); ctx.beginPath(); ctx.arc(CX,cy,R,0,7); ctx.clip(); ctx.drawImage(PIMG,CX-R,cy-R,R*2,R*2); ctx.restore(); ctx.beginPath(); ctx.arc(CX,cy,R+10,0,7); ctx.lineWidth=14; ctx.strokeStyle=C.lime; ctx.stroke(); });
  ctx.save(); ctx.globalAlpha=(1-pulse)*.6; ctx.beginPath(); ctx.arc(CX,cy,R+34+pulse*90,0,7); ctx.lineWidth=6; ctx.strokeStyle=C.blue; ctx.stroke(); ctx.restore();
  for(var oq=0;oq<7;oq++){ var oa=t*1.1+oq*(6.2832/7), ox=CX+Math.cos(oa)*(R+62), oy=cy+Math.sin(oa)*(R+62); ctx.save(); ctx.globalAlpha=p.a*.95; ctx.fillStyle=SP[oq]; ctx.shadowColor=SP[oq]; ctx.shadowBlur=12; ctx.beginPath(); ctx.arc(ox,oy,10,0,7); ctx.fill(); ctx.restore(); }
  var s='nerdlogic.co', n=Math.floor(clamp((t-(T0+.3))/.8)*s.length); var cur=((t*2)%1<.5)?'▌':'';
  X(CX,830,1,0,clamp(u(t,T0+.25,.2)),function(){ ctx.fillStyle=C.dark; pcut(150,770,768,120,30); ctx.fill(); T(s.slice(0,n)+(n<s.length||t<59.5?cur:''),CX,832,{f:'Hind',w:600,s:68,c:C.lime,a:'center'}); });
  [['LIKE',T0+.5],['SHARE',T0+.85],['SUBSCRIBE',T0+1.2]].forEach(function(b,i){ var p2=pop(t,b[1],.3),pl=1+.04*Math.sin((t-b[1])*8+i*1.7); var x=[150,392,634][i],w=[236,236,284][i];
    X(x+w/2,980,p2.s*pl,0,p2.a,function(){ ctx.fillStyle=C.dark; pcut(x,920,w-6,120,20); ctx.fill(); T(b[0],x+(w-6)/2,982,{f:'Chivo',w:700,s:38,c:C.lime,a:'center',ls:2,mw:w-40}); }); });
  var r=pop(t,T0+1.5,.34); X(CX,1190,r.s,0,r.a,function(){ card(150,1070,768,210,{fill:C.paper,shade:C.paperS,edge:C.blue,bw:4,c:26}); T('आपका जवाब',190,1112,{f:'Hind',w:600,s:30,c:C.blue}); T('कौन सा रंग पहले सोखा जाता है?',190,1170,{f:'Yatra',w:400,s:46,c:C.ink,mw:690}); T('कमेंट में लिखिए: लाल या नीला?',190,1232,{f:'Hind',w:600,s:34,c:C.ink2,mw:690}); });
};
k.S=S; k.NS=NS; k.SC=SC; k.CLIPS=CLIPS; k.setRail=setRail; k.slideRect=[SX,SY,SW,SH];
})();
