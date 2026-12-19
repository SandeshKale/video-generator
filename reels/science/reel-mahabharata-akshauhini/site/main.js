(function () {
var v = document.getElementById('v'), cv = document.getElementById('c'), cx = cv.getContext('2d'), capEl = document.getElementById('cap'), endEl = document.getElementById('endc');
var SEN = {}; TM.sentences.forEach(function (s) { SEN[s.id] = s; });
function CW(id, w) { for (var i = 0; i < TM.cap.length; i++) if (TM.cap[i].s === id && TM.cap[i].w.toLowerCase().replace(/[^a-z0-9]/g, '').indexOf(w) === 0) return TM.cap[i].t0; return SEN[id].t0 + 1; }
var DUR = TM.end; window.__reelDurationSec = DUR; var TEND = CW('s15', 'comment') - .2, TL = CW('s15', 'like'), TS = CW('s15', 'share'), TU = CW('s15', 'subscribe'); var FPS = 24;
var CAPW = TM.cap.map(function (c) { return { w: c.w, t0: c.t0, t1: c.t1 }; });
function clamp(x) { return Math.max(0, Math.min(1, x)); } function ramp(t, a, b) { return clamp((t - a) / (b - a)); }
function eob(x) { var c1 = 1.7, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); } function eo3(x) { return 1 - Math.pow(1 - x, 3); }
var ready = false;
function seekVideo(t) { return new Promise(function (res) { var tt = Math.min(Math.max(0, t), (v.duration || 1e9) - .02); function on() { v.removeEventListener('seeked', on); res(); } v.addEventListener('seeked', on); v.currentTime = (Math.floor(tt * FPS) + .5) / FPS; }); }
var TAGS = [['hook', 'AI VIDEO · GROK IMAGINE'], ['adi', 'ADI PARVA · CH. 2'], ['patti', 'ONE PATTI · ADI PARVA 2'], ['ladder', '×3 SEVEN TIMES, THEN ×10'], ['totals', 'PER AKSHAUHINI · 1 : 1 : 3 : 5'],
  ['army', '18 AKSHAUHINI · OUR SUM ≈ 39 LAKH'], ['stri', 'STRI PARVA 26'], ['toll', '166 CRORE ≈ 421 × 39 LAKH · TO SCALE'], ['clash', 'ADI PARVA 2 · STRI PARVA 26'], ['epic', '3D ILLUSTRATION'], ['eighteen', '18 DAYS · 18 ARMIES · 18 PARVAS'], ['ask', '']];
var SHOT_SID = ['s1', 's2', 's3', 's4', 's5', 's6', 's8', 's9', 's11', 's12', 's14', 's15'];
var SHOT_T = SHOT_SID.map(function (id, i) { return i === 0 ? 0 : SEN[id].t0 - .25; });
var tagEl = document.getElementById('tag');
window.__seek = async function (t) {
  if (!ready) return;
  await seekVideo(t); cx.drawImage(v, 0, 0, 1080, 1920);
  var si = 0; for (var k = 0; k < SHOT_T.length; k++) if (t >= SHOT_T[k]) si = k;
  var tg = TAGS[si][1]; tagEl.textContent = t >= TEND ? '' : tg; tagEl.style.opacity = (Math.min(1, (t - SHOT_T[si]) / .4) * .92).toFixed(3);
  capEl.innerHTML = t >= TEND ? '' : window.CAP.html(t, CAPW, { plain: true, hi: '#D9B26A', ink: '#F1EADA', fs: 40, width: 756 });
  document.getElementById('eU').style.transform = 'scale(' + (eob(ramp(t, TU - .1, TU + .25)) * (1 + .04 * Math.sin((t - TEND) * 4.2 + 3))).toFixed(3) + ')';
  var e2 = eo3(ramp(t, TEND, TEND + .45)); endEl.style.display = e2 > 0 ? 'block' : 'none'; endEl.style.opacity = e2; endEl.style.transform = 'translateY(' + ((1 - e2) * 30) + 'px)';
  document.getElementById('eF').style.transform = 'scale(' + (eob(ramp(t, TL - .1, TL + .25)) * (1 + .04 * Math.sin((t - TEND) * 4.2))).toFixed(3) + ')';
  document.getElementById('eS').style.transform = 'scale(' + (eob(ramp(t, TS - .1, TS + .25)) * (1 + .04 * Math.sin((t - TEND) * 4.2 + 1.5))).toFixed(3) + ')';
};
window.__ready = false;
Promise.all([document.fonts.load('600 40px Inter', 'Aa 0123'), document.fonts.load('800 40px Inter', 'Aa 0123'), document.fonts.load('400 40px Yatra', 'कमेंट'), new Promise(function (r) { if (v.readyState >= 3) r(); else v.addEventListener('canplaythrough', function () { r(); }, { once: true }); setTimeout(r, 8000); })]).then(function () { ready = true; return window.__seek(0); }).then(function () { window.__ready = true; });
})();
