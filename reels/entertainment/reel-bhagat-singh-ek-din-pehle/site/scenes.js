/* April 01 — twelve figures on one blueprint sheet + end card. Each figure is a LINE-DRAWING PROXY for the Grok clip that is still owed
   (marked on every figure); figures 1 and 12 carry real NASA imagery (Blue Marble / Black Marble). All motion is a pure function of t. */
loadTex('blue', 'img/bluemarble2k.jpg'); loadTex('black', 'img/blackmarble4k.jpg');
var CX = WX + WW / 2;
function fillp(par, d, w, col, fill, extra) { var a = { d: d, fill: fill || 'rgba(14,40,100,.92)', stroke: col || C.paper, 'stroke-width': w || 3, 'stroke-linejoin': 'round' }; if (extra) for (var k in extra) a[k] = extra[k]; return S('path', a, par); }
function twk(t, i, a) { return .5 + .5 * Math.sin(t * (1.3 + (i % 5) * .37) + i * 1.7) * (a || 1); }
function stars(par, n, seed, y0, y1) { var o = [], s = seed; for (var i = 0; i < n; i++) { s = (s * 1103515245 + 12345) & 0x7fffffff; var x = WX + 20 + (s % (WW - 40)); s = (s * 1103515245 + 12345) & 0x7fffffff; var y = y0 + (s % (y1 - y0)); o.push(S('circle', { cx: x, cy: y, r: 1.6 + (i % 3) * .7, fill: C.paper }, par)); } return function (t) { o.forEach(function (c, i) { c.setAttribute('opacity', (.25 + .7 * twk(t, i)).toFixed(2)); }); }; }
function letter(el, t, t0, txt, css) { var e = D('hd', css, txt, el); return e; }
var cue = function (g, w, n) { return wk(g, w, n); };

// ================= FIG 1: window on the Earth (hook) =================
shot(function () { return gs('g1'); }, function () { return gs('g2'); }, function (el, s) {
  var f = figure(el, 1, { tag: 'खिड़की से धरती', proxy: 'असली NASA Blue Marble इमेज · खिड़की की ड्रॉइंग सांकेतिक' });
  var h1 = D('hd', 'left:' + (WX + 34) + 'px;top:' + (WY + 22) + 'px;font-size:74px', 'अंतरिक्ष से भारत', el), h2 = D('hd', 'left:' + (WX + 34) + 'px;top:' + (WY + 106) + 'px;font-size:74px', 'कैसा दिखता है?', el);
  var cv = document.createElement('canvas'); cv.width = cv.height = 640; cv.style.cssText = 'left:' + (CX - 320) + 'px;top:' + (560 - 0) + 'px;width:640px;height:640px;border-radius:50%;overflow:hidden;clip-path:circle(300px at 50% 50%)'; el.appendChild(cv);
  var sv = S('svg', { width: 1080, height: 1920 }, el), ring = [];
  [338, 318, 298].forEach(function (r, i) { ring.push(S('circle', { cx: CX, cy: 880, r: r, fill: 'none', stroke: C.paper, 'stroke-width': i === 0 ? 5 : 2 }, sv)); });
  var bolts = []; for (var i = 0; i < 16; i++) { var a = i / 16 * 6.283; bolts.push(S('circle', { cx: CX + Math.cos(a) * 358, cy: 880 + Math.sin(a) * 358, r: 9, fill: 'none', stroke: C.paper2, 'stroke-width': 2 }, sv)); }
  var ind = S('path', { d: '', fill: 'rgba(231,240,249,.10)', stroke: C.paper, 'stroke-width': 3.2, 'stroke-linejoin': 'round' }, sv);
  var lab = D('lb', 'left:' + (CX + 40) + 'px;top:' + 700 + 'px', 'भारत', el), ldr = S('path', { d: '', stroke: C.paper, 'stroke-width': 2, fill: 'none' }, sv);
  var chip = D('chip', 'left:' + (WX + 12) + 'px;top:1296px', 'अंतरिक्ष से भारत?', el); var tInd = cue('g1', 'भारत');
  var t43 = cue('g1', '43'), cn = D('hd', 'left:' + (WX + WW - 250) + 'px;top:' + (WY + 14) + 'px;font-size:118px;color:' + C.paper, '', el), cs = D('lb', 'left:' + (WX + WW - 228) + 'px;top:' + (WY + 134) + 'px;font-size:36px', 'साल पुराना', el);
  return function (t) {
    var p = u(t, 0, 4.8), lon0 = 22 + 62 * eio(p), lat0 = 24; sphere(cv, 'blue', lon0, lat0, 270, true, 1.08);
    cv.style.transform = 'translate(0,' + (880 - 560 - 320) + 'px) scale(' + (1 + .12 * p) + ')'; cv.style.top = '560px';
    var pts = INDIA.map(function (q) { return proj(q[0], q[1], lon0, lat0, 270 * (1 + .12 * p)); }), vis = pts.every(function (q) { return q.vis; });
    var dd = pts.map(function (q, i) { return (i ? 'L' : 'M') + (CX + q.x).toFixed(1) + ',' + (880 + q.y).toFixed(1); }).join('') + 'Z'; var k = u(t, tInd + .15, 1.4);
    set(ind, { d: dd, opacity: vis && k > 0 ? 1 : 0, 'stroke-dasharray': '1 1.001', 'stroke-dashoffset': (1 - eo(k)).toFixed(3), pathLength: 1 });
    var c = proj(79, 22, lon0, lat0, 270 * (1 + .12 * p)); set(ldr, { d: 'M' + (CX + c.x) + ',' + (880 + c.y) + ' L' + (CX + 40) + ',720 H' + (CX + 40 + 150), opacity: u(t, tInd - .1, .3) }); op(lab, u(t, tInd - .1, .3));
    pop(chip, t, .15, 14, .35);
    var kn = eio(u(t, .45, Math.max(.8, t43 + .25 - .45))); setCells(cn, String(Math.round(43 * kn)), 66); op(cn, u(t, .35, .2)); op(cs, u(t, t43 - .1, .3));
  };
});

