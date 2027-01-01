(function () {
var v = document.getElementById('v'), cv = document.getElementById('c'), cx = cv.getContext('2d'), capEl = document.getElementById('cap'), endEl = document.getElementById('endc'), dip = document.getElementById('dip');
var DUR = TM.end; window.__reelDurationSec = DUR; var FPS = 12;
function wordT(gid, sub, dflt) { for (var i = 0; i < TM.words.length; i++) if (TM.words[i][3] === gid && TM.words[i][0].indexOf(sub) === 0) return TM.words[i][1]; return dflt; }
var G = {}; TM.groups.forEach(function (g) { G[g.group] = g; });
var TEND = wordT('g9', 'लाइक', G.g9.start + 8) - .25;
var TL = wordT('g9', 'लाइक', TEND + .3), TS = wordT('g9', 'शेर', TEND + .9), TU = wordT('g9', 'सब्सक्राइब', TEND + 1.4);
var CUTS = [G.g5.start, G.g6.start, G.g7.start];
var CAPW = TM.cap.map(function (c) { return { w: c.w, t0: c.t0, t1: c.t1 }; });
function clamp(x) { return Math.max(0, Math.min(1, x)); } function ramp(t, a, b) { return clamp((t - a) / (b - a)); }
function eob(x) { var c1 = 1.7, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); } function eo3(x) { return 1 - Math.pow(1 - x, 3); }
var ready = false;
function seekVideo(t) { return new Promise(function (res) { var tt = Math.min(Math.max(0, t), (v.duration || 1e9) - .02); function on() { v.removeEventListener('seeked', on); res(); } v.addEventListener('seeked', on); v.currentTime = (Math.floor(tt * FPS) + .5) / FPS; }); }
window.__seek = async function (t) {
  if (!ready) return;
  await seekVideo(t); cx.drawImage(v, 0, 0, 1080, 1920);
  capEl.innerHTML = t >= TEND - .2 ? '' : window.CAP.html(t, CAPW, { plain: true, hi: '#ffbf3f', ink: '#f1f3f8', fs: 40, width: 756, font: "Hind,Inter,sans-serif", weight: 600 });
  var d = 0; CUTS.forEach(function (c) { if (t >= c - .2 && t < c) d = Math.max(d, (t - (c - .2)) / .2); else if (t >= c && t < c + .22) d = Math.max(d, 1 - (t - c) / .22); }); dip.style.opacity = d;
  var e2 = eo3(ramp(t, TEND, TEND + .5)); endEl.style.display = e2 > 0 ? 'block' : 'none'; endEl.style.opacity = e2; endEl.style.transform = 'translateY(' + ((1 - e2) * 30) + 'px) scale(' + (1 + .014 * Math.sin((t - TEND) * 2.6) * e2).toFixed(4) + ')'; endEl.style.boxShadow = '0 0 ' + (34 + 22 * Math.sin((t - TEND) * 3.1)).toFixed(1) + 'px rgba(180,240,0,' + (.22 + .14 * Math.sin((t - TEND) * 3.1)).toFixed(3) + ')';
  var pu = Math.sin((t - TEND) * 4.2);
  [['eL', TL], ['eS', TS], ['eU', TU]].forEach(function (b, i) { document.getElementById(b[0]).style.transform = 'scale(' + (eob(ramp(t, b[1] - .05, b[1] + .3)) * (1 + .035 * Math.sin((t - TEND) * 4.2 + i * 1.5))).toFixed(3) + ')'; });
};
window.__ready = false;
Promise.all([document.fonts.load('600 40px Hind', 'अ Aa 0123'), document.fonts.load('800 40px Inter', 'Aa 0123'), new Promise(function (r) { if (v.readyState >= 3) r(); else v.addEventListener('canplaythrough', function () { r(); }, { once: true }); setTimeout(r, 8000); })]).then(function () { ready = true; return window.__seek(0); }).then(function () { window.__ready = true; });
})();
