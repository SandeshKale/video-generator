/* scenes for reel-perihelion — every function is a pure function of t */
Promise.all([document.fonts.load('800 40px Eczar','सूरज'),document.fonts.load('800 40px Eczar','A1'),document.fonts.load('700 30px Hind','सूरज'),document.fonts.load('700 30px Hind','A1'),document.fonts.load('700 24px SMono','A1')]).then(function(){
var C={ink:'#13243a',cream:'#f6edd6',amber:'#f28c0f',amberL:'#ffb03a',teal:'#0e8a8a',frost:'#2f86c0',frostL:'#5aa9d6',coral:'#e4572e',paper:'#f2e7cc',off:'#fbf3dc'};
var EV=[];window.EV=EV;
function ev(t,k,v){EV.push({t:+t.toFixed(3),k:k,v:v==null?1:v})}
var AI='AI क्लिप · सांकेतिक';
function fmt(n,d){return n.toFixed(d||0)}
function rollEv(a,d,n){for(var i=0;i<n;i++)ev(a+d*i/n,'tick',.6)}
/* ---- scene boundaries from the voice timing ---- */
var LEAD=.14;
function G(id){return GI[id]}
var BND=[
 ['hook',0],
 ['cold',G('g2').w0-LEAD],   /* thermometer card dropped: the hook clip now holds until the Earth scene (no cut before 3 s) */
 ['earth',G('g2').w0-LEAD],
 ['sun',Wc('g2','दूरी')-LEAD],
 ['orbit',G('g3').w0-LEAD],
 ['fog',Wc('g3','पंद्रह')-LEAD],
 ['sub',G('g4').w0-LEAD],
 ['res',Wc('g4','पचास')-LEAD],
 ['globe',G('g5').w0-LEAD],
 ['laps',Wc('g5','सौ')-LEAD],
 ['bars',G('g6').w0-LEAD],
 ['sec',Wc('g6','सत्रह')-LEAD],
 ['nodist',G('g7').w0-LEAD],
 ['tilt',Wc('g7','असली',2)-LEAD],
 ['frost',G('g8').w0-LEAD],
 ['lowsun',Wc('g8','सूरज')-LEAD],
 ['rays',Wc('g8','किरणें')-LEAD],
 ['iss',G('g9').w0-LEAD],
 ['bondi',Wc('g9','जैसे')-LEAD],
 ['split',Wc('g9','एक')-LEAD],
 ['july',G('g9b').w0-LEAD],
 ['hot',Wc('g9b','फिर')-LEAD],
 ['scale',G('g9c').w0-LEAD],
 ['ask',G('g10').w0-LEAD],
 ['tea',Wc('g10','कमेंट')-LEAD],
 ['end',G('g11').w0-LEAD]
];
var TRK={cold:'dive',earth:'dive',sun:'iris',orbit:'whip',fog:'dive',sub:'streak',res:'iris',globe:'whip',laps:'dive',bars:'streak',sec:'iris',nodist:'whip',tilt:'dive',frost:'whip',lowsun:'iris',rays:'dive',iss:'whip',bondi:'iris',split:'dive',july:'whip',hot:'dive',scale:'iris',ask:'streak',tea:'whip',end:'dive'};
window.BND=BND;window.TRK=TRK;
function A(id){for(var i=0;i<BND.length;i++)if(BND[i][0]===id)return BND[i][1]}
function B(id){for(var i=0;i<BND.length;i++)if(BND[i][0]===id)return i+1<BND.length?BND[i+1][1]:DUR}
function clipScene(id,clip,c0,cmax,kb,kbo){var o=addScene({id:id,clip:clip,c0:c0,cmax:cmax,kb:kb||[1.0,1.08],kbo:kbo||'50% 55%'});o.cv=mkClip(o.w);return o}
function topShade(w,a){return shadeEl(w,'background:linear-gradient(180deg,rgba(19,36,58,'+(a||.72)+') 0%,rgba(19,36,58,.28) 34%,rgba(19,36,58,0) 56%,rgba(19,36,58,.22) 100%)')}
function aiTag(w,top,txt){return tagEl(w,txt||AI,150,top||770)}
function bigNum(par,css,txt,fs,col){return E(par,'ez nw',css+';font-size:'+fs+'px;color:'+col+';line-height:1',txt)}
function lineSvg(par,x,y,w,h){var s=S(par,'svg',{width:w,height:h,viewBox:'0 0 '+w+' '+h});s.style.cssText='position:absolute;left:'+x+'px;top:'+y+'px;overflow:visible';return s}
/* ===== 1. HOOK — shot 01 ===== */
(function(){var o=clipScene('hook','s01',.8,3.3,[1.2,1.27],'62% 0%');var w=o.w;topShade(w,.8);
  var eb=eyebrow(w,'// पेरीहीलियन · 3 जनवरी 2027',238,C.amber);
  var h=head(w,['सूरज के सबसे पास —','फिर भी ठंड?'],312,104,C.off,'left',150,768,true);
  var tg=aiTag(w,770);var st=stampEl(w,'3 जनवरी · सुबह 8:03 (IST)',C.amber,150,830,36);
  o.upd=function(t,L){setO(eb,1);st.style.display='block';h.style.transform='translateY('+(-10*u(L,0,3)).toFixed(1)+'px)'}})();
/* ===== 2. COLD — thermometer, falling snow ===== */
(function(){var o=addScene({id:'cold'});var w=o.w;var eb=eyebrow(w,'// सवाल · ठंड क्यों?',238,C.frostL);
  var cd=cardEl(w,150,330,768,820);var sv=lineSvg(cd,0,0,768,820);
  S(sv,'rect',{x:70,y:70,width:70,height:560,rx:35,fill:'#fff9e8',stroke:C.ink,'stroke-width':4});
  S(sv,'circle',{cx:105,cy:672,r:62,fill:'#fff9e8',stroke:C.ink,'stroke-width':4});
  var mer=S(sv,'rect',{x:92,y:240,width:26,height:400,rx:13,fill:C.frost});S(sv,'circle',{cx:105,cy:672,r:46,fill:C.frost});
  for(var i=0;i<=6;i++){S(sv,'line',{x1:146,y1:110+i*86,x2:i%2?170:190,y2:110+i*86,stroke:C.ink,'stroke-width':3})}
  var t1=E(cd,'ez nw','left:270px;top:150px;font-size:210px;color:'+C.frost,'ठंड');var t2=E(cd,'ez nw','left:270px;top:392px;font-size:150px;color:'+C.amber,'क्यों?');
  var flk=[];for(var i=0;i<18;i++){var f=E(cd,'a nw','left:'+(250+hash(i)*470)+'px;top:0px;font-size:'+(26+hash(i+50)*24)+'px;color:'+C.frostL,'✻');flk.push(f)}
  var st=stampEl(w,'सूरज सबसे पास है…',C.coral,150,1180,36,-2);
  o.upd=function(t,L){setO(eb,1);var x=eo(u(L,0,1.2));mer.setAttribute('y',mix(240,430,x));mer.setAttribute('height',mix(400,210,x));
   flk.forEach(function(f,i){var sp=.35+hash(i+9)*.4,ph=(L*sp+hash(i+3))%1;f.style.top=(ph*800)+'px';f.style.opacity=.35+.5*Math.sin(ph*Math.PI)});
   pop(t1,L,.05);pop(t2,L,.35);pop(st,L,.8)}})();
/* ===== 3. EARTH — shot 02 ===== */
(function(){var o=clipScene('earth','s02',1.0,5.9,[1.0,1.09],'50% 60%');var w=o.w;topShade(w,.78);
  var eb=eyebrow(w,'// पेरीहीलियन = सूरज के सबसे पास',238,C.amber);
  var h=head(w,['3 जनवरी','सुबह 8:03 (IST)'],318,128,C.off,'left',150,768,true);
  var tg=aiTag(w,760,'AI क्लिप · सांकेतिक · हिस्सा समय से अलग');
  o.upd=function(t,L){setO(eb,1);rise(h,L,0,.4,20)}})();
/* ===== 4. SUN — shot 03, count to 14.71 ===== */
(function(){var o=clipScene('sun','s03',2.0,5.9,[1.0,1.1],'50% 50%');var w=o.w;topShade(w,.66);
  var eb=eyebrow(w,'// 3 जनवरी · सबसे कम दूरी',238,C.amber);
  var cd=cardEl(w,150,320,768,330);cd.style.background='rgba(246,237,214,.96)';
  var nm=bigNum(cd,'left:0;top:28px;width:768px;text-align:center','0.00',190,C.amber);
  var un=E(cd,'ez nw','left:0;top:226px;width:768px;text-align:center;font-size:64px;color:'+C.ink,'करोड़ km');
  var tg=tagEl(w,'पराबैंगनी (UV) तस्वीर · रंग सांकेतिक',150,690);var tg2=tagEl(w,AI,150,740);
  var ta=Wc('g2','चौदह');ev(ta,'stamp');rollEv(ta,.9,10);
  o.upd=function(t,L){setO(eb,1);var x=eo(u(t,ta,.9));nm.textContent=fmt(14.71*x,2);pop(cd,L,.1,.3)}})();
/* ===== 5. ORBIT — Jan near, July far ===== */
(function(){var o=addScene({id:'orbit'});var w=o.w;var eb=eyebrow(w,'// कक्षा · जनवरी बनाम जुलाई',238,C.amber);
  var cd=cardEl(w,150,330,768,830);var sv=lineSvg(cd,0,0,768,830);
  var cx=330,cy=410,a=300,b=262,c=Math.sqrt(a*a-b*b);var sx=cx+c;
  S(sv,'ellipse',{cx:cx,cy:cy,rx:a,ry:b,fill:'none',stroke:C.ink,'stroke-width':3,'stroke-dasharray':'3 9'});
  var sun=S(sv,'circle',{cx:sx,cy:cy,r:34,fill:C.amberL,stroke:C.ink,'stroke-width':4});var rays=[];for(var i=0;i<12;i++){var an=i/12*Math.PI*2;rays.push(S(sv,'line',{x1:sx+Math.cos(an)*44,y1:cy+Math.sin(an)*44,x2:sx+Math.cos(an)*58,y2:cy+Math.sin(an)*58,stroke:C.amber,'stroke-width':4}))}
  var pJ={x:cx+a,y:cy},pL={x:cx-a,y:cy};
  var lnJ=S(sv,'line',{x1:sx,y1:cy,x2:pJ.x,y2:pJ.y,stroke:C.frost,'stroke-width':5});var lnL=S(sv,'line',{x1:sx,y1:cy,x2:pL.x,y2:pL.y,stroke:C.coral,'stroke-width':5,'stroke-dasharray':'12 8'});
  var eJ=S(sv,'circle',{cx:pJ.x,cy:pJ.y,r:18,fill:C.frostL,stroke:C.ink,'stroke-width':4});var eL=S(sv,'circle',{cx:pL.x,cy:pL.y,r:18,fill:C.coral,stroke:C.ink,'stroke-width':4});
  var tJ=E(cd,'ez nw','left:420px;top:470px;font-size:46px;color:'+C.frost,'जनवरी');var vJ=E(cd,'mono nw','left:420px;top:526px;font-size:30px;color:'+C.ink,'14.71 करोड़ km');
  var tL=E(cd,'ez nw','left:34px;top:470px;font-size:46px;color:'+C.coral,'जुलाई');var vL=E(cd,'mono nw','left:34px;top:526px;font-size:30px;color:'+C.ink,'15.21 करोड़ km');
  var nt=E(cd,'a nw','left:0;top:742px;width:768px;text-align:center;font-size:32px;color:rgba(19,36,58,.7);font-family:Hind','कक्षा का आकार बढ़ा-चढ़ाकर बनाया है');
  var tj=Wc('g3','जुलाई');
  o.upd=function(t,L){setO(eb,1);rays.forEach(function(r,i){var an=i/12*Math.PI*2+L*.4,k=1+.18*Math.sin(L*5+i);r.setAttribute('x1',sx+Math.cos(an)*44);r.setAttribute('y1',cy+Math.sin(an)*44);r.setAttribute('x2',sx+Math.cos(an)*(44+14*k));r.setAttribute('y2',cy+Math.sin(an)*(44+14*k))});
   var xJ=eo(u(L,0,.5));lnJ.setAttribute('x2',mix(sx,pJ.x,xJ));eJ.setAttribute('r',18*xJ);pop(tJ,L,.3);pop(vJ,L,.5);
   var xL=eo(u(t,tj-.1,.7));lnL.setAttribute('x2',mix(sx,pL.x,xL));eL.setAttribute('r',18*xL);pop(tL,t,tj);pop(vL,t,tj+.35);setO(nt,u(L,.8,.4))}})();
/* ===== 6. FOG — shot 05, July number ===== */
(function(){var o=clipScene('fog','s05',3.0,5.9,[1.0,1.09],'45% 55%');var w=o.w;topShade(w,.7);
  var eb=eyebrow(w,'// जुलाई · सबसे ज़्यादा दूरी',238,C.coral);
  var cd=cardEl(w,150,320,768,330);cd.style.background='rgba(246,237,214,.96)';
  var nm=bigNum(cd,'left:0;top:28px;width:768px;text-align:center','0.00',190,C.coral);var un=E(cd,'ez nw','left:0;top:226px;width:768px;text-align:center;font-size:64px;color:'+C.ink,'करोड़ km');
  var tg=aiTag(w,690);var ta=Wc('g3','पंद्रह');ev(ta,'stamp');rollEv(ta,.9,10);
  o.upd=function(t,L){setO(eb,1);var x=eo(u(t,ta,.9));nm.textContent=fmt(15.21*x,2);pop(cd,L,.1,.3)}})();
/* ===== 7. SUBTRACT 15.21 − 14.71 ===== */
(function(){var o=addScene({id:'sub'});var w=o.w;var eb=eyebrow(w,'// फ़र्क़ निकालते हैं',238,C.teal);
  var cd=cardEl(w,150,330,768,780);
  var r1=E(cd,'ez nw','left:60px;top:70px;font-size:60px;color:'+C.coral,'जुलाई');var n1=bigNum(cd,'left:300px;top:50px;width:408px;text-align:right','15.21',130,C.coral);
  var r2=E(cd,'ez nw','left:60px;top:250px;font-size:60px;color:'+C.frost,'जनवरी');var n2=bigNum(cd,'left:300px;top:230px;width:408px;text-align:right','14.71',130,C.frost);
  var mn=E(cd,'ez nw','left:302px;top:240px;font-size:104px;color:'+C.ink,'−');
  var rule=E(cd,'a','left:60px;top:420px;width:648px;height:6px;background:'+C.ink);
  var rs=bigNum(cd,'left:60px;top:450px;width:648px;text-align:center','0.50',160,C.teal);var ru=E(cd,'ez nw','left:60px;top:640px;width:648px;text-align:center;font-size:52px;color:'+C.ink,'करोड़ km');
  var tp=Wc('g4','पचास');
  o.upd=function(t,L){setO(eb,1);rise(r1,L,0,.4);rise(n1,L,.1,.4);rise(r2,L,.5,.4);rise(n2,L,.6,.4);pop(mn,L,.7);rule.style.transform='scaleX('+u(L,.9,.3)+')';rule.style.transformOrigin='0 0';
   var x=eo(u(t,tp-.1,.7));rs.textContent=fmt(.5*x,2);setO(rs,u(L,1.0,.2));setO(ru,u(L,1.1,.3))}})();
/* ===== 8. RESULT 50 lakh km ===== */
(function(){var o=addScene({id:'res'});var w=o.w;var eb=eyebrow(w,'// जनवरी में हम इतने पास',238,C.teal);
  var cd=cardEl(w,150,330,768,600);var nm=bigNum(cd,'left:0;top:50px;width:768px;text-align:center','50',270,C.teal);var un=E(cd,'ez nw','left:0;top:330px;width:768px;text-align:center;font-size:96px;color:'+C.ink,'लाख km');
  var sub=E(cd,'a nw','left:0;top:480px;width:768px;text-align:center;font-size:40px;color:'+C.ink,'जुलाई की तुलना में ज़्यादा पास');
  var st=stampEl(w,'~3.3% पास · जुलाई के मुक़ाबले',C.amber,150,980,36,-1.5);
  var bars=cardEl(w,150,1060,768,170);var bs=lineSvg(bars,0,0,768,170);
  var bJ=S(bs,'rect',{x:50,y:34,width:600,height:36,rx:8,fill:C.frostL,stroke:C.ink,'stroke-width':3});var bL=S(bs,'rect',{x:50,y:94,width:600,height:36,rx:8,fill:C.coral,stroke:C.ink,'stroke-width':3});
  var df=S(bs,'rect',{x:599,y:94,width:51,height:36,rx:4,fill:C.amberL,stroke:C.ink,'stroke-width':3});
  E(bars,'mono nw','left:664px;top:30px;font-size:28px;color:'+C.ink,'जन');E(bars,'mono nw','left:664px;top:90px;font-size:28px;color:'+C.ink,'जुलाई');
  o.upd=function(t,L){setO(eb,1);pop(nm,L,.0,.4);pop(un,L,.25);rise(sub,L,.5,.4);pop(st,L,.8);
   var x=eo(u(L,.5,.7));bJ.setAttribute('width',600*(14.71/15.21)*x);bL.setAttribute('width',600*x);df.style.opacity=u(L,1.2,.3)}})();
/* ===== 9. GLOBE — shot 07 ===== */
(function(){var o=clipScene('globe','s07',.5,3.4,[1.0,1.08],'50% 55%');var w=o.w;topShade(w,.74);
  var eb=eyebrow(w,'// ये फ़ासला कितना बड़ा है?',238,C.teal);
  var h=head(w,['धरती का एक','चक्कर = 40,075 km'],318,92,C.off,'left',150,768,true);
  var tg=aiTag(w,640,'AI क्लिप · सरलीकृत ग्लोब');
  o.upd=function(t,L){setO(eb,1);rise(h,L,0,.4,18)}})();
/* ===== 10. LAPS — 125 rings ===== */
(function(){var o=addScene({id:'laps'});var w=o.w;var eb=eyebrow(w,'// 50 लाख km = कितने चक्कर?',238,C.teal);
  var cd=cardEl(w,150,330,768,830);var nm=bigNum(cd,'left:0;top:30px;width:768px;text-align:center','0',210,C.teal);var un=E(cd,'ez nw','left:0;top:250px;width:768px;text-align:center;font-size:62px;color:'+C.ink,'चक्कर, धरती के');
  var grid=lineSvg(cd,0,0,768,830);var dots=[];for(var i=0;i<125;i++){var r=Math.floor(i/15),cc=i%15;dots.push(S(grid,'circle',{cx:60+cc*42.5,cy:370+r*44,r:15,fill:'none',stroke:C.ink,'stroke-width':3}))}
  var lab=E(cd,'mono nw','left:0;top:760px;width:768px;text-align:center;font-size:32px;color:rgba(19,36,58,.75)','लगभग · भूमध्य रेखा पर');
  var t0=Wc('g5','सौ');ev(t0,'stamp');rollEv(t0,1.6,14);
  o.upd=function(t,L){setO(eb,1);var x=eo(u(t,t0-.1,1.6)),n=Math.round(125*x);nm.textContent=n;dots.forEach(function(d,i){var on=i<n;d.setAttribute('fill',on?C.teal:'none');d.setAttribute('stroke',on?C.ink:'rgba(19,36,58,.4)')});setO(lab,u(L,.3,.4))}})();
/* ===== 11. LIGHT-TIME BARS ===== */
(function(){var o=addScene({id:'bars'});var w=o.w;var eb=eyebrow(w,'// रोशनी का सफ़र',238,C.amber);
  var cd=cardEl(w,150,330,768,800);var sv=lineSvg(cd,0,0,768,800);
  E(cd,'ez nw','left:50px;top:36px;font-size:54px;color:'+C.frost,'जनवरी');var tj=E(cd,'ez nw','left:50px;top:102px;font-size:68px;color:'+C.ink,'8 मिनट 11 सेकंड');
  E(cd,'ez nw','left:50px;top:400px;font-size:54px;color:'+C.coral,'जुलाई');var tl=E(cd,'ez nw','left:50px;top:466px;font-size:68px;color:'+C.ink,'8 मिनट 27 सेकंड');
  var W=668,wj=W*490.7/507.4;
  S(sv,'rect',{x:50,y:210,width:W,height:60,rx:10,fill:'none',stroke:'rgba(19,36,58,.35)','stroke-width':2,'stroke-dasharray':'6 6'});S(sv,'rect',{x:50,y:574,width:W,height:60,rx:10,fill:'none',stroke:'rgba(19,36,58,.35)','stroke-width':2,'stroke-dasharray':'6 6'});
  var bj=S(sv,'rect',{x:50,y:210,width:0,height:60,rx:10,fill:C.frostL,stroke:C.ink,'stroke-width':4});var bl=S(sv,'rect',{x:50,y:574,width:0,height:60,rx:10,fill:C.coral,stroke:C.ink,'stroke-width':4});
  var pj=S(sv,'circle',{cx:50,cy:240,r:11,fill:C.amberL,stroke:C.ink,'stroke-width':3});var pl=S(sv,'circle',{cx:50,cy:604,r:11,fill:C.amberL,stroke:C.ink,'stroke-width':3});
  var sc=E(cd,'mono nw','left:50px;top:700px;font-size:32px;color:rgba(19,36,58,.7)','0 से शुरू · पूरी लंबाई की तुलना');
  o.upd=function(t,L){setO(eb,1);rise(tj,L,.1,.4);rise(tl,L,.7,.4);var x=eo(u(L,.2,1.1)),y=eo(u(L,.8,1.1));bj.setAttribute('width',wj*x);pj.setAttribute('cx',50+wj*x);bl.setAttribute('width',W*y);pl.setAttribute('cx',50+W*y);setO(sc,u(L,1.4,.4))}})();
/* ===== 12. ONLY 17 SECONDS ===== */
(function(){var o=addScene({id:'sec'});var w=o.w;var eb=eyebrow(w,'// फ़र्क़ बस इतना',238,C.amber);
  var cd=cardEl(w,150,330,768,780);var sv=lineSvg(cd,0,0,768,780);
  var cxx=384,cyy=300,R=175;S(sv,'circle',{cx:cxx,cy:cyy,r:R,fill:'#fff9e8',stroke:C.ink,'stroke-width':5});
  for(var i=0;i<60;i++){var an=i/60*Math.PI*2-Math.PI/2,r1=R-(i%5?12:26);S(sv,'line',{x1:cxx+Math.cos(an)*R,y1:cyy+Math.sin(an)*R,x2:cxx+Math.cos(an)*r1,y2:cyy+Math.sin(an)*r1,stroke:C.ink,'stroke-width':i%5?2:4})}
  var arc=S(sv,'path',{d:'',fill:C.amberL,'fill-opacity':.7,stroke:C.amber,'stroke-width':4});var hand=S(sv,'line',{x1:cxx,y1:cyy,x2:cxx,y2:cyy-R+30,stroke:C.ink,'stroke-width':6,'stroke-linecap':'round'});S(sv,'circle',{cx:cxx,cy:cyy,r:10,fill:C.ink});
  var nm=bigNum(cd,'left:0;top:506px;width:768px;text-align:center','~17',190,C.amber);var un=E(cd,'ez nw','left:0;top:700px;width:768px;text-align:center;font-size:54px;color:'+C.ink,'सेकंड ही जल्दी');
  var t0=Wc('g6','सत्रह');ev(t0,'stamp');
  o.upd=function(t,L){setO(eb,1);var x=eo(u(L,.1,1.3)),an=x*17/60*Math.PI*2;hand.setAttribute('x2',cxx+Math.sin(an)*(R-30));hand.setAttribute('y2',cyy-Math.cos(an)*(R-30));
   var a0=-Math.PI/2,a1=a0+an,lg=an>Math.PI?1:0;arc.setAttribute('d','M'+cxx+' '+cyy+' L'+(cxx+Math.cos(a0)*(R-4))+' '+(cyy+Math.sin(a0)*(R-4))+' A'+(R-4)+' '+(R-4)+' 0 '+lg+' 1 '+(cxx+Math.cos(a1)*(R-4))+' '+(cyy+Math.sin(a1)*(R-4))+' Z');pop(nm,L,.3);pop(un,L,.55)}})();
/* ===== 13. NOT DISTANCE ===== */
(function(){var o=addScene({id:'nodist'});var w=o.w;var eb=eyebrow(w,'// मौसम की असली वजह?',238,C.coral);
  var cd=cardEl(w,150,330,768,680);var sv=lineSvg(cd,0,0,768,680);
  S(sv,'circle',{cx:120,cy:260,r:60,fill:C.amberL,stroke:C.ink,'stroke-width':4});S(sv,'circle',{cx:640,cy:260,r:36,fill:C.frostL,stroke:C.ink,'stroke-width':4});
  S(sv,'line',{x1:190,y1:260,x2:596,y2:260,stroke:C.ink,'stroke-width':4,'stroke-dasharray':'4 12'});
  E(cd,'ez nw','left:60px;top:52px;font-size:70px;color:'+C.ink,'दूरी');
  var x1=S(sv,'line',{x1:230,y1:140,x2:230,y2:140,stroke:C.coral,'stroke-width':20,'stroke-linecap':'round'});var x2=S(sv,'line',{x1:530,y1:140,x2:530,y2:140,stroke:C.coral,'stroke-width':20,'stroke-linecap':'round'});
  var ex=S(sv,'g',{});var l1=S(ex,'line',{x1:260,y1:360,x2:260,y2:360,stroke:C.coral,'stroke-width':26,'stroke-linecap':'round'});var l2=S(ex,'line',{x1:508,y1:360,x2:508,y2:360,stroke:C.coral,'stroke-width':26,'stroke-linecap':'round'});
  var big=E(cd,'ez nw','left:0;top:420px;width:768px;text-align:center;font-size:110px;color:'+C.coral,'मुख्य वजह नहीं');
  var cv=stampEl(w,'दूरी का असर छोटा है, पर है',C.teal,150,1050,34,-1);
  var t0=Wc('g7','दूरी');
  o.upd=function(t,L){setO(eb,1);var a=eo(u(L,.4,.3)),b=eo(u(L,.65,.3));l1.setAttribute('x1',260);l1.setAttribute('y1',150);l1.setAttribute('x2',mix(260,508,a));l1.setAttribute('y2',mix(150,370,a));l2.setAttribute('x1',508);l2.setAttribute('y1',150);l2.setAttribute('x2',mix(508,260,b));l2.setAttribute('y2',mix(150,370,b));
   x1.setAttribute('opacity',0);x2.setAttribute('opacity',0);pop(big,L,.9);pop(cv,L,1.3)}})();
/* ===== 14. TILT 23.5° ===== */
(function(){var o=addScene({id:'tilt'});var w=o.w;var eb=eyebrow(w,'// असली वजह · झुकाव',238,C.teal);
  var cd=cardEl(w,150,330,768,860);var sv=lineSvg(cd,0,0,768,860);
  var cx=420,cy=400,R=170;
  S(sv,'circle',{cx:62,cy:cy,r:50,fill:C.amberL,stroke:C.ink,'stroke-width':4});var rays=[];for(var i=0;i<7;i++){rays.push(S(sv,'line',{x1:130,y1:cy-150+i*50,x2:178,y2:cy-150+i*50,stroke:C.amber,'stroke-width':6,'stroke-linecap':'round'}))}
  S(sv,'circle',{cx:cx,cy:cy,r:R,fill:'#bfe0f2',stroke:C.ink,'stroke-width':5});S(sv,'path',{d:'M'+cx+' '+(cy-R)+' A'+R+' '+R+' 0 0 1 '+cx+' '+(cy+R)+' Z',fill:'rgba(19,36,58,.55)'});
  var ax=S(sv,'g',{transform:'rotate(23.5 '+cx+' '+cy+')'});S(ax,'line',{x1:cx,y1:cy-R-70,x2:cx,y2:cy+R+70,stroke:C.coral,'stroke-width':6,'stroke-dasharray':'12 8'});S(ax,'line',{x1:cx-R,y1:cy,x2:cx+R,y2:cy,stroke:C.ink,'stroke-width':3,'stroke-dasharray':'3 8'});var nl=S(ax,'text',{x:cx+14,y:cy-R-58,fill:C.ink,'font-size':34,'font-weight':800,'font-family':'Eczar, Hind, sans-serif'});nl.textContent='उत्तर';
  S(sv,'line',{x1:cx,y1:cy-R-70,x2:cx,y2:cy+R+70,stroke:'rgba(19,36,58,.45)','stroke-width':3,'stroke-dasharray':'3 8'});
  var arc=S(sv,'path',{d:'',fill:'none',stroke:C.coral,'stroke-width':5});
  var n=bigNum(cd,'left:40px;top:640px','23.5°',150,C.teal);E(cd,'mono nw','left:40px;top:798px;font-size:30px;color:rgba(19,36,58,.7)','(सटीक: 23.44°)');
  var lab=E(cd,'ez nw','left:450px;top:690px;font-size:52px;color:'+C.ink,'धरती का<br>झुकाव');
  var t0=Wc('g7','साढ़े');ev(t0,'stamp');
  o.upd=function(t,L){setO(eb,1);var th=23.5*eo(u(L,.0,.7));ax.setAttribute('transform','rotate('+th+' '+cx+' '+cy+')');var rr=R+95,a0=-Math.PI/2,a1=a0+th*Math.PI/180;arc.setAttribute('d','M'+cx+' '+(cy-rr)+' A'+rr+' '+rr+' 0 0 1 '+(cx+Math.cos(a1)*rr)+' '+(cy+Math.sin(a1)*rr));
   rays.forEach(function(r,i){var ph=(L*.6+i/7)%1;r.setAttribute('x1',124+ph*30);r.setAttribute('x2',164+ph*30)});pop(n,L,.4);setO(lab,u(L,.7,.4))}})();
/* ===== 15. FROST — shot 12 ===== */
(function(){var o=clipScene('frost','s12',0,2.5,[1.0,1.08],'50% 60%');var w=o.w;topShade(w,.74);
  var eb=eyebrow(w,'// जनवरी · उत्तरी हिस्सा',238,C.frostL);
  var h=head(w,['जनवरी में','उत्तरी हिस्सा'],318,126,C.off,'left',150,768,true);var tg=aiTag(w,700);var ch=stampEl(w,'सर्दी का मौसम',C.frostL,150,764,34);
  o.upd=function(t,L){setO(eb,1);rise(h,L,0,.4,18);pop(ch,L,.5)}})();
/* ===== 16. LOW SUN — shot 14 ===== */
(function(){var o=clipScene('lowsun','s14',.5,5.9,[1.0,1.1],'50% 45%');var w=o.w;topShade(w,.7);
  var eb=eyebrow(w,'// सूरज नीचा, दिन छोटा',238,C.amber);
  var h=head(w,['सूरज से','दूर झुका'],318,134,C.off,'left',150,768,true);var tg=aiTag(w,660);
  o.upd=function(t,L){setO(eb,1);rise(h,L,0,.4,18)}})();
/* ===== 17. SLANTED VS STRAIGHT RAYS ===== */
(function(){var o=addScene({id:'rays'});var w=o.w;var eb=eyebrow(w,'// किरणें तिरछी = ठंड',238,C.frostL);
  var cd=cardEl(w,150,330,768,850);var sv=lineSvg(cd,0,0,768,850);
  function beam(gy,ang,col){var H=170,bw=120,t=Math.tan(ang*Math.PI/180),fw=bw/Math.cos(ang*Math.PI/180),gx=300+(ang?20:100);
    var g=S(sv,'g',{});var poly=S(g,'polygon',{points:'',fill:'rgba(255,176,58,.45)',stroke:C.amber,'stroke-width':3});
    var ln=[];for(var i=0;i<4;i++)ln.push(S(g,'line',{x1:0,y1:0,x2:0,y2:0,stroke:C.amber,'stroke-width':6,'stroke-linecap':'round'}));
    S(sv,'line',{x1:50,y1:gy,x2:720,y2:gy,stroke:C.ink,'stroke-width':6});var fp=S(sv,'rect',{x:gx,y:gy-8,width:fw,height:16,rx:4,fill:col,stroke:C.ink,'stroke-width':3});
    return {poly:poly,ln:ln,gy:gy,H:H,t:t,fw:fw,gx:gx,fp:fp,bw:bw,ang:ang}}
  var P1=beam(300,0,C.coral),P2=beam(760,60,C.frost);
  var t1=E(cd,'ez nw','left:50px;top:30px;font-size:50px;color:'+C.coral,'सीधी किरणें');var t1b=E(cd,'a nw','left:50px;top:98px;font-size:32px;color:'+C.ink,'छोटा हिस्सा, ज़्यादा गर्मी');
  var t2=E(cd,'ez nw','left:50px;top:446px;font-size:50px;color:'+C.frost,'तिरछी किरणें');var t2b=E(cd,'a nw','left:50px;top:514px;font-size:32px;color:'+C.ink,'दोगुना फैलाव, कम गर्मी');
  var nt=E(cd,'a nw','left:0;top:800px;width:768px;text-align:center;font-size:32px;color:rgba(19,36,58,.7)','समझाने के लिए बढ़ा-चढ़ाकर बनाया है');
  o.upd=function(t,L){setO(eb,1);
   [P1,P2].forEach(function(P,k){var x=eo(u(L,k?.35:0,.6));var H=P.H;var gx0=P.gx,gx1=P.gx+P.fw*x;var tx0=gx0-P.t*H,tx1=gx0+P.fw*x-P.t*H;
     P.poly.setAttribute('points',tx0+','+(P.gy-H)+' '+tx1+','+(P.gy-H)+' '+gx1+','+P.gy+' '+gx0+','+P.gy);P.fp.setAttribute('width',P.fw*x);
     for(var i=0;i<4;i++){var f=(i+.5)/4,ph=(L*.8+i*.25)%1;var xa=mix(tx0,tx1,f),xb=mix(gx0,gx1,f);var y0=P.gy-H,y1=P.gy;P.ln[i].setAttribute('x1',mix(xa,xb,Math.max(0,ph-.3)));P.ln[i].setAttribute('y1',mix(y0,y1,Math.max(0,ph-.3)));P.ln[i].setAttribute('x2',mix(xa,xb,ph));P.ln[i].setAttribute('y2',mix(y0,y1,ph))}});
   rise(t1,L,0,.3);rise(t1b,L,.1,.3);rise(t2,L,.4,.3);rise(t2b,L,.5,.3);setO(nt,u(L,.9,.4))}})();
/* ===== 18. BONDI — shot 09 ===== */
(function(){var o=clipScene('bondi','s09',1.0,5.9,[1.0,1.08],'50% 55%');var w=o.w;topShade(w,.66);
  var eb=eyebrow(w,'// उसी वक़्त · दक्षिणी हिस्सा',238,C.coral);
  var h=head(w,['ऑस्ट्रेलिया में','गर्मी'],318,130,C.off,'left',150,768,true);var tg=aiTag(w,700);var ch=stampEl(w,'दक्षिणी हिस्सा सूरज की ओर',C.coral,150,764,34);
  o.upd=function(t,L){setO(eb,1);rise(h,L,0,.4,18);pop(ch,L,.5)}})();
/* ===== 19. ISS — shot 15 ===== */
(function(){var o=clipScene('iss','s15',1.0,5.9,[1.0,1.07],'45% 55%');var w=o.w;topShade(w,.7);
  var eb=eyebrow(w,'// उसी वक़्त · दूसरी जगह',238,C.teal);
  var h=head(w,['उसी वक़्त,','दुनिया के उस पार'],318,112,C.off,'left',150,768,true);var tg=aiTag(w,640);var ch=stampEl(w,'दूरी वही: 14.71 करोड़ km',C.amber,150,706,34);
  o.upd=function(t,L){setO(eb,1);rise(h,L,0,.4,18);pop(ch,L,.5)}})();
/* ===== 20. SPLIT CARD ===== */
(function(){var o=addScene({id:'split'});var w=o.w;var eb=eyebrow(w,'// एक ही दिन, दो मौसम',238,C.teal);
  var top=cardEl(w,150,330,768,360);top.style.background='#dcecf6';var bot=cardEl(w,150,730,768,360);bot.style.background='#fbe0d2';
  var a1=E(top,'ez nw','left:40px;top:40px;font-size:76px;color:'+C.frost,'उत्तर · सर्दी');var a2=E(top,'a nw','left:40px;top:150px;font-size:36px;color:'+C.ink,'भारत, जनवरी · झुका दूर');
  var b1=E(bot,'ez nw','left:40px;top:40px;font-size:76px;color:'+C.coral,'दक्षिण · गर्मी');var b2=E(bot,'a nw','left:40px;top:150px;font-size:36px;color:'+C.ink,'ऑस्ट्रेलिया, जनवरी · झुका पास');
  var mid=stampEl(w,'एक ही दूरी',C.amber,300,672,40);mid.style.zIndex=4;var thm=E(top,'a','left:600px;top:60px;width:110px;height:240px','');var thv=lineSvg(thm,0,0,110,240);
  var tA=S(thv,'rect',{x:35,y:10,width:30,height:170,rx:15,fill:'#fff9e8',stroke:C.ink,'stroke-width':3});var tAm=S(thv,'rect',{x:43,y:120,width:14,height:60,fill:C.frost});S(thv,'circle',{cx:50,cy:200,r:26,fill:C.frost,stroke:C.ink,'stroke-width':3});
  var thm2=E(bot,'a','left:600px;top:60px;width:110px;height:240px','');var thv2=lineSvg(thm2,0,0,110,240);S(thv2,'rect',{x:35,y:10,width:30,height:170,rx:15,fill:'#fff9e8',stroke:C.ink,'stroke-width':3});var tBm=S(thv2,'rect',{x:43,y:30,width:14,height:150,fill:C.coral});S(thv2,'circle',{cx:50,cy:200,r:26,fill:C.coral,stroke:C.ink,'stroke-width':3});
  o.upd=function(t,L){setO(eb,1);var x=eo(u(L,0,.5)),y=eo(u(L,.35,.5));top.style.transform='translateX('+((1-x)*-60)+'px)';top.style.opacity=x;bot.style.transform='translateX('+((1-y)*60)+'px)';bot.style.opacity=y;pop(mid,L,.7);tBm.setAttribute('y',mix(120,30,y));tBm.setAttribute('height',mix(60,150,y))}})();
/* ===== 20b. JULY — far Sun ===== */
(function(){var o=addScene({id:'july'});var w=o.w;var eb=eyebrow(w,'// जुलाई · सबसे ज़्यादा दूरी',238,C.coral);
  var cd=cardEl(w,150,330,768,760);var sv=lineSvg(cd,0,0,768,760);
  var sun=S(sv,'circle',{cx:100,cy:300,r:62,fill:C.amberL,stroke:C.ink,'stroke-width':4});var rays=[];for(var i=0;i<14;i++)rays.push(S(sv,'line',{x1:0,y1:0,x2:0,y2:0,stroke:C.amber,'stroke-width':4,'stroke-linecap':'round'}));
  var ln=S(sv,'line',{x1:180,y1:300,x2:180,y2:300,stroke:C.coral,'stroke-width':6,'stroke-dasharray':'14 9'});var ea=S(sv,'circle',{cx:690,cy:300,r:0,fill:C.coral,stroke:C.ink,'stroke-width':4});
  var d1=E(cd,'ez nw','left:50px;top:60px;font-size:84px;color:'+C.coral,'सूरज सबसे दूर');var d2=E(cd,'mono nw','left:0;top:410px;width:768px;text-align:center;font-size:40px;color:'+C.ink,'15.21 करोड़ km');
  var d3=E(cd,'a nw','left:0;top:490px;width:768px;text-align:center;font-size:36px;color:'+C.ink,'जुलाई · जनवरी से ~50 लाख km ज़्यादा दूर');
  o.upd=function(t,L){setO(eb,1);rays.forEach(function(r,i){var an=i/14*Math.PI*2+L*.4,k=1+.18*Math.sin(L*5+i);r.setAttribute('x1',100+Math.cos(an)*74);r.setAttribute('y1',300+Math.sin(an)*74);r.setAttribute('x2',100+Math.cos(an)*(74+16*k));r.setAttribute('y2',300+Math.sin(an)*(74+16*k))});
   var x=eo(u(L,.1,.9));ln.setAttribute('x2',mix(180,670,x));ea.setAttribute('r',24*x);pop(d1,L,.2);pop(d2,L,.6);rise(d3,L,.9,.4)}})();
/* ===== 20c. HOT NORTH — still summer ===== */
(function(){var o=addScene({id:'hot'});var w=o.w;var eb=eyebrow(w,'// फिर भी उत्तर में गर्मी',238,C.coral);
  var cd=cardEl(w,150,330,768,760);var th=lineSvg(cd,0,0,768,760);S(th,'rect',{x:90,y:90,width:80,height:480,rx:40,fill:'#fff9e8',stroke:C.ink,'stroke-width':5});S(th,'circle',{cx:130,cy:620,r:70,fill:'#fff9e8',stroke:C.ink,'stroke-width':5});
  var mer=S(th,'rect',{x:114,y:520,width:32,height:100,rx:16,fill:C.coral});S(th,'circle',{cx:130,cy:620,r:54,fill:C.coral});
  for(var i=0;i<6;i++)S(th,'line',{x1:186,y1:130+i*80,x2:i%2?214:236,y2:130+i*80,stroke:C.ink,'stroke-width':4});
  var t1=E(cd,'ez nw','left:290px;top:150px;font-size:96px;color:'+C.coral,'गर्मी');var t2=E(cd,'a nw','left:290px;top:290px;font-size:40px;color:'+C.ink,'उत्तरी हिस्से में, जुलाई');var t3=E(cd,'a nw','left:290px;top:360px;font-size:36px;color:rgba(19,36,58,.82)','सूरज दूर, फिर भी');
  var fl=[];for(var i=0;i<8;i++)fl.push(S(th,'circle',{cx:330+i*50,cy:520,r:14,fill:C.amberL,stroke:C.ink,'stroke-width':3}));
  o.upd=function(t,L){setO(eb,1);var y=eo(u(L,.1,1.4));mer.setAttribute('y',mix(520,110,y));mer.setAttribute('height',mix(100,510,y));pop(t1,L,.3);rise(t2,L,.6,.4);rise(t3,L,.9,.4);
   fl.forEach(function(f,i){f.setAttribute('opacity',.5+.5*Math.sin(L*4+i))})}})();
/* ===== 20d. SCALE — small but real ===== */
(function(){var o=addScene({id:'scale'});var w=o.w;var eb=eyebrow(w,'// याद रखिए',238,C.amber);
  var cd=cardEl(w,150,330,768,800);var sv=lineSvg(cd,0,0,768,800);
  S(sv,'polygon',{points:'384,640 330,740 438,740',fill:C.ink});S(sv,'rect',{x:300,y:736,width:168,height:16,rx:6,fill:C.ink});
  var g=S(sv,'g',{});S(g,'rect',{x:84,y:396,width:600,height:14,rx:7,fill:C.ink});
  var pl=S(g,'g',{});S(pl,'line',{x1:134,y1:410,x2:134,y2:520,stroke:C.ink,'stroke-width':4});S(pl,'rect',{x:84,y:520,width:100,height:56,rx:8,fill:C.amberL,stroke:C.ink,'stroke-width':4});
  var pr=S(g,'g',{});S(pr,'line',{x1:634,y1:410,x2:634,y2:520,stroke:C.ink,'stroke-width':4});S(pr,'rect',{x:524,y:520,width:220,height:96,rx:8,fill:C.teal,stroke:C.ink,'stroke-width':4});
  var a1=E(cd,'ez nw','left:84px;top:650px;font-size:46px;color:'+C.amber,'दूरी');var a2=E(cd,'ez nw','left:540px;top:650px;font-size:46px;color:'+C.teal,'झुकाव');
  var st=stampEl(cd,'छोटा है, पर है',C.teal,170,70,40,-2);var h2=E(cd,'ez nw','left:0;top:190px;width:768px;text-align:center;font-size:62px;color:'+C.ink,'असर: छोटा बनाम बड़ा');
  o.upd=function(t,L){setO(eb,1);var x=eo(u(L,.3,.9)),ang=-3+x*10;g.setAttribute('transform','rotate('+ang+' 384 403)');pl.setAttribute('transform','rotate('+(-ang)+' 134 410)');pr.setAttribute('transform','rotate('+(-ang)+' 634 410)');pop(a1,L,.2);pop(a2,L,.4);pop(st,L,.8);rise(h2,L,.1,.4)}})();
/* ===== 21. ASK — shot 17 campfire ===== */
(function(){var o=clipScene('ask','s17',3.0,5.95,[1.0,1.08],'50% 55%');var w=o.w;topShade(w,.72);
  var eb=eyebrow(w,'// आपका जवाब?',238,C.amber);
  var q=head(w,['दूरी या','झुकाव?'],318,150,C.off,'left',150,768,true);var tg=aiTag(w,730);
  var c1=stampEl(w,'1 · दूरी',C.coral,150,800,40);var c2=stampEl(w,'2 · झुकाव',C.teal,380,800,40);
  o.upd=function(t,L){setO(eb,1);rise(q,L,0,.4,18);pop(c1,L,.5);pop(c2,L,.8);var p=.5+.5*Math.sin(L*5);c1.style.boxShadow='0 0 0 '+(p*5).toFixed(1)+'px rgba(228,87,46,.25)';c2.style.boxShadow='0 0 0 '+((1-p)*5).toFixed(1)+'px rgba(14,138,138,.25)'}})();
/* ===== 22. TEA — shot 20 ===== */
(function(){var o=clipScene('tea','s20',1.0,5.9,[1.0,1.08],'50% 55%');var w=o.w;topShade(w,.7);
  var eb=eyebrow(w,'// कमेंट में बताइए',238,C.amber);
  var h=head(w,['कमेंट में','बताइए'],318,112,C.off,'left',150,768,true);var tg=aiTag(w,640,'1985 की B&W तस्वीर से बना AI क्लिप');
  var bub=stampEl(w,'दूरी / झुकाव ?',C.ink,150,706,40);
  o.upd=function(t,L){setO(eb,1);rise(h,L,0,.4,18);pop(bub,L,.5)}})();
/* ===== 24. END CARD ===== */
(function(){var o=addScene({id:'end'});var w=o.w;
  var cd=cardEl(w,150,200,768,1040);
  var logo=E(cd,'a','left:284px;top:46px;width:200px;height:200px;border-radius:50%;overflow:hidden;border:5px solid '+C.ink+';box-shadow:6px 6px 0 '+C.ink+';background:#0c1a12',null);
  var im=E(logo,'a','left:0;top:0;width:200px;height:200px;background:url(profile.jpg) center/cover',null);im.style.backgroundSize='cover';
  var hd=E(cd,'ez nw','left:0;top:272px;width:768px;text-align:center;font-size:70px;color:'+C.ink,'@sandesh_explains');var site=E(cd,'mono nw','left:0;top:366px;width:768px;text-align:center;font-size:36px;color:'+C.teal,'nerdlogic.co');
  var rc=E(cd,'a','left:50px;top:446px;width:668px;height:260px','');var rcv=lineSvg(rc,0,0,668,260);S(rcv,'rect',{x:2,y:2,width:664,height:256,rx:14,fill:'rgba(14,138,138,.08)',stroke:C.ink,'stroke-width':2,'stroke-dasharray':'8 7'});
  var r1=E(rc,'ez nw','left:24px;top:14px;font-size:44px;color:'+C.coral,'दूरी: 50 लाख km पास');var r2=E(rc,'ez nw','left:24px;top:86px;font-size:44px;color:'+C.teal,'झुकाव: 23.5°');var r3=E(rc,'ez nw','left:24px;top:158px;font-size:44px;color:'+C.ink,'मुख्य वजह = झुकाव');
  var bt=[['LIKE',C.coral],['SHARE',C.teal],['SUBSCRIBE',C.amber]].map(function(x,i){return stampEl(cd,x[0],x[1],0,750,40)});
  var bx=[50,236,436];bt.forEach(function(b,i){b.style.left=bx[i]+'px'});
  var sheen=E(cd,'a','left:-260px;top:0;width:180px;height:1040px;background:linear-gradient(90deg,rgba(255,176,58,0),rgba(255,176,58,.16),rgba(255,176,58,0));transform:skewX(-14deg);pointer-events:none;opacity:0',null);var ft=E(cd,'a nw','left:0;top:880px;width:768px;text-align:center;font-size:32px;color:'+C.ink,'नए तथ्य हर हफ़्ते · nerdlogic');
  var ts=[Wc('g11','लाइक'),Wc('g11','शेयर'),Wc('g11','सब्सक्राइब')];ts.forEach(function(x){ev(x,'stamp')});
  o.upd=function(t,L){pop(logo,L,.0,.4);pop(hd,L,.2);pop(site,L,.4);setO(rc,u(L,.45,.3));rise(r1,L,.5,.4);rise(r2,L,.9,.4);rise(r3,L,1.3,.4);bt.forEach(function(b,i){pop(b,t,ts[i]-.05)});setO(ft,u(L,1.8,.4));var p=.5+.5*Math.sin(L*4);logo.style.boxShadow='6px 6px 0 '+C.ink+',0 0 0 '+(p*7).toFixed(1)+'px rgba(242,140,15,.35)';
    /* ambient: a sheen band sweeps the card every 1.4 s and the three recap rows take the highlight in turn, so the card changes at least every ~1.4 s */
    var ph=(L%1.4)/1.4;sheen.style.left=(-260+ph*1300).toFixed(0)+'px';sheen.style.opacity=L>.6?1:0;
    var hi=Math.floor(Math.max(0,L-2.2)/1.2)%3;[r1,r2,r3].forEach(function(r,i){r.style.textShadow=(L>2.2&&i===hi)?'0 0 0 #ffb03a, 4px 4px 0 rgba(242,140,15,.55)':'none'});
    bt.forEach(function(b,i){if(t>ts[i]+.5){var q=Math.sin((t-ts[i])*5+i*2);b.style.transform='scale('+(1+.045*Math.max(0,q)).toFixed(3)+')'}})}})();
/* ---- finalize scene windows from BND ---- */
scenes.forEach(function(s,i){s.i=i;s.a=A(s.id);s.b=B(s.id);s.tr=TRK[s.id];s.ntr=i+1<scenes.length?TRK[scenes[i+1].id]:null;
  if(s.clip){var d=s.b-s.a;s.rate=clamp((s.cmax-s.c0)/Math.max(.1,d),.8,1)}});
/* ---- HUD: orbit dial + live Earth-Sun distance, present in every scene but the hook and the end card ---- */
var hud=document.getElementById('hud');
var hd=E(hud,'card','left:150px;top:140px;width:768px;height:74px;border-radius:14px;box-shadow:4px 4px 0 #13243a');hd.style.boxShadow='4px 4px 0 #13243a';
var hsv=lineSvg(hd,0,0,768,74);S(hsv,'ellipse',{cx:46,cy:37,rx:30,ry:23,fill:'none',stroke:C.ink,'stroke-width':2.5});S(hsv,'circle',{cx:56,cy:37,r:6,fill:C.amberL,stroke:C.ink,'stroke-width':2});var hE=S(hsv,'circle',{cx:70,cy:37,r:5,fill:C.frostL,stroke:C.ink,'stroke-width':2});
var hv=E(hd,'ez nw','left:98px;top:12px;font-size:36px;color:'+C.ink,'—');
var hr=E(hd,'ez nw','left:520px;top:18px;width:230px;text-align:right;font-size:28px;color:'+C.ink,'जन');
var Tj=Wc('g2','चौदह'),Tl=Wc('g3','पंद्रह'),Tf=Wc('g4','पचास'),Tt=Wc('g7','साढ़े');
function hudUpdate(t){var show=(t>.25&&t<A('end')-.1);hud.style.display=show?'block':'none';if(!show)return;
  var an=t*.9,rx=30,ry=23;hE.setAttribute('cx',46+30*Math.cos(an+1));hE.setAttribute('cy',37+23*Math.sin(an+1));
  var txt,col,rr='जन';if(t<Tj){txt='दूरी: ? करोड़ km';col=C.ink}else if(t<Tl){txt='दूरी: 14.71 करोड़ km';col=C.frost;rr='3 जन'}else if(t<Tf){txt='दूरी: 15.21 करोड़ km';col=C.coral;rr='जुल'}else if(t<Tt){txt='फ़र्क़ ≈ 50 लाख km';col=C.teal;rr='जन बनाम जुल'}else{txt='झुकाव 23.5° · मुख्य वजह';col=C.teal;rr='झुकाव'}
  if(hv.__t!==txt){hv.__t=txt;hv.textContent=txt.replace('≈','~');hv.style.color=col;hr.textContent=rr}}
/* ---- transitions ---- */
var ring=E(document.getElementById('stage'),'a','left:0;top:0;width:10px;height:10px;border-radius:50%;border:12px solid '+C.amber+';display:none;pointer-events:none;z-index:50');
function trStyle(s,t){var w=s.w,tin=t-s.a,tout=s.b-t,DI=s.tr==='whip'?.24:.2,DO=.15;var xi=s.tr?u(tin,0,DI):1,xo=(s.ntr&&s.i<scenes.length-1)?1-u(tout,0,DO):0;
  var cp='none',tf='none',fl='none',op=1,rr=null;var kind=xo>0?s.ntr:(xi<1?s.tr:null);var dir=(s.i%2?1:-1);
  if(kind==='iris'){var R=xo>0?1700*(1-eio(xo)):1700*eo(xi);cp='circle('+R.toFixed(0)+'px at 540px 860px)';rr=R}
  else if(kind==='whip'){if(xo>0){tf='translateX('+(-dir*eio(xo)*640)+'px)';fl='blur('+(xo*18)+'px)';op=1-xo*.5}else{tf='translateX('+(-dir*(1-eo(xi))*640)+'px)';fl='blur('+((1-xi)*18)+'px)';op=.5+.5*xi}}
  else if(kind==='dive'){if(xo>0){tf='scale('+(1+eio(xo)*.28)+')';op=1-xo}else{tf='scale('+(.86+.14*eo(xi))+')';op=eo(xi)}}
  else if(kind==='streak'){var X=xo>0?mix(0,1460,eio(xo)):mix(0,1460,eo(xi));cp=xo>0?'polygon('+X+'px 0,1080px 0,1080px 1920px,'+(X-380)+'px 1920px)':'polygon(0 0,'+X+'px 0,'+(X-380)+'px 1920px,0 1920px)';rr=-X}
  w.style.clipPath=cp;w.style.transform=tf;w.style.filter=fl;w.style.opacity=op;return {kind:kind,rr:rr}}
window.__seek=async function(t){
  t=Math.max(0,Math.min(DUR-1e-4,t));drawBg(t);drawGrain(t);
  var rg=null,cur=[];
  for(var i=0;i<scenes.length;i++){var s=scenes[i],w=s.w;if(t>=s.a&&t<s.b){w.style.display='block';s.upd(t,t-s.a);var L=t-s.a,k=s.kb;if(k&&s.cv){var kk=mix(k[0],k[1],clamp(L/Math.max(.1,s.b-s.a),0,1));s.cv.style.transformOrigin=s.kbo||'50% 50%';s.cv.style.transform='scale('+kk.toFixed(4)+')'}
      var r=trStyle(s,t);if(r.kind==='iris')rg=r.rr;cur.push(s)}else{w.style.display='none'}}
  if(rg!=null&&typeof rg==='number'){ring.style.display='block';var D=rg*2;ring.style.width=D+'px';ring.style.height=D+'px';ring.style.left=(540-rg)+'px';ring.style.top=(860-rg)+'px';ring.style.opacity=rg<1600?.85:0}else ring.style.display='none';
  hudUpdate(t);document.getElementById('flash').style.opacity=Math.max(0,.5*(1-u(t,0,.25)))*0;
  drawCap(t);
  for(var j=0;j<cur.length;j++){var s2=cur[j];if(s2.clip&&s2.cv)await seekClip(s2.clip,s2.cv,Math.min(s2.cmax,s2.c0+(t-s2.a)*(s2.rate||1)))}
};
var ids=['s01','s02','s03','s05','s07','s09','s12','s14','s15','s17','s20'];
Promise.all(ids.map(loadVideo)).then(function(){return window.__seek(0)}).then(function(){window.__ready=true});
});
