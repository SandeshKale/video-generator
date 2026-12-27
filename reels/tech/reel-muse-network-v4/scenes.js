/* Muse Network v4 graphics. Each scene: (root, ctx) -> update(localT). Panel is 1080 wide; S panel height ~902, G is full frame. All mocked UI is labelled. */
(function () {
  var F = window.FX, el = F.el, A = '#30D896', R = '#FF4D6D', INK = '#10151f';
  var card = 'background:#F4F6FA;color:' + INK + ';border-radius:34px;box-shadow:0 24px 60px #0007;';
  var tag = function (r, y, txt) { return el(r, 'left:150px;width:768px;top:' + y + 'px;text-align:center;font:500 24px Inter;color:#ffffff70', txt || 'illustration'); };
  var node = function (col) { return '<svg width="100%" height="100%" viewBox="0 0 100 100" fill="none" stroke="' + col + '" stroke-width="6"><circle cx="50" cy="22" r="11"/><circle cx="22" cy="74" r="11"/><circle cx="78" cy="74" r="11"/><path d="M44 32 28 64M56 32l16 32M34 74h32"/></svg>'; };
  var agent = function (r, x, y, name, col) { return el(r, 'left:' + x + 'px;top:' + y + 'px;width:330px;height:250px;' + card + 'display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;font:800 40px Sora', '<div style="width:112px;height:112px;border-radius:30px;background:' + col + ';padding:18px">' + node('#fff') + '</div>' + name); };
  var bubble = function (r, x, y, w, txt, mine) { return el(r, 'left:' + x + 'px;top:' + y + 'px;width:' + w + 'px;padding:24px 32px;border-radius:34px;font:700 38px Inter;background:' + (mine ? A : '#232c3d') + ';color:' + (mine ? '#06251a' : '#eef3fa'), txt); };
  var S = window.SCENES = {};

  S.g1 = function (r) {
    var a = agent(r, 110, 110, 'Your AI', '#2457ff'), b = agent(r, 640, 110, 'Friend’s AI', '#8b3dff');
    var line = el(r, 'left:460px;top:232px;width:160px;height:6px;background:repeating-linear-gradient(90deg,' + A + ' 0 14px,transparent 14px 28px)');
    var m1 = bubble(r, 110, 420, 520, 'Free Friday evening?', true), m2 = bubble(r, 450, 530, 520, 'Checking the calendar…'), m3 = bubble(r, 210, 640, 560, 'Friday 8 PM works ✓', true);
    tag(r, 40);
    return function (t) {
      a.style.transform = 'scale(' + (1 + .02 * Math.sin(t * 6)) + ')'; b.style.transform = 'scale(' + (1 + .02 * Math.sin(t * 6 + 2)) + ')';
      line.style.backgroundPosition = (t * 90) + 'px 0';
      F.pop(m1, t, -.3); F.pop(m2, t, .55); F.pop(m3, t, 1.15);
    };
  };
  S.g2 = function (r, c) {
    var hub = el(r, 'left:390px;top:440px;width:300px;height:300px;border-radius:70px;background:#fff;padding:50px;box-shadow:0 0 90px #30d89666', node('#2457ff'));
    var pts = [[140, 260], [830, 250], [90, 700], [880, 720], [480, 160]];
    var sat = pts.map(function (p) { var l = el(r, 'left:540px;top:590px;height:5px;transform-origin:0 50%;background:' + A); var dx = p[0] + 55 - 540, dy = p[1] + 55 - 590; l.dataset.len = Math.hypot(dx, dy); l.dataset.ang = Math.atan2(dy, dx); r.insertBefore(l, hub); return { l: l, n: el(r, 'left:' + p[0] + 'px;top:' + p[1] + 'px;width:110px;height:110px;border-radius:30px;background:#232c3d;padding:20px', node('#cfe0ff')) }; });
    var name = el(r, 'left:150px;width:768px;top:900px;text-align:center;font:800 96px Sora;letter-spacing:-2px', 'Muse <span style="color:' + A + '">Network</span>');
    var sub = el(r, 'left:150px;width:768px;top:1085px;text-align:center;font:500 40px Inter;color:#aeb9cc', 'by Meta · launched 21 Dec 2026');
    var chip = el(r, 'left:270px;top:1200px;width:540px;text-align:center;' + card + 'padding:26px;font:700 38px Inter', 'Your AI helper ⇄ theirs');
    return function (t) {
      F.pop(hub, t, 0);
      sat.forEach(function (s, i) { var u = F.ease((t - .25 - i * .18) / .35); s.l.style.width = s.l.dataset.len * u + 'px'; s.l.style.transform = 'rotate(' + s.l.dataset.ang + 'rad)'; F.pop(s.n, t, .45 + i * .18); });
      F.rise(name, t, c.cue('muse') - .1); F.rise(sub, t, .3); F.rise(chip, t, c.cue('muse') + .5);
    };
  };
  S.g3 = function (r, c) {
    var msgs = ['When are you free?', 'Friday?', 'Can’t do Friday', 'Saturday then?', 'Maybe… let me check'];
    var bs = msgs.map(function (m, i) { return bubble(r, i % 2 ? 452 : 80, 200 + i * 97, 530, m, i % 2); });
    var head = el(r, 'left:80px;top:70px;font:800 54px Sora', 'Dinner plan');
    var count = el(r, 'right:80px;top:48px;font:800 120px/1.2 Sora;color:' + R);
    var lab = el(r, 'right:80px;top:200px;font:500 26px Inter;color:#aeb9cc', 'messages · example');
    return function (t) {
      bs.forEach(function (b, i) { F.pop(b, t, i ? .15 + i * .38 : -.3); });
      count.innerHTML = Math.round(1 + 19 * F.clamp(t / Math.max(1, c.cue('twenty') + .35)));
    };
  };
  S.g4 = function () { return function () {}; };
  S.g5 = function (r, c) {
    var box = el(r, 'left:90px;top:170px;width:900px;height:520px;' + card + 'background:#1b2233;color:#eef3fa;border:2px solid #ffffff18');
    el(box, 'left:44px;top:36px;font:800 40px Sora', 'Your Muse helper');
    var field = el(box, 'left:40px;top:150px;width:820px;height:230px;border-radius:28px;border:3px solid ' + A + ';padding:36px;font:700 46px/1.35 Inter');
    var send = el(box, 'left:750px;top:406px;width:110px;height:86px;border-radius:24px;background:' + A + ';color:#06251a;font:800 54px Sora;text-align:center;line-height:84px', '↑');
    var sent = el(r, 'left:270px;top:722px;width:540px;text-align:center;border-radius:60px;background:' + A + ';color:#06251a;padding:18px;font:800 34px Sora', 'Sent to your helper ✓');
    tag(r, 90, 'example screen');
    return function (t) {
      var at = c.cue('find') - .2, s = F.type('Find us a free evening', t, at, 20);
      field.innerHTML = s + '<span style="color:' + A + ';opacity:' + (Math.floor(t * 3) % 2 ? 0 : 1) + '">|</span>';
      var done = at + 22 / 20 + .25; send.style.transform = 'scale(' + (t > done && t < done + .2 ? .85 : 1) + ')'; F.pop(sent, t, done + .15);
    };
  };
  S.g6 = function (r, c) {
    var you = agent(r, 90, 250, 'Your helper', '#2457ff'), them = agent(r, 660, 250, 'Their helper', '#8b3dff');
    var days = ['WED', 'THU', 'FRI', 'SAT'];
    function cal(x, name, busy) {
      var box = el(r, 'left:' + x + 'px;top:640px;width:390px;height:520px;' + card); el(box, 'left:34px;top:26px;font:800 34px Sora', name);
      return { box: box, rows: days.map(function (d, i) { return el(box, 'left:28px;top:' + (100 + i * 100) + 'px;width:334px;height:80px;border-radius:18px;background:#e3e8f0;font:700 32px Inter;padding:20px 24px', d); }), busy: busy, days: days };
    }
    var mine = cal(70, 'Your calendar', [1, 0, 0, 1]), theirs = cal(620, 'Their calendar', [0, 1, 0, 1]);
    var link = el(r, 'left:420px;top:372px;width:240px;height:6px;background:#ffffff22'), dot = el(r, 'left:420px;top:357px;width:36px;height:36px;border-radius:18px;background:' + A + ';box-shadow:0 0 30px ' + A);
    var ask = bubble(r, 250, 130, 580, '“Which evenings are free?”', true);
    var hit = el(r, 'left:240px;top:1230px;width:600px;text-align:center;border-radius:60px;background:' + A + ';color:#06251a;padding:28px;font:800 46px Sora', 'Both free: FRIDAY');
    tag(r, 1400);
    return function (t) {
      F.pop(you, t, 0); F.pop(them, t, .12); F.pop(ask, t, .2);
      var p = (t * .9) % 2; dot.style.transform = 'translateX(' + 204 * (p < 1 ? p : 2 - p) + 'px)';
      var tTheirs = c.cue('theirs') || 1.4, tYours = c.cue('yours') || 2.6;
      [[theirs, tTheirs], [mine, tYours]].forEach(function (k) {
        F.rise(k[0].box, t, .25);
        k[0].rows.forEach(function (row, i) { var on = t > k[1] + i * .16; row.style.background = on ? (k[0].busy[i] ? '#ffd3da' : '#c4f3de') : '#e3e8f0'; row.innerHTML = k[0].days[i] + (on ? '<span style="float:right">' + (k[0].busy[i] ? 'busy' : 'free') + '</span>' : ''); });
      });
      var th = tYours + .8; F.pop(hit, t, th);
      [mine, theirs].forEach(function (k) { k.rows[2].style.outline = t > th ? '8px solid ' + A : 'none'; });
    };
  };
  S.g7 = function (r, c) {
    var box = el(r, 'left:120px;top:130px;width:840px;height:590px;' + card);
    el(box, 'left:0;width:840px;top:60px;text-align:center;font:500 36px Inter;color:#5b667a', 'Your AI helper suggests');
    el(box, 'left:0;width:840px;top:130px;text-align:center;font:800 76px Sora', 'Dinner · Friday<br>8:00 PM');
    var yes = el(box, 'left:90px;top:400px;width:660px;height:120px;border-radius:60px;background:' + INK + ';color:#fff;text-align:center;font:800 54px/118px Sora', 'Yes');
    var cur = el(box, 'left:640px;top:600px;width:70px', '<svg viewBox="0 0 24 24" width="70"><path d="M4 2l16 12h-7l4 8-3 1-4-8-6 5z" fill="#fff" stroke="#000" stroke-width="1.4"/></svg>');
    tag(r, 60, 'example screen');
    return function (t) {
      F.rise(box, t, -.1); var at = c.cue('yes') || 2.4, u = F.ease((t - at + .8) / .7);
      cur.style.transform = 'translate(' + (-170 * u) + 'px,' + (-140 * u) + 'px)';
      var on = t > at; yes.style.background = on ? A : INK; yes.style.color = on ? '#06251a' : '#fff'; yes.innerHTML = on ? 'Yes ✓' : 'Yes'; yes.style.transform = 'scale(' + (on && t < at + .18 ? .94 : 1) + ')';
    };
  };
  S.g8 = function (r, c) {
    el(r, 'left:150px;width:768px;top:200px;text-align:center;font:800 62px Sora', 'Per friend, your rules');
    var panel = el(r, 'left:90px;top:330px;width:900px;height:410px;' + card);
    var rows = [['Free / busy times', 1], ['Event details', 0], ['Location', 0]].map(function (x, i) {
      var row = el(panel, 'left:44px;top:' + (40 + i * 120) + 'px;width:812px;height:100px;font:700 42px/100px Inter', x[0]);
      var sw = el(row, 'right:0;top:18px;width:120px;height:64px;border-radius:32px'), k = el(sw, 'top:6px;width:52px;height:52px;border-radius:26px;background:#fff;box-shadow:0 2px 8px #0005');
      return { row: row, sw: sw, k: k, on: x[1] };
    });
    var h = el(r, 'left:90px;top:820px;font:800 42px Sora', 'Helper-to-helper chat');
    var chat = [bubble(r, 90, 900, 640, 'Is Friday evening free?', false), bubble(r, 350, 1020, 640, 'Yes, after 7.', true), bubble(r, 90, 1140, 640, 'Booking 8 PM. Confirm?', false)];
    tag(r, 1400, 'example settings and chat');
    return function (t) {
      F.rise(panel, t, 0);
      rows.forEach(function (x, i) { var u = F.ease((t - .5 - i * .35) / .25) * x.on; x.sw.style.background = x.on && u > .5 ? A : '#b9c2d0'; x.k.style.left = (8 + 52 * u) + 'px'; });
      var at = c.cue('read') || 2.2; F.rise(h, t, .7); F.pop(chat[0], t, 1.0); F.pop(chat[1], t, at); F.pop(chat[2], t, at + .35);
    };
  };
  S.g9 = function (r, c) {
    var a = el(r, 'left:90px;top:100px;' + card + 'background:#ffb020;padding:22px 40px;font:800 46px Sora', 'EARLY ACCESS');
    var b = el(r, 'left:90px;top:210px;width:900px;' + card + 'border-left:16px solid ' + R + ';padding:30px 40px;font:700 38px/1.35 Inter', 'Meta can still see <b style="color:#d81b47">who talks to whom</b><div style="font:500 26px Inter;color:#5b667a;margin-top:10px">as reported by one outlet (Sulat)</div>');
    return function (t) { F.pop(a, t, c.cue('early') - .1); F.rise(b, t, c.cue('meta') || 1.8); };
  };
  S.g10 = function (r, c) {
    var logo = el(r, 'left:460px;top:50px;width:160px;height:160px;border-radius:80px;overflow:hidden;border:6px solid ' + A, '<img src="' + F.logo + '" style="width:100%;height:100%">');
    el(r, 'left:150px;width:768px;top:230px;text-align:center;font:800 46px Sora', 'nerdlogic.co');
    var box = el(r, 'left:120px;top:330px;width:840px;height:140px;border-radius:70px;background:#fff;color:' + INK + ';font:800 64px/140px Sora;padding-left:56px');
    var post = el(box, 'right:48px;top:0;font:700 40px/140px Inter;color:#1f8fff', 'Post');
    var txt = el(box, 'left:56px;top:0');
    var sent = el(r, 'left:250px;top:520px;width:580px;text-align:center;border-radius:50px;background:linear-gradient(90deg,#7b2ff7,#d6249f);padding:26px;font:700 40px Inter', 'Here are the sources ✓');
    var fol = el(r, 'left:370px;top:650px;width:340px;text-align:center;border-radius:40px;background:' + A + ';color:#06251a;padding:20px;font:800 40px Sora', 'Follow');
    return function (t) {
      var at = c.cue('muse') - .2; txt.textContent = F.type('MUSE', t, at, 9) + (t < at + .5 ? '|' : '');
      post.style.opacity = t > at + .5 ? 1 : .4; F.pop(sent, t, at + 1); F.pop(fol, t, Math.min(c.cue('follow') || 3.5, (c.cue('sources') || 3) + .9)); F.pop(logo, t, -.3);
    };
  };
})();
