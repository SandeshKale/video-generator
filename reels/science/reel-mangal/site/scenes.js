/* Observing Log — the eleven scenes. Each scene is built once; f(t) positions everything as a pure function of t. */
var cpN = 0;
function ball(par, cx, cy, r, base, shade) {
  var g = S('g', {}, par), id = 'cp' + (++cpN), cp = S('clipPath', { id: id }, g); S('circle', { cx: 0, cy: 0, r: r }, cp);
  S('circle', { cx: 0, cy: 0, r: r, fill: shade }, g); var b = S('g', { 'clip-path': 'url(#' + id + ')' }, g); S('circle', { cx: -r * .16, cy: -r * .16, r: r, fill: base }, b);
  g.__c = [cx, cy]; set(g, { transform: 'translate(' + cx + ',' + cy + ')' }); return g;
}
function place(g, s, vis) { set(g, { transform: 'translate(' + g.__c[0] + ',' + g.__c[1] + ') scale(' + Math.max(s, .001) + ')', opacity: vis == null ? (s > .01 ? 1 : 0) : vis }); }
function halo(par, cx, cy, r1, r2) { var g = S('g', {}, par); S('circle', { cx: cx, cy: cy, r: r2, fill: C.ink2 }, g); S('circle', { cx: cx, cy: cy, r: r1, fill: C.ink3 }, g); return g; }
function lbl(par, x, y, txt, sz, col, anchor, wt) { var e = S('text', { x: x, y: y, fill: col || C.chalk, 'font-size': sz || 30, 'text-anchor': anchor || 'middle', 'font-family': "'Khd','NotoD'", 'font-weight': wt || 700 }, par); e.textContent = txt; return e; }
function mlbl(par, x, y, txt, sz, col, anchor) { var e = S('text', { x: x, y: y, fill: col || C.mist, 'font-size': sz || 24, 'text-anchor': anchor || 'start', 'font-family': "'Mono','NotoD'", 'letter-spacing': '.04em' }, par); e.textContent = txt; return e; }
function ptr(e, a, vis) { e.setAttribute('opacity', vis == null ? a : vis); }
var HV = (typeof window.HOOKV === 'number') ? window.HOOKV : 2;   // hook variant (default 2): 0 shipped r1-9, 1 open-loop headline, 2 = 1 + radar pings
var LX0 = 210, LX1 = 858;   // true-scale lane: Earth centre -> Mars centre = 101,415,244 km
var KM = 101415244, MOON = 384400;

// ===================== 1. the red dot is not a star (g1) =====================
shot(0, function () { return gs('g2'); }, function (el, s) {
  eyebrow(el, 'LOG 01 · कल रात');
  var h1 = head(el, 216, HV ? 'वो लाल बिंदु' : 'सितारा नहीं।', 120, C.chalk), hm = head(el, 352, HV ? 'सितारा?' : 'मंगल।', 150, HV ? C.chalk : C.rust); hm.setAttribute('data-ov', '1');
  var tNo = wk('g1', 'नहीं'), stk = HV ? D('', 'position:absolute;left:150px;top:419px;height:10px;width:496px;background:' + C.rust + ';transform-origin:0 50%;transform:scaleX(0);border-radius:4px', '', el) : null, pgs = [];
  var sl = slit(el, { y: 495, h: 845, n: '01', ry: 130, ox: 650, oy: 280, sky: { fade: [60, 72], r0: .01, r1: .5 }, patch: {} });
  var tLock = wk('g1', 'मंगल'), tL = wk('g1', 'लाल'), tSn = wk('g1', 'बिंदु'), ring = lockRing(sl.ov, tLock, 72, 40, true), dg1 = S('g', {}, sl.ov), dgdef = S('defs', {}, sl.ov), dgr = S('radialGradient', { id: 'dotgl' }, dgdef); S('stop', { offset: '0', 'stop-color': '#FF6A3D', 'stop-opacity': .55 }, dgr); S('stop', { offset: '.35', 'stop-color': '#FF6A3D', 'stop-opacity': .38 }, dgr); S('stop', { offset: '.7', 'stop-color': '#E4572E', 'stop-opacity': .12 }, dgr); S('stop', { offset: '1', 'stop-color': '#E4572E', 'stop-opacity': 0 }, dgr);
  var dgl = S('circle', { r: 13, fill: 'url(#dotgl)' }, dg1), dgc = S('circle', { r: 4, fill: '#FF6A3D' }, dg1), dgw = S('circle', { r: 1.3, fill: '#FFF4EA' }, dg1);
  var rsv1 = S('svg', { width: 1080, height: 1920, style: 'position:absolute;left:0;top:0;pointer-events:none' }, el), rln = S('line', { stroke: C.rust, 'stroke-width': 3, 'stroke-linecap': 'round' }, rsv1), rcr = S('g', {}, rsv1); S('line', { x1: -14, y1: 0, x2: 14, y2: 0, stroke: C.rust, 'stroke-width': 3 }, rcr); S('line', { x1: 0, y1: -14, x2: 0, y2: 14, stroke: C.rust, 'stroke-width': 3 }, rcr);
  var snr = S('circle', { fill: 'none', stroke: C.rust, 'stroke-width': 4, opacity: 0 }, sl.ov), fls = S('path', { d: 'M0,845 V130 A384,130 0 0 1 768,130 V845 Z', fill: '#FFE9DC', opacity: 0 }, sl.ov);
  var ld = S('line', { stroke: C.rust, 'stroke-width': 3 }, sl.ov), lp = plate(sl.el, 300, 215, 280, 78, ''), lt = D('kh', 'position:absolute;left:44px;top:14px;font-size:44px;line-height:1.1;color:' + C.chalk + ';white-space:nowrap', 'लाल बिंदु', lp);
  return function (t) {
    var p = u(t, 0, 4.4), ct = t * 1, y0 = 185 + 22 * p, sc = 1 + .10 * p; sl.open(1); sl.upd(t, ct, y0, sc);
    var dx = (.846 + .010 * clamp(ct / 5.75, 0, 1)) * 768, dy = (.205 + .026 * clamp(ct / 5.75, 0, 1)) * 1366, px = 650 + sc * (dx - 650), py = 280 + sc * (dy - 280) - y0;
    sl.sky.set(px, py); sl.patch.set(px, py, 60 + 3 * ct, sl.patch.gx, sl.patch.gy); ring.set(t, px, py, -1); var sk1 = t >= tSn ? clamp(1 - (t - tSn) / .3, 0, 1) : 0; if (sk1 > 0) ring.g.setAttribute('transform', 'translate(' + px.toFixed(1) + ',' + py.toFixed(1) + ') scale(' + (1 - .26 * sk1 * sk1).toFixed(3) + ')'); var se = u(t, tSn, .45); set(snr, { cx: px.toFixed(1), cy: py.toFixed(1), r: (44 + 90 * eo(se)).toFixed(1), opacity: se > 0 && se < 1 ? (.9 * (1 - se)).toFixed(2) : 0 }); set(fls, { opacity: t >= tSn && t < tSn + .2 ? (.15 * (1 - (t - tSn) / .2)).toFixed(3) : 0 }); set(dg1, { transform: 'translate(' + px.toFixed(1) + ',' + py.toFixed(1) + ')' }); dgl.setAttribute('r', (13 + .5 * Math.sin(t * 4.2) + (t >= tLock ? 2 * Math.max(0, 1 - (t - tLock) * 3) : 0) + 2 * sk1).toFixed(2)); dgc.setAttribute('r', (4 + .15 * Math.sin(t * 4.2 + 1)).toFixed(2));
    var sw = u(t, .1, 1.1), ax0 = 440, ay0 = 440, ax1 = 150 + px - 30, ay1 = 495 + py - 8, lx = ax0 + (ax1 - ax0) * eo(sw), ly = ay0 + (ay1 - ay0) * eo(sw), fo = 1 - u(t, 1.7, .6); set(rln, { x1: ax0, y1: ay0, x2: lx, y2: ly, opacity: sw > 0 ? .85 * fo : 0 }); set(rcr, { transform: 'translate(' + lx.toFixed(1) + ',' + ly.toFixed(1) + ') rotate(' + (sw * 90).toFixed(0) + ')', opacity: sw > 0 ? fo : 0 });
    set(ld, { x1: px - 22, y1: py + 20, x2: 470, y2: 215, opacity: u(t, tL - .1, .25) });
    pop(lp, t, tL - .1, 16); lt.innerHTML = t < tLock ? 'लाल बिंदु' : 'मंगल · ग्रह'; lt.style.color = t < tLock ? C.chalk : C.rust;
    if (HV) { var kk = u(t, tLock, .45); hm.innerHTML = t < tLock ? 'सितारा?' : 'मंगल।'; hm.style.color = t < tLock ? C.chalk : C.rust; var sx = t < tLock ? eo(u(t, tNo, .16)) : 0; stk.style.transform = 'scaleX(' + sx.toFixed(3) + ')'; stk.style.opacity = t < tLock ? 1 : 0; hm.style.marginLeft = (t >= tNo && t < tNo + .22 ? Math.sin((t - tNo) * 80) * 5 * (1 - (t - tNo) / .22) : 0) + 'px'; }
    if (HV > 1) { if (!pgs.length) for (var pi = 0; pi < 3; pi++) pgs.push(S('circle', { fill: 'none', stroke: C.rust, 'stroke-width': 3, opacity: 0 }, sl.ov)); pgs.forEach(function (c, i) { var ph = ((t * 1.05 + i / 3) % 1), on = t < tLock + .9 ? 1 : clamp(1 - (t - tLock - .9) / .5, 0, 1); set(c, { cx: px.toFixed(1), cy: py.toFixed(1), r: (18 + 118 * ph).toFixed(1), opacity: (.7 * (1 - ph) * (1 - ph) * on).toFixed(3) }); }); }
    var k = u(t, tLock, .45); op(hm, 1); hm.style.transformOrigin = '0 0'; hm.style.transform = 'scale(' + (1 + (k > 0 && k < 1 ? .14 * Math.sin(k * Math.PI) : 0)) + ')'; h1.style.opacity = 1;
    sl.el.style.transform = 'translate(' + ((t >= tLock && t < tLock + .3 ? Math.sin((t - tLock) * 60) * 4 * (1 - (t - tLock) / .3) : 0) + (t >= tSn && t < tSn + .22 ? Math.sin((t - tSn) * 70) * 2.2 * (1 - (t - tSn) / .22) : 0)) + 'px,0)';
  };
});

