/* GTA 6 vs Avengers — deterministic overlay layer. Every value is a pure function of t (window.__seek).
   Rendered with a transparent background and composited over the graded clips by tools/assemble.py. */
(function () {
  var TM = window.TM, DUR = TM.dur, st = document.getElementById('stage');
  var LN = {}; TM.lines.forEach(function (l) { LN[l.id] = l; });
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function lin(t, a, b) { return clamp((t - a) / (b - a), 0, 1); }
  function eo(x) { return 1 - Math.pow(1 - x, 3); }
  function back(x) { var c = 1.7; x = x - 1; return 1 + (c + 1) * x * x * x + c * x * x; }
  function pop(t, t0, d) { var u = lin(t, t0, t0 + (d || .32)); return u <= 0 ? 0 : (u >= 1 ? 1 : back(u)); }
  // cue: time of the first spoken (tts) token in line `id` containing `sub` (k-th match); falls back to the display tokens, then the line start
  var MISS = window.__miss = [];
  function CUE(id, sub, k) {
    var l = LN[id], n = 0, i; k = k || 0;
    for (i = 0; i < l.tts.length; i++) if (l.tts[i][0].indexOf(sub) >= 0) { if (n++ === k) return l.tts[i][1]; }
    n = 0; for (i = 0; i < l.tok.length; i++) if (l.tok[i][0].indexOf(sub) >= 0) { if (n++ === k) return l.tok[i][1]; }
    MISS.push(id + ':' + sub); return l.start;
  }
  function E(css, cls, html) { var d = document.createElement('div'); d.className = 'abs ' + (cls || ''); d.style.cssText = css; if (html != null) d.innerHTML = html; st.appendChild(d); return d; }
  function show(el, o, x, y, s) { el.style.opacity = o; el.style.display = o > .002 ? 'block' : 'none'; el.style.transform = 'translate(' + (x || 0) + 'px,' + (y || 0) + 'px) scale(' + (s == null ? 1 : s) + ')'; }
  function win(t, a, b, fi, fo) { return Math.min(lin(t, a, a + (fi || .25)), 1 - lin(t, b - (fo || .25), b)); }
  var B = { hook: 0, stakes: LN.L2.start - .15, a: LN.L5.start - .15, b: LN.L8.start - .15, c: LN.L12.start + 1.45, pay: LN.L14.start - .15 };
  var GOLD = 'var(--gold)', VIO = 'var(--vio)', COR = 'var(--coral)';

  // ---------- persistent: AI-video honesty tag + captions
  var tagAI = E('left:150px;top:168px;', 'tag ol', 'AI वीडियो · प्रतीकात्मक दृश्य');
  var topS = E('left:0;top:0;width:1080px;height:780px;background:linear-gradient(rgba(4,3,8,.62),rgba(4,3,8,.45) 60%,rgba(4,3,8,0));', '', '');
  var cap = E('', 't ol dv', ''); cap.id = 'cap'; cap.style.zIndex = 20; tagAI.style.zIndex = 20;
  var capKey = '';

  // ---------- HOOK
  var hk1 = E('left:150px;top:300px;width:768px;text-align:center;font-size:66px;', 't ol dv', 'एक दिन में');
  var hkN = E('left:150px;top:390px;width:768px;text-align:center;font-size:168px;color:var(--gold);', 't big ol', '');
  var hkS = E('left:150px;top:590px;width:768px;text-align:center;font-size:34px;color:var(--mute);', 't olt dv', 'एक गेम · पहला दिन · स्रोत: Take-Two');

  // ---------- STAKES
  var skChip = E('left:150px;top:290px;color:var(--gold);', 't chip ol dv', 'GTA 6 · 19 नवंबर 2026');
  var skN = E('left:150px;top:400px;width:768px;text-align:center;font-size:132px;color:var(--off);', 't big ol', '');
  var skL = E('left:150px;top:560px;width:768px;text-align:center;font-size:42px;', 't ol dv', 'कॉपियाँ — लॉन्च से पहले ही बिक गईं');
  var skR = E('left:150px;top:650px;width:768px;text-align:center;', '', '<span class="t chip ol dv" style="position:relative;color:var(--coral)">अब तक का सबसे बड़ा लॉन्च</span>');

  // ---------- BEAT A
  var aL = E('left:150px;top:300px;width:768px;text-align:center;font-size:60px;', 't ol dv', 'पहले दिन की कमाई');
  var aN = E('left:150px;top:385px;width:768px;text-align:center;font-size:176px;color:var(--gold);', 't big ol', '$3.79 अरब');
  var aT = E('left:150px;top:600px;width:768px;text-align:center;font-size:36px;color:var(--gold2);', 't olt dv', 'Take-Two का अपना अनुमान · 20 नवंबर 2026');
  var aC1 = E('left:170px;top:700px;color:var(--off);', 't chip ol dv', 'किसी फिल्म ने नहीं ✕');
  var aC2 = E('left:520px;top:700px;color:var(--off);', 't chip ol dv', 'किसी खेल ने नहीं ✕');

  // ---------- BEAT B : to-scale panel
  var bNS = E('left:150px;top:230px;width:768px;text-align:center;font-size:34px;color:var(--off);', 't olt dv', 'वीडियो के सिक्के पैमाने पर नहीं · नीचे के बार पैमाने पर हैं');
  var PX = 150;                // px per 1 billion dollars (one scale for every bar in the panel)
  var PT = 470, BASE = 690;    // panel top; bar baseline inside the panel
  var scrim = E('left:0;top:0;width:1080px;height:1920px;background:rgba(6,5,12,.62);', '', '');
  var panel = E('', ''); panel.id = 'panel';
  var pIn = function (css, cls, html) { var d = E(css, cls, html); panel.appendChild(d); return d; };
  var barE = pIn('left:100px;width:180px;background:linear-gradient(180deg,#b9adff,#6f5ce6);', 'bar');
  var g2 = pIn('left:100px;width:180px;background:rgba(157,140,255,.30);border:3px dashed #b9adff;box-sizing:border-box;', 'bar');
  var g3 = pIn('left:100px;width:180px;background:rgba(157,140,255,.30);border:3px dashed #b9adff;box-sizing:border-box;', 'bar');
  var barG = pIn('left:380px;width:180px;background:linear-gradient(180deg,#ffe39a,#e09a12);', 'bar');
  var vE = pIn('left:40px;width:300px;font-size:50px;color:#c9bfff;', 't big olt', '');
  var vG = pIn('left:320px;width:300px;font-size:50px;color:var(--gold);', 't big olt', '$3.79 अरब');
  var nE = pIn('left:30px;top:' + (BASE + 14) + 'px;width:320px;color:#c9bfff;', 't lbl olt dv', '');
  var nG = pIn('left:320px;top:' + (BASE + 14) + 'px;width:300px;color:var(--gold2);', 't lbl olt dv', 'GTA 6<br>सिर्फ़ एक दिन');
  var brk = pIn('left:572px;width:16px;border:4px solid #ff5a6e;border-left:none;border-radius:0 8px 8px 0;box-sizing:border-box;', '');
  var gapL = pIn('left:596px;width:170px;font-size:40px;color:var(--coral);line-height:1.05;', 't big olt', '+$85<br>करोड़');
  var gapR = pIn('left:596px;width:170px;font-size:44px;color:var(--off);', 't big olt', '1.29×');
  var x3 = pIn('left:20px;width:340px;text-align:center;font-size:64px;color:var(--coral);', 't big olt', '3.13×');
  var tk = [1, 2, 3].map(function (i) { return pIn('left:292px;width:70px;font-size:30px;color:#c9bfff;', 't big olt', i + '×'); });
  var foot = pIn('left:0;top:' + (BASE + 96) + 'px;width:768px;text-align:center;font-size:24px;color:var(--mute);', 't dv', 'सभी बार एक ही पैमाने पर · स्रोत: Take-Two, Box Office Mojo');
  function bar(el, h) { el.style.height = Math.max(0, h) + 'px'; el.style.bottom = (820 - BASE) + 'px'; }

  // ---------- BEAT C
  var cC1 = E('left:150px;top:270px;color:var(--gold);', 't chip ol dv', 'GTA 6 · 1 दिन');
  var cC2 = E('left:520px;top:270px;color:#c9bfff;', 't chip ol dv', 'Endgame · पूरी ज़िंदगी');
  var cVs = E('left:150px;top:350px;width:768px;text-align:center;font-size:40px;color:var(--mute);', 't olt dv', '$3.79 अरब  &gt;  $2.94 अरब');
  var cL = E('left:150px;top:420px;width:768px;text-align:center;font-size:76px;', 't big ol', 'आज गेम, फिल्म से बड़ा है');

  // ---------- PAYOFF : honesty, send, end card
  var pH = E('left:150px;top:250px;width:768px;text-align:center;font-size:54px;color:var(--gold);', 't big ol', 'एक सच');
  var pH2 = E('left:150px;top:330px;width:768px;text-align:center;font-size:42px;', 't ol dv', '$3.79 अरब = Take-Two का अपना अनुमान');
  var pH3 = E('left:150px;top:400px;width:768px;text-align:center;font-size:36px;color:var(--mute);', 't olt dv', 'स्वतंत्र अनुमान (Sensor Tower): ~$2.36 अरब<br>ये बिक्री है, मुनाफ़ा नहीं');
  var pS = E('left:150px;top:250px;width:768px;text-align:center;font-size:56px;', 't big ol', 'गेम सिर्फ़ टाइम-पास नहीं है');
  var pSend = E('left:150px;top:340px;width:768px;text-align:center;', '', '<span class="t chip ol dv" style="position:relative;color:var(--gold)">➤ उस दोस्त को भेजो</span>');
  var pQ = E('left:150px;top:430px;width:768px;text-align:center;font-size:48px;color:var(--gold2);background:rgba(8,7,14,.74);border-radius:22px;padding:8px 0 14px;', 't big ol', 'अगला रिकॉर्ड कौन तोड़ेगा?');
  var pPlate = E('left:150px;top:236px;width:768px;height:292px;border-radius:26px;background:rgba(8,7,14,.74);', '', '');
  [pH, pH2, pH3, pS, pSend, pQ].forEach(function (el) { st.appendChild(el); });
  var endc = E('left:150px;top:180px;width:768px;height:250px;border-radius:26px;background:rgba(8,7,14,.9);box-shadow:0 0 0 2px rgba(180,240,0,.35) inset;', '',
    '<img src="profile.jpg" style="position:absolute;left:34px;top:18px;width:200px;height:200px;border-radius:50%;box-shadow:0 0 0 6px #0b0913,0 0 0 11px #b4f000,0 10px 30px rgba(0,0,0,.6)">' +
    '<div class="t big ol" style="position:absolute;left:262px;top:40px;font-size:66px;color:#f3f0e8">nerdlogic.co</div>' +
    '<div class="t ol" style="position:absolute;left:264px;top:136px;font-family:Inter;font-weight:800;font-size:31px;letter-spacing:.02em;white-space:nowrap;color:#b4f000">LIKE · SHARE · SUBSCRIBE</div>' +
    '<div class="t" style="position:absolute;left:264px;top:196px;font-family:NotoDeva,Inter;font-weight:600;font-size:27px;color:rgba(243,240,232,.78)">AI वीडियो · AI क्लोन आवाज़</div>');

  function capAt(t) {
    var best = null;
    TM.lines.forEach(function (l) { if (t >= l.start - .15 && t <= l.end + .45) best = l; });
    if (!best) { cap.style.display = 'none'; return; }
    var html = best.tok.map(function (w) { var on = t >= w[1] && t < w[2] + .06; return '<span class="w' + (on ? ' on' : '') + '">' + w[0] + '</span>'; }).join(' ');
    if (html !== capKey) { cap.innerHTML = html; capKey = html; }
    cap.style.fontSize = best.text.length > 64 ? '35px' : '40px';
    var o = Math.min(best.id === 'L1' ? 1 : lin(t, best.start - .15, best.start + .05), 1 - lin(t, best.end + .25, best.end + .45));
    show(cap, o);
  }
  function fmt(x, d) { return x.toFixed(d); }

  window.__seek = function (t) {
    // HOOK: odometer from frame 0, lands on "उनासी"
    var tN = CUE('L1', 'उनासी') + .25, wH = t < B.stakes ? 1 : 0;   // hard out on the clip cut (no fade over the coins)
    var u = eo(lin(t, 0, tN)); hkN.textContent = '$' + fmt(3.79 * (.26 + .74 * u), 2) + ' अरब';
    var slam = t < tN ? 1 : 1 + .14 * Math.exp(-(t - tN) * 9) * Math.cos((t - tN) * 30);
    show(hk1, wH); show(hkN, wH, 0, 0, slam); show(hkS, wH * lin(t, tN, tN + .3));
    // STAKES
    var wS = win(t, B.stakes, B.a, .2, .25);
    show(skChip, wS * pop(t, CUE('L2', 'उन्नीस') - .1), 0, 0, pop(t, CUE('L2', 'उन्नीस') - .1));
    var t3a = LN.L3.start, t3b = CUE('L3', 'पच्चीस') + .3; var u3 = eo(lin(t, t3a, t3b));
    skN.textContent = fmt(3.25 * u3, 2) + ' करोड़'; show(skN, wS * lin(t, t3a - .1, t3a + .15)); show(skL, wS * lin(t, t3b - .2, t3b + .2));
    show(skR, wS * pop(t, CUE('L4', 'सबसे')), 0, 0, pop(t, CUE('L4', 'सबसे')));
    // BEAT A
    var wA = win(t, B.a, B.b, .2, .25), tA = CUE('L5', 'उनासी') + .1;
    show(aL, wA); var pa = pop(t, tA, .38); show(aN, wA * lin(t, tA - .05, tA + .08), 0, 0, .55 + .45 * pa);
    show(aT, wA * pop(t, CUE('L6', 'टेक')), 0, 0, 1);
    show(aC1, wA * pop(t, CUE('L7', 'फिल्म')), 0, 0, pop(t, CUE('L7', 'फिल्म')));
    show(aC2, wA * pop(t, CUE('L7', 'खेल')), 0, 0, pop(t, CUE('L7', 'खेल')));
    // BEAT B
    var wB = win(t, B.b, B.c, .25, .04), tP = LN.L8.start + .55;
    show(bNS, wB * lin(t, B.b, B.b + .3));
    show(scrim, wB * lin(t, tP - .2, tP + .35)); var pO = wB * lin(t, tP, tP + .35); show(panel, pO, 0, 30 * (1 - eo(lin(t, tP, tP + .35))));
    var tE = CUE('L9', 'चौरानवे'), tE0 = LN.L9.start;
    var hE = 2.94 * PX * eo(lin(t, tE0, tE + .3));
    var tW = CUE('L11', 'वीकेंड'), tW1 = tW + .6; var hW = 1.209 * PX;
    if (t > tW) hE = hE + (hW - hE) * eo(lin(t, tW, tW1));
    bar(barE, hE); nE.innerHTML = t < tW + .3 ? 'Endgame<br>पूरी ज़िंदगी' : 'Endgame<br>पहला वीकेंड';
    var eVal = t < tW + .3 ? '$' + fmt(2.94 * eo(lin(t, tE0, tE + .3)), 2) + ' अरब' : '$1.21 अरब';
    vE.textContent = eVal; vE.style.top = (BASE - hE - 66) + 'px'; vE.style.textAlign = 'center';
    show(vE, lin(t, tE0, tE0 + .2) * (t < tW + .9 ? 1 : 1 - lin(t, CUE('L11', 'तीन') - .2, CUE('L11', 'तीन'))));
    show(nE, lin(t, LN.L8.start + .6, LN.L8.start + .9));
    var tG0 = LN.L10.start, tG1 = CUE('L10', 'पचासी') + .2, hG = 3.79 * PX * eo(lin(t, tG0, tG1));
    bar(barG, hG); vG.style.top = (BASE - hG - 66) + 'px'; vG.style.textAlign = 'center';
    vG.textContent = '$' + fmt(3.79 * eo(lin(t, tG0, tG1)), 2) + ' अरब';
    show(vG, lin(t, tG0, tG0 + .2)); show(nG, lin(t, tG0, tG0 + .25));
    var tGap = CUE('L10', 'पचासी'), gp = pop(t, tGap);
    var gapTop = BASE - 3.79 * PX, gapH = (3.79 - 2.94) * PX;
    brk.style.top = gapTop + 'px'; brk.style.height = gapH + 'px'; gapL.style.top = (gapTop - 6) + 'px'; gapR.style.top = (gapTop + gapH + 8) + 'px';
    var gapOut = 1 - lin(t, tW, tW + .4);
    show(brk, lin(t, tGap - .1, tGap + .15) * gapOut); show(gapL, gp * gapOut, 0, 0, gp); show(gapR, lin(t, tGap + .35, tGap + .6) * gapOut);
    // 3.13x : three opening-weekend blocks stack beside the GTA 6 bar
    var tT = CUE('L11', 'तीन'), tG = CUE('L11', 'गुना');
    var p2 = pop(t, tT - .05, .3), p3 = pop(t, tT + .3, .3);
    g2.style.height = hW + 'px'; g2.style.bottom = (820 - BASE + hW) + 'px'; g3.style.height = hW + 'px'; g3.style.bottom = (820 - BASE + 2 * hW) + 'px';
    show(g2, lin(t, tT - .05, tT + .1), 0, -40 * (1 - p2)); show(g3, lin(t, tT + .3, tT + .45), 0, -40 * (1 - p3));
    tk.forEach(function (el, i) { el.style.top = (BASE - (i + .5) * hW - 18) + 'px'; show(el, lin(t, tT - .3 + i * .35, tT - .1 + i * .35)); });
    x3.style.top = (BASE - 3 * hW - 84) + 'px'; var px3 = pop(t, tG); show(x3, px3 > 0 ? 1 : 0, 0, 0, px3);
    // BEAT C
    var wC = win(t, B.c, B.pay, .25, .25);
    show(cC1, wC * pop(t, CUE('L12', 'गेम')), 0, 0, pop(t, CUE('L12', 'गेम')));
    show(cC2, wC * pop(t, CUE('L12', 'हॉलीवुड')), 0, 0, pop(t, CUE('L12', 'हॉलीवुड')));
    show(cVs, wC * lin(t, CUE('L12', 'पीछे'), CUE('L12', 'पीछे') + .3));
    show(cL, wC * pop(t, LN.L13.start, .4), 0, 0, .7 + .3 * pop(t, LN.L13.start, .4));
    // PAYOFF
    var tS = LN.L15.start + 1.4, wP = win(t, B.pay, tS, .25, .3);
    show(pH, wP * pop(t, LN.L14.start), 0, 0, pop(t, LN.L14.start)); show(pH2, wP * lin(t, LN.L14.start + .5, LN.L14.start + .8));
    show(pH3, wP * lin(t, LN.L14.start + 1.0, LN.L14.start + 1.3));
    var wE = lin(t, tS + .1, tS + .4);
    show(pS, wE * pop(t, tS), 0, 0, pop(t, tS)); show(pSend, wE * pop(t, Math.max(tS, CUE('L15', 'भेजो'))), 0, 0, pop(t, Math.max(tS, CUE('L15', 'भेजो'))));
    var tQ = LN.L16.start, tC = Math.min(LN.L16.end + .3, DUR - 3.2), pc = pop(t, tC, .4), eOut = 1 - lin(t, tC - .3, tC);
    show(pS, wE * eOut * pop(t, tS), 0, 0, pop(t, tS)); show(pSend, wE * eOut * pop(t, Math.max(tS, CUE('L15', 'भेजो'))), 0, 0, pop(t, Math.max(tS, CUE('L15', 'भेजो'))));
    show(pPlate, Math.max(wP, wE * eOut));
    show(pQ, lin(t, tQ, tQ + .2), 0, 24 * eo(lin(t, tC - .3, tC)), .96 + .04 * Math.min(1, pop(t, tQ)));
    var pulse = t > tC + .5 ? 1 + .03 * Math.sin((t - tC) * 6.2) : 1;
    show(endc, lin(t, tC, tC + .25), 0, 0, (.96 + .04 * Math.min(1, pc)) * pulse);
    show(tagAI, 1 - lin(t, tC - .3, tC)); var pOt = wB * lin(t, tP - .2, tP + .35); show(topS, Math.max(0, 1 - pOt));
    capAt(t);
  };
  // sound events, same cue times as the picture (dumped by tools/events.mjs for audio_mix.py)
  window.EV = [
    [0, 'cut_hit_sub'], [0, 'pro_shimmer_m2'], [0.05, 'pro_riser_nblips'], [CUE('L1', 'उनासी') + .25, 'pro_impact_short'],
    [CUE('L2', 'उन्नीस') - .1, 'pro_pop_in_round'], [CUE('L3', 'पच्चीस') + .3, 'cut_hit_punch'], [CUE('L4', 'सबसे'), 'pro_pop_in_round'],
    [CUE('L5', 'उनासी') + .1, 'pro_impact_short'], [CUE('L5', 'उनासी') + .1, 'pro_shimmer_m2'], [CUE('L6', 'टेक'), 'pro_pop_in_round'],
    [CUE('L7', 'फिल्म'), 'pro_pop_thup'], [CUE('L7', 'खेल'), 'pro_pop_thup'],
    [LN.L8.start + .55, 'pro_whoosh_big_swell'], [LN.L9.start, 'pro_riser_roll'], [LN.L10.start, 'pro_riser_roll'], [CUE('L10', 'पचासी'), 'cut_hit_punch'],
    [CUE('L11', 'वीकेंड'), 'pro_pop_in_round'], [CUE('L11', 'गुना'), 'cut_hit_punch'],
    [CUE('L12', 'गेम'), 'pro_pop_in_round'], [CUE('L12', 'हॉलीवुड'), 'pro_pop_in_round'], [LN.L13.start, 'pro_whoosh_big_swell'],
    [LN.L14.start, 'notify_mid_wood'], [Math.max(LN.L15.start + 1.4, CUE('L15', 'भेजो')), 'pro_pop_in_round'], [Math.min(LN.L16.end + .3, DUR - 3.2), 'pro_logo_sting_swell_sting'], [DUR - 1.0, 'cut_hit_sub'], [DUR - 1.0, 'pro_impact_short']
  ];
  window.__reelDurationSec = DUR;
  window.__ready = false;
  Promise.all(['700 40px NotoDeva', '600 40px NotoDeva', '800 40px "Baloo 2"', '800 40px Inter', '700 40px Inter', '600 40px Inter'].map(function (f) { return document.fonts.load(f, 'अब GTA 6 $3.79'); }))
    .then(function () { return document.fonts.ready; }).catch(function () { }).then(function () { window.__seek(0); window.__ready = true; });
})();
