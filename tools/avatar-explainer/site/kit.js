/* Premium data-driven graphics for avatar explainers. The storyboard's `visual` picks a template. Every frame is a pure function of local time t. */
(function () {
  var F = window.FX, el = F.el, D = window.DATA, A = D.layout.accent, W = D.layout.warn, INK = '#05222a', FONT = 'Sora,Mukta';
  var ico = function (n, size, col) { var s = (D.icons || {})[n] || ''; return '<span style="display:inline-block;width:' + size + 'px;height:' + size + 'px;color:' + col + ';vertical-align:middle">' + s.replace('<svg', '<svg width="' + size + '" height="' + size + '"') + '</span>'; };
  var logo = function (n, size) { return '<span style="display:inline-flex;align-items:center;justify-content:center;width:' + size + 'px;height:' + size + 'px;border-radius:' + size * .28 + 'px;background:linear-gradient(160deg,#fff,#e6f3ef);box-shadow:0 10px 28px #0008, inset 0 1px 0 #fff"><img src="logos/' + n + '.svg" style="width:' + size * .66 + 'px;height:' + size * .66 + 'px;object-fit:contain"></span>'; };
  var GLASS = 'background:linear-gradient(160deg,rgba(10,52,62,.90),rgba(4,24,31,.88));border:2px solid rgba(69,241,194,.34);border-radius:36px;box-shadow:0 30px 70px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.14);';
  var PAPER = 'background:linear-gradient(165deg,#ffffff 0%,#eefaf6 60%,#dbf3ea 100%);color:' + INK + ';border-radius:36px;box-shadow:0 34px 80px rgba(0,0,0,.55),inset 0 2px 0 #fff;';
  var card = function (r, y, h, css) { var c = el(r, 'left:150px;width:768px;top:' + y + 'px;height:' + h + 'px;overflow:hidden;' + (css || GLASS)); var sh = el(c, 'left:-40%;top:0;width:30%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.22),transparent);pointer-events:none'); c.shine = function (t) { sh.style.left = (-40 + 180 * F.clamp((t - .35) / .7)) + '%'; }; return c; };
  var txt = function (r, y, size, html, col, wt) { return el(r, 'left:150px;width:768px;top:' + y + 'px;text-align:center;font:' + (wt || 800) + ' ' + size + 'px/1.28 ' + FONT + ';color:' + (col || '#F4FBF9') + ';text-shadow:0 8px 30px rgba(0,0,0,.65)', html); };
  var grad = function (s, warn) { return '<span style="background:linear-gradient(180deg,' + (warn ? '#ffd0d6,#ff5d73 60%,#d9264a' : '#eafff8,#45F1C2 55%,#10b98a') + ');-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:none;filter:drop-shadow(0 12px 34px ' + (warn ? '#ff5d7366' : '#45F1C266') + ');padding:0 8px">' + s + '</span>'; };
  var chip = function (r, y, html, tone) { return el(r, 'left:150px;width:768px;top:' + y + 'px;text-align:center', '<span style="display:inline-flex;align-items:center;gap:16px;' + GLASS + 'border-radius:60px;padding:12px 34px;font:700 32px/1.4 ' + FONT + ';color:#dff7f0' + (tone === 'warn' ? ';border-color:#ff5d7399' : '') + '">' + html + '</span>'); };
  var pop = F.pop, rise = F.rise, ease = F.ease;
  var T = {
    hook: function (r, v) {
      var badge = v.icon ? el(r, 'left:419px;top:70px;width:230px;height:230px;border-radius:115px;display:flex;align-items:center;justify-content:center;' + GLASS + 'border-radius:115px', ico(v.icon, 140, v.tone === 'warn' ? W : A)) : null;
      var big = txt(r, v.icon ? 330 : 190, v.size || 190, grad(v.big, v.tone === 'warn')), sub = txt(r, v.icon ? 590 : 490, 56, v.sub || '');
      var ic = v.chip ? chip(r, 660, (v.logo ? logo(v.logo, 60) : '') + v.chip) : null;
      return function (t) { if (badge) { pop(badge, t, -.3); badge.style.boxShadow = '0 0 ' + (50 + 40 * Math.sin(t * 6)) + 'px ' + (v.tone === 'warn' ? '#ff5d7388' : '#45f1c288'); } pop(big, t, -.22); rise(sub, t, .25); if (ic) pop(ic, t, .7); };
    },
    stat: function (r, v) {
      var tag = chip(r, 80, ico('check-circle', 40, A) + (v.tag || ''));
      var R = 210, C = 2 * Math.PI * R, ring = el(r, 'left:294px;top:180px;width:480px;height:480px', '<svg width="480" height="480" viewBox="0 0 480 480"><defs><linearGradient id="g1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b8ffe9"/><stop offset="1" stop-color="#0ea87c"/></linearGradient></defs><circle cx="240" cy="240" r="' + R + '" fill="rgba(4,24,31,.78)" stroke="rgba(255,255,255,.12)" stroke-width="30"/><circle class="a" cx="240" cy="240" r="' + R + '" fill="none" stroke="url(#g1)" stroke-width="30" stroke-linecap="round" stroke-dasharray="0 ' + C + '" transform="rotate(-90 240 240)"/></svg>');
      var val = el(ring, 'left:0;width:480px;top:150px;text-align:center;font:800 130px/1.3 ' + FONT, grad(v.value)), lab = txt(r, 690, 44, v.label), note = v.note ? txt(r, 760, 30, v.note, '#bfe3d9', 700) : null, a = ring.querySelector('.a');
      return function (t) { pop(tag, t, .05); pop(ring, t, 0); pop(val, t, .15); a.setAttribute('stroke-dasharray', (C * .78 * ease((t - .2) / 1.3)) + ' ' + C); rise(lab, t, .45); if (note) rise(note, t, .75); };
    },
    thermo: function (r, v) {
      var bx = card(r, 70, 700), head = el(bx, 'left:0;width:768px;top:34px;text-align:center;font:800 44px/1.4 ' + FONT + ';color:#dff7f0', ico('thermometer', 52, A) + ' ' + v.label);
      var R = 230, C = 2 * Math.PI * R, sweep = .75;
      var dial = el(bx, 'left:124px;top:130px;width:520px;height:520px', '<svg width="520" height="520" viewBox="0 0 520 520"><circle cx="260" cy="260" r="' + R + '" fill="none" stroke="rgba(255,255,255,.10)" stroke-width="34" stroke-linecap="round" stroke-dasharray="' + C * sweep + ' ' + C + '" transform="rotate(135 260 260)"/><circle class="a" cx="260" cy="260" r="' + R + '" fill="none" stroke="#45F1C2" stroke-width="34" stroke-linecap="round" stroke-dasharray="0 ' + C + '" transform="rotate(135 260 260)"/></svg>');
      var num = el(dial, 'left:0;width:520px;top:140px;text-align:center;font:800 170px/1.3 ' + FONT), a = dial.querySelector('.a');
      var fan = el(dial, 'left:200px;top:370px;width:120px;height:120px', ico('fan', 120, A));
      var note = v.note ? chip(r, 800, ico('fan', 40, A) + v.note) : null;
      return function (t) { var u = ease((t - .4) / 1.5), n = Math.round(v.from + (v.to - v.from) * u), col = n >= 24 ? '#45F1C2' : '#ff8a5c'; num.textContent = n + '°C'; num.style.color = col; a.setAttribute('stroke', col); a.setAttribute('stroke-dasharray', (C * sweep * (n - 16) / 14) + ' ' + C); fan.style.transform = 'rotate(' + t * 500 + 'deg)'; bx.shine(t); if (note) pop(note, t, 1.5); };
    },
    calc: function (r, v) {
      var n = v.rows.length, h = 120 + n * 140, bx = card(r, 90, h, PAPER);
      el(bx, 'left:0;top:0;width:768px;height:12px;background:linear-gradient(90deg,#45F1C2,#0ea87c)');
      el(bx, 'left:44px;top:34px;font:800 44px/1.4 ' + FONT, ico(v.icon || 'calculator', 52, '#0b7a5c') + ' ' + v.title);
      var rows = v.rows.map(function (x, i) { return el(bx, 'left:34px;width:700px;top:' + (130 + i * 140) + 'px;height:118px;border-top:3px dashed #05222a22;font:700 38px/118px ' + FONT + ';white-space:nowrap', '<span style="padding-left:12px">' + x[0] + '</span><span style="position:absolute;right:12px;font-weight:800;font-size:62px;color:' + (x[2] ? '#d9264a' : INK) + '">' + x[1] + '</span>'); });
      var note = v.note ? chip(r, 130 + h, v.note) : null;
      return function (t, c) { pop(bx, t, 0); bx.shine(t); var step = Math.max(.3, (c.dur - 1.2) / n * .8); rows.forEach(function (b, i) { rise(b, t, .2 + i * step); }); if (note) pop(note, t, .3 + n * step); };
    },
    ask: function (r, v) {
      var bx = card(r, 90, 640), bar = el(bx, 'left:0;top:0;width:768px;height:150px;background:linear-gradient(90deg,rgba(69,241,194,.20),rgba(69,241,194,.04));border-bottom:2px solid rgba(69,241,194,.25)');
      el(bar, 'left:34px;top:28px', logo(v.logo, 96)); el(bar, 'left:158px;top:26px;font:800 46px/1.4 ' + FONT + ';color:#fff', v.app); el(bar, 'left:158px;top:88px;font:700 28px/1.4 ' + FONT + ';color:#9fd8c8', v.title);
      if (v.logo2) el(bar, 'left:640px;top:34px', logo(v.logo2, 84));
      var bub = el(bx, 'left:80px;top:200px;width:590px;min-height:210px;padding:34px 36px;border-radius:36px 36px 8px 36px;background:linear-gradient(160deg,#eafff8,#c4f5e4);color:' + INK + ';box-shadow:0 18px 40px #0007;font:700 44px/1.5 ' + FONT), q = el(bub, 'position:relative;left:0;top:0');
      var send = el(bx, 'left:628px;top:506px;width:100px;height:100px;border-radius:50px;background:linear-gradient(160deg,#8dffdd,#10b98a);color:' + INK + ';font:800 54px/100px ' + FONT + ';text-align:center;box-shadow:0 10px 30px #45f1c266', '↑');
      el(bx, 'left:40px;top:506px;width:560px;height:100px;border-radius:50px;border:2px solid rgba(255,255,255,.16);font:600 30px/100px ' + FONT + ';padding-left:36px;color:#8fbfb3', 'आपका सवाल…');
      var lab = chip(r, 760, 'example सवाल');
      return function (t, c) { pop(bx, t, 0); bx.shine(t); rise(bub, t, .2); var at = .4, cps = Math.max(18, v.prompt.length / Math.max(1, c.dur - 1.4)); q.innerHTML = F.type(v.prompt, t, at, cps) + '<span style="color:#0b7a5c">|</span>'; send.style.transform = 'scale(' + (t > at + v.prompt.length / cps + .1 ? 1.15 : 1) + ')'; pop(lab, t, .8); };
    },
    demo: function (r, v) {
      var info = D.demo[v.id] || { frames: 0 };
      var bx = el(r, 'left:244px;width:580px;top:150px;height:1070px;border-radius:84px;padding:0;background:linear-gradient(145deg,#c9d6d8,#3b4a50 30%,#11191c 70%,#8a9a9e);box-shadow:0 50px 110px rgba(0,0,0,.65),0 0 80px #45f1c233');
      var scr = el(bx, 'left:18px;top:18px;width:544px;height:1034px;border-radius:68px;overflow:hidden;background:linear-gradient(180deg,#0a2d35,#041318)');
      el(scr, 'left:184px;top:22px;width:176px;height:44px;border-radius:30px;background:#000;z-index:3');
      if (info.frames) { var img = el(scr, 'left:0;top:0;width:544px;height:1034px', '<img style="width:100%;height:100%;object-fit:cover">').firstChild; return function (t) { pop(bx, t, 0); img.src = 'demo/' + v.id + '/' + String(Math.min(info.frames, 1 + Math.floor(t * info.fps))).padStart(4, '0') + '.jpg'; return img.decode(); }; }
      el(scr, 'left:0;width:544px;top:170px;text-align:center', logo(v.logo, 190));
      el(scr, 'left:36px;width:472px;top:430px;text-align:center;font:800 54px/1.5 ' + FONT + ';color:#fff', 'DEMO SLOT');
      el(scr, 'left:36px;width:472px;top:530px;text-align:center;font:700 34px/1.65 ' + FONT + ';color:#bfe3d9', v.label);
      el(scr, 'left:36px;width:472px;top:860px;text-align:center;font:700 24px Inter;color:' + A, 'inputs/demo/' + v.id + '.mp4');
      var pulse = el(scr, 'left:222px;top:730px;width:100px;height:100px;border-radius:50px;border:5px solid ' + A);
      return function (t) { pop(bx, t, 0); var p = (t % 1.2) / 1.2; pulse.style.transform = 'scale(' + (.7 + p * .8) + ')'; pulse.style.opacity = 1 - p; };
    },
    list: function (r, v) {
      var warn = v.mark === 'warn', head = txt(r, 60, 58, v.title, warn ? '#ff8c9c' : '#F4FBF9');
      var rows = v.items.map(function (s, i) { var b = card(r, 180 + i * 150, 128, GLASS + (warn ? 'border-color:#ff5d7377' : '')); el(b, 'left:24px;top:22px;width:84px;height:84px;border-radius:26px;background:linear-gradient(160deg,' + (warn ? '#ff9aa9,#d9264a' : '#a6ffe4,#10b98a') + ');text-align:center;font:800 46px/84px ' + FONT + ';color:' + (warn ? '#fff' : INK), v.icons && v.icons[i] ? '<span style="position:relative;top:-3px">' + ico(v.icons[i], 56, warn ? '#fff' : INK) + '</span>' : v.mark === 'num' ? i + 1 : warn ? '!' : '✓'); el(b, 'left:134px;top:0;font:700 40px/124px ' + FONT + ';color:#fff;white-space:nowrap', s); return b; });
      return function (t, c) { pop(head, t, 0); var step = Math.min(.65, (c.dur - .6) / rows.length); rows.forEach(function (b, i) { rise(b, t, .12 + i * step); b.shine(t - i * step); }); };
    },
    chip: function (r, v) {
      var c = el(r, 'left:150px;width:768px;top:84px;text-align:center', '<span style="display:inline-flex;align-items:center;gap:22px;' + GLASS + 'border-radius:80px;padding:18px 44px;font:800 46px/1.4 ' + FONT + ';color:#fff' + (v.tone === 'warn' ? ';border-color:#ff5d73' : '') + '">' + (v.logo ? logo(v.logo, 70) : v.icon ? ico(v.icon, 64, v.tone === 'warn' ? W : A) : '') + v.text + '</span>');
      return function (t) { pop(c, t, .05); };
    },
    cta: function (r, v) {
      var lg = el(r, 'left:434px;top:50px;width:200px;height:200px;border-radius:100px;overflow:hidden;border:7px solid ' + A + ';box-shadow:0 0 70px #45f1c277', '<img src="' + F.logo + '" style="width:100%;height:100%">');
      var name = txt(r, 268, 56, grad('nerdlogic.co')), q = txt(r, 372, 46, v.question);
      var btn = [['लाइक', 'heart'], ['शेयर', 'share-fat'], ['सब्सक्राइब', 'bell-ringing']].map(function (s, i) { return el(r, 'left:' + (156 + i * 258) + 'px;top:530px;width:240px;height:180px;text-align:center;' + (i === 2 ? PAPER : GLASS + 'color:#fff;'), '<div style="margin-top:22px">' + ico(s[1], 70, i === 2 ? '#0b7a5c' : A) + '</div><div style="font:800 34px/1.7 ' + FONT + '">' + s[0] + '</div>'); });
      return function (t) { pop(lg, t, -.3); pop(name, t, 0); rise(q, t, .2); btn.forEach(function (b, i) { pop(b, t, .6 + i * .3); if (t > 1.8) b.style.transform = 'translateY(' + (-12 * Math.max(0, Math.sin(t * 5 - i))) + 'px)'; }); };
    }
  };
  window.SCENES = { '*': function (r, c) { var v = c.shot.visual, f = T[v.type](r, v, c); return function (t) { return f(t, c); }; } };
})();