// ===================== 2. a straight line up; Mars rises in the evening (g2) =====================
shot(function () { return gs('g2'); }, function () { return gs('g3'); }, function (el, s) {
  eyebrow(el, 'LOG 02 · सीधी रेखा');
  var hd = head(el, 205, '19 फ़रवरी', 96, C.chalk);
  var stamp = D('kh', 'position:absolute;left:470px;top:218px;padding:2px 20px 8px;border:5px solid ' + C.rust + ';color:' + C.rust + ';font-size:58px;line-height:1.08;white-space:nowrap;transform-origin:50% 50%', 'सीधी रेखा', el);
  var dg = S('svg', { width: 1080, height: 1920 }, el), SXc = 232, SY = 478, EX = 610, MX = 800;
  var orb1 = S('path', { d: describeArc(SXc, SY, 378, -24, 24), fill: 'none', stroke: C.line, 'stroke-width': 3 }, dg), orb2 = S('path', { d: describeArc(SXc, SY, 568, -15, 15), fill: 'none', stroke: C.line, 'stroke-width': 3 }, dg);
  var phs = [[SXc, 78], [EX, 27], [MX, 20]].map(function (q) { return S('circle', { cx: q[0], cy: SY, r: q[1], fill: 'none', stroke: C.mist, 'stroke-width': 3, 'stroke-dasharray': '6 8' }, dg); }), hl = halo(dg, SXc, SY, 104, 130), sun = ball(dg, SXc, SY, 78, C.chalk, '#CFC6B0'), ea = ball(dg, EX, SY, 27, C.earth, C.earthd), ma = ball(dg, MX, SY, 20, C.rust, C.rustd);
  var lS = lbl(dg, SXc, 640, 'सूर्य', 34), lE = lbl(dg, EX, 548, 'पृथ्वी', 34, C.earth), lM = lbl(dg, MX, 546, 'मंगल', 34, C.rust);
  var ln = S('line', { x1: SXc + 84, y1: SY, x2: MX - 24, y2: SY, stroke: C.chalk, 'stroke-width': 3, 'stroke-dasharray': '14 12' }, dg);
  var nts = D('mn', 'position:absolute;left:440px;top:612px;width:478px;text-align:right;white-space:nowrap;color:' + C.mist, 'NOT TO SCALE / पैमाना नहीं', el);
  var cx = 222, cy = 726, cm = S('g', {}, dg); S('circle', { cx: cx, cy: cy, r: 50, fill: C.ink2, stroke: C.line, 'stroke-width': 3 }, cm);
  [[0, -1], [1, 0], [0, 1], [-1, 0]].forEach(function (q) { S('line', { x1: cx + q[0] * 50, y1: cy + q[1] * 50, x2: cx + q[0] * 62, y2: cy + q[1] * 62, stroke: C.mist, 'stroke-width': 3 }, cm); }); lbl(cm, cx + 84, cy + 9, 'पू', 26, C.chalk);
  var ray = S('line', { x1: cx, y1: cy, x2: cx, y2: cy, stroke: C.rust, 'stroke-width': 5, 'stroke-linecap': 'round' }, dg), rd = S('circle', { cx: cx, cy: cy, r: 9, fill: C.rust }, dg);
  var enel = D('mn', 'position:absolute;left:150px;top:782px;color:' + C.mist, 'पूर्व से ज़रा उत्तर', el);
  var rise = D('sc', 'position:absolute;left:372px;top:690px;font-size:88px;line-height:1;color:' + C.chalk, cells('18:05', .5), el), rt = D('mn', 'position:absolute;left:376px;top:782px;color:' + C.rust, 'उगता मंगल', el);
  var bx0 = 650, bx1 = 898, by = 742, bg = S('rect', { x: bx0, y: by, width: bx1 - bx0, height: 18, fill: C.ink3 }, dg), bf = S('rect', { x: bx0, y: by, width: 0, height: 18, fill: C.rust }, dg), bd = S('circle', { cx: bx0, cy: by + 9, r: 14, fill: C.rust }, dg);
  var bl = D('mn', 'position:absolute;left:' + bx0 + 'px;top:712px;color:' + C.chalk, 'उदय', el), br = D('mn', 'position:absolute;left:478px;top:644px;width:440px;font-size:22px;text-align:right;white-space:nowrap;color:' + C.chalk, 'दिल्ली · उदय 18:05 · अस्त 07:16', el), bt = D('mn', 'position:absolute;left:' + (bx1 - 190) + 'px;top:712px;width:190px;text-align:right;color:' + C.mist, 'रातभर', el);
  var A = shotA(s), tE = wk('g2', 'पृथ्वी'), tS = wk('g2', 'सूर्य'), tM = wk('g2', 'मंगल'), tLn = wk('g2', 'सीधी'), tSh = wk('g2', 'शाम'), tUp = wk('g2', 'उगेगा'), tNi = wk('g2', 'रातभर');
  var s1 = slit(el, { y: 830, h: 510, n: '02', ry: 110, ox: 384, oy: 900 }), s2 = slit(el, { y: 830, h: 510, n: '05', ry: 110, ox: 384, oy: 700, fl: 'saturate(.5) brightness(.72) contrast(1.06)', tint: '#8EA3D6', ta: .55 });
  return function (t) {
    pop(hd, t, A + .02, 18, .3); var k1 = popS(stamp, t, tLn, -4, .4);
    place(ea, back(u(t, tE, .45)), 1); place(sun, back(u(t, Math.min(tS, A + .25), .45)), 1); place(ma, back(u(t, tM, .45)), 1); [tS, tE, tM].forEach(function (tt, i) { phs[i].setAttribute('opacity', (1 - u(t, tt, .25)) * (.6 + .4 * Math.sin(t * 4 + i))); }); ptr(hl, u(t, Math.min(tS, A + .25), .3)); ptr(lE, u(t, tE + .15, .2)); ptr(lS, u(t, Math.min(tS, A + .25) + .15, .2)); ptr(lM, u(t, tM + .15, .2));
    ptr(orb1, u(t, tE + .1, .3)); ptr(orb2, u(t, tM + .1, .3));
    var lk = eo(u(t, tLn, .8)); set(ln, { x2: SXc + 84 + (MX - 24 - SXc - 84) * lk, 'stroke-dashoffset': -(t * 26).toFixed(1), opacity: lk > 0 ? 1 : 0 });
    op(nts, u(t, tS, .3));
    // compass + rise
    var cK = u(t, tSh - .1, .35); ptr(cm, cK); var rK = eo(u(t, tUp - .1, .5)), ax = Math.sin(71 * Math.PI / 180), ay = -Math.cos(71 * Math.PI / 180); set(ray, { x2: cx + ax * 74 * rK, y2: cy + ay * 74 * rK, opacity: rK > 0 ? 1 : 0 }); set(rd, { cx: cx + ax * 74 * rK, cy: cy + ay * 74 * rK, r: 9 + 2.5 * Math.sin(t * 7), opacity: rK > 0 ? 1 : 0 });
    pop(enel, t, tUp, 10); pop(rise, t, tUp + .05, 16); pop(rt, t, tUp + .2, 10);
    var nk = eo(u(t, tNi, 1.5)); set(bf, { width: (bx1 - bx0) * nk }); set(bd, { cx: bx0 + (bx1 - bx0) * nk }); ptr(bg, u(t, tUp, .3)); ptr(bf, u(t, tUp, .3)); ptr(bd, u(t, tUp, .3)); pop(bl, t, tUp + .1, 8); pop(br, t, tUp + .25, 8); pop(bt, t, tNi, 8);
    // slit: telescopes at dusk -> golden horizon at the word "evening"
    var o1 = u(t, A + .1, .45); s1.open(eo(o1)); var p1 = u(t, A, tSh - A + .3);
    s1.upd(t, 1.2 + (t - A) * .9, 500 + 24 * p1, 1 + .06 * p1);
    var wp = u(t, tSh, .3); s2.el.style.visibility = wp > 0 ? 'visible' : 'hidden'; s2.el.style.clipPath = wp >= 1 ? 'none' : 'inset(0 ' + (100 - 100 * eio(wp)) + '% 0 0)';
    var p2 = u(t, tSh, 3.2); s2.upd(t, .3 + (t - tSh) * .7, 560 - 36 * p2, 1 + .06 * p2);
  };
});
function describeArc(cx, cy, r, a0, a1) { var p = function (a) { return [(cx + r * Math.cos(a * Math.PI / 180)).toFixed(1), (cy + r * Math.sin(a * Math.PI / 180)).toFixed(1)]; }, s = p(a0), e = p(a1); return 'M' + s[0] + ',' + s[1] + ' A' + r + ',' + r + ' 0 0 1 ' + e[0] + ',' + e[1]; }

// ===================== 3. how far? a true-length lane (g3) =====================
shot(function () { return gs('g3'); }, function () { return gs('g4'); }, function (el, s) {
  eyebrow(el, 'LOG 03 · दूरी');
  var hd = head(el, 222, 'कितनी दूर?', 112, C.chalk);
  var ctr = D('sc', 'position:absolute;left:150px;top:346px;font-size:122px;line-height:1.05;color:' + C.chalk, '', el), unit = D('mn', 'position:absolute;left:800px;top:442px;font-size:34px;color:' + C.mist, 'km', el);
  var kl = D('kh', 'position:absolute;left:150px;top:488px;font-size:62px;line-height:1.1;white-space:nowrap;color:' + C.cyan, '<span class="w1">10</span> <span class="w2">करोड़</span> <span class="w3">14</span> <span class="w4">लाख</span> <span class="w5" style="color:' + C.mist + '">km</span>', el);
  var sp = [1, 2, 3, 4, 5].map(function (i) { return kl.querySelector('.w' + i); });
  var dg = S('svg', { width: 1080, height: 1920 }, el), LY = 668;
  var skl = S('line', { x1: LX0, y1: LY, x2: LX1, y2: LY, stroke: C.line, 'stroke-width': 4, 'stroke-dasharray': '10 12' }, dg), lane = S('line', { x1: LX0, y1: LY, x2: LX0, y2: LY, stroke: C.mist, 'stroke-width': 6, 'stroke-linecap': 'round' }, dg);
  var ticks = S('g', {}, dg), tk = [];
  for (var i = 0; i < 264; i++) { tk.push(S('line', { x1: LX0 + i * (LX1 - LX0) / 264, y1: LY - 38, x2: LX0 + i * (LX1 - LX0) / 264, y2: LY - 14, stroke: i % 2 ? C.cyand : C.cyan, 'stroke-width': 1.4 }, ticks)); }
  [LX0, LX1].forEach(function (x, i) { S('circle', { cx: x, cy: LY, r: i ? 22 : 32, fill: 'none', stroke: C.mist, 'stroke-width': 3, 'stroke-dasharray': '6 8', opacity: .6 }, dg); }); var hlE = halo(dg, LX0, LY, 44, 58), ea = ball(dg, LX0, LY, 32, C.earth, C.earthd), hlM = halo(dg, LX1, LY, 32, 42), ma = ball(dg, LX1, LY, 22, C.rust, C.rustd);
  var lE = lbl(dg, LX0, LY + 68, 'पृथ्वी', 32, C.earth), lM = lbl(dg, LX1, LY + 62, 'मंगल', 32, C.rust);
  var mo = S('g', {}, dg); S('circle', { cx: LX0 + 2.5, cy: LY - 52, r: 4, fill: C.chalk }, mo); S('line', { x1: LX0 + 2.5, y1: LY - 46, x2: LX0 + 2.5, y2: LY - 40, stroke: C.chalk, 'stroke-width': 2 }, mo); lbl(mo, LX0 + 14, LY - 56, 'चंद्रमा', 24, C.chalk, 'start');
  var mc = D('mn', 'position:absolute;left:300px;top:732px;color:' + C.cyan + ';width:470px;text-align:center', '', el);
  var ldr = S('polyline', { points: LX1 + ',' + (LY + 76) + ' ' + LX1 + ',830', fill: 'none', stroke: C.rust, 'stroke-width': 3, 'stroke-dasharray': '8 8' }, dg);
  var sl = slit(el, { y: 790, h: 550, n: '03', ry: 110, ox: 384, oy: 600, tag: 'AI वीडियो (प्रतीकात्मक)' });
  var A = shotA(s), tQ = wk('g3', 'सवाल'), tH = wk('g3', 'हमसे'), tD = wk('g3', 'दूर'), tLg = wk('g3', 'लगभग'), tK = wk('g3', 'करोड़'), tKm = wk('g3', 'किलोमीटर'), tL = wk('g3', 'लाख'), t14 = wk('g3', '14');
  var cEnd = Math.max(tLg + 1.2, tKm - .1);
  return function (t) {
    pop(hd, t, tQ, 20); place(ea, back(u(t, tH, .4)), 1); ptr(hlE, u(t, tH, .3)); ptr(lE, u(t, tH + .2, .2));
    set(skl, { 'stroke-dashoffset': -(t * 30).toFixed(1) }); var lk = eo(u(t, tD - .1, .9)); set(lane, { x2: LX0 + (LX1 - LX0) * lk, opacity: lk > 0 ? 1 : 0 }); place(ma, back(u(t, tD + .6, .4)), 1); ptr(hlM, u(t, tD + .6, .3)); ptr(lM, u(t, tD + .8, .2)); ptr(ldr, u(t, tD + 1.2, .3));
    var cv = KM * eo(u(t, tLg, cEnd - tLg)); setCells(ctr, t < tLg ? '0' : inr(cv), .5); op(ctr, u(t, tQ + .2, .3)); op(unit, u(t, tLg, .2));
    [[sp[0], tK - .12], [sp[1], tK - .05], [sp[2], t14 - .08], [sp[3], tL - .05], [sp[4], tKm - .1]].forEach(function (q) { var x = u(t, q[1], .3); q[0].style.opacity = x; q[0].style.display = 'inline-block'; q[0].style.transform = 'translateY(' + (1 - eo(x)) * 16 + 'px)'; });
    var nT = Math.round(264 * eo(u(t, tK, 1.7))); tk.forEach(function (e, i) { e.setAttribute('opacity', i < nT ? 1 : 0); });
    ptr(mo, u(t, tK, .3)); mc.innerHTML = nT > 0 ? '<span style="color:' + C.chalk + '">' + nT + '</span> × चंद्रमा तक की दूरी' : ''; op(mc, nT > 0 ? 1 : 0);
    sl.open(eo(u(t, A + .25, .5))); var p = u(t, A, 6); sl.upd(t, (t - A) * .6, 400 - 20 * p, 1 + .08 * p);
  };
});