// ================= FIG 2: launch =================
shot(function () { return gs('g2'); }, function () { return gs('g3'); }, function (el, s) {
  var f = figure(el, 2, { tag: 'प्रक्षेपण · बैकोनूर' }), g = f.g, SR = stars(g, 40, 7, WY, WY + 600);
  ln(g, 'M' + WX + ',1150 H' + (WX + WW), 4); for (var i = 0; i < 24; i++) ln(g, 'M' + (WX + i * 34) + ',1152 l-18,28', 1.6, C.paper2);
  var gantL = ln(g, 'M250,1150 V620 M300,1150 V620 M250,1150 L300,1010 L250,880 L300,750 L250,620 M300,1150 L250,1010 L300,880 L250,750 L300,620', 2.4), gantR = ln(g, 'M770,1150 V680 M820,1150 V680 M770,1150 L820,1010 L770,880 L820,750 L770,680', 2.4);
  var rk = S('g', {}, g), fl = S('path', { d: '', fill: 'rgba(231,240,249,.55)', stroke: C.paper, 'stroke-width': 2, 'stroke-linejoin': 'round' }, rk);
  fillp(rk, 'M-26,0 V-310 Q-26,-390 0,-452 Q26,-390 26,-310 V0Z', 3.2); [-1, 1].forEach(function (m) { fillp(rk, 'M' + (m * 30) + ',0 V-200 Q' + (m * 30) + ',-260 ' + (m * 52) + ',-300 Q' + (m * 72) + ',-250 ' + (m * 72) + ',-200 V0Z', 2.6); ln(rk, 'M' + (m * 72) + ',-200 L' + (m * 96) + ',-170 V0 H' + (m * 72), 2.4); });
  ln(rk, 'M-26,-320 H26 M-26,-250 H26', 1.6, C.paper2, { 'stroke-dasharray': '10 6' }); ln(rk, 'M0,-452 V-500', 2.4);
  var smoke = [0, 1, 2, 3].map(function (i) { return S('ellipse', { cx: 534, cy: 1140, rx: 50, ry: 18, fill: 'rgba(231,240,249,.16)', stroke: C.paper2, 'stroke-width': 1.5 }, g); });
  var dm = S('g', {}, g), dl = ln(dm, 'M190,1150 V300', 1.6, C.paper2), dt = []; for (var j = 0; j < 12; j++) dt.push(ln(dm, 'M180,' + (1150 - j * 80) + ' h20', 1.6, C.paper2));
  var chip = D('chip', 'left:' + (WX + 12) + 'px;top:1296px', '3 अप्रैल 1984 · सोयूज़ टी-11', el), tL = cue('g2', 'राकेश');
  return function (t) {
    SR(t); var a = gs('g2'), lift = Math.max(0, t - (a + 1.6)), y = 1150 - 40 * lift * lift - (lift > 0 ? 18 * lift : 0), pw = u(t, a + .8, .9); set(rk, { transform: 'translate(534,' + y.toFixed(1) + ')' });
    var fh = (30 + 140 * pw) * (1 + .12 * Math.sin(t * 40)), zz = 'M-22,0 L-30,' + fh * .5 + ' L-12,' + fh * .35 + ' L-16,' + fh + ' L0,' + fh * .5 + ' L16,' + fh + ' L12,' + fh * .35 + ' L30,' + fh * .5 + ' L22,0Z'; set(fl, { d: zz, opacity: pw > 0 ? 1 : 0 });
    smoke.forEach(function (c, i) { var q = ((t - a) * .55 + i / 4) % 1, w = lift > 0 ? 1 : pw; set(c, { rx: 40 + q * 150, ry: 14 + q * 34, cx: 534 + (i % 2 ? 1 : -1) * q * 60, cy: 1136 - q * 60, opacity: (w * (1 - q) * .9).toFixed(2) }); });
    var drift = lift * lift * 40; set(gantL, { transform: 'translate(0,' + (drift * .4).toFixed(1) + ')' }); set(dm, { opacity: u(t, a + 1.2, .4) });
    dt.forEach(function (e, i) { e.setAttribute('transform', 'translate(0,' + (((drift * 1.2) % 80)).toFixed(1) + ')'); });
    pop(chip, t, tL - .2, 14, .35);
  };
});

