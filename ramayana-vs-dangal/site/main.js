(function () {
var SH = window.SH, S = SH.shots, C = SH.cue, LN = SH.lines, stage = document.getElementById('stage'), GR = '#0D0B0F';
var PXC = 0.338;                                                         // bar scale: px per crore (2,070 -> 700 px), the same in every bar shot
function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); } function ss(x) { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); } function eo(x) { x = clamp(x, 0, 1); return 1 - Math.pow(1 - x, 3); }
function mk(parent, cls, html, css) { var e = document.createElement('div'); e.className = cls; if (html != null) e.innerHTML = html; if (css) e.style.cssText = css; parent.appendChild(e); return e; }
function T(sh, html, top, size, css) { return mk(sh, 't', html, 'top:' + top + 'px;font-size:' + size + 'px;' + (css || '')); }
function NUM(sh, digits, cls, top, size, unit) { var e = mk(sh, 'num t ' + cls, '<b>' + '₹' + digits + '</b>', 'top:' + top + 'px;font-size:' + size + 'px;'); e.style.textShadow = '2px 0 var(--ink),-2px 0 var(--ink),0 2px var(--ink),0 -2px var(--ink),0 6px 22px rgba(0,0,0,.6)'; return e; }
function fmt(v) { v = Math.round(v); return v >= 1000 ? Math.floor(v / 1000) + ',' + ('00' + (v % 1000)).slice(-3) : '' + v; }
function BG(sh, src, bright, pos) { var d = mk(sh, 'bgimg', null, 'background-image:url(' + src + ');background-position:' + (pos || '50% 50%') + ';filter:brightness(' + bright + ') saturate(.92) blur(1.6px)'); mk(sh, 'abs', null, 'inset:0;background:radial-gradient(ellipse at 50% 42%,rgba(13,11,15,0) 20%,rgba(13,11,15,.78) 100%)'); return d; }
var VID = {};                                                           // Grok Imagine clips, bottom 70 px (Grok mark) cropped, audio dropped, frames pre-extracted at the clip's 24 fps
function BGV(sh, bright) { var c = document.createElement('canvas'); c.width = 704; c.height = 1210; c.className = 'bgimg'; c.style.cssText = 'filter:brightness(' + bright + ') saturate(.92) blur(1.6px)'; sh.appendChild(c); mk(sh, 'abs', null, 'inset:0;background:radial-gradient(ellipse at 50% 42%,rgba(13,11,15,0) 20%,rgba(13,11,15,.78) 100%)'); return c; }
function VF(c, key, lt) { var a = VID[key], im = a[Math.min(a.length - 1, Math.max(0, Math.floor(lt * 24 + 1e-6)))]; c.getContext('2d').drawImage(im, 0, 0); }
function KB(el, u, z0, z1, x0, y0, x1, y1) { var k = ss(u); el.style.transform = 'translate(' + (x0 + (x1 - x0) * k).toFixed(2) + 'px,' + (y0 + (y1 - y0) * k).toFixed(2) + 'px) scale(' + (z0 + (z1 - z0) * k).toFixed(4) + ')'; }
function star(cx, cy, r, rot) { var p = []; for (var k = 0; k < 5; k++) { var a = rot + k * 4 * Math.PI / 5; p.push((cx + r * Math.cos(a)).toFixed(2) + ',' + (cy + r * Math.sin(a)).toFixed(2)); } return '<polygon fill="#FFDE00" points="' + p.join(' ') + '"/>'; }
function flagSVG(w) { var h = w * 2 / 3, s = '<svg width="' + w + '" height="' + h + '" viewBox="0 0 30 20"><rect width="30" height="20" fill="#DE2910"/>' + star(5, 5, 3, -Math.PI / 2);
  [[10, 2], [12, 4], [12, 7], [10, 9]].forEach(function (p) { s += star(p[0], p[1], 1, Math.atan2(5 - p[1], 5 - p[0])); }); return s + '</svg>'; }
