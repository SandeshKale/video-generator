/* scenes for reel-quadrantids — every function is a pure function of t */
Promise.all([document.fonts.load('400 40px Rozha','नए'),document.fonts.load('400 40px Rozha','A1'),document.fonts.load('700 30px NotoDev','नए'),document.fonts.load('600 24px Plex','A1'),document.fonts.load('700 24px InterB','A1')]).then(function(){
var C={ice:'#7fd8ff',ember:'#ff8a3d',lemon:'#ffd166',steel:'#9fb2c8',ink:'#050914',frost:'#e8f0ff'};
var EV=[];window.EV=EV;
function ev(t,k,v){EV.push({t:+t.toFixed(3),k:k,v:v==null?1:v})}
function numHTML(s){return String(s).split('').map(function(c){return /[0-9]/.test(c)?'<span style="display:inline-block;width:.6em;text-align:center">'+c+'</span>':'<span>'+c+'</span>'}).join('')}
function fmt(n){return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g,',')}
function winClip(w,cx,cy,D,ypos,ringCol){var d=E(w,'a','left:'+(cx-D/2)+'px;top:'+(cy-D/2)+'px;width:'+D+'px;height:'+D+'px;border-radius:50%;overflow:hidden;border:4px solid '+(ringCol||C.ice)+';box-shadow:0 0 40px rgba(127,216,255,.35),inset 0 0 60px rgba(0,0,0,.6)');var cv=E(d,null,'position:absolute;left:0;top:'+(-(D*16/9-D)*(ypos==null?.35:ypos))+'px;width:'+D+'px;height:'+(D*16/9)+'px',null,'canvas');cv.width=720;cv.height=1280;return {d:d,cv:cv}}
function ticksRing(par,cx,cy,r,n,col,len,maj){var s=S(par,'svg',{width:2*r+60,height:2*r+60,viewBox:(-r-30)+' '+(-r-30)+' '+(2*r+60)+' '+(2*r+60)});s.style.cssText='position:absolute;left:'+(cx-r-30)+'px;top:'+(cy-r-30)+'px';var els=[];for(var i=0;i<n;i++){var a=i/n*Math.PI*2-Math.PI/2,major=maj&&i%maj===0,l=major?len*1.7:len;els.push(S(s,'line',{x1:Math.cos(a)*(r),y1:Math.sin(a)*(r),x2:Math.cos(a)*(r+l),y2:Math.sin(a)*(r+l),stroke:col,'stroke-width':major?4:2.4,'stroke-linecap':'round'}))}return {svg:s,els:els}}
/* ---- scene boundaries from the voice timing ---- */
var LEAD=.14;
var BND=[['hook',0],['watch',Wc('g1','चार')-LEAD],['qua',GI.g2.w0-LEAD],['clock',GI.g3.w0-LEAD],['dipper',GI.g4.w0-LEAD],['parent',GI.g5.w0-LEAD],['speed',GI.g6.w0-LEAD],['plane',GI.g7.w0-LEAD],['race',GI.g8.w0-LEAD],['moon',GI.g9.w0-LEAD],['ask',Wc('g9','कभी')-LEAD],['end',GI.g10.w0-LEAD]];
var TRK={watch:'whip',qua:'iris',clock:'dive',dipper:'iris',parent:'whip',speed:'streak',plane:'dive',race:'whip',moon:'iris',ask:'streak',end:'dive'};
window.BND=BND;window.TRK=TRK;
function A(id){for(var i=0;i<BND.length;i++)if(BND[i][0]===id)return BND[i][1]}
function B(id){for(var i=0;i<BND.length;i++)if(BND[i][0]===id)return i+1<BND.length?BND[i+1][1]:DUR}
/* ===== 1. HOOK — shot 01 ===== */
(function(){var o=addScene({id:'hook',clip:'s01',c0:2.4,kb:[1.0,1.1],kbo:'72% 55%'});var w=o.w;o.cv=mkClip(w);shadeEl(w,'background:linear-gradient(180deg,rgba(5,9,20,.82) 0%,rgba(5,9,20,.35) 34%,rgba(5,9,20,0) 55%,rgba(5,9,20,.3) 100%)');
  var eb=eyebrow(w,'// 4 जनवरी 2027 · सुबह से पहले',252);
  var h=head(w,['नए साल की','पहली <span class="ember">बारिश</span> —','आसमान से।'],318,124,C.frost);
  var d=E(w,'mono nw','left:150px;top:742px;font-size:26px;color:#b9c8dc;text-shadow:0 2px 8px #000','AI क्लिप · सांकेतिक');var k80=E(w,'rz nw ember','left:150px;top:860px;font-size:260px;line-height:1;text-shadow:0 6px 24px rgba(0,0,0,.7)','80');var k80b=E(w,'a','left:150px;top:1140px;width:768px;font-size:40px;line-height:1.25;font-weight:700;color:#e8f0ff;font-family:NotoDev,sans-serif;text-shadow:0 3px 12px #000','तक टूटते तारे · हर घंटे · 4 जनवरी');
  o.upd=function(t,L){setO(eb,1);h.style.transform='translateY('+(-10*u(L,0,3)).toFixed(1)+'px)';}})();
/* ===== 2. WATCHER — shot 02 ===== */
(function(){var o=addScene({id:'watch',clip:'s02',c0:.6,kb:[1.0,1.08],kbo:'50% 70%'});var w=o.w;o.cv=mkClip(w);shadeEl(w,'background:linear-gradient(180deg,rgba(5,9,20,.78) 0%,rgba(5,9,20,.15) 40%,rgba(5,9,20,0) 70%)');
  var eb=eyebrow(w,'// छत पर, चादर बिछाकर, आँखें ऊपर',252);
  var big=E(w,'rz nw ember','left:150px;top:300px;font-size:250px;line-height:1','80');
  var sub=E(w,'rz','left:150px;top:560px;font-size:64px;color:'+C.frost,'तक टूटते तारे<br>प्रति घंटा');sub.style.lineHeight='1.15';
  var c1=chip(w,'4 JAN · सोमवार',C.ice,500,330,28);
  var tg=tagEl(w,'AI क्लिप · सांकेतिक',150,742);
  var ta=Wc('g1','अस्सी');ev(ta,'stamp');
  o.upd=function(t,L){var x=pop(big,t,ta-.05,.45);if(x>0)big.style.transformOrigin='0 60%';rise(sub,t,ta+.15,.4);pop(c1,t,ta+.25,.35);c1.style.transformOrigin='0 50%'}})();
/* ===== 3. QUADRANTIDS + ZHR DIAL — shot 03 ===== */
(function(){var o=addScene({id:'qua',clip:'s03',c0:.3,kb:[1.0,1.07],kbo:'50% 40%'});var w=o.w;o.cv=mkClip(w);var sh=shadeEl(w,'background:rgba(5,9,20,.46)');
  var pa=Wc('g2','अस्सी')-.08,ts=pa;
  var A1=E(w,'a','left:0;top:0;width:1080px;height:1920px');var B1=E(w,'a','left:0;top:0;width:1080px;height:1920px');
  var eb1=eyebrow(A1,'// साल का पहला बड़ा शो',252);var h1=head(A1,['क्वाड्रैंटिड्स'],330,118,C.frost);
  var s1=E(A1,'mono ice nw','left:150px;top:470px;font-size:30px','QUADRANTIDS · QUA');var s2=E(A1,'rz nw','left:150px;top:540px;font-size:54px;color:#ffd9bd','साल की पहली बड़ी उल्का वर्षा');fitW(s2,768,30);
  var tn=E(A1,'mono nw','left:150px;top:640px;font-size:23px;color:#b9c8dc;text-shadow:0 2px 8px #000','नाम: Quadrans Muralis, 1795 के तारामंडल से');var tn2=E(A1,'mono nw','left:150px;top:680px;font-size:23px;color:#b9c8dc;text-shadow:0 2px 8px #000','(1922 की आधिकारिक सूची में नहीं, नाम रह गया)');
  var eb2=eyebrow(B1,'// एक घंटे का हिसाब, आदर्श आसमान',252);
  var cx=534,cy=720,r=200;var tr=ticksRing(B1,cx,cy,r,80,C.ember,22,10);
  var ring=S(tr.svg,'circle',{cx:0,cy:0,r:r-14,fill:'rgba(5,9,20,.55)',stroke:'rgba(127,216,255,.5)','stroke-width':2});tr.svg.insertBefore(ring,tr.svg.firstChild);
  var n80=E(B1,'rz nw ember','left:'+(cx-150)+'px;top:'+(cy-112)+'px;width:300px;text-align:center;font-size:190px;line-height:1','80');
  var u1=E(B1,'mono nw','left:'+(cx-150)+'px;top:'+(cy+80)+'px;width:300px;text-align:center;font-size:25px;color:'+C.ice,'तारे / घंटा · ZHR');
  var per=E(B1,'rz nw','left:150px;top:1010px;width:768px;text-align:center;font-size:72px;color:'+C.ember,'हर 45 सेकंड में एक');fitW(per,768,30);
  var cav=chip(B1,'⚠ यह आदर्श दर है · असल में कम',C.lemon,150,1132,27);var cav2=E(B1,'mono nw lemon','left:150px;top:1198px;font-size:28px;text-shadow:0 2px 8px #000','AMS: अँधेरे आसमान में ≈ 25 प्रति घंटा');
  var t45=Wc('g2','पैंतालीस'),tas=Wc('g2','असल');ev(t45,'stamp');ev(tas,'warn');
  for(var i=0;i<80;i++)ev(pa+.1+i*0.012,'tick',i%10===0?1:.4);
  o.upd=function(t,L){var inB=t>=ts;A1.style.display=inB?'none':'block';B1.style.display=inB?'block':'none';
    if(!inB){var x=u(t,A(o.id),.4);h1.style.opacity=clamp(x*3,0,1);h1.style.transform='translateX('+((1-eo(x))*-60)+'px)';rise(s1,t,A(o.id)+.1,.4);rise(s2,t,A(o.id)+.25,.45);rise(tn,t,A(o.id)+.9,.4);rise(tn2,t,A(o.id)+1.05,.4)}
    else{var f=u(t,pa+.1,.95);tr.els.forEach(function(e,i){var on=f>=i/80;e.setAttribute('stroke',on?C.ember:'rgba(127,216,255,.35)');e.setAttribute('opacity',on?1:.8)});
      var shown=Math.round(80*eo(u(t,pa,.8)));n80.textContent=shown;pop(per,t,t45-.1,.4);pop(cav,t,tas-.05,.35);cav.style.transformOrigin='0 50%';rise(cav2,t,tas+.25,.4)}}})();
/* ===== 4. CLOCK + NIGHT RULER — shot 05 (blurred mood shot, drawn dial) ===== */
(function(){var o=addScene({id:'clock',clip:'s05',c0:.5,kb:[1.05,1.12],kbo:'40% 60%'});var w=o.w;o.cv=mkClip(w);o.cv.style.filter='blur(11px) brightness(.55)';shadeEl(w,'background:rgba(5,9,20,.4)');
  var pb=Wc('g3','देखना')-.12;var P1=E(w,'a','left:0;top:0;width:1080px;height:1920px'),P2=E(w,'a','left:0;top:0;width:1080px;height:1920px');
  var eb1=eyebrow(P1,'// पीक का वक़्त, भारत में',252);
  var cx=534,cy=640,r=240;var cs=S(P1,'svg',{width:2*r+60,height:2*r+60,viewBox:(-r-30)+' '+(-r-30)+' '+(2*r+60)+' '+(2*r+60)});cs.style.cssText='position:absolute;left:'+(cx-r-30)+'px;top:'+(cy-r-30)+'px';
  S(cs,'circle',{cx:0,cy:0,r:r,fill:'rgba(5,9,20,.78)',stroke:C.ice,'stroke-width':5});
  for(var i=0;i<60;i++){var a=i/60*Math.PI*2-Math.PI/2,mj=i%5===0;S(cs,'line',{x1:Math.cos(a)*(r-10),y1:Math.sin(a)*(r-10),x2:Math.cos(a)*(r-(mj?34:20)),y2:Math.sin(a)*(r-(mj?34:20)),stroke:mj?'#e8f0ff':'rgba(200,220,255,.5)','stroke-width':mj?5:2.5,'stroke-linecap':'round'})}
  var sunA=S(cs,'path',{d:'',fill:'rgba(255,209,102,.30)'});
  var hh=S(cs,'line',{x1:0,y1:0,x2:0,y2:-r*.52,stroke:C.frost,'stroke-width':12,'stroke-linecap':'round'});var mh=S(cs,'line',{x1:0,y1:0,x2:0,y2:-r*.8,stroke:C.ember,'stroke-width':8,'stroke-linecap':'round'});S(cs,'circle',{cx:0,cy:0,r:12,fill:C.ember});
  var rd=E(P1,'rz nw ember','left:150px;top:960px;width:768px;text-align:center;font-size:140px;line-height:1','8:55');
  var rd2=E(P1,'mono nw','left:150px;top:1112px;width:768px;text-align:center;font-size:28px;color:'+C.frost,'IST · ±2.5 घंटे · IMO अनुमान');
  var sun=chip(P1,'☀ सूरज: 7:14 (दिल्ली)',C.lemon,150,1160,26);
  var tg1=tagEl(P1,'AI क्लिप · घड़ी = आरेख · असली घड़ी धुंधली',150,1214);
  var tsun=Wc('g3','सूरज');ev(tsun,'stamp');
  /* phase 2: big ruler */
  var eb2=eyebrow(P2,'// जागने की खिड़की',252);
  var rx0=150,RW=768,ry=640;function RX(h){return rx0+RW*h/9}
  var rs=S(P2,'svg',{width:1080,height:700,viewBox:'0 0 1080 700'});rs.style.cssText='position:absolute;left:0;top:380px';
  var win=S(rs,'rect',{x:RX(3.5),y:200,width:0,height:150,fill:'rgba(127,216,255,.30)',stroke:C.ice,'stroke-width':3});
  S(rs,'line',{x1:rx0,y1:275,x2:rx0+RW,y2:275,stroke:'rgba(220,235,255,.8)','stroke-width':4});
  for(var h=0;h<=9;h++){S(rs,'line',{x1:RX(h),y1:255,x2:RX(h),y2:295,stroke:'rgba(220,235,255,.9)','stroke-width':3});var tx=S(rs,'text',{x:RX(h),y:340,fill:'#cfdbee','font-size':26,'text-anchor':(h==0?'start':(h==9?'end':'middle')),'font-family':'Plex','font-weight':600});tx.textContent=(h<10?'0':'')+h+':00'===''?'':(h<10?'0'+h:h)}
  var tmk=S(rs,'text',{x:rx0,y:140,fill:C.ice,'font-size':24,'font-family':'Plex','font-weight':600});tmk.textContent='रात → सुबह (IST, 4 जनवरी)';
  var sunm=S(rs,'path',{d:'M'+RX(7.233)+' 250 l16 -26 l-32 0 z',fill:C.lemon});var sunt=S(rs,'text',{x:RX(7.233)+4,y:222,fill:C.lemon,'font-size':24,'text-anchor':'middle','font-family':'Plex','font-weight':600});sunt.textContent='सूरज 7:14';
  var pkm=S(rs,'path',{d:'M'+RX(8.917)+' 238 l18 18 l-18 18 l-18 -18 z',fill:C.ember});var pkt=S(rs,'text',{x:RX(8.917)+8,y:178,fill:C.ember,'font-size':26,'text-anchor':'end','font-family':'Plex','font-weight':600});pkt.textContent='पीक 8:55';
  var big2=E(P2,'rz nw ice','left:150px;top:830px;width:768px;text-align:center;font-size:150px;line-height:1','3:30 → 5:45');var big2b=E(P2,'mono nw','left:150px;top:990px;width:768px;text-align:center;font-size:29px;color:'+C.frost,'2 घंटे 15 मिनट की खिड़की · सुबह सूरज से पहले');
  var c2=chip(P2,'बुधवार नहीं · सोमवार की भोर',C.ice,150,1090,25);c2.style.display='none';
  var tw=Wc('g3','साढ़े'),tw2=Wc('g3','पौने');ev(tw,'stamp');
  o.upd=function(t,L){var inB=t>=pb;P1.style.display=inB?'none':'block';P2.style.display=inB?'block':'none';hudAlpha=inB?.25:.9;
    if(!inB){var a=u(t,A(o.id)+.1,pb-A(o.id)-.2);var mm=mix(30,55,eio(a)),hr=mix(3.5,8.9167,eio(a));hh.setAttribute('transform','rotate('+((hr%12)*30)+')');mh.setAttribute('transform','rotate('+((hr%1)*360)+')');
      var ang=(7.233%12)*30;sunA.setAttribute('d','M0 0 L0 '+(-r+16)+' A'+(r-16)+' '+(r-16)+' 0 0 1 '+((r-16)*Math.sin(ang*Math.PI/180)).toFixed(1)+' '+(-(r-16)*Math.cos(ang*Math.PI/180)).toFixed(1)+' Z');sunA.setAttribute('opacity',u(t,tsun-.2,.5)*.9);
      rise(rd,t,A(o.id)+.2,.45);rise(rd2,t,A(o.id)+.45,.4);pop(sun,t,tsun-.05,.35);sun.style.transformOrigin='0 50%';rise(tg1,t,A(o.id)+.1,.3)}
    else{win.setAttribute('width',(RX(5.75)-RX(3.5))*eo(u(t,tw-.1,1.0)));pop(big2,t,tw-.05,.5);rise(big2b,t,tw+.3,.4)}}})();
/* ===== 5. DIPPER + RADIANT — shot 07 ===== */
(function(){var o=addScene({id:'dipper',clip:'s07',c0:.5,kb:[1.0,1.06],kbo:'50% 35%'});var w=o.w;o.cv=mkClip(w);tagEl(w,'AI क्लिप · सांकेतिक',150,1252);o.cv.style.filter='brightness(.62) blur(1px)';shadeEl(w,'background:rgba(5,9,20,.55)');
  var pb=Wc('g4','आधी')-.12;var P1=E(w,'a','left:0;top:0;width:1080px;height:1920px'),P2=E(w,'a','left:0;top:0;width:1080px;height:1920px');
  var eb1=eyebrow(P1,'// ये तारे कहाँ से निकलते हैं',252);
  var ST=[['Dubhe',11.06,61.75],['Merak',11.03,56.38],['Phecda',11.90,53.69],['Megrez',12.26,57.03],['Alioth',12.90,55.96],['Mizar',13.40,54.93],['Alkaid',13.79,49.31]];
  function PX(ra,dec){return [170+(-(ra-12.4)*8.39+24.6)*19,120+(61.75-dec)*19]}
  var cs=S(P1,'svg',{width:1080,height:700,viewBox:'0 0 1080 700'});cs.style.cssText='position:absolute;left:0;top:330px';
  var pts=ST.map(function(s){return PX(s[1],s[2])});
  var order=[0,1,2,3,0],hand=[3,4,5,6];var lines=[];
  function ln(a,b){var l=S(cs,'line',{x1:pts[a][0],y1:pts[a][1],x2:pts[b][0],y2:pts[b][1],stroke:C.ice,'stroke-width':3,opacity:.0});lines.push(l)}
  ln(0,1);ln(1,2);ln(2,3);ln(3,0);ln(3,4);ln(4,5);ln(5,6);
  var dots=pts.map(function(p,i){return S(cs,'circle',{cx:p[0],cy:p[1],r:9,fill:'#fff',opacity:0})});
  var labs=pts.map(function(p,i){var t=S(cs,'text',{x:p[0],y:p[1]-18,fill:'#a9bbd3','font-size':21,'text-anchor':'middle','font-family':'Plex','font-weight':600});t.textContent=ST[i][0];t.setAttribute('opacity',0);return t});
  var rad=PX(15.33,49.5);
  var radR=S(cs,'circle',{cx:rad[0],cy:rad[1],r:12,fill:C.ember,opacity:0});var radP=S(cs,'circle',{cx:rad[0],cy:rad[1],r:12,fill:'none',stroke:C.ember,'stroke-width':3,opacity:0});
  var radT=S(cs,'text',{x:Math.max(rad[0]-30,165),y:rad[1]+58,fill:C.ember,'font-size':26,'text-anchor':'start','font-family':'Plex','font-weight':600});radT.textContent='रेडिएंट · Boötes';radT.setAttribute('opacity',0);
  var arrow=S(cs,'line',{x1:pts[6][0],y1:pts[6][1],x2:rad[0]+18,y2:rad[1]-2,stroke:C.ember,'stroke-width':3,'stroke-dasharray':'8 8',opacity:0});
  var big=E(P1,'rz nw','left:150px;top:900px;width:768px;text-align:center;font-size:92px;color:'+C.frost,'सप्तऋषि के पास');fitW(big,768,30);
  var tg=tagEl(P1,'आरेख · सप्तऋषि (Big Dipper) · क्लिप के तारे नक्शा नहीं हैं',150,1040);
  var tR=Wc('g4','रेडिएंट'),tS=Wc('g4','सप्तऋषि');ev(tS,'stamp');ev(tR,'stamp');
  /* phase 2 */
  var eb2=eyebrow(P2,'// रेडिएंट की ऊँचाई, दिल्ली से',252);
  var fx=S(P2,'svg',{width:1080,height:560,viewBox:'0 0 1080 560'});fx.style.cssText='position:absolute;left:0;top:300px';var fcx=534,fcy=230,rays=[];
  for(var i=0;i<16;i++){var a=-Math.PI/2+(i/16)*Math.PI*2+hash(i)*.2;rays.push([S(fx,'line',{x1:0,y1:0,x2:0,y2:0,stroke:C.ember,'stroke-width':3.5,'stroke-linecap':'round'}),a,hash(i+30)])}
  var core=S(fx,'circle',{cx:fcx,cy:fcy,r:13,fill:C.ember});var cT=S(fx,'text',{x:fcx,y:fcy+250,fill:C.frost,'font-size':25,'text-anchor':'middle','font-family':'Plex','font-weight':600});cT.textContent='सब एक बिंदु से निकलते दिखते हैं';
  var bars=[['2:30',17],['3:30',27],['5:30',46]],bEl=[];
  bars.forEach(function(b,i){var x=150+i*264;var g=E(P2,'a','left:'+x+'px;top:830px;width:240px;height:300px');var bar=E(g,'a','left:0;bottom:60px;width:240px;height:0;background:linear-gradient(180deg,'+C.ice+',rgba(127,216,255,.35));clip-path:polygon(0 8px,8px 0,100% 0,100% 100%,0 100%)');var v=E(g,'rz nw ice','left:0;width:240px;text-align:center;bottom:0;font-size:46px','');var lab=E(g,'mono nw','left:0;bottom:0;width:240px;text-align:center;font-size:26px;color:'+C.frost,'IST '+b[0]);bEl.push([g,bar,v,b[1],lab]);v.style.bottom='auto';v.style.top='0'});
  var cap2=E(P2,'mono nw','left:150px;top:1160px;width:768px;white-space:normal;line-height:1.3;font-size:27px;color:#b9c8dc;text-shadow:0 2px 8px #000','ऊँचाई ≈ 17° → 27° → 46° (हमारी गणना) · उत्तर-पूर्व');
  var tm=Wc('g4','आधी');ev(tm,'whoosh');
  o.upd=function(t,L){var inB=t>=pb;P1.style.display=inB?'none':'block';P2.style.display=inB?'block':'none';
    if(!inB){var tL=A(o.id)+.35;lines.forEach(function(l,i){l.setAttribute('opacity',(u(t,tL+i*.1,.25))*.9)});dots.forEach(function(d,i){d.setAttribute('opacity',u(t,tL-.15+i*.1,.2))});labs.forEach(function(d,i){d.setAttribute('opacity',u(t,tL+.2+i*.05,.3)*.85)});
      var rr=u(t,tR-.1,.4);radR.setAttribute('opacity',rr);radT.setAttribute('opacity',rr);arrow.setAttribute('opacity',rr*.9);var pz=(t*1.3)%1;radP.setAttribute('r',12+pz*40);radP.setAttribute('opacity',rr*(1-pz));
      rise(big,t,tS-.05,.45);rise(tg,t,A(o.id)+.1,.3)}
    else{rays.forEach(function(r){var ph=(t*.9+r[2])%1,l0=ph*150,l1=ph*150+60+110*ph;r[0].setAttribute('x1',fcx+Math.cos(r[1])*(14+l0));r[0].setAttribute('y1',fcy+Math.sin(r[1])*(14+l0));r[0].setAttribute('x2',fcx+Math.cos(r[1])*(14+l1));r[0].setAttribute('y2',fcy+Math.sin(r[1])*(14+l1));r[0].setAttribute('opacity',(1-ph)*.95)});
      bEl.forEach(function(b,i){var x=eo(u(t,pb+.3+i*.45,.7));b[1].style.height=(b[3]/50*200*x)+'px';b[2].textContent=Math.round(b[3]*x)+'°';b[2].style.top=(240-b[3]/50*200*x-64)+'px';b[2].style.opacity=clamp(x*3,0,1)});rise(cap2,t,pb+1.6,.4)}}})();
/* ===== 6. PARENT BODY — shot 09 (AI illustration, tagged) ===== */
(function(){var o=addScene({id:'parent',clip:'s09',c0:.4,kb:[1.0,1.05],kbo:'50% 50%'});var w=o.w;o.cv=mkClip(w);var sh=shadeEl(w,'background:linear-gradient(180deg,rgba(5,9,20,.7) 0%,rgba(5,9,20,.3) 45%,rgba(5,9,20,.55) 100%)');
  var pb=Wc('g5','उसकी')-.12;var P1=E(w,'a','left:0;top:0;width:1080px;height:1920px'),P2=E(w,'a','left:0;top:0;width:1080px;height:1920px');
  var eb1=eyebrow(P1,'// इन कणों का स्रोत',252);var nm=head(P1,['2003 EH<span style="font-size:.6em;vertical-align:-.15em">1</span>'],320,170,C.frost);
  var ch=chip(P1,'क्षुद्रग्रह · खोज: 6 मार्च 2003',C.ice,150,540,27);
  var cm=E(P1,'a','left:150px;top:640px;width:768px');var ccard=chip(cm,'माना जाता है: कभी धूमकेतु था',C.ember,0,0,30);
  var tg=tagEl(P1,'सांकेतिक: कलाकार की कल्पना · 2003 EH1 की तस्वीर नहीं',150,1060);
  var tM=Wc('g5','माना');ev(tM,'stamp');
  var eb2=eyebrow(P2,'// हर जनवरी की मुलाक़ात',252);var os=S(P2,'svg',{width:1080,height:760,viewBox:'0 0 1080 760'});os.style.cssText='position:absolute;left:0;top:330px';
  var ox=534,oy=360,er=210;
  S(os,'circle',{cx:ox,cy:oy,r:er,fill:'none',stroke:'rgba(127,216,255,.65)','stroke-width':3});
  var ea=S(os,'ellipse',{cx:ox-70,cy:oy+10,rx:330,ry:150,fill:'none',stroke:'rgba(255,138,61,.7)','stroke-width':3,'stroke-dasharray':'3 9',transform:'rotate(-12 '+(ox-70)+' '+(oy+10)+')'});
  S(os,'circle',{cx:ox,cy:oy,r:26,fill:C.lemon});var sT=S(os,'text',{x:ox,y:oy+64,fill:C.lemon,'font-size':22,'text-anchor':'middle','font-family':'Plex','font-weight':600});sT.textContent='सूरज';
  var dust=[];for(var i=0;i<60;i++)dust.push(S(os,'circle',{cx:0,cy:0,r:3.2,fill:C.ember}));
  var astro=S(os,'circle',{cx:0,cy:0,r:9,fill:C.frost});var earth=S(os,'circle',{cx:0,cy:0,r:12,fill:C.ice});var eT=S(os,'text',{x:0,y:0,fill:C.ice,'font-size':24,'font-family':'Plex','font-weight':600,'text-anchor':'middle'});eT.textContent='धरती';var aT=S(os,'text',{x:0,y:0,fill:C.ember,'font-size':23,'font-family':'Plex','font-weight':600,'text-anchor':'middle'});aT.textContent='2003 EH1';
  function eP(a){var th=a,cr=Math.cos(-12*Math.PI/180),sr=Math.sin(-12*Math.PI/180),x=330*Math.cos(th),y=150*Math.sin(th);return [ox-70+x*cr-y*sr,oy+10+x*sr+y*cr]}
  var cap2=E(P2,'mono nw','left:150px;top:1120px;font-size:24px;color:'+C.frost,'हर जनवरी धरती इस धूल की पट्टी से गुज़रती है');var tg2=tagEl(P2,'आरेख सांकेतिक · पैमाने पर नहीं',150,1170);var tgA=tagEl(P2,'पृष्ठभूमि: AI चित्र · 2003 EH1 की तस्वीर नहीं',150,1228);
  o.upd=function(t,L){var inB=t>=pb;P1.style.display=inB?'none':'block';P2.style.display=inB?'block':'none';
    if(!inB){var x=u(t,A(o.id),.4);nm.style.opacity=clamp(x*3,0,1);nm.style.transform='translateY('+((1-eo(x))*30)+'px)';pop(ch,t,A(o.id)+.5,.35);ch.style.transformOrigin='0 50%';pop(ccard,t,tM-.1,.4);ccard.style.transformOrigin='0 50%';rise(tg,t,A(o.id)+.1,.3)}
    else{var T=t-pb;for(var i=0;i<60;i++){var a=(i/60)*Math.PI*2+.15*Math.sin(T*.4)*0+T*.12*(.4+hash(i)*.2);var p=eP(a);dust[i].setAttribute('cx',p[0]);dust[i].setAttribute('cy',p[1]);dust[i].setAttribute('opacity',.35+.55*hash(i+7))}
      var aa=T*.45+1.1;var ap=eP(aa);astro.setAttribute('cx',ap[0]);astro.setAttribute('cy',ap[1]);aT.setAttribute('x',ap[0]);aT.setAttribute('y',ap[1]-18);
      var ea_=T*.35+2.1;var ex=ox+er*Math.cos(ea_),ey=oy+er*Math.sin(ea_);earth.setAttribute('cx',ex);earth.setAttribute('cy',ey);eT.setAttribute('x',ex);eT.setAttribute('y',ey+34);
      rise(cap2,t,pb+.5,.4);rise(tg2,t,pb+.3,.4);rise(tgA,t,pb,.2)}}})();
/* ===== 7. SPEED ODOMETER — shot 15 in an eyepiece window ===== */
(function(){var o=addScene({id:'speed',clip:'s15',c0:.8,kb:null});var w=o.w;shadeEl(w,'background:radial-gradient(ellipse at 50% 38%,rgba(11,26,56,.0),rgba(5,9,20,.55))');
  var eb=eyebrow(w,'// एक कण की रफ़्तार',252);var wc=winClip(w,534,560,380,.3,C.ember);o.cv=wc.cv;var tr=ticksRing(w,534,560,212,72,C.ember,16,6);
  var tg=tagEl(w,'AI क्लिप · सांकेतिक',150,1196);
  var v1=E(w,'rz nw ember','left:150px;top:880px;width:768px;text-align:center;font-size:170px;line-height:1','0');var u1=E(w,'mono nw','left:150px;top:1050px;width:768px;text-align:center;font-size:32px;color:'+C.frost,'किलोमीटर प्रति सेकंड');
  var mulT=E(w,'mono nw ice','left:150px;top:1130px;width:768px;text-align:center;font-size:30px','× 3,600 सेकंड = एक घंटा');
  var v2=E(w,'rz nw ember','left:150px;top:880px;width:768px;text-align:center;font-size:150px;line-height:1','');var u2=E(w,'mono nw','left:150px;top:1050px;width:768px;text-align:center;font-size:32px;color:'+C.frost,'किलोमीटर प्रति घंटा');
  var pb=Wc('g6','यानी')-.1,t41=Wc('g6','इकतालीस');ev(t41,'stamp');ev(pb,'rise');
  o.upd=function(t,L){var inB=t>=pb;var a0=A(o.id);var c1=eo(u(t,a0+.1,Math.max(.5,t41-a0-.1)));v1.textContent=String(Math.round(41*c1));
    v1.style.display=inB?'none':'block';u1.style.display=inB?'none':'block';mulT.style.display='none';v2.style.display=inB?'block':'none';u2.style.display=inB?'block':'none';
    if(!inB){setO(v1,1);rise(u1,t,a0+.4,.4)}else{var c2=eo(u(t,pb,1.3));v2.textContent=fmt(147600*c2);rise(u2,t,pb+.2,.4);mulT.style.display='block';mulT.style.top='826px';mulT.style.opacity=u(t,pb,.4);v2.style.top='880px'}
    var spin=t*.6;tr.els.forEach(function(e,i){var on=((i/72-spin)%1+1)%1<.18;e.setAttribute('opacity',on?1:.45)});wc.d.style.transform='scale('+(1+.03*Math.sin(t*1.3))+')'}})();
/* ===== 8. PLANE + LOG BAR RACE — shot 12 ===== */
(function(){var o=addScene({id:'plane',clip:'s12',c0:.7,kb:[1.0,1.07],kbo:'50% 45%'});var w=o.w;o.cv=mkClip(w);var sh=shadeEl(w,'background:rgba(5,9,20,.28)');
  var pb=Wc('g7','ये')-.12;var P1=E(w,'a','left:0;top:0;width:1080px;height:1920px'),P2=E(w,'a','left:0;top:0;width:1080px;height:1920px');
  var eb1=eyebrow(P1,'// तुलना के लिए: हवाई जहाज़',252);var big=head(P1,['जहाज़'],330,150,C.frost);var c1=chip(P1,'≈ 900 KM/H · उड़ान की रफ़्तार',C.steel,150,520,27);var tg=tagEl(P1,'AI क्लिप · सांकेतिक',150,760);
  var tj=Wc('g7','नौ');ev(tj,'stamp');
  var dim=E(P2,'a','left:0;top:0;width:1080px;height:1920px;background:rgba(5,9,20,.72)');
  var eb2=eyebrow(P2,'// 164 गुना, लॉग-पैमाने पर',252);
  var gx=172,gw=746;function LX(v){return gx+gw*(Math.log10(v)-2)/(5.3-2)}
  var svg=S(P2,'svg',{width:1080,height:760,viewBox:'0 0 1080 760'});svg.style.cssText='position:absolute;left:0;top:330px';
  [[100,'100'],[1000,'1,000'],[10000,'10,000'],[100000,'1,00,000']].forEach(function(a){S(svg,'line',{x1:LX(a[0]),y1:90,x2:LX(a[0]),y2:520,stroke:'rgba(200,220,255,.28)','stroke-width':2,'stroke-dasharray':'4 8'});var tx=S(svg,'text',{x:LX(a[0]),y:560,fill:'#cfdbee','font-size':24,'text-anchor':'middle','font-family':'Plex','font-weight':600});tx.textContent=a[1]});
  var lab1=S(svg,'text',{x:gx,y:96,fill:C.steel,'font-size':30,'font-family':'Plex','font-weight':600});lab1.textContent='जहाज़ · 900';var bp=S(svg,'rect',{x:gx,y:116,width:0,height:70,fill:C.steel});
  var lab2=S(svg,'text',{x:gx,y:276,fill:C.ember,'font-size':30,'font-family':'Plex','font-weight':600});lab2.textContent='उल्का-कण · 147,600';var bm=S(svg,'rect',{x:gx,y:296,width:0,height:70,fill:C.ember});
  var ax=E(P2,'mono nw ice','left:150px;top:910px;font-size:25px','किलोमीटर प्रति घंटा · हर खाना = 10 गुना');
  var st=E(P2,'a','left:560px;top:960px;padding:6px 26px;border:6px solid '+C.ember+';transform:rotate(-5deg)');E(st,'rz nw ember','font-size:150px;line-height:1','164×');
  var nt=E(P2,'mono nw lemon','left:150px;top:1180px;font-size:23px;text-shadow:0 2px 8px #000','सीधे पैमाने पर जहाज़ की पट्टी = 0.6 %');
  var tb=Wc('g7','एक'),tb2=Wc('g7','एक',2);ev(pb,'whoosh');ev(tb2,'stamp');
  o.upd=function(t,L){var inB=t>=pb;P1.style.display=inB?'none':'block';P2.style.display=inB?'block':'none';
    if(!inB){var x=u(t,A(o.id),.4);big.style.opacity=clamp(x*3,0,1);big.style.transform='translateY('+((1-eo(x))*26)+'px)';pop(c1,t,tj-.1,.35);c1.style.transformOrigin='0 50%';rise(tg,t,A(o.id)+.1,.3)}
    else{var a=eo(u(t,pb+.1,.7));bp.setAttribute('width',(LX(900)-gx)*a);var m=eo(u(t,pb+.7,Math.max(.7,tb2-pb-.7)));bm.setAttribute('width',(LX(147600)-gx)*m);
      var s=pop(st,t,tb2-.05,.4);st.style.transformOrigin='50% 50%';if(s>0)st.style.transform='rotate(-5deg) scale('+mix(1.6,1,eo(u(t,tb2-.05,.25))).toFixed(3)+')';rise(nt,t,tb2+.4,.4);rise(ax,t,pb+.3,.4)}}})();
/* ===== 9. DELHI → MUMBAI RACE + BLINK — shot 14 in an eyepiece window ===== */
(function(){var o=addScene({id:'race',clip:'s14',c0:.5,kb:null});var w=o.w;
  var pb=Wc('g8','पलक')-.12;var P1=E(w,'a','left:0;top:0;width:1080px;height:1920px'),P2=E(w,'a','left:0;top:0;width:1080px;height:1920px');
  var eb1=eyebrow(P1,'// दिल्ली → मुंबई, 1,150 km',252);var wc=winClip(P1,534,520,360,.35,C.ice);o.cv=wc.cv;var tg=tagEl(P1,'AI क्लिप · सांकेतिक',660,470);
  var lx0=190,lx1=878;function LXr(f){return lx0+(lx1-lx0)*f}
  var rs=S(P1,'svg',{width:1080,height:560,viewBox:'0 0 1080 560'});rs.style.cssText='position:absolute;left:0;top:760px';
  var dl=S(rs,'text',{x:lx0,y:34,fill:C.frost,'font-size':28,'text-anchor':'middle','font-family':'NotoDev','font-weight':700});dl.textContent='दिल्ली';var mb=S(rs,'text',{x:lx1,y:34,fill:C.frost,'font-size':28,'text-anchor':'middle','font-family':'NotoDev','font-weight':700});mb.textContent='मुंबई';
  S(rs,'line',{x1:lx0,y1:130,x2:lx1,y2:130,stroke:'rgba(159,178,200,.6)','stroke-width':4,'stroke-dasharray':'6 8'});S(rs,'line',{x1:lx0,y1:250,x2:lx1,y2:250,stroke:'rgba(255,138,61,.55)','stroke-width':4,'stroke-dasharray':'6 8'});
  var pl=S(rs,'text',{x:lx0-40,y:96,fill:C.steel,'font-size':26,'font-family':'Plex','font-weight':600});pl.textContent='जहाज़ · 900 km/h';var ml=S(rs,'text',{x:lx0-40,y:216,fill:C.ember,'font-size':26,'font-family':'Plex','font-weight':600});ml.textContent='उल्का-कण · 41 km/s';
  var pd=S(rs,'circle',{cx:lx0,cy:130,r:13,fill:C.steel});var md=S(rs,'circle',{cx:lx0,cy:250,r:13,fill:C.ember});var mtail=S(rs,'line',{x1:lx0,y1:250,x2:lx0,y2:250,stroke:C.ember,'stroke-width':8,'stroke-linecap':'round',opacity:.7});
  var clk=E(P1,'mono nw','left:150px;top:1112px;font-size:30px;color:'+C.frost,'घड़ी 00:00 · 10× तेज़ दिखाई गई');
  var rp=E(P1,'rz nw ember','left:150px;top:1160px;font-size:60px;opacity:0','28 सेकंड');var rpp=E(P1,'mono nw steel','left:470px;top:1190px;font-size:25px','जहाज़: 77 मिनट (1,150 ÷ 900)');
  var ta=Wc('g8','अट्ठाईस'),tb=Wc('g8','सवा');ev(ta,'stamp');
  var eb2=eyebrow(P2,'// एक पलक झपकते',252);var ey=S(P2,'svg',{width:300,height:150,viewBox:'0 0 300 150'});ey.style.cssText='position:absolute;left:150px;top:320px';var lid=S(ey,'path',{d:'',fill:'none',stroke:C.ice,'stroke-width':8,'stroke-linecap':'round'});var iris=S(ey,'circle',{cx:150,cy:75,r:26,fill:C.ice});
  var big=E(P2,'rz nw ember','left:150px;top:440px;font-size:168px;line-height:1','12 km');var sm=E(P2,'mono nw','left:150px;top:690px;font-size:30px;color:'+C.frost,'0.3 सेकंड × 41 km/s');var bk=E(P2,'a','left:150px;top:990px;width:768px;height:56px;background:linear-gradient(90deg,#ff8a3d,#ffb26a);transform-origin:0 50%;opacity:0');var bkl=E(P2,'mono nw','left:150px;top:1054px;font-size:28px;color:'+C.ember+';opacity:0','कण · 0.3 सेकंड में 12 km');var bj=E(P2,'a','left:150px;top:1116px;width:768px;height:56px;background:#9fb2c8;transform-origin:0 50%;opacity:0');var bjl=E(P2,'mono nw','left:150px;top:1180px;font-size:28px;color:'+C.steel+';opacity:0','जहाज़ · ≈ 48 सेकंड में 12 km');var sm2=E(P2,'a','left:150px;top:790px;width:520px;font-size:36px;line-height:1.3;color:'+C.steel,'जहाज़ को उतनी दूरी में<br><span class="rz" style="font-size:92px;color:#e8f0ff">≈ 48 सेकंड</span>');
  var rl=S(P2,'svg',{width:300,height:600,viewBox:'0 0 300 600'});rl.style.cssText='position:absolute;left:668px;top:420px';
  var ry0=560,pk=44;function RY(km){return ry0-km*pk}
  S(rl,'line',{x1:40,y1:ry0,x2:40,y2:RY(12),stroke:'rgba(200,220,255,.4)','stroke-width':2});
  var bar=S(rl,'rect',{x:30,y:ry0,width:22,height:0,fill:C.ember});
  [[8.849,'एवरेस्ट 8.8 km',C.frost],[11,'जहाज़ ≈ 11 km',C.steel]].forEach(function(m,i){S(rl,'line',{x1:40,y1:RY(m[0]),x2:70,y2:RY(m[0]),stroke:m[2],'stroke-width':3});var tx=S(rl,'text',{x:78,y:RY(m[0])+7+(i?-6:8),fill:m[2],'font-size':22,'font-family':'Plex','font-weight':600});tx.textContent=m[1]});
  var cap2=E(P2,'mono nw lemon','left:150px;top:1244px;font-size:26px;text-shadow:0 2px 8px #000','पलक ≈ 0.3 s (अनुमान) · ऊँचाई पैमाने पर');
  o.upd=function(t,L){var inB=t>=pb;P1.style.display=inB?'none':'block';P2.style.display=inB?'block':'none';
    if(!inB){var Td=Math.max(1.6,ta-(A(o.id)+.35));var T=u(t,ta-Td,Td);var fac=Math.round(28/Td);var f=T;md.setAttribute('cx',LXr(f));mtail.setAttribute('x2',LXr(f));mtail.setAttribute('x1',LXr(Math.max(0,f-.22)));pd.setAttribute('cx',LXr(f*28*900/3600/1150));
      var secs=Math.round(28*T);clk.textContent='घड़ी 00:'+(secs<10?'0':'')+secs+' · असल से '+fac+'× तेज़ दिखाई';rp.style.opacity=u(t,ta-.05,.3);rp.style.transform='scale('+mix(1.4,1,eo(u(t,ta-.05,.3)))+')';rp.style.transformOrigin='0 50%';rise(rpp,t,tb-.1,.4);rise(tg,t,A(o.id)+.1,.3)}
    else{var k=(t-pb);var bl=Math.max(0,1-Math.abs(((k*1.1)%1)-.5)*8);var op=24*(1-.9*bl)+4;lid.setAttribute('d','M10 75 Q150 '+(75-85*(1-bl))+' 290 75 Q150 '+(75+85*(1-bl))+' 10 75');iris.setAttribute('r',26*(1-bl*.9));
      bar.setAttribute('height',(ry0-RY(12))*eo(u(t,pb+.1,.9)));bar.setAttribute('y',ry0-(ry0-RY(12))*eo(u(t,pb+.1,.9)));rise(big,t,pb+.1,.45);rise(sm,t,pb+.4,.4);rise(sm2,t,pb+.8,.4);bk.style.opacity=clamp(u(t,pb+.45,.3)*3,0,1);bk.style.transform='scaleX('+eo(u(t,pb+.45,.25))+')';bkl.style.opacity=u(t,pb+.55,.3);bj.style.opacity=clamp(u(t,pb+.3,.3)*3,0,1)*.85;bj.style.transform='scaleX('+eo(u(t,pb+.4,.7))+')';bjl.style.opacity=u(t,pb+.4,.3);rise(cap2,t,pb+1.2,.4)}}})();
/* ===== 10. MOON — shot 20 ===== */
(function(){var o=addScene({id:'moon',clip:'s20',c0:.4,kb:[1.0,1.06],kbo:'50% 55%'});var w=o.w;o.cv=mkClip(w);tagEl(w,'AI क्लिप · सांकेतिक',150,1236);shadeEl(w,'background:linear-gradient(180deg,rgba(5,9,20,.78) 0%,rgba(5,9,20,.2) 36%,rgba(5,9,20,0) 55%)');
  var eb=eyebrow(w,'// चाँदनी की बाधा, इस बार लगभग नहीं',252);var big=E(w,'rz nw','left:150px;top:310px;font-size:150px;line-height:1;color:'+C.frost,'12 <span style="font-size:.6em">%</span>');
  var ms=S(w,'svg',{width:200,height:200,viewBox:'-100 -100 200 200'});ms.style.cssText='position:absolute;left:690px;top:300px';S(ms,'circle',{cx:0,cy:0,r:80,fill:'rgba(127,216,255,.10)',stroke:'rgba(127,216,255,.45)','stroke-width':2});
  var k=.12,bb=80*(1-2*k);S(ms,'path',{d:'M0 -80 A80 80 0 0 0 0 80 A'+bb+' 80 0 0 1 0 -80 Z',fill:C.lemon});
  var l1=E(w,'mono nw','left:150px;top:490px;font-size:27px;color:'+C.frost,'घटता चाँद (waning crescent)');var l2=E(w,'mono nw lemon','left:150px;top:536px;font-size:28px;text-shadow:0 2px 8px #000','स्रोतों में 11–19 %');var l3=E(w,'mono nw ice','left:150px;top:580px;font-size:22px;text-shadow:0 2px 8px #000','');
  var t12=Wc('g9','बारह');ev(t12,'stamp');
  o.upd=function(t,L){rise(big,t,A(o.id)+.1,.45);var s=u(t,A(o.id)+.2,.5);ms.style.opacity=s;rise(l1,t,A(o.id)+.5,.4);rise(l2,t,A(o.id)+.8,.4);rise(l3,t,A(o.id)+1.1,.4)}})();
/* ===== 11. QUESTION + CAVEATS — shot 17 ===== */
(function(){var o=addScene({id:'ask',clip:'s17',c0:.2,kb:[1.0,1.06],kbo:'50% 40%'});var w=o.w;o.cv=mkClip(w);tagEl(w,'AI क्लिप · सांकेतिक',150,1236);shadeEl(w,'background:linear-gradient(180deg,rgba(5,9,20,.72) 0%,rgba(5,9,20,.5) 60%,rgba(5,9,20,.7) 100%)');
  var eb=eyebrow(w,'// 4 जनवरी की भोर का इम्तिहान',252);var q=head(w,['कभी टूटता तारा','देखा है?'],310,100,C.frost);
  var al=E(w,'a','left:150px;top:600px');var c4=chip(al,'⏰ सुबह 4 बजे उठेंगे?',C.ember,0,0,34);
  var ya=chip(w,'हाँ, उठूँगा',C.ice,150,720,30),na=chip(w,'नहीं, सोऊँगा',C.steel,422,720,30);
  var rows=[['उत्तर-पूर्व की ओर देखें · दूरबीन नहीं चाहिए',C.ice],['लेटकर, 20 मिनट आँखें अँधेरे में',C.ice],['मैदानों में जनवरी की धुंध रोड़ा बन सकती है',C.lemon],['पहाड़ बेहतर: लद्दाख · स्पीति · हिमाचल',C.lemon]],rEl=[];
  rows.forEach(function(r,i){var c=E(w,'a','left:150px;top:'+(830+i*92)+'px;width:768px;padding:14px 22px;background:rgba(5,9,20,.82);border-left:6px solid '+r[1]+';font-size:31px;line-height:1.25;color:#e8f0ff;font-family:NotoDev,sans-serif',r[0]);rEl.push(c)});
  var tc=Wc('g9','चार',2),tu=Wc('g9','उठेंगे');ev(tc,'stamp');ev(tu,'warn');
  o.upd=function(t,L){var a0=A(o.id);var x=u(t,a0,.45);q.style.opacity=clamp(x*3,0,1);q.style.transform='translateY('+((1-eo(x))*28)+'px)';pop(al.firstChild,t,tc-.1,.4);al.firstChild.style.transformOrigin='0 50%';al.style.display=t>=tc-.1?'block':'none';pop(ya,t,tc+.45,.35);ya.style.transformOrigin='0 50%';pop(na,t,tc+.6,.35);na.style.transformOrigin='0 50%';
    rEl.forEach(function(c,i){rise(c,t,a0+.55+i*.32,.4,22)})}})();
/* ===== 12. SEND + END CARD — shot 22 (loop echo) ===== */
(function(){var o=addScene({id:'end',clip:'s22',c0:.6,kb:[1.0,1.08],kbo:'70% 55%'});var w=o.w;o.cv=mkClip(w);var sh=shadeEl(w,'background:linear-gradient(180deg,rgba(5,9,20,.62) 0%,rgba(5,9,20,.4) 50%,rgba(5,9,20,.72) 100%)');
  var pb=Wc('g10','लाइक')-.15;var P1=E(w,'a','left:0;top:0;width:1080px;height:1920px'),P2=E(w,'a','left:0;top:0;width:1080px;height:1920px');tagEl(P1,'AI क्लिप · सांकेतिक',150,1236);
  var eb1=eyebrow(P1,'// उसे भेजिए, जो ऊपर देखता है',252);var hs=head(P1,['भेजिए उसे,','जो आसमान','देखता है'],320,108,C.frost);
  var pp=S(P1,'svg',{width:260,height:200,viewBox:'0 0 260 200'});pp.style.cssText='position:absolute;left:560px;top:760px';var path=S(pp,'path',{d:'M10 170 Q100 20 245 50',fill:'none',stroke:'rgba(127,216,255,.6)','stroke-width':4,'stroke-dasharray':'8 10'});var plane=S(pp,'path',{d:'M0 0 L34 -12 L10 0 L34 12 Z',fill:C.ice});
  var tsd=chip(P1,'↗ दोस्त को टैग/भेजें',C.ice,150,790,28);
  var eb2=eyebrow(P2,'// अगली भोर तक साथ',252);var st=chip(P2,'80 / घंटा · 4 जनवरी',C.ember,150,300,27);
  var pw=E(P2,'a','left:150px;top:420px;width:768px;height:700px;background:rgba(5,9,20,.78);border:2px solid rgba(127,216,255,.4);clip-path:polygon(24px 0,100% 0,100% calc(100% - 24px),calc(100% - 24px) 100%,0 100%,0 24px)');
  var ph=E(P2,'a','left:424px;top:450px;width:220px;height:220px;border-radius:50%;overflow:hidden;border:6px solid '+C.ember+';box-shadow:0 0 36px rgba(255,138,61,.5)');var im=E(ph,null,'width:100%;height:100%;object-fit:cover;transform:scale(1.5)',null,'img');im.src='profile.jpg';
  var hd=E(P2,'rz nw','left:150px;top:690px;width:768px;text-align:center;font-size:64px;color:'+C.frost,'@sandesh_explains');fitW(hd,730,30);
  var h2=E(P2,'mono nw ice','left:150px;top:782px;width:768px;text-align:center;font-size:36px','nerdlogic.co');var h3=E(P2,'a','left:150px;top:840px;width:768px;text-align:center;font-size:30px;color:#cfdbee','विज्ञान, हिसाब के साथ');
  var BT=[['LIKE','लाइक',C.ember],['SHARE','शेयर',C.ice],['SUBSCRIBE','सब्सक्राइब',C.lemon]],bt=[];
  BT.forEach(function(b,i){var c=chip(P2,'<span class="mono" style="font-size:24px;letter-spacing:.06em">'+b[0]+'</span>',b[2],178+i*232,940,24);c.style.width='216px';c.firstChild.style.textAlign='center';c.firstChild.style.padding='16px 6px';bt.push([c,Wc('g10',b[1])])});
  bt.forEach(function(b){ev(b[1],'stamp')});ev(pb,'whoosh');var tlast=Wc('g10','डॉट');
  var seal=E(P2,'mono nw','left:150px;top:1040px;width:768px;text-align:center;font-size:26px;color:#b9c8dc;text-shadow:0 2px 8px #000','AI क्लिप · सांकेतिक');
  o.upd=function(t,L){var inB=t>=pb;P1.style.display=inB?'none':'block';P2.style.display=inB?'block':'none';
    if(!inB){var x=u(t,A(o.id),.45);hs.style.opacity=clamp(x*3,0,1);hs.style.transform='translateY('+((1-eo(x))*30)+'px)';var f=((t-A(o.id))*.5)%1;var q=f;var px=mix(10,245,q),py=170-(1-Math.pow(1-q,2))*0+(-120*Math.sin(q*Math.PI)*0);plane.setAttribute('transform','translate('+px+','+(mix(170,50,q)-60*Math.sin(q*Math.PI))+') rotate(-18)');pop(tsd,t,A(o.id)+.8,.35);tsd.style.transformOrigin='0 50%'}
    else{pop(st,t,pb,.35);st.style.transformOrigin='0 50%';var x=u(t,pb+.05,.4);pw.style.opacity=x;pw.style.transform='translateY('+((1-eo(x))*24)+'px)';pop(ph,t,pb+.1,.45);rise(hd,t,pb+.25,.4);rise(h2,t,pb+.4,.4);rise(h3,t,pb+.55,.4);bt.forEach(function(b){var s=pop(b[0],t,b[1]-.12,.35);b[0].style.transformOrigin='50% 50%'});rise(seal,t,pb+1.0,.4);
      var pulse=1+.04*Math.sin((t-pb)*6.28*.9);ph.style.transform='scale('+pulse.toFixed(4)+')'}}})();
/* ---- scene boundaries ---- */
scenes.forEach(function(s,i){s.a=A(s.id);s.b=B(s.id);s.tr=TRK[s.id]||null;s.ntr=i+1<scenes.length?(TRK[scenes[i+1].id]||null):null;s.i=i});
var ring=document.getElementById('iring'),sk=null;
function trStyle(s,t){var w=s.w,tin=t-s.a,tout=s.b-t,DI=s.tr==='whip'?.24:.2,DO=.15;var xi=s.tr?u(tin,0,DI):1,xo=(s.ntr&&s.i<scenes.length-1)?1-u(tout,0,DO):0;
  var cp='none',tf='none',fl='none',op=1,rr=null;var kind=xo>0?s.ntr:(xi<1?s.tr:null);var dir=(s.i%2?1:-1);
  if(kind==='iris'){var R=xo>0?1700*(1-eio(xo)):1700*eo(xi);cp='circle('+R.toFixed(0)+'px at 540px 860px)';rr=R}
  else if(kind==='whip'){if(xo>0){tf='translateX('+(-dir*eio(xo)*640)+'px)';fl='blur('+(xo*18)+'px)';op=1-xo*.5}else{tf='translateX('+(-dir*(1-eo(xi))*640)+'px)';fl='blur('+((1-xi)*18)+'px)';op=.5+.5*xi}}
  else if(kind==='dive'){if(xo>0){tf='scale('+(1+eio(xo)*.28)+')';op=1-xo}else{tf='scale('+(.86+.14*eo(xi))+')';op=eo(xi)}}
  else if(kind==='streak'){var X=xo>0?mix(0,1460,eio(xo)):mix(0,1460,eo(xi));cp=xo>0?'polygon('+X+'px 0,1080px 0,1080px 1920px,'+(X-380)+'px 1920px)':'polygon(0 0,'+X+'px 0,'+(X-380)+'px 1920px,0 1920px)';rr=-X}
  w.style.clipPath=cp;w.style.transform=tf;w.style.filter=fl;w.style.opacity=op;return {kind:kind,rr:rr}}
var wasRing=false;
window.__seek=async function(t){
  t=Math.max(0,Math.min(DUR-1e-4,t));drawDust(t);drawGrain(t);
  var rg=null,cur=[];
  for(var i=0;i<scenes.length;i++){var s=scenes[i],w=s.w;if(t>=s.a&&t<s.b){w.style.display='block';s.upd(t,t-s.a);var L=t-s.a,k=s.kb;if(k&&s.cv){var kk=mix(k[0],k[1],clamp(L/Math.max(.1,s.b-s.a),0,1));s.cv.style.transformOrigin=s.kbo||'50% 50%';s.cv.style.transform='scale('+kk.toFixed(4)+')'}
      var r=trStyle(s,t);if(r.kind==='iris')rg=r.rr;if(r.kind==='streak')rg={x:-r.rr};cur.push(s)}else{w.style.display='none'}}
  if(rg!=null&&typeof rg==='number'){ring.style.display='block';var D=rg*2;ring.style.width=D+'px';ring.style.height=D+'px';ring.style.left=(540-rg)+'px';ring.style.top=(860-rg)+'px';ring.style.opacity=rg<1600?.85:0}else ring.style.display='none';
  hudUpdate(t);
  var sw=((t/1.8)%1);var sx=-260+sw*(1080+260);document.getElementById('sweep').style.transform='translateX('+sx+'px)';
  drawCap(t);
  for(var j=0;j<cur.length;j++){var s2=cur[j];if(s2.clip&&s2.cv)await seekClip(s2.clip,s2.cv,s2.c0+(t-s2.a)*(s2.rate||1))}
};
var ids=['s01','s02','s03','s05','s07','s09','s12','s14','s15','s17','s20','s22'];
Promise.all(ids.map(loadVideo)).then(function(){
  var im=document.querySelector('img');var wi=im&&!im.complete?new Promise(function(r){im.onload=r;im.onerror=r}):null;return wi}).then(function(){return window.__seek(0)}).then(function(){window.__ready=true});
});
