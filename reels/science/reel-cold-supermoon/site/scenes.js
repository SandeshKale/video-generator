(function(){
var k=K,ctx=k.ctx,C=k.C,T=k.T,u=k.u,clamp=k.clamp,CX=k.CX,X=k.X,pop=k.pop,card=k.card,chip=k.chip,eo=k.eo,eio=k.eio,ob=k.ob,lerp=k.lerp,rrect=k.rrect,moon=k.moon;
var SEN={}; TL.sentences.forEach(function(s){SEN[s.id]=s;});
function A(id){return SEN[id].a} function F(id,f){var s=SEN[id];return s.a+(s.b-s.a)*f} function TKN(id,i){return SEN[id].toks[i][1]}
// shot starts (voice-aligned). Clip shots: 1,2,3,5,7,9,11,13,15,17,19,20.  MG: 4,6,8,10,12,14,16,18.  21 = end card.
var S=[0,TKN('g1a',9),A('g2a'),A('g2b'),A('g3a'),A('g3b'),A('g4b'),F('g4b',.5),A('g5a'),F('g5a',.5),A('g6b'),TKN('g6b',5)-.05,A('g7a'),F('g7a',.55),A('g8a'),A('g8b'),A('g9a'),A('g9c'),A('g9c'),A('g9d')-.05,A('g9d')-.05,60]; // shots 18 and 20 are zero-length (script trimmed to fit 60 s)
var NS=21;
var CLIPS={1:1,2:1,3:1,5:1,7:1,9:1,11:1,13:1,15:1,17:1,19:1,20:1};
// distance-ribbon markers appear on their words
var RBM={ice:A('g2b')+1.1,avg:A('g3a')+.9,gap:A('g3b')+.7,apo:S[11]+1.0};
k.RBM=RBM;
function eyebrow(txt,t,t0,y){var a=clamp(u(t,t0,.25));X(150,y,1,0,a,function(){ctx.fillStyle=C.sun;ctx.beginPath();ctx.arc(160,y,8,0,7);ctx.fill();T(txt,182,y,{f:'AZ',w:700,s:30,c:C.sun,mw:700});});}
function src(txt,t,t0){var a=clamp(u(t,t0,.3));X(150,1516,1,0,a*.95,function(){T(txt,150,1516,{f:'Mukta',w:800,s:35,c:'rgba(226,231,255,.95)',mw:768,sh:1});});}
function ghost(x,y,w,h,t,t1){ if(t>t1+.5){ var al=Math.min(1,(t-t1-.5)/.4)*.2; sweep(x,y,w,h,t,2.5,al,'#ffffff'); } } // card shine: a slow highlight crossing a settled card (no placeholder boxes)
function stamp(txt,cx,cy,t,t0,rot,col,sz,fill){
  var p=ob(u(t,t0,.22)); if(p<=0) return; var shake=(1-u(t,t0,.4))*6*Math.sin(t*80);
  X(cx+shake,cy,Math.min(p,1.6),rot,clamp(u(t,t0,.08)),function(){ var w=k.measure(txt,'Baloo',800,sz||90)+64,h=(sz||90)*1.3; ctx.save(); ctx.translate(cx-w/2,cy-h/2); ctx.lineWidth=8; ctx.strokeStyle=col; ctx.fillStyle=fill||'rgba(8,11,34,.72)'; rrect(0,0,w,h,18); ctx.fill(); ctx.stroke(); ctx.restore(); T(txt,cx,cy+2,{f:'Baloo',w:800,s:sz||90,c:col,a:'center'}); });
}
function sweep(x,y,w,h,t,per,al,col){var p=(t/per)%1.6-.3, cx=x+(w+h)*p-h*.5; ctx.save(); ctx.beginPath(); rrect(x,y,w,h,22); ctx.clip(); ctx.globalAlpha*=al; ctx.fillStyle=col||'#fff'; ctx.beginPath(); ctx.moveTo(cx,y); ctx.lineTo(cx+h*.5,y); ctx.lineTo(cx+h*.5-h*.5,y+h); ctx.lineTo(cx-h*.5,y+h); ctx.closePath(); ctx.fill(); ctx.restore();}
var SC={};
// 1 hook (clip 01) ------------------------------------------------------------------------------------------------------------
SC[1]=function(t,l){
  k.head([[{t:'साल का सबसे'}],[{t:'बड़ा चाँद?',k:1}]],t,-.5,{y:400,s:120});
  var blink=.55+.45*Math.sin(t*6);
  X(CX,1060,1,0,1,function(){ chip('7.8% बड़ा',150,1010,{s:60,fill:C.ice,shade:C.iceS,pw:30}); chip('16% उजाला',520,1010,{s:60,fill:C.sun,shade:C.sunS,pw:30}); });
  X(CX,820,1,0,1,function(){ ctx.save(); ctx.fillStyle='rgba(8,11,34,.78)'; rrect(250,786,660,60,30); ctx.fill(); ctx.restore(); T('NOT TO SCALE · चाँद बढ़ा-चढ़ाकर',580,817,{f:'AZ',w:700,s:30,c:C.cream,a:'center',mw:620}); });
  X(CX,1150,1,0,1,function(){ T('औसत चाँद की तुलना में (हमारी गणना)',150,1150,{f:'Mukta',w:800,s:36,c:C.text,sh:1,mw:768}); });
};
// 2 city moon (clip 02) --------------------------------------------------------------------------------------------------------
SC[2]=function(t,l){
  var a=pop(t,S[1]+.05,.34); X(150,400,a.s,0,a.a,function(){ chip('24 दिसंबर 2026',150,350,{s:66,fill:C.cream,shade:C.creamS,pw:34}); });
  var b=pop(t,S[1]+.4,.34); X(150,520,b.s,0,b.a,function(){ chip('कोल्ड सुपरमून',150,470,{s:66,fill:C.ice,shade:C.iceS,pw:34}); });
  var c2=pop(t,S[1]+.8,.3); X(CX,1010,c2.s,0,c2.a,function(){ ctx.save(); ctx.fillStyle='rgba(8,11,34,.78)'; rrect(200,978,680,60,30); ctx.fill(); ctx.restore(); T('NOT TO SCALE · चाँद बढ़ा-चढ़ाकर',540,1009,{f:'AZ',w:700,s:30,c:C.cream,a:'center',mw:640}); });
};
// 3 family (clip 03): the instant of the full Moon ----------------------------------------------------------------------------------
SC[3]=function(t,l){
  var nq=pop(t,S[2]+1.0,.3); X(300,630,nq.s,0,nq.a,function(){ T('यह तस्वीर रात की है,',150,606,{f:'Mukta',w:800,s:34,c:C.cream,sh:1,mw:520}); T('पर पल सुबह का है',150,650,{f:'Mukta',w:800,s:34,c:C.ice,sh:1,mw:520}); });
  var p=pop(t,S[2]+.1,.36); X(CX,430,p.s,0,p.a,function(){ T('24 दिसंबर · सुबह',150,370,{f:'Baloo',w:800,s:66,c:C.text,sh:1}); T('06:58',150,490,{f:'Baloo',w:800,s:150,c:C.ice,sh:1}); T('IST',560,462,{f:'Baloo',w:800,s:54,c:C.ice,sh:1}); T('= 01:28 UTC',560,522,{f:'Mukta',w:800,s:36,c:C.cream,sh:1}); });
  };
// 4 MG: instant + distance ----------------------------------------------------------------------------------------------------
SC[4]=function(t,l){
  var T0=S[3]; eyebrow('// पूर्णिमा का क्षण',t,T0,350);
  // clock dial (06:58)
  var p=pop(t,T0+.1,.4); X(300,640,p.s,0,p.a,function(){ ctx.beginPath(); ctx.arc(300,640,150,0,7); ctx.fillStyle=C.night4; ctx.fill(); ctx.beginPath(); ctx.arc(300,640,138,0,7); ctx.fillStyle=C.night3; ctx.fill();
    for(var i=0;i<12;i++){ var a=i/12*Math.PI*2; ctx.strokeStyle=C.mist; ctx.lineWidth=i%3?4:8; ctx.beginPath(); ctx.moveTo(300+Math.sin(a)*118,640-Math.cos(a)*118); ctx.lineTo(300+Math.sin(a)*132,640-Math.cos(a)*132); ctx.stroke(); }
    var hm=u(t,T0+.2,1.2); var h=(6+58/60)/12*Math.PI*2*eo(hm), mm=(58/60)*Math.PI*2*eo(hm);
    ctx.lineCap='round'; ctx.strokeStyle=C.cream; ctx.lineWidth=12; ctx.beginPath(); ctx.moveTo(300,640); ctx.lineTo(300+Math.sin(h)*74,640-Math.cos(h)*74); ctx.stroke();
    ctx.strokeStyle=C.ice; ctx.lineWidth=8; ctx.beginPath(); ctx.moveTo(300,640); ctx.lineTo(300+Math.sin(mm)*112,640-Math.cos(mm)*112); ctx.stroke(); ctx.beginPath(); ctx.arc(300,640,12,0,7); ctx.fillStyle=C.sun; ctx.fill(); });
  if(t>T0+1.5){ var ph4=((t-T0-1.5)*.8)%1; ctx.save(); ctx.globalAlpha=(1-ph4)*.6; ctx.strokeStyle=C.ice; ctx.lineWidth=6; ctx.beginPath(); ctx.arc(300,640,158+ph4*70,0,7); ctx.stroke(); ctx.restore(); }
  var q=pop(t,T0+.25,.3); X(700,610,q.s,0,q.a,function(){ T('24 दिसंबर',500,560,{f:'Baloo',w:800,s:64,c:C.text}); T('06:58 IST',500,640,{f:'Baloo',w:800,s:76,c:C.ice}); T('सुबह',500,712,{f:'Mukta',w:700,s:40,c:C.mist}); });
  // Earth - Moon distance odometer
  X(CX,800,1,0,u(t,T0+.6,.3),function(){ T('चाँद पूरा होने पर, ज़मीन से दूरी',150,832,{f:'Mukta',w:700,s:36,c:C.text,mw:768}); });
  var v=356740*eo(clamp((t-(T0+.9))/1.5)); k.odo(CX-30,960,Math.min(356740,v),6,100,140,{cell:C.cream,ink:C.ink,cc:C.ice});
  X(CX,960,1,0,u(t,T0+.9,.3),function(){ T('km',846,1050,{f:'AZ',w:700,s:34,c:C.ice,ov:1}); });
  var n=pop(t,T0+1.4,.34); X(CX,1190,n.s,0,n.a,function(){ card(150,1120,768,150,{fill:C.night2,edge:C.sun}); ctx.fillStyle=C.sun; ctx.beginPath(); ctx.arc(205,1195,22,0,7); ctx.fill(); T('देखिए: 23 या 24 की शाम',250,1175,{f:'Mukta',w:800,s:42,c:C.text,mw:640}); T('पूरब में उगता है, सुबह होते ही डूबने लगता है',250,1225,{f:'Mukta',w:700,s:30,c:C.mist,mw:640}); });
  ghost(150,1120,768,150,t,T0+1.4);
  src('स्रोत: Space.com / Espenak · गणना हमारी',t,T0+.4);
};
// 5 coin (clip 05): the average distance --------------------------------------------------------------------------------------
SC[5]=function(t,l){
  var T0=S[4]; var p=pop(t,T0+.1,.34); X(CX,400,p.s,0,p.a,function(){ T('औसत दूरी',150,370,{f:'Baloo',w:800,s:70,c:C.text,sh:1}); T('384,400',150,500,{f:'Baloo',w:800,s:150,c:C.lav,sh:1}); T('km',150+k.measure('384,400','Baloo',800,150)+16,520,{f:'AZ',w:700,s:36,c:C.lav,sh:1}); });
  k.CUR.hot='avg';
};
// 6 MG: subtraction -----------------------------------------------------------------------------------------------------------
SC[6]=function(t,l){
  var T0=S[5]; eyebrow('// कितना नज़दीक?',t,T0,350);
  var sc=700/384400, x0=150;
  var a=pop(t,T0+.1,.34); X(CX,470,a.s,0,a.a,function(){ T('औसत',x0,440,{f:'Mukta',w:800,s:34,c:C.lav}); rrect(x0,470,384400*sc,60,16); ctx.fillStyle=C.lavS; ctx.fill(); rrect(x0,470,384400*sc,54,16); ctx.fillStyle=C.lav; ctx.fill(); T('384,400',x0+14,500,{f:'AZ',w:700,s:28,c:C.ink}); });
  var b=pop(t,T0+.45,.34); X(CX,600,b.s,0,b.a,function(){ T('इस बार',x0,590,{f:'Mukta',w:800,s:34,c:C.ice}); rrect(x0,620,356740*sc,60,16); ctx.fillStyle=C.iceS; ctx.fill(); rrect(x0,620,356740*sc,54,16); ctx.fillStyle=C.ice; ctx.fill(); T('356,740',x0+14,650,{f:'AZ',w:700,s:28,c:C.ink}); });
  var g=u(t,A('g3b')+.4,.5); if(g>0){ ctx.save(); ctx.globalAlpha=g; var gx0=x0+356740*sc, gx1=x0+384400*sc; ctx.fillStyle=C.sun; rrect(gx0,620,(gx1-gx0)*eo(g),54,10); ctx.fill(); ctx.strokeStyle=C.sun; ctx.lineWidth=5; ctx.beginPath(); ctx.moveTo(gx0,710); ctx.lineTo(gx0,730); ctx.lineTo(gx1,730); ctx.lineTo(gx1,710); ctx.stroke(); ctx.restore(); }
  X(CX,800,1,0,u(t,T0+.8,.3),function(){ T('384,400 − 356,740 =',150,795,{f:'Baloo',w:800,s:58,c:C.text}); });
  var v=27660*eo(clamp((t-(A('g3b')+.5))/1.2)); k.odo(CX-40,950,Math.min(27660,v),5,104,140,{cell:C.sun,ink:C.ink,cc:C.sun});
  X(CX,950,1,0,u(t,A('g3b')+.5,.3),function(){ T('km',CX-40+270,1030,{f:'AZ',w:700,s:34,c:C.sun,ov:1}); });
  var n=pop(t,A('g3b')+1.5,.34); X(CX,1190,n.s,0,n.a,function(){ card(150,1110,768,150,{fill:C.night2,edge:C.ice}); T('औसत से 27,660 km नज़दीक',186,1165,{f:'Baloo',w:800,s:50,c:C.ice,mw:700}); T('इतना बड़ा फ़र्क, पैमाने पर छोटा दिखता है',186,1220,{f:'Mukta',w:700,s:30,c:C.mist,mw:700}); });
  ghost(150,1110,768,150,t,A('g3b')+1.5);
  src('गणना: 384,400 − 356,740 = 27,660 km',t,T0+.4);
  k.CUR.hot='ice';
};
// 7 ridge (clip 07): the division ---------------------------------------------------------------------------------------------
SC[7]=function(t,l){
  var T0=S[6]; var p=pop(t,T0+.2,.34); X(CX,430,p.s,0,p.a,function(){ T('384,400',150,380,{f:'Baloo',w:800,s:104,c:C.lav,sh:1}); T('÷',150,490,{f:'Baloo',w:800,s:104,c:C.text,sh:1}); T('356,740',260,490,{f:'Baloo',w:800,s:104,c:C.ice,sh:1}); });
  var q=pop(t,T0+1.1,.3); X(CX,610,q.s,0,q.a,function(){ T('जितना नज़दीक, उतना बड़ा',150,600,{f:'Mukta',w:800,s:40,c:C.sun,sh:1}); T('औसत दूरी ÷ इस बार की दूरी',150,655,{f:'Mukta',w:700,s:34,c:C.text,sh:1}); });
};
// 8 MG: result 1.078 + discs --------------------------------------------------------------------------------------------------
SC[8]=function(t,l){
  var T0=S[7]; eyebrow('// जवाब',t,T0,350);
  var v=1.078*eo(clamp((t-(T0+.1))/.8)); k.odo(CX,470,Math.max(1.0,v),4,96,132,{dec:3,cell:C.cream,ink:C.ink,cc:C.sun,comma:false});
  var R=170, cx=CX, cy=840, rs=R*1.0775;
  var p=pop(t,T0+.55,.4); X(cx,cy,p.s,0,p.a,function(){ ctx.beginPath(); ctx.arc(cx,cy,rs*1.16,0,7); ctx.fillStyle=C.night2; ctx.fill(); moon(cx,cy,rs,{rings:0,base:C.cream,shade:C.creamS}); ctx.beginPath(); ctx.arc(cx,cy,R,0,7); ctx.lineWidth=6; ctx.setLineDash([14,10]); ctx.lineDashOffset=-t*38; ctx.strokeStyle=C.lavS; ctx.stroke(); ctx.setLineDash([]); ctx.lineDashOffset=0; });
  var q=pop(t,T0+.95,.34); X(CX,840,q.s,0,q.a,function(){ T('औसत चाँद',cx+rs+18-8,770,{f:'Mukta',w:800,s:30,c:C.lav,a:'left',ov:0}); ctx.strokeStyle=C.lav; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(cx+R*.72,cy-R*.69); ctx.lineTo(cx+rs+10,780); ctx.stroke(); });
  var m=pop(t,T0+1.0,.34); X(CX,1150,m.s,0,m.a,function(){ card(150,1060,768,200,{fill:C.night2,edge:C.ice}); T('7.8% बड़ा',186,1130,{f:'Baloo',w:800,s:84,c:C.ice,mw:700}); T('चौड़ाई में, औसत चाँद से',186,1210,{f:'Mukta',w:700,s:36,c:C.text,mw:700}); });
  ghost(150,1060,768,200,t,T0+1.0);
  src('असली अनुपात: दोनों चाँद एक ही पैमाने पर',t,T0+.4);
  k.CUR.hot='ice';
};
// 9 close-up (clip 09) ---------------------------------------------------------------------------------------------------------
SC[9]=function(t,l){
  var T0=S[8]; var p=pop(t,T0+.2,.34); X(CX,420,p.s,0,p.a,function(){ chip('7.8% बड़ा',150,340,{s:112,fill:C.ice,shade:C.iceS,pw:36,h:170}); });
  var q=pop(t,T0+.8,.3); X(CX,570,q.s,0,q.a,function(){ ctx.save(); ctx.fillStyle='rgba(8,11,34,.74)'; rrect(150,538,520,64,22); ctx.fill(); ctx.restore(); T('औसत चाँद की तुलना में',172,571,{f:'Mukta',w:800,s:36,c:C.text,mw:480}); });
};
// 10 MG: brightness = size squared ---------------------------------------------------------------------------------------------
SC[10]=function(t,l){
  var T0=S[9]; eyebrow('// उजाला = चौड़ाई × चौड़ाई',t,T0,350);
  var s1=250, s2=250*1.0775, cx=330, cy=700;
  var a=pop(t,T0+.2,.36); X(cx,cy,a.s,0,a.a,function(){ rrect(cx-s1/2,cy-s1/2,s1,s1,10); ctx.fillStyle=C.lav; ctx.fill(); T('1 × 1',cx,cy,{f:'Baloo',w:800,s:54,c:C.ink,a:'center'}); T('औसत',cx,cy+s1/2+34,{f:'Mukta',w:800,s:30,c:C.lav,a:'center'}); });
  var b=pop(t,T0+.7,.36); X(700,cy,b.s,0,b.a,function(){ rrect(700-s2/2,cy-s2/2,s2,s2,10); ctx.fillStyle=C.ice; ctx.fill(); ctx.save(); rrect(700-s2/2,cy-s2/2,s2,s2,10); ctx.clip(); ctx.fillStyle=C.lav; ctx.fillRect(700-s2/2,cy-s2/2,s1,s1); ctx.restore(); T('1.078²',700,cy,{f:'Baloo',w:800,s:48,c:C.ink,a:'center'}); T('इस बार',700,cy+s2/2+34,{f:'Mukta',w:800,s:30,c:C.ice,a:'center'}); });
  X(CX,960,1,0,u(t,T0+.9,.3),function(){ T('1.078 × 1.078 = 1.16',CX,960,{f:'Baloo',w:800,s:62,c:C.text,a:'center',mw:768}); });
  var m=pop(t,T0+1.5,.34); X(CX,1140,m.s,0,m.a,function(){ card(150,1050,768,200,{fill:C.night2,edge:C.sun}); T('≈ 16% ज़्यादा उजाला',186,1120,{f:'Baloo',w:800,s:68,c:C.sun,mw:700}); T('औसत चाँद की तुलना में',186,1200,{f:'Mukta',w:700,s:36,c:C.text,mw:700}); });
  ghost(150,1050,768,200,t,T0+1.5);
  src('गणना: चौड़ाई × चौड़ाई',t,T0+.4);
};
// 11 cold moon (clip 12) -------------------------------------------------------------------------------------------------------
SC[11]=function(t,l){
  var T0=S[10]; var p=pop(t,T0+.15,.36); X(CX,430,p.s,0,p.a,function(){ chip('कोल्ड सुपरमून',150,340,{s:84,fill:C.ice,shade:C.iceS,pw:36,h:170}); });
  var q=pop(t,T0+.7,.3); X(CX,580,q.s,0,q.a,function(){ card(150,545,560,64,{fill:C.night2,r:22,step:0}); T('कोल्ड = दिसंबर की पूर्णिमा का नाम',172,580,{f:'Mukta',w:700,s:30,c:C.text,mw:520}); });
};
// 12 MG: orbit, perigee vs apogee ----------------------------------------------------------------------------------------------
SC[12]=function(t,l){
  var T0=S[11]; eyebrow('// सुपरमून = पेरिजी के पास',t,T0,350);
  var ox=CX, oy=800, ea=330, eb=250, fc=Math.sqrt(ea*ea-eb*eb); var earth=[ox-fc*.9+0,oy];
  var p=pop(t,T0+.1,.4); X(ox,oy,p.s,0,p.a,function(){ ctx.beginPath(); ctx.ellipse(ox,oy,ea,eb,0,0,7); ctx.lineWidth=8; ctx.strokeStyle=C.night4; ctx.stroke(); ctx.setLineDash([2,18]); ctx.lineCap='round'; ctx.lineWidth=8; ctx.strokeStyle=C.mist; ctx.stroke(); ctx.setLineDash([]); });
  // Earth at the focus
  var e=pop(t,T0+.3,.4); X(earth[0],earth[1],e.s,0,e.a,function(){ ctx.beginPath(); ctx.arc(earth[0],earth[1],44,0,7); ctx.fillStyle=C.night4; ctx.fill(); ctx.beginPath(); ctx.arc(earth[0],earth[1],36,0,7); ctx.fillStyle=C.iceS; ctx.fill(); ctx.save(); ctx.beginPath(); ctx.arc(earth[0],earth[1],36,0,7); ctx.clip(); ctx.beginPath(); ctx.arc(earth[0]-4,earth[1]-4,36,0,7); ctx.fillStyle=C.mint; ctx.fill(); ctx.restore(); });
  // Moon moving along the orbit towards perigee (right side = near the focus side? put perigee at the right vertex)
  var ang=lerp(-.55,-Math.PI,eio(clamp((t-(T0+.5))/3.2))); var mx=ox+ea*Math.cos(ang), my=oy+eb*Math.sin(ang);
  var m=pop(t,T0+.5,.4); X(mx,my,m.s,0,m.a,function(){ moon(mx,my,30,{rings:1,ring1:C.night3}); });
  var pg=pop(t,T0+1.2,.34); X(CX,oy,pg.s,0,pg.a,function(){ ctx.beginPath(); ctx.arc(ox-ea,oy,14,0,7); ctx.fillStyle=C.ice; ctx.fill(); ctx.strokeStyle=C.ice; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(ox-ea-8,oy-18); ctx.lineTo(178,566); ctx.stroke(); T('पेरिजी',150,480,{f:'Baloo',w:800,s:46,c:C.ice}); T('सबसे पास',150,528,{f:'Mukta',w:700,s:30,c:C.mist,ov:0}); });
  if(t>T0+1.4){ var ph=((t-T0-1.4)*.9)%1; ctx.save(); ctx.globalAlpha=(1-ph)*.7; ctx.strokeStyle=C.ice; ctx.lineWidth=5; ctx.beginPath(); ctx.arc(ox-ea,oy,16+ph*46,0,7); ctx.stroke(); ctx.restore(); }
  if(t>T0+2.4){ var ph2=((t-T0-2.4)*.7)%1; ctx.save(); ctx.globalAlpha=(1-ph2)*.5; ctx.strokeStyle=C.mint; ctx.lineWidth=4; ctx.beginPath(); ctx.arc(earth[0],earth[1],46+ph2*70,0,7); ctx.stroke(); ctx.restore(); }
  var ap=pop(t,T0+2.2,.34); X(CX,oy,ap.s,0,ap.a,function(){ ctx.beginPath(); ctx.arc(ox+ea,oy,14,0,7); ctx.fillStyle=C.ember; ctx.fill(); T('अपोजी',ox+ea-20,oy+64,{f:'Baloo',w:800,s:44,c:C.ember,a:'right'}); T('सबसे दूर',ox+ea-20,oy+108,{f:'Mukta',w:700,s:30,c:C.mist,a:'right',ov:0}); });
  X(CX,1140,1,0,u(t,T0+1.2,.3),function(){ card(150,1090,768,170,{fill:C.night2,edge:C.ice}); T('पेरिजी: ~356,650 km',186,1145,{f:'Baloo',w:800,s:52,c:C.ice,mw:700}); T('अपोजी: ~406,000 km (सबसे छोटा पूर्ण चाँद)',186,1210,{f:'Mukta',w:700,s:32,c:C.ember,mw:700}); });
  ghost(150,1090,768,170,t,T0+1.2);
  src('सांकेतिक चित्र · कक्षा बढ़ा-चढ़ाकर',t,T0+.4);
  k.CUR.hot=t<T0+2.2?'ice':'apo';
};
// 13 sea (clip 14): the other baseline ------------------------------------------------------------------------------------------
SC[13]=function(t,l){
  var T0=S[12]; var p=pop(t,T0+.2,.34); X(CX,420,p.s,0,p.a,function(){ chip('14% बड़ा',150,340,{s:84,fill:C.ember,shade:C.emberS,pw:30,h:126}); chip('30% उजला',150,480,{s:84,fill:C.ember,shade:C.emberS,pw:30,h:126}); });
  var q=pop(t,T0+.35,.3); X(CX,650,q.s,0,q.a,function(){ T('आधार: साल का सबसे छोटा चाँद',150,650,{f:'Mukta',w:800,s:36,c:C.ember,sh:1,mw:768}); });
  k.CUR.hot='apo';
};
// 14 MG: baseline card -------------------------------------------------------------------------------------------------------------
SC[14]=function(t,l){
  var T0=S[13]; eyebrow('// तुलना का आधार',t,T0,350);
  var a=pop(t,T0+.1,.36); X(CX,490,a.s,0,a.a,function(){ card(150,390,768,290,{fill:C.night2,edge:C.ember}); moon(262,500,46,{rings:0,base:C.ember,shade:C.emberS,plain:1}); T('सबसे छोटा चाँद',350,440,{f:'Mukta',w:800,s:34,c:C.ember,mw:520}); T('~406,000 km',350,495,{f:'AZ',w:700,s:30,c:C.text}); T('14% बड़ा · 30% उजला',186,610,{f:'Baloo',w:800,s:58,c:C.ember,mw:700}); });
  var b=pop(t,T0+.8,.36); X(CX,830,b.s,0,b.a,function(){ card(150,730,768,290,{fill:C.night2,edge:C.lav}); moon(262,840,46,{rings:0,base:C.lav,shade:C.lavS,plain:1}); T('औसत चाँद',350,780,{f:'Mukta',w:800,s:34,c:C.lav,mw:520}); T('384,400 km',350,835,{f:'AZ',w:700,s:30,c:C.text}); T('7.8% बड़ा · 16% उजला',186,950,{f:'Baloo',w:800,s:58,c:C.lav,mw:700}); });
  var c=pop(t,T0+1.4,.36); X(CX,1140,c.s,0,c.a,function(){ card(150,1060,768,170,{fill:C.sun,shade:C.sunS,step:10}); T('आधार एक ही रखो:',186,1115,{f:'Mukta',w:800,s:34,c:C.ink}); T('हमने औसत चाँद लिया',186,1175,{f:'Baloo',w:800,s:58,c:C.ink,mw:700}); });
  ghost(150,390,768,290,t,T0+.1); ghost(150,730,768,290,t,T0+.8); ghost(150,1060,768,170,t,T0+1.4);
  k.CUR.hot='avg';
  src('दोनों सही हैं: बस आधार अलग है',t,T0+.4);
};
// 15 clouds (clip 17) -----------------------------------------------------------------------------------------------------------
SC[15]=function(t,l){
  var T0=S[14]; var p=pop(t,T0+.2,.34); X(CX,430,p.s,0,p.a,function(){ ctx.save(); ctx.globalAlpha*=.62; ctx.fillStyle=C.night2; rrect(150,340,600,300,26); ctx.fill(); ctx.restore(); T('जनवरी 2018',176,420,{f:'Baloo',w:800,s:100,c:C.cream,sh:1,mw:560}); T('के बाद',176,530,{f:'Baloo',w:800,s:100,c:C.cream,sh:1}); });
  var q=pop(t,T0+.9,.34); X(CX,670,q.s,0,q.a,function(){ chip('सबसे नज़दीक पूर्णिमा',150,620,{s:50,fill:C.ice,shade:C.iceS,pw:28}); });
};
// 16 MG: closest full Moon per year ---------------------------------------------------------------------------------------------
var YR=[[2018,356602],[2019,356843],[2020,357030],[2021,357461],[2022,357418],[2023,357341],[2024,357367],[2025,356978],[2026,356738],[2027,357644],[2028,356721]];
SC[16]=function(t,l){
  var T0=S[15]; eyebrow('// हर साल की सबसे नज़दीक पूर्णिमा',t,T0,350);
  var x0=150, w=744, bw=50, gap=(w-11*bw)/10, yb=1090, hmax=560, lo=356500, hi=357700;
  YR.forEach(function(r,i){ var p=pop(t,T0+.15+i*.1,.34); var h=(1-(r[1]-lo)/(hi-lo))*hmax*.82+60; var x=x0+i*(bw+gap); var col=r[0]===2026?C.ice:(r[0]===2018||r[0]===2028?C.sun:C.night4); var sh=r[0]===2026?C.iceS:(r[0]===2018||r[0]===2028?C.sunS:C.night3);
    X(x+bw/2,yb,1,0,clamp(p.p*4),function(){ var hh=h*eo(clamp((t-(T0+.15+i*.1))/.6)); ctx.fillStyle=sh; rrect(x,yb-hh,bw,hh,10); ctx.fill(); ctx.fillStyle=col; rrect(x,yb-hh,bw,hh-8,10); ctx.fill(); T(String(r[0]).slice(2),x+bw/2,yb+30,{f:'AZ',w:700,s:27,c:r[0]===2026?C.ice:C.mist,a:'center'}); }); });
  X(CX,1190,1,0,u(t,T0+1.4,.3),function(){ T('बार जितना ऊँचा, चाँद उतना नज़दीक',150,1170,{f:'Mukta',w:700,s:30,c:C.mist,mw:768}); T('पैमाना बढ़ा-चढ़ाकर: असली फ़र्क़ 0.3% से कम',150,1215,{f:'Mukta',w:700,s:28,c:C.sun,mw:768}); ctx.fillStyle=C.sun; ctx.fillRect(150,1250,22,22); T('2018 · 2028',182,1262,{f:'AZ',w:700,s:26,c:C.mist}); ctx.fillStyle=C.ice; ctx.fillRect(420,1250,22,22); T('2026',452,1262,{f:'AZ',w:700,s:26,c:C.mist}); });
  var a=pop(t,T0+1.7,.34); X(CX,500,a.s,0,a.a,function(){ T('2026: 356,738 km',150,410,{f:'Baloo',w:800,s:52,c:C.ice}); });
  var b=pop(t,A('g8b')+.6,.34); X(CX,500,b.s,0,b.a,function(){ T('अगली बार: 10 फ़रवरी 2028',150,500,{f:'Baloo',w:800,s:52,c:C.sun,mw:768}); });
  if(t>T0+1.6){ var bx=x0+8*(bw+gap); var hh8=(1-(356738-lo)/(hi-lo))*hmax*.82+60; ctx.save(); ctx.globalAlpha=.45+.4*Math.sin((t-T0)*5); ctx.strokeStyle=C.cream; ctx.lineWidth=5; rrect(bx-6,yb-hh8-6,bw+12,hh8+6,12); ctx.stroke(); ctx.restore(); }
  src('गणना: PyEphem · हर साल की सबसे पास पूर्णिमा',t,T0+.4);
};
// 17 thali (clip 15): when to look -----------------------------------------------------------------------------------------------
SC[17]=function(t,l){
  var T0=S[16]; var p=pop(t,T0+.15,.34); X(CX,420,p.s,0,p.a,function(){ T('देखिए',150,370,{f:'Baloo',w:800,s:76,c:C.text,sh:1}); chip('23 या 24 की शाम',150,420,{s:64,fill:C.sun,shade:C.sunS,pw:30}); });
  var q=pop(t,T0+.8,.3); X(CX,600,q.s,0,q.a,function(){ card(150,575,520,70,{fill:C.night2,r:22,step:0}); T('चाँद उगते ही, पूरब की ओर',176,612,{f:'Mukta',w:700,s:32,c:C.text,mw:480}); });
};
// 18 MG: comment card ------------------------------------------------------------------------------------------------------------
SC[18]=function(t,l){
  var T0=S[17]; eyebrow('// आपकी बारी',t,T0,350);
  T('किस दिन देखेंगे?',CX,450,{f:'Baloo',w:800,s:84,c:C.text,a:'center',mw:768});
  [['23 दिसंबर',C.ice,C.iceS,0],['24 दिसंबर',C.sun,C.sunS,1]].forEach(function(b){ var p=pop(t,T0+.5+b[3]*.5,.3), pulse=1+.025*Math.sin((t-T0)*7+b[3]*3); X(b[3]?734:346,620,p.s*pulse,0,p.a,function(){ card(b[3]?560:170,520,348,200,{fill:b[1],shade:b[2],step:12}); moon(b[3]?734:346,620,52,{rings:0,base:C.cream,shade:C.creamS}); T(b[0],b[3]?734:346,694,{f:'Baloo',w:800,s:44,c:C.ink,a:'center',mw:300}); }); });
  var bubs=[['23',T0+1.5,'left'],['24',T0+2.0,'right'],['दोनों दिन!',T0+2.5,'left']];
  bubs.forEach(function(b,i){ ghost(b[2]==='left'?172:498,770+i*118,380,92,t,b[1]); var p=pop(t,b[1],.3),y=815+i*118; X(CX,y,p.s,0,p.a,function(){ var x=b[2]==='left'?172:498; card(x,y-45,380,92,{fill:C.cream,shade:C.creamS,r:30,step:8}); T(b[0],x+36,y-2,{f:'Mukta',w:800,s:40,c:C.ink,mw:300}); }); });
  var q=pop(t,T0+3.0,.3); X(CX,1190,q.s,0,q.a,function(){ chip('कमेंट में बताइए',150,1130,{s:50,fill:C.sun,shade:C.sunS,pw:30}); });
};
// 19 friends (clip 20) ---------------------------------------------------------------------------------------------------------------
SC[19]=function(t,l){
  var T0=S[18]; var p=pop(t,T0+.1,.3); X(150,400,p.s,0,p.a,function(){ chip('भेजिए उसे',150,350,{s:70,fill:C.sun,shade:C.sunS,pw:34}); });
  var f=u(t,T0+.5,1.4); var x=lerp(190,660,eio(f)), y=lerp(800,740,eio(f))-60*Math.sin(Math.PI*f); X(x,y,1,-18+40*f,clamp(f*6)*(1-clamp((f-.9)*10)),function(){ ctx.save(); ctx.translate(x,y); ctx.fillStyle=C.sun; ctx.beginPath(); ctx.moveTo(-60,-28); ctx.lineTo(70,0); ctx.lineTo(-60,28); ctx.lineTo(-38,0); ctx.closePath(); ctx.fill(); ctx.restore(); });
  var q=pop(t,T0+.9,.3); X(CX,1220,q.s,0,q.a,function(){ card(150,1150,768,150,{fill:C.cream,shade:C.creamS}); T('जिसे चाँद देखना',186,1195,{f:'Mukta',w:800,s:34,c:C.ink,mw:700}); T('पसंद है',186,1262,{f:'Baloo',w:800,s:60,c:C.emberS,mw:700}); });
};
// 20 loop echo (clip 22) ---------------------------------------------------------------------------------------------------------------
SC[20]=function(t,l){
  var T0=S[19]; stamp('7.8% बड़ा',CX,430,t,T0+.1,-4,C.ice,110); stamp('16% उजाला',CX,640,t,T0+.45,3,C.sun,110);
  var q=pop(t,T0+.8,.3); X(CX,780,q.s,0,q.a,function(){ T('औसत चाँद की तुलना में',CX,780,{f:'Mukta',w:800,s:38,c:C.text,a:'center',sh:1}); });
};
// 21 end card ----------------------------------------------------------------------------------------------------------------------------
var PIMG=new Image(); PIMG.src=window.PROFILE; window.__pimg=PIMG;
SC[21]=function(t,l){
  var T0=S[20]; var g=ctx.createRadialGradient(CX,520,40,CX,520,700); g.addColorStop(0,'rgba(180,240,0,.16)'); g.addColorStop(1,'rgba(180,240,0,0)'); ctx.fillStyle=g; ctx.fillRect(0,0,1080,1920);
  var p=pop(t,T0+.05,.35), R=165, cy=520; var pulse=(t*.9)%1;
  X(CX,cy,p.s,0,p.a,function(){ ctx.save(); ctx.beginPath(); ctx.arc(CX,cy,R,0,7); ctx.clip(); ctx.drawImage(PIMG,CX-R,cy-R,R*2,R*2); ctx.restore(); ctx.beginPath(); ctx.arc(CX,cy,R+10,0,7); ctx.lineWidth=14; ctx.strokeStyle=C.lime; ctx.stroke(); });
  ctx.save(); ctx.globalAlpha=(1-pulse)*.7; ctx.beginPath(); ctx.arc(CX,cy,R+14+pulse*90,0,7); ctx.lineWidth=6; ctx.strokeStyle=C.lime; ctx.stroke(); ctx.restore();
  var s='nerdlogic.co', n=Math.floor(clamp((t-(T0+.3))/.8)*s.length); var cur=((t*2)%1<.5)?'▌':'';
  X(CX,820,1,0,clamp(u(t,T0+.25,.2)),function(){ T(s.slice(0,n)+(n<s.length||t<59.5?cur:''),CX,820,{f:'Baloo',w:800,s:130,c:C.text,a:'center',mw:700}); });
  var wl=SEN['g9d'].toks, tl=[A('g9d'), A('g9d')+(SEN['g9d'].b-A('g9d'))*.22, A('g9d')+(SEN['g9d'].b-A('g9d'))*.42];
  var lab=[['LIKE',T0+.5],['SHARE',T0+.85],['SUBSCRIBE',T0+1.2]];
  lab.forEach(function(b,i){var p2=pop(t,b[1],.3),pl=1+.04*Math.sin((t-b[1])*8+i*1.7); var x=[150,392,634][i],w=[236,236,284][i]; X(x+w/2,990,p2.s*pl,0,p2.a,function(){ ctx.save(); rrect(x,930,w-6,120,18); ctx.fillStyle=C.lime; ctx.fill(); ctx.restore(); T(b[0],x+(w-6)/2,990,{f:'Baloo',w:800,s:52,c:C.ink,a:'center',mw:w-40});});});
  var r=pop(t,T0+1.2,.34); X(CX,1190,r.s,0,r.a,function(){ card(150,1100,768,200,{fill:C.night2,edge:C.ice}); T('याद रखिए: 356,740 km',186,1150,{f:'Baloo',w:800,s:46,c:C.ice,mw:700,ov:1}); T('औसत से +7.8% बड़ा · +16% उजाला',186,1205,{f:'Mukta',w:800,s:34,c:C.text,mw:700,ov:1}); T('देखिए: 23 या 24 की शाम',186,1254,{f:'Mukta',w:700,s:30,c:C.sun,mw:700,ov:1}); });
  ghost(150,1100,768,200,t,T0+1.2);
};
k.S=S; k.NS=NS; k.SC=SC; k.CLIPS=CLIPS;
})();