// ================= FIG 3: Salyut 7 docking =================
shot(function () { return gs('g3'); }, function () { return gs('g4'); }, function (el, s) {
  var f = figure(el, 3, { tag: 'सैल्यूत-7 · डॉकिंग' }), g = f.g, SR = stars(g, 50, 11, WY, WY + WH);
  var st = S('g', {}, g); fillp(st, 'M300,700 H640 Q700,700 720,740 L740,780 H300Z', 3.2); fillp(st, 'M300,780 H740 L720,820 Q700,860 640,860 H300Z', 3.2); ln(st, 'M300,780 H740', 1.6, C.paper2, { 'stroke-dasharray': '10 6' }); ln(st, 'M420,700 V860 M540,700 V860', 1.6, C.paper2); fillp(st, 'M250,740 H300 V820 H250Z', 3);
  [[-1], [1]].forEach(function (m) { var y0 = m[0] < 0 ? 700 : 860, d = m[0]; for (var r = 0; r < 4; r++) fillp(st, 'M' + (350 + r * 70) + ',' + y0 + ' V' + (y0 + d * 190) + ' H' + (350 + r * 70 + 58) + ' V' + y0, 2.4, C.paper, 'rgba(60,110,190,.55)'); ln(st, 'M350,' + (y0 + d * 95) + ' H610', 1.2, C.paper2); });
  var cap = S('g', {}, g); fillp(cap, 'M0,-34 H80 L120,-18 V18 L80,34 H0Z', 3.2); fillp(cap, 'M0,-52 Q-42,-52 -64,-30 V30 Q-42,52 0,52Z', 3.2); ln(cap, 'M120,-12 H150 V12 H120', 2.6); ln(cap, 'M20,-34 V34 M50,-34 V34', 1.6, C.paper2);
  var dim = S('g', {}, g), dd = ln(dim, 'M735,960 H900', 2), da = ln(dim, 'M735,948 V972 M900,948 V972', 2); var dtx = D('mn', 'left:760px;top:925px;font-size:24px;color:' + C.paper, 'दूरी घट रही है', el);
  var chip = D('chip', 'left:' + (WX + 12) + 'px;top:1296px', 'उम्र 35 · सैल्यूत-7', el), tS = cue('g3', 'सोवियत');
  return function (t) {
    SR(t); var a = gs('g3'), p = eio(u(t, a + .3, 3.7)), x = lerp(1020, 760, p); set(cap, { transform: 'translate(' + x.toFixed(1) + ',780) scale(1,1) rotate(' + (Math.sin(t * 1.4) * 1.2).toFixed(2) + ')' }); set(st, { transform: 'translate(0,' + (Math.sin(t * 1.3) * 7).toFixed(1) + ') rotate(' + (Math.sin(t * .7) * .8).toFixed(2) + ' 520 780)' });
    set(dd, { d: 'M735,960 H' + (x - 10).toFixed(1) }); set(da, { d: 'M735,948 V972 M' + (x - 10).toFixed(1) + ',948 V972' }); dtx.style.left = '590px'; op(dtx, u(t, a + .5, .3));
    pop(chip, t, a + .3, 14, .35);
  };
});

// ================= FIG 4: the TV in the courtyard =================
shot(function () { return gs('g4'); }, function () { return gs('g5'); }, function (el, s) {
  var f = figure(el, 4, { tag: 'आँगन का टीवी' }), g = f.g;
  var fan = S('g', {}, g); ln(fan, 'M534,300 V360', 4); S('circle', { cx: 534, cy: 372, r: 20, fill: 'rgba(14,40,100,.9)', stroke: C.paper, 'stroke-width': 3 }, fan); var bl = S('g', {}, fan); for (var i = 0; i < 3; i++) fillp(bl, 'M20,-9 H210 Q232,0 210,9 H20Z', 2.6, C.paper, 'rgba(60,110,190,.45)', { transform: 'rotate(' + (i * 120) + ')' });
  var tv = S('g', {}, g); fillp(tv, 'M354,540 H714 Q734,540 734,560 V820 Q734,840 714,840 H354 Q334,840 334,820 V560 Q334,540 354,540Z', 3.4); fillp(tv, 'M374,566 H694 V814 H374Z', 2.6, C.paper, 'rgba(120,170,235,.30)'); ln(tv, 'M690,600 H702 M690,640 H702', 3); S('circle', { cx: 712, cy: 700, r: 10, fill: 'none', stroke: C.paper, 'stroke-width': 2.5 }, tv); ln(tv, 'M534,540 L470,470 M534,540 L598,470', 3); ln(tv, 'M400,840 L380,880 M668,840 L688,880', 3);
  var scan = []; for (var k = 0; k < 18; k++) scan.push(ln(tv, 'M374,' + (566 + k * 14) + ' H694', 1, C.paper2, { opacity: .5 })); var glow = S('rect', { x: 374, y: 566, width: 320, height: 40, fill: 'rgba(231,240,249,.20)' }, tv);
  var ppl = S('g', {}, g), pe = [0, 1, 2, 3].map(function (i) { var x = 360 + i * 105, gg = S('g', {}, ppl); S('circle', { cx: 0, cy: -48, r: 36, fill: 'rgba(14,40,100,.92)', stroke: C.paper, 'stroke-width': 3 }, gg); fillp(gg, 'M-62,70 Q-60,-4 0,-6 Q60,-4 62,70Z', 3); gg.__x = x; return gg; });
  var wk2 = ln(g, 'M174,1150 H894', 3); var chip = D('chip', 'left:' + (WX + 12) + 'px;top:1296px', 'सवाल: ऊपर से भारत कैसा?', el), tQ = cue('g4', 'पूछा');
  return function (t) {
    var a = gs('g4'); set(bl, { transform: 'rotate(' + ((t * 220) % 360).toFixed(1) + ')' }); set(fan, { transform: 'translate(0,0)' }); bl.setAttribute('transform', 'translate(534,372) rotate(' + ((t * 220) % 360).toFixed(1) + ')');
    scan.forEach(function (e, i) { e.setAttribute('opacity', (.25 + .5 * (Math.sin(t * 7 + i * .9) * .5 + .5)).toFixed(2)); }); set(glow, { y: 566 + ((t * 120) % 280), opacity: .6 });
    pe.forEach(function (gg, i) { var k = u(t, a + .2 + i * .15, .4); set(gg, { transform: 'translate(' + gg.__x + ',' + (1085 + (1 - eo(k)) * 40) + ') rotate(' + (Math.sin(t * 1.1 + i) * 2.5 + (t > tQ ? -3 : 0)).toFixed(2) + ')', opacity: k }); });
    pop(chip, t, tQ - .4, 14, .35);
  };
});

