(function () {
'use strict';
var T = window.TIMING, G = T.groups, DUR = T.dur, CR = window.CREDITS || {};
window.__reelDurationSec = DUR; window.__ready = false;
function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
function u(t, t0, d) { return clamp((t - t0) / d, 0, 1); }
function eo(x) { return 1 - Math.pow(1 - x, 3); }
function eio(x) { return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }
function back(x) { var c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); }
function lerp(a, b, x) { return a + (b - a) * x; }
function hash(n) { var h = (n * 2654435761) >>> 0; h ^= h >>> 15; h = Math.imul(h, 2246822519) >>> 0; h ^= h >>> 13; return (h & 0xffff) / 65535; }
var Gm = {}; G.forEach(function (g) { Gm[g.id] = g; });
function gs(id) { return Gm[id].w0; } function ge(id) { return Gm[id].w1; }
var MISS = window.__ws = [];
function WT(id, sub, n) {           // start time of the n-th display word of group id that contains sub (alternatives a|b)
  var w = Gm[id].words, k = 0, alts = sub.split('|');
  for (var i = 0; i < w.length; i++) if (alts.some(function (a) { return w[i][0].indexOf(a) >= 0; })) { if (k === (n || 0)) return w[i][1]; k++; }
  MISS.push(id + ':' + sub); return Gm[id].w0;
}
function inr(n) { n = Math.round(n); var s = String(Math.abs(n)), last3 = s.slice(-3), rest = s.slice(0, -3); if (rest) last3 = ',' + last3; rest = rest.replace(/\B(?=(\d{2})+(?!\d))/g, ','); return (n < 0 ? '−' : '') + rest + last3; }
var shotsEl = document.getElementById('shots'), cap = document.getElementById('cap'), credit = document.getElementById('credit'), flash = document.getElementById('flash'), weave = document.getElementById('weave');
function E(tag, cls, css, html, par) { var e = document.createElement(tag); if (cls) e.className = cls; if (css) e.style.cssText = css; if (html != null) e.innerHTML = html; (par || shotsEl).appendChild(e); return e; }
function op(e, v) { e.style.opacity = v; }
function tf(e, s) { e.style.transform = s; }
// pop-in: opacity + scale with back ease; returns progress
function pop(e, t, t0, d, from) { var x = u(t, t0, d || .35); op(e, Math.min(1, x * 2.2)); tf(e, 'scale(' + lerp(from == null ? .6 : from, 1, back(x)) + ')'); return x; }
function rise(e, t, t0, d, dy) { var x = eo(u(t, t0, d || .4)); op(e, x); tf(e, 'translateY(' + ((1 - x) * (dy == null ? 40 : dy)) + 'px)'); return x; }
function slam(e, t, t0) { var x = u(t, t0, .28); op(e, x > 0 ? 1 : 0); tf(e, 'scale(' + lerp(2.1, 1, eo(x)) + ') rotate(' + lerp(-14, -6, eo(x)) + 'deg)'); return x; }
// ---------- photo with Ken Burns (pure function of local time) ----------
function photo(par, name, css) { var im = E('div', '', 'display:none', null, par); im.__n = name; return im; }   // no photos: the gold world (bg3d.js) is the picture
function kb(im, lt, d, s0, s1, x0, x1, y0, y1) { var x = eio(clamp(lt / d, 0, 1)); tf(im, 'translate(' + lerp(x0, x1, x) + 'px,' + lerp(y0, y1, x) + 'px) scale(' + lerp(s0, s1, x) + ')'); }
// ---------- shots ----------
var SH = [];
function shot(a, build, upd, ph) { var el = E('div', 'shot'); var o = { a: a, el: el, upd: upd, ph: null }; build(el, o); SH.push(o); return o; }
// shot start times (absolute) are resolved from the voice timing
var S1 = 0, S1b = gs('g1') + 1.25;
// ===== g1: hook =====
shot(S1, function (el, o) {
  o.im = photo(el, 'bars'); E('div', 'grade', '', null, el);
  o.dt = E('div', 'dtag', 'left:150px;top:170px;font-size:40px', '4 Dec 2026 · दिल्ली का भाव', el);
  o.eb = E('div', 'y', 'position:absolute;left:150px;top:300px;font-size:88px;color:#ffe3a0', 'एक दिन में', el);
  o.big = E('div', 'y', 'position:absolute;left:140px;top:425px;font-size:166px;line-height:1;color:#ff5b3a;transform-origin:0 50%', '−₹2,800', el);
  o.sub = E('div', 'd', 'position:absolute;left:150px;top:660px;font-size:44px;color:#f6ead0;text-shadow:0 3px 10px rgba(0,0,0,.7)', '10 ग्राम सोना · 99.9% शुद्ध', el);
  o.arr = E('div', 'y', 'position:absolute;left:650px;top:250px;font-size:120px;line-height:1;color:#ff5b3a', '↓', el);
}, function (t, lt, o) {
  kb(o.im, lt, 3, 1.18, 1.32, 0, -40, 40, 80);
  op(o.dt, 1); op(o.eb, 1); var x = u(t, 0, .35); tf(o.big, 'scale(' + lerp(1.12, 1, eo(x)) + ')'); op(o.sub, 1);
  tf(o.arr, 'translateY(' + (Math.sin(t * 5) * 8) + 'px)');
}, 'bars');
shot(S1b, function (el, o) {
  o.im = photo(el, 'bars'); E('div', 'grade', '', null, el);
  var sv = '<svg width="768" height="420" viewBox="0 0 768 420"><polyline id="ln" fill="none" stroke="#ff5b3a" stroke-width="12" stroke-linejoin="round" stroke-linecap="round" points=""/></svg>';
  o.ch = E('div', '', 'position:absolute;left:150px;top:300px;width:768px;height:420px', sv, el);
  o.l1 = E('div', 'y', 'position:absolute;left:150px;top:200px;font-size:64px;color:#ffe3a0', '₹1,28,300', el);
  o.l2 = E('div', 'y', 'position:absolute;left:560px;top:740px;font-size:64px;color:#ff5b3a', '₹1,25,500', el);
  o.dt = E('div', 'dtag', 'left:150px;top:850px', '3 दिसंबर → 4 दिसंबर', el);
}, function (t, lt, o) {
  kb(o.im, lt, 3, 1.4, 1.5, -120, -160, 120, 60);
  var P = [[0, 60], [120, 70], [250, 40], [380, 55], [470, 50], [560, 300], [700, 330], [768, 320]], n = clamp(lt / 1.1, 0, 1) * (P.length - 1), pts = [];
  for (var i = 0; i <= Math.floor(n); i++) pts.push(P[i]);
  var k = Math.floor(n); if (k < P.length - 1) { var f = n - k; pts.push([lerp(P[k][0], P[k + 1][0], f), lerp(P[k][1], P[k + 1][1], f)]); }
  o.ch.querySelector('#ln').setAttribute('points', pts.map(function (p) { return p.join(','); }).join(' '));
  op(o.l1, 1); rise(o.l2, lt, .75, .3); rise(o.dt, lt, .2, .3);
}, 'bars');
// ===== g2: the drop, on a jeweller's rate board =====
var S2 = gs('g2') - .15, S2b = WT('g2', '1,25,500|पर') - .25;
shot(S2, function (el, o) {
  o.im = photo(el, 'bangles1'); E('div', 'grade', '', null, el);
  o.board = E('div', 'paper', 'left:150px;top:300px;width:768px;height:470px;padding:30px 40px 0 96px', '', el);
  E('div', 'd', 'font-size:40px;color:#7a1b1f', 'दिल्ली सर्राफ़ा भाव · सोना 99.9%', o.board);
  E('div', 'd', 'font-size:34px;color:#5a3a2a;margin-top:8px', '10 ग्राम · टैक्स सहित', o.board);
  o.num = E('div', 'y', 'position:absolute;left:96px;top:190px;font-size:118px;color:#24140f;text-shadow:none', '₹1,28,300', o.board);
  o.dd = E('div', 'd', 'position:absolute;left:96px;top:350px;font-size:46px;color:#c0341f', '', o.board);
  o.dt = E('div', 'dtag', 'left:150px;top:180px', '3 दिसंबर का बंद भाव', el);
  o.src = E('div', 'src', 'left:150px;top:800px', 'PTI · All India Sarafa Association · 4 Dec 2026', el);
}, function (t, lt, o) {
  kb(o.im, lt, 3.5, 1.15, 1.25, 40, -40, -60, 0);
  rise(o.board, lt, 0, .35); op(o.src, u(lt, .4, .3)); op(o.dt, 1);
  var t1 = WT('g2', '1,28,300'), t2 = WT('g2', '1,25,500'); var x = eio(u(t, t2 - .1, .9));
  o.num.textContent = '₹' + inr(lerp(128300, 125500, x)); o.num.style.color = x > 0 ? '#c0341f' : '#24140f';
  o.dt.textContent = x > 0 ? '4 दिसंबर का भाव' : '3 दिसंबर का बंद भाव';
  o.dd.textContent = x > .02 ? '▼ ₹' + inr(2800 * x) + ' एक दिन में' : '';
}, 'bangles1');
// bars to scale-free comparison: two columns, gap bracket
shot(S2b, function (el, o) {
  o.im = photo(el, 'bangles1'); E('div', 'grade', 'background:rgba(30,5,7,.72)', null, el);
  o.c1 = E('div', '', 'position:absolute;left:230px;top:330px;width:220px;height:860px;background:linear-gradient(180deg,#ffe3a0,#c99a2e);border-radius:10px 10px 0 0;transform-origin:50% 100%', '', el);
  o.c2 = E('div', '', 'position:absolute;left:600px;top:349px;width:220px;height:841px;background:linear-gradient(180deg,#ffd27a,#b8841f);border-radius:10px 10px 0 0;transform-origin:50% 100%', '', el);
  o.gap = E('div', '', 'position:absolute;left:592px;top:330px;width:236px;height:19px;background:#ff5b3a;border-radius:4px', '', el);
  o.l1 = E('div', 'y', 'position:absolute;left:190px;top:236px;font-size:58px', '₹1,28,300', el);
  o.l2 = E('div', 'y', 'position:absolute;left:600px;top:392px;width:220px;text-align:center;font-size:40px;color:#24140f;text-shadow:none;white-space:nowrap', '₹1,25,500', el);
  o.g = E('div', 'y', 'position:absolute;left:560px;top:230px;font-size:64px;color:#ff5b3a', '−₹2,800', el);
  o.n = E('div', 'd', 'position:absolute;left:150px;top:1205px;font-size:30px;color:#ffe3a0', 'स्तंभ पैमाने पर बने हैं · ₹2,800 = पूरे भाव का 2.2%', el);
}, function (t, lt, o) {
  kb(o.im, lt, 3, 1.3, 1.36, 0, 30, 0, 0);
  var x = eo(u(lt, 0, .5)); tf(o.c1, 'scaleY(' + x + ')'); tf(o.c2, 'scaleY(' + x + ')'); op(o.l1, x); op(o.l2, x);
  pop(o.gap, lt, .55, .3, .2); pop(o.g, lt, .7, .35); op(o.n, u(lt, .9, .3));
  o.gap.style.boxShadow = '0 0 ' + (18 + 10 * Math.sin(lt * 6)) + 'px #ff5b3a';
}, 'bangles1');
// ===== g3: village savings =====
var S3 = gs('g3') - .15, S3b = WT('g3', 'तो') - .2;
shot(S3, function (el, o) {
  o.im = photo(el, 'village'); E('div', 'grade', '', null, el);
  o.h = E('div', 'y', 'position:absolute;left:150px;top:220px;font-size:96px;line-height:1.15', 'गाँव का<br><span style="color:#f2c14e">बचत खाता</span>', el);
  o.st = E('div', 'stamp', 'left:520px;top:560px;color:#f2c14e;border-color:#f2c14e', 'सोना', el);
}, function (t, lt, o) { kb(o.im, lt, 3, 1.05, 1.18, 0, 0, 0, -50); rise(o.h, lt, 0, .4); slam(o.st, t, WT('g3', 'सोना') ); }, 'village');
shot(S3b, function (el, o) {
  o.im = photo(el, 'mangalsutra'); E('div', 'grade', '', null, el);
  o.h = E('div', 'y', 'position:absolute;left:150px;top:220px;font-size:104px;line-height:1.12', 'आपके सोने में,<br><span style="color:#ff5b3a">कितना घटा?</span>', el);
}, function (t, lt, o) { kb(o.im, lt, 3, 1.25, 1.1, 0, 0, -80, 0); pop(o.h, lt, .05, .4, .85); }, 'mangalsutra');
// ===== g4: per gram =====
var S4 = gs('g4') - .15, S4b = WT('g4', 'यानी') - .15;
function notes(par, x, y) {      // ₹2,800 as 5 × ₹500 + 3 × ₹100 (drawn, symbolic)
  var a = [];
  for (var i = 0; i < 8; i++) {
    var big = i < 5, n = E('div', '', 'position:absolute;left:' + x + 'px;top:' + (y - i * 26) + 'px;width:330px;height:150px;border-radius:8px;border:3px solid rgba(0,0,0,.25);box-shadow:0 6px 12px rgba(0,0,0,.35);background:' + (big ? 'linear-gradient(90deg,#b9b4a6,#d8d2c1 60%,#a9a392)' : 'linear-gradient(90deg,#a99bc7,#cbbfe3 60%,#9688b8)') + ';display:flex;align-items:center;justify-content:center;font:400 64px Yatra;color:rgba(40,30,30,.8)', '₹' + (big ? 500 : 100), par);
    a.push(n);
  }
  return a;
}
shot(S4, function (el, o) {
  o.im = photo(el, 'sovereigns'); E('div', 'grade', 'background:rgba(30,5,7,.55)', null, el);
  o.bar = E('div', 'card', 'left:150px;top:330px;width:340px;height:420px;background:linear-gradient(135deg,#f6dc7a,#c8921c 55%,#f3d46a);display:flex;align-items:center;justify-content:center;flex-direction:column;color:#5a3a08;font-family:Anton,Inter;text-shadow:none', '<div style="font-size:120px;line-height:1">10 g</div><div style="font-size:46px;letter-spacing:6px">999.0</div>', el);
  o.bl = E('div', 'tag', 'left:150px;top:770px', '10 ग्राम सोना · चित्र (drawn)', el); o.bl.style.fontFamily = 'Deva';
  o.eq = E('div', 'y', 'position:absolute;left:510px;top:450px;font-size:110px', '=', el);
  o.ns = notes(el, 565, 640);
  o.nl = E('div', 'y', 'position:absolute;left:600px;top:250px;font-size:78px;color:#ff5b3a', '₹2,800', el);
  o.sym = E('div', 'src', 'left:575px;top:820px', '5 × ₹500 + 3 × ₹100 · drawn', el);
}, function (t, lt, o) {
  kb(o.im, lt, 3, 1.35, 1.45, 0, -30, 0, 0);
  rise(o.bar, lt, 0, .4); op(o.bl, u(lt, .2, .3)); pop(o.eq, lt, .35, .3);
  for (var i = 0; i < o.ns.length; i++) { var x = eo(u(lt, .45 + i * .09, .28)); op(o.ns[i], x); tf(o.ns[i], 'translateY(' + (1 - x) * -160 + 'px) rotate(' + ((hash(i + 7) - .5) * 8) + 'deg)'); }
  pop(o.nl, lt, 1.2, .35); op(o.sym, u(lt, 1.3, .3));
}, 'sovereigns');
shot(S4b, function (el, o) {
  o.p = E('div', 'paper', 'left:150px;top:250px;width:768px;height:900px', '', el);
  o.r1 = E('div', 'y', 'position:absolute;left:100px;top:60px;font-size:86px;color:#24140f;text-shadow:none', '₹2,800', o.p);
  o.r2 = E('div', 'y', 'position:absolute;left:100px;top:190px;font-size:86px;color:#24140f;text-shadow:none', '÷ 10 ग्राम', o.p);
  o.ln = E('div', '', 'position:absolute;left:96px;top:330px;width:560px;height:8px;background:#24140f;transform-origin:0 50%', '', o.p);
  o.r3 = E('div', 'y', 'position:absolute;left:100px;top:380px;font-size:150px;color:#c0341f;text-shadow:none', '₹280', o.p);
  o.r4 = E('div', 'd', 'position:absolute;left:104px;top:580px;font-size:56px;color:#5a3a2a', 'हर एक ग्राम पर', o.p);
  o.gr = E('div', '', 'position:absolute;left:520px;top:620px;width:150px;height:240px;border-radius:14px;overflow:hidden;box-shadow:0 8px 18px rgba(0,0,0,.4)', '<div style="width:100%;height:100%;background:linear-gradient(135deg,#f6dc7a,#c8921c 55%,#f3d46a);display:flex;align-items:center;justify-content:center;font:400 54px Anton,Inter;color:#5a3a08">1 g</div>', o.p);
  o.gl = E('div', 'src', 'left:500px;top:880px;color:#5a3a2a', '1 ग्राम की छड़ (drawn)', o.p);
}, function (t, lt, o) {
  rise(o.p, lt, 0, .35, 60); op(o.r1, 1); rise(o.r2, lt, .15, .3); tf(o.ln, 'scaleX(' + eo(u(lt, .45, .35)) + ')');
  pop(o.r3, t, WT('g4', '₹280') - .1, .4, .5); op(o.r4, u(t, WT('g4', '₹280'), .3)); pop(o.gr, lt, .9, .4); op(o.gl, u(lt, 1, .3));
}, 'chipcrop');
// ===== g5: tola =====
var S5 = gs('g5') - .15, S5b = WT('g5', 'उस') - .15;
shot(S5, function (el, o) {
  o.im = photo(el, 'goldsmith'); E('div', 'grade', '', null, el);
  o.sv = E('div', '', 'position:absolute;left:150px;top:520px;width:768px;height:520px', '<svg width="768" height="520" viewBox="0 0 768 520"><g id="beam"><line x1="134" y1="120" x2="634" y2="120" stroke="#f2c14e" stroke-width="12" stroke-linecap="round"/><line x1="134" y1="120" x2="134" y2="300" stroke="#ffe3a0" stroke-width="4"/><line x1="634" y1="120" x2="634" y2="300" stroke="#ffe3a0" stroke-width="4"/><path d="M54,300 h160 a80,40 0 0 1 -160,0z" fill="#f2c14e"/><path d="M554,300 h160 a80,40 0 0 1 -160,0z" fill="#f2c14e"/><rect x="94" y="252" width="80" height="44" rx="6" fill="#ffd27a" stroke="#8a5a14" stroke-width="3"/><rect x="600" y="248" width="68" height="50" rx="6" fill="#6b5a4a"/></g><line x1="384" y1="120" x2="384" y2="480" stroke="#ffe3a0" stroke-width="10"/><rect x="304" y="470" width="160" height="22" rx="8" fill="#ffe3a0"/><circle cx="384" cy="120" r="16" fill="#ff5b3a"/></svg>', el);
  o.h = E('div', 'y', 'position:absolute;left:150px;top:210px;font-size:100px', '1 तोला', el);
  o.v = E('div', 'y', 'position:absolute;left:150px;top:340px;font-size:84px;color:#f2c14e', '≈ 11.66 ग्राम', el);
  o.wl = E('div', 'd', 'position:absolute;left:740px;top:870px;font-size:34px;color:#ffe3a0', 'बाट', el);
}, function (t, lt, o) {
  kb(o.im, lt, 3, 1.1, 1.22, 0, 40, 0, 0); rise(o.h, lt, 0, .35); pop(o.v, t, WT('g5', '11.66') - .1, .4, .7); rise(o.sv, lt, .1, .4);
  var a = Math.sin(lt * 3.1) * 6 * Math.exp(-lt * .9); o.sv.querySelector('#beam').setAttribute('transform', 'rotate(' + a + ' 384 120)'); op(o.wl, u(lt, .5, .3));
}, 'goldsmith');
shot(S5b, function (el, o) {
  o.im = photo(el, 'goldsmith', 'filter:blur(6px) brightness(.55)');
  o.p = E('div', 'paper', 'left:150px;top:280px;width:768px;height:640px', '', el);
  o.r1 = E('div', 'y', 'position:absolute;left:100px;top:60px;font-size:72px;color:#24140f;text-shadow:none', '₹280 × 11.66', o.p);
  o.r3 = E('div', 'y', 'position:absolute;left:100px;top:200px;font-size:140px;color:#c0341f;text-shadow:none', '≈ ₹3,265', o.p);
  o.r4 = E('div', 'd', 'position:absolute;left:104px;top:400px;font-size:52px;color:#5a3a2a', 'एक तोले पर घाटा', o.p);
  o.ch = E('div', 'dtag', 'left:150px;top:960px', '1 तोला ≈ ₹1,46,333 · 4 दिसंबर का भाव', el);
}, function (t, lt, o) {
  kb(o.im, lt, 3, 1.25, 1.3, 0, 0, 0, 0); rise(o.p, lt, 0, .35, 60); pop(o.r3, t, WT('g5', '₹3,265') - .1, .45, .5); op(o.r4, u(t, WT('g5', '₹3,265') + .2, .3)); rise(o.ch, lt, .7, .35);
}, 'goldsmith');
// ===== g6: 50 g of jewellery =====
var S6 = gs('g6') - .15, S6b = WT('g6', 'तो') - .15;
shot(S6, function (el, o) {
  o.im = photo(el, 'bangles3'); E('div', 'grade', '', null, el);
  o.as = E('div', 'dtag', 'left:150px;top:180px;color:#24140f;background:#f2c14e;border-color:#f2c14e', 'मान लीजिए', el);
  o.h = E('div', 'y', 'position:absolute;left:150px;top:290px;font-size:130px', '50 ग्राम', el);
  o.s = E('div', 'd', 'position:absolute;left:150px;top:470px;font-size:56px;color:#ffe3a0;text-shadow:0 3px 10px rgba(0,0,0,.8)', 'घर के गहने', el);
}, function (t, lt, o) { kb(o.im, lt, 3, 1.1, 1.25, 0, -40, 40, 0); pop(o.as, lt, 0, .3); pop(o.h, lt, .15, .4, .6); rise(o.s, lt, .4, .3); }, 'bangles3');
shot(S6b, function (el, o) {
  o.im = photo(el, 'bangles3', 'filter:brightness(.5)');
  o.p = E('div', 'paper', 'left:150px;top:260px;width:768px;height:560px', '', el);
  o.r1 = E('div', 'y', 'position:absolute;left:100px;top:60px;font-size:80px;color:#24140f;text-shadow:none', '₹280 × 50', o.p);
  o.r3 = E('div', 'y', 'position:absolute;left:100px;top:200px;font-size:150px;color:#c0341f;text-shadow:none', '₹14,000', o.p);
  o.st = E('div', 'stamp', 'left:520px;top:700px;background:rgba(30,5,7,.6)', 'काग़ज़ पर', el);
  o.fn = E('div', 'dsrc', 'left:150px;top:860px;font-size:34px;line-height:1.35;width:700px;white-space:normal;padding:16px 22px;border-radius:14px;background:rgba(24,5,7,.82);color:#f6ead0', '99.9% शुद्ध सोने के भाव से हिसाब।<br>22 कैरेट गहनों पर घाटा थोड़ा कम: लगभग ₹12,800.', el);
}, function (t, lt, o) {
  kb(o.im, lt, 3, 1.3, 1.36, 0, 0, 0, -30); rise(o.p, lt, 0, .35, 60); pop(o.r3, lt, .25, .4, .5); slam(o.st, t, WT('g6', 'काग़ज़')); op(o.fn, u(lt, .6, .3));
}, 'bangles3');
// ===== g7: same percent for a gram and a kilo =====
var S7 = gs('g7') - .15, S7b = WT('g7', '2.2') - .7;
shot(S7, function (el, o) {
  o.h = E('div', 'y', 'position:absolute;left:150px;top:200px;font-size:84px', 'गिरावट सबके लिए', el);
  o.p = E('div', 'y', 'position:absolute;left:150px;top:330px;font-size:230px;line-height:1;color:#ff5b3a', '−2.2%', el);
  o.pie = E('div', '', 'position:absolute;left:300px;top:640px;width:470px;height:470px;border-radius:50%;box-shadow:0 18px 40px rgba(0,0,0,.5)', '', el);
  o.nt = E('div', 'src', 'left:150px;top:1180px', '2,800 ÷ 1,28,300 = 2.18%', el);
}, function (t, lt, o) {
  rise(o.h, lt, 0, .35); pop(o.p, t, WT('g7', '2.2') - .1, .45, .5);
  var x = eo(u(lt, .2, .8)), a = 360 * (1 - .022 * x * 6);   // the slice is drawn 6× wider than true (labelled) then settles to true size
  var tru = u(lt, 1.4, .6), ang = lerp(360 * (1 - .132 * x), 360 * (1 - .022), eio(tru));
  o.pie.style.background = 'conic-gradient(#f2c14e 0deg ' + ang + 'deg,#ff5b3a ' + ang + 'deg 360deg)';
  rise(o.pie, lt, .1, .4); op(o.nt, u(lt, .5, .3));
}, null);
shot(S7b, function (el, o) {
  o.im = photo(el, 'ingot'); E('div', 'grade', 'background:rgba(30,5,7,.6)', null, el);
  function col(x, lbl, loss, val) {
    var c = E('div', '', 'position:absolute;left:' + x + 'px;top:330px;width:330px;height:620px', '', el);
    E('div', 'y', 'position:absolute;left:0;top:0;font-size:88px', lbl, c);
    var b = E('div', '', 'position:absolute;left:40px;top:140px;width:250px;height:340px;border-radius:14px;background:linear-gradient(180deg,#ffe3a0,#c99a2e);overflow:hidden', '', c);
    var cut = E('div', '', 'position:absolute;left:0;top:0;width:100%;height:' + (340 * .022 * 3) + 'px;background:#ff5b3a', '', b);
    E('div', 'y', 'position:absolute;left:0;top:510px;font-size:58px;color:#ff5b3a;white-space:nowrap', loss, c);
    E('div', 'src', 'left:4px;top:600px', val, c);
    return { c: c, cut: cut };
  }
  o.ca = col(150, '1 ग्राम', '−₹280', '−2.2%'); o.cb = col(540, '1 किलो', '−₹2,80,000', '−2.2%');
  o.n = E('div', 'src', 'left:150px;top:1010px', 'red band drawn 3× taller for visibility', el);
}, function (t, lt, o) {
  kb(o.im, lt, 3, 1.2, 1.3, 0, 0, 0, 0); rise(o.ca.c, lt, 0, .35); rise(o.cb.c, lt, .5, .35);
  op(o.ca.cut, u(lt, .3, .3)); op(o.cb.cut, u(lt, .8, .3)); op(o.n, u(lt, 1, .3));
}, 'ingot');
// ===== g8: why =====
var S8 = gs('g8') - .15, R1 = WT('g8', 'मुनाफ़ा') - .15, R2 = WT('g8', 'डॉलर|मज़बूत') - .15, R3 = WT('g8', 'कमज़ोर') - .15;
function reason(a, img, n, title, sub) {
  shot(a, function (el, o) {
    o.im = photo(el, img); E('div', 'grade', '', null, el);
    o.q = E('div', 'y', 'position:absolute;left:150px;top:190px;font-size:76px;color:#ffe3a0', 'गिरा क्यों? <span style="color:#f2c14e">' + n + '/3</span>', el);
    o.h = E('div', 'y', 'position:absolute;left:150px;top:310px;font-size:110px;line-height:1.1', title, el);
    o.s = E('div', 'd', 'position:absolute;left:150px;top:' + (title.indexOf('<br>') > 0 ? 570 : 450) + 'px;font-size:44px;color:#f6ead0;text-shadow:0 3px 10px rgba(0,0,0,.8)', sub, el);
    o.src = E('div', 'dsrc', 'left:150px;top:1200px', 'PTI: बाज़ार के जानकारों के मुताबिक', el);
    o.dots = []; for (var i = 0; i < 3; i++) o.dots.push(E('div', '', 'position:absolute;left:' + (700 + i * 60) + 'px;top:214px;width:36px;height:36px;border-radius:50%;background:' + (i < n ? '#f2c14e' : 'rgba(242,193,78,.25)'), '', el));
  }, function (t, lt, o) { kb(o.im, lt, 2.5, 1.12, 1.24, (n - 2) * 40, -(n - 2) * 40, 0, -40); op(o.q, 1); pop(o.h, lt, .05, .35, .7); rise(o.s, lt, .3, .3); op(o.src, 1); }, img);
}
reason(S8, 'sovereigns', 1, 'मुनाफ़ा-वसूली', 'ऊँचे भाव पर बेचकर मुनाफ़ा उठाना');
reason(R2, 'dollar', 2, 'मज़बूत डॉलर', 'डॉलर चढ़ा, तो सोना दबा');
reason(R3, 'bazaar', 3, 'कमज़ोर<br>माँग', 'दुकानों पर ख़रीदार कम');
// ===== g9: RBI same day =====
var S9 = gs('g9') - .15;
shot(S9, function (el, o) {
  o.im = photo(el, 'rbi'); E('div', 'grade', '', null, el);
  o.dt = E('div', 'dtag', 'left:150px;top:180px', 'उसी दिन · 4 दिसंबर', el);
  o.h = E('div', 'y', 'position:absolute;left:150px;top:290px;font-size:86px', 'RBI रेपो रेट', el);
  o.g = E('div', '', 'position:absolute;left:150px;top:430px;width:768px;height:200px;border-radius:16px;background:rgba(20,4,5,.75);border:3px solid rgba(63,193,168,.7)', '', el);
  o.fill = E('div', '', 'position:absolute;left:12px;top:12px;height:176px;border-radius:10px;background:linear-gradient(90deg,#2a8f7e,#3fc1a8)', '', o.g);
  o.v = E('div', 'y', 'position:absolute;left:40px;top:40px;font-size:110px;line-height:1', '5.50%', o.g);
  o.d = E('div', 'y', 'position:absolute;left:520px;top:60px;font-size:80px;color:#ffe3a0', '', o.g);
  o.n = E('div', 'dsrc', 'left:150px;top:660px', 'एक ही दिन की दो ख़बरें · यहाँ वजह नहीं जोड़ी गई', el);
}, function (t, lt, o) {
  kb(o.im, lt, 3.5, 1.1, 1.25, 0, 0, 60, -20); op(o.dt, 1); rise(o.h, lt, 0, .3); rise(o.g, lt, .15, .35);
  var x = eio(u(t, WT('g9', '6%') - .2, .8)); o.v.textContent = lerp(5.5, 6, x).toFixed(2) + '%'; o.fill.style.width = lerp(500, 744, x) + 'px'; o.d.textContent = x > .05 ? '+0.50' : ''; op(o.n, u(lt, 1, .3));
}, 'rbi');
// ===== g10: paper loss, price moves daily =====
var S10 = gs('g10') - .15, S10b = ge('g10') - .1;
shot(S10, function (el, o) {
  o.p = E('div', 'paper', 'left:150px;top:260px;width:768px;height:760px', '', el);
  E('div', 'd', 'position:absolute;left:100px;top:56px;font-size:58px;color:#24140f', 'बेचा नहीं', o.p);
  E('div', 'y', 'position:absolute;left:100px;top:150px;font-size:110px;color:#24140f;text-shadow:none', '= घाटा सिर्फ़', o.p);
  o.k = E('div', 'y', 'position:absolute;left:100px;top:300px;font-size:150px;color:#c0341f;text-shadow:none', 'काग़ज़ पर', o.p);
  o.st = E('div', 'stamp', 'left:470px;top:820px;background:rgba(30,5,7,.6)', 'असली नुक़सान: बेचने पर', el); o.st.style.fontSize = '44px';
}, function (t, lt, o) { rise(o.p, lt, 0, .35, 60); pop(o.k, t, WT('g10', 'काग़ज़') - .1, .4, .6); slam(o.st, t, WT('g10', 'काग़ज़') + .5); tf(o.p, 'translateY(0) rotate(' + (Math.sin(lt * 1.5) * .6) + 'deg)'); }, null);
shot(S10b, function (el, o) {
  o.h = E('div', 'y', 'position:absolute;left:150px;top:200px;font-size:90px', 'भाव रोज़ बदलता है', el);
  o.pg = []; var dd = ['4', '5', '6', '7'];
  for (var i = 3; i >= 0; i--) {
    var c = E('div', 'paper', 'left:220px;top:380px;width:640px;height:780px;transform-origin:50% 0', '', el);
    E('div', '', 'position:absolute;left:0;top:0;width:100%;height:150px;background:#9b1c22;border-radius:14px 14px 0 0', '', c);
    E('div', 'd', 'position:absolute;left:0;width:100%;top:40px;text-align:center;font-size:64px;color:#f6ead0', 'दिसंबर', c);
    E('div', 'y', 'position:absolute;left:0;width:100%;top:200px;text-align:center;font-size:310px;color:#24140f;text-shadow:none', dd[i], c);
    E('div', 'd', 'position:absolute;left:0;width:100%;top:600px;text-align:center;font-size:50px;color:' + (i ? '#7a5a3a' : '#c0341f'), i ? 'भाव: अपने सुनार से पूछिए' : '₹1,25,500 / 10 ग्राम', c);
    o.pg[i] = c;
  }
  o.sr = E('div', 'src', 'left:150px;top:1230px', 'भाव: 4 दिसंबर 2026 · PTI / ऑल इंडिया सर्राफ़ा एसोसिएशन · दिल्ली 99.9%', el);
}, function (t, lt, o) {
  rise(o.h, lt, 0, .3); op(o.sr, u(lt, .3, .3));
  for (var i = 0; i < 4; i++) { var x = eio(u(lt, .5 + i * .45, .35)); if (i === 3) x = 0; tf(o.pg[i], 'perspective(1200px) rotateX(' + (x * 100) + 'deg)'); op(o.pg[i], i === 3 || x < .98 ? 1 : 0); }
}, null);
// ===== g11: send prompt =====
var S11 = gs('g11') - .15;
shot(S11, function (el, o) {
  o.im = photo(el, 'thali'); E('div', 'grade', '', null, el);
  o.h = E('div', 'y', 'position:absolute;left:150px;top:200px;font-size:92px;line-height:1.15', 'ये हिसाब<br><span style="color:#f2c14e">भेजिए</span>', el);
  o.phone = E('div', '', 'position:absolute;left:470px;top:440px;width:448px;height:560px;border-radius:40px;background:#15090a;border:6px solid #3a2a20;box-shadow:0 20px 40px rgba(0,0,0,.6)', '', el);
  o.rows = [];
  ['मम्मी', 'दादी'].forEach(function (nm, i) {
    var r = E('div', '', 'position:absolute;left:30px;top:' + (70 + i * 150) + 'px;width:376px;height:120px;border-radius:24px;background:#2a1a14;display:flex;align-items:center;gap:22px;padding-left:22px', '<div style="width:76px;height:76px;border-radius:50%;background:' + (i ? '#3fc1a8' : '#f2c14e') + '"></div><div class="d" style="font-size:50px;color:#f6ead0">' + nm + '</div>', o.phone);
    o.rows.push(r);
  });
  o.btn = E('div', 'd', 'position:absolute;left:30px;top:390px;width:376px;height:110px;border-radius:24px;background:#f2c14e;color:#24140f;font-size:52px;display:flex;align-items:center;justify-content:center', 'भेजें ➤', o.phone);
}, function (t, lt, o) {
  kb(o.im, lt, 3, 1.15, 1.25, 0, 0, 0, -40); rise(o.h, lt, 0, .35); rise(o.phone, lt, .2, .4, 80);
  o.rows.forEach(function (r, i) { var x = u(t, WT('g11', i ? 'दादी' : 'मम्मी') - .05, .3); r.style.background = x > 0 ? 'rgba(242,193,78,' + (.15 + .25 * x) + ')' : '#2a1a14'; r.style.outline = x > 0 ? '4px solid #f2c14e' : 'none'; });
  var p = u(t, WT('g11', 'भेजिए') , .3); tf(o.btn, 'scale(' + (1 + .08 * Math.sin(p * Math.PI)) + ')');
}, 'thali');
// ===== g12: end card =====
var S12 = gs('g12') - .25;
shot(S12, function (el, o) {
  o.ring = E('div', '', 'position:absolute;left:390px;top:330px;width:300px;height:300px;border-radius:50%;background:#0b1020;border:10px solid #b4f000;box-shadow:0 0 0 8px #15090a,0 20px 50px rgba(0,0,0,.6);overflow:hidden', '<img src="profile.jpg" style="width:100%;height:100%;object-fit:cover">', el);
  o.h = E('div', '', 'position:absolute;left:150px;top:680px;width:768px;text-align:center;font:600 76px/1 Ui;color:#f6ead0;letter-spacing:.02em', 'nerdlogic.co', el);
  o.b = []; ['LIKE', 'SHARE', 'SUBSCRIBE'].forEach(function (w, i) {
    o.b.push(E('div', '', 'position:absolute;top:820px;left:' + [150, 360, 580][i] + 'px;width:' + [190, 200, 300][i] + 'px;height:96px;border-radius:48px;display:flex;align-items:center;justify-content:center;font:600 36px/1 Ui;letter-spacing:.08em;' + (i === 2 ? 'background:#ff5b3a;color:#fff' : 'background:#f2c14e;color:#24140f'), w, el));
  });
  o.s = E('div', 'd', 'position:absolute;left:150px;top:960px;width:768px;text-align:center;font-size:44px;color:#ffe3a0', 'सोने का हिसाब · आसान भाषा में', el);
}, function (t, lt, o) {
  pop(o.ring, lt, 0, .45, .5); var r = 1 + .03 * Math.sin(lt * 4); o.ring.style.transform += ' scale(' + r + ')'; rise(o.h, lt, .15, .3);
  var keys = ['लाइक', 'शेयर', 'सब्सक्राइब'];
  o.b.forEach(function (b, i) { var tw = WT('g12', keys[i]); pop(b, t, tw - .1, .3, .5); var pulse = u(t, tw, .4); b.style.boxShadow = '0 0 ' + (30 * Math.sin(pulse * Math.PI)) + 'px #ffe3a0'; });
  rise(o.s, lt, .9, .3);
}, null);
// ===== g13: loop echo — same composition as frame 0 =====
var S13 = gs('g13') - .1;
shot(S13, function (el, o) {
  o.im = photo(el, 'bars'); E('div', 'grade', '', null, el);
  o.dt = E('div', 'dtag', 'left:150px;top:176px', 'अगली बार भी, यही सवाल', el);
  o.eb = E('div', 'y', 'position:absolute;left:150px;top:300px;font-size:88px;color:#ffe3a0', 'एक दिन में', el);
  o.big = E('div', 'y', 'position:absolute;left:150px;top:420px;font-size:150px;line-height:1.05;color:#ff5b3a', 'कितना<br>गिरा?', el);
  o.sub = E('div', 'd', 'position:absolute;left:150px;top:760px;font-size:44px;color:#f6ead0;text-shadow:0 3px 10px rgba(0,0,0,.7)', 'पूछिए: ग्राम पर कितना?', el);
  o.mini = E('div', '', 'position:absolute;left:150px;top:1150px;width:84px;height:84px;border-radius:50%;border:4px solid #b4f000;overflow:hidden', '<img src="profile.jpg" style="width:100%;height:100%">', el);
  o.mt = E('div', '', 'position:absolute;left:250px;top:1172px;font:600 34px/1 Ui;color:#f6ead0', 'nerdlogic.co', el);
}, function (t, lt, o) { kb(o.im, lt, 4, 1.32, 1.18, -40, 0, 80, 40); rise(o.dt, lt, 0, .3); rise(o.eb, lt, .1, .3); pop(o.big, t, WT('g13', 'कितना') - .1, .4, .7); rise(o.sub, lt, .6, .3); op(o.mini, 1); op(o.mt, 1); }, 'bars');
SH.sort(function (a, b) { return a.a - b.a; });
for (var i = 0; i < SH.length; i++) SH[i].end = i + 1 < SH.length ? SH[i + 1].a : DUR + 1;
// ---------- sound events for the mix (dumped by tools/events.mjs) ----------
var EV = window.EV = [];
SH.forEach(function (s, i) { if (i) EV.push({ t: s.a, k: 'cut' }); });
EV.push({ t: 0.02, k: 'boom' }, { t: S1b + .05, k: 'whoosh' }, { t: WT('g2', '1,25,500'), k: 'punch' }, { t: S2b + .55, k: 'glock' });
EV.push({ t: WT('g3', 'सोना'), k: 'stamp' }, { t: S4 + .45, k: 'coins' }, { t: WT('g4', '₹280'), k: 'glock' }, { t: WT('g5', '₹3,265'), k: 'glock' });
EV.push({ t: WT('g6', 'काग़ज़'), k: 'stamp' }, { t: WT('g7', '2.2'), k: 'punch' }, { t: R2, k: 'tick' }, { t: R3, k: 'tick' }, { t: S8 + .05, k: 'tick' });
EV.push({ t: WT('g9', '6%'), k: 'glock' }, { t: WT('g10', 'काग़ज़') + .5, k: 'stamp' });
for (var q = 0; q < 3; q++) EV.push({ t: S10b + .5 + q * .45 + .3, k: 'flip' });
['लाइक', 'शेयर', 'सब्सक्राइब'].forEach(function (w) { EV.push({ t: WT('g12', w) - .1, k: 'thock' }); });
EV.push({ t: WT('g13', 'कितना') - .1, k: 'boom' });
// ---------- captions: pages of ≤2 lines, current word highlighted ----------
var PAGES = [];
G.forEach(function (g) {
  var w = g.words, cur = [], len = 0;
  for (var i = 0; i < w.length; i++) {
    var L = w[i][0].length + 1;
    if (len + L > 30 && cur.length) { PAGES.push({ g: g, w: cur }); cur = []; len = 0; }
    cur.push(w[i]); len += L;
    if (/[।?!]$/.test(w[i][0]) && i < w.length - 1 && len > 12) { PAGES.push({ g: g, w: cur }); cur = []; len = 0; }
  }
  if (cur.length) PAGES.push({ g: g, w: cur });
});
PAGES.forEach(function (p) { p.a = p.w[0][1] - .05; });
PAGES.forEach(function (p, i) { var nx = PAGES[i + 1]; p.b = Math.min(p.w[p.w.length - 1][2] + .7, nx ? nx.a : 1e9); });
function capAt(t) {
  var p = null; for (var i = 0; i < PAGES.length; i++) if (t >= PAGES[i].a && t < PAGES[i].b) p = PAGES[i];
  if (!p) { cap.innerHTML = ''; return; }
  var chars = p.w.reduce(function (s, x) { return s + x[0].length + 1; }, 0); cap.className = chars > 26 ? 'sm' : '';
  cap.innerHTML = p.w.map(function (x) { var c = t >= x[1] && t < x[2] + .05 ? 'on' : (t < x[1] ? 'pre' : ''); return '<span class="' + c + '">' + x[0] + '</span>'; }).join(' ');
}
// ---------- seek ----------
var XF = .22;
window.__dbg = function () { return { SH: SH.map(function (s) { return [s.ph, s.a, s.end]; }), P: PAGES.slice(0, 3).map(function (p) { return [p.a, p.b, p.w.length]; }) }; };
window.__seek = function (t) {
  if (window.__bgSeek) window.__bgSeek(t);
  weave.style.transform = 'translate(' + (-(t * 6) % 14) + 'px,' + (-(t * 9) % 14) + 'px)';
  var phName = null, fl = 0;
  for (var i = 0; i < SH.length; i++) {
    var s = SH[i], vis = t >= s.a && t < s.end;
    s.el.style.display = vis ? 'block' : 'none';
    if (!vis) continue;
    var lt = t - s.a; s.upd(t, lt, s);
    var fin = i === 0 ? 1 : eo(u(t, s.a + .03, .14)), fout = i === SH.length - 1 ? 1 : 1 - eo(u(t, s.end - .15, .13)); s.el.style.opacity = Math.min(fin, fout); s.el.style.zIndex = i + 1;
    s.el.style.transform = 'scale(' + lerp(1.04, 1, fin) + ')';
    if (t < s.end) phName = s.ph;
    if (i > 0) fl = Math.max(fl, .16 * (1 - u(t, s.a, .18)) * (t >= s.a ? 1 : 0));
  }
  flash.style.opacity = fl;
  var c = phName && CR[phName]; credit.textContent = c ? ('Photo: ' + c.author + ' · ' + c.license + ' · Wikimedia Commons') : '';
  capAt(t);
};
Promise.all(['400 80px Yatra', '700 50px Deva', '600 30px Ui'].map(function (f) { return document.fonts.load(f, 'अ₹1'); })).then(function () {
  var imgs = Array.prototype.slice.call(document.images);
  return Promise.all(imgs.map(function (im) { return im.complete ? 1 : new Promise(function (r) { im.onload = im.onerror = r; }); }));
}).then(function () { window.__seek(0); window.__ready = true; }).catch(function () { window.__ready = true; });
})();