// ===================== 4. the bike, 60 km/h, non-stop (g4) =====================
shot(function () { return gs('g4'); }, function () { return gs('g5'); }, function (el, s) {
  eyebrow(el, 'LOG 04 · मोटरसाइकिल');
  var hd = head(el, 200, 'एक मोटरसाइकिल', 100, C.chalk);
  var sl = slit(el, { y: 330, h: 690, n: '07', ry: 120, ox: 384, oy: 500 });
  var c1 = plate(sl.el, 24, 30, 250, 66, ''), c1t = D('kh', 'position:absolute;left:44px;top:10px;font-size:38px;line-height:1.2;color:' + C.amber + ';white-space:nowrap', 'बिना रुके', c1);
  var c2 = plate(sl.el, 24, 112, 250, 66, ''), c2t = D('kh', 'position:absolute;left:44px;top:10px;font-size:38px;line-height:1.2;color:' + C.amber + ';white-space:nowrap', 'मंगल की ओर', c2);
  var dg = S('svg', { width: 1080, height: 1920 }, el), dcx = 290, dcy = 1170, dr = 112;
  var dial = S('g', {}, dg); S('path', { d: describeArc2(dcx, dcy, dr, 180, 360), fill: 'none', stroke: C.ink3, 'stroke-width': 18 }, dial); var dfill = S('path', { d: '', fill: 'none', stroke: C.amber, 'stroke-width': 18 }, dial);
  for (var i = 0; i <= 12; i++) { var an = (180 + i * 15) * Math.PI / 180; S('line', { x1: dcx + Math.cos(an) * (dr - 24), y1: dcy + Math.sin(an) * (dr - 24), x2: dcx + Math.cos(an) * (dr - (i % 2 ? 34 : 40)), y2: dcy + Math.sin(an) * (dr - (i % 2 ? 34 : 40)), stroke: C.mist, 'stroke-width': 3 }, dial); }
  var nd = S('line', { x1: dcx, y1: dcy, x2: dcx - dr + 20, y2: dcy, stroke: C.chalk, 'stroke-width': 6, 'stroke-linecap': 'round' }, dial); S('circle', { cx: dcx, cy: dcy, r: 12, fill: C.chalk }, dial);
  var spd = D('sc', 'position:absolute;left:150px;top:1186px;width:280px;text-align:center;font-size:84px;line-height:1;color:' + C.amber, '60', el), spu = D('mn', 'position:absolute;left:150px;top:1276px;width:280px;text-align:center;color:' + C.mist, 'km/h', el);
  var od = plate(el, 480, 1070, 438, 186, 'चला हुआ'), odv = D('sc', 'position:absolute;left:30px;top:50px;font-size:84px;line-height:1.05;color:' + C.chalk, '', od), odu = D('mn', 'position:absolute;right:26px;top:78px;color:' + C.mist, 'km', od), odn = D('mn', 'position:absolute;left:30px;top:146px;color:' + C.amber, '1 सेकंड = 1 घंटा', od);
  var LL = 1300, lg = S('g', {}, dg); S('line', { x1: 190, y1: LL, x2: 878, y2: LL, stroke: C.ink3, 'stroke-width': 6 }, lg); var bl = S('line', { x1: 190, y1: LL, x2: 190, y2: LL, stroke: C.amber, 'stroke-width': 6 }, lg);
  S('circle', { cx: 168, cy: LL, r: 14, fill: C.earth }, lg); S('circle', { cx: 900, cy: LL, r: 11, fill: C.rust }, lg); var bd = S('circle', { cx: 190, cy: LL, r: 8, fill: C.amber }, lg); var lq = lbl(lg, 790, LL + 38, 'मंगल', 26, C.rust, 'middle');
  var A = shotA(s), t60 = wk('g4', '60'), tB = wk('g4', 'बिना'), tSd = wk('g4', 'ओर'), tMn = wk('g4', 'मंगल'), tBk = wk('g4', 'मोटरसाइकिल');
  return function (t) {
    pop(hd, t, A + .02, 18, .3); sl.open(eo(u(t, A + .1, .5))); var p = u(t, A, 5); sl.upd(t, .4 + (t - A) * .95, 250 - 40 * p, 1 + .07 * p);
    popS(c1, t, tB - .1, 0, .35); popS(c2, t, tSd - .1, 0, .35);
    var k = u(t, t60 - .05, .6), v = 60 * (1 - Math.pow(1 - k, 3)) * (1 + (k >= 1 ? .018 * Math.sin(t * 11) : 0)); var ang = (180 + clamp(v, 0, 120) * 1.5) * Math.PI / 180;
    set(nd, { x2: dcx + Math.cos(ang) * (dr - 22), y2: dcy + Math.sin(ang) * (dr - 22) }); set(dfill, { d: v > 1 ? describeArc2(dcx, dcy, dr, 180, 180 + clamp(v, 1, 120) * 1.5) : '' }); ptr(dial, u(t, Math.min(tBk - .1, A + .5), .3)); pop(spd, t, t60 - .05, 12); pop(spu, t, t60 + .1, 8);
    pop(od, t, t60 - .05, 14); var km = Math.max(0, (t - t60)) * 60; setCells(odv, inr(km), .5);
    var q = u(t, tMn - .1, .4); ptr(lg, q); var pr = clamp((t - t60) / 4.5, 0, 1) * .045; set(bl, { x2: 190 + 688 * pr }); set(bd, { cx: 190 + 688 * pr }); ptr(lq, u(t, tMn, .3));
  };
});
function describeArc2(cx, cy, r, a0, a1) { var p = function (a) { return [(cx + r * Math.cos(a * Math.PI / 180)).toFixed(1), (cy + r * Math.sin(a * Math.PI / 180)).toFixed(1)]; }, s = p(a0), e = p(a1); return 'M' + s[0] + ',' + s[1] + ' A' + r + ',' + r + ' 0 ' + ((a1 - a0) > 180 ? 1 : 0) + ' 1 ' + e[0] + ',' + e[1]; }