// ================= FIG 5: the answer (visor + the one red stamp) =================
shot(function () { return gs('g5'); }, function () { return gs('g6'); }, function (el, s) {
  var f = figure(el, 5, { tag: 'जवाब · हेलमेट विज़र' }), g = f.g, SR = stars(g, 36, 5, WY, WY + 420);
  var hm = S('g', {}, g); fillp(hm, 'M534,470 Q770,470 790,720 Q800,900 640,980 H430 Q270,900 278,720 Q298,470 534,470Z', 4); fillp(hm, 'M330,640 Q330,560 470,560 H640 Q760,570 760,680 V800 Q760,890 650,890 H440 Q330,890 330,780Z', 3, C.paper, 'rgba(8,24,70,.9)');
  var ec = document.createElement('canvas'); ec.width = ec.height = 360; ec.style.cssText = 'left:' + (534 - 180) + 'px;top:' + (720 - 180 + 20) + 'px;width:360px;height:360px;clip-path:inset(0 0 0 0)'; el.appendChild(ec);
  var vis = S('svg', { width: 1080, height: 1920 }, el), glint = S('circle', { cx: 0, cy: 0, r: 7, fill: C.paper }, vis), gl2 = ln(vis, 'M0,-26 V26 M-26,0 H26', 2);
  ln(vis, 'M330,640 Q330,560 470,560 H640 Q760,570 760,680', 2, C.paper2, { opacity: .6 });
  var big = D('hd', 'left:' + (WX + 30) + 'px;top:1090px;font-size:84px;white-space:nowrap', '<span>सारे</span> <span>जहाँ</span> <span>से</span> <span>अच्छा</span>', el), bws = big.querySelectorAll('span');
  var st = D('', 'position:absolute;left:640px;top:330px;width:240px;padding:10px 8px;border:7px solid ' + C.stamp + ';color:' + C.stamp + ';font:800 62px/1.05 Hd,NotoD;text-align:center;transform:rotate(-9deg);opacity:0;background:rgba(231,240,249,.9);letter-spacing:.02em', 'जवाब', el, 1);
  var chip = D('chip', 'left:' + (WX + 12) + 'px;top:1296px', '“सारे जहाँ से अच्छा”', el), tA = cue('g5', 'अच्छा');
  return function (t) {
    SR(t); var a = gs('g5'); sphere(ec, 'blue', 70 + (t - a) * 7, 22, 150, true, 1.0); ec.style.opacity = .85; var ph = (t - a) * .6 % 1; set(glint, { cx: 400 + ph * 340, cy: 640 + Math.sin(ph * 3.14) * 18, opacity: .5 + .5 * Math.sin(t * 9) }); set(gl2, { transform: 'translate(' + (400 + ph * 340) + ',' + (640 + Math.sin(ph * 3.14) * 18) + ')', opacity: .5 + .5 * Math.sin(t * 9) });
    set(hm, { transform: 'translate(0,' + (Math.sin(t * .8) * 6).toFixed(1) + ')' }); ['सारे', 'जहाँ', 'से', 'अच्छा'].forEach(function (w, i) { var k = u(t, wk('g5', w) - .03, .16); bws[i].style.opacity = k; bws[i].style.display = 'inline-block'; bws[i].style.transform = 'translateY(' + ((1 - eo(k)) * 18).toFixed(1) + 'px)'; }); op(big, 1);
    var sk = u(t, tA, .22), sc = 1 + 1.4 * (1 - eo(sk)); st.style.opacity = sk > 0 ? 1 : 0; st.style.transform = 'rotate(-9deg) scale(' + sc.toFixed(3) + ')'; pop(chip, t, tA - .6, 14, .35);
  };
});

// ================= FIG 6: 190 hours in a capsule =================
shot(function () { return gs('g6'); }, function () { return gs('g7'); }, function (el, s) {
  var f = figure(el, 6, { tag: 'कैप्सूल के अंदर' }), g = f.g, SR = stars(g, 20, 3, 640, 740);
  S('circle', { cx: 534, cy: 780, r: 340, fill: 'rgba(8,24,70,.5)', stroke: C.paper, 'stroke-width': 4 }, g); S('circle', { cx: 534, cy: 780, r: 322, fill: 'none', stroke: C.paper2, 'stroke-width': 1.6 }, g);
  S('circle', { cx: 710, cy: 560, r: 96, fill: 'rgba(8,24,70,.85)', stroke: C.paper, 'stroke-width': 5 }, g); ln(g, 'M640,610 Q710,520 780,600', 2.4); ln(g, 'M652,620 Q710,550 770,610', 1.2, C.paper2);
  var cab = [0, 1, 2].map(function (i) { return ln(g, 'M250,' + (700 + i * 60) + ' q60,-40 120,0 t120,0 t120,0', 2, C.paper2); });
  var pen = S('g', {}, g); fillp(pen, 'M-110,-7 H70 L100,0 L70,7 H-110Z', 2.6, C.paper, 'rgba(231,240,249,.25)'); ln(pen, 'M-110,-7 V7 M-80,-7 V7', 2);
  var cl = S('g', {}, g); S('circle', { cx: 0, cy: 0, r: 110, fill: 'rgba(8,24,70,.9)', stroke: C.paper, 'stroke-width': 4 }, cl); for (var i = 0; i < 12; i++) { var a = i / 12 * 6.283; ln(cl, 'M' + Math.sin(a) * 92 + ',' + (-Math.cos(a) * 92) + ' L' + Math.sin(a) * 104 + ',' + (-Math.cos(a) * 104), 2.4); } var hh = ln(cl, 'M0,0 V-78', 5), mh = ln(cl, 'M0,0 V-96', 2.4);
  var cnt = D('hd', 'left:' + (WX + 30) + 'px;top:' + (WY + 40) + 'px;font-size:110px;color:' + C.paper, '', el), un = D('lb', 'left:' + (WX + 280) + 'px;top:' + (WY + 90) + 'px;font-size:44px', 'घंटे', el);
  var chip = D('chip', 'left:' + (WX + 12) + 'px;top:1296px', '7 दिन 21 घंटे 40 मिनट ≈ 190 घंटे', el), tB = cue('g6', '190');
  return function (t) {
    SR(t); var a = gs('g6'), k = eio(u(t, a + .3, wk('g6', '190') - a + .5)); set(pen, { transform: 'translate(534,' + (900 + Math.sin(t * 1.2) * 26).toFixed(1) + ') rotate(' + ((t - a) * 52 - 30).toFixed(1) + ')' });
    cab.forEach(function (e, i) { e.setAttribute('transform', 'translate(' + (Math.sin(t * .8 + i) * 14).toFixed(1) + ',' + (Math.cos(t * .6 + i * 2) * 10).toFixed(1) + ')'); });
    set(cl, { transform: 'translate(300,1060)' }); set(hh, { transform: 'rotate(' + (k * 190 / 12 * 360).toFixed(1) + ')' }); set(mh, { transform: 'rotate(' + (k * 190 * 360).toFixed(1) + ')' }); setCells(cnt, String(Math.round(190 * k)), 62); op(cnt, 1); op(un, u(t, a + .3, .2));
    pop(chip, t, a + .4, 14, .35);
  };
});