function slam(tl, el, at, from) { tl.fromTo(el, { opacity: 0, scale: from || 2.4 }, { opacity: 1, scale: 1, duration: .3, ease: 'power4.out' }, at); }
function shake(tl, el, at) { tl.to(el, { keyframes: { x: [0, -14, 12, -8, 5, 0], y: [0, 7, -6, 3, -2, 0], ease: 'none' }, duration: .32 }, at); }
function pop(tl, el, at, dy) { tl.fromTo(el, { opacity: 0, y: dy == null ? 26 : dy }, { opacity: 1, y: 0, duration: .38, ease: 'power3.out' }, at); }
function fadeOut(tl, el, at, d) { tl.to(el, { opacity: 0, duration: d || .25, ease: 'power1.in' }, at); }
var SHOTS = [];
function shot(i, build) { var s = S[i - 1], sh = mk(stage, 'shot'), o = { s: s, el: sh, tl: gsap.timeline({ paused: true }), upd: null }; build(sh, o.tl, s, o); SHOTS.push(o); return o; }
function L(s, t) { return t - s.start; }                                  // global cue time -> local shot time
// ---------------- 1 vs-card (lines 1-2): both posters, title, the rupee figure slams in on the spoken number
shot(1, function (sh, tl, s, o) {
  mk(sh, 'abs', null, 'inset:0;background:radial-gradient(ellipse at 22% 58%,rgba(255,154,46,.30),rgba(13,11,15,0) 52%),radial-gradient(ellipse at 80% 58%,rgba(52,209,191,.26),rgba(13,11,15,0) 52%)');
  var title = T(sh, '<span class="ram">रामायण</span> <span style="font-size:.62em;color:#F2ECE0;font-family:InterL">vs</span> <span class="dan">दंगल</span>', 300, 92);
  var pl = mk(sh, 'poster', null, 'left:150px;top:470px;width:372px;height:558px;background-image:url(img/ramayana-poster.jpg);border:4px solid var(--ram);transform:rotate(-3deg)');
  var pr = mk(sh, 'poster', null, 'left:546px;top:470px;width:372px;height:558px;background-image:url(img/dangal-poster.jpg);border:4px solid var(--dan);transform:rotate(3deg)');
  var n = NUM(sh, '1,855', 'ram', 1090, 150); var u = T(sh, 'करोड़', 1288, 66, 'color:#FF9A2E');
  tl.fromTo(pl, { rotation: -9, x: -40 }, { rotation: -3, x: 0, duration: .55, ease: 'back.out(1.6)' }, 0).fromTo(pr, { rotation: 9, x: 40 }, { rotation: 3, x: 0, duration: .55, ease: 'back.out(1.6)' }, 0);
  tl.fromTo(title, { y: -14 }, { y: 0, duration: .5, ease: 'power3.out' }, 0);
  var c = L(s, C.n1855[0]) + .15; slam(tl, n, c, 2.6); slam(tl, u, c + .12, 1.5); shake(tl, sh, c);
  o.upd = function (lt) { var k = ss(lt / s.dur); pl.style.marginTop = (-k * 10) + 'px'; pr.style.marginTop = (-k * 10) + 'px'; };
});
// ---------------- 2 Ramayana number card (line 1; line 2 "second biggest" rides on it)
shot(2, function (sh, tl, s, o) {
  var bg = BGV(sh, .42); var n = NUM(sh, '1,855', 'ram', 560, 190); var u = T(sh, 'करोड़', 800, 84, 'color:#FF9A2E');
  var rule = mk(sh, 'abs', null, 'left:300px;top:935px;width:480px;height:3px;background:#FF9A2E;transform-origin:0 50%');
  var a = T(sh, 'रामायण', 975, 78, 'color:#FF9A2E'); var b = T(sh, '26 दिन', 1090, 62);
  var badge = mk(sh, 'abs', '<div style="font:800 64px InterL;color:#0A0709;line-height:112px;text-align:center">#2</div>', 'left:468px;top:1210px;width:144px;height:144px;border-radius:50%;background:#FF9A2E;padding-top:16px;box-shadow:0 10px 34px rgba(0,0,0,.6)');
  tl.fromTo(n, { opacity: 0, scale: 1.18 }, { opacity: 1, scale: 1, duration: .32, ease: 'power3.out' }, 0).fromTo(u, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: .3, ease: 'power3.out' }, .08);
  tl.fromTo(rule, { scaleX: 0 }, { scaleX: 1, duration: .45, ease: 'power3.out' }, .15); pop(tl, a, .2); pop(tl, b, .32);
  var cb = L(s, C.l2) - .1; tl.fromTo(badge, { opacity: 0, scale: .2, rotation: -25 }, { opacity: 1, scale: 1, rotation: 0, duration: .45, ease: 'back.out(2)' }, cb);
  o.upd = function (lt) { VF(bg, 's2', lt); };
});
// ---------------- 3 Dangal number card (line 3): the figure rolls up and lands on the spoken number
shot(3, function (sh, tl, s, o) {
  var bg = BGV(sh, .40); var n = NUM(sh, '0', 'dan', 560, 190); var u = T(sh, 'करोड़', 800, 84, 'color:#34D1BF');
  var rule = mk(sh, 'abs', null, 'left:300px;top:935px;width:480px;height:3px;background:#34D1BF;transform-origin:0 50%');
  var a = T(sh, 'दंगल', 975, 78, 'color:#34D1BF'); var b = T(sh, 'अब तक का रिकॉर्ड', 1090, 60);
  var c0 = L(s, C.n2070[0]) - .55, c1 = L(s, C.n2070[1]) - .05;
  tl.fromTo(a, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: .38, ease: 'power3.out' }, .05); pop(tl, b, .17); tl.fromTo(rule, { scaleX: 0 }, { scaleX: 1, duration: .45, ease: 'power3.out' }, .1);
  tl.fromTo([n, u], { opacity: 0 }, { opacity: 1, duration: .2 }, c0); slam(tl, u, c1 - .02, 1.4); shake(tl, sh, c1 - .02);
  o.upd = function (lt) { VF(bg, 's3', lt); var v = 2070 * eo((lt - c0) / (c1 - c0)); n.firstChild.textContent = '₹' + fmt(v); };
});
// ---------------- 4 gap bars (line 4)
function barRow(sh, y, col, label, w, val, lblCss) { var lab = T(sh, label, y - 78, 46, 'text-align:left;left:150px;width:420px;color:' + col); var bar = mk(sh, 'bar', null, 'left:150px;top:' + y + 'px;width:' + w + 'px;background:' + col + ';transform-origin:0 50%;border-radius:3px'); var v = mk(sh, 'num t', '<b>₹' + val + '</b>', 'left:150px;width:200px;text-align:left;top:' + (y + 14) + 'px;font-size:50px;color:#0A0709;padding-left:20px;text-shadow:none;'); return { lab: lab, bar: bar, v: v }; }
shot(4, function (sh, tl, s, o) {
  mk(sh, 'abs', null, 'inset:0;background:linear-gradient(rgba(242,236,224,.045) 1px,transparent 1px) 0 0/100% 90px,radial-gradient(ellipse at 50% 38%,rgba(255,154,46,.14),rgba(13,11,15,0) 58%)');
  var A = barRow(sh, 600, '#FF9A2E', 'रामायण', 1855 * PXC, '1,855'), B = barRow(sh, 790, '#34D1BF', 'दंगल', 2070 * PXC, '2,070');
  var x0 = 150 + 1855 * PXC, x1 = 150 + 2070 * PXC;
  var gap = mk(sh, 'abs', null, 'left:' + x0 + 'px;top:600px;width:' + (x1 - x0) + 'px;height:84px;background:repeating-linear-gradient(135deg,#F2ECE0 0 5px,rgba(242,236,224,.12) 5px 10px);border:2px solid #F2ECE0;transform-origin:0 50%');
  var d1 = mk(sh, 'abs', null, 'left:' + (x0 - 1) + 'px;top:560px;width:2px;height:300px;background:#F2ECE0;opacity:.7'), d2 = mk(sh, 'abs', null, 'left:' + (x1 - 1) + 'px;top:560px;width:2px;height:300px;background:#F2ECE0;opacity:.7');
  var br = mk(sh, 'abs', null, 'left:' + x0 + 'px;top:872px;width:' + (x1 - x0) + 'px;height:18px;border:3px solid #F2ECE0;border-top:none;border-radius:0 0 10px 10px');
  var lead = mk(sh, 'abs', null, 'left:' + ((x0 + x1) / 2 - 1.5) + 'px;top:892px;width:3px;height:70px;background:#F2ECE0');
  var n = NUM(sh, '215', 'cream', 990, 150); n.style.color = '#F2ECE0'; var u = T(sh, 'करोड़', 1190, 70, 'color:#F2ECE0'); var f = T(sh, 'फासला', 1300, 84, 'color:#F2ECE0');
  tl.fromTo(A.bar, { scaleX: 0 }, { scaleX: 1, duration: .6, ease: 'power3.out' }, .05).fromTo(B.bar, { scaleX: 0 }, { scaleX: 1, duration: .6, ease: 'power3.out' }, .18);
  [A.lab, B.lab].forEach(function (e, i) { pop(tl, e, .05 + i * .13, 14); }); [A.v, B.v].forEach(function (e, i) { tl.fromTo(e, { opacity: 0 }, { opacity: 1, duration: .25 }, .4 + i * .13); });
  var c = L(s, C.phasla4) - .05; tl.fromTo(gap, { scaleX: 0, opacity: 0 }, { scaleX: 1, opacity: 1, duration: .45, ease: 'power3.out' }, c);
  tl.fromTo([d1, d2, br, lead], { opacity: 0 }, { opacity: .95, duration: .3 }, c + .3);
  var cn = L(s, C.n215[0]) + .1; slam(tl, n, cn, 2.2); slam(tl, u, cn + .1, 1.4); tl.fromTo(f, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: .4, ease: 'power3.out' }, c + .35); shake(tl, sh, cn);
  o.upd = function (lt) { var k = .5 + .5 * Math.sin(lt * 7); gap.style.boxShadow = '0 0 ' + (14 + 18 * k) + 'px rgba(242,236,224,.45)'; };
});
// ---------------- 5 twist (line 5): the line + the China flag
shot(5, function (sh, tl, s, o) {
  mk(sh, 'abs', null, 'inset:0;background:radial-gradient(ellipse at 50% 62%,rgba(240,80,63,.34),rgba(13,11,15,0) 60%)');
  var t1 = T(sh, 'लेकिन इस कहानी में एक मोड़ है।', 380, 70);
  var fl = mk(sh, 'abs', flagSVG(700), 'left:190px;top:800px;width:700px;height:467px;box-shadow:0 22px 60px rgba(0,0,0,.7);border:3px solid rgba(10,7,9,.9);transform-origin:50% 50%');
  var sl = mk(sh, 'abs', null, 'left:-200px;top:640px;width:1500px;height:6px;background:#F0503F;transform:rotate(-14deg);opacity:0');
  pop(tl, t1, .05, 22); tl.fromTo(fl, { opacity: 0, scale: .6, rotation: -8 }, { opacity: 1, scale: 1, rotation: 0, duration: .55, ease: 'back.out(1.5)' }, L(s, C.mod) - .35);
  var cm = L(s, C.mod); tl.fromTo(sl, { opacity: 1, x: -900 }, { opacity: 1, x: 900, duration: .5, ease: 'power2.inOut' }, cm - .05); tl.set(sl, { opacity: 0 }, cm + .56); shake(tl, sh, cm + .1);
  o.upd = function (lt) { fl.style.transform = 'perspective(900px) rotateY(' + (Math.sin(lt * 2.4) * 7).toFixed(2) + 'deg) rotateX(' + (Math.sin(lt * 1.7 + 1) * 3).toFixed(2) + 'deg)' + (lt < .01 ? '' : ''); };
});
// ---------------- 6 China card (line 6)
shot(6, function (sh, tl, s, o) {
  mk(sh, 'abs', null, 'inset:0;background:radial-gradient(ellipse at 50% 46%,rgba(240,80,63,.26),rgba(13,11,15,0) 60%)');
  var chip = mk(sh, 'abs', flagSVG(150), 'left:150px;top:330px;width:150px;height:100px;border:2px solid rgba(10,7,9,.9);box-shadow:0 8px 24px rgba(0,0,0,.6)');
  var n = NUM(sh, '0', 'chn', 470, 190); n.style.color = '#F0503F'; var u = T(sh, 'करोड़', 710, 84, 'color:#F0503F');
  var lab = T(sh, 'दंगल की चीन से कमाई', 860, 56);
  var ring = mk(sh, 'abs', '<svg width="320" height="320" viewBox="0 0 320 320"><circle cx="160" cy="160" r="120" fill="none" stroke="#34D1BF" stroke-width="46"/><circle id="ringc" cx="160" cy="160" r="120" fill="none" stroke="#F0503F" stroke-width="46" stroke-dasharray="0 754" transform="rotate(-90 160 160)"/></svg>', 'left:380px;top:1040px;width:320px;height:320px');
  var pc = mk(sh, 'num t', '<b>63%</b>', 'left:380px;width:320px;top:1168px;font-size:62px;');
  var c0 = L(s, C.n1305[0]) - .5, c1 = L(s, C.n1305[1]);
  pop(tl, chip, .05, 14); pop(tl, lab, .15); tl.fromTo(ring, { opacity: 0, scale: .8 }, { opacity: 1, scale: 1, duration: .4, ease: 'power3.out' }, .3); tl.fromTo(pc, { opacity: 0 }, { opacity: 1, duration: .3 }, c0 + .5);
  tl.fromTo([n, u], { opacity: 0 }, { opacity: 1, duration: .2 }, c0); slam(tl, u, c1 - .02, 1.4); shake(tl, sh, c1 - .02);
  o.upd = function (lt) { n.firstChild.textContent = '₹' + fmt(1305 * eo((lt - c0) / (c1 - c0))); var k = eo((lt - c0 - .1) / (c1 - c0 + .4)); var len = 754 * .6304 * k; ring.querySelector('#ringc').setAttribute('stroke-dasharray', len.toFixed(1) + ' 754'); };
});
// ---------------- 7 ex-China (line 7): Dangal bar loses the China slice and shrinks to 765
shot(7, function (sh, tl, s, o) {
  mk(sh, 'abs', null, 'inset:0;background:linear-gradient(rgba(242,236,224,.045) 1px,transparent 1px) 0 0/100% 90px,radial-gradient(ellipse at 50% 38%,rgba(52,209,191,.16),rgba(13,11,15,0) 58%)');
  var lab0 = T(sh, 'दंगल', 520, 46, 'text-align:left;left:150px;width:420px;color:#34D1BF');
  var teal = mk(sh, 'bar', null, 'left:150px;top:600px;width:' + 765 * PXC + 'px;background:#34D1BF;transform-origin:0 50%;border-radius:3px 0 0 3px');
  var red = mk(sh, 'bar', null, 'left:' + (150 + 765 * PXC) + 'px;top:600px;width:' + 1305 * PXC + 'px;background:#F0503F;transform-origin:0 50%;border-radius:0 3px 3px 0'); var rl = mk(sh, 'num t', '<b>₹1,305</b>', 'left:' + (150 + 765 * PXC) + 'px;width:' + 1305 * PXC + 'px;top:616px;font-size:46px;color:#0A0709;text-shadow:none');
  var n = NUM(sh, '2,070', 'dan', 790, 190); var u = T(sh, 'करोड़', 1030, 84, 'color:#34D1BF'); var lab = T(sh, 'चीन के बिना दंगल', 1155, 66);
  var th = L(s, C.hata) - .05, c1 = L(s, C.n765[1]);
  tl.fromTo([teal, red], { scaleX: 0 }, { scaleX: 1, duration: .6, ease: 'power3.out' }, .05); pop(tl, lab0, .05, 14); tl.fromTo([n, u], { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .35, ease: 'power3.out' }, .15);
  tl.to([red, rl], { y: 90, opacity: 0, rotation: 5, duration: .55, ease: 'power2.in' }, th); pop(tl, lab, L(s, C.n765[0]) - .3); slam(tl, u, c1 - .02, 1.4); shake(tl, sh, c1 - .02);
  o.upd = function (lt) { var k = ss((lt - th) / (c1 - th)); n.firstChild.textContent = '₹' + fmt(2070 + (765 - 2070) * k); };
});
// ---------------- 8 ahead (line 8): Ramayana overtakes the ex-China Dangal bar
shot(8, function (sh, tl, s, o) {
  mk(sh, 'abs', null, 'inset:0;background:linear-gradient(rgba(242,236,224,.045) 1px,transparent 1px) 0 0/100% 90px,radial-gradient(ellipse at 50% 38%,rgba(255,154,46,.2),rgba(13,11,15,0) 58%)');
  var D = barRow(sh, 560, '#34D1BF', 'दंगल', 765 * PXC, '765'), Rm = barRow(sh, 730, '#FF9A2E', 'रामायण', 1855 * PXC, '1,855');
  var x0 = 150 + 765 * PXC, x1 = 150 + 1855 * PXC;
  var gap = mk(sh, 'abs', null, 'left:' + x0 + 'px;top:730px;width:' + (x1 - x0) + 'px;height:84px;background:repeating-linear-gradient(135deg,#F2ECE0 0 5px,rgba(242,236,224,.12) 5px 10px);border:2px solid #F2ECE0;transform-origin:0 50%');
  var guide = mk(sh, 'abs', null, 'left:' + (x0 - 1) + 'px;top:545px;width:2px;height:290px;background:#F2ECE0;opacity:.7');
  var n = NUM(sh, '1,090', 'ram', 930, 190); var u = T(sh, 'करोड़', 1170, 84, 'color:#FF9A2E'); var lab = T(sh, 'रामायण आगे', 1300, 78, 'color:#FF9A2E');
  var tc = L(s, C.n1090[0]) - .3;
  tl.fromTo(D.bar, { scaleX: 0 }, { scaleX: 1, duration: .35, ease: 'power3.out' }, 0); pop(tl, D.lab, 0, 12); tl.fromTo(D.v, { opacity: 0 }, { opacity: 1, duration: .2 }, .25); pop(tl, Rm.lab, 0, 12);
  tl.fromTo(Rm.bar, { scaleX: 0 }, { scaleX: 1, duration: 1.0, ease: 'power2.inOut' }, .12); tl.fromTo(Rm.v, { opacity: 0 }, { opacity: 1, duration: .25 }, .95);
  tl.fromTo([gap, guide], { opacity: 0 }, { opacity: 1, duration: .3 }, .9); tl.fromTo(gap, { scaleX: 0 }, { scaleX: 1, duration: .5, ease: 'power3.out' }, .9);
  slam(tl, n, tc + .02, 2.2); slam(tl, u, tc + .14, 1.4); shake(tl, sh, tc + .02); tl.fromTo(lab, { opacity: 0, x: -60 }, { opacity: 1, x: 0, duration: .45, ease: 'back.out(1.7)' }, L(s, C.aage) - .35);
  o.upd = function (lt) { var k = .5 + .5 * Math.sin(lt * 7); gap.style.boxShadow = '0 0 ' + (12 + 16 * k) + 'px rgba(242,236,224,.4)'; };
});
// ---------------- 9 verdict (line 9)
shot(9, function (sh, tl, s, o) {
  var bg = BG(sh, 'img/ramayana-poster.jpg', .36, '50% 38%');
  var one = mk(sh, 'num t ram', '<b>#1</b>', 'top:400px;font-size:330px;'); one.style.textShadow = '3px 0 var(--ink),-3px 0 var(--ink),0 3px var(--ink),0 -3px var(--ink),0 8px 30px rgba(0,0,0,.6)';
  var a = T(sh, 'रामायण', 800, 92, 'color:#FF9A2E'); var v = T(sh, 'चीन के बिना रामायण पहले ही नंबर एक है।', 975, 64);
  var r2 = mk(sh, 'abs', '<span style="font:800 40px InterL;color:#34D1BF">#2</span> &nbsp;<span style="font:700 46px NotoDev;color:#34D1BF">दंगल</span> &nbsp;<span style="font:800 40px InterL;color:#F2ECE0">₹765</span>', 'left:150px;width:768px;top:1215px;text-align:center;text-shadow:1.5px 0 #0A0709,-1.5px 0 #0A0709,0 1.5px #0A0709,0 -1.5px #0A0709');
  tl.fromTo(one, { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: .38, ease: 'power4.out' }, .05); shake(tl, sh, .08); pop(tl, a, .28); pop(tl, v, L(s, C.chin_s5) - .1); tl.fromTo(r2, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: .4 }, L(s, C.ek) - .1);
  o.upd = function (lt) { KB(bg, lt / s.dur, 1.04, 1.16, 0, 0, 0, -30); };
});
// ---------------- 10 China pending (lines 10-12): map + three sub-beats, ends with the gap closing
shot(10, function (sh, tl, s, o) {
  mk(sh, 'abs', null, 'inset:0;background:radial-gradient(ellipse at 50% 30%,rgba(240,80,63,.2),rgba(13,11,15,0) 58%)');
  var box = mk(sh, 'abs', null, 'left:150px;top:340px;width:768px;height:461px;overflow:hidden;border:2px solid rgba(242,236,224,.28)');
  var mp = mk(box, 'abs', null, 'left:0;top:0;width:768px;height:461px;background:url(img/asia-map.jpg) center/cover;filter:brightness(.62) saturate(.8);will-change:transform');
  var dash = mk(box, 'abs', '<svg width="768" height="461" viewBox="0 0 768 461"><polygon id="cnpoly" fill="rgba(240,80,63,.18)" stroke="#F0503F" stroke-width="4" stroke-dasharray="14 10" points=""/></svg>', 'left:0;top:0;width:768px;height:461px');
  var P = [[74, 39], [80, 45], [88, 49], [96, 43], [111, 43], [117, 47], [121, 53], [127, 50], [134, 48], [131, 43], [124, 40], [122, 40], [121, 37], [122, 31], [120, 27], [117, 23], [110, 21], [108, 22], [101, 22], [98, 24], [97, 28], [92, 28], [88, 28], [81, 30], [79, 33], [75, 36]];
  box.querySelector('#cnpoly').setAttribute('points', P.map(function (p) { return ((p[0] - 70) / 70 * 768).toFixed(1) + ',' + ((56 - p[1]) / 42 * 461).toFixed(1); }).join(' '));
  var ring = mk(box, 'abs', null, 'left:' + (((116.4 - 70) / 70 * 768) - 28) + 'px;top:' + (((56 - 39.9) / 42 * 461) - 28) + 'px;width:56px;height:56px;border:4px solid #F0503F;border-radius:50%');
  mk(sh, 'tag', 'NASA BLUE MARBLE · OUTLINE SCHEMATIC', 'left:150px;top:812px');
  var tA = T(sh, 'रामायण चीन में अभी रिलीज़ ही नहीं हुई है।', 880, 60);
  var q = mk(sh, 'num t chn', '<b>Q1 2027</b>', 'top:880px;font-size:118px;color:#F0503F'); var tB = T(sh, 'चीन में रिलीज़ अगले साल की शुरुआत में आ सकती है।', 1035, 56);
  var tC = T(sh, 'चीन की कमाई का छोटा सा हिस्सा भी ये फासला मिटा देगा।', 880, 56);
  var gx = 150, gy = 1090, W1 = 1855 * PXC, W2 = 2070 * PXC;
  var rb = mk(sh, 'bar', null, 'left:150px;top:1110px;width:' + W1 + 'px;background:#FF9A2E;transform-origin:0 50%;height:64px'); var db = mk(sh, 'bar', null, 'left:150px;top:1190px;width:' + W2 + 'px;background:#34D1BF;transform-origin:0 50%;height:64px');
  var sl = mk(sh, 'bar', null, 'left:' + (150 + W1) + 'px;top:1110px;width:' + (W2 - W1) + 'px;height:64px;background:#F0503F;transform-origin:0 50%');
  var rl = mk(sh, 'num t', '<b>रामायण</b>', 'left:160px;width:300px;top:1121px;font-size:36px;text-align:left;color:#0A0709;text-shadow:none'); var dl = mk(sh, 'num t', '<b>दंगल</b>', 'left:160px;width:300px;top:1201px;font-size:36px;text-align:left;color:#0A0709;text-shadow:none');
  var tAs = L(s, S[9].start) , a0 = 0, b0 = L(s, C.pending) - .6 >= 0 ? 0 : 0;
  var t1 = L(s, LN[11][0]) - .2, t2 = L(s, LN[12][0]) - .2;
  tl.fromTo(box, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .5, ease: 'power3.out' }, 0); tl.fromTo(ring, { scale: .2, opacity: 0 }, { scale: 1, opacity: 1, duration: .45, ease: 'back.out(2)' }, .4);
  pop(tl, tA, .3); fadeOut(tl, tA, t1 - .05, .2); tl.fromTo([q, tB], { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: .4, ease: 'power3.out' }, t1 + .1); tl.fromTo(q, { scale: 1.5 }, { scale: 1, duration: .3, ease: 'power4.out' }, L(s, C.shuru) - .25);
  fadeOut(tl, [q, tB], t2 - .05, .2); tl.fromTo(tC, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: .4, ease: 'power3.out' }, t2 + .1);
  tl.fromTo([rb, db], { scaleX: 0 }, { scaleX: 1, duration: .55, ease: 'power3.out' }, t2 + .1); tl.fromTo([rl, dl], { opacity: 0 }, { opacity: 1, duration: .2 }, t2 + .35);
  tl.fromTo(sl, { scaleX: 0, opacity: 1 }, { scaleX: 1, opacity: 1, duration: .55, ease: 'power2.inOut' }, L(s, C.phasla12) - .25); tl.to(sl, { backgroundColor: '#F2ECE0', duration: .3 }, L(s, C.mita) + .1);
  tl.set([rb, db, sl, rl, dl], { opacity: 0 }, 0); tl.set([rb, db, rl, dl], { opacity: 1 }, t2 + .1); tl.set(sl, { opacity: 1 }, L(s, C.phasla12) - .25);
  o.upd = function (lt) { KB(mp, lt / s.dur, 1.0, 1.22, 0, 0, -50, 20); var k = .5 + .5 * Math.sin(lt * 6); ring.style.boxShadow = '0 0 ' + (10 + 22 * k) + 'px rgba(240,80,63,.8)'; ring.style.transform = 'scale(' + (1 + .25 * k).toFixed(3) + ')'; };
});
// ---------------- 11 Tiwari (lines 13-14)
shot(11, function (sh, tl, s, o) {
  var bg = BG(sh, 'img/dangal-backdrop.jpg', .42, '72% 50%');
  var a = T(sh, 'दंगल के निर्देशक भी नितेश तिवारी ही थे।', 420, 66);
  var pL = mk(sh, 'poster', null, 'left:230px;top:820px;width:260px;height:390px;background-image:url(img/dangal-poster.jpg);border:3px solid var(--dan);transform:rotate(-4deg)');
  var pR = mk(sh, 'poster', null, 'left:590px;top:820px;width:260px;height:390px;background-image:url(img/ramayana-poster.jpg);border:3px solid var(--ram);transform:rotate(4deg)');
  var link = mk(sh, 'abs', '<svg width="768" height="120" viewBox="0 0 768 120"><path d="M 140 100 Q 384 -40 628 100" fill="none" stroke="#F2ECE0" stroke-width="5" stroke-dasharray="12 10"/></svg>', 'left:150px;top:690px;width:768px;height:120px'); var dot = mk(sh, 'abs', null, 'left:0;top:0;width:26px;height:26px;border-radius:50%;background:#F2ECE0;box-shadow:0 0 18px #F2ECE0');
  var b = T(sh, 'अपना ही रिकॉर्ड तोड़ने का मौका, उसी के हाथ में है।', 1300, 58);
  var t13 = L(s, LN[13][0]) - .1, t14 = L(s, C.l14) - .1;
  pop(tl, a, t13 + .05); tl.fromTo(pL, { opacity: 0, x: -80, rotation: -12 }, { opacity: 1, x: 0, rotation: -4, duration: .5, ease: 'back.out(1.5)' }, t13 + .6); tl.fromTo(pR, { opacity: 0, x: 80, rotation: 12 }, { opacity: 1, x: 0, rotation: 4, duration: .5, ease: 'back.out(1.5)' }, t13 + .85);
  tl.fromTo(link, { opacity: 0 }, { opacity: 1, duration: .4 }, t13 + 1.2); pop(tl, b, t14 + .05);
  tl.set([a, pL, pR, link, b, dot], { opacity: 0 }, 0); tl.set(dot, { opacity: 1 }, t13 + 1.3);
  o.upd = function (lt) { KB(bg, lt / s.dur, 1.05, 1.18, 0, 0, -30, -10); var u = clamp((lt - t13 - 1.3) / 1.4, 0, 1), k = ss(u), t = k; var x = 140 + (628 - 140) * t, y = (1 - t) * (1 - t) * 100 + 2 * t * (1 - t) * (-40) + t * t * 100; dot.style.left = (150 + x - 13) + 'px'; dot.style.top = (690 + y - 13) + 'px'; dot.style.opacity = lt > t13 + 1.3 ? 1 : 0; };
});
// ---------------- 12 close (line 15) + brand end card
shot(12, function (sh, tl, s, o) {
  mk(sh, 'abs', null, 'inset:0;background:radial-gradient(ellipse at 24% 40%,rgba(255,154,46,.22),rgba(13,11,15,0) 50%),radial-gradient(ellipse at 78% 40%,rgba(52,209,191,.2),rgba(13,11,15,0) 50%)');
  var q = T(sh, 'रामायण दंगल को पीछे छोड़ देगी?', 360, 72); var c = T(sh, 'कमेंट में लिखिए।', 560, 62, 'color:#FF9A2E');
  var card = mk(sh, 'abs', null, 'left:150px;top:800px;width:768px;height:560px');
  var pic = mk(card, 'abs', null, 'left:284px;top:0;width:200px;height:200px;border-radius:50%;background:url(img/profile.jpg) center/cover;border:6px solid #b4f000;box-shadow:0 0 0 8px #0D0B0F,0 10px 34px rgba(0,0,0,.6)');
  var hn = mk(card, 'num t', '<b>nerdlogic.co</b>', 'left:0;top:240px;font-size:96px;color:#F2ECE0;letter-spacing:-.03em'); var fb = mk(card, 'abs', '<div style="font:800 44px InterL;letter-spacing:.12em;color:#0D0B0F;text-align:center;line-height:84px">FOLLOW</div>', 'left:244px;top:390px;width:280px;height:84px;background:#b4f000;border-radius:6px');
  pop(tl, q, .05, 18); pop(tl, c, .45); tl.fromTo(pic, { opacity: 0, scale: .4 }, { opacity: 1, scale: 1, duration: .5, ease: 'back.out(1.8)' }, .75); pop(tl, hn, .95); tl.fromTo(fb, { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .4, ease: 'back.out(2)' }, 1.2);
  o.upd = function (lt) { var k = 1 + .045 * Math.sin(lt * 5.2); if (lt > 1.5) fb.style.transform = 'scale(' + k.toFixed(3) + ')'; };
});
function idx(t) { var k = 0; for (var i = 0; i < S.length; i++) if (t >= S[i].start - 1e-6) k = i; return k; }
window.__reelDurationSec = 60;
window.__seek = function (t) {
  var i = idx(t); for (var j = 0; j < SHOTS.length; j++) SHOTS[j].el.style.display = j === i ? 'block' : 'none';
  var o = SHOTS[i], lt = t - o.s.start; o.tl.time(lt, false); if (o.upd) o.upd(lt, t);
};
window.__ready = false;
Promise.all([document.fonts.load('700 40px NotoDev', 'रामायण दंगल करोड़ ₹'), document.fonts.load('700 40px InterL', 'Aa 0123 ₹ vs'), document.fonts.load('800 40px InterL', 'Aa 0123456789 #1 ₹ FOLLOW')]).then(function () { return Promise.all(Array.from(document.images || [])); }).then(function () { var imgs = ['ramayana-poster', 'dangal-poster', 'ramayana-backdrop', 'dangal-backdrop', 'asia-map', 'profile']; return Promise.all(imgs.map(function (n) { return new Promise(function (r) { var im = new Image(); im.onload = im.onerror = r; im.src = 'img/' + n + '.jpg'; }); })); }).then(function () { return Promise.all([['s2', 145], ['s3', 145]].map(function (k) { VID[k[0]] = []; var ps = []; for (var i = 1; i <= k[1]; i++) (function (i) { var im = new Image(); im.src = 'vid/' + k[0] + '_' + ('00' + i).slice(-3) + '.jpg'; VID[k[0]].push(im); ps.push(im.decode().catch(function () { })); })(i); return Promise.all(ps); })); }).then(function () { window.__seek(0); window.__ready = true; });
})();