// ===================== 5. 193 years; the year odometer (g5) =====================
shot(function () { return gs('g5'); }, function () { return gs('g6'); }, function (el, s) {
  eyebrow(el, 'LOG 05 · सफ़र का समय');
  var big = D('sc', 'position:absolute;left:150px;top:196px;font-size:300px;line-height:1.02;color:' + C.chalk, '193', el), sal = D('hd', 'left:610px;top:316px;font-size:130px;color:' + C.rust, 'वर्ष', el);
  var yl = D('mn', 'position:absolute;left:150px;top:546px;color:' + C.mist, 'साल का मीटर', el), yo = D('sc', 'position:absolute;left:150px;top:582px;font-size:140px;line-height:1.05;color:' + C.amber, '', el);
  var cp = plate(el, 520, 596, 398, 116, 'समय तेज़'), cpv = D('mn', 'position:absolute;left:38px;top:54px;font-size:26px;color:' + C.chalk, '', cp);
  var dg = S('svg', { width: 1080, height: 1920 }, el), LY = 812;
  S('line', { x1: LX0, y1: LY, x2: LX1, y2: LY, stroke: C.ink3, 'stroke-width': 8, 'stroke-linecap': 'round' }, dg); var fl = S('line', { x1: LX0, y1: LY, x2: LX0, y2: LY, stroke: C.amber, 'stroke-width': 8, 'stroke-linecap': 'round' }, dg);
  [2050, 2100, 2150, 2200].forEach(function (y) { var x = LX0 + (LX1 - LX0) * (y - 2027) / 193; S('line', { x1: x, y1: LY - 18, x2: x, y2: LY + 18, stroke: C.mist, 'stroke-width': 3 }, dg); mlbl(dg, x, LY + 52, String(y), 24, C.mist, 'middle'); });
  halo(dg, LX0, LY, 38, 50); ball(dg, LX0, LY, 28, C.earth, C.earthd); var hm = halo(dg, LX1, LY, 28, 38), ma = ball(dg, LX1, LY, 21, C.rust, C.rustd); var bd = S('circle', { cx: LX0, cy: LY, r: 11, fill: C.amber }, dg), ring = lockRing(dg, 9999, 60, 36), cmt = [0, 1, 2].map(function () { return S('circle', { cx: LX0, cy: LY, r: 7, fill: C.amber, opacity: 0 }, dg); });
  lbl(dg, LX0, LY - 58, '2027', 28, C.chalk); var l22 = lbl(dg, LX1, LY - 58, '2220', 28, C.rust);
  var pl = plate(el, 150, 920, 768, 416, 'मान्यताएँ'), rows = ['60 km/h की रफ़्तार', 'बिना रुके', 'सीधी रेखा', 'मंगल सबसे पास'], rr = rows.map(function (r, i) { var d = D('', 'position:absolute;left:34px;top:' + (62 + i * 84) + 'px;display:flex;align-items:center;gap:22px;width:700px', '<span class="bx" style="width:26px;height:26px;border:3px solid ' + C.line + ';display:inline-block;flex:none"></span><span class="kh" style="font-size:50px;line-height:1.1;color:' + C.chalk + '">' + r + '</span>', pl); return d; });
  var A = shotA(s), t0 = A + .35, tY = wk('g5', '2220'), t193 = Math.min(wk('g5', '193'), A + .55), tRoll = Math.max(t0 + 1.6, tY - .05), tAss = Math.max(t193 + .5, A + 1.6);
  return function (t) {
    pop(big, t, t193 - .2, 30, .45); big.style.transformOrigin = '0 80%'; big.style.transform += ' scale(' + (1 + .16 * (1 - eo(u(t, t193 - .2, .5)))) + ')'; pop(sal, t, t193 + .05, 16);
    var r = u(t, t0, tRoll - t0), yr = 2027 + 193 * r; setCells(yo, String(Math.floor(yr + .0001)), .5); op(yl, 1);
    var N = Math.round(193 / (tRoll - t0)); cpv.innerHTML = '1 सेकंड ≈ ' + N + ' साल'; pop(cp, t, A + .3, 14);
    set(fl, { x2: LX0 + (LX1 - LX0) * r }); set(bd, { cx: LX0 + (LX1 - LX0) * r });
    var arr = r >= .999; ring.set(t - (tRoll - 9999 * 0 - 0) + 0, 0, 0, 0); ring.set(t, LX1, LY, arr ? tRoll : 9999); ptr(ring.g, arr ? u(t, tRoll, .2) : 0); ptr(l22, u(t, tRoll - .5, .3));
    if (t > tRoll) { cmt.forEach(function (c, i) { var ph = (((t - tRoll) / 1.5) + i / 3) % 1; set(c, { cx: (LX0 + (LX1 - LX0) * ph).toFixed(1), opacity: (Math.sin(ph * Math.PI) * .9).toFixed(2) }); }); l22.setAttribute('font-size', (28 + 5 * (.5 + .5 * Math.sin((t - tRoll) * 5))).toFixed(1)); set(bd, { r: (11 + 3 * Math.sin((t - tRoll) * 7)).toFixed(1) }); }
    var tSw5 = tAss + 3 * .38 + .4, hi5 = t >= tSw5 ? Math.floor((t - tSw5) / .55) % 4 : -1;
    pop(pl, t, A + .2, 20, .4); rr.forEach(function (d, i) { d.style.background = i === hi5 ? 'rgba(143,227,255,.12)' : 'transparent'; var q = u(t, tAss + i * .38, .3); op(d, .3 + .7 * q); d.style.transform = 'translateX(' + (1 - eo(q)) * 30 + 'px)'; d.querySelector('.bx').style.background = q >= 1 ? C.rust : 'transparent'; d.querySelector('.bx').style.borderColor = q >= 1 ? C.rust : C.line; });
  };
});

// ===================== 6. THE RACE LANE: light vs bike at x100 (g6) =====================
shot(function () { return gs('g6'); }, function () { return gs('g7'); }, function (el, s) {
  eyebrow(el, 'LOG 06 · रोशनी की रफ़्तार');
  var sa = slit(el, { y: 215, h: 530, n: '09', ry: 100, ox: 384, oy: 700, sky: {} });
  D('', 'position:absolute;left:0;top:0;width:768px;height:530px;background:rgba(7,11,26,.62)', '', sa.win, 1);
  var ov = sa.ov, LXa = 90, LXb = 678, LYa = 262, LL = LXb - LXa;
  S('line', { x1: LXa, y1: LYa, x2: LXb, y2: LYa, stroke: C.line, 'stroke-width': 6, 'stroke-linecap': 'round' }, ov); var trail = S('line', { x1: LXa, y1: LYa, x2: LXa, y2: LYa, stroke: C.cyan, 'stroke-width': 5, 'stroke-linecap': 'round' }, ov);
  halo(ov, LXa, LYa, 50, 64); ball(ov, LXa, LYa, 34, C.earth, C.earthd); halo(ov, LXb, LYa, 34, 46); ball(ov, LXb, LYa, 24, C.rust, C.rustd); var ldot = S('g', {}, ov); S('circle', { r: 26, fill: C.ink3 }, ldot); S('circle', { r: 17, fill: C.cyand }, ldot); S('circle', { r: 11, fill: C.cyan }, ldot);
  var ckp = plate(sa.el, 36, 30, 250, 128, 'घड़ी'), ck = D('sc', 'position:absolute;left:24px;top:36px;font-size:76px;line-height:1.1;color:' + C.cyan, '', ckp);
  var xp = plate(sa.el, 470, 30, 262, 100, 'समय की रफ़्तार'), xv = D('', 'position:absolute;left:28px;top:46px;display:flex;align-items:center;gap:14px;color:' + C.chalk, ico('watch', 36, C.cyan) + '<span class="sc" style="font-size:52px;line-height:1">×200</span>', xp);
  var bk = plate(sa.el, 36, 330, 330, 96, 'मोटरसाइकिल'), bkv = D('sc', 'position:absolute;left:26px;top:30px;font-size:60px;line-height:1.1;color:' + C.amber, '<span>5.6</span><span class="mn" style="font-size:26px;color:' + C.mist + '"> km</span>', bk);
  var bar = S('polyline', { points: (LXa + 30) + ',' + (LYa + 38) + ' ' + (LXa + 30) + ',330', fill: 'none', stroke: C.amber, 'stroke-width': 3, 'stroke-dasharray': '6 6' }, ov), bt = S('rect', { x: LXa + 24, y: LYa - 14, width: 6, height: 14, fill: C.amber }, ov);
  var ar = D('kh', 'position:absolute;left:36px;top:446px;font-size:54px;line-height:1.1;color:' + C.cyan + ';white-space:nowrap', '5 मिनट 38 सेकंड', sa.el);
  var sb = plate(el, 150, 780, 768, 250, 'दौड़ का नतीजा'), r1 = D('', 'position:absolute;left:30px;top:64px;width:708px', '', sb), r2 = D('', 'position:absolute;left:30px;top:150px;width:708px', '', sb);
  r1.innerHTML = '<div class="mn" style="color:' + C.cyan + '">रोशनी · 338 सेकंड</div><div style="height:22px;background:' + C.ink3 + ';margin-top:8px"><div class="b1" style="height:22px;width:0;background:' + C.cyan + '"></div></div>';
  r2.innerHTML = '<div class="mn" style="color:' + C.amber + '">मोटरसाइकिल · 5.6 km</div><div style="height:22px;background:' + C.ink3 + ';margin-top:8px"><div class="b2" style="height:22px;width:3px;background:' + C.amber + '"></div></div>';
  var b1 = r1.querySelector('.b1'), sbn = D('mn', 'position:absolute;right:26px;top:14px;color:' + C.mist, '1 सेकंड = 200 सेकंड', sb);
  var sbB = slit(el, { y: 800, h: 540, n: '12', ry: 110, ox: 361, oy: 620, tag: 'बड़ी दूरबीन जैसा दृश्य (प्रतीकात्मक) · AI वीडियो' }); sbB.tag.style.bottom = '98px'; sbB.win.style.background = '#000';
  var sbs = D('', 'position:absolute;left:0;bottom:0;width:768px;height:84px;background:' + C.ink + ';display:flex;align-items:center;gap:22px;padding:0 140px 0 24px;box-sizing:border-box', '<span class="sc" style="font-size:60px;color:' + C.rust + ';line-height:1">−5:38</span><span class="kh" style="font-size:32px;color:' + C.chalk + ';line-height:1.1;white-space:nowrap">मंगल का 5 मिनट पुराना रूप</span>', sbB.win, 1);
  var phd = D('', 'position:absolute;left:150px;top:1070px;width:768px;height:270px;box-sizing:border-box;border:3px dashed ' + C.line + ';border-radius:384px 384px 0 0 / 110px 110px 0 0', '<div class="mn" style="position:absolute;left:24px;bottom:18px;color:' + C.mist + '">12 · दूरबीन से मंगल</div>', el), phs = D('', 'position:absolute;top:0;width:3px;height:100%;background:rgba(143,227,255,.5)', '', phd), pdt = D('', 'position:absolute;left:384px;top:140px;border-radius:50%;background:' + C.rust, '', phd), pdr = D('', 'position:absolute;left:384px;top:140px;border-radius:50%;border:2px solid ' + C.rust, '', phd);
  var A = shotA(s), tArr = we('g6', 'सेकंड'), tStart = tArr - 1.69, tEnd = tArr, tY = wk('g6', 'यानी');
  return function (t) {
    sa.open(eo(u(t, A + .08, .45))); var p = u(t, A, 6); sa.upd(t, Math.min(3.78, (t - A) * .72), 330 - 24 * p, 1 + .05 * p);
    var f = clamp((t - tStart) / 1.69, 0, 1), x = LXa + LL * f; set(ldot, { transform: 'translate(' + x + ',' + LYa + ')', opacity: t >= tStart - .2 ? 1 : 0 }); set(trail, { x2: x }); ldot.firstChild.setAttribute('r', 26 + 5 * Math.sin(t * 9));
    var sec = f * 338; setCells(ck, Math.floor(sec / 60) + ':' + ('0' + Math.floor(sec % 60)).slice(-2), .5); pop(ckp, t, A + .1, 12); pop(xp, t, A + .15, 12); ptr(bk, u(t, tStart + .4, .3)); ptr(bar, u(t, tStart + .4, .3)); ptr(bt, u(t, tStart + .4, .3));
    pop(ar, t, tEnd - .1, 14); set(b1, { style: 'width:' + (f * 100) + '%;height:22px;background:' + C.cyan }); b1.style.width = (f * 100) + '%';
    var sbv = 1 - u(t, tY - .12, .12); pop(sb, t, A + .25, 14); sb.style.display = t >= tY - .1 ? 'none' : 'block';
    var k = eo(u(t, tY - .05, .5)); sbB.open(k); phd.style.opacity = k > 0 ? 0 : 1; phs.style.left = (((t - A) * 150) % 760) + 'px'; var pg = u(t, A + .2, tArr - A - .2), pr = 5 + 22 * eo(pg), pq = ((t - A) % 1.1) / 1.1; pdt.style.cssText += ';width:' + (2 * pr).toFixed(1) + 'px;height:' + (2 * pr).toFixed(1) + 'px;margin:' + (-pr).toFixed(1) + 'px 0 0 ' + (-pr).toFixed(1) + 'px;box-shadow:0 0 ' + (10 + 14 * pg).toFixed(0) + 'px rgba(228,87,46,.6)'; pdr.style.cssText += ';width:' + (2 * (pr + 8 + 40 * pq)).toFixed(1) + 'px;height:' + (2 * (pr + 8 + 40 * pq)).toFixed(1) + 'px;margin:' + (-(pr + 8 + 40 * pq)).toFixed(1) + 'px 0 0 ' + (-(pr + 8 + 40 * pq)).toFixed(1) + 'px;opacity:' + (1 - pq).toFixed(2); phd.style.borderColor = 'rgba(143,227,255,' + (.35 + .25 * Math.sin((t - A) * 5)).toFixed(2) + ')'; phd.style.transform = 'scale(1,' + (1 + .012 * Math.sin(t * 3)) + ')'; var q = u(t, tY, shotB(s) - tY); sbB.upd(t, .2 + (t - tY) * .9, 412, .5 * (1 + .08 * q)); sbs.firstChild.style.opacity = t > tY + .7 ? (.35 + .65 * (.5 + .5 * Math.cos((t - tY - .7) * 5.2))).toFixed(2) : 1;
  };
});