// ================= FIG 7: 41 calendar pages =================
shot(function () { return gs('g7'); }, function () { return gs('g8'); }, function (el, s) {
  var f = figure(el, 7, { tag: 'लंबा इंतज़ार' }), g = f.g;
  for (var i = 0; i < 5; i++) fillp(g, 'M' + (354 + i * 4) + ',' + (520 + i * 4) + ' H' + (714 + i * 4) + ' V' + (960 + i * 4) + ' H' + (354 + i * 4) + 'Z', 1.6, C.paper2, 'rgba(14,40,100,.9)');
  var pages = [], N = 14; for (var q = 0; q < N; q++) { var pg = S('g', {}, g); fillp(pg, 'M354,520 H714 V960 H354Z', 3, C.paper, 'rgba(180,210,245,.88)'); for (var r = 0; r < 5; r++) ln(pg, 'M384,' + (620 + r * 62) + ' H684', 1.4, C.mid); for (var c = 1; c < 7; c++) ln(pg, 'M' + (384 + c * 43) + ',610 V900', 1, C.mid, { opacity: .6 }); ln(pg, 'M354,578 H714', 2.4, C.blue2); pg.__q = q; pages.push(pg); }
  for (var b = 0; b < 8; b++) { S('circle', { cx: 380 + b * 44, cy: 520, r: 9, fill: 'rgba(8,24,70,1)', stroke: C.paper, 'stroke-width': 3 }, g); }
  ln(g, 'M534,420 V500', 3);
  var yr = D('hd', 'left:' + (WX + 30) + 'px;top:' + (WY + 20) + 'px;font-size:130px', '', el), ar = D('lb', 'left:' + (WX + 30) + 'px;top:1050px;font-size:40px', '1984 → 2025 = 41 साल', el);
  var chip = D('chip', 'left:' + (WX + 12) + 'px;top:1296px', '1984 → 2025 = 41 साल', el);
  return function (t) {
    var a = gs('g7'), t0 = a + .5, t1 = wk('g7', 'लगे') + .2, p = u(t, t0, t1 - t0); setCells(yr, String(Math.round(1984 + 41 * eio(p))), 74); op(yr, 1);
    pages.forEach(function (pg, i) { var f0 = t0 + i / N * (t1 - t0 - .35), k = u(t, f0, .35); var sy = Math.cos(k * Math.PI); set(pg, { transform: 'translate(0,520) scale(1,' + (Math.abs(sy) < .02 ? .02 : sy).toFixed(3) + ') translate(0,-520)', opacity: k >= 1 ? 0 : 1 }); });
    op(ar, u(t, t1, .3)); pop(chip, t, a + .3, 14, .35);
  };
});

// ================= FIG 8: the station window (Shukla) =================
shot(function () { return gs('g8'); }, function () { return gs('g9'); }, function (el, s) {
  var f = figure(el, 8, { tag: 'अंतरराष्ट्रीय स्पेस स्टेशन' }), g = f.g;
  var sk = S('rect', { x: 250, y: 420, width: 568, height: 520, rx: 40, fill: 'rgba(5,15,50,.8)', stroke: C.paper, 'stroke-width': 6 }, g); ln(g, 'M534,420 V940 M250,680 H818', 3, C.paper2); var SR = stars(g, 30, 9, 430, 930);
  var iss = S('g', {}, g); ln(iss, 'M-200,0 H200', 3); fillp(iss, 'M-40,-16 H40 V16 H-40Z', 2.4); [-1, 1].forEach(function (m) { for (var r = 0; r < 2; r++) fillp(iss, 'M' + (m * (90 + r * 64)) + ',-70 H' + (m * (90 + r * 64) + m * 48) + ' V70 H' + (m * (90 + r * 64)) + 'Z', 2, C.paper, 'rgba(60,110,190,.5)'); });
  var as = S('g', {}, g); fillp(as, 'M-26,-24 Q-26,-58 0,-58 Q26,-58 26,-24 V10 H-26Z', 3, C.paper, 'rgba(231,240,249,.28)'); S('circle', { cx: 0, cy: -84, r: 24, fill: 'rgba(8,24,70,.9)', stroke: C.paper, 'stroke-width': 3 }, as); ln(as, 'M-26,-30 L-70,-6 M26,-30 L66,-50 M-12,10 L-22,64 M12,10 L26,60', 4);
  fillp(g, 'M200,980 H870 V1200 H200Z', 3, C.paper, 'rgba(14,40,100,.9)'); ln(g, 'M200,1060 H870 M200,1130 H870 M420,980 V1200 M640,980 V1200', 1.6, C.paper2);
  var chip = D('chip', 'left:' + (WX + 12) + 'px;top:1296px', '2025 · 18 दिन का मिशन', el), tS = cue('g8', 'शुभांशु');
  return function (t) {
    SR(t); var a = gs('g8'), p = eio(u(t, a + .3, 4.5)); set(iss, { transform: 'translate(' + lerp(700, 380, p).toFixed(1) + ',' + (560 + Math.sin(t * .7) * 8).toFixed(1) + ') rotate(' + (-8 + p * 6).toFixed(2) + ')' }); set(as, { transform: 'translate(' + lerp(330, 560, p).toFixed(1) + ',' + (840 + Math.sin(t * 1.1) * 14).toFixed(1) + ') rotate(' + (Math.sin(t * .6) * 9 + 14 * p).toFixed(1) + ')' });
    pop(chip, t, tS - .3, 14, .35);
  };
});

