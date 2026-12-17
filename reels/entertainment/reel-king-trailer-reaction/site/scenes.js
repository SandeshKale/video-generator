(function(){
var k=K,ctx=k.ctx,C=k.C,T=k.T,u=k.u,clamp=k.clamp,CX=k.CX,X=k.X,pop=k.pop,card=k.card,chip=k.chip,eo=k.eo,eio=k.eio,ob=k.ob,lerp=k.lerp,rrect=k.rrect;
var SEN={}; TL.sentences.forEach(function(s){SEN[s.id]=s;});
function A(id){return SEN[id].a} function TKN(id,i){return SEN[id].toks[i][1]}
// Shots (voice-aligned, cut 0.1 s before the word). 1-15 are footage (12 Grok clips + second windows), 16 = end card.
var S=[0,A('g1b')-.1,A('g2a')-.1,A('g2b')-.1,A('g3a')-.1,TKN('g3a',8)-.1,A('g4a')-.1,TKN('g4a',14)-.1,A('g5a')-.1,A('g6a')-.1,A('g7a')-.1,A('g8a')-.1,A('g8b')-.1,A('g9a')-.1,A('g10a')-.1,A('g11a')-.1,60];
var NS=16;
var CLIPS={};for(var q=1;q<=15;q++)CLIPS[q]=1;
// ---- ledger: facts appear on their spoken word and stack (newest at the bottom) ----
var LED=[
 {t:TKN('g2a',1),tag:'ट्रेलर',tc:C.ember,txt:'15 दिसंबर 2026'},
 {t:TKN('g2a',7),tag:'रिलीज़',tc:C.ember,txt:'24 दिसंबर 2026'},
 {t:TKN('g2b',2),tag:'निर्देशक',tc:C.ember,txt:'सिद्धार्थ आनंद'},
 {t:TKN('g3a',5),tag:'रिपोर्टेड',tc:C.rose,txt:'शाहरुख़: असैसिन'},
 {t:TKN('g3a',11),tag:'रिपोर्टेड',tc:C.rose,txt:'सुहाना: शागिर्द'},
 {t:TKN('g4a',18),tag:'रिपोर्टेड',tc:C.rose,txt:'जॉनर: एक्शन थ्रिलर'},
 {t:TKN('g5a',4),tag:'रिपोर्टेड',tc:C.rose,txt:'अभिषेक: विलेन'},
 {t:TKN('g7a',1),tag:'म्यूज़िक',tc:C.smoke,txt:'सचिन-जिगर'},
 {t:TKN('g7b',2),tag:'प्लान्ड',tc:C.smoke,txt:'हिंदी · तमिल · तेलुगु'}
];
function ledger(t,n){
  if(n<3||n>11) return; var vis=LED.filter(function(r){return t>=r.t}); if(!vis.length) return; var show=vis.slice(-3), RH=72, ph=RH*show.length+66, y0=1275-ph;
  var a=clamp(u(t,show[show.length-1].t,.25)); var pa=clamp(n===3?u(t,LED[0].t,.2):1);
  X(CX,y0,1,0,pa,function(){
    ctx.save(); ctx.fillStyle='rgba(13,10,11,.78)'; rrect(150,y0,768,ph,20); ctx.fill(); ctx.lineWidth=3; ctx.strokeStyle='rgba(244,236,220,.28)'; rrect(150,y0,768,ph,20); ctx.stroke(); ctx.restore();
    k.REC&&0;
    T('केस फ़ाइल · अब तक',180,y0+30,{f:'Mukta',w:800,s:24,c:C.smoke,ls:2,mw:420});
    var dot=(1+.3*Math.sin(t*6)); ctx.fillStyle=C.rose; ctx.beginPath(); ctx.arc(890-8,y0+30,7*dot,0,7); ctx.fill();
    show.forEach(function(r,i){
      var last=i===show.length-1, p=last?pop(t,r.t,.3):{s:1,a:1}; var yy=y0+66+i*RH+RH/2-6;
      X(CX,yy,last?p.s:1,0,last?p.a:.78,function(){
        var tw=k.measure(r.tag,'Mukta',800,28)+34; ctx.fillStyle=r.tc; rrect(176,yy-26,tw,52,10); ctx.fill(); T(r.tag,176+17,yy-1,{f:'Mukta',w:800,s:28,c:r.tc===C.smoke?C.ink:C.bone});
        T(r.txt,176+tw+24,yy-1,{f:'Mukta',w:800,s:38,c:C.bone,mw:700-tw});
      });
    });
  });
  k.rec&&0;
}
k.ledger=ledger;
function src(txt,t,t0){var a=clamp(u(t,t0,.3));X(150,1512,1,0,a*.95,function(){T(txt,150,1512,{f:'Mukta',w:700,s:28,c:'rgba(244,236,220,.82)',mw:768,sh:1});});}
function sweep(x,y,w,h,t,per,al,col,r){var p=(t/per)%1.6-.3, cx=x+(w+h)*p-h*.5; ctx.save(); ctx.beginPath(); rrect(x,y,w,h,r||20); ctx.clip(); ctx.globalAlpha*=al; ctx.fillStyle=col||'#fff'; ctx.beginPath(); ctx.moveTo(cx,y); ctx.lineTo(cx+h*.5,y); ctx.lineTo(cx+h*.5-h*.5,y+h); ctx.lineTo(cx-h*.5,y+h); ctx.closePath(); ctx.fill(); ctx.restore();}
function stamp(txt,cx,cy,t,t0,rot,col,sz){
  var p=ob(u(t,t0,.22)); if(p<=0) return; var shake=(1-u(t,t0,.4))*6*Math.sin(t*80);
  X(cx+shake,cy,Math.min(p,1.5),rot,clamp(u(t,t0,.08)),function(){ var w=k.measure(txt,'Bebas',400,sz||96)+60,h=(sz||96)*1.15; ctx.save(); ctx.translate(cx-w/2,cy-h/2); ctx.lineWidth=8; ctx.strokeStyle=col; ctx.fillStyle='rgba(13,10,11,.72)'; rrect(0,0,w,h,12); ctx.fill(); ctx.stroke(); ctx.restore(); T(txt,cx,cy+2,{f:'Bebas',w:400,s:sz||96,c:col,a:'center',ls:3}); });
}
function ticket(x,y,w,h,top,big,t,t0,col){
  var p=pop(t,t0,.34); if(p.p<=0) return;
  X(x+w/2,y+h/2,p.s,-2*(1-clamp(p.p)),p.a,function(){
    ctx.save(); ctx.fillStyle='rgba(13,10,11,.82)'; rrect(x,y,w,h,18); ctx.fill(); ctx.lineWidth=5; ctx.strokeStyle=col; rrect(x,y,w,h,18); ctx.stroke();
    ctx.fillStyle='rgba(13,10,11,1)'; ctx.beginPath(); ctx.arc(x,y+h/2,16,0,7); ctx.arc(x+w,y+h/2,16,0,7); ctx.fill(); ctx.setLineDash([8,8]); ctx.strokeStyle='rgba(244,236,220,.3)'; ctx.lineWidth=3; ctx.beginPath(); ctx.moveTo(x+24,y+h*.34); ctx.lineTo(x+w-24,y+h*.34); ctx.stroke(); ctx.restore();
    T(top,x+w/2,y+h*.18,{f:'Mukta',w:800,s:30,c:col,a:'center',ls:3,mw:w-50}); T(big,x+w/2,y+h*.66,{f:'Bebas',w:400,s:116,c:C.bone,a:'center',mw:w-40,ls:2});
  });
  if(t>t0+.7) { ctx.save(); ctx.beginPath(); rrect(x,y,w,h,18); ctx.clip(); var sp=((t-t0)/2.4)%1.5; var sx=x-120+sp*(w+240); ctx.globalAlpha=.22; ctx.fillStyle='#fff'; ctx.beginPath(); ctx.moveTo(sx,y); ctx.lineTo(sx+70,y); ctx.lineTo(sx+10,y+h); ctx.lineTo(sx-60,y+h); ctx.closePath(); ctx.fill(); ctx.restore(); }
}
var SC={};
// 1 hook: frame 0 already composed (clip 01) -----------------------------------------------------------------------------------------------
SC[1]=function(t,l){
  k.head([[{t:'किंग',k:1},{t:'आ गया!'}]],t,-.5,{y:420,s:128});
  X(CX,640,1,0,clamp(u(t,0,.1)+.9),function(){ T('ट्रेलर रिएक्शन · 24 दिसंबर',150,640,{f:'Mukta',w:800,s:44,c:C.bone,sh:1,mw:768}); });
  var p=pop(t,.5,.3); X(CX,760,p.s,0,p.a,function(){ chip('नो फ़ैन-फ़ुटेज · सिर्फ़ ऑफ़िशियल ट्रेलर',150,730,{s:32,fill:C.ember,shade:C.emberS,c:C.ink,pw:24}); });
};
// 2 names -------------------------------------------------------------------------------------------------------------------------------
SC[2]=function(t,l){
  var T0=S[1]; k.head([[{t:'एक ही'}],[{t:'फ़्रेम में',k:1}]],t,T0+.05,{y:380,s:112});
  var N=[['शाहरुख़ ख़ान',TKN('g1b',0)],['सुहाना ख़ान',TKN('g1b',2)],['अभिषेक बच्चन',TKN('g1b',4)]];
  N.forEach(function(n,i){ var p=pop(t,n[1]-.05,.3); X(CX,760+i*98,p.s,0,p.a,function(){ chip(n[0],150,720+i*98,{s:48,fill:i===0?C.rose:(i===1?C.bone:C.ember),shade:i===0?C.roseS:(i===1?C.boneS:C.emberS),c:i===1?C.ink:(i===2?C.ink:C.bone),pw:30}); }); });
};
// 3 dates -------------------------------------------------------------------------------------------------------------------------------
SC[3]=function(t,l){
  var T0=S[2]; k.head([[{t:'सिनेमाघरों में'}],[{t:'24 दिसंबर',k:1}]],t,T0+.05,{y:380,s:104});
  ticket(150,640,360,230,'ट्रेलर आया','15 DEC',t,TKN('g2a',1)-.05,C.ember);
  ticket(558,640,360,230,'सिनेमाघरों में','24 DEC',t,TKN('g2a',7)-.05,C.rose);
  src('स्रोत: ऑफ़िशियल ट्रेलर टाइटल · प्रेस रिपोर्ट्स (टियर B)',t,T0+.6);
};
// 4 director ----------------------------------------------------------------------------------------------------------------------------
SC[4]=function(t,l){
  var T0=S[3]; k.head([[{t:'निर्देशक'}],[{t:'सिद्धार्थ आनंद',k:1}]],t,T0+.05,{y:400,s:104});
  var p=pop(t,TKN('g2b',2),.3); X(CX,700,p.s,0,p.a,function(){ chip('रेड चिलीज़ एंटरटेनमेंट · प्रोडक्शन',150,670,{s:32,fill:C.ember,shade:C.emberS,c:C.ink}); });
  src('स्रोत: Wikipedia (प्रेस रिपोर्ट्स का सार) · टियर B',t,T0+.6);
};
// 5 assassin ------------------------------------------------------------------------------------------------------------------------------
SC[5]=function(t,l){
  var T0=S[4]; k.head([[{t:'शाहरुख़ ='}],[{t:'असैसिन',k:1}]],t,T0+.05,{y:400,s:116});
  stamp('रिपोर्टेड',CX-90,700,t,A('g3a')+.2,-4,C.rose,92);
  src('रिपोर्ट के मुताबिक़ · बाकी दुनिया की रिपोर्ट्स, फ़िल्म ने पुष्टि नहीं की',t,T0+.6);
};
// 6 protege -------------------------------------------------------------------------------------------------------------------------------
SC[6]=function(t,l){
  var T0=S[5]; k.head([[{t:'सुहाना ='}],[{t:'शागिर्द',k:1}]],t,T0+.05,{y:400,s:116});
  var p=pop(t,TKN('g3a',9),.3); X(CX,700,p.s,0,p.a,function(){ chip('रिपोर्टेड · शाहरुख़ की शागिर्द',150,670,{s:36,fill:C.rose,shade:C.roseS,c:C.bone}); });
  src('रिपोर्ट के मुताबिक़ · Wikipedia / प्रेस · टियर B',t,T0+.6);
};
// 7 first pairing -------------------------------------------------------------------------------------------------------------------------
SC[7]=function(t,l){
  var T0=S[6]; k.head([[{t:'पहली बार'}],[{t:'साथ-साथ',k:1}]],t,T0+.05,{y:400,s:116});
  var p=pop(t,TKN('g4a',5),.3); X(CX,690,p.s,0,p.a,function(){ chip('शाहरुख़ + सुहाना',150,660,{s:40,fill:C.bone,shade:C.boneS,c:C.ink,pw:28}); });
  var p2=pop(t,TKN('g4a',10),.3); X(CX,770,p2.s,0,p2.a,function(){ chip('पर्दे पर पहली बार',150,740,{s:36,fill:C.ember,shade:C.emberS,c:C.ink,pw:28}); });
};
// 8 genre ---------------------------------------------------------------------------------------------------------------------------------
SC[8]=function(t,l){
  var T0=S[7]; k.head([[{t:'एक्शन'}],[{t:'थ्रिलर',k:1}]],t,T0+.05,{y:400,s:124});
  var p=pop(t,TKN('g4a',17),.3); X(CX,700,p.s,0,p.a,function(){ chip('रिपोर्टेड जॉनर',150,670,{s:36,fill:C.rose,shade:C.roseS,c:C.bone}); });
};
// 9 villain -------------------------------------------------------------------------------------------------------------------------------
SC[9]=function(t,l){
  var T0=S[8]; k.head([[{t:'अभिषेक ='}],[{t:'विलेन',k:1}]],t,T0+.05,{y:400,s:116});
  stamp('रिपोर्टेड',CX-90,700,t,TKN('g5a',4),-4,C.rose,92);
  src('रिपोर्ट के मुताबिक़ · Wikipedia / प्रेस · टियर B',t,T0+.6);
};
// 10 cast ---------------------------------------------------------------------------------------------------------------------------------
SC[10]=function(t,l){
  var T0=S[9]; k.head([[{t:'स्टार'}],[{t:'कास्ट',k:1}]],t,T0+.05,{y:400,s:120});
  var N=[['दीपिका पादुकोण',TKN('g6a',2),C.bone,C.ink,C.boneS],['रानी मुखर्जी',TKN('g6a',4),C.ember,C.ink,C.emberS],['अनिल कपूर',TKN('g6a',7),C.rose,C.bone,C.roseS]];
  N.forEach(function(n,i){ var p=pop(t,n[1]-.05,.3); X(CX,700+i*92,p.s,0,p.a,function(){ chip(n[0],150,665+i*92,{s:44,fill:n[2],shade:n[4],c:n[3],pw:28}); }); });
  src('स्रोत: Wikipedia कास्ट-लिस्ट · टियर B (रोल की पुष्टि नहीं)',t,T0+.6);
};
// 11 music + languages ------------------------------------------------------------------------------------------------------------------------
SC[11]=function(t,l){
  var T0=S[10]; k.head([[{t:'म्यूज़िक'}],[{t:'सचिन-जिगर',k:1}]],t,T0+.05,{y:400,s:108});
  var L=[['हिंदी',TKN('g7b',1),C.bone,C.ink,C.boneS],['तमिल',TKN('g7b',2),C.ember,C.ink,C.emberS],['तेलुगु',TKN('g7b',4),C.rose,C.bone,C.roseS]];
  L.forEach(function(n,i){ var p=pop(t,n[1]-.05,.3); X(CX,690,p.s,0,p.a,function(){ chip(n[0],150+i*250,660,{s:44,fill:n[2],shade:n[4],c:n[3],pw:28}); }); });
  src('स्रोत: Wikipedia · भाषाएँ "प्लान्ड" (रिलीज़ पर निर्भर)',t,T0+.6);
};
// 12 reactions split --------------------------------------------------------------------------------------------------------------------------
SC[12]=function(t,l){
  var T0=S[11]; k.head([[{t:'रिएक्शन'}],[{t:'मिले-जुले',k:1}]],t,T0+.05,{y:400,s:116});
  var p=pop(t,T0+.5,.35); var sh=Math.sin((t-T0)*2.6), mid=CX+sh*140;
  X(CX,820,p.s,0,p.a,function(){ ctx.fillStyle='rgba(13,10,11,.78)'; rrect(150,730,768,230,22); ctx.fill();
    ctx.fillStyle=C.rose; rrect(180,790,mid-180,44,14); ctx.fill(); ctx.fillStyle=C.ember; rrect(mid,790,888-mid,44,14); ctx.fill();
    ctx.fillStyle=C.bone; ctx.beginPath(); ctx.arc(mid,812,26,0,7); ctx.fill();
    T('पसंद आया',180,870,{f:'Mukta',w:800,s:34,c:C.rose,mw:300}); T('नहीं जमा',888,870,{f:'Mukta',w:800,s:34,c:C.ember,a:'right',mw:300});
    T('ILLUSTRATIVE · कोई पोल नहीं',CX,925,{f:'Mukta',w:700,s:24,c:C.smoke,a:'center',ls:2,mw:700}); });
  src('स्रोत: सोशल-मीडिया रिपोर्ट्स, 17 दिसंबर · टियर B',t,T0+.6);
};
// 13 two takes --------------------------------------------------------------------------------------------------------------------------------
SC[13]=function(t,l){
  var T0=S[12]; k.head([[{t:'किसी को'}],[{t:'सुहाना छा गईं',k:1}]],t,T0+.05,{y:380,s:96});
  var p=pop(t,TKN('g8b',8)-.05,.3); X(CX,780,p.s,0,p.a,function(){ chip('किसी को: ट्रेलर थोड़ा भरा-भरा',150,740,{s:38,fill:C.bone,shade:C.boneS,c:C.ink,pw:28}); });
  src('स्रोत: सोशल-मीडिया रिपोर्ट्स (India.com आदि) · टियर B',t,T0+.6);
};
// 14 AI disclosure ----------------------------------------------------------------------------------------------------------------------------
SC[14]=function(t,l){
  var T0=S[13]; k.head([[{t:'ये फ़िल्म के'}],[{t:'असली सीन नहीं',k:1}]],t,T0+.05,{y:380,s:100});
  stamp('AI VIDEO ≠ FILM',CX,760,t,TKN('g9a',7),-3,C.ember,100);
};
// 15 vote -----------------------------------------------------------------------------------------------------------------------------------
SC[15]=function(t,l){
  var T0=S[14]; k.head([[{t:'ट्रेलर:'}],[{t:'हिट',k:1},{t:'या मिस?'}]],t,T0+.05,{y:380,s:112});
  var bt=[[TKN('g10a',6),'HIT',C.rose,C.roseS,C.bone],[TKN('g10a',8),'MISS',C.ember,C.emberS,C.ink]];
  bt.forEach(function(b,i){ var p=pop(t,b[0]-.05,.3), pl=1+.04*Math.sin((t-b[0])*7+i); var x=150+i*392; X(x+188,830,p.s*pl,0,p.a,function(){ ctx.save(); rrect(x,740,376,180,26); ctx.fillStyle=b[3]; ctx.fill(); rrect(x,740,376,170,26); ctx.fillStyle=b[2]; ctx.fill(); ctx.restore(); T(b[1],x+188,826,{f:'Bebas',w:400,s:130,c:b[4],a:'center',ls:3}); rec0(x,740,x+376,920); }); });
  var c=pop(t,A('g10b'),.3); X(CX,1010,c.s,0,c.a,function(){ chip('कमेंट में लिखिए: HIT या MISS',150,975,{s:38,fill:C.bone,shade:C.boneS,c:C.ink,pw:28}); var by=Math.sin(t*6)*8; k.arrow(CX,1100+by-40,CX,1100+by+30,C.bone,10,34); });
};
function rec0(){}
// 16 end card -----------------------------------------------------------------------------------------------------------------------------------
var PIMG=new Image(); PIMG.src=window.PROFILE; window.__pimg=PIMG;
SC[16]=function(t,l){
  var T0=S[15]; var p=pop(t,T0+.05,.35), R=165, cy=470; var pulse=(t*.9)%1;
  X(CX,cy,p.s,0,p.a,function(){ ctx.beginPath(); ctx.arc(CX,cy,R+26,0,7); ctx.fillStyle=C.ink; ctx.fill(); ctx.save(); ctx.beginPath(); ctx.arc(CX,cy,R,0,7); ctx.clip(); ctx.drawImage(PIMG,CX-R,cy-R,R*2,R*2); ctx.restore(); ctx.beginPath(); ctx.arc(CX,cy,R+10,0,7); ctx.lineWidth=14; ctx.strokeStyle=C.lime; ctx.stroke(); });
  ctx.save(); ctx.globalAlpha=(1-pulse)*.7; ctx.beginPath(); ctx.arc(CX,cy,R+30+pulse*90,0,7); ctx.lineWidth=6; ctx.strokeStyle=C.lime; ctx.stroke(); ctx.restore();
  var s='nerdlogic.co', n=Math.floor(clamp((t-(T0+.3))/.8)*s.length); var cur=((t*2)%1<.5)?'▌':'';
  X(CX,740,1,0,clamp(u(t,T0+.25,.2)),function(){ ctx.fillStyle='rgba(180,240,0,.1)'; rrect(150,680,768,120,26); ctx.fill(); ctx.lineWidth=4; ctx.strokeStyle=C.lime; rrect(150,680,768,120,26); ctx.stroke(); T(s.slice(0,n)+(n<s.length||t<59.5?cur:''),CX,742,{f:'Bebas',w:400,s:104,c:C.lime,a:'center',mw:700,ls:3}); });
  [['LIKE',T0+.5],['SHARE',T0+.85],['SUBSCRIBE',T0+1.2]].forEach(function(b,i){var p2=pop(t,b[1],.3),pl=1+.04*Math.sin((t-b[1])*8+i*1.7); var x=[150,392,634][i],w=[236,236,284][i]; X(x+w/2,890,p2.s*pl,0,p2.a,function(){ ctx.save(); rrect(x,830,w-6,120,18); ctx.fillStyle=C.lime; ctx.fill(); ctx.restore(); T(b[0],x+(w-6)/2,890,{f:'Bebas',w:400,s:66,c:C.ink,a:'center',mw:w-40,ls:2});});});
  var r=pop(t,T0+1.5,.34); X(CX,1130,r.s,0,r.a,function(){ card(150,1010,768,250,{fill:C.ink2,shade:C.ink,edge:C.rose}); T('आपका वोट',186,1056,{f:'Mukta',w:800,s:34,c:C.rose}); T('ट्रेलर: HIT या MISS?',186,1118,{f:'Rozha',w:400,s:60,c:C.bone,mw:700,ov:1}); T('24 दिसंबर · सिर्फ़ ऑफ़िशियल ट्रेलर पर आधारित',186,1186,{f:'Mukta',w:800,s:32,c:C.smoke,mw:700,ov:1}); });
};
k.S=S; k.NS=NS; k.SC=SC; k.CLIPS=CLIPS;
})();