// ===================== 7. not a record year: four true-scale bars (g7) =====================
shot(function () { return gs('g7'); }, function () { return gs('g8'); }, function (el, s) {
  eyebrow(el, 'LOG 07 · पिछली नज़दीकियाँ');
  var hd = head(el, 222, 'रिकॉर्ड नहीं', 104, C.chalk);
  var dg = S('svg', { width: 1080, height: 1920 }, el), PX = 56, X0 = 210; function bx(v) { return X0 + v * PX; }
  var rl = S('g', {}, dg); for (var i = 0; i <= 10; i++) S('line', { x1: bx(i), y1: 396, x2: bx(i), y2: i % 5 ? 410 : 420, stroke: C.mist, 'stroke-width': i % 5 ? 2 : 3 }, rl); mlbl(rl, bx(0), 388, '0', 24, C.mist, 'middle'); mlbl(rl, bx(5), 388, '5', 24, C.mist, 'middle'); mlbl(rl, bx(10), 388, '10', 24, C.mist, 'middle'); mlbl(rl, 790, 388, 'करोड़ km', 24, C.mist, 'start');
  var B = [['2003', 5.58, C.chalk, C.ink, 470], ['2018', 5.76, C.mist, C.ink, 596], ['2025', 9.61, C.earthd, C.chalk, 722], ['2027', 10.14, C.rust, C.ink, 848]], bars = B.map(function (b) {
    S('rect', { x: X0, y: b[4], width: b[1] * PX, height: 76, fill: 'none', stroke: C.line, 'stroke-width': 2, 'stroke-dasharray': '8 9' }, dg);
    var g = S('g', {}, dg), r = S('rect', { x: X0, y: b[4], width: 0, height: 76, fill: b[2] }, g), sh = S('rect', { x: X0, y: b[4] + 62, width: 0, height: 14, fill: 'rgba(0,0,0,.18)' }, g), y = S('text', { x: X0 + 18, y: b[4] + 58, fill: b[3], 'font-size': 56, 'font-family': "'Ser',serif", 'font-style': 'italic' }, g); y.textContent = b[0];
    var v = S('text', { x: X0, y: b[4] + 58, fill: C.chalk, 'font-size': 50, 'font-family': "'Ser',serif", 'font-style': 'italic' }, g); v.textContent = b[1].toFixed(2); return { g: g, r: r, y: y, v: v, b: b, sh: sh };
  });
  var halfX = bx(10.14 / 2), hf = S('line', { x1: halfX, y1: 424, x2: halfX, y2: 940, stroke: C.cyan, 'stroke-width': 3, 'stroke-dasharray': '10 9' }, dg), hfl = lbl(dg, halfX, 1000, 'आधी दूरी', 32, C.cyan);
  var org = ball(dg, X0, 440, 14, C.earth, C.earthd); S('line', { x1: X0, y1: 424, x2: X0, y2: 940, stroke: C.line, 'stroke-width': 3 }, dg);
  var rs = D('kh', 'position:absolute;left:380px;top:488px;padding:0 18px 6px;border:4px solid ' + C.rust + ';color:' + C.rust + ';font-size:42px;line-height:1.1;white-space:nowrap;transform-origin:50% 50%', 'रिकॉर्ड', el);
  var sw = D('', 'position:absolute;left:0;top:0;width:4px;height:500px;background:' + C.cyan, '', el, 1);
  var rp = plate(el, 150, 1050, 768, 280, 'इस बार, 2003 के मुक़ाबले'), rpv = D('sc', 'position:absolute;left:30px;top:50px;font-size:178px;line-height:1.05;color:' + C.rust, '1.8×', rp), rpd = D('hd', 'left:470px;top:96px;font-size:110px;color:' + C.chalk, 'दूर', rp), rps = D('mn', 'position:absolute;left:34px;top:236px;color:' + C.mist, '10.14 करोड़ km ÷ 5.58 करोड़ km', rp);
  var A = shotA(s), tY = wk('g7', 'यह'), tR = wk('g7', 'रिकॉर्ड'), tN = wk('g7', 'नज़दीकी'), t03 = wk('g7', '2003'), tH = wk('g7', 'आधी');
  var times = [t03, tN, tR, tY];
  return function (t) {
    pop(hd, t, A + .02, 18, .3);
    bars.forEach(function (b, i) { var k = eo(u(t, times[i] - .05, .6)); set(b.r, { width: b.b[1] * PX * k }); set(b.sh, { width: b.b[1] * PX * k }); set(b.y, { fill: k > .15 ? b.b[3] : C.mist }); set(b.v, { x: X0 + b.b[1] * PX * k + 12, opacity: u(t, times[i] + .35, .2) }); });
    ptr(hf, u(t, tH - .1, .3)); ptr(hfl, u(t, tH - .1, .3)); ptr(org, u(t, A + .1, .3)); popS(rs, t, t03 + .5, -4, .35);
    var sx = 160 + ((t / 2.4) % 1) * 760; sw.style.left = sx + 'px'; sw.style.top = '420px'; sw.style.height = '520px'; sw.style.opacity = .55; sw.style.display = t > A + 1 ? 'block' : 'none';
    pop(rp, t, tH - .15, 20, .4); rpv.style.opacity = u(t, tH - .1, .2); rpd.style.opacity = u(t, tH + .1, .2); rps.style.opacity = u(t, tH + .25, .2);
  };
});