// ================= FIG 9: orbital sunrise + the daily distance =================
shot(function () { return gs('g9'); }, function () { return gs('g10'); }, function (el, s) {
  var f = figure(el, 9, { tag: 'रोज़ की दूरी' }), g = f.g, SR = stars(g, 46, 13, WY, 860);
  var gd = S('defs', {}, g), rg = S('radialGradient', { id: 'sunG', cx: '50%', cy: '50%', r: '50%' }, gd); S('stop', { offset: 0, 'stop-color': '#fff', 'stop-opacity': .95 }, rg); S('stop', { offset: .4, 'stop-color': '#BCD3EC', 'stop-opacity': .35 }, rg); S('stop', { offset: 1, 'stop-color': '#BCD3EC', 'stop-opacity': 0 }, rg);
  var sun = S('circle', { cx: 700, cy: 900, r: 120, fill: 'url(#sunG)' }, g), rays = []; for (var i = 0; i < 14; i++) rays.push(ln(g, 'M700,900 L' + (700 + Math.cos(-3.14 + i * .22) * 360) + ',' + (900 + Math.sin(-3.14 + i * .22) * 360), 1, C.paper2, { opacity: 0 }));
  S('circle', { cx: 534, cy: 1700, r: 800, fill: 'rgba(5,20,70,.96)', stroke: C.paper, 'stroke-width': 4 }, g); [812, 826, 842].forEach(function (r, i) { S('circle', { cx: 534, cy: 1700, r: r, fill: 'none', stroke: C.paper2, 'stroke-width': 2 - i * .5, opacity: .8 - i * .2 }, g); });
  for (var h = 0; h < 14; h++) ln(g, 'M' + (260 + h * 40) + ',950 q' + (20) + ',20 0,40', 1, C.mid, { opacity: .6 });
  fillp(g, 'M150,1280 L150,1090 L420,1030 L540,1280Z', 3, C.paper, 'rgba(60,110,190,.55)'); for (var c = 1; c < 5; c++) ln(g, 'M' + (150 + c * 80) + ',1280 L' + (150 + c * 66) + ',' + (1070 - c * 10), 1.4, C.paper2); for (var r2 = 1; r2 < 4; r2++) ln(g, 'M150,' + (1280 - r2 * 55) + ' L' + (500 - r2 * 28) + ',' + (1280 - r2 * 80), 1.4, C.paper2);
  var ct = D('hd', 'left:' + (WX + 30) + 'px;top:' + (WY + 20) + 'px;font-size:112px', '', el), cu = D('lb', 'left:' + (WX + 30) + 'px;top:' + (WY + 140) + 'px;font-size:44px', 'किलोमीटर रोज़ · करीब', el), fm = D('mn', 'left:' + (WX + 30) + 'px;top:' + (WY + 200) + 'px;font-size:28px;color:' + C.paper, '12,000,000 km ÷ 18 दिन ≈ 6.7 लाख', el);
  var chip = D('chip', 'left:' + (WX + 12) + 'px;top:1296px', '≈ 1.2 करोड़ km ÷ 18 दिन ≈ 6.7 लाख km रोज़', el), tM = cue('g9', '6');
  return function (t) {
    SR(t); var a = gs('g9'), p = eio(u(t, a + .2, 4.2)); set(sun, { cx: lerp(900, 640, p), cy: lerp(980, 880, p), r: lerp(60, 150, p), opacity: .3 + .7 * p }); rays.forEach(function (r, i) { r.setAttribute('opacity', (p * (.2 + .5 * Math.abs(Math.sin(t * 1.4 + i)))).toFixed(2)); r.setAttribute('transform', 'translate(' + (lerp(900, 640, p) - 700) + ',' + (lerp(980, 880, p) - 900) + ')'); });
    var k = eio(u(t, a + .4, wk('g9', 'किलोमीटर') - a + .2)); setCells(ct, inr(Math.round(670000 * k)), 66); op(ct, 1); op(cu, u(t, a + .4, .2)); op(fm, u(t, wk('g9', 'किलोमीटर'), .3)); pop(chip, t, a + .3, 14, .35);
  };
});
function inr(n) { n = Math.round(n); var s = String(Math.abs(n)); if (s.length > 3) { var l = s.slice(-3), r = s.slice(0, -3); s = r.replace(/\B(?=(\d{2})+(?!\d))/g, ',') + ',' + l; } return s; }

