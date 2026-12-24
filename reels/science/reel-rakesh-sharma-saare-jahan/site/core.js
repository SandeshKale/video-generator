/* April 01 — "Blueprint" core: helpers, cyanotype sheet, figure frame, captions, hard-cut seek. Everything is a pure function of t. */
var T = window.TIMING, DUR = 60, NS = 'http://www.w3.org/2000/svg';
window.__reelDurationSec = DUR; window.__ready = false; window.__miss = [];
var C = { paper: '#E7F0F9', paper2: '#BCD3EC', mid: '#7FA6D6', blue: '#2A58A6', blue2: '#18336B', deep: '#0F2350', ink: '#0D1116', stamp: '#D8352A' };
function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
function u(t, t0, d) { return clamp((t - t0) / d, 0, 1); }
function eo(x) { return 1 - Math.pow(1 - x, 3); }
function eio(x) { return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }
function back(x) { var c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); }
function lerp(a, b, x) { return a + (b - a) * x; }
var Gm = {}; T.groups.forEach(function (g) { Gm[g.id] = g; });
function gs(id) { return Gm[id].start; } function ge(id) { return Gm[id].end; }
function wk(id, sub, n) { var w = Gm[id].words, k = n || 0; for (var i = 0; i < w.length; i++) if (w[i][0].indexOf(sub) >= 0) { if (k === 0) return w[i][1]; k--; } window.__miss.push(id + ':' + sub); return w[0][1]; }
var root = document.getElementById('shots');
function D(cls, css, html, par, ov) { var e = document.createElement('div'); e.className = cls || ''; if (ov) e.setAttribute('data-ov', '1'); e.style.cssText = css || ''; e.innerHTML = html || ''; (par || root).appendChild(e); return e; }
function S(tag, at, par) { var e = document.createElementNS(NS, tag); for (var k in at) e.setAttribute(k, at[k]); if (par) par.appendChild(e); return e; }
function set(e, at) { for (var k in at) e.setAttribute(k, at[k]); return e; }
function op(e, a) { e.style.opacity = a; e.style.visibility = a < .01 ? 'hidden' : 'visible'; }
function pop(e, t, t0, dy, d) { var x = eo(u(t, t0, d || .38)); op(e, x); e.style.transform = 'translateY(' + ((1 - x) * (dy == null ? 22 : dy)) + 'px)'; return x; }
function cells(str, em) { var o = ''; for (var i = 0; i < str.length; i++) { var ch = str.charAt(i), w = /\d/.test(ch) ? em : (ch === ',' || ch === '.' || ch === ':') ? em * .42 : em * .6; o += '<i style="display:inline-block;width:' + w + 'px;text-align:center;font-style:normal">' + ch + '</i>'; } return o; }
function setCells(e, str, em) { if (e.__s !== str) { e.__s = str; e.innerHTML = cells(str, em); } }
// drafting draw-on: path drawn by arc length
function draw(p, t, t0, d, o) { var x = eo(u(t, t0, d || .8)); p.setAttribute('pathLength', 1); p.setAttribute('stroke-dasharray', '1 1.001'); p.setAttribute('stroke-dashoffset', (1 - x).toFixed(4)); p.setAttribute('opacity', x > 0 ? 1 : 0); return x; }
function ln(par, d, w, col, extra) { var a = { d: d, fill: 'none', stroke: col || C.paper, 'stroke-width': w || 3, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }; if (extra) for (var k in extra) a[k] = extra[k]; return S('path', a, par); }
// ---- cyanotype sheet (static, deterministic) ----
(function () {
  var cv = document.getElementById('sheet'), g = cv.getContext('2d'), s = 20261224; function rnd() { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }
  var gr = g.createLinearGradient(0, 0, 1080, 1920); gr.addColorStop(0, '#2A58A6'); gr.addColorStop(.5, '#214A93'); gr.addColorStop(1, '#18336B'); g.fillStyle = gr; g.fillRect(0, 0, 1080, 1920);
  for (var i = 0; i < 260; i++) { var x = rnd() * 1080, y = rnd() * 1920, r = 40 + rnd() * 180; var rg = g.createRadialGradient(x, y, 0, x, y, r); var a = (rnd() - .5) * .07; rg.addColorStop(0, a > 0 ? 'rgba(120,170,230,' + a + ')' : 'rgba(5,20,60,' + (-a) + ')'); rg.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = rg; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
  for (var j = 0; j < 900; j++) { g.strokeStyle = 'rgba(190,215,245,' + (.03 + rnd() * .05) + ')'; g.lineWidth = .6; var x0 = rnd() * 1080, y0 = rnd() * 1920, an = rnd() * 6.28, L = 6 + rnd() * 26; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x0 + Math.cos(an) * L, y0 + Math.sin(an) * L); g.stroke(); }
  g.strokeStyle = 'rgba(190,215,245,.10)'; g.lineWidth = 1; for (var gx = 0; gx <= 1080; gx += 54) { g.beginPath(); g.moveTo(gx, 0); g.lineTo(gx, 1920); g.stroke(); } for (var gy = 0; gy <= 1920; gy += 54) { g.beginPath(); g.moveTo(0, gy); g.lineTo(1080, gy); g.stroke(); }
  g.strokeStyle = 'rgba(190,215,245,.22)'; for (var hx = 0; hx <= 1080; hx += 270) { g.beginPath(); g.moveTo(hx, 0); g.lineTo(hx, 1920); g.stroke(); } for (var hy = 0; hy <= 1920; hy += 270) { g.beginPath(); g.moveTo(0, hy); g.lineTo(1080, hy); g.stroke(); }
  g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(538, 0, 3, 1920); g.fillStyle = 'rgba(0,0,40,.18)'; g.fillRect(541, 0, 3, 1920);   // fold crease
  var vg = g.createRadialGradient(540, 960, 500, 540, 960, 1250); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,10,40,.45)'); g.fillStyle = vg; g.fillRect(0, 0, 1080, 1920);
})();
// ---- shot registry ----
var SH = [];
function shot(a, b, f) { var el = D('shot'); var s = { a: a, b: b, el: el, f: null }; SH.push(s); s.f = f(el, s); return s; }
function shotA(s) { return typeof s.a === 'function' ? s.a() : s.a; } function shotB(s) { return typeof s.b === 'function' ? s.b() : s.b; }
// figure window: frame, centre lines, FIG tag, proxy / source tag, chip. returns {g (svg group clipped to the window), x0,y0,w,h}
var WX = 150, WY = 280, WW = 768, WH = 1000;
function figure(el, n, o) {
  var sv = S('svg', { width: 1080, height: 1920 }, el), id = 'clip' + n; var cp = S('clipPath', { id: id }, sv); S('rect', { x: WX, y: WY, width: WW, height: WH }, cp);
  var bgr = S('rect', { x: WX, y: WY, width: WW, height: WH, fill: 'rgba(8,24,70,.34)' }, sv);
  var g = S('g', { 'clip-path': 'url(#' + id + ')' }, sv);
  var fr = S('g', {}, sv); S('rect', { x: WX, y: WY, width: WW, height: WH, fill: 'none', stroke: C.paper, 'stroke-width': 3 }, fr); S('rect', { x: WX - 9, y: WY - 9, width: WW + 18, height: WH + 18, fill: 'none', stroke: C.paper2, 'stroke-width': 1.2, opacity: .7 }, fr);
  [[WX, WY, 1, 1], [WX + WW, WY, -1, 1], [WX, WY + WH, 1, -1], [WX + WW, WY + WH, -1, -1]].forEach(function (q) { S('path', { d: 'M' + q[0] + ',' + (q[1] + q[3] * 34) + ' V' + q[1] + ' H' + (q[0] + q[2] * 34), fill: 'none', stroke: C.paper, 'stroke-width': 6 }, fr); });
  var cl = S('g', { opacity: .5 }, sv); S('path', { d: 'M' + WX + ',' + (WY + WH / 2) + ' H' + (WX + WW) + ' M' + (WX + WW / 2) + ',' + WY + ' V' + (WY + WH), stroke: C.paper2, 'stroke-width': 1.2, 'stroke-dasharray': '30 8 6 8', fill: 'none' }, cl);
  var fig = D('mn', 'left:' + WX + 'px;top:' + (WY - 64) + 'px;font-size:26px;color:' + C.paper, 'FIG. ' + (n < 10 ? '0' : '') + n + ' / 12 · ' + o.tag, el);
  var px = D('mn', 'left:' + (WX + 14) + 'px;top:' + (WY + WH - 44) + 'px;font-size:21px;color:' + C.paper2 + ';background:rgba(10,30,80,.72);padding:5px 10px', o.proxy || 'ड्राइंग · सांकेतिक · PROXY: असली क्लिप बाक़ी', el);
  return { g: g, sv: sv, fig: fig, px: px, x0: WX, y0: WY, w: WW, h: WH, cx: WX + WW / 2, cy: WY + WH / 2 };
}
function chipAt(el, x, y, txt) { return D('chip', 'left:' + x + 'px;top:' + y + 'px', txt, el); }
// ---- orthographic Earth sphere raster (real NASA imagery) ----
var TEX = {};
function loadTex(name, src) { var im = new Image(); im.src = src; TEX[name] = { im: im, d: null }; return im; }
function texData(name) { var t = TEX[name]; if (!t.d && t.im.complete && t.im.naturalWidth) { var c = document.createElement('canvas'); c.width = t.im.naturalWidth; c.height = t.im.naturalHeight; var x = c.getContext('2d'); x.drawImage(t.im, 0, 0); var id = x.getImageData(0, 0, c.width, c.height); t.d = id.data; t.w = c.width; t.h = c.height; } return t; }
function sphere(cv, name, lon0, lat0, R, shade, gain) {
  var t = texData(name); if (!t.d) return; var W = cv.width, H = cv.height, g = cv.getContext('2d'), out = g.createImageData(W, H), od = out.data, cx = W / 2, cy = H / 2, sl = Math.sin(lat0 * Math.PI / 180), cl = Math.cos(lat0 * Math.PI / 180), d = t.d, tw = t.w, th = t.h, gn = gain || 1;
  for (var y = 0; y < H; y++) for (var x = 0; x < W; x++) {
    var nx = (x - cx) / R, ny = (cy - y) / R, r2 = nx * nx + ny * ny, o = (y * W + x) * 4; if (r2 > 1) { od[o + 3] = 0; continue; }
    var nz = Math.sqrt(1 - r2), y1 = ny * cl + nz * sl, z1 = nz * cl - ny * sl, lat = Math.asin(y1), lon = lon0 * Math.PI / 180 + Math.atan2(nx, z1);
    var fu = ((lon / (2 * Math.PI) + .5) % 1 + 1) % 1 * tw, fv = (.5 - lat / Math.PI) * th, x0 = Math.floor(fu), y0 = Math.floor(fv), ax = fu - x0, ay = fv - y0, x1 = (x0 + 1) % tw, yy1 = Math.min(th - 1, y0 + 1);
    var i00 = (y0 * tw + x0) * 4, i10 = (y0 * tw + x1) * 4, i01 = (yy1 * tw + x0) * 4, i11 = (yy1 * tw + x1) * 4, k = (shade ? (.35 + .65 * Math.pow(nz, .6)) : 1) * gn;
    for (var c = 0; c < 3; c++) od[o + c] = Math.min(255, ((d[i00 + c] * (1 - ax) + d[i10 + c] * ax) * (1 - ay) + (d[i01 + c] * (1 - ax) + d[i11 + c] * ax) * ay) * k);
    od[o + 3] = r2 > .985 ? Math.round(255 * (1 - r2) / .015) : 255;
  }
  g.putImageData(out, 0, 0);
}
function proj(lon, lat, lon0, lat0, R) { var a = lon * Math.PI / 180, b = lat * Math.PI / 180, l0 = lon0 * Math.PI / 180, p0 = lat0 * Math.PI / 180; var cc = Math.sin(p0) * Math.sin(b) + Math.cos(p0) * Math.cos(b) * Math.cos(a - l0); return { x: R * Math.cos(b) * Math.sin(a - l0), y: R * (Math.cos(p0) * Math.sin(b) - Math.sin(p0) * Math.cos(b) * Math.cos(a - l0)), vis: cc > 0 }; }
var INDIA = [[68.2, 23.7], [70, 21], [72.8, 19], [73.5, 15.5], [74.8, 12.5], [76.3, 9.5], [77.5, 8.1], [78.2, 8.9], [80.3, 13.2], [80.2, 15.8], [82.3, 16.7], [85, 19.7], [87, 21.5], [89, 22], [88.5, 25.5], [92, 25.5], [94.5, 27], [97, 28], [95.5, 29.5], [92, 28], [88.8, 27.5], [86, 28], [81, 30], [79, 32.5], [77.5, 35.5], [74.5, 35], [74, 33], [75, 32], [74, 31], [71.5, 28], [70, 26], [69, 24.5]];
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
CH[0].a = Math.min(CH[0].a, 0);
CH.forEach(function (c, i) { var nx = CH[i + 1]; c.b = nx ? Math.min(nx.a, c.w[c.w.length - 1][2] + .9) : DUR; });
window.__chunks = CH;
var capEl = document.getElementById('cap'), lastCap = -2;
function capAt(t) {
  var k = -1; for (var i = 0; i < CH.length; i++) if (t >= CH[i].a - .05 && t < CH[i].b) k = i;
  if (t >= 57) k = -1;
  if (k !== lastCap) { lastCap = k; capEl.innerHTML = k < 0 ? '' : '<div>' + (function () { var gr = []; CH[k].w.forEach(function (w, j) { if (j && POST[stripP(w[0])]) gr[gr.length - 1].push(w); else gr.push([w]); }); return gr.map(function (g) { var h = g.map(function (w) { return '<span>' + w[0] + '</span>'; }).join(''); return g.length > 1 ? '<span class="nw">' + h + '</span>' : h; }).join(' '); })() + '</div>'; }
  if (k >= 0) { var sp = capEl.querySelectorAll('span'); CH[k].w.forEach(function (w, j) { var on = t >= w[1] - .02 && (j === CH[k].w.length - 1 || t < CH[k].w[j + 1][1] - .02); sp[j].className = on ? 'on' : ''; }); }
}
// ---- progress ticks (top right): FIG n of 12 ----
var pg = D('', 'position:absolute;left:640px;top:166px;width:280px;height:14px;z-index:5', '', document.getElementById('stage'), 1), pgT = [];
for (var pi = 0; pi < 12; pi++) pgT.push(D('', 'position:absolute;top:0;width:17px;height:14px;left:' + (pi * 23) + 'px;border:2px solid #E7F0F9', '', pg, 1));
// ---- seek: hard cuts on shot boundaries with a short "sheet slap" bump ----
var stg = document.getElementById('shots');
window.__seek = function (t) {
  var cur = -1; SH.forEach(function (s, i) { var a = shotA(s), b = shotB(s), vis = t >= a && t < b; if (!vis) { s.el.style.display = 'none'; return; } cur = i; s.el.style.display = 'block'; s.f(t); });
  var bump = 0; SH.forEach(function (s, i) { if (i) { var d = t - shotA(s); if (d >= 0 && d < .14) bump = Math.sin(d / .14 * Math.PI) * 6 * (1 - d / .14); } });
  stg.style.transform = 'translate(0,' + bump.toFixed(2) + 'px)';
  pgT.forEach(function (e, i) { e.style.background = i === cur ? '#E7F0F9' : (i < cur ? 'rgba(231,240,249,.35)' : 'transparent'); });
  capAt(t);
};
function bootPage(faces) {
  Promise.all(faces.map(function (f) { return document.fonts.load(f[0], f[1]); })).catch(function () { }).then(function () {
    return Promise.all(Object.keys(TEX).map(function (k) { return TEX[k].im.complete ? 0 : new Promise(function (r) { TEX[k].im.onload = TEX[k].im.onerror = r; setTimeout(r, 8000); }); }));
  }).then(function () { Object.keys(TEX).forEach(texData); window.__seek(0); window.__ready = true; });
}
