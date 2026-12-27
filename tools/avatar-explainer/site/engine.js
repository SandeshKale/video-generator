/* Layout engine for the @nishit.ai-style avatar explainer. Every frame is a pure function of t. DATA is written by make.py. */
(function () {
  var D = window.DATA, H = 1920, W = 1080, $ = function (i) { return document.getElementById(i); };
  window.__ready = false; window.__reelDurationSec = D.duration;
  document.documentElement.style.setProperty('--acc', D.layout.accent);
  document.documentElement.style.setProperty('--bg', D.layout.bg);
  var clamp = window.FX.clamp, ease = window.FX.ease;
  var shots = D.shots, built = shots.map(function (s) {
    // backdrop: a real photograph (slow camera move under a teal scrim) or a drifting aurora and grid
    var bg = document.createElement('div'); bg.className = 'scene'; bg.setAttribute('data-ov', '1'); bg.style.overflow = 'hidden'; $('gfx').appendChild(bg);
    var ph = s.visual && s.visual.photo && D.photos && D.photos[s.visual.photo], img = null, blobs = [];
    if (ph) { img = window.FX.el(bg, 'left:0;top:0;width:100%;height:100%', '<img src="' + ph.file + '" style="width:100%;height:100%;object-fit:cover;filter:saturate(1.1) contrast(1.05)">');
      window.FX.el(bg, 'left:0;top:0;width:100%;height:100%;background:linear-gradient(180deg,rgba(3,28,34,.72),rgba(4,36,43,.55) 45%,rgba(4,36,43,.92))');
      window.FX.el(bg, 'left:152px;top:' + (s.layout === 'S' ? 760 : 1440) + 'px;transform:rotate(-90deg);transform-origin:0 0;white-space:nowrap;font:600 16px Inter;color:#ffffffaa;text-shadow:0 1px 3px #000;z-index:2', 'Photo: ' + ph.credit);
    } else if (s.visual) {
      [['#12b58a', -200, 80, 760], ['#1668a8', 520, 300, 820], ['#0e7d8c', 100, 900, 900]].forEach(function (b) { blobs.push(window.FX.el(bg, 'left:' + b[1] + 'px;top:' + b[2] + 'px;width:' + b[3] + 'px;height:' + b[3] + 'px;border-radius:50%;background:radial-gradient(circle,' + b[0] + '66,transparent 68%)')); });
      window.FX.el(bg, 'left:0;top:0;width:100%;height:100%;background-image:linear-gradient(rgba(140,255,220,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(140,255,220,.07) 2px,transparent 2px);background-size:90px 90px;-webkit-mask-image:radial-gradient(900px 900px at 50% 35%,#000,transparent 80%)');
      window.FX.el(bg, 'left:0;top:0;width:100%;height:100%;box-shadow:inset 0 0 220px #000a');
    }
    var root = document.createElement('div'); root.className = 'scene'; $('gfx').appendChild(root);
    var h = s.layout === 'S' ? Math.round(H * D.layout.split) : H;
    var fn = window.SCENES[s.id] || window.SCENES['*'];
    var move = function (u, t) { if (img) img.style.transform = 'scale(' + (1.06 + .1 * u) + ') translate(' + (-14 + 28 * u) + 'px,0)'; blobs.forEach(function (b, k) { b.style.transform = 'translate(' + Math.sin(t * .5 + k * 2) * 70 + 'px,' + Math.cos(t * .4 + k) * 60 + 'px)'; }); };
    return { root: root, bg: bg, move: move, upd: fn ? fn(root, { h: h, shot: s, dur: s.end - s.start, cue: function (w) { var k = s.words.find(function (x) { return x.w.toLowerCase().indexOf(w) === 0; }); return k ? k.t0 - s.start : 0; } }) : function () {} };
  });
  // presenter: exact photo (placeholder) or the stitched avatar clip
  var hc = $('host'), g = hc.getContext('2d'), src, isVideo = !!D.avatar.video;
  var load = new Promise(function (res, rej) {
    if (isVideo) { src = document.createElement('video'); src.muted = true; src.preload = 'auto'; src.onloadeddata = res; src.onerror = rej; src.src = D.avatar.video; }
    else { src = new Image(); src.onload = res; src.onerror = rej; src.src = D.avatar.photo; }
  });
  var NOW = 0;
  function drawHost(layout, u, top) {
    var sw = src.videoWidth || src.naturalWidth, sh = src.videoHeight || src.naturalHeight, fb = D.avatar.face_box, ph = H - top;
    g.fillStyle = D.avatar.backdrop; g.fillRect(0, 0, W, H); g.save(); g.beginPath(); g.rect(0, top, W, ph); g.clip();
    if (isVideo) {
      // Grok clips are framed to the prompt: 9:16, eyes at 58 %, top half empty. S shows them 1:1; F is the punch-in.
      var cuts = D.avatar.punch || [], n = 0; while (n < cuts.length && NOW >= cuts[n] - 1e-4) n++;   // hide jump cuts: alternate a small punch-in
      var z = (layout === 'F' ? D.avatar.f_zoom : (D.avatar.s_zoom || 1)) * (n % 2 ? 1.08 : 1), k = Math.max(W / sw, H / sh) * z, vw = sw * k, vh = sh * k;
      var target = layout === 'F' ? D.avatar.f_eye_y : D.avatar.s_eye_y;
      var dy = target ? Math.min(top, Math.max(H - vh, target - D.avatar.eye_y * vh)) : 0;   // may move down as far as the split, where the clip is hidden anyway
      g.drawImage(src, (W - vw) / 2, dy, vw, vh);
    } else {
      var faceW = layout === 'F' ? 530 : 340, k2 = faceW / ((fb[2] - fb[0]) * sw) * (1 + .05 * u);   // placeholder: slow push-in on the still
      var fx = (fb[0] + fb[2]) / 2 * sw * k2, eye = (fb[1] + (fb[3] - fb[1]) * .42) * sh * k2;
      var dx = W / 2 - fx + Math.sin(u * 3.1) * 6, y = (layout === 'F' ? 640 : D.avatar.eye_y * H) - eye;
      g.drawImage(src, dx, y, sw * k2, sh * k2);
      if (sw * k2 < W) [[dx, 1], [dx + sw * k2, -1]].forEach(function (e) {   // feather the still's side edges into its own backdrop
        var gr = g.createLinearGradient(e[0], 0, e[0] + e[1] * 140, 0); gr.addColorStop(0, D.avatar.backdrop); gr.addColorStop(1, D.avatar.backdrop.replace('rgb', 'rgba').replace(')', ',0)'));
        g.fillStyle = gr; g.fillRect(Math.min(e[0], e[0] + e[1] * 140), top, 140, ph);
      });
    }
    g.restore();
  }
  function seekVideo(t) {
    if (!isVideo) return Promise.resolve();
    var m = D.avatar.map; if (m) { var i = 0; while (i < m.length - 2 && t >= m[i + 1][0]) i++; t = m[i][1] + (m[i + 1][1] - m[i][1]) * clamp((t - m[i][0]) / (m[i + 1][0] - m[i][0])); }
    var fps = D.avatar.video_fps, tt = Math.min((Math.floor(t * fps) + .5) / fps, src.duration - .02);
    if (Math.abs(src.currentTime - tt) < 1e-4) return Promise.resolve();
    return new Promise(function (r) { src.addEventListener('seeked', r, { once: true }); src.currentTime = tt; });
  }
  function captions(s, t, st) {
    var cap = $('cap'), pill = $('pill'), step = $('step'), local = t - s.start;
    var card = s.step && local < s.step.hold;
    step.style.display = card ? 'flex' : 'none';
    step.style.top = (isVideo ? 420 : 1330) + 'px';
    if (card) { step.firstChild.innerHTML = '<b>' + s.step.n + '</b>' + s.step.label; var u = ease(local / .2); step.firstChild.style.transform = 'translateY(' + (1 - u) * 40 + 'px)'; step.firstChild.style.opacity = u; }
    var c = null; for (var i = 0; i < s.chunks.length; i++) if (t >= s.chunks[i].t0 - .06) c = s.chunks[i];
    if (!c || card || (s.layout === 'G' && !D.captions_in_graphic)) { cap.style.display = 'none'; return; }
    cap.style.display = 'flex';
    pill.className = D.layout.pill ? 'on' : '';
    pill.innerHTML = c.words.map(function (w) { return '<span class="' + (w.k ? 'k ' : '') + (t >= w.t0 - .04 ? 's' : '') + '">' + w.w + '</span>'; }).join(' ');
    cap.style.opacity = c.t0 <= .1 ? 1 : clamp((t - c.t0 + .06) / .1);
    cap.style.top = (s.layout === 'S' ? H * D.layout.split - pill.offsetHeight - 26 : (s.layout === 'F' && isVideo ? 500 : 1390)) + 'px';   // Grok framing: the face is low, so F captions go above the head
  }
  window.__seek = function (t) {
    NOW = t;
    var i = 0; while (i < shots.length - 1 && t >= shots[i + 1].start) i++;
    var s = shots[i], local = t - s.start, split = Math.round(H * D.layout.split);
    built.forEach(function (b, j) { b.root.style.display = j === i ? 'block' : 'none'; b.bg.style.display = j === i && s.layout !== 'F' ? 'block' : 'none'; }); built[i].move(local / Math.max(1, s.end - s.start), t);
    var gfx = $('gfx'), div = $('divider');
    gfx.style.height = (s.layout === 'S' ? split : H) + 'px';
    gfx.style.background = s.layout === 'F' ? 'transparent' : 'radial-gradient(900px 700px at 50% 36%, ' + (s.glow || D.layout.glow || '#12343a') + ', ' + D.layout.bg + ' 75%)';
    div.style.display = s.layout === 'S' ? 'block' : 'none'; div.style.top = split + 'px';
    hc.style.display = s.layout === 'G' ? 'none' : 'block';
    var pending = built[i].upd(local);
    // keep graphics inside the 150-918 safe width (phones crop the sides)
    var gs = D.layout.gfx_scale || .82, gy = s.layout === 'S' ? 620 : 700, shift = 0;
    if (D.layout.g_shift !== undefined) {                        // avatar-reel layout: S fits 150..765 above the caption, G fills the frame
      var demo = s.visual && s.visual.type === 'demo';
      if (s.layout === 'S') { gs = .76; gy = 435; } else if (s.layout === 'G' && !demo) { gs = .98; shift = D.layout.g_shift; }
    }
    built[i].root.style.transformOrigin = '534px ' + gy + 'px'; built[i].root.style.transform = (shift ? 'translateY(' + shift + 'px) ' : '') + 'scale(' + gs + ')';
    var tg = $('tag'); tg.style.display = isVideo || s.layout === 'G' ? 'none' : 'block'; tg.style.top = (s.layout === 'S' ? split + 26 : 150) + 'px';
    captions(s, t);
    return Promise.resolve(pending).then(function () { return seekVideo(t); }).then(function () { if (s.layout !== 'G') drawHost(s.layout, clamp(local / (s.end - s.start)), s.layout === 'S' ? split + 6 : 0); });
  };
  Promise.all([load, document.fonts.load('800 50px Mukta', 'क ₹ a'), document.fonts.load('700 50px Mukta', 'क ₹ a'), document.fonts.load('800 50px Sora'), document.fonts.load('700 50px Sora'), document.fonts.load('500 30px Inter'), document.fonts.load('700 30px Inter')])
    .then(function () { return window.__seek(0); }).then(function () { window.__ready = true; });
})();