// ================= FIG 10: the next mission waits on a night pad =================
shot(function () { return gs('g10'); }, function () { return gs('g11'); }, function (el, s) {
  var f = figure(el, 10, { tag: 'अगला मिशन · गगनयान' }), g = f.g, SR = stars(g, 50, 17, WY, 800);
  var beams = [0, 1, 2].map(function (i) { return fillp(g, '', 0, C.paper, 'rgba(231,240,249,.12)', { 'stroke-width': 0 }); });
  ln(g, 'M' + WX + ',1160 H' + (WX + WW), 4); var rk = S('g', {}, g); fillp(rk, 'M-34,0 V-380 Q-34,-480 0,-560 Q34,-480 34,-380 V0Z', 3.4, C.paper, 'rgba(231,240,249,.20)'); ln(rk, 'M-34,-300 H34 M-34,-200 H34 M-34,-120 H34', 1.8, C.paper2); fillp(rk, 'M-34,0 L-64,40 H64 L34,0Z', 2.6); set(rk, { transform: 'translate(534,1160)' });
  var gt = ln(g, 'M300,1160 V560 M350,1160 V560 M300,1160 L350,1020 L300,880 L350,740 L300,600 M350,1160 L300,1020 L350,880 L300,740 L350,600 M350,640 H470 M350,820 H480', 2.4);
  var mist = [0, 1, 2].map(function (i) { return ln(g, 'M' + (WX - 100) + ',' + (1120 - i * 28) + ' q60,-30 120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0', 3, C.paper2, { opacity: .5 - i * .1 }); });
  var chip = D('chip', 'left:' + (WX + 12) + 'px;top:1296px', 'अगला: गगनयान', el), tG = cue('g10b', 'गगनयान');
  return function (t) {
    SR(t); beams.forEach(function (b, i) { var ang = Math.sin(t * (.7 + i * .15) + i * 2) * .5 + (i - 1) * .35, x0 = [200, 534, 868][i], L = 900; set(b, { d: 'M' + x0 + ',1160 L' + (x0 + Math.sin(ang - .05) * L) + ',' + (1160 - Math.cos(ang - .05) * L) + ' L' + (x0 + Math.sin(ang + .05) * L) + ',' + (1160 - Math.cos(ang + .05) * L) + 'Z' }); });
    mist.forEach(function (m, i) { m.setAttribute('transform', 'translate(' + (((t * (24 + i * 10)) % 240)).toFixed(1) + ',' + (Math.sin(t + i) * 4).toFixed(1) + ')'); }); pop(chip, t, tG - .3, 14, .35);
  };
});

// ================= FIG 11: rooftop, a moving dot =================
shot(function () { return gs('g11'); }, function () { return gs('g12'); }, function (el, s) {
  var f = figure(el, 11, { tag: 'छत से आसमान' }), g = f.g, SR = stars(g, 70, 23, WY, 1000);
  var arc = ln(g, 'M190,980 Q534,330 880,520', 2, C.paper2, { 'stroke-dasharray': '10 10', opacity: .8 }), dot = S('circle', { cx: 0, cy: 0, r: 9, fill: C.paper }, g), tr = ln(g, '', 3, C.paper, { opacity: .6 });
  var halo = S('circle', { cx: 0, cy: 0, r: 22, fill: 'none', stroke: C.paper, 'stroke-width': 2 }, g); var rp = [0, 1, 2].map(function () { return S('circle', { cx: 0, cy: 0, r: 20, fill: 'none', stroke: C.paper, 'stroke-width': 2 }, g); });
  fillp(g, 'M150,1080 H918 V1280 H150Z', 3.2); ln(g, 'M150,1130 H918 M150,1180 H918', 1.4, C.paper2);
  var kids = [[330, 0], [470, 1], [640, 2]].map(function (q) { var gg = S('g', {}, g); S('circle', { cx: 0, cy: -118, r: 34, fill: 'rgba(8,24,70,.95)', stroke: C.paper, 'stroke-width': 3 }, gg); fillp(gg, 'M-58,0 Q-56,-84 0,-86 Q56,-84 58,0Z', 3); gg.__x = q[0]; gg.__i = q[1]; if (q[1] === 1) ln(gg, 'M30,-70 L96,-170', 5); return gg; });
  var chip = D('chip', 'left:' + (WX + 12) + 'px;top:1296px', 'अगला भारतीय कौन?', el);
  return function (t) {
    SR(t); var a = gs('g11'), p = u(t, a + .3, ge('g11c') - a - .6), x = lerp(190, 880, p), y = (1 - p) * (1 - p) * 980 + 2 * (1 - p) * p * 330 + p * p * 520, xx = (1 - p) * (1 - p) * 190 + 2 * (1 - p) * p * 534 + p * p * 880; set(dot, { cx: xx, cy: y }); set(halo, { cx: xx, cy: y, r: 20 + 6 * Math.sin(t * 6) }); rp.forEach(function (c, i) { var q = ((t * .9 + i / 3) % 1); set(c, { cx: xx, cy: y, r: 14 + 120 * q, opacity: (.6 * (1 - q) * (1 - q)).toFixed(2) }); });
    var d = ''; for (var i = 0; i <= 10; i++) { var q = Math.max(0, p - i * .018), yy = (1 - q) * (1 - q) * 980 + 2 * (1 - q) * q * 330 + q * q * 520, xq = (1 - q) * (1 - q) * 190 + 2 * (1 - q) * q * 534 + q * q * 880; d += (i ? 'L' : 'M') + xq.toFixed(1) + ',' + yy.toFixed(1); } set(tr, { d: d });
    kids.forEach(function (gg, i) { set(gg, { transform: 'translate(' + gg.__x + ',' + (1090 + Math.sin(t * 2.2 + i * 1.7) * 5).toFixed(1) + ') rotate(' + (Math.sin(t * 1.6 + i) * 4).toFixed(2) + ')' }); }); pop(chip, t, a + .3, 14, .35);
  };
});

