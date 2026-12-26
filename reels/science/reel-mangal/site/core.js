/* Observing Log — core: helpers, background, Dome Slit, plates, captions, shutter cut, seek.  Everything is a pure function of t. */
var T = window.TIMING, DUR = 60, NS = 'http://www.w3.org/2000/svg';
window.__reelDurationSec = DUR; window.__ready = false; window.__miss = [];
var C = { ink: '#070B1A', ink2: '#0E1530', ink3: '#172046', line: '#2A3568', rust: '#E4572E', rustd: '#A83A1E', cyan: '#8FE3FF', cyand: '#4FB6DA', amber: '#FFC247', amberd: '#C98F1C', earth: '#4D8DFF', earthd: '#2E62C9', chalk: '#F2EDE3', mist: '#8C95B5' };
function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
function u(t, t0, d) { return clamp((t - t0) / d, 0, 1); }
function eo(x) { return 1 - Math.pow(1 - x, 3); }
function eio(x) { return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }
function back(x) { var c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); }
function lerp(a, b, x) { return a + (b - a) * x; }
function ping(x, L) { var p = x % (2 * L); return p > L ? 2 * L - p : p; }
// ---- timing anchors (group starts, word onsets / ends by substring of the on-screen caption word) ----
var Gm = {}; T.groups.forEach(function (g) { Gm[g.id] = g; });
function gs(id) { return Gm[id].start; } function ge(id) { return Gm[id].end; }
function wk(id, sub, n) { var w = Gm[id].words, k = n || 0; for (var i = 0; i < w.length; i++) if (w[i][0].indexOf(sub) >= 0) { if (k === 0) return w[i][1]; k--; } window.__miss.push(id + ':' + sub); return w[0][1]; }
function we(id, sub, n) { var w = Gm[id].words, k = n || 0; for (var i = 0; i < w.length; i++) if (w[i][0].indexOf(sub) >= 0) { if (k === 0) return w[i][2]; k--; } window.__miss.push(id + ':' + sub); return w[0][2]; }
// ---- DOM helpers ----
var root = document.getElementById('shots');
function D(cls, css, html, par, ov) { var e = document.createElement('div'); e.className = cls || ''; if (ov) e.setAttribute('data-ov', '1'); e.style.cssText = css || ''; e.innerHTML = html || ''; (par || root).appendChild(e); return e; }
function S(tag, at, par) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); if (par) par.appendChild(e); return e; }
function set(e, at) { for (var k in at) e.setAttribute(k, at[k]); return e; }
function op(e, a) { e.style.opacity = a; e.style.visibility = a < .01 ? 'hidden' : 'visible'; }
function pop(e, t, t0, dy, d) { var x = eo(u(t, t0, d || .38)); op(e, x); e.style.transform = 'translateY(' + ((1 - x) * (dy == null ? 26 : dy)) + 'px)'; return x; }
function popS(e, t, t0, rot, d) { var x = u(t, t0, d || .42); op(e, Math.min(1, x * 3)); e.style.transform = 'rotate(' + (rot || 0) + 'deg) scale(' + (.55 + .45 * back(x)) + ')'; return x; }
function inr(n) { n = Math.round(n); var s = String(Math.abs(n)); if (s.length > 3) { var l = s.slice(-3), r = s.slice(0, -3); s = r.replace(/\B(?=(\d{2})+(?!\d))/g, ',') + ',' + l; } return (n < 0 ? '-' : '') + s; }
// fixed-width digit cells so rolling counters never jitter
function cells(str, em) { var o = ''; for (var i = 0; i < str.length; i++) { var ch = str.charAt(i), w = /\d/.test(ch) ? em : (ch === ',' || ch === '.' || ch === ':') ? em * .42 : em * .6; o += '<i style="display:inline-block;width:' + w + 'em;text-align:center;font-style:inherit">' + ch + '</i>'; } return o; }
function setCells(e, str, em) { if (e.__s !== str) { e.__s = str; e.innerHTML = cells(str, em); } }
// ---- icons (tabler-style outline paths, 24 grid) ----
var IC = {
  like: 'M7 11v8a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-7a1 1 0 0 1 1-1h3a4 4 0 0 0 4-4v-1a2 2 0 0 1 4 0v5h3a2 2 0 0 1 2 2l-1 5a2 3 0 0 1-2 2h-7a3 3 0 0 1-3-3',
  share: 'M6 12a2 2 0 1 0 0 .01 M18 6a2 2 0 1 0 0 .01 M18 18a2 2 0 1 0 0 .01 M8 11l8-4 M8 13l8 4',
  bell: 'M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2-3v-3a7 7 0 0 1 4-6 M9 17v1a3 3 0 0 0 6 0v-1',
  chat: 'M8 9h8 M8 13h6 M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1-3 3h-5l-5 3v-3H6a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3z',
  send: 'M10 14L21 3 M21 3l-6.5 18a.55.55 0 0 1-1 0L10 14l-7-3.5a.55.55 0 0 1 0-1L21 3',
  star: 'M12 17.75l-6.172 3.245 1.179-6.873-4.993-4.867 6.9-1.002L12 2l3.086 6.253 6.9 1.002-4.993 4.867 1.18 6.873z',
  watch: 'M12 13m-8 0a8 8 0 1 0 16 0a8 8 0 1 0 -16 0 M12 9v4l2 2 M10 2h4 M12 5v-3',
  bike: 'M5 18m-3 0a3 3 0 1 0 6 0a3 3 0 1 0 -6 0 M19 18m-3 0a3 3 0 1 0 6 0a3 3 0 1 0 -6 0 M12 19v-4l-3-3l5-4l2 3h2 M17 5m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0'
};
function ico(n, sz, col, sw) { return '<svg viewBox="0 0 24 24" style="position:static;width:' + (sz || 40) + 'px;height:' + (sz || 40) + 'px;color:' + (col || 'currentColor') + ';fill:none;stroke:currentColor;stroke-width:' + (sw || 2) + ';stroke-linecap:round;stroke-linejoin:round;overflow:visible"><path d="' + IC[n] + '"/></svg>'; }
// ---- background: static stars + slow star-trail arcs around a pole (rotation = f(t)) ----
var bgS = document.getElementById('bg'), trailG, sparks = [], POLE = { x: 925, y: 150 };
(function () {
  var seed = 7; function rnd() { seed = (seed * 1664525 + 1013904223) % 4294967296; return seed / 4294967296; }
  trailG = S('g', {}, bgS);
  var R = [210, 330, 470, 610, 760, 920, 1090, 1270, 1460, 1660, 1880];
  R.forEach(function (r, i) { var da = [], tot = 2 * Math.PI * r, k = 3 + (i % 3); for (var q = 0; q < k; q++) { da.push(Math.round(tot * (.05 + rnd() * .1))); da.push(Math.round(tot * (.06 + rnd() * .12))); } S('circle', { cx: POLE.x, cy: POLE.y, r: r, fill: 'none', stroke: i % 3 === 0 ? '#131C42' : '#0F1736', 'stroke-width': i % 2 ? 2 : 3.5, 'stroke-dasharray': da.join(' ') }, trailG); });
  for (var i = 0; i < 190; i++) { var x = rnd() * 1080, y = rnd() * 1920, r = rnd() < .08 ? 2.4 : rnd() < .4 ? 1.6 : 1.1, c = rnd() < .5 ? '#4B557E' : rnd() < .6 ? '#8C95B5' : '#F2EDE3'; if (r < 1.5 && c === '#F2EDE3') c = '#8C95B5'; S('circle', { cx: x.toFixed(1), cy: y.toFixed(1), r: r, fill: c }, bgS); }
  for (var j = 0; j < 7; j++) { var sx = 80 + rnd() * 920, sy = 120 + rnd() * 1700, g = S('path', { d: 'M0 -9 Q0 0 9 0 Q0 0 0 9 Q0 0 -9 0 Q0 0 0 -9z', fill: j % 3 === 0 ? C.cyan : C.chalk }, bgS); sparks.push({ g: g, x: sx, y: sy, ph: rnd() * 6.28, f: .16 + rnd() * .12 }); }
})();
function bgAt(t) { set(trailG, { transform: 'rotate(' + (t * .55).toFixed(3) + ' ' + POLE.x + ' ' + POLE.y + ')' }); sparks.forEach(function (s) { var k = 1 + .16 * Math.sin(t * s.f * 6.28 + s.ph); set(s.g, { transform: 'translate(' + s.x + ',' + s.y + ') scale(' + (k * (.9 + .25 * Math.sin(t * s.f * 2 + s.ph))).toFixed(3) + ')' }); }); }
// ---- video windows (seeked per frame, pure function of t) ----
var VIDS = [], pend = [];
function vid(par, n, css) { var win = D('vw', css, '<video muted playsinline preload="auto" src="clips/shot' + n + '.webm"></video>', par, 1); var v = win.firstChild; VIDS.push(v); return { win: win, v: v, last: -1 }; }
function vseek(o, x) {
  var v = o.v; x = clamp(x, 0, 5.95);
  if (Math.abs(x - o.last) < 1e-4) return; o.last = x;
  pend.push(new Promise(function (res) { var done = false; function f() { if (done) return; done = true; v.removeEventListener('seeked', f); res(); } v.addEventListener('seeked', f); v.currentTime = x; setTimeout(f, 1500); }));
}
var __grain = null;
function grainURL() { if (__grain) return __grain; var c = document.createElement('canvas'); c.width = c.height = 160; var x = c.getContext('2d'), im = x.createImageData(160, 160), seed = 1234567; for (var i = 0; i < 160 * 160; i++) { seed = (seed * 1664525 + 1013904223) >>> 0; var a = (seed >>> 24), b = (seed >>> 16) & 255, n = (a + b) / 2; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = n; im.data[i * 4 + 3] = 255; } x.putImageData(im, 0, 0); __grain = c.toDataURL('image/png'); return __grain; }
// ---- the Dome Slit: arch-top footage window, chalk hairline, declination ruler, reticle ticks ----
// o: {x,y,w,h,n,ry,ox,oy,tag,tag2}   upd(t, clipTime, y0, scale)  (y0 = clip row at slit top, scale about (ox,oy) in clip px)
function slit(par, o) {
  var w = o.w || 768, h = o.h, ry = o.ry || 120, g = 0, c = D('slit', 'left:' + (o.x == null ? 150 : o.x) + 'px;top:' + o.y + 'px;width:' + w + 'px;height:' + h + 'px', '', par, 1);
  var win = D('sl-win', 'width:' + w + 'px;height:' + h + 'px;border-radius:' + (w / 2) + 'px ' + (w / 2) + 'px 0 0 / ' + ry + 'px ' + ry + 'px 0 0', '', c, 1);
  // video lives in a window-sized wrapper that carries the unifying unsharp (+ per-clip grade); tint and grain sit above it
  var vw = D('', 'position:absolute;left:0;top:0;width:' + w + 'px;height:' + h + 'px;overflow:hidden;filter:url(#' + (o.sharp || 'kSharp') + ')' + (o.fl ? ' ' + o.fl : ''), '', win, 1);
  var v = document.createElement('video'); v.muted = true; v.setAttribute('playsinline', ''); v.preload = 'auto'; v.src = 'clips/shot' + o.n + '.webm'; v.style.cssText = 'position:absolute;left:0;top:0;width:768px;height:1366px;transform-origin:' + (o.ox || 384) + 'px ' + (o.oy || 683) + 'px'; vw.appendChild(v); VIDS.push(v);
  if (o.tint) D('', 'position:absolute;left:0;top:0;width:' + w + 'px;height:' + h + 'px;background:' + o.tint + ';mix-blend-mode:multiply;opacity:' + (o.ta == null ? .5 : o.ta), '', win, 1);
  // sky windows: mild blur + dimming of the star field (gradient-masked: the dot hole and, optionally, the horizon/people stay untouched) + a faint cool moon-haze veil
  var sky = null;
  if (o.sky) {
    var sf = o.sky.fade, lin = sf ? 'linear-gradient(180deg,#000 ' + sf[0] + '%,transparent ' + sf[1] + '%)' : 'linear-gradient(#000,#000)', rad = 'radial-gradient(circle at var(--dx) var(--dy),transparent ' + (o.sky.r0 || 26) + 'px,#000 ' + (o.sky.r1 || 66) + 'px)', bf = 'blur(' + (o.sky.blur || .8) + 'px) brightness(' + (o.sky.br || .7) + ') contrast(' + (o.sky.ct || 1) + ')';
    var skd = D('', 'position:absolute;left:0;top:0;width:' + w + 'px;height:' + h + 'px;--dx:-999px;--dy:-999px;backdrop-filter:' + bf + ';-webkit-backdrop-filter:' + bf + ';-webkit-mask-image:' + lin + ',' + rad + ';mask-image:' + lin + ',' + rad + ';-webkit-mask-composite:source-in;mask-composite:intersect;pointer-events:none', '', win, 1);
    D('', 'position:absolute;left:0;top:0;width:' + w + 'px;height:' + h + 'px;pointer-events:none;background:radial-gradient(ellipse 120% 90% at 12% 0%,rgba(150,190,255,' + (o.sky.veil == null ? .07 : o.sky.veil) + '),rgba(150,190,255,' + ((o.sky.veil == null ? .07 : o.sky.veil) * .35).toFixed(3) + ') 55%,rgba(150,190,255,0) 100%)', '', win, 1);
    sky = { set: function (x, y) { skd.style.setProperty('--dx', x.toFixed(1) + 'px'); skd.style.setProperty('--dy', y.toFixed(1) + 'px'); } };
  }
  // patch: hides the footage's own (growing) dot. Feathered radial fill of the local sky colour, sits above the dim layers and below the grain so star grain continues over it
  var patch = null;
  if (o.patch) {
    var pc = o.patch.c || '9,20,36', mk = 'radial-gradient(circle at var(--px) var(--py),#000 0,rgba(0,0,0,.97) calc(var(--pr)*.55),rgba(0,0,0,.55) calc(var(--pr)*.8),transparent var(--pr))';
    var pd = D('', 'position:absolute;left:0;top:0;width:' + w + 'px;height:' + h + 'px;--px:-999px;--py:-999px;--pr:60px;pointer-events:none;overflow:hidden;background:rgb(' + pc + ');-webkit-mask-image:' + mk + ';mask-image:' + mk, '', win, 1);
    var pg = D('', 'position:absolute;left:-60px;top:-60px;width:' + (w + 120) + 'px;height:' + (h + 120) + 'px;background-image:url(' + grainURL() + ');background-size:160px 160px;mix-blend-mode:overlay;opacity:' + (o.patch.g == null ? .3 : o.patch.g), '', pd, 1);
    var spk = [[-30, -20, 1.3, .5], [24, -34, 1, .4], [34, 18, 1.2, .45], [-16, 32, 1, .35], [-38, 10, 1.1, .4], [8, -42, 1, .3]].map(function (q) { return D('', 'position:absolute;width:' + q[2] + 'px;height:' + q[2] + 'px;border-radius:50%;background:rgba(190,210,255,' + q[3] + ');pointer-events:none', '', pd, 1); });
    patch = { set: function (x, y, r, gx, gy) { pd.style.setProperty('--px', x.toFixed(1) + 'px'); pd.style.setProperty('--py', y.toFixed(1) + 'px'); pd.style.setProperty('--pr', r.toFixed(1) + 'px'); pg.style.transform = 'translate(' + (gx || 0) + 'px,' + (gy || 0) + 'px)'; var k = r / 70; spk.forEach(function (e, n) { var q = [[-30, -20], [24, -34], [34, 18], [-16, 32], [-38, 10], [8, -42]][n]; e.style.left = (x + q[0] * k).toFixed(1) + 'px'; e.style.top = (y + q[1] * k).toFixed(1) + 'px'; }); } };
  }
  if (o.vig) D('', 'position:absolute;left:0;top:0;width:' + w + 'px;height:' + h + 'px;pointer-events:none;background:radial-gradient(ellipse 75% 70% at 50% 46%,rgba(0,0,0,0) 55%,rgba(0,0,0,' + o.vig + ') 100%)', '', win, 1);
  var gr = D('', 'position:absolute;left:-60px;top:-60px;width:' + (w + 120) + 'px;height:' + (h + 120) + 'px;background-image:url(' + grainURL() + ');background-size:160px 160px;mix-blend-mode:overlay;opacity:' + (o.grain || .10) + ';pointer-events:none', '', win, 1);
  var vo = { v: v, last: -1 };
  var rs = S('svg', { width: 60, height: h + 130, style: 'position:absolute;left:0;top:0;overflow:visible' }, win), rg = S('g', {}, rs);
  for (var i = 0; i < Math.ceil((h + 130) / 12) + 1; i++) { var L = i % 5 === 0 ? 30 : 14; S('line', { x1: 0, y1: i * 12, x2: L, y2: i * 12, stroke: C.chalk, 'stroke-width': i % 5 === 0 ? 3 : 2 }, rg); }
  var rt = S('svg', { width: w, height: h, style: 'position:absolute;left:0;top:0' }, win);
  [[w / 2, 0, w / 2, 24], [w / 2, h - 26, w / 2, h], [w - 26, h / 2, w, h / 2], [w - 44, h - 2, w - 44, h - 16], [44, h - 2, 44, h - 16]].forEach(function (l) { S('line', { x1: l[0], y1: l[1], x2: l[2], y2: l[3], stroke: C.chalk, 'stroke-width': 3 }, rt); });
  var fr = S('svg', { width: w, height: h, style: 'position:absolute;left:0;top:0;overflow:visible' }, c);
  S('path', { d: 'M' + (-g) + ',' + (h + g) + ' V' + ry + ' A' + (w / 2 + g) + ',' + (ry + g) + ' 0 0 1 ' + (w + g) + ',' + ry + ' V' + (h + g) + ' Z', fill: 'none', stroke: C.chalk, 'stroke-width': 2 }, fr);
  var tg = D('tag', 'right:14px;bottom:14px', o.tag || 'AI वीडियो', c, 1);
  var tg2 = o.tag2 ? D('tag', 'left:14px;bottom:14px;color:' + C.amber, o.tag2, c, 1) : null;
  var ov = S('svg', { width: w, height: h, style: 'position:absolute;left:0;top:0;overflow:visible' }, c);
  var oc = o.ox || 384, oo = o.oy || 683;
  return {
    el: c, win: win, v: vo, sky: sky, patch: patch, ov: ov, w: w, h: h, tag: tg, tag2: tg2,
    open: function (k) { var q = (1 - clamp(k, 0, 1)) * 50; c.style.clipPath = k >= 1 ? 'none' : 'inset(' + q + '% -20px ' + q + '% -20px)'; c.style.visibility = k <= 0 ? 'hidden' : 'visible'; },
    upd: function (t, ct, y0, sc) { vseek(vo, ct); var gf = Math.floor(t * 30 + .001), gx = (gf * 53 + (gf % 7) * 19) % 160, gy = (gf * 37 + (gf % 5) * 23) % 160; gr.style.transform = 'translate(' + gx + 'px,' + gy + 'px)'; if (patch) patch.gx = gx, patch.gy = gy; v.style.transform = 'translate(0px,' + (-y0).toFixed(2) + 'px) scale(' + sc.toFixed(4) + ')'; set(rg, { transform: 'translate(0,' + (-(((y0 * .85) % 60) + 60)).toFixed(1) + ')' }); }
  };
}
// ---- log plate: 45-degree notch top-left, mono tag ----
function plate(par, x, y, w, h, tag, o) {
  o = o || {}; var N = o.n || 26, p = D('plate', 'left:' + x + 'px;top:' + y + 'px;width:' + w + 'px;height:' + h + 'px', '', par);
  var sv = S('svg', { width: w, height: h, style: 'position:absolute;left:0;top:0;overflow:visible' }, p);
  S('polygon', { points: [N, 0, w, 0, w, h, 0, h, 0, N].join(' '), fill: o.fill || C.ink2, stroke: o.stroke || C.line, 'stroke-width': 2 }, sv);
  if (tag) D('ptag', 'left:' + (N + 12) + 'px;top:8px;color:' + (o.tc || C.mist), tag, p);
  return p;
}
function eyebrow(par, txt) { return D('eb', '', '<b></b>' + txt, par); }
function head(par, top, html, sz, col, left) { return D('hd', 'left:' + (left == null ? 150 : left) + 'px;top:' + top + 'px;font-size:' + (sz || 100) + 'px;color:' + (col || C.chalk), html, par); }
// lock ring: wanders (dashed, searching), then springs onto the target at tLock; returns {set(t,cx,cy)}
function lockRing(par, tLock, R0, Rl, still) {
  var g = S('g', {}, par), a = S('circle', { r: 20, fill: 'none', stroke: C.rust, 'stroke-width': 4 }, g), b = S('circle', { r: 30, fill: 'none', stroke: C.rust, 'stroke-width': 3, 'stroke-dasharray': '10 9' }, g), ticks = [];
  for (var i = 0; i < 4; i++) ticks.push(S('line', { stroke: C.rust, 'stroke-width': 4, 'stroke-linecap': 'round' }, g));
  return {
    g: g, set: function (t, cx, cy, tIn) {
      var s = u(t, tLock, .5), k = t < tLock ? 0 : back(s), vis = tIn == null ? 1 : u(t, tIn, .3);
      var wob = (t < tLock && !still) ? 1 : 0, ex = wob * (Math.sin(t * 2.3) * 46 + Math.sin(t * 5.1) * 14), ey = wob * (Math.cos(t * 1.9) * 40 + Math.sin(t * 4.3) * 12);
      var r = t < tLock ? (still && t < 1.5 ? lerp(R0 * 2.1, R0, eo(clamp(t / 1.5, 0, 1))) : R0 * (still ? .92 + .08 * Math.sin(t * 4.2) : .86 + .14 * Math.sin(t * 3.2))) : lerp(R0, Rl, clamp(k, 0, 1.4)), x = cx + ex, y = cy + ey;
      set(g, { transform: 'translate(' + x.toFixed(1) + ',' + y.toFixed(1) + ')', opacity: vis });
      set(a, { r: r.toFixed(1), 'stroke-opacity': t < tLock ? (still ? .7 : 0) : 1 }); set(b, { r: (r + 20 + (t < tLock ? 0 : 0)).toFixed(1), transform: 'rotate(' + (t * (t < tLock ? 40 : -26)).toFixed(1) + ')', 'stroke-opacity': t < tLock ? (still ? .9 : .55) : 1 });
      for (var i = 0; i < 4; i++) { var an = i * Math.PI / 2 + (t < tLock ? t * .8 : 0), r1 = r + 6, r2 = r + (t < tLock ? 16 : 30 * (1 - .4 * clamp(1 - s * 2, 0, 1))); set(ticks[i], { x1: (Math.cos(an) * r1).toFixed(1), y1: (Math.sin(an) * r1).toFixed(1), x2: (Math.cos(an) * r2).toFixed(1), y2: (Math.sin(an) * r2).toFixed(1) }); }
    }
  };
}
// ---- scene registry: shot(a,b,build) -> build(el,s) returns f(t) ----
var SH = [];
function shot(a, b, f) { var el = D('shot'); var s = { a: a, b: b, el: el, f: null }; SH.push(s); s.f = f(el, s); return s; }
function shotA(s) { return typeof s.a === 'function' ? s.a() : s.a; } function shotB(s) { return typeof s.b === 'function' ? s.b() : s.b; }
window.__cuts = function () { return SH.map(shotA); };
// ---- captions: plain text, 40 px, <= 2 lines, spoken word tinted ----
var CH = [], POST = { 'में': 1, 'की': 1, 'का': 1, 'के': 1, 'से': 1, 'को': 1, 'पर': 1, 'है': 1, 'हैं': 1, 'भी': 1, 'ही': 1, 'वाला': 1, 'वाली': 1, 'को?': 1, 'है।': 1, 'था।': 1, 'से:': 1, 'ओर।': 1 };
var FW = { 'के': 1, 'की': 1, 'का': 1, 'में': 1, 'को': 1, 'से': 1, 'पर': 1, 'ये': 1, 'है': 1, 'भी': 1, 'और': 1, 'तो': 1, 'जो': 1, 'या': 1 };
function stripP(x) { return x.replace(/[,।?!:\s]/g, ''); }
T.groups.forEach(function (g) {
  var cur = [], len = 0, ws = g.words;
  ws.forEach(function (w, i) {
    cur.push(w); len += w[0].length + 1;
    var pun = /[,।?!:]$/.test(w[0]) && len > 16, last = i === ws.length - 1, nxt = ws[i + 1] ? stripP(ws[i + 1][0]) : '', brk = pun || (len > 36 && !POST[nxt]) || len > 50 || last;
    if (brk) { var carry = []; if (!pun && !last) while (cur.length > 2 && FW[stripP(cur[cur.length - 1][0])]) carry.unshift(cur.pop()); CH.push({ w: cur, a: cur[0][1], g: g.id, len: cur.reduce(function (q, x) { return q + x[0].length + 1; }, 0) }); cur = carry; len = carry.reduce(function (q, x) { return q + x[0].length + 1; }, 0); }
  });
  var gcs = CH.filter(function (q) { return q.g === g.id; }); if (gcs.length > 1) { var ll = gcs[gcs.length - 1], pp = gcs[gcs.length - 2]; if (ll.w.length <= 2 && pp.len + ll.len <= 52) { pp.w = pp.w.concat(ll.w); pp.len += ll.len; CH.splice(CH.indexOf(ll), 1); } }
});
CH[0].a = Math.min(CH[0].a, 0);   // caption is on screen at t = 0
CH.forEach(function (c, i) { var nx = CH[i + 1]; c.b = nx ? Math.min(nx.a, c.w[c.w.length - 1][2] + .9) : DUR; });
window.__chunks = CH;
var capEl = document.getElementById('cap'), lastCap = -2;
function capAt(t) {
  var k = -1; for (var i = 0; i < CH.length; i++) if (t >= CH[i].a - .05 && t < CH[i].b) k = i;
  if (k !== lastCap) { lastCap = k; capEl.innerHTML = k < 0 ? '' : '<div>' + (function () { var gr = []; CH[k].w.forEach(function (w, j) { if (j && POST[stripP(w[0])]) gr[gr.length - 1].push(w); else gr.push([w]); }); return gr.map(function (g) { var h = g.map(function (w) { return '<span>' + w[0] + '</span>'; }).join(''); return g.length > 1 ? '<em class="nw">' + h + '</em>' : h; }).join(''); })() + '</div>'; }
  if (k >= 0) { var sp = capEl.querySelectorAll('span'); CH[k].w.forEach(function (w, j) { var on = t >= w[1] - .02 && (j === CH[k].w.length - 1 || t < CH[k].w[j + 1][1] - .02); sp[j].className = on ? 'on' : ''; }); }
}
// ---- progress ticks (top right): which log entry we are on ----
var pg = document.getElementById('prog'), pgT = [];
for (var pi = 0; pi < 10; pi++) pgT.push(D('', 'left:' + (pi * 22) + 'px', '', pg, 1));
// ---- seek ----
var shL = document.getElementById('shL'), shR = document.getElementById('shR'), TR = .38;
window.__seek = function (t) {
  pend = []; bgAt(t); var cur = -1;
  SH.forEach(function (s, i) { var a = shotA(s), b = shotB(s), vis = t >= a && t < b; if (!vis) { s.el.style.display = 'none'; return; } cur = i; s.el.style.display = 'block'; s.f(t); });
  var k = 0; SH.forEach(function (s, i) { if (i) { var d = Math.abs(t - shotA(s)); if (d < TR / 2) k = Math.max(k, 1 - d / (TR / 2)); } });
  k = eio(k); shL.style.width = shR.style.width = (k * 543) + 'px'; shL.style.display = shR.style.display = k > 0 ? 'block' : 'none';
  pgT.forEach(function (e, i) { e.className = i < Math.min(cur + 1, 10) ? (i === cur ? 'cur' : 'done') : ''; });
  capAt(t);
  return Promise.all(pend);
};
function bootPage(faces) {
  Promise.all(faces.map(function (f) { return document.fonts.load(f[0], f[1]); })).catch(function () { }).then(function () {
    return Promise.all(VIDS.map(function (v) { return v.readyState >= 2 ? 0 : new Promise(function (r) { v.addEventListener('loadeddata', r); v.addEventListener('error', r); setTimeout(r, 8000); }); }));
  }).then(function () { return Promise.all(Array.prototype.map.call(document.images, function (im) { return im.complete ? 0 : new Promise(function (r) { im.onload = im.onerror = r; }); })); }).then(function () { return window.__seek(0); }).then(function () { window.__ready = true; });
}
