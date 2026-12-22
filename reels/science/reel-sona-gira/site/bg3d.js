// Gold world: one three.js scene, authored camera move per voice group, every frame a pure function of t.
(function () {
'use strict';
var TH = window.THREE, T = window.TIMING, DUR = T.dur;
var W = 1080, H = 1920;
var cv = document.createElement('canvas'); cv.id = 'bg3d'; cv.width = W; cv.height = H;
cv.style.cssText = 'position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:0';
document.getElementById('stage').insertBefore(cv, document.getElementById('weave'));
var R = new TH.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: true });
R.setPixelRatio(1); R.setSize(W, H, false); R.toneMapping = TH.ACESFilmicToneMapping; R.toneMappingExposure = .78; R.outputColorSpace = TH.SRGBColorSpace;
var S = new TH.Scene(); S.background = new TH.Color(0x1b0508); S.fog = new TH.FogExp2(0x1b0508, .028);
var cam = new TH.PerspectiveCamera(46, W / H, .1, 200);
function hash(n) { var h = (n * 2654435761) >>> 0; h ^= h >>> 15; h = Math.imul(h, 2246822519) >>> 0; h ^= h >>> 13; return (h & 0xffff) / 65535; }
function lerp(a, b, x) { return a + (b - a) * x; }
function eio(x) { return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }
function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
// ---- studio environment (warm softboxes) baked to PMREM ----
(function () {
  var es = new TH.Scene(); es.background = new TH.Color(0x0b0304);
  function box(w, h, x, y, z, rx, ry, c, k) { var m = new TH.Mesh(new TH.PlaneGeometry(w, h), new TH.MeshBasicMaterial({ color: new TH.Color(c).multiplyScalar(k), side: TH.DoubleSide })); m.position.set(x, y, z); m.rotation.set(rx, ry, 0); es.add(m); }
  box(14, 6, 0, 9, 4, Math.PI / 2, 0, 0xffe2a8, 4.5);
  box(5, 12, -9, 3, 0, 0, Math.PI / 2, 0xffc66a, 3.5);
  box(5, 12, 9, 3, -2, 0, Math.PI / 2, 0xfff1d6, 2.5);
  box(10, 3, 0, 1, -10, 0, 0, 0xff9a4a, 2.5);
  box(8, 4, 0, 2, 11, 0, 0, 0xffd9a0, 1.5);
  var pm = new TH.PMREMGenerator(R); S.environment = pm.fromScene(es, .03).texture;
})();
S.add(new TH.AmbientLight(0xffe6c0, .25));
var key = new TH.DirectionalLight(0xffe0a8, 1.2); key.position.set(6, 12, 8); S.add(key);
var rim = new TH.DirectionalLight(0xff8a50, .9); rim.position.set(-8, 5, -9); S.add(rim);
var gold = new TH.MeshStandardMaterial({ color: 0xd8921a, metalness: 1, roughness: .3 });
var gold2 = new TH.MeshStandardMaterial({ color: 0xc88414, metalness: 1, roughness: .4 });
var floorM = new TH.MeshStandardMaterial({ color: 0x1d0709, metalness: .6, roughness: .3 });
var SETS = [], OFFS = 80;
function newSet(i) { var g = new TH.Group(); g.position.set(i * OFFS, 0, 0); S.add(g); var fl = new TH.Mesh(new TH.CircleGeometry(60, 48), floorM); fl.rotation.x = -Math.PI / 2; g.add(fl); SETS[i] = g; return g; }
// bar: square frustum, long axis x
var barGeo = new TH.CylinderGeometry(.5, .72, .5, 4, 1); barGeo.rotateY(Math.PI / 4); barGeo.scale(2.3, 1, 1.15);
// ---- set 0: bar stack ----
var s0 = newSet(0), bars0 = [];
(function () {
  var rows = 5, k = 0;
  for (var l = 0; l < 6; l++) for (var r = 0; r < rows; r++) { var n = 7 - l; for (var i = 0; i < n; i++) {
    var m = new TH.Mesh(barGeo, (k % 5 === 0) ? gold2 : gold); m.position.set((i - (n - 1) / 2) * 1.95 + (hash(k) - .5) * .12, .25 + l * .5, (r - 2) * 1.0); m.rotation.y = (hash(k + 9) - .5) * .06; s0.add(m); bars0.push(m); k++; } }
})();
// ---- set 1: bangles ----
var s1 = newSet(1), bang = [];
(function () {
  for (var i = 0; i < 9; i++) {
    var R0 = 1.3 + (i % 3) * .22, g = new TH.Group();
    var tor = new TH.Mesh(new TH.TorusGeometry(R0, .13, 24, 96), i % 2 ? gold : gold2); g.add(tor);
    var nb = 36; for (var j = 0; j < nb; j++) { var a = j / nb * Math.PI * 2, b = new TH.Mesh(new TH.SphereGeometry(.07, 12, 8), gold); b.position.set(Math.cos(a) * R0, Math.sin(a) * R0, .13); g.add(b); }
    g.position.set((i % 3 - 1) * 3.2, 1.6 + Math.floor(i / 3) * .45, (Math.floor(i / 3) - 1) * 1.8); g.rotation.x = -Math.PI / 2 + (hash(i) - .5) * .3; s1.add(g); bang.push(g);
  }
})();
// ---- set 2: coins ----
var s2 = newSet(2), coins = [];
(function () {
  var cg = new TH.CylinderGeometry(.55, .55, .09, 48), rg = new TH.TorusGeometry(.5, .03, 8, 48);
  for (var i = 0; i < 64; i++) { var g = new TH.Group(); g.add(new TH.Mesh(cg, i % 3 ? gold : gold2)); var rr = new TH.Mesh(rg, gold); rr.rotation.x = Math.PI / 2; rr.position.y = .05; g.add(rr); s2.add(g); coins.push({ g: g, x: (hash(i * 3) - .5) * 9, z: (hash(i * 3 + 1) - .5) * 7 - 1, ph: hash(i * 3 + 2) }); }
  for (var k = 0; k < 14; k++) { var m = new TH.Mesh(cg, gold); m.position.set(-4 + (k % 7) * .08, .05 + Math.floor(k / 1) * .1, -1); s2.add(m); }   // a stack
})();
// ---- set 3: balance ----
var s3 = newSet(3), bal = {};
(function () {
  var base = new TH.Mesh(new TH.CylinderGeometry(.5, .8, .3, 32), gold2); base.position.y = .15; s3.add(base);
  var post = new TH.Mesh(new TH.CylinderGeometry(.09, .09, 3.6, 16), gold2); post.position.y = 2; s3.add(post);
  var beam = new TH.Group(); beam.position.y = 3.8; s3.add(beam); beam.add(new TH.Mesh(new TH.BoxGeometry(6, .12, .22), gold));
  function pan(x) { var g = new TH.Group(); g.position.set(x, -1.5, 0); beam.add(g); var d = new TH.Mesh(new TH.CylinderGeometry(1.0, .8, .12, 40), gold2); d.position.y = -.1; g.add(d); [0, 1, 2].forEach(function (k) { var a = k / 3 * Math.PI * 2, c = new TH.Mesh(new TH.CylinderGeometry(.02, .02, 1.5, 6), gold2); c.position.set(Math.cos(a) * .55, .65, Math.sin(a) * .55); g.add(c); }); return g; }
  bal.beam = beam; bal.pl = pan(-2.7); bal.pr = pan(2.7);
  var b1 = new TH.Mesh(barGeo, gold); b1.scale.setScalar(.7); b1.position.set(0, .25, 0); bal.pl.add(b1);
  for (var k = 0; k < 5; k++) { var c = new TH.Mesh(new TH.CylinderGeometry(.4, .4, .08, 32), gold); c.position.set((k % 3 - 1) * .5, .02 + Math.floor(k / 3) * .09, 0); bal.pr.add(c); }
})();
// ---- dust ----
var N = 500, dpos = new Float32Array(N * 3), dg = new TH.BufferGeometry(); dg.setAttribute('position', new TH.BufferAttribute(dpos, 3));
var dust = new TH.Points(dg, new TH.PointsMaterial({ color: 0xffd98a, size: .07, transparent: true, opacity: .75, blending: TH.AdditiveBlending, depthWrite: false, sizeAttenuation: true })); S.add(dust);
// ---- authored camera per voice group: [set, p0, p1, target0, target1, fov0, fov1] (set-local) ----
var Gs = T.groups, CAMS = {
  g1:  [0, [-6, 1.4, 7],   [2.5, 1.9, 5.2],  [0, 1.2, 0],  [0, 1.5, 0],  44, 38],
  g2:  [0, [7, 3.2, 8.5],  [-2, 2.0, 6.5],   [0, 1.6, 0],  [-1, 1.2, 0], 46, 40],
  g3:  [1, [-7, 3.5, 6],   [-1.5, 2.4, 4.5], [0, 1.7, 0],  [0, 1.8, 0],  46, 40],
  g4:  [0, [0, 1.2, 3.6],  [-3.2, 1.6, 3.4], [0, 1.0, 0],  [-1.5, 1.2, 0], 38, 34],
  g5:  [2, [6, 3.0, 7],    [-2, 1.4, 5],     [-1, .4, -1], [0, .3, 0],  46, 38],
  g6:  [1, [3, 2.0, 5.5],  [-2.5, 4.4, 5],   [0, 1.7, 0],  [0, 1.9, 0],  42, 40],
  g7:  [3, [-6, 3.5, 7],   [5, 3.4, 8],      [0, 2.6, 0],  [0, 2.9, 0],  44, 44],
  g8:  [2, [-5, 1.5, 6],   [3.5, 2.6, 5.2],  [0, .5, -1],  [0, .4, -1],  44, 38],
  g9:  [0, [-5, 5.5, 7.5], [3, 6.5, 6],      [0, 2.0, 0],  [0, 2.3, 0],  46, 42],
  g10: [1, [-5, 1.5, 4.8], [2.8, 3.2, 5.2],  [0, 1.6, 0],  [0, 1.9, 0],  42, 40],
  g11: [1, [4, 3.8, 6],    [-3, 2.2, 5.5],   [0, 1.7, 0],  [0, 1.6, 0],  44, 40],
  g12: [2, [0, 6, 6.5],    [0, 3.6, 5.2],    [0, 1, -1],   [0, .6, -1],  46, 40],
  g13: [0, [6, 2.2, 8],    [-2.5, 1.6, 6],   [0, 1.4, 0],  [0, 1.4, 0],  44, 38]
};
var segs = Gs.map(function (g, i) { return { id: g.id, a: i === 0 ? 0 : g.start, b: i + 1 < Gs.length ? Gs[i + 1].start : DUR }; });
function V(a, b, x) { return [lerp(a[0], b[0], x), lerp(a[1], b[1], x), lerp(a[2], b[2], x)]; }
var lastSet = -1;
window.__bgSeek = function (t) {
  var sg = segs[segs.length - 1]; for (var i = 0; i < segs.length; i++) if (t < segs[i].b) { sg = segs[i]; break; }
  var c = CAMS[sg.id] || CAMS.g1, x = eio(clamp((t - sg.a) / Math.max(.01, sg.b - sg.a), 0, 1)), o = c[0] * OFFS;
  var p = V(c[1], c[2], x), tg = V(c[3], c[4], x); p[2] += 3.0; p[1] += (c[0] === 1 ? 2.2 : .9); tg[1] += (c[0] === 1 ? .3 : .5);
  cam.position.set(p[0] + o, p[1], p[2]); cam.lookAt(tg[0] + o, tg[1], tg[2]); cam.fov = lerp(c[5], c[6], x); cam.updateProjectionMatrix();
  // gentle motion in each set
  bars0.forEach(function (m, k) { m.position.y += 0; });
  bang.forEach(function (g, k) { g.rotation.z = t * (.5 + (k % 3) * .15) * (k % 2 ? 1 : -1); g.position.y = 1.6 + Math.floor(k / 3) * .45 + Math.sin(t * 1.4 + k) * .06; });
  coins.forEach(function (cn, k) { var f = ((t * .22 + cn.ph) % 1), y = 9 - f * 9.4; cn.g.position.set(cn.x, Math.max(.05, y), cn.z); cn.g.rotation.set(t * 2.2 + k, t * 1.1, t * 1.7 + k * .5); if (y <= .05) cn.g.rotation.set(0, 0, 0); });
  bal.beam.rotation.z = Math.max(-.32, Math.min(.32, Math.sin(t * .8) * .28 - .05)); bal.pl.rotation.z = -bal.beam.rotation.z; bal.pr.rotation.z = -bal.beam.rotation.z;
  // dust around the camera
  for (var i2 = 0; i2 < N; i2++) { var h1 = hash(i2 * 3 + 1), h2 = hash(i2 * 3 + 2), h3 = hash(i2 * 3 + 3);
    dpos[i2 * 3] = cam.position.x + (h1 - .5) * 16 + Math.sin(t * .3 + i2) * .4; dpos[i2 * 3 + 1] = ((h2 * 9 + t * (.25 + h3 * .3)) % 9) - .2; dpos[i2 * 3 + 2] = cam.position.z - 2 - h3 * 14; }
  dg.attributes.position.needsUpdate = true;
  // dip through wine at set changes
  var edge = Math.min(Math.abs(t - sg.a), Math.abs(sg.b - t)), changes = (sg.a > 0 && CAMS[sg.id] && prevSet(sg) !== c[0]) || false;
  var dip = 1;
  var prv = prevSeg(sg), nxt = nextSeg(sg);
  if (prv && (CAMS[prv.id] || CAMS.g1)[0] !== c[0]) dip = Math.min(dip, clamp((t - sg.a) / .22, 0, 1));
  if (nxt && (CAMS[nxt.id] || CAMS.g1)[0] !== c[0]) dip = Math.min(dip, clamp((sg.b - t) / .22, 0, 1));
  cv.style.opacity = 0.15 + .85 * dip;
  R.render(S, cam);
};
function prevSeg(s) { var i = segs.indexOf(s); return i > 0 ? segs[i - 1] : null; }
function nextSeg(s) { var i = segs.indexOf(s); return i + 1 < segs.length ? segs[i + 1] : null; }
function prevSet() { return -1; }
})();
