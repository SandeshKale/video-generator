(function(){
var k=K,ctx=k.ctx,C=k.C,T=k.T,u=k.u,clamp=k.clamp,CX=k.CX,X=k.X,pop=k.pop,card=k.card,chip=k.chip,eo=k.eo,eio=k.eio,ob=k.ob,lerp=k.lerp,rrect=k.rrect;
var SEN={}; TL.sentences.forEach(function(s){SEN[s.id]=s;});
function A(id){return SEN[id].a} function F(id,f){var s=SEN[id];return s.a+(s.b-s.a)*f} function TKN(id,i){return SEN[id].toks[i][1]}
// shot starts (voice-aligned). Clip shots: 1,3,5,6,8,10,11,13,16,17,18,19 (12 Grok clips).  MG: 2,4,7,9,12,14,15.  20 = end card.
var S=[0,Math.min(2.5,TKN('g1a',8)),SEN['g1b'].b+.2,TKN('g2a',4),A('g3a'),TKN('g3a',6),A('g4a'),A('g5a'),TKN('g5a',5),A('g6a'),TKN('g6a',4),A('g6b'),A('g7a'),A('g7b'),A('g8a'),A('g8b'),A('g9a'),TKN('g9a',5),A('g10a'),A('g11a'),60];
var NS=20;
var CLIPS={1:1,3:1,5:1,6:1,8:1,10:1,11:1,13:1,16:1,17:1,18:1,19:1};
// recovery-scale markers appear on their words
var RBM={iss:A('g6a')+.9,suit:TKN('g5a',8)};
k.RBM=RBM;
function dk(){return k.CUR.dark;}
function ink(){return dk()?C.text:C.ink;}
function sub(){return dk()?'rgba(251,243,223,.92)':C.ink2;}
function eyebrow(txt,t,t0,y){var a=clamp(u(t,t0,.25));X(150,y,1,0,a,function(){ctx.fillStyle=dk()?C.gold:C.orange;ctx.beginPath();ctx.arc(160,y,8,0,7);ctx.fill();T(txt,182,y,{f:'AZ',w:700,s:28,c:dk()?C.gold:C.orangeS,mw:730,sh:dk()});});}
function src(txt,t,t0){var a=clamp(u(t,t0,.3));X(150,1516,1,0,a*.95,function(){T(txt,150,1516,{f:'Mukta',w:800,s:34,c:sub(),mw:768,sh:dk()});});}
function sweep(x,y,w,h,t,per,al,col,r){var p=(t/per)%1.6-.3, cx=x+(w+h)*p-h*.5; ctx.save(); ctx.beginPath(); rrect(x,y,w,h,r||20); ctx.clip(); ctx.globalAlpha*=al; ctx.fillStyle=col||'#fff'; ctx.beginPath(); ctx.moveTo(cx,y); ctx.lineTo(cx+h*.5,y); ctx.lineTo(cx+h*.5-h*.5,y+h); ctx.lineTo(cx-h*.5,y+h); ctx.closePath(); ctx.fill(); ctx.restore();}
function shine(x,y,w,h,t,t1){ if(t>t1+.5) sweep(x,y,w,h,t,2.5,Math.min(1,(t-t1-.5)/.4)*.34,'#ffffff'); } // slow highlight crossing a settled card
function stamp(txt,cx,cy,t,t0,rot,col,sz,fill){
  var p=ob(u(t,t0,.22)); if(p<=0) return; var shake=(1-u(t,t0,.4))*6*Math.sin(t*80);
  X(cx+shake,cy,Math.min(p,1.6),rot,clamp(u(t,t0,.08)),function(){ var w=k.measure(txt,'Yatra',400,sz||90)+64,h=(sz||90)*1.4; ctx.save(); ctx.translate(cx-w/2,cy-h/2); ctx.lineWidth=9; ctx.strokeStyle=col; ctx.fillStyle=fill||C.cream; rrect(0,0,w,h,16); ctx.fill(); ctx.stroke(); ctx.restore(); T(txt,cx,cy+2,{f:'Yatra',w:400,s:sz||90,c:col,a:'center'}); });
}
function label(txt,x,y,t,t0,o){ o=o||{}; var p=pop(t,t0,.3); X(x,y,p.s,0,p.a,function(){ T(txt,x,y,o); }); }
var SC={};
// 1 hook (clip 01, first 2.5 s only) ----------------------------------------------------------------------------------------------------
SC[1]=function(t,l){
  k.head([[{t:'सूट खोएगा'}],[{t:'रोज़ सिर्फ़'}],[{t:'5 mL?',k:1}]],t,-.5,{y:430,s:116,lh:1.12});
  X(CX,900,1,0,1,function(){ chip('1 अंगुश्ताना ≈ 5 mL · हमारी मान्यता',150,860,{s:40,fill:C.gold,shade:C.goldS,pw:28}); });
  X(CX,1010,1,0,1,function(){ T('रेगिस्तान में रोज़ ≈ 6,600 mL निकलता है',150,1010,{f:'Mukta',w:800,s:38,c:C.text,sh:1,mw:768}); T('(हमारा मॉडल)',150,1060,{f:'Mukta',w:700,s:32,c:'rgba(251,243,223,.92)',sh:1,mw:768}); });
};
// 2 MG: one thimble vs a day of water -------------------------------------------------------------------------------------------------------
SC[2]=function(t,l){
  var T0=S[1]; eyebrow('// एक अंगुश्ताना बनाम पूरा दिन',t,T0,350);
  var p=pop(t,T0+.05,.4); X(300,560,p.s,0,p.a,function(){ k.thimble(300,560,210); });
  var q=pop(t,T0+.3,.34); X(CX,520,q.s,0,q.a,function(){ T('1 अंगुश्ताना',470,515,{f:'Yatra',w:400,s:62,c:C.ink,mw:440}); T('≈ 5 mL · हमारी मान्यता',470,585,{f:'Mukta',w:800,s:32,c:C.orangeS,mw:440}); });
  var gT=T0+.35, gp=eo(u(t,gT,.8));
  X(CX,740,1,0,u(t,gT-.1,.3),function(){ T('रोज़ बाहर जाने वाला पानी (हमारा मॉडल)',150,716,{f:'Mukta',w:800,s:32,c:C.ink2,mw:768}); });
  ctx.save(); ctx.fillStyle=C.blueS; rrect(150,745,768*gp,86,14); ctx.fill(); ctx.fillStyle=C.blue; rrect(150,745,768*gp,80,14); ctx.fill(); ctx.restore();
  if(gp>.5) T('≈ 6,600 mL',CX+20,788,{f:'Teko',w:700,s:68,c:C.cream,a:'center',mw:420});
  var sl=pop(t,T0+1.2,.3); X(152,788,sl.s,0,sl.a,function(){ ctx.fillStyle=C.gold; ctx.fillRect(150,745,5,86); ctx.strokeStyle=C.gold; ctx.lineWidth=5; ctx.beginPath(); ctx.moveTo(152,835); ctx.lineTo(152,872); ctx.stroke(); T('5 mL = इस पट्टी का सिर्फ़ 0.08%',150,905,{f:'Mukta',w:800,s:34,c:C.orangeS,mw:768}); });
  var dt=T0+1.5; X(CX,985,1,0,u(t,dt-.1,.3),function(){ T('6,600 ÷ 5 = 1,320 अंगुश्ताना, सूट को खोना है सिर्फ़ 1',150,968,{f:'Mukta',w:800,s:34,c:C.ink,mw:768}); });
  var nd=Math.floor(1320*eo(clamp((t-dt)/.9))); ctx.fillStyle=C.blue; for(var di=0;di<nd;di++){ var dc=di%60, dr=Math.floor(di/60); ctx.beginPath(); ctx.arc(156+dc*12.8,1010+dr*12.8,4.4,0,7); ctx.fill(); }
  var d1=pop(t,dt+1.0,.3); X(156,1010,d1.s,0,d1.a,function(){ ctx.beginPath(); ctx.arc(156,1010,9,0,7); ctx.fillStyle=C.gold; ctx.fill(); ctx.lineWidth=3; ctx.strokeStyle=C.ink; ctx.stroke(); });
  stamp('मुमकिन?',770,412,t,A('g1b')+.35,-5,C.orange,66);
  src('मान्यता: अंगुश्ताना ≈ 5 mL (1–10 mL तक)',t,T0+.6);
  k.CUR.hot=null;
};
// 3 clip 02: the suit in the story -----------------------------------------------------------------------------------------------------------
SC[3]=function(t,l){
  var T0=S[2]; k.head([[{t:'कहानी का'}],[{t:'स्टिलसूट',k:1}]],t,T0+.05,{y:420,s:112});
  var q=pop(t,T0+.5,.3); X(CX,1190,q.s,0,q.a,function(){ T('सूट के अंदर का पानी, सूट में ही',150,1190,{f:'Mukta',w:800,s:36,c:C.text,sh:1,mw:768}); });
};
// 4 MG: the recycle loop --------------------------------------------------------------------------------------------------------------------------
SC[4]=function(t,l){
  var T0=S[3]; eyebrow('// कहानी में पानी का चक्र',t,T0,350);
  var rows=[['पसीना',TKN('g2a',4),520],['पेशाब',TKN('g2a',5),650],['साँस की नमी',TKN('g2a',7),780]];
  var fx=620, fy=650;
  rows.forEach(function(r){ var p=pop(t,r[1]-.05,.32); X(200,r[2],p.s,0,p.a,function(){ k.drop(200,r[2],44,C.blue); T(r[0],262,r[2]+4,{f:'Yatra',w:400,s:42,c:C.ink,mw:200}); });
    var a=u(t,r[1]+.1,.4); if(a>0) k.arrow(488,r[2],lerp(488,fx-84,eo(a)),lerp(r[2],fy,eo(a)),C.blue,9,0); });
  var fp=pop(t,TKN('g2a',10)-.1,.4); X(fx,fy,fp.s,0,fp.a,function(){ ctx.beginPath(); ctx.arc(fx,fy,76,0,7); ctx.fillStyle=C.blueS; ctx.fill(); ctx.beginPath(); ctx.arc(fx,fy,66,0,7); ctx.fillStyle=C.blue; ctx.fill(); ctx.setLineDash([16,12]); ctx.lineDashOffset=-t*50; ctx.lineWidth=7; ctx.strokeStyle=C.cream; ctx.beginPath(); ctx.arc(fx,fy,48,0,7); ctx.stroke(); ctx.setLineDash([]); ctx.lineDashOffset=0; T('साफ़',fx,fy+2,{f:'Yatra',w:400,s:40,c:C.cream,a:'center',mw:80}); });
  var oa=u(t,TKN('g2a',13),.4); if(oa>0) k.arrow(fx+84,fy,fx+84+70*eo(oa),fy,C.blue,9,0);
  var op=pop(t,TKN('g2a',14)-.1,.36); X(830,fy,op.s,0,op.a,function(){ k.bottle(830,fy+70,170,C.blue); T('पीने का पानी',830,fy+118,{f:'Mukta',w:800,s:32,c:C.ink,a:'center',mw:170}); });
  var cp=pop(t,T0+.8,.34); X(CX,1020,cp.s,0,cp.a,function(){ card(150,940,768,170,{fill:C.cream,edge:C.ink}); T('कहानी का दावा:',186,985,{f:'Mukta',w:800,s:32,c:C.orangeS}); T('सब नमी पकड़कर दोबारा पीने लायक',186,1046,{f:'Yatra',w:400,s:44,c:C.ink,mw:700}); });
  shine(150,940,768,170,t,T0+.8);
  var lt=u(t,TKN('g2a',14),.4); if(lt>0){ ctx.save(); ctx.globalAlpha=lt; ctx.setLineDash([14,12]); ctx.lineDashOffset=-t*40; ctx.lineWidth=6; ctx.strokeStyle=C.blue; ctx.beginPath(); ctx.moveTo(830,fy+150); ctx.lineTo(830,850); ctx.lineTo(200,850); ctx.lineTo(200,820); ctx.stroke(); ctx.setLineDash([]); ctx.lineDashOffset=0; for(var di=0;di<3;di++){ var d=(((t*.35)+di/3)%1)*710, px,py; if(d<50){px=830;py=800+d;} else if(d<680){px=830-(d-50);py=850;} else {px=200;py=850-(d-680);} k.drop(px,py,26,C.blue); } ctx.restore(); T('पानी वापस लौटता है',CX,896,{f:'Mukta',w:800,s:34,c:C.blueS,a:'center',mw:600}); }
  src('कहानी का विचार · असली सूट का स्पेसिफ़िकेशन नहीं',t,T0+.5);
};
// 5 clip 05: hard desert day --------------------------------------------------------------------------------------------------------------------
SC[5]=function(t,l){
  var T0=S[4]; k.head([[{t:'रेगिस्तान का'}],[{t:'सख़्त दिन',k:1}]],t,T0+.05,{y:420,s:112});
};
// 6 clip 03: sweat 4.1 L ----------------------------------------------------------------------------------------------------------------------------
SC[6]=function(t,l){
  var T0=S[5]; var p=pop(t,T0+.05,.3); X(150,780,p.s,0,p.a,function(){ chip('सिर्फ़ पसीना',150,760,{s:64,fill:C.gold,shade:C.goldS,pw:32}); });
  var v=4.1*eo(clamp((t-(T0+.5))/1.3)); k.odo(330,950,Math.min(4.1,v),2,112,160,{dec:1,cell:C.cream,ink:C.ink,cc:C.cream});
  X(CX,950,1,0,u(t,T0+.5,.3),function(){ T('लीटर / दिन',520,972,{f:'Yatra',w:400,s:54,c:C.text,sh:1,mw:300}); });
  var q=pop(t,T0+1.6,.34); X(CX,1190,q.s,0,q.a,function(){ T('सख़्त रेगिस्तानी दिन में · दायरा 1–11 L',150,1190,{f:'Mukta',w:800,s:36,c:C.text,sh:1,mw:768}); });
  src('स्रोत: Adolph 1947 (NAP 1993 में)',t,T0+.6);
};
// 7 MG: where the 6.6 L goes ----------------------------------------------------------------------------------------------------------------------
var COMP=[['पसीना',4.1,C.blue,C.blueS],['पेशाब',1.5,C.orange,C.orangeS],['त्वचा से भाप',.5,C.gold,C.goldS],['साँस की नमी',.4,C.green,'#1f6a41'],['बाक़ी',.1,C.inkS,C.ink]];
SC[7]=function(t,l){
  var T0=S[6]; eyebrow('// रोज़ का हिसाब',t,T0,350);
  var x=150, wtot=768, tot=6.6;
  var ba=u(t,T0+.1,.5); ctx.save(); ctx.globalAlpha=clamp(ba*3);
  COMP.forEach(function(c,i){ var f=eo(clamp((t-(T0+.15+i*.28))/.45)); var w=Math.max(c[1]/tot*wtot*f,0); if(w<=0.5){return;} var ww=c[1]/tot*wtot; ctx.fillStyle=c[3]; rrect(x,470,Math.max(w,6),80,i===0?14:6); ctx.fill(); ctx.fillStyle=c[2]; rrect(x,470,Math.max(w,6),74,i===0?14:6); ctx.fill(); x+=ww*f; }); ctx.restore();
  COMP.forEach(function(c,i){ var p=pop(t,T0+.3+i*.28,.3); var y=640+i*66; X(CX,y,p.s,0,p.a,function(){ ctx.fillStyle=c[2]; rrect(150,y-18,36,36,8); ctx.fill(); T(c[0],206,y,{f:'Yatra',w:400,s:40,c:C.ink,mw:330}); T(c[1].toFixed(1)+' L',918,y,{f:'Teko',w:700,s:54,c:C.ink,a:'right'}); }); });
  var vt=TKN('g4a',7); var v=6.6*eo(clamp((t-(vt-.2))/1.2)); X(CX,1020,1,0,u(t,vt-.4,.3),function(){ ctx.fillStyle=C.ink; ctx.fillRect(150,985,768,5); T('कुल ≈',150,1042,{f:'Mukta',w:800,s:40,c:C.ink2}); T(v.toFixed(1)+' L',918,1042,{f:'Teko',w:700,s:96,c:C.blueS,a:'right'}); });
  var bt=TKN('g4a',9); for(var i=0;i<13;i++){ var p2=pop(t,bt+i*.07,.25); X(150+i*58+22,1150,p2.s,0,p2.a,function(){ k.bottle(150+i*58+22,1180,96,C.blue); }); }
  X(CX,1230,1,0,u(t,bt+.6,.3),function(){ T('≈ 13 बोतलें (500 mL वाली)',150,1230,{f:'Mukta',w:800,s:34,c:C.ink,mw:768}); });
  src('हमारा मॉडल: पसीना 4.1 + पेशाब 1.5 + त्वचा 0.5 + साँस 0.4 + बाक़ी 0.1',t,T0+.6);
};
// 8 clip 07: the thimble -----------------------------------------------------------------------------------------------------------------------
SC[8]=function(t,l){
  var T0=S[7]; k.head([[{t:'1 अंगुश्ताना'}],[{t:'≈ 5 mL',k:1}]],t,T0+.05,{y:420,s:112});
  var p=pop(t,T0+.45,.4); X(CX,760,p.s,0,p.a,function(){ k.thimble(210,760,170); T('हमारी मान्यता',330,730,{f:'Mukta',w:800,s:36,c:C.text,sh:1}); T('(असल में 1–10 mL तक)',330,782,{f:'Mukta',w:800,s:36,c:'rgba(251,243,223,.92)',sh:1,mw:560}); });
};
// 9 MG: 5 / 6600 -> 99.92% -----------------------------------------------------------------------------------------------------------------------
SC[9]=function(t,l){
  var T0=S[8]; eyebrow('// 5 ÷ 6,600',t,T0,350);
  var e=pop(t,T0+.1,.36); X(CX,455,e.s,0,e.a,function(){ T('5 ÷ 6,600 = 0.076%',CX,455,{f:'Teko',w:700,s:92,c:C.ink,a:'center',mw:768}); });
  var b=pop(t,T0+.5,.3); X(CX,590,b.s,0,b.a,function(){ ctx.fillStyle=C.blueS; rrect(150,550,768,76,12); ctx.fill(); ctx.fillStyle=C.blue; rrect(150,550,768,70,12); ctx.fill(); ctx.fillStyle=C.gold; ctx.fillRect(150,550,5,76); T('6,600 mL',CX+10,588,{f:'Teko',w:700,s:60,c:C.cream,a:'center'}); });
  var m=pop(t,T0+.9,.4); X(CX,740,m.s,0,m.a,function(){ ctx.strokeStyle=C.gold; ctx.lineWidth=5; ctx.beginPath(); ctx.moveTo(152,630); ctx.lineTo(290,700); ctx.stroke(); ctx.beginPath(); ctx.arc(330,775,76,0,7); ctx.fillStyle=C.cream; ctx.fill(); ctx.lineWidth=8; ctx.strokeStyle=C.gold; ctx.stroke(); ctx.fillStyle=C.gold; ctx.fillRect(300,745,60,60); T('5 mL = खोने की छूट',450,760,{f:'Mukta',w:800,s:36,c:C.orangeS,mw:468}); T('बाक़ी सब लौटाना होगा',450,812,{f:'Mukta',w:800,s:34,c:C.ink,mw:468}); });
  var ot=TKN('g5a',8); var v=99.92*eo(clamp((t-(ot-.45))/1.0)); X(CX,905,1,0,u(t,ot-.4,.3),function(){ T('ज़रूरी रिकवरी',150,905,{f:'Yatra',w:400,s:48,c:C.ink,mw:520}); });
  k.odo(380,1040,Math.min(99.92,Math.max(0,v)),4,100,150,{dec:2,cell:C.cream,ink:C.orangeS,cc:C.orangeS,comma:false});
  X(CX,1040,1,0,u(t,ot,.3),function(){ T('%',700,1050,{f:'Teko',w:700,s:120,c:C.orangeS,ov:0}); });
  var c=pop(t,T0+.6,.3); X(CX,1180,c.s,0,c.a,function(){ T('हमारा हिसाब, असली स्पेसिफ़िकेशन नहीं',150,1180,{f:'Mukta',w:800,s:34,c:C.inkS,mw:520}); });
  k.CUR.hot='suit';
  src('गणित: (1 − 5/6,600) × 100 = 99.92%',t,T0+.4);
};
// 10 clip 09: the station --------------------------------------------------------------------------------------------------------------------
SC[10]=function(t,l){
  var T0=S[9]; var p=pop(t,T0+.05,.3); X(150,400,p.s,0,p.a,function(){ chip('NASA · स्पेस स्टेशन',150,360,{s:58,fill:C.blueL,shade:C.blue,pw:30}); });
  var q=pop(t,T0+.5,.3); X(CX,560,q.s,0,q.a,function(){ T('पानी को रीसायकल करने वाला सिस्टम',150,560,{f:'Mukta',w:800,s:36,c:C.text,sh:1,mw:768}); });
  k.CUR.hot='iss';
};
// 11 clip 17: 98% ----------------------------------------------------------------------------------------------------------------------------------
SC[11]=function(t,l){
  var T0=S[10]; var p=pop(t,T0+.02,.36); X(CX,980,p.s,0,p.a,function(){ T('98%',150,980,{f:'Teko',w:700,s:260,c:C.text,sh:1}); });
  var q=pop(t,T0+.35,.3); X(CX,1170,q.s,0,q.a,function(){ T('पानी की रिकवरी · 2023',150,1170,{f:'Mukta',w:800,s:40,c:C.text,sh:1,mw:768}); chip('स्टेशन में · सूट नहीं',150,1212,{s:40,fill:C.orange,shade:C.orangeS,pw:26,c:C.cream}); });
  k.CUR.hot='iss';
};
// 12 MG: 98% still loses 132 mL ---------------------------------------------------------------------------------------------------------------
SC[12]=function(t,l){
  var T0=S[11]; eyebrow('// 98% पर भी',t,T0,350);
  var e=pop(t,T0+.05,.34); X(CX,450,e.s,0,e.a,function(){ T('2% × 6,600 mL =',150,450,{f:'Teko',w:700,s:80,c:C.ink,mw:768}); });
  var vt=TKN('g6b',3); var v=132*eo(clamp((t-(vt-.8))/.8)); k.odo(430,590,Math.min(132,v),3,110,150,{cell:C.cream,ink:C.orangeS,cc:C.orangeS,comma:false});
  X(CX,590,1,0,u(t,vt-.2,.3),function(){ T('mL / दिन',690,610,{f:'Yatra',w:400,s:50,c:C.orangeS,mw:250}); });
  var gt=TKN('g6b',5); for(var i=0;i<26;i++){ var col=i%13,row=Math.floor(i/13); var p2=pop(t,gt+i*.035,.22); (function(i,col,row,p2){ X(150+col*58+29,760+row*98,p2.s,0,p2.a,function(){ k.thimble(150+col*58+29,760+row*98,52); }); })(i,col,row,p2); }
  X(CX,960,1,0,u(t,gt+.7,.3),function(){ T('≈ 26 अंगुश्ताना, 1 नहीं',150,960,{f:'Yatra',w:400,s:58,c:C.orange,mw:768}); });
  var c=pop(t,gt+1.0,.3); X(CX,1100,c.s,0,c.a,function(){ card(150,1050,768,140,{fill:C.cream,edge:C.ink}); T('ISS 98% = सिस्टम में दिखाया गया',186,1096,{f:'Mukta',w:800,s:34,c:C.ink,mw:700}); T('सूट के लिए 99.92% चाहिए',186,1150,{f:'Yatra',w:400,s:40,c:C.orangeS,mw:700}); });
  shine(150,1050,768,140,t,gt+1.0);
  k.CUR.hot='iss';
  src('गणित: 132 mL ÷ 5 mL ≈ 26 अंगुश्ताना',t,T0+.4);
};
// 13 clip 14: heat (a sunset) ---------------------------------------------------------------------------------------------------------------------
SC[13]=function(t,l){
  var T0=S[12]; k.head([[{t:'असली मुश्किल:'}],[{t:'गर्मी',k:1}]],t,T0+.05,{y:420,s:116});
};
// 14 MG: evaporation = cooling ------------------------------------------------------------------------------------------------------------------------
SC[14]=function(t,l){
  var T0=S[13]; eyebrow('// पसीना उड़ा, गर्मी बाहर',t,T0,350);
  var e=pop(t,T0+.05,.34); X(CX,450,e.s,0,e.a,function(){ T('1 g पसीना उड़ा',150,420,{f:'Yatra',w:400,s:56,c:C.ink,mw:768}); T('≈ 2,426 J गर्मी बाहर',150,500,{f:'Teko',w:700,s:84,c:C.orangeS,mw:768}); });
  var sy=880; ctx.fillStyle=C.paper3; rrect(150,sy,768,80,14); ctx.fill(); ctx.fillStyle=C.goldS; rrect(150,sy,768,56,14); ctx.fill(); T('त्वचा',186,sy+30,{f:'Mukta',w:800,s:34,c:C.cream,ov:0});
  for(var i=0;i<4;i++){ var ph=((t-T0)*.5+i/4)%1; var x=250+i*170, y=sy-10-ph*300; ctx.save(); ctx.globalAlpha=clamp(ph*8)*(1-clamp((ph-.7)/.3)); k.drop(x,y,34*(1-ph*.5),C.blue); ctx.restore(); var ph2=((t-T0)*.5+i/4+.12)%1; ctx.save(); ctx.globalAlpha=clamp(ph2*6)*(1-clamp((ph2-.75)/.25)); k.arrow(x+34,sy-30-ph2*290,x+90,sy-60-ph2*330,C.orange,8,22); ctx.restore(); }
  var lp=pop(t,T0+.9,.34); X(CX,1130,lp.s,0,lp.a,function(){ card(150,1040,768,160,{fill:C.cream,edge:C.green}); T('खुली त्वचा: गर्मी उड़कर निकली',186,1088,{f:'Mukta',w:800,s:34,c:C.green}); T('बंद सूट: वह गर्मी जाएगी कहाँ?',186,1148,{f:'Yatra',w:400,s:42,c:C.orangeS,mw:700}); });
  shine(150,1040,768,160,t,T0+.9);
  src('स्रोत: वाष्पीकरण की गुप्त ऊष्मा ≈ 2,426 J/g (Ashworth 2025)',t,T0+.4);
};
// 15 MG: the book wrote heat exchange -----------------------------------------------------------------------------------------------------------
SC[15]=function(t,l){
  var T0=S[14]; eyebrow('// किताब में',t,T0,350);
  var p=pop(t,T0+.1,.4); X(300,640,p.s,0,p.a,function(){ ctx.fillStyle=C.orangeS; rrect(170,470,260,330,16); ctx.fill(); ctx.fillStyle=C.orange; rrect(170,470,260,318,16); ctx.fill(); ctx.fillStyle=C.gold; ctx.fillRect(170,470,28,330); ctx.fillStyle=C.gold; ctx.beginPath(); ctx.arc(318,610,56,Math.PI,0); ctx.fill(); T('DUNE',300,710,{f:'Teko',w:700,s:66,c:C.cream,a:'center',mw:210}); T('उपन्यास',300,760,{f:'Mukta',w:800,s:30,c:C.cream,a:'center',mw:210}); });
  var q=pop(t,T0+.6,.34); X(CX,600,q.s,0,q.a,function(){ T('हीट-एक्सचेंज',470,540,{f:'Yatra',w:400,s:60,c:C.ink,mw:450}); T('का ज़िक्र,',470,610,{f:'Yatra',w:400,s:60,c:C.ink,mw:450}); T('लिखा गया था',470,680,{f:'Mukta',w:800,s:44,c:C.green,mw:450}); });
  var c=pop(t,T0+1.0,.34); X(CX,1030,c.s,0,c.a,function(){ card(150,880,768,290,{fill:C.cream,edge:C.ink}); T('“…you won\'t lose more than',186,935,{f:'Yatra',w:400,s:42,c:C.ink,mw:700}); T('a thimbleful of moisture a day.”',186,990,{f:'Yatra',w:400,s:42,c:C.ink,mw:700}); T('— Liet-Kynes, Dune (उपन्यास)',186,1052,{f:'Mukta',w:800,s:32,c:C.orangeS,mw:700}); T('हर्बर्ट ने गर्मी का हिसाब भी लिखा था',186,1114,{f:'Mukta',w:800,s:34,c:C.green,mw:700}); });
  shine(150,880,768,290,t,T0+1.0);
};
// 16 clip 15: where does the heat go -----------------------------------------------------------------------------------------------------------
SC[16]=function(t,l){
  var T0=S[15]; k.head([[{t:'गर्मी आख़िर'}],[{t:'जाएगी कहाँ?',k:1}]],t,T0+.05,{y:420,s:112});
  var f=u(t,T0+.6,1.2); var x=lerp(190,760,eio(f)), y=lerp(1000,820,eio(f))-50*Math.sin(Math.PI*f);
  X(x,y,1,0,clamp(f*6),function(){ k.arrow(x-90,y+30,x+60,y-30,C.orange,14,40); });
  var q=pop(t,T0+1.3,.3); X(CX,900,q.s,0,q.a,function(){ T('?',800,930,{f:'Yatra',w:400,s:170,c:C.gold,a:'center',sh:1}); });
};
// 17 clip 12 -------------------------------------------------------------------------------------------------------------------------------------
SC[17]=function(t,l){
  var T0=S[16]; k.head([[{t:'क्या आप'}],[{t:'पहनोगे?',k:1}]],t,T0+.05,{y:420,s:116});
};
// 18 clip 20 -------------------------------------------------------------------------------------------------------------------------------------
SC[18]=function(t,l){
  var T0=S[17]; k.head([[{t:'अपना ही पानी,'}],[{t:'साफ़ करके?',k:1}]],t,T0+.05,{y:420,s:104});
};
// 19 clip 22: send it to someone stuck in the desert -----------------------------------------------------------------------------------------
SC[19]=function(t,l){
  var T0=S[18]; k.head([[{t:'भेजिए उसे,'}]],t,T0+.05,{y:420,s:108});
  var q=pop(t,T0+.5,.3); X(CX,540,q.s,0,q.a,function(){ T('जो रेगिस्तान में फँसा हो',150,540,{f:'Yatra',w:400,s:54,c:C.text,sh:1,mw:768}); });
  var f=u(t,T0+.3,1.6); var x=lerp(210,760,eio(f)), y=lerp(780,700,eio(f))-90*Math.sin(Math.PI*f);
  X(x,y,1,0,clamp(f*6),function(){ ctx.save(); ctx.translate(x,y); ctx.rotate(-.35+f*.7); ctx.fillStyle=C.gold; ctx.beginPath(); ctx.moveTo(-60,-30); ctx.lineTo(70,0); ctx.lineTo(-60,30); ctx.lineTo(-36,0); ctx.closePath(); ctx.fill(); ctx.restore(); });
  var pp=pop(t,T0+1.2,.34); X(760,700,pp.s,0,pp.a,function(){ var ph=((t-T0)*.9)%1; ctx.save(); ctx.globalAlpha=(1-ph)*.8; ctx.beginPath(); ctx.arc(760,700,26+ph*70,0,7); ctx.lineWidth=6; ctx.strokeStyle=C.gold; ctx.stroke(); ctx.restore(); ctx.beginPath(); ctx.arc(760,700,17,0,7); ctx.fillStyle=C.gold; ctx.fill(); ctx.lineWidth=5; ctx.strokeStyle=C.dark; ctx.stroke(); });
};
// 20 end card ----------------------------------------------------------------------------------------------------------------------------------------
var PIMG=new Image(); PIMG.src=window.PROFILE; window.__pimg=PIMG;
SC[20]=function(t,l){
  var T0=S[19]; var p=pop(t,T0+.05,.35), R=165, cy=470; var pulse=(t*.9)%1;
  X(CX,cy,p.s,0,p.a,function(){ ctx.beginPath(); ctx.arc(CX,cy,R+26,0,7); ctx.fillStyle=C.dark; ctx.fill(); ctx.save(); ctx.beginPath(); ctx.arc(CX,cy,R,0,7); ctx.clip(); ctx.drawImage(PIMG,CX-R,cy-R,R*2,R*2); ctx.restore(); ctx.beginPath(); ctx.arc(CX,cy,R+10,0,7); ctx.lineWidth=14; ctx.strokeStyle=C.lime; ctx.stroke(); });
  ctx.save(); ctx.globalAlpha=(1-pulse)*.7; ctx.beginPath(); ctx.arc(CX,cy,R+30+pulse*90,0,7); ctx.lineWidth=6; ctx.strokeStyle=C.lime; ctx.stroke(); ctx.restore();
  var s='nerdlogic.co', n=Math.floor(clamp((t-(T0+.3))/.8)*s.length); var cur=((t*2)%1<.5)?'▌':'';
  X(CX,740,1,0,clamp(u(t,T0+.25,.2)),function(){ ctx.fillStyle=C.dark; rrect(150,680,768,120,26); ctx.fill(); T(s.slice(0,n)+(n<s.length||t<59.5?cur:''),CX,742,{f:'Teko',w:700,s:104,c:C.lime,a:'center',mw:700}); });
  [['LIKE',T0+.5],['SHARE',T0+.85],['SUBSCRIBE',T0+1.2]].forEach(function(b,i){var p2=pop(t,b[1],.3),pl=1+.04*Math.sin((t-b[1])*8+i*1.7); var x=[150,392,634][i],w=[236,236,284][i]; X(x+w/2,890,p2.s*pl,0,p2.a,function(){ ctx.save(); rrect(x,830,w-6,120,18); ctx.fillStyle=C.lime; ctx.fill(); ctx.restore(); T(b[0],x+(w-6)/2,890,{f:'Teko',w:700,s:60,c:C.dark,a:'center',mw:w-40});});});
  var r=pop(t,T0+1.0,.34); X(CX,1130,r.s,0,r.a,function(){ card(150,1010,768,290,{fill:C.cream,edge:C.ink}); T('याद रखिए',186,1056,{f:'Mukta',w:800,s:34,c:C.orangeS}); T('6.6 L/दिन · 5 mL छूट',186,1112,{f:'Teko',w:700,s:64,c:C.ink,mw:700,ov:1}); T('99.92% रिकवरी चाहिए (हमारा हिसाब)',186,1172,{f:'Mukta',w:800,s:34,c:C.ink,mw:700,ov:1}); T('ISS-स्तर (98%) पर 132 mL रोज़ (हमारा हिसाब)',186,1224,{f:'Mukta',w:800,s:34,c:C.blueS,mw:700,ov:1}); T('असली सवाल: गर्मी कहाँ जाएगी?',186,1272,{f:'Mukta',w:700,s:32,c:C.orangeS,mw:700,ov:1}); });
};
k.S=S; k.NS=NS; k.SC=SC; k.CLIPS=CLIPS;
})();