// ================= FIG 12: India from orbit at night (real NASA imagery) =================
shot(function () { return gs('g12'); }, 57, function (el, s) {
  var f = figure(el, 12, { tag: 'रात का भारत', proxy: 'असली NASA Black Marble 2012 इमेज · सांकेतिक विंडो' });
  var cv = document.createElement('canvas'); cv.width = cv.height = 760; cv.style.cssText = 'left:' + (CX - 380) + 'px;top:' + (WY + 90) + 'px;width:760px;height:760px'; el.appendChild(cv);
  var sv = S('svg', { width: 1080, height: 1920 }, el), ind = S('path', { d: '', fill: 'none', stroke: C.paper, 'stroke-width': 3, 'stroke-linejoin': 'round' }, sv), rim = S('circle', { cx: CX, cy: WY + 470, r: 330, fill: 'none', stroke: C.paper, 'stroke-width': 3, opacity: .8 }, sv);
  var orb = S('ellipse', { cx: CX, cy: WY + 470, rx: 395, ry: 120, fill: 'none', stroke: C.paper2, 'stroke-width': 2, 'stroke-dasharray': '8 10', transform: 'rotate(-18 ' + CX + ' ' + (WY + 470) + ')' }, sv), sat = S('circle', { r: 9, fill: C.paper }, sv); var h1 = D('hd', 'left:' + (WX + 34) + 'px;top:' + (WY + 26) + 'px;font-size:64px', 'अगला भारतीय कौन?', el); var chip = D('chip', 'left:' + (WX + 12) + 'px;top:1296px', 'कमेंट में बताइए', el);
  return function (t) {
    var a = gs('g12'), p = u(t, a, 57 - a), lon0 = 64 + 26 * p, lat0 = 20; sphere(cv, 'black', lon0, lat0, 330, false, 1.9); var R = 330;
    var pts = INDIA.map(function (q) { return proj(q[0], q[1], lon0, lat0, R); }), dd = pts.map(function (q, i) { return (i ? 'L' : 'M') + (CX + q.x).toFixed(1) + ',' + (WY + 470 + q.y).toFixed(1); }).join('') + 'Z'; set(ind, { d: dd, pathLength: 1, 'stroke-dasharray': '1 1.001', 'stroke-dashoffset': (1 - eo(u(t, a + .3, 2.2))).toFixed(3), opacity: .9 });
    var th = (t - a) * .85, ex = 395 * Math.cos(th), ey = 120 * Math.sin(th), ca = Math.cos(-18 * Math.PI / 180), sa = Math.sin(-18 * Math.PI / 180); set(sat, { cx: CX + ex * ca - ey * sa, cy: WY + 470 + ex * sa + ey * ca, opacity: Math.sin(th) > 0 ? .35 : 1 });
    pop(chip, t, a + .3, 14, .35); pop(h1, t, a + .5, 14, .4);
  };
});

// ================= END CARD 57-60 =================
shot(57, DUR + 1, function (el, s) {
  var lg = D('', 'position:absolute;left:' + (CX - 150) + 'px;top:520px;width:300px;height:300px;border-radius:50%;overflow:hidden;border:9px solid #E7F0F9;box-shadow:0 0 0 8px #18336B,0 0 40px rgba(180,220,255,.5);background:#0D1116', '<img src="img/nerdlogic-profile.jpg" style="width:100%;height:100%;display:block">', el, 1);
  var sv = S('svg', { width: 1080, height: 1920 }, el), rA = S('circle', { cx: CX, cy: 670, r: 180, fill: 'none', stroke: C.paper, 'stroke-width': 3, 'stroke-dasharray': '14 10' }, sv), rB = S('circle', { cx: CX, cy: 670, r: 210, fill: 'none', stroke: C.paper2, 'stroke-width': 2, 'stroke-dasharray': '4 12' }, sv);
  var hn = D('hd', 'left:150px;width:768px;top:880px;text-align:center;font-size:84px', '@nerdlogic.co', el), bt = D('', 'position:absolute;left:174px;width:720px;top:1020px;display:flex;justify-content:space-between', '<span class="btn">LIKE</span><span class="btn">SHARE</span><span class="btn">SUBSCRIBE</span>', el), bts = bt.querySelectorAll('.btn');
  var q = D('lb', 'left:150px;width:768px;top:1150px;text-align:center;font-size:42px', 'अगला भारतीय कौन? कमेंट में बताइए', el), cr = D('mn', 'left:150px;width:768px;top:1230px;text-align:center;font-size:22px;color:' + C.paper2, 'आकृतियाँ: ड्रॉइंग · सांकेतिक · NASA Blue/Black Marble: NASA', el);
  return function (t) {
    var a = 57; popS(lg, t, a); set(rA, { transform: 'rotate(' + ((t - a) * 30).toFixed(1) + ' ' + CX + ' 670)' }); set(rB, { transform: 'rotate(' + (-(t - a) * 20).toFixed(1) + ' ' + CX + ' 670)' }); pop(hn, t, a + .25, 14, .4); pop(q, t, a + 1.7, 12, .4);
    [0, 1, 2].forEach(function (i) { var k = Math.max(0, 1 - (((t - a - .5 - i * .45) % 1.4 + 1.4) % 1.4) * 2.4); bts[i].style.background = 'rgba(231,240,249,' + (.12 + .5 * k).toFixed(2) + ')'; bts[i].style.color = k > .4 ? '#0F2350' : '#E7F0F9'; bts[i].style.transform = 'scale(' + (1 + .06 * k) + ')'; });
  };
  function popS(e, t, t0) { var x = u(t, t0, .45); op(e, Math.min(1, x * 3)); e.style.transform = 'scale(' + (.55 + .45 * back(x)) + ')'; }
});
bootPage([['800 80px Hd', 'अआ क़ख़ 0123'], ['600 34px Lb', 'अआ क़ख़ 0123'], ['400 24px Mn', 'अआ 0123 ABC'], ['700 40px NotoD', 'अआ क़ख़ 0123'], ['600 36px NotoD', 'अआ क़ख़ 0123'], ['700 40px NotoD', 'ABC abc 0123 @.'], ['800 80px Hd', 'ABC @.']]);
