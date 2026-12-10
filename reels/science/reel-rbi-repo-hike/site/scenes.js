// 24 shots. Every function is a pure function of absolute time t (l = local time in the shot).
(function(){
var k=K,ctx=k.ctx,C=k.C,T=k.T,u=k.u,eo=k.eo,eio=k.eio,ob=k.ob,clamp=k.clamp,lerp=k.lerp,CX=k.CX,pop=k.pop,X=k.X,card=k.card,chip=k.chip;
var S=[0,2.5,5.0,7.5,10.7,12.9,15.0,16.8,18.9,21.1,23.9,26.2,28.8,30.5,32.5,36.9,39.8,43.4,45.3,47.6,50.2,53.6,56.1,56.1,60.0];
var CLIPS={1:1,2:1,3:1,5:1,7:1,8:1,9:1,12:1,15:1,18:1,20:1,22:1};
function eyebrow(txt,t,t0,y){var a=clamp(u(t,t0,.25));X(150,y,1,0,a,function(){ctx.fillStyle=C.amber;ctx.beginPath();ctx.arc(160,y,8,0,7);ctx.fill();T(txt,182,y,{f:'Hind',w:600,s:32,c:C.amber,mw:700});});}
function src(txt,t,t0){var a=clamp(u(t,t0,.3));X(150,1512,1,0,a*.8,function(){T(txt,150,1512,{f:'Hind',w:600,s:34,c:C.text,mw:640});});}
function stamp(txt,cx,cy,t,t0,rot,col,sz){
  var p=ob(u(t,t0,.22)); if(p<=0) return; var shake=(1-u(t,t0,.4))*6*Math.sin(t*80);
  X(cx+shake,cy,Math.min(p,1.6)*(1+.0),rot,clamp(u(t,t0,.08)),function(){
    var w=k.measure(txt,'Khand',700,sz||90)+60,h=(sz||90)*1.25; ctx.save(); ctx.translate(cx-w/2,cy-h/2);
    ctx.lineWidth=9; ctx.strokeStyle=col; ctx.fillStyle='rgba(8,27,23,.55)'; k.rrect(0,0,w,h,12); ctx.fill(); ctx.stroke(); ctx.lineWidth=3; k.rrect(10,10,w-20,h-20,8); ctx.stroke(); ctx.restore();
    T(txt,cx,cy+4,{f:'Khand',w:700,s:sz||90,c:col,a:'center'}); });
}
function ticker(t,t0){
  var a=clamp(u(t,t0,.3)); X(CX,1240,1,0,a,function(){
    ctx.save(); ctx.fillStyle='rgba(8,27,23,.92)'; ctx.fillRect(150,1215,768,52); ctx.strokeStyle=C.amber; ctx.lineWidth=3; ctx.strokeRect(150,1215,768,52); ctx.beginPath(); ctx.rect(154,1217,760,48); ctx.clip();
    var txt='REPO 6.00%   ·   SDF 5.75%   ·   MSF 6.25%   ·   BANK RATE 6.25%   ·   4 दिसंबर 2026   ·   ', w=k.measure(txt,'JBM',700,26); var off=(t*80)%w;
    ctx.font='700 26px JBM,Hind,monospace'; ctx.fillStyle=C.amber; ctx.textBaseline='middle'; for(var x=154-off;x<920;x+=w) ctx.fillText(txt,x,1242);
    ctx.restore(); k.CUR.rec&&0; });
}
function sweep(x,y,w,h,t,per,al,col){ // diagonal highlight band moving across a panel (ambient)
  var p=(t/per)%1.6-.3, cx=x+(w+h)*p-h*.5; ctx.save(); ctx.beginPath(); ctx.rect(x,y,w,h); ctx.clip(); ctx.globalAlpha*=al; ctx.fillStyle=col||'#fff'; ctx.beginPath(); ctx.moveTo(cx,y); ctx.lineTo(cx+110,y); ctx.lineTo(cx+110-h*.5,y+h); ctx.lineTo(cx-h*.5,y+h); ctx.closePath(); ctx.fill(); ctx.restore(); }
function ghost(x,y,w,h,t,t1,t0){ // dashed placeholder for a card that arrives on its word (keeps the frame filled meanwhile)
  var a=(1-clamp(u(t,t1-.05,.18)))*clamp(u(t,t0===undefined?-9:t0,.25)); if(a<=0) return; ctx.save(); ctx.globalAlpha*=a*.9; ctx.setLineDash([16,12]); ctx.lineWidth=4; ctx.strokeStyle='rgba(244,238,220,.34)'; ctx.fillStyle='rgba(244,238,220,.05)'; k.rrect(x,y,w,h,14); ctx.fill(); ctx.stroke(); ctx.setLineDash([]);
  if(h>=150){ ctx.fillStyle='rgba(244,238,220,.10)'; for(var i=0;i<Math.min(4,Math.floor((h-40)/52));i++){ k.rrect(x+28,y+30+i*52,(w-56)*(.86-.17*(i%3)),24,12); ctx.fill(); }
    ctx.save(); ctx.beginPath(); k.rrect(x,y,w,h,14); ctx.clip(); var sx=x+((t*.9)%1.4-.2)*(w+200)-100; var gr=ctx.createLinearGradient(sx,0,sx+160,0); gr.addColorStop(0,'rgba(244,238,220,0)'); gr.addColorStop(.5,'rgba(244,238,220,.16)'); gr.addColorStop(1,'rgba(244,238,220,0)'); ctx.fillStyle=gr; ctx.fillRect(sx,y,160,h); ctx.restore(); }
  ctx.restore(); }
var SC={};
// 1 HOOK ------------------------------------------------------------------------------------------------
SC[1]=function(t,l){
  k.head([[{t:'RBI ने'}],[{t:'रेपो रेट'},{t:'बढ़ाया',k:1}]],t,-.5,{y:300,s:122});
  var v=1595;
  var p=pop(t,-1,.3);
  k.odo(CX,1000,Math.min(1595,v),4,118,170,{cell:C.paper,ink:C.red});
  T('₹',CX-318,1000,{f:'Khand',w:700,s:150,c:C.amber,a:'center',hs:6});
  X(CX,1140,1,0,1,function(){chip('EMI हर महीने · उदाहरण: ₹50 लाख, 20 साल',150,1105,{s:34,fill:C.paper});});
  var a=u(t,1.2,.3); X(CX,1250,1,0,a,function(){T('बढ़ सकती है',CX,1250,{f:'Khand',w:700,s:88,c:C.amber,a:'center',hs:5});});
};
// 2 RBI HQ ----------------------------------------------------------------------------------------------
SC[2]=function(t,l){
  var p=pop(t,2.6,.3); X(150,300,p.s,0,p.a,function(){chip('रेपो रेट ↑',150,255,{s:70,f:'Khand',w:700,h:100});});
  var q=pop(t,3.0,.3); X(150,450,q.s,0,q.a,function(){chip('EMI ↑  +₹1,595 / महीना',150,400,{s:52,f:'Khand',w:700,h:80,fill:C.red,c:C.text});});
};
// 3 thumb on statement ------------------------------------------------------------------------------------
SC[3]=function(t,l){
  var r=u(t,5.2,1.2); ctx.save(); ctx.lineWidth=7; ctx.strokeStyle=C.amber; ctx.setLineDash([22,16]); ctx.lineDashOffset=-t*60; ctx.globalAlpha=.9*Math.min(1,r*3);
  ctx.beginPath(); ctx.arc(CX,930,330-110*eo(r),0,7); ctx.stroke(); ctx.restore();
  T('EMI की चिट्ठी',CX,310,{f:'Khand',w:700,s:64,c:C.amber,a:'center',hs:4,mw:700});
  var q=pop(t,6.35,.28); X(CX,640,q.s*1.0,-4,q.a,function(){T('कैसे?',CX,640,{f:'Khand',w:700,s:260,c:C.text,a:'center',st:16,stc:C.ink,hs:10});});
};
// 4 rate dial --------------------------------------------------------------------------------------------
SC[4]=function(t,l){
  eyebrow('// 4 दिसंबर का फ़ैसला',t,7.5,255);
  var cx=CX,cy=770,r=330; var chipP=pop(t,7.55,.3); X(CX,340,chipP.s,0,chipP.a,function(){chip('4 दिसंबर 2026',CX-170,300,{s:44,f:'Khand',w:700,h:76});});
  card(cx-380,cy-370,760,630,{fill:C.ground2,stroke:C.amber,rules:false,bw:4,cut:30});
  function ang(v){return Math.PI*(1+(v-5.0)/1.5)}
  ctx.lineWidth=34; ctx.lineCap='butt'; ctx.strokeStyle='rgba(244,238,220,.16)'; ctx.beginPath(); ctx.arc(cx,cy,r,ang(5.0),ang(6.5)); ctx.stroke();
  var nv=t<9.3?5.5+.01*Math.sin(t*9):(t<9.62?5.5+.5*ob(u(t,9.3,.32)):6.0+.004*Math.sin(t*9)*Math.exp(-(t-9.62)*3));
  ctx.strokeStyle=C.amber; ctx.beginPath(); ctx.arc(cx,cy,r,ang(5.5),ang(Math.max(5.5,Math.min(nv,6.0)))+.0001); ctx.stroke();
  for(var v=5.0;v<=6.5001;v+=.1){var big=Math.abs((v*10)%5)<.01; var a=ang(v); ctx.lineWidth=big?5:2; ctx.strokeStyle=C.text; ctx.beginPath(); ctx.moveTo(cx+Math.cos(a)*(r-26),cy+Math.sin(a)*(r-26)); ctx.lineTo(cx+Math.cos(a)*(r-(big?58:42)),cy+Math.sin(a)*(r-(big?58:42))); ctx.stroke(); if(big) T(v.toFixed(1),cx+Math.cos(a)*(r-96),cy+Math.sin(a)*(r-96),{f:'JBM',w:700,s:28,c:C.muted,a:'center'});}
  var a=ang(nv); ctx.save(); ctx.lineWidth=12; ctx.lineCap='round'; ctx.strokeStyle=C.red; ctx.beginPath(); ctx.moveTo(cx,cy); ctx.lineTo(cx+Math.cos(a)*(r-40),cy+Math.sin(a)*(r-40)); ctx.stroke(); ctx.fillStyle=C.text; ctx.beginPath(); ctx.arc(cx,cy,24,0,7); ctx.fill(); ctx.restore();
  var val=t<9.3?5.5:(t<9.62?5.5+.5*eo(u(t,9.3,.32)):6.0);
  T(val.toFixed(2)+'%',cx,cy+135,{f:'Khand',w:700,s:170,c:t<9.3?C.text:C.amber,a:'center',hs:6});
  var click=u(t,9.62,.5); if(click<1&&click>0){ctx.save();ctx.strokeStyle=C.amber;ctx.globalAlpha=1-click;ctx.lineWidth=6;ctx.beginPath();ctx.arc(cx,cy,60+260*click,0,7);ctx.stroke();ctx.restore();}
  stamp('+0.50%',cx+200,cy-90,t,9.8,-8,C.red,80);
  var tp=u(t,8.4,.4); X(CX,1140,1,0,tp,function(){T('7 अक्टूबर  +0.25',170,1115,{f:'Hind',w:600,s:34,c:C.muted,mw:330}); T('4 दिसंबर  +0.50',170,1168,{f:'Hind',w:600,s:34,c:C.amber,mw:330}); k.ctx.strokeStyle=C.muted; ctx.lineWidth=4; ctx.beginPath(); ctx.moveTo(500,1145); ctx.lineTo(880,1145); ctx.stroke(); [[540,C.muted],[840,C.amber]].forEach(function(d){ctx.fillStyle=d[1];ctx.beginPath();ctx.arc(d[0],1145,13,0,7);ctx.fill();}); T('5.25',540,1112,{f:'JBM',w:700,s:26,c:C.muted,a:'center'}); T('5.50→6.00',840,1112,{f:'JBM',w:700,s:26,c:C.amber,a:'center'});});
  ticker(t,8.2);
  src('स्रोत: RBI MPC · 4 दिसंबर 2026',t,7.8);
};
// 5 bank counter: definition card -----------------------------------------------------------------------
SC[5]=function(t,l){
  var p=pop(t,10.85,.34); X(CX,420,p.s,0,p.a,function(){card(150,250,768,330,{});
    T('इसे कहते हैं',190,300,{f:'Hind',w:600,s:32,c:'#7a6a3a'});
    chip('रेपो रेट',186,330,{s:76,f:'Khand',w:700,h:104});
    T('बैंकों को RBI से मिले पैसे का ब्याज',190,500,{f:'Hind',w:600,s:40,c:C.ink,mw:690});});
  var q=u(t,12.0,.4); X(CX,640,1,0,q,function(){T('यानी बैंक की लागत',CX,640,{f:'Khand',w:700,s:64,c:C.amber,a:'center',hs:4});});
};
// 6 flow ---------------------------------------------------------------------------------------------------
SC[6]=function(t,l){
  eyebrow('// पैसे का रास्ता',t,12.9,255);
  ghost(150,990,768,190,t,14.45); ghost(150,850,768,100,t,13.0);
  var xs=[260,CX,808],y=640,nodes=[['RBI',C.amber,'bank'],['बैंक',C.paper,'bank'],['आप',C.green,'house']];
  var hot=u(t,14.4,.5);
  [0,1].forEach(function(i){var x0=xs[i]+112,x1=xs[i+1]-112; var wdt=14+(i===1?hot*20:0); ctx.fillStyle=i===1?'rgba(255,84,66,'+(.25+.75*hot)+')':'rgba(255,178,31,.9)'; ctx.fillRect(x0,y-wdt/2,x1-x0,wdt); ctx.strokeStyle=C.ink; ctx.lineWidth=3; ctx.strokeRect(x0,y-wdt/2,x1-x0,wdt); k.arrow(x0+(x1-x0)*.5,y,x1+4,y,i===1&&hot>0?C.red:C.amber,10,34);
    for(var n=0;n<3;n++){var ph=((t*.7+n/3+i*.15)%1); var cxn=x0+(x1-x0)*ph; k.coin(cxn,y,18+(i===1?hot*6:0),i===1&&hot>.5?C.red:C.amber);} });
  nodes.forEach(function(nd,i){var p=pop(t,12.95+i*.18,.3);X(xs[i],y,p.s,0,p.a,function(){card(xs[i]-104,y-130,208,260,{fill:C.ground2,stroke:nd[1],rules:false,bw:5,sh:8,cut:22}); if(nd[2]==='bank') k.iconBank(xs[i],y-30,104,nd[1]); else k.iconHouse(xs[i],y-30,104,nd[1]); T(nd[0],xs[i],y+84,{f:'Khand',w:700,s:60,c:C.text,a:'center'});});});
  X(CX,830,1,0,u(t,13.5,.3),function(){T('रेपो रेट  6.00%',xs[0]+90,462,{f:'Khand',w:700,s:48,c:C.amber,a:'center',mw:330}); });
  var a=u(t,14.45,.35); X(CX,1100,1,0,a,function(){card(150,990,768,190,{fill:C.paper}); T('बैंक को महँगा',190,1045,{f:'Hind',w:600,s:46,c:C.ink}); k.arrow(580,1045,650,1045,C.red,10,30); T('आपको भी महँगा',680,1045,{f:'Hind',w:600,s:46,c:C.red,mw:215}); T('बैंक का खर्च ↑  →  आपका ब्याज ↑',190,1130,{f:'Hind',w:500,s:36,c:'#40524b',mw:700});});
  X(CX,900,1,0,u(t,13.0,.3),function(){card(150,850,768,100,{fill:C.paper2,rules:false,sh:6}); T('RBI से बैंक को पैसा, बैंक से आपको लोन',186,900,{f:'Hind',w:600,s:38,c:C.ink,mw:700});});
  ticker(t,13.4); src('सरल चित्र · असली ब्याज दर बैंक अपनी तय करता है',t,13.2);
};
// 7 notes & coins: price tag --------------------------------------------------------------------------------
SC[7]=function(t,l){
  var p=pop(t,15.05,.32); X(CX,400,p.s,5,p.a,function(){card(190,260,700,300,{fill:C.amber,rules:false});
    T('आपका लोन',240,320,{f:'Hind',w:600,s:40,c:C.ink}); var v=.5*eo(u(t,15.2,1.3));
    T('+'+v.toFixed(2)+'%  ▲',240,430,{f:'Khand',w:700,s:150,c:C.ink,mw:600}); });
};
// 8 apartments -----------------------------------------------------------------------------------------------
SC[8]=function(t,l){
  var a=pop(t,16.9,.3); X(150,310,a.s,0,a.a,function(){chip('₹50 लाख होम लोन',150,260,{s:62,f:'Khand',w:700,h:92});});
  var b=pop(t,17.5,.3); X(150,440,b.s,0,b.a,function(){chip('20 साल बाकी',150,395,{s:52,f:'Khand',w:700,h:84,fill:C.paper});});
  src('उदाहरण: हमारी कल्पना का लोन',t,17.0);
};
// 9 calculator ---------------------------------------------------------------------------------------------------
SC[9]=function(t,l){
  T('ब्याज दर',CX,285,{f:'Hind',w:600,s:38,c:C.muted,a:'center'});
  var p=pop(t,19.0,.3); X(CX,430,p.s,0,p.a,function(){T('8.5%',CX-215,430,{f:'Khand',w:700,s:160,c:C.text,a:'center',hs:6}); k.arrow(CX-70,430,CX+10,430,C.amber,12,36);});
  var q=pop(t,19.8,.3); X(CX+210,430,q.s,0,q.a,function(){T('9%',CX+210,430,{f:'Khand',w:700,s:160,c:C.amber,a:'center',hs:6});});
};
// 10 odometer 43,391 -------------------------------------------------------------------------------------------
SC[10]=function(t,l){
  eyebrow('// ₹50 लाख, 20 साल',t,21.1,255);
  X(CX,345,1,0,u(t,21.2,.25),function(){chip('ब्याज 8.5%',150,305,{s:44,f:'Khand',w:700,h:74,fill:C.paper}); T('→',432,342,{f:'Khand',w:700,s:60,c:C.amber}); chip('9.0%',510,305,{s:44,f:'Khand',w:700,h:74});});
  var v=43391*eo(clamp((t-21.3)/2.0)); card(150,470,768,420,{fill:C.paper2,rules:false});
  T('EMI  ·  हर महीने',190,520,{f:'Hind',w:600,s:38,c:C.ink});
  k.odo(CX+20,690,v,5,96,150,{});
  T('₹',200,690,{f:'Khand',w:700,s:110,c:C.red});
  X(CX,820,1,0,u(t,23.2,.2),function(){T('8.5% पर',CX,830,{f:'Khand',w:700,s:46,c:C.ink,a:'center'});});
  X(CX,1010,1,0,u(t,22.0,.4),function(){card(150,980,768,140,{fill:C.paper}); T('पूरा 0.5% लागू मानकर',190,1030,{f:'Hind',w:600,s:38,c:C.ink,mw:690}); T('4 दिसंबर 2026 · हमारी गणना',190,1080,{f:'Hind',w:500,s:32,c:'#40524b',mw:690});});
  ticker(t,21.6); src('गणना: EMI फ़ॉर्मूला, ₹50 लाख · 20 साल',t,21.5);
};
// 11 bars + zoom --------------------------------------------------------------------------------------------------
SC[11]=function(t,l){
  eyebrow('// हर महीने का फ़र्क',t,23.9,255);
  var a=eo(u(t,23.95,.5)), b=eo(u(t,24.4,1.0)); var L=620;
  T('8.5% पर',150,370,{f:'Hind',w:600,s:38,c:C.text}); T('₹43,391',918,370,{f:'Khand',w:700,s:60,c:C.text,a:'right'});
  ctx.fillStyle=C.paper; ctx.fillRect(150,410,L*43391/44986*a+0,80); ctx.strokeStyle=C.ink; ctx.lineWidth=4; ctx.strokeRect(150,410,L*43391/44986*a,80);
  X(CX,560,1,0,u(t,24.4,.2),function(){T('9.0% पर',150,550,{f:'Hind',w:600,s:38,c:C.amber}); T('₹44,986',918,550,{f:'Khand',w:700,s:60,c:C.amber,a:'right'});});
  ctx.fillStyle=C.amber; ctx.fillRect(150,590,L*b,80); ctx.strokeRect(150,590,L*b,80);
  ghost(150,730,768,420,t,25.6);
  var z=pop(t,25.6,.35); X(CX,900,z.s,0,z.a,function(){card(150,730,768,420,{fill:C.ground2,stroke:C.amber,rules:false});
    T('बड़ा करके देखें · अक्ष ₹43,000 से',190,780,{f:'Hind',w:600,s:32,c:C.muted,mw:690});
    var x1=190+ (43391-43000)/2000*690, x2=190+(44986-43000)/2000*690; ctx.fillStyle=C.paper; ctx.fillRect(190,840,x1-190,60); ctx.fillStyle=C.amber; ctx.fillRect(190,930,x2-190,60);
    ctx.strokeStyle=C.red; ctx.lineWidth=5; ctx.setLineDash([10,8]); ctx.beginPath();ctx.moveTo(x1,830);ctx.lineTo(x1,1000);ctx.stroke(); ctx.setLineDash([]);
    k.arrow(x1,1060,x2,1060,C.red,8,26); T('+₹1,595',(x1+x2)/2,1110,{f:'Khand',w:700,s:70,c:C.red,a:'center'}); });
  ticker(t,24.2); src('गणना · 4 दिसंबर 2026 · पूरा 0.5% मानकर',t,24.0);
};
// 12 reaction: stamp --------------------------------------------------------------------------------------------
SC[12]=function(t,l){
  stamp('+₹1,595 महीना',CX,1010,t,26.55,-5,C.red,104);
  var a=u(t,28.4,.3); X(CX,1160,1,0,a,function(){chip('यानी हर साल करीब ₹19,000 और',150,1120,{s:38,fill:C.paper});});
};
// 13 calendar --------------------------------------------------------------------------------------------------------
var MON=['जन','फ़र','मार्च','अप्रै','मई','जून','जुला','अग','सित','अक्टू','नव','दिस'];
SC[13]=function(t,l){
  eyebrow('// 12 महीने',t,28.8,255);
  for(var i=0;i<12;i++){var c=i%4,r=Math.floor(i/4),x=150+c*198,y=320+r*176,p=pop(t,28.85+i*.095,.28); if(p.p<=0) continue; X(x+85,y+60,p.s,0,p.a,function(){card(x,y,170,150,{sh:6,cut:18}); T(MON[i],x+16,y+34,{f:'Hind',w:600,s:30,c:C.ink}); T('₹1,595',x+85,y+104,{f:'Khand',w:700,s:46,c:C.red,a:'center',mw:140});});}
  var q=pop(t,29.55,.3); X(CX,960,q.s,0,q.a,function(){T('≈ ₹19,000',CX,985,{f:'Khand',w:700,s:160,c:C.amber,a:'center',hs:7}); T('हर साल',CX,1100,{f:'Hind',w:600,s:48,c:C.text,a:'center'});});
  X(CX,1180,1,0,u(t,29.9,.3),function(){T('₹1,595 × 12 = ₹19,140',CX,1170,{f:'JBM',w:700,s:30,c:C.muted,a:'center'});});
};
// 14 tower of 240 tiles -----------------------------------------------------------------------------------------------
SC[14]=function(t,l){
  eyebrow('// 240 किस्तें',t,30.5,255);
  var n=Math.floor(240*eio(u(t,30.55,1.3))), tw=44, g=4, x0=CX-(16*(tw+g)-g)/2;
  ctx.save(); ctx.setLineDash([12,10]); ctx.lineWidth=3; ctx.strokeStyle='rgba(244,238,220,.28)'; ctx.strokeRect(x0-8,364,16*(tw+g)-g+16,732); ctx.restore();
  for(var i=0;i<240;i++){var c=i%16,r=Math.floor(i/16),x=x0+c*(tw+g),y=1090-(r+1)*(tw+g)+g; if(i<n){var f=i===n-1?.5:1; ctx.globalAlpha=f; ctx.fillStyle=i%2?'#ff7a68':C.red; ctx.fillRect(x,y,tw,tw); ctx.strokeStyle=C.ink; ctx.lineWidth=2; ctx.strokeRect(x,y,tw,tw); ctx.globalAlpha=1;} else {ctx.fillStyle='rgba(244,238,220,.08)'; ctx.fillRect(x,y,tw,tw);} }
  k.CUR.n=n; T(n+' / 240 किस्तें',CX,318,{f:'Khand',w:700,s:60,c:C.text,a:'center',hs:4});
  var q=pop(t,31.3,.3); X(CX,1190,q.s,0,q.a,function(){T('≈ ₹3.83 लाख',CX,1175,{f:'Khand',w:700,s:120,c:C.amber,a:'center',hs:6,st:0});});
  X(CX,1270,1,0,u(t,31.6,.3),function(){T('यानी करीब पौने चार लाख',CX,1268,{f:'Hind',w:600,s:40,c:C.text,a:'center',mw:700});}); src('₹1,595 × 240 = ₹3.83 लाख · 20 साल में',t,31.6);
};
// 15 tractor ladder --------------------------------------------------------------------------------------------------------
SC[15]=function(t,l){
  k.head([[{t:'छोटा लोन?',k:1}]],t,32.1,{y:320,s:130});
  var p=pop(t,33.6,.34); X(450,1000,p.s,0,p.a,function(){card(150,790,640,230,{});
    T('₹10 लाख का लोन',186,850,{f:'Hind',w:600,s:38,c:C.ink}); T('→ ≈ ₹319 / महीना',186,935,{f:'Khand',w:700,s:70,c:C.red,mw:590});});
  var q=pop(t,35.5,.34); X(450,1170,q.s,0,q.a,function(){card(150,1040,640,200,{});
    T('₹1 लाख का लोन',186,1095,{f:'Hind',w:600,s:38,c:C.ink}); T('→ ≈ ₹32 / महीना',186,1175,{f:'Khand',w:700,s:64,c:C.red,mw:590});});
  src('गणना: 8.5%→9% · 20 साल · 4 दिसंबर 2026',t,33.8);
};
// 16 assumptions --------------------------------------------------------------------------------------------------------------
SC[16]=function(t,l){
  eyebrow('// ये शर्तें लागू',t,36.9,255);
  var p=pop(t,37.0,.34); X(CX,450,p.s,0,p.a,function(){card(150,300,768,300,{});
    chip('(a)',180,325,{s:48,f:'Khand',w:700,h:74}); T('बैंक पूरा 0.5% आगे बढ़ाए',350,362,{f:'Hind',w:600,s:40,c:C.ink,mw:530});
    var on=u(t,38.4,.25); ctx.save(); k.rrect(190,460,150,74,37); ctx.fillStyle=on>.5?C.green:'#b7ad8f'; ctx.fill(); ctx.lineWidth=5; ctx.strokeStyle=C.ink; ctx.stroke(); ctx.fillStyle=C.paper; ctx.beginPath(); ctx.arc(227+76*eo(on),497,28,0,7); ctx.fill(); ctx.stroke(); ctx.restore();
    T(on>.5?'ON':'OFF',370,497,{f:'JBM',w:700,s:36,c:C.ink}); sweep(150,300,768,300,t,1.7,.35,'#fff6d6');});
  ghost(150,680,768,480,t,38.7);
  var q=pop(t,38.7,.34); X(CX,860,q.s,0,q.a,function(){card(150,680,768,480,{});
    chip('(b)',180,705,{s:48,f:'Khand',w:700,h:74}); T('अवधि वही 20 साल',350,742,{f:'Hind',w:600,s:40,c:C.ink,mw:530});
    T('कई बैंक EMI वही रखते हैं,',186,850,{f:'Hind',w:500,s:36,c:'#2d3f38',mw:700}); T('अवधि बढ़ा देते हैं — ~27 महीने',186,908,{f:'Hind',w:500,s:36,c:'#2d3f38',mw:700});
    T('≈ ₹11.82 लाख ज़्यादा ब्याज',186,1010,{f:'Khand',w:700,s:60,c:C.red,mw:700}); T('हमारी गणना',186,1090,{f:'JBM',w:700,s:26,c:'#6a5d34'}); sweep(150,680,768,480,t+.8,1.7,.35,'#fff6d6');});
  ticker(t,37.4); src('गणना: 8.5% पर EMI वही, 9% पर अवधि',t,37.2);
};
// 17 fixed vs floating ----------------------------------------------------------------------------------------------------
function panel(y,h,title,col,t,t0,drawFn){card(150,y,768,h,{fill:C.ground2,stroke:col,rules:false,bw:4}); T(title,186,y+50,{f:'Khand',w:700,s:56,c:col,mw:560}); drawFn&&drawFn(); sweep(150,y,768,h,t+(y>500?.7:0),1.4,.26,col);}
SC[17]=function(t,l){
  eyebrow('// कौन बदलता है, कौन नहीं',t,39.8,255);
  var p1=pop(t,39.9,.3); X(CX,500,p1.s,0,p1.a,function(){panel(310,380,'फिक्स्ड · नहीं बदलता',C.green,t,40,function(){
    var d=u(t,40.1,1.0); ctx.strokeStyle=C.green; ctx.lineWidth=10; ctx.beginPath(); ctx.moveTo(200,540); ctx.lineTo(200+560*d,540); ctx.stroke(); ctx.fillStyle=C.green;
    var lx=200+560*d; if(d>.9){ctx.fillStyle=C.green; ctx.fillRect(840,520,44,36); ctx.beginPath(); ctx.arc(862,520,14,Math.PI,0); ctx.lineWidth=7; ctx.strokeStyle=C.green; ctx.stroke();} });});
  ghost(150,740,768,520,t,40.9);
  var p2=pop(t,40.9,.3); X(CX,950,p2.s,0,p2.a,function(){panel(740,520,'फ्लोटिंग · रीसेट पर',C.red,t,41,function(){
    var d=u(t,41.8,1.2); var xr=520; ctx.strokeStyle='rgba(244,238,220,.5)'; ctx.setLineDash([10,8]); ctx.lineWidth=4; ctx.beginPath(); ctx.moveTo(xr,890); ctx.lineTo(xr,1190); ctx.stroke(); ctx.setLineDash([]); T('RESET',xr,870,{f:'JBM',w:700,s:26,c:C.text,a:'center'});
    ctx.strokeStyle=C.red; ctx.lineWidth=10; ctx.beginPath(); var xe=200+560*d; ctx.moveTo(200,1100); ctx.lineTo(Math.min(xe,xr),1100); if(xe>xr){ctx.lineTo(xr,1100-0); ctx.lineTo(xr,1100-170*Math.min(1,(xe-xr)/40)); ctx.lineTo(xe,1100-170*Math.min(1,(xe-xr)/40));} ctx.stroke(); });});
  src('चित्र सांकेतिक है · असली रीसेट-अवधि लोन के अनुसार',t,40.2);
};
// 18 elderly couple + FD ----------------------------------------------------------------------------------------------------
SC[18]=function(t,l){
  var p=pop(t,43.45,.3); X(150,310,p.s,0,p.a,function(){chip('और FD?',150,255,{s:86,f:'Khand',w:700,h:116});});
  var q=pop(t,44.2,.3); X(150,460,q.s,0,q.a,function(){chip('फ़ायदा होगा — पर देर से',150,415,{s:44,f:'Khand',w:700,h:78,fill:C.green});});
};
// 19 slow vs fast lines ------------------------------------------------------------------------------------------------------
SC[19]=function(t,l){
  eyebrow('// कर्ज़ तेज़, FD धीमी',t,45.3,255);
  card(150,300,768,760,{fill:C.ground2,stroke:C.muted,rules:false,bw:4});
  var d1=eio(u(t,45.5,.9)), d2=u(t,46.2,1.2);
  ctx.strokeStyle=C.red; ctx.lineWidth=11; ctx.beginPath(); ctx.moveTo(200,900); ctx.lineTo(200+520*d1,900-480*d1); ctx.stroke();
  ctx.strokeStyle=C.green; ctx.lineWidth=11; ctx.beginPath(); ctx.moveTo(200,980); var steps=5; for(var i=0;i<steps;i++){var a=clamp(d2*steps-i); var x=200+520*(i/steps), x2=200+520*((i+1)/steps), y=980-48*i; if(a>0){ctx.lineTo(x+(x2-x)*clamp(a*2),y); if(a>.5) ctx.lineTo(x2,y-48*clamp((a-.5)*2));}} ctx.stroke();
  X(CX,400,1,0,u(t,45.8,.3),function(){T('लोन: जल्दी ↑',470,420,{f:'Khand',w:700,s:64,c:C.red,a:'center',mw:300});});
  X(CX,1000,1,0,u(t,46.7,.3),function(){T('FD: धीरे',680,1010,{f:'Khand',w:700,s:64,c:C.green,a:'center',mw:300});});
  T('सांकेतिक चित्र · कोई आँकड़ा नहीं',CX,1130,{f:'Hind',w:600,s:28,c:C.muted,a:'center'}); ticker(t,45.6);
};
// 20 chai friends: send ------------------------------------------------------------------------------------------------------------
SC[20]=function(t,l){
  var p=pop(t,47.85,.3); X(CX,1100,p.s,0,p.a,function(){card(150,1000,768,230,{});
    T('भेजिए उसे जिसकी',186,1060,{f:'Hind',w:600,s:44,c:C.ink,mw:700}); T('EMI चल रही है',186,1145,{f:'Khand',w:700,s:84,c:C.red,mw:700});});
  var f=u(t,48.4,1.6); var x=lerp(330,830,eio(f)), y=lerp(900,800,eio(f))-90*Math.sin(Math.PI*f); X(x,y,1,-18+40*f,clamp(f*6)*(1-clamp((f-.9)*10)),function(){
    ctx.save(); ctx.translate(x,y); ctx.fillStyle=C.amber; ctx.strokeStyle=C.ink; ctx.lineWidth=5; ctx.beginPath(); ctx.moveTo(-60,-28); ctx.lineTo(70,0); ctx.lineTo(-60,28); ctx.lineTo(-38,0); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore(); });
};
// 21 comment card ------------------------------------------------------------------------------------------------------------------
SC[21]=function(t,l){
  eyebrow('// आपकी बारी',t,50.2,255);
  T('आपका लोन कौन-सा है?',CX,340,{f:'Khand',w:700,s:78,c:C.text,a:'center',mw:700,hs:4});
  [['फिक्स्ड?',C.green,0],['फ्लोटिंग?',C.red,1]].forEach(function(b){var p=pop(t,50.5+b[2]*.5,.3),pulse=1+.025*Math.sin((t-50.5)*7+b[2]*3); X(b[2]?734:346,520,p.s*pulse,0,p.a,function(){card(b[2]?560:170,430,348,180,{fill:b[1],rules:false,cut:20}); T(b[0],b[2]?734:344,520,{f:'Khand',w:700,s:84,c:b[1]===C.green?C.ink:C.text,a:'center',mw:330});});});
  var bubs=[['फ्लोटिंग',51.6,'left'],['फिक्स्ड',52.0,'right'],['फ्लोटिंग',52.4,'left']];
  bubs.forEach(function(b,i){ghost(b[2]==='left'?172:498,685+i*120,380,92,t,b[1]);}); ghost(150,1110,768,150,t,52.8);
  bubs.forEach(function(b,i){var p=pop(t,b[1],.3),y=730+i*120; X(CX,y,p.s,0,p.a,function(){var x=b[2]==='left'?172:918-420; card(x,y-45,380,92,{fill:C.paper,rules:false,sh:6,cut:16}); T(b[0],x+36,y,{f:'Hind',w:600,s:40,c:C.ink});});});
  var q=pop(t,52.8,.3); X(CX,1190,q.s,0,q.a,function(){card(150,1110,768,150,{fill:C.amber,rules:false}); T('अगले रील में: FD का हिसाब',186,1185,{f:'Khand',w:700,s:60,c:C.ink,mw:700});});
};
// 22 loop echo -------------------------------------------------------------------------------------------------------------------------
SC[22]=function(t,l){
  var a=pop(t,53.7,.3); X(CX,330,a.s,0,a.a,function(){chip('कमेंट: फिक्स्ड या फ्लोटिंग?',150,285,{s:46,f:'Khand',w:700,h:80,fill:C.paper});});
  stamp('+₹1,595',CX,1070,t,55.05,-8,C.red,150);
};
// 23 like / share / subscribe ------------------------------------------------------------------------------------------------------------
SC[23]=function(t,l){
  eyebrow('// काम का लगा?',t,56.1,255);
  var items=[['लाइक',56.18,0],['शेयर',56.6,1],['सब्सक्राइब',57.0,2]];
  items.forEach(function(it){var cx=150+119+it[2]*265, p=pop(t,it[1],.3); X(cx,740,p.s,0,p.a,function(){card(cx-119,570,238,340,{fill:C.paper,rules:false,sh:8,cut:22});
    if(it[2]===0){ctx.save();ctx.translate(cx,715);ctx.fillStyle=C.red;ctx.strokeStyle=C.ink;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(0,40);ctx.bezierCurveTo(-90,-20,-40,-80,0,-30);ctx.bezierCurveTo(40,-80,90,-20,0,40);ctx.fill();ctx.stroke();ctx.restore();}
    else if(it[2]===1){k.arrow(cx-50,750,cx+54,690,C.amber,14,44);}
    else {ctx.save();ctx.translate(cx,715);ctx.fillStyle=C.amber;ctx.strokeStyle=C.ink;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-42,34);ctx.quadraticCurveTo(-42,-54,0,-54);ctx.quadraticCurveTo(42,-54,42,34);ctx.lineTo(54,46);ctx.lineTo(-54,46);ctx.closePath();ctx.fill();ctx.stroke();ctx.beginPath();ctx.arc(0,58,12,0,7);ctx.fill();ctx.stroke();ctx.restore();}
    T(it[0],cx,850,{f:'Khand',w:700,s:42,c:C.ink,a:'center',mw:210}); });});
  var q=pop(t,56.75,.3); X(CX,1100,q.s,0,q.a,function(){card(150,1000,768,170,{fill:C.ground2,stroke:C.amber,rules:false}); T('अगला रील',186,1052,{f:'Hind',w:600,s:34,c:C.muted}); T('FD का हिसाब',186,1115,{f:'Khand',w:700,s:76,c:C.amber,mw:700});});
};
// 24 end card ---------------------------------------------------------------------------------------------------------------------------------
var PIMG=new Image(); PIMG.src=window.PROFILE; window.__pimg=PIMG;
SC[24]=function(t,l){
  var g=ctx.createRadialGradient(CX,520,40,CX,520,700); g.addColorStop(0,'rgba(180,240,0,.18)'); g.addColorStop(1,'rgba(180,240,0,0)'); ctx.fillStyle=g; ctx.fillRect(0,0,1080,1920);
  var T0=56.1, p=pop(t,T0+.05,.35), R=170, cy=520; var pulse=(t*.9)%1;
  X(CX,cy,p.s,0,p.a,function(){ ctx.save(); ctx.beginPath(); ctx.arc(CX,cy,R,0,7); ctx.clip(); ctx.drawImage(PIMG,CX-R,cy-R,R*2,R*2); ctx.restore(); ctx.beginPath(); ctx.arc(CX,cy,R+10,0,7); ctx.lineWidth=14; ctx.strokeStyle=C.lime; ctx.stroke(); });
  ctx.save(); ctx.globalAlpha=(1-pulse)*.7; ctx.beginPath(); ctx.arc(CX,cy,R+14+pulse*90,0,7); ctx.lineWidth=6; ctx.strokeStyle=C.lime; ctx.stroke(); ctx.restore();
  var s='nerdlogic.co', n=Math.floor(clamp((t-56.45)/.8)*s.length); var cur=((t*2)%1<.5)?'▌':'';
  X(CX,830,1,0,clamp(u(t,56.4,.2)),function(){ T(s.slice(0,n)+(n<s.length||t<59.5?cur:''),CX,830,{f:'Khand',w:700,s:150,c:C.text,a:'center',hs:7,mw:700}); });
  var lab=[['LIKE',56.2],['SHARE',56.58],['SUBSCRIBE',57.04]];
  lab.forEach(function(b,i){var p2=pop(t,b[1],.3),pl=1+.045*Math.sin((t-b[1])*8+i*1.7); var x=150+i*262,w=i===2?256:230; X(x+w/2,1020,p2.s*pl,0,p2.a,function(){ctx.save(); k.rrect(x,960,w-6,120,16); ctx.fillStyle=C.lime; ctx.fill(); ctx.lineWidth=5; ctx.strokeStyle=C.ink; ctx.stroke(); ctx.restore(); T(b[0],x+(w-6)/2,1020,{f:'Khand',w:700,s:56,c:C.ink,a:'center',mw:w-40});});});
  X(CX,1260,1,0,u(t,56.9,.3),function(){card(150,1105,768,180,{fill:C.ground2,stroke:C.amber,rules:false}); T('अगला रील',186,1151,{f:'Hind',w:600,s:34,c:C.muted}); T('FD का हिसाब',186,1230,{f:'Khand',w:700,s:84,c:C.amber,mw:700,ov:1});});
};
k.S=S; k.SC=SC; k.CLIPS=CLIPS;
})();