// ===================== 8. spacecraft fly curves (g8) =====================
shot(function () { return gs('g8'); }, function () { return gs('g9'); }, function (el, s) {
  eyebrow(el, 'LOG 08 · यान का रास्ता');
  var hd = head(el, 200, 'घुमावदार रास्ता', 90, C.chalk);
  var tagS = D('mn', 'position:absolute;left:690px;top:322px;width:228px;text-align:right;color:' + C.mist, 'चित्र प्रतीकात्मक', el);
  var dg = S('svg', { width: 1080, height: 1920 }, el), CX = 534, CY = 604, RE = 175, RM = 276, DEG = Math.PI / 180;
  function pt(phi, r) { var a = phi * DEG; return [CX + r * Math.cos(a), CY - r * Math.sin(a)]; }
  // heliocentric longitudes (Horizons / PyEphem): Earth at launch 43 deg, Mars at launch 130.6 deg, Mars at arrival 287 deg
  var E0 = 43, M0 = 130.6, M1 = 287, TH = M1 - E0;
  var swp = S('line', { x1: 0, y1: 0, x2: RM + 12, y2: 0, stroke: C.cyan, 'stroke-width': 2, opacity: .2 }, dg);
  S('circle', { cx: CX, cy: CY, r: RE, fill: 'none', stroke: C.line, 'stroke-width': 3 }, dg); S('circle', { cx: CX, cy: CY, r: RM, fill: 'none', stroke: C.line, 'stroke-width': 3 }, dg);
  halo(dg, CX, CY, 38, 52); ball(dg, CX, CY, 26, C.chalk, '#CFC6B0'); lbl(dg, CX, CY + 82, 'सूर्य', 26, C.mist);
  function tr(f) { var th = E0 + TH * f, r = RE + (RM - RE) * (.5 - .5 * Math.cos(Math.PI * f)); return pt(th, r); }
  var path = [], N = 120; for (var i = 0; i <= N; i++) path.push(tr(i / N));
  var arc = S('path', { d: 'M' + path.map(function (q) { return q[0].toFixed(1) + ',' + q[1].toFixed(1); }).join(' L'), fill: 'none', stroke: C.cyan, 'stroke-width': 5, 'stroke-linecap': 'round' }, dg), L = 1800; try { L = arc.getTotalLength(); } catch (e) { }
  set(arc, { 'stroke-dasharray': L, 'stroke-dashoffset': L });
  var mtr = S('path', { d: '', fill: 'none', stroke: C.rust, 'stroke-width': 4, 'stroke-linecap': 'round', 'stroke-dasharray': '2 10' }, dg);
  var e0 = pt(E0, RE), g0 = pt(M0, RM), m1 = pt(M1, RM);
  var sl0 = S('line', { x1: e0[0], y1: e0[1], x2: e0[0], y2: e0[1], stroke: C.chalk, 'stroke-width': 4, 'stroke-dasharray': '12 10' }, dg), xx = S('g', {}, dg); S('line', { x1: -16, y1: -16, x2: 16, y2: 16, stroke: C.rust, 'stroke-width': 7, 'stroke-linecap': 'round' }, xx); S('line', { x1: 16, y1: -16, x2: -16, y2: 16, stroke: C.rust, 'stroke-width': 7, 'stroke-linecap': 'round' }, xx);
  var ghost = S('circle', { cx: g0[0], cy: g0[1], r: 17, fill: 'none', stroke: C.rust, 'stroke-width': 3, 'stroke-dasharray': '5 5' }, dg);
  var lGh = lbl(dg, 170, g0[1] - 34, 'मंगल (प्रक्षेपण पर)', 26, C.mist, 'start');
  var ea = ball(dg, e0[0], e0[1], 21, C.earth, C.earthd), lEa = lbl(dg, e0[0] + 32, e0[1] + 8, 'पृथ्वी (प्रक्षेपण पर)', 28, C.earth, 'start');
  var ma = ball(dg, g0[0], g0[1], 17, C.rust, C.rustd), lMars = lbl(dg, g0[0] + 30, g0[1] + 8, 'मंगल', 28, C.rust, 'start'), sc = S('g', {}, dg); S('circle', { r: 13, fill: C.ink3 }, sc); S('circle', { r: 7.5, fill: C.chalk }, sc);
  var arr = S('circle', { cx: m1[0], cy: m1[1], r: 30, fill: 'none', stroke: C.cyan, 'stroke-width': 3 }, dg);
  // dates plate (ISRO) and the two statements about the two roads
  var dp = plate(el, 150, 890, 768, 212, 'तारीख़ें / रास्ता: ISRO');
  var dL = D('', 'position:absolute;left:34px;top:58px', '<div class="mn" style="font-size:24px;color:' + C.mist + '">प्रक्षेपण</div><div class="kh" style="font-size:36px;line-height:1.2;color:' + C.chalk + ';white-space:nowrap">5 नवंबर 2013</div>', dp);
  var dR = D('', 'position:absolute;right:34px;top:58px;text-align:right', '<div class="mn" style="font-size:24px;color:' + C.mist + '">पहुँचा</div><div class="kh" style="font-size:36px;line-height:1.2;color:' + C.rust + ';white-space:nowrap">24 सितंबर 2014</div>', dp);
  var dM = D('', 'position:absolute;left:250px;top:46px;width:268px;text-align:center', '<div class="sc" style="font-size:52px;line-height:1;color:' + C.cyan + '">323 दिन</div>', dp);
  var dsv = S('svg', { width: 768, height: 212, style: 'position:absolute;left:0;top:0;overflow:visible' }, dp), dl = S('line', { x1: 256, y1: 112, x2: 492, y2: 112, stroke: C.cyan, 'stroke-width': 3 }, dsv), dh = S('polyline', { points: '480,103 492,112 480,121', fill: 'none', stroke: C.cyan, 'stroke-width': 3 }, dsv);
  var dP = D('mn', 'position:absolute;left:34px;top:174px;font-size:24px;color:' + C.cyan + ';white-space:nowrap', 'रास्ता: ~67 करोड़ km · ISRO (666 मिलियन km)', dp), dS = D('mn', 'position:absolute;left:0;top:136px;width:768px;text-align:center;font-size:24px;color:' + C.mist + ';white-space:nowrap', 'प्रक्षेपण से · ISRO: ~300 दिन (TMI से)', dp);
  var cp = plate(el, 150, 1108, 768, 232, 'दो रास्ते'), LR = [['सीधी रेखा', 'वहाँ पहुँचने तक मंगल आगे जा चुका होगा', C.rust], ['घुमावदार रास्ता', 'यान वहाँ पहुँचता है जहाँ मंगल होगा', C.cyan]].map(function (r, i) { return D('', 'position:absolute;left:34px;top:' + (40 + i * 94) + 'px;width:700px', '<div class="kh" style="font-size:44px;line-height:1.1;color:' + r[2] + '">' + r[0] + '</div><div class="kh" style="font-size:36px;line-height:1.2;color:' + C.chalk + ';font-weight:600;white-space:nowrap">' + r[1] + '</div>', cp); });
  var A = shotA(s), tSd = wk('g8', 'सीधे'), tNo = wk('g8', 'नहीं'), tCv = wk('g8', 'घुमावदार'), tMy = wk('g8', 'मंगलयान'), t10 = wk('g8', '10'), tLg = wk('g8', 'लगे'), tEnd = shotB(s);
  var tFlyA = tCv - .05, tFlyB = Math.max(tFlyA + 2.2, tLg);
  return function (t) {
    pop(hd, t, A + .02, 18, .3); op(tagS, u(t, A + .2, .3)); set(swp, { transform: 'translate(' + CX + ',' + CY + ') rotate(' + (-(t - A) * 22).toFixed(1) + ')' });
    var sk = eo(u(t, tSd - .05, .6)); set(sl0, { x2: (e0[0] + (g0[0] - e0[0]) * sk).toFixed(1), y2: (e0[1] + (g0[1] - e0[1]) * sk).toFixed(1), opacity: sk > 0 ? 1 : 0 });
    xx.setAttribute('transform', 'translate(' + g0[0].toFixed(1) + ',' + g0[1].toFixed(1) + ') scale(' + (.5 + .5 * back(u(t, tNo, .3))) + ')'); xx.setAttribute('opacity', t >= tNo ? 1 : 0);
    var f = u(t, tFlyA, tFlyB - tFlyA), q = tr(f); arc.setAttribute('stroke-dashoffset', (L * (1 - f)).toFixed(1)); set(sc, { transform: 'translate(' + q[0].toFixed(1) + ',' + q[1].toFixed(1) + ')', opacity: f > 0 ? 1 : 0 });
    var th = M0 + (M1 - M0) * f, mp = pt(th, RM); ma.__c = mp; place(ma, 1, t >= A + .3 ? 1 : 0); set(lMars, { x: mp[0] + 30, y: mp[1] + 8, opacity: t >= A + .3 ? 1 : 0 }); var mtx = f >= .97 ? 'मंगल (पहुँचने पर)' : 'मंगल'; if (lMars.__tx !== mtx) { lMars.__tx = mtx; lMars.textContent = mtx; }
    var pd = ''; if (f > 0) { var np = Math.max(2, Math.round(f * 40)); for (var j = 0; j <= np; j++) { var qq = pt(M0 + (M1 - M0) * f * j / np, RM); pd += (j ? ' L' : 'M') + qq[0].toFixed(1) + ',' + qq[1].toFixed(1); } } mtr.setAttribute('d', pd);
    set(ghost, { opacity: t >= A + .3 ? 1 : 0 }); op(lGh, u(t, tNo + .2, .3)); op(lEa, u(t, A + .2, .3)); place(ea, 1, t >= A + .1 ? 1 : 0);
    var ak = f >= 1 ? u(t, tFlyB, 1.1) : 0; set(arr, { r: (24 + 24 * ak).toFixed(1), opacity: f >= 1 ? (1 - ak) * .9 : 0 }); if (f >= 1 && t > tFlyB + 1.1) set(arr, { r: (24 + 24 * (((t - tFlyB) % 1.1) / 1.1)).toFixed(1), opacity: (1 - ((t - tFlyB) % 1.1) / 1.1) * .9 });
    pop(dp, t, A + .3, 16, .35); op(dL, u(t, A + .45, .3)); op(dP, u(t, tFlyA + .2, .3)); op(dR, u(t, tFlyB - .5, .3)); var k3 = u(t, t10 - .1, .35); op(dM, k3); set(dl, { x2: 256 + 236 * eo(u(t, t10 - .1, .6)) }); op(dh, u(t, t10 + .35, .2)); op(dS, u(t, t10 + .3, .3)); dm_pulse(dM, t, t10);
    pop(cp, t, tSd - .2, 16, .35); LR.forEach(function (r, i) { var q2 = u(t, [tSd, tCv][i] - .1, .35); op(r, q2); r.style.transform = 'translateX(' + (1 - eo(q2)) * 28 + 'px)'; });
  };
});
function dm_pulse(e, t, t0) { e.style.transform = 'scale(' + (1 + (t >= t0 && t < t0 + .5 ? .12 * Math.sin((t - t0) / .5 * Math.PI) : 0)) + ')'; }

// ===================== 9. where to look: the computed sky (g9) =====================
shot(function () { return gs('g9'); }, function () { return gs('g10'); }, function (el, s) {
  eyebrow(el, 'LOG 09 · कहाँ देखें');
  var hd = head(el, 218, 'पूर्व दिशा', 96, C.chalk), tm = D('sc', 'position:absolute;left:700px;top:224px;font-size:80px;line-height:1;color:' + C.amber + ';text-align:right;width:218px', '21:00', el);
  var CHx = 150, CHy = 334, CHw = 768, CHh = 540, K = 9.4, KY = 8.6, AZ0 = 59.2; function X(az) { return CHx + (az - AZ0) * K; } function Y(al) { return CHy + CHh - al * KY; }
  var dg = S('svg', { width: 1080, height: 1920 }, el), cp = S('clipPath', { id: 'skyc' }, dg); S('rect', { x: CHx, y: CHy, width: CHw, height: CHh }, cp);
  var g = S('g', { 'clip-path': 'url(#skyc)' }, dg); S('rect', { x: CHx, y: CHy, width: CHw, height: CHh, fill: C.ink2 }, g); for (var si = 0; si < 46; si++) { var h1 = (si * 2654435761 >>> 0) % 1000, h2 = ((si + 7) * 2246822519 >>> 0) % 1000; S('circle', { cx: CHx + 12 + h1 / 1000 * (CHw - 24), cy: CHy + 12 + h2 / 1000 * (CHh - 90), r: 1.2 + (si % 3) * .5, fill: C.chalk, opacity: .75 }, g); }
  var scan = S('rect', { x: CHx, y: CHy, width: 3, height: CHh, fill: C.cyan, opacity: .35 }, g);
  var SK = window.SKY || null, O = null; if (SK && SK.objects) { O = {}; SK.objects.forEach(function (o) { O[o.id] = o; }); }
  function obj(name, dfl) { if (O && O[name] && O[name].alt != null) return O[name]; return dfl; }
  var mars = obj('mars', { alt: 37.4, az: 92.1 }), jup = obj('jupiter', { alt: 47, az: 98 }), reg = obj('regulus', { alt: 37.6, az: 97 }), moon = obj('moon', { alt: 55, az: 100, lit: .97 });
  for (var al = 10; al <= 60; al += 10) { S('line', { x1: CHx, y1: Y(al), x2: CHx + CHw, y2: Y(al), stroke: C.ink3, 'stroke-width': 2, 'stroke-dasharray': '4 8' }, g); mlbl(g, CHx + 10, Y(al) - 8, al + '°', 24, C.mist); }
  for (var az = 60; az <= 140; az += 10) { S('line', { x1: X(az), y1: CHy, x2: X(az), y2: CHy + CHh, stroke: C.ink3, 'stroke-width': 2, 'stroke-dasharray': '4 8' }, g); }
  S('rect', { x: CHx, y: Y(0) - 3, width: CHw, height: 40, fill: C.ink3 }, g); [[70, 36], [86, 50], [104, 30], [118, 56], [132, 38]].forEach(function (b) { S('rect', { x: X(b[0]) - 22, y: Y(0) - 3 - b[1], width: 44, height: b[1], fill: C.ink3 }, g); });
  S('line', { x1: CHx, y1: Y(0) - 3, x2: CHx + CHw, y2: Y(0) - 3, stroke: C.chalk, 'stroke-width': 3 }, g); var cmp = S('g', {}, dg);
  [[90, 'पूर्व', 'middle', 0], [135, 'दक्षिण-पूर्व', 'end', 34]].forEach(function (c) { S('line', { x1: X(c[0]), y1: Y(0) - 3, x2: X(c[0]), y2: Y(0) + 10, stroke: C.chalk, 'stroke-width': 3 }, cmp); lbl(cmp, X(c[0]) + c[3], Y(0) + 4 + 26, c[1], 28, C.chalk, c[2]); });
  var jg = S('g', {}, g), jo = halo(jg, X(jup.az), Y(jup.alt), 20, 30); S('circle', { cx: X(jup.az), cy: Y(jup.alt), r: 12, fill: C.chalk }, jg);
  var mg = S('g', {}, g); halo(mg, X(moon.az), Y(moon.alt), 34, 46); var mR = 28, mcx = X(moon.az), mcy = Y(moon.alt);
  // bright limb: direction from the Moon toward the Sun in the chart (right = azimuth +, up = altitude +); Sun position computed from the date/time (no Sun in SKY)
  var sunDir = (function () {
    var d2r = Math.PI / 180, n = (Date.UTC(2027, 1, 19, 15, 30) - Date.UTC(2000, 0, 1, 12, 0)) / 86400000, L = 280.46 + .9856474 * n, gm = (357.528 + .9856003 * n) * d2r, lam = (L + 1.915 * Math.sin(gm) + .02 * Math.sin(2 * gm)) * d2r, ep = (23.439 - 4e-7 * n) * d2r;
    var ra = Math.atan2(Math.cos(ep) * Math.sin(lam), Math.cos(lam)), de = Math.asin(Math.sin(ep) * Math.sin(lam)), lst = ((280.46061837 + 360.98564736629 * n + 77.209) % 360) * d2r, ha = lst - ra, la = 28.6139 * d2r;
    var sa = Math.sin(la) * Math.sin(de) + Math.cos(la) * Math.cos(de) * Math.cos(ha), salt = Math.asin(sa), saz = Math.atan2(-Math.cos(de) * Math.sin(ha), Math.sin(de) * Math.cos(la) - Math.cos(de) * Math.cos(ha) * Math.sin(la));
    function v(alt, az) { return [Math.cos(alt) * Math.sin(az), Math.cos(alt) * Math.cos(az), Math.sin(alt)]; }
    var a = v(moon.alt * d2r, moon.az * d2r), b = v(salt, saz), eAz = [Math.cos(moon.az * d2r), -Math.sin(moon.az * d2r), 0], eAl = [-Math.sin(moon.alt * d2r) * Math.sin(moon.az * d2r), -Math.sin(moon.alt * d2r) * Math.cos(moon.az * d2r), Math.cos(moon.alt * d2r)];
    var dp = a[0] * b[0] + a[1] * b[1] + a[2] * b[2], t3 = [b[0] - dp * a[0], b[1] - dp * a[1], b[2] - dp * a[2]], dx = t3[0] * eAz[0] + t3[1] * eAz[1] + t3[2] * eAz[2], dy = t3[0] * eAl[0] + t3[1] * eAl[1] + t3[2] * eAl[2];
    window.__sun = { alt: salt / d2r, az: ((saz / d2r) + 360) % 360, ang: Math.atan2(dy, dx) / d2r };
    return Math.atan2(dy, dx) / d2r;   // degrees, counter-clockwise from +x (right), y up
  })();
  var kf = (SK && SK.moon && SK.moon.fraction) || .975, aT = mR * (2 * kf - 1), mm = S('g', { transform: 'translate(' + mcx + ',' + mcy + ') rotate(' + (-sunDir).toFixed(1) + ')' }, mg);
  var gdf = S('defs', {}, mm), lg2 = S('linearGradient', { id: 'moongr', x1: -mR, y1: 0, x2: mR, y2: 0, gradientUnits: 'userSpaceOnUse' }, gdf); S('stop', { offset: '0', 'stop-color': '#2A3568', 'stop-opacity': .55 }, lg2); S('stop', { offset: '.45', 'stop-color': '#2A3568', 'stop-opacity': .12 }, lg2); S('stop', { offset: '1', 'stop-color': '#2A3568', 'stop-opacity': 0 }, lg2);
  S('circle', { r: mR, fill: '#EDE6D2' }, mm); S('circle', { r: mR, fill: 'url(#moongr)' }, mm); S('path', { d: 'M0,' + (-mR) + ' A' + mR + ',' + mR + ' 0 0 0 0,' + mR + ' A' + aT.toFixed(2) + ',' + mR + ' 0 0 1 0,' + (-mR) + ' Z', fill: '#2A3568' }, mm);
  var rg = S('g', {}, g); S('circle', { cx: X(reg.az), cy: Y(reg.alt), r: 7, fill: '#BFD6FF' }, rg);
  var mr = S('g', {}, g); halo(mr, X(mars.az), Y(mars.alt), 17, 26); S('circle', { cx: X(mars.az), cy: Y(mars.alt), r: 9, fill: C.rust }, mr); var ring = lockRing(dg, 9999, 70, 28);
  var tx = function (x, y, txt, col, anc) { return lbl(dg, x, y, txt, 30, col, anc || 'start'); };
  var lJ = tx(X(jup.az) + 22, Y(jup.alt) - 14, 'बृहस्पति', C.chalk), lMo = tx(X(moon.az) + 46, Y(moon.alt) + 8, 'चंद्रमा', C.chalk), lR = tx(X(reg.az) + 16, Y(reg.alt) + 40, 'मघा', '#BFD6FF'), lMa = tx(X(mars.az) - 20, Y(mars.alt) + 52, 'मंगल', C.rust, 'end');
  var ds = S('line', { x1: X(mars.az), y1: Y(mars.alt), x2: X(jup.az), y2: Y(jup.alt), stroke: C.cyan, 'stroke-width': 3, 'stroke-dasharray': '8 7' }, dg), dsl = mlbl(dg, (X(mars.az) + X(jup.az)) / 2 + 12, (Y(mars.alt) + Y(jup.alt)) / 2 + 30, 'लगभग 10° दूर', 24, C.cyan);
  var lgd = plate(el, 150, 928, 768, 56, '', { n: 14 }), lgt = D('kh', 'position:absolute;left:34px;top:0;font-size:30px;line-height:56px;color:' + C.chalk + ';font-weight:600;white-space:nowrap', 'बृहस्पति ज़्यादा चमकीला · चंद्रमा लगभग पूरा', lgd);
  var sb = slit(el, { y: 1004, h: 336, n: '15', ry: 80, ox: 384, oy: 700, sky: { br: .45, blur: 1, veil: .10, r0: .01, r1: .5 }, patch: { c: '48,42,43', g: .08 } });
  var mkG = S('radialGradient', { id: 'dotgl3' }, S('defs', {}, sb.ov)); S('stop', { offset: '0', 'stop-color': '#FF6A3D', 'stop-opacity': .55 }, mkG); S('stop', { offset: '.35', 'stop-color': '#FF6A3D', 'stop-opacity': .38 }, mkG); S('stop', { offset: '.7', 'stop-color': '#E4572E', 'stop-opacity': .12 }, mkG); S('stop', { offset: '1', 'stop-color': '#E4572E', 'stop-opacity': 0 }, mkG); var mk9 = S('g', {}, sb.ov), mkGl = S('circle', { r: 12, fill: 'url(#dotgl3)' }, mk9); S('circle', { r: 3.5, fill: '#FF6A3D' }, mk9); S('circle', { r: 1.1, fill: '#FFF4EA' }, mk9);
  var hz = lbl(dg, CHx + CHw - 12, Y(0) - 14, 'क्षितिज', 26, C.mist, 'end'), hzm = S('g', {}, dg); S('path', { d: 'M' + X(90) + ',' + (Y(0) - 3) + ' l-14,-26 l28,0 z', fill: C.rust }, hzm); var alv = S('line', { x1: CHx, x2: CHx + CHw, stroke: C.cyan, 'stroke-width': 2, opacity: .3 }, g);
  var dRing = lockRing(sb.ov, 99999, 30, 20, true);
  var A = shotA(s), tE = wk('g9', 'पूर्व'), tJ = wk('g9', 'बृहस्पति'), tOr = wk('g9', 'नारंगी'), tMa = wk('g9', 'मंगल'), tHr = wk('g9', '9'), tSw = (wk('g9', 'बृहस्पति') + wk('g9', 'नारंगी')) / 2;
  var tCl = wk('g9', 'बिंदु');
  return function (t) {
    pop(hd, t, A + .02, 18, .3); pop(tm, t, tHr - .1, 14, .3); set(scan, { x: CHx + ((t - A) * 190) % (CHw - 3) }); var ck = eo(u(t, A + .1, .45)); g.setAttribute('opacity', ck); ptr(cmp, u(t, Math.min(tE, A + .3) - .05, .3)); ptr(hz, u(t, A + .15, .3)); ptr(hzm, u(t, A + .25, .35)); var av = CHy + CHh - 40 - ((t - A) * 150) % (CHh - 80); alv.setAttribute('y1', av.toFixed(1)); alv.setAttribute('y2', av.toFixed(1)); op(lgd, 0);
    ptr(jg, u(t, tJ - .05, .3)); ptr(lJ, u(t, tJ, .25)); ptr(mg, u(t, tJ + .1, .3)); ptr(lMo, u(t, tJ + .3, .25)); ptr(rg, u(t, tOr - .2, .3)); ptr(lR, u(t, tOr, .25));
    ptr(mr, u(t, tOr - .1, .3)); ptr(lMa, u(t, tOr, .25)); var pu = 1 + .22 * Math.sin(t * 6) * (t > tOr ? 1 : 0); mr.setAttribute('transform', 'translate(' + X(mars.az) + ',' + Y(mars.alt) + ') scale(' + pu + ') translate(' + (-X(mars.az)) + ',' + (-Y(mars.alt)) + ')');
    ring.set(t, X(mars.az), Y(mars.alt), tOr - .2); ring.g.setAttribute('transform', ring.g.getAttribute('transform')); ptr(ds, u(t, tMa - .6, .3)); ptr(dsl, u(t, tMa - .6, .3));
    pop(lgd, t, tJ + .4, 10, .3);
    sb.open(eo(u(t, A + .2, .5)));
    var ct9 = clamp(1.0 + (t - A) * .96, 1.0, 5.8), dX9 = 386 + 8.6 * (ct9 - .8), dY9 = 1076 - 61.4 * (ct9 - .8), y09 = dY9 - 170; sb.upd(t, ct9, y09, 1); sb.sky.set(dX9, 170); sb.patch.set(dX9, 170, 66 + 3 * (ct9 - .8), sb.patch.gx, sb.patch.gy);
    mk9.setAttribute('transform', 'translate(' + dX9.toFixed(1) + ',170)'); mkGl.setAttribute('r', (12 + .5 * Math.sin(t * 4.2)).toFixed(2)); dRing.set(t, dX9, 170, tOr - .1);
  };
});

// ===================== 10. the comment ask (g10) =====================
shot(function () { return gs('g10'); }, function () { return gs('g11'); }, function (el, s) {
  eyebrow(el, 'LOG 10 · आपकी छत');
  var hd = head(el, 218, 'आपकी छत से?', 104, C.chalk);
  var sl = slit(el, { y: 346, h: 684, n: '20', ry: 120, ox: 440, oy: 800, grain: .18, sharp: 'kSharp2', fl: 'saturate(.92)', vig: .22 }); sl.tag.style.bottom = 'auto'; sl.tag.style.top = '130px';
  var cm = plate(el, 150, 1066, 768, 120, 'कमेंट'), tp = D('kh', 'position:absolute;left:34px;top:52px;font-size:42px;line-height:1.2;color:' + C.chalk + ';white-space:nowrap', '', cm), cic = D('', 'position:absolute;right:26px;top:48px', ico('chat', 46, C.rust), cm);
  var fr = plate(el, 150, 1220, 768, 112, 'तारे देखने वाला दोस्त'), strs = []; for (var i = 0; i < 5; i++) strs.push(D('', 'position:absolute;left:' + (34 + i * 62) + 'px;top:50px', ico('star', 44, C.line, 1.5), fr));
  var snd = D('', 'position:absolute;left:0;top:0;width:90px;height:90px;display:flex;align-items:center;justify-content:center;background:' + C.rust + ';color:' + C.ink + ';z-index:3', ico('send', 52, C.ink, 2.4), el);
  var A = shotA(s), tCm = wk('g10', 'कमेंट'), tBt = wk('g10', 'बताइए'), tSt = wk('g10', 'तारे'), tSd = wk('g10', 'भेजिए'), tDo = wk('g10', 'दोस्त'), txt = 'मंगल कैसा दिखाई दिया?';
  return function (t) {
    pop(hd, t, A + .02, 18, .3); sl.open(eo(u(t, A + .1, .5))); var p = u(t, A, 6); var ct20 = .3 + ping((t - A) * .75, 3.0), B20 = 2 * lerp(430, 394, (ct20 - .3) / 3) - 4 + 10 * clamp(1 - (ct20 - .3), 0, 1); sl.v.v.style.transformOrigin = '440px ' + B20.toFixed(1) + 'px'; sl.upd(t, ct20, B20 - 684, 1.18 + .05 * p);
    pop(cm, t, A + .3, 16, .35); var n = Math.floor(txt.length * u(t, tCm + .1, (tBt - tCm) + .5)), caret = Math.floor(t * 2.6) % 2 ? '' : '|'; tp.innerHTML = txt.slice(0, n) + '<span style="color:' + C.rust + '">' + caret + '</span>';
    pop(fr, t, A + .5, 16, .35); strs.forEach(function (d, i) { var on = t >= tSt + i * .16; d.firstChild.style.color = on ? C.amber : C.line; d.firstChild.style.fill = on ? C.amber : 'none'; d.style.transform = 'scale(' + (on ? 1 + .3 * Math.max(0, 1 - (t - tSt - i * .16) * 4) : 1) + ')'; });
    var k = u(t, tSd - .1, .8), ex = lerp(760, 740, k), ey = lerp(1090, 1236, eo(k)); snd.style.left = ex + 'px'; snd.style.top = ey + 'px'; op(snd, k > 0 ? 1 : 0); snd.style.transform = 'rotate(' + (-18 + 18 * eo(k)) + 'deg) scale(' + (.7 + .3 * back(u(t, tSd - .1, .4))) + ')';
  };
});

// ===================== 11. end card (g11) =====================
shot(function () { return gs('g11'); }, function () { return DUR + 1; }, function (el, s) {
  var sl = slit(el, { y: 200, h: 440, n: '01', ry: 100, ox: 650, oy: 300, tag: 'AI वीडियो', sky: { br: .6, veil: .09, r0: .01, r1: .5 }, patch: { c: '7,17,30' } });
  var pf = D('', 'position:absolute;left:424px;top:530px;width:232px;height:232px;border-radius:50%;overflow:hidden;border:9px solid ' + C.ink + ';box-shadow:0 0 0 7px ' + C.rust + ';background:#000;z-index:3', '<img src="img/profile.jpg" style="width:100%;height:100%;object-fit:cover">', el, 1);
  var hn = D('kh', 'position:absolute;left:150px;width:768px;top:786px;text-align:center;font-size:96px;line-height:1.1;color:' + C.chalk + ';white-space:nowrap', '<span style="color:' + C.rust + '">@</span>nerdlogic.co', el);
  var bt = D('', 'position:absolute;left:164px;width:740px;top:920px;display:flex;justify-content:space-between', '<span class="btn">' + ico('like', 34, 'currentColor', 2.4) + 'LIKE</span><span class="btn">' + ico('share', 34, 'currentColor', 2.4) + 'SHARE</span><span class="btn">' + ico('bell', 34, 'currentColor', 2.4) + 'SUBSCRIBE</span>', el), bts = bt.querySelectorAll('.btn');
  var rc = plate(el, 150, 1024, 768, 312, 'याद रखिए'), R = [['10.14 करोड़ km', 'मंगल की दूरी'], ['193 साल', '60 km/h पर, बिना रुके'], ['5 मिनट 38 सेकंड', 'रोशनी का सफ़र'], ['2003 ≈ आधी दूरी', 'पिछली नज़दीकी'], ['21:00 पूर्व', 'आसमान में कहाँ']];
  var rr = R.map(function (r, i) { return D('', 'position:absolute;left:34px;top:' + (48 + i * 52) + 'px;width:704px;display:flex;justify-content:space-between;align-items:baseline;white-space:nowrap', '<span class="kh" style="font-size:36px;line-height:1.2;color:' + (i === 4 ? C.rust : C.chalk) + '">' + r[0] + '</span><span class="mn" style="font-size:24px;color:' + C.mist + '">' + r[1] + '</span>', rc); });
  var A = shotA(s), tL = wk('g11', 'लाइक'), tSh = wk('g11', 'शेयर'), tSb = wk('g11', 'सब्सक्राइब'), tNl = wk('g11', 'nerdlogic');
  var ring = S('circle', { cx: 540, cy: 646, r: 130, fill: 'none', stroke: C.rust, 'stroke-width': 4, 'stroke-dasharray': '12 10' }, sl.ov), ring2 = S('circle', { cx: 540, cy: 646 - 200 + 200, r: 150, fill: 'none', stroke: C.cyand, 'stroke-width': 3 }, sl.ov);
  sl.ov.parentNode.removeChild(sl.ov);
  var rsv = S('svg', { width: 1080, height: 1920, style: 'z-index:2' }, el), rA = S('circle', { cx: 540, cy: 646, r: 134, fill: 'none', stroke: C.rust, 'stroke-width': 4, 'stroke-dasharray': '12 10' }, rsv), rB = S('circle', { cx: 540, cy: 646, r: 150, fill: 'none', stroke: C.cyand, 'stroke-width': 3, 'stroke-dasharray': '3 12' }, rsv); var eRing = lockRing(rsv, 99999, 30, 22, true), eDef = S('defs', {}, rsv), eGr = S('radialGradient', { id: 'dotgl2' }, eDef); S('stop', { offset: '0', 'stop-color': '#FF6A3D', 'stop-opacity': .55 }, eGr); S('stop', { offset: '.35', 'stop-color': '#FF6A3D', 'stop-opacity': .38 }, eGr); S('stop', { offset: '.7', 'stop-color': '#E4572E', 'stop-opacity': .12 }, eGr); S('stop', { offset: '1', 'stop-color': '#E4572E', 'stop-opacity': 0 }, eGr); var eDot = S('g', {}, rsv), eDg = S('circle', { r: 13, fill: 'url(#dotgl2)' }, eDot); S('circle', { r: 4, fill: '#FF6A3D' }, eDot); S('circle', { r: 1.3, fill: '#FFF4EA' }, eDot); rsv.setAttribute('data-ov', '1');
  return function (t) {
    sl.open(eo(u(t, A + .05, .5))); var p = u(t, A, 6); var ct11 = ping((t - A) * .8, 5.6) + .1, sc11 = 1 + .15 * u(t, A, 8.2), dx11 = (.846 + .010 * clamp(ct11 / 5.75, 0, 1)) * 768, dy11 = (.205 + .026 * clamp(ct11 / 5.75, 0, 1)) * 1366; sl.upd(t, ct11, 192, sc11); var ex11 = 650 + sc11 * (dx11 - 650), ey11 = 300 + sc11 * (dy11 - 300) - 192; sl.sky.set(ex11, ey11); sl.patch.set(ex11, ey11, (60 + 3 * ct11) * sc11, sl.patch.gx, sl.patch.gy); eDot.setAttribute('transform', 'translate(' + (150 + ex11).toFixed(1) + ',' + (200 + ey11).toFixed(1) + ')'); eDg.setAttribute('r', (13 + .6 * Math.sin(t * 4.2)).toFixed(2)); eRing.set(t, 150 + ex11, 200 + ey11, A + .3);
    popS(pf, t, A + .1, 0, .5); pop(hn, t, A + .3, 18, .4);
    set(rA, { transform: 'rotate(' + (t * 24).toFixed(1) + ' 540 646)', opacity: u(t, A + .2, .3) }); set(rB, { transform: 'rotate(' + (-t * 14).toFixed(1) + ' 540 646)', opacity: u(t, A + .2, .3) });
    [tL, tSh, tSb].forEach(function (w0, i) { var on = t >= w0 - .05, k = on ? Math.max(0, 1 - (t - w0) * 3) : 0; var k2 = (i === 2 && t > tSb + .4) ? Math.max(0, 1 - (((t - tSb) % 1.2) / 1.2) * 2.5) : 0; bts[i].style.transform = 'scale(' + (1 + .06 * k + .08 * k2) + ')'; bts[i].style.boxShadow = k2 > 0 ? '0 0 0 ' + (6 * k2).toFixed(1) + 'px rgba(228,87,46,' + (.5 * k2).toFixed(2) + ')' : 'none'; bts[i].style.color = on ? C.ink : C.mist; bts[i].style.background = on ? [C.chalk, C.cyan, C.rust][i] : C.ink2; bts[i].style.borderColor = on ? [C.chalk, C.cyan, C.rust][i] : C.line; });
    var hiE = t >= A + 2.0 ? Math.floor((t - A - 2.0) / 1.2) % 5 : -1; pop(rc, t, A + .4, 20, .4); rr.forEach(function (d, i) { d.style.background = i === hiE ? 'rgba(143,227,255,.10)' : 'transparent'; var q = u(t, A + .55 + i * .22, .25); op(d, q); d.style.transform = 'translateX(' + (1 - eo(q)) * 24 + 'px)'; });
    var cyc = ((t - A) % 2.0); hn.firstChild.style.opacity = cyc < .18 ? .55 + .45 * (cyc / .18) : 1;
  };
});
// ambient scan hairline (observing-log reticle sweep): a pure function of t, crosses the content area every 2.1 s
(function () {
  var sc = D('', 'position:absolute;left:0;top:150px;width:2px;height:1190px;z-index:0;pointer-events:none;background:rgba(143,227,255,.16)', '', root, 1); root.insertBefore(sc, root.firstChild);
  var prev = window.__seek;
  window.__seek = function (t) { var f = (t / 2.1) % 1; sc.style.transform = 'translateX(' + (150 + f * 768) + 'px)'; sc.style.opacity = t >= gs('g11') - .05 ? 0 : (f < .06 ? f / .06 : (f > .94 ? (1 - f) / .06 : 1)); return prev(t); };
})();
bootPage([['700 40px Khd', 'अआ क़ख़ 0123'], ['700 40px Khd', 'ABC abc 0123 @.'], ['600 36px Khd', 'अआ क़ख़ 0123'], ['700 40px NotoD', 'अआ क़ख़ 0123'], ['700 40px NotoD', 'ABC abc 0123'], ['600 36px NotoD', 'अआ ABC 0123'], ['400 24px Mono', 'ABC 0123 :×'], ['400 24px Mono', 'अआ क़ख़'], ['italic 400 100px Ser', '0123456789.,:−×'], ['italic 400 100px Ser', 'अआ']]);
