/* Bumrah ki ball — 0.5 second. Sports-telestrator explainer drawn on real, openly licensed photos.
   Everything on screen is a pure function of t (window.__seek). Canvas 1080x1920, 30 fps render. */
(function () {
  const W = 1080, H = 1920, cv = document.getElementById('c'), C = cv.getContext('2d');
  const OR = '#FF7A1A', CY = '#5CE1FF', RD = '#FF2E63', CH = '#F4F1E8', INK = '#0B0F16', LIME = '#B4F000', MUTE = 'rgba(244,241,232,.62)';
  const DEV = '"Khand", sans-serif', NUM = '"Barlow", "Khand", sans-serif', MONO = '"Plex", monospace';
  const TM = window.TIMING, GS = {}; TM.groups.forEach(g => GS[g.id] = g);
  const DUR = TM.dur || 60;
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, u) => a + (b - a) * u;
  const ss = u => { u = cl(u); return u * u * (3 - 2 * u); }, eo = u => 1 - Math.pow(1 - cl(u), 3), eio = u => { u = cl(u); return u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; };
  const back = u => { u = cl(u); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(u - 1, 3) + c1 * Math.pow(u - 1, 2); };
  const g = id => GS[id], gs = id => GS[id].start, ge = id => GS[id].end;
  const wt = (id, i) => { const w = GS[id].words; return w[Math.max(0, Math.min(w.length - 1, i < 0 ? w.length + i : i))][1]; };
  // images
  const IM = {}; ['trent', 'bumrah', 'pitch', 'ball', 'profile'].forEach(k => { const i = new Image(); i.src = 'img/' + k + '.jpg'; IM[k] = i; });
  let BOX = [];
  const reg = (k, x, y, w, h, kind) => BOX.push({ k, x: Math.round(x), y: Math.round(y), w: Math.round(w), h: Math.round(h), kind: kind || 'text' });

  // ---------- picture ----------
  // camera: source point (x,y) at screen centre, zoom z relative to "cover" scale. returns mapper source->screen
  function photo(img, cam, opt = {}) {
    const iw = img.naturalWidth, ih = img.naturalHeight, base = Math.max(W / iw, H / ih), s = base * cam.z;
    let ox = (opt.cx || 540) - cam.x * s, oy = (opt.cy || 960) - cam.y * s; if (!opt.free) { ox = Math.min(0, Math.max(W - iw * s, ox)); oy = Math.min(0, Math.max(H - ih * s, oy)); }   // the picture always covers the frame (no black bands)
    C.save(); if (opt.filter) C.filter = opt.filter; C.drawImage(img, ox, oy, iw * s, ih * s); C.restore();
    return { s, X: x => ox + x * s, Y: y => oy + y * s };
  }
  const camAt = (a, b, u) => ({ x: lerp(a.x, b.x, u), y: lerp(a.y, b.y, u), z: lerp(a.z, b.z, u) });
  function grade(sat = .9, dark = 0) {          // one grade for every photo: slightly cool shadows, vignette
    const v = C.createRadialGradient(540, 900, 380, 540, 960, 1250); v.addColorStop(0, 'rgba(5,8,14,0)'); v.addColorStop(1, 'rgba(5,8,14,.72)');
    C.fillStyle = v; C.fillRect(0, 0, W, H); if (dark) { C.fillStyle = `rgba(6,9,14,${dark})`; C.fillRect(0, 0, W, H); }
    const tb = C.createLinearGradient(0, 0, 0, 520); tb.addColorStop(0, 'rgba(5,8,14,.85)'); tb.addColorStop(1, 'rgba(5,8,14,0)'); C.fillStyle = tb; C.fillRect(0, 0, W, 520);
    const bb = C.createLinearGradient(0, 1180, 0, 1920); bb.addColorStop(0, 'rgba(5,8,14,0)'); bb.addColorStop(.35, 'rgba(5,8,14,.78)'); bb.addColorStop(1, 'rgba(5,8,14,.92)'); C.fillStyle = bb; C.fillRect(0, 1180, W, 740);
  }
  function board(t) {                             // analysis board: ink with a faint 60 px grid that slides slowly
    C.fillStyle = INK; C.fillRect(0, 0, W, H); C.strokeStyle = 'rgba(244,241,232,.055)'; C.lineWidth = 1.5; const off = (t * 12) % 60;
    C.beginPath(); for (let x = -60 + off; x < W + 60; x += 60) { C.moveTo(x, 0); C.lineTo(x, H); } for (let y = 0; y < H; y += 60) { C.moveTo(0, y); C.lineTo(W, y); } C.stroke();
    const v = C.createRadialGradient(540, 820, 200, 540, 900, 1200); v.addColorStop(0, 'rgba(255,122,26,.07)'); v.addColorStop(1, 'rgba(0,0,0,.45)'); C.fillStyle = v; C.fillRect(0, 0, W, H);
  }
  function flash(t, t0, a = .55) { const u = (t - t0) / .12; if (u >= 0 && u < 1) { C.fillStyle = `rgba(255,255,255,${a * (1 - u)})`; C.fillRect(0, 0, W, H); } }
  const punch = (t, t0) => { const u = (t - t0) / .35; return u < 0 ? 1 : 1 + .035 * (1 - eo(u)); };

  // ---------- marker drawing ----------
  function stroke(pts, u, col, w = 9, dash) {     // dark outline + glowing core + white highlight, drawn along its length
    if (u <= 0 || pts.length < 2) return; const L = [0]; for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
    const tot = L[L.length - 1] * cl(u), P = [pts[0]];
    for (let i = 1; i < pts.length; i++) { if (L[i] <= tot) P.push(pts[i]); else { const f = (tot - L[i - 1]) / (L[i] - L[i - 1]); P.push([lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f)]); break; } }
    const path = () => { C.beginPath(); C.moveTo(P[0][0], P[0][1]); for (let i = 1; i < P.length; i++) C.lineTo(P[i][0], P[i][1]); };
    C.save(); C.lineCap = 'round'; C.lineJoin = 'round'; if (dash) C.setLineDash(dash);
    path(); C.strokeStyle = 'rgba(0,0,0,.55)'; C.lineWidth = w + 6; C.stroke();
    path(); C.strokeStyle = col; C.lineWidth = w; C.shadowColor = col; C.shadowBlur = 18; C.stroke();
    C.shadowBlur = 0; path(); C.strokeStyle = 'rgba(255,255,255,.7)'; C.lineWidth = w * .28; C.stroke(); C.restore();
    return P[P.length - 1];
  }
  function arrowHead(p, q, col, sz = 30, a = 1) { const ang = Math.atan2(q[1] - p[1], q[0] - p[0]); C.save(); C.globalAlpha = a; C.translate(q[0], q[1]); C.rotate(ang); C.fillStyle = col; C.strokeStyle = 'rgba(0,0,0,.6)'; C.lineWidth = 4; C.beginPath(); C.moveTo(6, 0); C.lineTo(-sz, -sz * .55); C.lineTo(-sz * .7, 0); C.lineTo(-sz, sz * .55); C.closePath(); C.stroke(); C.fill(); C.restore(); }
  function ring(x, y, r, u, col, t) {             // perspective ellipse under the feet, drawn clockwise, dashed outer ring rotating
    if (u <= 0) return; C.save(); C.lineWidth = 7; C.strokeStyle = col; C.shadowColor = col; C.shadowBlur = 16;
    C.beginPath(); C.ellipse(x, y, r, r * .36, 0, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * cl(u)); C.stroke();
    C.setLineDash([14, 12]); C.lineDashOffset = -t * 60; C.lineWidth = 3; C.globalAlpha = .7 * cl(u * 2 - 1);
    C.beginPath(); C.ellipse(x, y, r * 1.28, r * 1.28 * .36, 0, 0, Math.PI * 2); C.stroke(); C.restore();
  }
  function circleMark(x, y, r, u, col, t) { if (u <= 0) return; C.save(); C.lineWidth = 7; C.strokeStyle = col; C.shadowColor = col; C.shadowBlur = 16; C.beginPath(); C.arc(x, y, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * cl(u)); C.stroke(); C.setLineDash([12, 10]); C.lineDashOffset = -t * 50; C.lineWidth = 3; C.globalAlpha = .6 * cl(u * 2 - 1); C.beginPath(); C.arc(x, y, r * 1.22, 0, Math.PI * 2); C.stroke(); C.restore(); }
  function ballDot(x, y, r = 13, glow = 1) { C.save(); C.shadowColor = OR; C.shadowBlur = 30 * glow; const gr = C.createRadialGradient(x - r * .35, y - r * .35, 1, x, y, r); gr.addColorStop(0, '#ffd2b0'); gr.addColorStop(.45, '#e0402a'); gr.addColorStop(1, '#7a1410'); C.fillStyle = gr; C.beginPath(); C.arc(x, y, r, 0, 7); C.fill(); C.restore(); }
  function comet(pts, glow) { for (let i = 0; i < pts.length - 1; i++) { const a = (i + 1) / pts.length; C.save(); C.globalAlpha = a * .8; C.strokeStyle = OR; C.lineCap = 'round'; C.lineWidth = 16 * a; C.shadowColor = OR; C.shadowBlur = 20; C.beginPath(); C.moveTo(pts[i][0], pts[i][1]); C.lineTo(pts[i + 1][0], pts[i + 1][1]); C.stroke(); C.restore(); } }

  // ---------- type ----------
  function txt(s, x, y, size, col, opt = {}) {
    C.save(); C.font = `${opt.w || 700} ${size}px ${opt.f || DEV}`; C.textAlign = opt.al || 'left'; C.textBaseline = 'alphabetic'; C.fillStyle = col;
    if (opt.shadow !== false) { C.shadowColor = 'rgba(0,0,0,.6)'; C.shadowBlur = 14; C.shadowOffsetY = 4; }
    if (opt.alpha != null) C.globalAlpha = opt.alpha; C.fillText(s, x, y); const m = C.measureText(s); C.restore();
    const w = m.width, x0 = opt.al === 'center' ? x - w / 2 : opt.al === 'right' ? x - w : x;
    if (opt.reg !== false && (opt.alpha == null || opt.alpha > .3)) reg(opt.k || s, x0, y - size * .9, w, size * 1.15, opt.kind);
    return w;
  }
  function measure(s, size, w = 700, f = DEV) { C.save(); C.font = `${w} ${size}px ${f}`; const m = C.measureText(s).width; C.restore(); return m; }
  // label card: dark card, coloured left bar, Devanagari main line + small mono line in the role colour
  function label(x, y, main, sub, col, u, opt = {}) {
    if (u <= 0) return; const a = cl(u * 1.6), sz = opt.size || 46, pad = 22, mw = measure(main, sz), sw = sub ? measure(sub, 22, 500, MONO) : 0;
    const w = Math.max(mw, sw) + pad * 2 + 10, h = sz * 1.12 + (sub ? 34 : 0) + 22; let x0 = opt.al === 'right' ? x - w : opt.al === 'center' ? x - w / 2 : x;
    const dx = (1 - eo(u * 1.4)) * -24; C.save(); C.globalAlpha = a; C.translate(dx, 0);
    C.fillStyle = 'rgba(8,11,16,.9)'; C.beginPath(); C.roundRect(x0, y, w, h, 6); C.fill(); C.fillStyle = col; C.fillRect(x0, y, 8, h);
    C.restore(); txt(main, x0 + pad + 10 + dx, y + 14 + sz * .92, sz, CH, { alpha: a, shadow: false, k: main, kind: 'card' });
    if (sub) txt(sub, x0 + pad + 10 + dx, y + 14 + sz * 1.12 + 22, 22, col, { f: MONO, w: 500, alpha: a, shadow: false, reg: false });
    reg('card:' + main, x0, y, w, h, 'card'); return { x: x0, y, w, h };
  }
  function tag(x, y, s, col, a = 1, al) {            // small honesty / source tag (mono, letter-spaced)
    if (a <= 0) return; C.save(); C.font = `500 28px ${MONO}`; const w = C.measureText(s).width + 30; const x0 = al === 'right' ? x - w : al === 'center' ? x - w / 2 : x;
    C.globalAlpha = a; C.fillStyle = 'rgba(8,11,16,.82)'; C.beginPath(); C.roundRect(x0, y, w, 48, 24); C.fill(); C.strokeStyle = col; C.lineWidth = 2; C.stroke();
    C.fillStyle = col; C.textBaseline = 'middle'; C.fillText(s, x0 + 15, y + 25); C.restore(); if (a > .3) reg('tag:' + s, x0, y, w, 48, 'tag');
  }
  // big number with a solid block behind the key word
  function bigNum(s, x, y, size, col, u, opt = {}) {
    if (u <= 0) return; const sc = opt.pop ? back(u) : 1; C.save(); C.translate(x, y); C.scale(sc, sc); C.font = `800 ${size}px ${NUM}`; C.textAlign = opt.al || 'center'; C.globalAlpha = cl(u * 2);
    C.shadowColor = col; C.shadowBlur = 30; C.fillStyle = col; C.fillText(s, 0, 0); C.shadowBlur = 0; C.fillStyle = 'rgba(255,255,255,.18)'; C.fillText(s, 0, -3); const w = C.measureText(s).width; C.restore();
    const x0 = opt.al === 'left' ? x : opt.al === 'right' ? x - w : x - w / 2; if (u > .3) reg('num:' + s, x0, y - size * .78, w, size * .8, 'num');
  }
  // ---------- packaging ----------
  function bug(t, mode, mcol) {                      // corner bug, top-left inside the safe zone, every frame
    C.save(); C.fillStyle = 'rgba(8,11,16,.88)'; C.beginPath(); C.roundRect(150, 150, 330, 82, 8); C.fill(); C.fillStyle = OR; C.fillRect(150, 150, 330, 8);
    C.restore(); txt('खेल का विज्ञान', 172, 205, 40, CH, { shadow: false, k: 'bug' });
    C.save(); C.fillStyle = mcol; C.beginPath(); C.arc(395, 190, 7, 0, 7); C.globalAlpha = .55 + .45 * Math.abs(Math.sin(t * 3)); C.fill(); C.restore();
    C.save(); C.font = `500 20px ${MONO}`; C.fillStyle = mcol; C.fillText(mode, 408, 197); C.restore();
  }
  function clockHUD(val, a, col = OR, lab = 'TIME') {  // source-style stopwatch readout, top right inside the safe zone
    if (a <= 0) return; C.save(); C.globalAlpha = a; C.fillStyle = 'rgba(8,11,16,.88)'; C.beginPath(); C.roundRect(640, 150, 278, 82, 8); C.fill(); C.strokeStyle = col; C.lineWidth = 3; C.stroke();
    C.font = `500 18px ${MONO}`; C.fillStyle = MUTE; C.fillText(lab, 660, 176); C.font = `800 50px ${NUM}`; C.fillStyle = col; C.textAlign = 'right'; C.fillText(val, 900, 222); C.restore(); reg('clock', 640, 150, 278, 82, 'card');
  }
  function credit(s, a = 1) { tag(540, 1262, s, 'rgba(244,241,232,.75)', a * .95, 'center'); }

  // ---------- captions (script text, exactly as proofread; 54 px, 48 px for long pages) ----------
  const PAGES = [];
  function buildPages() {
    TM.groups.forEach(gr => {
      let cur = [];
      const flush = () => { if (cur.length) PAGES.push({ g: gr.id, words: cur, t0: cur[0][1], t1: cur[cur.length - 1][2] }); cur = []; };
      gr.words.forEach((w, i) => {
        const trial = cur.concat([w]); const lines = wrap(trial.map(x => x[0]), 54);
        if (lines.length > 2) { flush(); cur = [w]; } else cur = trial;
        if (/[।?!]$/.test(w[0]) && i < gr.words.length - 1) flush();
      }); flush();
    });
    PAGES.forEach((p, i) => { p.size = wrap(p.words.map(x => x[0]), 54).length > 2 ? 48 : 54; p.show0 = i && PAGES[i - 1].g === p.g ? p.t0 : Math.min(p.t0, g(p.g).start); p.show1 = i < PAGES.length - 1 ? (PAGES[i + 1].g === p.g ? PAGES[i + 1].t0 : Math.min(p.t1 + .45, PAGES[i + 1].t0)) : p.t1 + .6; });
  }
  function wrap(ws, size) { const lines = []; let cur = ''; ws.forEach(w => { const tr = cur ? cur + ' ' + w : w; if (measure(tr, size, 600) > 760 && cur) { lines.push(cur); cur = w; } else cur = tr; }); if (cur) lines.push(cur); return lines; }
  function captions(t) {
    const p = PAGES.find(p => t >= p.show0 && t < p.show1); if (!p) return; const size = p.size, ws = p.words; let lines = [[]], cur = '';
    ws.forEach(w => { const tr = cur ? cur + ' ' + w[0] : w[0]; if (measure(tr, size, 600) > 760 && cur) { lines.push([w]); cur = w[0]; } else { lines[lines.length - 1].push(w); cur = tr; } });
    const lh = size * 1.32, y0 = 1388 - (lines.length - 1) * lh / 2 + size * .35;
    lines.forEach((ln, li) => {
      const full = ln.map(w => w[0]).join(' '), fw = measure(full, size, 600); let x = 540 - fw / 2; const y = y0 + li * lh;
      ln.forEach(w => {
        const on = t >= w[1] - .02 && t < w[2] + .05, said = t >= w[1]; const ww = measure(w[0], size, 600);
        C.save(); C.font = `600 ${size}px ${DEV}`; C.shadowColor = 'rgba(0,0,0,.85)'; C.shadowBlur = 16; C.shadowOffsetY = 3; C.fillStyle = on ? OR : said ? '#F1F3F8' : 'rgba(241,243,248,.78)';
        C.fillText(w[0], x, y); C.restore(); x += ww + measure(' ', size, 600);
      });
      reg('caption', 540 - fw / 2, y - size * .95, fw, size * 1.25, 'caption');
    });
  }

  // ---------- geometry from the real photos (source pixels, measured on the 1920-wide copies) ----------
  const TB = { rel: [1716, 430], ball: [1267, 472], bat: [812, 772], batFeet: [818, 880], batStumps: [691, 852], bowlStumps: [1884, 515], bowler: [1714, 440], bowlerFeet: [1700, 560], keeper: [584, 830], bowlArm: [1745, 352] };
  const PT = { near: [969, 2114], far: [943, 812], nearTop: [969, 880], farTop: [943, 330] };
  // the ball's path on the Trent Bridge photo: release -> bounce -> bat (flat projection is enough at this size)
  const bounce = [1020, 700];
  function ballPath(u) { // u 0..1 along the delivery, slight arc to the bounce then up to the bat
    const a = TB.rel, b = bounce, c = [838, 760]; if (u < .78) { const v = u / .78; return [lerp(a[0], b[0], v), lerp(a[1], b[1], v) + Math.sin(v * Math.PI) * -18]; } const v = (u - .78) / .22; return [lerp(b[0], c[0], v), lerp(b[1], c[1], v) - Math.sin(v * Math.PI) * 30]; }

  // ---------- shots ----------
  // each shot: [startTime(fn), draw(t, lt)] ; the shot list is built from real word times
  const S = [];
  function shot(t0, fn) { S.push({ t0, fn }); }
  function setup() {
    const T1 = 0, D = .517;   // hook: the delivery plays at 1x from frame 0
    // S1 hook — full-bleed, ball released at frame 0, clock counts to 0.517, freeze on the bat
    const hook = (t, loop) => {
      const play = cl(t / D), fr = t >= D; const cam = camAt({ x: 1560, y: 560, z: 1.0 }, { x: 980, y: 700, z: 1.06 }, eio(cl(t / .62)));
      const z = punch(t, D); const m = photo(IM.trent, { x: cam.x, y: cam.y, z: cam.z * z }, { filter: fr ? 'saturate(.62) contrast(1.05)' : 'saturate(.95)' }); grade(.9, fr ? .12 : 0);
      const tr = []; for (let k = 12; k >= 0; k--) { const p = ballPath(cl(play - k * .012)); tr.push([m.X(p[0]), m.Y(p[1])]); }
      comet(tr); const bp = ballPath(play); ballDot(m.X(bp[0]), m.Y(bp[1]), 13 * m.s / 1.56);
      if (fr) { stroke([[m.X(TB.rel[0]), m.Y(TB.rel[1])], [m.X(bounce[0]), m.Y(bounce[1])], [m.X(838), m.Y(760)]], cl((t - D - .1) / .5), OR, 8, [18, 14]); ring(m.X(TB.batFeet[0]), m.Y(TB.batFeet[1]), 70 * m.s / 1.56, cl((t - D - .25) / .5), CY, t); }
      flash(t, D);
      bigNum('0.52', 470, 560, 210, OR, 1, {}); txt('सेकंड', 690, 560, 86, CH, { k: 'hook-sec' });
      txt('पूरी पिच, 140 km/h पर', 540, 650, 44, CH, { al: 'center', k: 'hook-sub' });
      if (!loop) clockHUD(Math.min(t, D).toFixed(3) + ' s', 1, OR, fr ? '❚❚ FREEZE' : '▶ 1×');
      if (fr && !loop) label(160, 1020, 'बल्लेबाज़', 'BATTER · DECIDES IN 0.5 s', CY, cl((t - D - .45) / .5));
      if (!loop) tag(918, 1180, 'फ़ोटो: IND v ENG, ट्रेंट ब्रिज 2018 · CC BY 2.0', 'rgba(244,241,232,.75)', 1, 'right');
      bug(t, loop ? 'END' : fr ? 'ANALYSIS' : 'LIVE', loop ? LIME : fr ? OR : RD);
    };
    shot(0, (t) => hook(t, false));
    // loop echo: the opening delivery plays again (frame-0 look), twice, under a compact follow card
    shot(wt('g13', 15) - .1, (t, lt) => { hook(lt % 2.4, true); endBar(t, lt); });
    // second beat of the hook: freeze held, the gap between release and bat measured on the picture
    shot(wt('g1', 4) - .05, (t, lt) => {
      const m = pitchCard(600, 'saturate(.7) contrast(1.05)');
      const A = [m.X(TB.rel[0]), m.Y(TB.rel[1])], B = [m.X(838), m.Y(760)];
      stroke([A, [m.X(bounce[0]), m.Y(bounce[1])], B], cl(lt / .5), OR, 7, [16, 12]); ballDot(A[0], A[1], 10, .6);
      circleMark(A[0], A[1], 34, ss(lt / .4), OR, t); label(918, 430, 'गेंद छूटी', 'RELEASE · 0.000 s', OR, cl(lt / .5), { al: 'right', size: 40 });
      ring(m.X(TB.batFeet[0]), m.Y(TB.batFeet[1]), 52, 1, CY, t); label(150, m.bottom + 24, 'बल्ले तक', 'BAT · 0.517 s', CY, cl((lt - .35) / .5), { size: 40 });
      clockHUD('0.517 s', 1, OR, '❚❚ FREEZE'); bug(t, 'ANALYSIS', OR); flash(t, wt('g1', 4) - .05, .35);
    });
    // S2 — Bumrah returns (portrait, Ken Burns) then the fixture
    shot(gs('g2') - .05, (t, lt) => {
      photo(IM.bumrah, camAt({ x: 960, y: 1050, z: 1.0 }, { x: 960, y: 980, z: 1.1 }, ss(lt / 4)), { filter: 'saturate(.92)' }); grade(.9, .05);
      label(160, 980, 'जसप्रीत बुमराह', 'JASPRIT BUMRAH · INDIA', OR, cl(lt / .5), { size: 52 });
      credit('फ़ोटो: प्रधानमंत्री कार्यालय (GODL-India) · 2024', cl(lt / .4)); bug(t, 'NEWS', CY);
    });
    shot(wt('g2', 5) - .1, (t, lt) => {
      photo(IM.bumrah, { x: 960, y: 900, z: 1.18 + lt * .02 }, { filter: 'blur(14px) saturate(.7) brightness(.55)' }); grade(.9, .15);
      const u = cl(lt / .5); C.save(); C.globalAlpha = u; C.fillStyle = 'rgba(8,11,16,.92)'; C.beginPath(); C.roundRect(170, 520, 740, 560, 10); C.fill(); C.fillStyle = OR; C.fillRect(170, 520, 740, 10); C.restore(); reg('fixture', 170, 520, 740, 560, 'card');
      txt('भारत बनाम श्रीलंका · वनडे', 540, 610, 52, CH, { al: 'center', alpha: u });
      const D3 = [['13', 'दिसंबर', 'विशाखापत्तनम'], ['16', 'दिसंबर', 'बेंगलुरु'], ['19', 'दिसंबर', 'अहमदाबाद']];
      D3.forEach((d, i) => { const v = cl((lt - .25 - i * .22) / .4), x = 300 + i * 240; if (v <= 0) return; const sc = back(v); C.save(); C.translate(x, 800); C.scale(sc, sc); C.fillStyle = i ? 'rgba(244,241,232,.08)' : 'rgba(255,122,26,.18)'; C.strokeStyle = i ? 'rgba(244,241,232,.35)' : OR; C.lineWidth = 3; C.beginPath(); C.roundRect(-100, -120, 200, 250, 10); C.fill(); C.stroke(); C.restore();
        bigNum(d[0], x, 800, 110, i ? CH : OR, v); txt(d[1], x, 862, 34, MUTE, { al: 'center', alpha: v, k: 'd' + i }); txt(d[2], x, 1010, 30, i ? MUTE : CH, { al: 'center', alpha: v, w: 600, k: 'v' + i }); });
      tag(540, 1110, 'BCCI स्क्वॉड · दिसंबर 2026 की रिपोर्ट', 'rgba(244,241,232,.75)', cl((lt - .8) / .4), 'center'); bug(t, 'NEWS', CY);
    });
    // S3 — the pitch: real photo, ruler between the two sets of stumps, then the flat board
    shot(gs('g3') - .05, (t, lt) => {
      const m = photo(IM.pitch, camAt({ x: 960, y: 1500, z: 1.0 }, { x: 960, y: 1350, z: 1.08 }, ss(lt / 3))); grade(.9, .08);
      const A = [m.X(PT.near[0]) + 150, m.Y(PT.near[1]) - 10], B = [m.X(PT.far[0]) + 110, m.Y(PT.far[1])];
      const e = stroke([A, B], cl((lt - .3) / .8), CY, 8); if (lt > 1.1) { arrowHead(B, A, CY, 26); arrowHead(A, B, CY, 26); }
      label(170, 640, 'बाईस गज़', '22 YARDS · STUMPS TO STUMPS', CY, cl((wt('g3', 3) - t + .9) > 0 ? (t - wt('g3', 3) + .3) / .5 : 0) || cl((lt - .6) / .5), { size: 50 });
      credit('फ़ोटो: Charlwood CC · BY-SA 4.0', cl(lt / .4)); bug(t, 'ANALYSIS', CY);
    });
    shot(wt('g3', 5) - .15, (t, lt) => {
      board(t); drawPitchTop(t, lt, 1); bug(t, 'हिसाब', OR);
      bigNum('20.12 m', 540, 520, 150, CY, cl(lt / .35), { pop: true }); txt('22 गज़ × 0.9144 m', 540, 600, 40, MUTE, { al: 'center', k: 'conv' });
      tag(540, 1215, 'नियम: पिच 22 गज़ (MCC Law 6)', 'rgba(244,241,232,.75)', cl((lt - .5) / .4), 'center');
    });
    // S4 — 140 km/h on the speed gun, then into metres per second
    shot(gs('g4') - .05, (t, lt) => {
      const m = photo(IM.trent, camAt({ x: 1640, y: 470, z: 1.5 }, { x: 1600, y: 480, z: 1.62 }, ss(lt / 2.5)), { filter: 'saturate(.8)' }); grade(.9, .12);
      ring(m.X(TB.bowlerFeet[0]), m.Y(TB.bowlerFeet[1]), 90, cl(lt / .5), OR, t); speedGun(t, lt, 140); bug(t, 'SPEED', OR);
      tag(918, 1130, 'उदाहरण की रफ़्तार · बुमराह की औसत नहीं', 'rgba(244,241,232,.75)', cl((lt - .5) / .4), 'right'); tag(918, 1180, BOWLER_TAG, 'rgba(244,241,232,.75)', 1, 'right');
    });
    shot(wt('g4', 5) - .1, (t, lt) => {
      board(t); bug(t, 'हिसाब', OR); txt('140 km/h', 540, 430, 80, MUTE, { al: 'center', f: NUM, w: 800, k: 'kmh' }); txt('=', 540, 505, 60, MUTE, { al: 'center', f: NUM, w: 800, k: 'eq' });
      bigNum('38.9 m', 430, 640, 150, OR, cl(lt / .35), { pop: true }); txt('हर सेकंड', 700, 640, 58, CH, { k: 'persec' });
      // one second of flight laid along two pitch lengths
      const x0 = 170, x1 = 910, sc = (x1 - x0) / 40, u = cl((lt - .3) / 1.0);
      C.save(); C.fillStyle = 'rgba(92,225,255,.14)'; C.fillRect(x0, 800, 20.12 * sc, 70); C.strokeStyle = CY; C.lineWidth = 3; C.strokeRect(x0, 800, 20.12 * sc, 70); C.strokeRect(x0 + 20.12 * sc, 800, 20.12 * sc, 70); C.restore();
      txt('पिच 1', x0 + 10.06 * sc, 850, 34, CY, { al: 'center', k: 'p1' }); txt('पिच 2', x0 + 30.18 * sc, 850, 34, MUTE, { al: 'center', k: 'p2' }); reg('strip', x0, 800, 40.24 * sc, 70, 'card');
      const bx = x0 + 38.9 * sc * u; stroke([[x0, 930], [bx, 930]], 1, OR, 8); ballDot(bx, 930, 15);
      txt('1 सेकंड में लगभग दो पिच', 540, 1040, 46, CH, { al: 'center', alpha: cl((lt - 1.2) / .4), k: '2p' });
      tag(540, 1110, '140 ÷ 3.6 = 38.89 m/s', 'rgba(244,241,232,.75)', cl((lt - .6) / .4), 'center');
    });
    // S5 — the division, then the stopwatch dial
    shot(gs('g5') - .05, (t, lt) => {
      board(t); bug(t, 'हिसाब', OR); const u1 = cl(lt / .4), u2 = cl((t - wt('g5', 3)) / .4);
      txt('दूरी ÷ रफ़्तार = समय', 540, 470, 56, MUTE, { al: 'center', alpha: u1, k: 'formula' });
      bigNum('20.12', 330, 680, 140, CY, u1, { pop: true }); txt('÷', 540, 660, 110, CH, { al: 'center', f: NUM, w: 800, alpha: u1, k: 'div' }); bigNum('38.9', 750, 680, 140, OR, u2, { pop: true });
      txt('मीटर', 330, 750, 38, MUTE, { al: 'center', alpha: u1, k: 'm1' }); txt('मीटर / सेकंड', 750, 750, 38, MUTE, { al: 'center', alpha: u2, k: 'm2' });
      stroke([[200, 820], [880, 820]], cl((t - wt('g5', 7)) / .3), CH, 5);
      const u3 = cl((t - wt('g5', 8)) / .35); bigNum('0.517 s', 540, 1010, 190, OR, u3, { pop: true }); flash(t, wt('g5', 8), .3);
      tag(540, 1110, 'मान लिया: पूरी पिच · एक-सी रफ़्तार · टप्पे की धीमी नहीं गिनी', 'rgba(244,241,232,.75)', cl((t - wt('g5', 8) - .3) / .4), 'center');
    });
    shot(wt('g5', -2) + .1, (t, lt) => { board(t); bug(t, 'हिसाब', OR); dial(t, lt, .517, OR, 'आधा सेकंड'); tag(540, 1180, 'हमारा हिसाब · अनुमानित', 'rgba(244,241,232,.75)', 1, 'center'); });
    // S6 — the blink
    shot(gs('g6') - .05, (t, lt) => {
      board(t); bug(t, 'तुलना', CY); const cyc = blinkAt(t - wt('g6', 2)); eye(540, 700, 300, cyc, t);
      const run = cl((t - wt('g6', 2)) / .3); clockHUD((run * .3).toFixed(2) + ' s', 1, CY, 'BLINK');
      bigNum('0.3 s', 540, 1040, 160, CY, cl((t - wt('g6', 6)) / .35), { pop: true }); txt('एक पलक', 540, 1110, 44, CH, { al: 'center', alpha: cl((t - wt('g6', 6)) / .35), k: 'blink' });
      tag(540, 1180, 'आम पलक: लगभग 0.1–0.4 s', 'rgba(244,241,232,.75)', cl((lt - .8) / .4), 'center');
    });
    shot(wt('g6', 5) - .1, (t, lt) => {
      board(t); bug(t, 'तुलना', CY); dial(t, lt * 1.6, .3, CY, 'एक पलक'); tag(540, 1180, 'आम पलक: लगभग 0.1–0.4 s', 'rgba(244,241,232,.75)', 1, 'center');
    });
    // S7 — what the ball does in that blink (back on the real pitch, full width card)
    shot(gs('g7') - .05, (t, lt) => {
      photo(IM.trent, { x: 1260, y: 640, z: 1.0 }, { filter: 'blur(16px) saturate(.5) brightness(.45)' }); grade(.9, .1);
      const cw = 900, s = cw / 1300, ox = 90 - 600 * s, oy = 560 - 380 * s;   // crop 600..1900 x 380..1000 of the source as a card
      C.save(); C.beginPath(); C.roundRect(90, 560, cw, 620 * s + 10, 10); C.clip(); C.drawImage(IM.trent, ox, oy, 1920 * s, 1226 * s); C.restore();
      C.save(); C.strokeStyle = 'rgba(244,241,232,.4)'; C.lineWidth = 2; C.beginPath(); C.roundRect(90, 560, cw, 620 * s + 10, 10); C.stroke(); C.restore(); reg('card7', 90, 560, cw, 430, 'card');
      const X = x => ox + x * s, Y = y => oy + y * s, A = [X(TB.rel[0]), Y(TB.rel[1])], B = [X(838), Y(760)];
      const u = cl((lt - .2) / .3) * .58; const bp = [lerp(A[0], B[0], u), lerp(A[1], B[1], u)];
      stroke([A, bp], 1, OR, 9); ballDot(bp[0], bp[1], 12);
      if (lt > .55) stroke([bp, B], cl((lt - .55) / .4), RD, 7, [14, 12]);
      clockHUD((cl((lt - .2) / .3) * .3).toFixed(2) + ' s', 1, CY, 'BLINK');
      // ruler under the card
      const R0 = 150, R1 = 918, rw = R1 - R0; C.save(); C.fillStyle = 'rgba(255,122,26,.85)'; C.fillRect(R0, 1040, rw * u / .58 * .58, 24); C.fillStyle = 'rgba(255,46,99,.35)'; C.fillRect(R0 + rw * .58, 1040, rw * .42, 24); C.restore();
      txt('11.7 m', R0 + rw * .29, 1018, 42, OR, { al: 'center', f: NUM, w: 800, alpha: cl((lt - .5) / .3), k: 'r1' }); txt('बाक़ी 8.4 m', R0 + rw * .79, 1018, 36, RD, { al: 'center', alpha: cl((lt - .8) / .3), k: 'r2' });
      bigNum('58%', 540, 470, 120, OR, cl((t - wt('g7', 4)) / .35), { pop: true }); txt('पिच, एक पलक में', 540, 535, 42, CH, { al: 'center', alpha: cl((t - wt('g7', 4)) / .35), k: '58' });
      tag(540, 1110, '38.9 m/s × 0.3 s = 11.7 m', 'rgba(244,241,232,.75)', cl((lt - 1) / .4), 'center'); bug(t, 'ANALYSIS', OR);
    });
    // S8 — fastest ball 153 km/h, then the two times side by side
    shot(gs('g8') - .05, (t, lt) => {
      const m = photo(IM.trent, camAt({ x: 1700, y: 420, z: 1.7 }, { x: 1690, y: 430, z: 1.85 }, ss(lt / 2.5)), { filter: 'saturate(.8)' }); grade(.9, .18);
      speedGun(t, lt, 153); tag(540, 1110, 'एडिलेड टेस्ट 2018 · रिपोर्ट: 153.26 km/h', 'rgba(244,241,232,.75)', cl((lt - .5) / .4), 'center'); bug(t, 'SPEED', RD);
      tag(918, 1180, BOWLER_TAG, 'rgba(244,241,232,.75)', 1, 'right');
    });
    shot(wt('g8', 7) - .1, (t, lt) => {
      board(t); bug(t, 'तुलना', OR);
      const bars = [['140 km/h', .517, CY], ['153 km/h', .473, OR]]; const x0 = 170, sc = 1000;
      bars.forEach((b, i) => { const v = eo(cl((lt - i * .25) / .6)), y = 560 + i * 230; txt(b[0], x0, y - 20, 44, b[2], { f: NUM, w: 800, k: 'b' + i });
        C.save(); C.fillStyle = b[2]; C.globalAlpha = .9; C.fillRect(x0, y, b[1] * sc * v, 70); C.restore(); reg('bar' + i, x0, y, b[1] * sc, 70, 'card'); bigNum(b[1].toFixed(2) + ' s', x0 + b[1] * sc + 24, y + 58, 64, CH, v, { al: 'left' }); });
      stroke([[x0 + .473 * sc, 520], [x0 + .473 * sc, 880]], cl((lt - .8) / .3), RD, 4, [10, 10]); txt('−44 ms', x0 + .495 * sc, 940, 44, RD, { al: 'center', f: NUM, w: 800, alpha: cl((lt - 1) / .3), k: 'diff' });
      tag(540, 1110, '20.12 ÷ 42.5 = 0.473 s · वही मान्यताएँ', 'rgba(244,241,232,.75)', cl((lt - .6) / .4), 'center');
    });
    // S9 — release half a metre closer (side view on the board), then the ball in hand
    shot(gs('g9') - .05, (t, lt) => {
      board(t); bug(t, 'TV विश्लेषण', CY); sideView(t, lt);
      tag(540, 1180, 'TV आँकड़े · अनुमान, आधिकारिक नहीं', 'rgba(244,241,232,.75)', cl((lt - .4) / .4), 'center');
    });
    shot(wt('g9', 9) - .1, (t, lt) => {
      const m = photo(IM.trent, camAt({ x: 1690, y: 470, z: 1.75 }, { x: 1700, y: 460, z: 1.9 }, ss(lt / 3)), { filter: 'saturate(.62) contrast(1.05)' }); grade(.9, .12);
      const cr = [m.X(1640), m.Y(585)]; stroke([[cr[0] - 120, cr[1] + 8], [cr[0] + 160, cr[1] - 10]], cl(lt / .4), CH, 5, [12, 10]);
      circleMark(m.X(TB.rel[0]), m.Y(TB.rel[1]), 60, cl((lt - .2) / .4), OR, t); label(170, 1000, 'गेंद यहाँ से छूटती है', 'RELEASE POINT', OR, cl((lt - .3) / .5), { size: 44 });
      tag(540, 1180, BOWLER_TAG, 'rgba(244,241,232,.75)', 1, 'center'); bug(t, 'TV विश्लेषण', CY); flash(t, wt('g9', 9) - .1, .3);
    });
    // S10 — 13 ms
    shot(gs('g10') - .05, (t, lt) => {
      board(t); bug(t, 'हिसाब', OR); txt('0.5 m ÷ 38.9 m/s', 540, 470, 64, MUTE, { al: 'center', f: NUM, w: 800, k: 'eq10' });
      bigNum('≈ 13 ms', 540, 680, 190, RD, cl((t - wt('g10', 3)) / .35), { pop: true }); flash(t, wt('g10', 3), .25);
      const x0 = 150, x1 = 918, w = x1 - x0, u = eo(cl((lt - .3) / .8)); C.save(); C.fillStyle = 'rgba(244,241,232,.12)'; C.fillRect(x0, 820, w, 60); C.fillStyle = CY; C.fillRect(x0, 820, w * (1 - .025) * u, 60); C.fillStyle = RD; C.fillRect(x0 + w * (1 - .025), 820, w * .025 * cl((lt - 1.1) / .3), 60); C.restore(); reg('tl', x0, 820, w, 60, 'card');
      txt('0.517 s', x0, 940, 38, CY, { f: NUM, w: 800, k: 'a' }); txt('हर 40 में से 1 हिस्सा कम', x1, 940, 38, RD, { al: 'right', alpha: cl((lt - 1.2) / .3), k: 'b' });
      const v2 = eo(cl((t - wt('g10', 6) + .1) / .5)); if (v2 > 0) { const y2 = 1010; txt('एक पलक', x0, y2 - 18, 36, CY, { k: 'bl1' }); C.save(); C.fillStyle = 'rgba(92,225,255,.5)'; C.fillRect(x0, y2, w * v2, 36); C.fillStyle = RD; C.fillRect(x0, y2 + 54, w * .043 * v2, 36); C.restore();
        txt('300 ms', x1, y2 - 18, 36, CY, { al: 'right', f: NUM, w: 800, k: 'bl2' }); txt('13 ms', x0 + w * .043 + 20, y2 + 84, 36, RD, { f: NUM, w: 800, alpha: v2, k: 'bl3' }); }
      tag(540, 1170, 'हमारा हिसाब · बुमराह की असली गेंद का माप नहीं', 'rgba(244,241,232,.75)', cl((lt - .6) / .4), 'center');
    });
    // S11 — read the hand: ball-in-hand photo, ring on the grip
    shot(gs('g11') - .05, (t, lt) => {
      const m = photo(IM.ball, camAt({ x: 900, y: 1830, z: 1.05 }, { x: 960, y: 1760, z: 1.18 }, ss(lt / 3)), { filter: 'saturate(.95)' }); grade(.9, .05);
      circleMark(m.X(1000), m.Y(1760), 260, cl(lt / .6), OR, t); label(170, 470, 'हाथ पढ़ो', 'GRIP · WRIST · SHOULDER', OR, cl((lt - .05) / .3), { size: 52 });
      credit('फ़ोटो: Wikimedia Commons · CC BY-SA 4.0', cl(lt / .4)); bug(t, 'ANALYSIS', OR);
    });
    shot(wt('g11', 6) - .1, (t, lt) => {
      const m = photo(IM.trent, camAt({ x: 1700, y: 440, z: 2.0 }, { x: 1720, y: 420, z: 2.15 }, ss(lt / 2.5)), { filter: 'saturate(.62) contrast(1.05)' }); grade(.9, .12);
      circleMark(m.X(TB.bowlArm[0]), m.Y(TB.bowlArm[1]), 120, cl(lt / .5), OR, t);
      label(170, 1010, 'गेंद छूटने से पहले', 'CUES BEFORE RELEASE', OR, cl((lt - .25) / .5), { size: 46 });
      tag(540, 1130, 'शोध: Müller, Abernethy & Farrow (2006)', 'rgba(244,241,232,.75)', cl((lt - .5) / .4), 'center'); tag(540, 1180, BOWLER_TAG, 'rgba(244,241,232,.75)', 1, 'center'); bug(t, 'ANALYSIS', OR); flash(t, wt('g11', 6) - .1, .3);
    });
    // S12 — the send prompt: the batter frozen, the challenge in one line
    shot(gs('g12') - .05, (t, lt) => {
      const m = photo(IM.trent, camAt({ x: 860, y: 760, z: 1.9 }, { x: 850, y: 770, z: 2.05 }, ss(lt / 3)), { filter: 'saturate(.62)' }); grade(.9, .15);
      ring(m.X(TB.batFeet[0]), m.Y(TB.batFeet[1]), 150, cl(lt / .5), CY, t);
      txt('0.47 सेकंड में', 540, 470, 90, '#FFB070', { al: 'center', alpha: cl(lt / .4), k: 'q1' }); txt('खेल लोगे?', 540, 590, 90, CH, { al: 'center', alpha: cl((lt - .25) / .4), k: 'q2' });
      label(540, 1010, 'उस दोस्त को भेजो', 'SEND TO THAT FRIEND', CY, cl((t - wt('g12', 0)) / .5), { al: 'center', size: 50 }); bug(t, 'CHALLENGE', CY);
    });
    // S13 — end card
    shot(gs('g13') - .05, (t, lt) => endCard(t, lt));
    S.sort((a, b) => a.t0 - b.t0);
  }
  function pitchCard(y = 560, filt) {           // the whole Trent Bridge pitch as a card over a blurred copy of itself
    photo(IM.trent, { x: 1260, y: 640, z: 1.0 }, { filter: 'blur(16px) saturate(.5) brightness(.45)' }); grade(.9, .1);
    const cw = 900, s = cw / 1300, ox = 90 - 600 * s, oy = y - 380 * s, h = 620 * s + 10;
    C.save(); C.beginPath(); C.roundRect(90, y, cw, h, 10); C.clip(); if (filt) C.filter = filt; C.drawImage(IM.trent, ox, oy, 1920 * s, 1226 * s); C.restore();
    C.save(); C.strokeStyle = 'rgba(244,241,232,.4)'; C.lineWidth = 2; C.beginPath(); C.roundRect(90, y, cw, h, 10); C.stroke(); C.restore(); reg('pcard', 90, y, cw, h, 'card');
    return { X: x => ox + x * s, Y: y => oy + y * s, s, bottom: y + h };
  }
  const BOWLER_TAG = 'फ़ोटो में बुमराह नहीं · मैच 2018';
  // ---------- bespoke objects ----------
  function drawPitchTop(t, lt, a) {               // flat board pitch, stumps to stumps, with a ruler
    const x0 = 360, x1 = 720, y0 = 700, y1 = 1110; C.save(); C.globalAlpha = a;
    C.fillStyle = '#5a4d36'; C.fillRect(470, y0, 140, y1 - y0); C.fillStyle = 'rgba(40,90,50,.5)'; C.fillRect(330, y0 - 20, 90, y1 - y0 + 40); C.fillRect(660, y0 - 20, 90, y1 - y0 + 40); C.strokeStyle = CH; C.lineWidth = 3;
    [y0 + 40, y1 - 40].forEach(y => { C.beginPath(); C.moveTo(440, y); C.lineTo(640, y); C.stroke(); });
    C.restore(); reg('pitchTop', 470, y0, 140, y1 - y0, 'card');
    // stumps (3 dots) at both ends
    [y0 + 40, y1 - 40].forEach(y => { for (let k = -1; k <= 1; k++) { C.fillStyle = OR; C.beginPath(); C.arc(540 + k * 14, y, 7, 0, 7); C.fill(); } });
    const u = cl((lt - .2) / .7); stroke([[750, y1 - 40], [750, lerp(y1 - 40, y0 + 40, u)]], 1, CY, 7); if (u >= 1) { arrowHead([750, y1], [750, y0 + 40], CY, 22); arrowHead([750, y0], [750, y1 - 40], CY, 22); }
    txt('20.12 m', 775, (y0 + y1) / 2 + 14, 44, CY, { f: NUM, w: 800, alpha: cl((lt - .8) / .3), k: 'pt' }); txt('गेंदबाज़', 540, y0 - 30, 34, MUTE, { al: 'center', k: 'e1' }); txt('बल्लेबाज़', 540, y1 + 58, 34, MUTE, { al: 'center', k: 'e2' });
    // a ball travelling stump to stump, looping
    const bt = ((lt - 1) % 1.4) / 1.4; if (lt > 1) { const by = lerp(y0 + 60, y1 - 60, cl(bt / .52 * .7)); ballDot(540, by, 12); }
  }
  function speedGun(t, lt, kmh) {                  // speed-gun readout that rolls up to the value
    const u = eo(cl((lt - .15) / .7)), v = Math.round(60 + (kmh - 60) * u);
    C.save(); C.fillStyle = 'rgba(8,11,16,.92)'; C.beginPath(); C.roundRect(170, 380, 740, 260, 12); C.fill(); C.strokeStyle = kmh > 150 ? RD : OR; C.lineWidth = 4; C.stroke(); C.restore(); reg('gun', 170, 380, 740, 260, 'card');
    C.save(); C.font = `500 22px ${MONO}`; C.fillStyle = MUTE; C.fillText('SPEED · km/h', 200, 425); C.restore();
    bigNum(String(v), 700, 590, 190, kmh > 150 ? RD : OR, 1, { al: 'right' }); txt('km/h', 720, 590, 56, CH, { f: NUM, w: 800, k: 'kmh-u' });
    for (let i = 0; i < 24; i++) { const on = i / 24 < u * kmh / 160; C.fillStyle = on ? (i > 21 ? RD : OR) : 'rgba(244,241,232,.12)'; C.fillRect(200 + i * 29, 610, 22, 14); }
  }
  function dial(t, lt, val, col, cap) {           // stopwatch dial: one revolution = 1 s, sweeps to val
    const cx = 540, cy = 760, r = 280, u = eio(cl((lt - .1) / .9)), a = val * u;
    C.save(); C.lineWidth = 16; C.strokeStyle = 'rgba(244,241,232,.12)'; C.beginPath(); C.arc(cx, cy, r, 0, 7); C.stroke();
    for (let k = 0; k < 100; k++) { const an = -Math.PI / 2 + k / 100 * Math.PI * 2, l = k % 10 ? 14 : 34; C.strokeStyle = k % 10 ? 'rgba(244,241,232,.3)' : CH; C.lineWidth = k % 10 ? 2 : 5; C.beginPath(); C.moveTo(cx + Math.cos(an) * (r - 24), cy + Math.sin(an) * (r - 24)); C.lineTo(cx + Math.cos(an) * (r - 24 - l), cy + Math.sin(an) * (r - 24 - l)); C.stroke(); }
    C.strokeStyle = col; C.shadowColor = col; C.shadowBlur = 24; C.lineWidth = 16; C.beginPath(); C.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + a * Math.PI * 2); C.stroke(); C.shadowBlur = 0;
    const an = -Math.PI / 2 + a * Math.PI * 2; C.strokeStyle = CH; C.lineWidth = 6; C.beginPath(); C.moveTo(cx, cy); C.lineTo(cx + Math.cos(an) * (r - 50), cy + Math.sin(an) * (r - 50)); C.stroke(); C.fillStyle = col; C.beginPath(); C.arc(cx, cy, 16, 0, 7); C.fill(); C.restore();
    reg('dial', cx - r, cy - r, 2 * r, 2 * r, 'card'); bigNum((a).toFixed(3), 540, 440, 120, col, 1); txt(cap, 540, 1150, 60, CH, { al: 'center', alpha: cl((lt - .9) / .3), k: 'cap' });
  }
  function blinkAt(lt) { if (lt < 0) return 0; const p = lt % 1.6; return p < .3 ? Math.sin(p / .3 * Math.PI) : 0; }
  function eye(cx, cy, r, close, t) {             // a drawn eye (no face): lids close and open in 0.3 s
    C.save(); const h = r * .55 * (1 - close * .98);
    C.beginPath(); C.moveTo(cx - r, cy); C.quadraticCurveTo(cx, cy - h * 1.6, cx + r, cy); C.quadraticCurveTo(cx, cy + h * 1.6, cx - r, cy); C.closePath();
    C.fillStyle = '#e9edf2'; C.fill(); C.save(); C.clip(); C.fillStyle = '#2a6f8f'; C.beginPath(); C.arc(cx, cy, r * .36, 0, 7); C.fill(); C.fillStyle = '#05070a'; C.beginPath(); C.arc(cx, cy, r * .17, 0, 7); C.fill(); C.fillStyle = 'rgba(255,255,255,.85)'; C.beginPath(); C.arc(cx + r * .1, cy - r * .1, r * .06, 0, 7); C.fill(); C.restore();
    C.lineWidth = 10; C.strokeStyle = CY; C.shadowColor = CY; C.shadowBlur = 20; C.stroke(); C.restore(); reg('eye', cx - r, cy - r * .6, 2 * r, r * 1.2, 'card');
  }
  function sideView(t, lt) {                      // side view: normal release at the crease vs ~0.5 m ahead
    const y = 900, x0 = 170, x1 = 910, sc = (x1 - x0) / 6;   // 6 m window around the bowling crease
    C.save(); C.strokeStyle = CH; C.lineWidth = 4; C.beginPath(); C.moveTo(x0, y); C.lineTo(x1, y); C.stroke(); C.restore();
    const crease = x0 + 1.2 * sc; C.save(); C.strokeStyle = CH; C.lineWidth = 6; C.beginPath(); C.moveTo(crease, y - 20); C.lineTo(crease, y + 20); C.stroke(); C.restore();
    txt('क्रीज़', crease, y + 70, 36, MUTE, { al: 'center', k: 'crease' });
    for (let m = 0; m <= 5; m++) { const xx = crease + m * sc * .5 - 0; C.save(); C.strokeStyle = 'rgba(244,241,232,.5)'; C.lineWidth = 3; C.beginPath(); C.moveTo(xx, y); C.lineTo(xx, y + 16); C.stroke(); C.restore(); if (m && m % 2 === 0) txt((m * .5).toFixed(0) + ' m', xx, y + 58, 28, MUTE, { al: 'center', f: MONO, w: 500, k: 'tk' + m, shadow: false }); }
    const u = cl((lt - .2) / .6), v = cl((lt - .9) / .6), rel1 = crease + .05 * sc, rel2 = crease + .55 * sc;
    if (lt > 1.5) { C.save(); C.globalAlpha = .28 * cl((lt - 1.5) / .4); C.fillStyle = RD; C.fillRect(rel1, 520, rel2 - rel1, y - 520); C.restore(); }
    stroke([[rel1, 520], [rel1, y - 30]], u, CY, 5, [10, 10]); ballDot(rel1, 520, 14 * cl(u * 3), .6); txt('बाक़ी गेंदबाज़', rel1 - 14, 480, 40, CY, { al: 'right', alpha: u, k: 'oth' });
    stroke([[rel2, 600], [rel2, y - 30]], v, OR, 5, [10, 10]); ballDot(rel2, 600, 16 * cl(v * 3)); txt('बुमराह', rel2 + 20, 600, 48, OR, { alpha: v, k: 'bum' });
    if (lt > 1.4) { stroke([[rel1, 760], [rel2, 760]], cl((lt - 1.4) / .4), RD, 8); arrowHead([rel1, 760], [rel2, 760], RD, 22, cl((lt - 1.6) / .2)); }
    bigNum('≈ 0.5 m', 540, 1080, 120, RD, cl((lt - 1.6) / .35), { pop: true }); txt('→ बल्लेबाज़ की ओर', x1, y - 40, 34, MUTE, { al: 'right', k: 'dir' });
  }
  function endBar(t, lt) {                        // compact follow card under the replayed delivery (profile chip, handle, three action pills)
    C.save(); C.fillStyle = 'rgba(8,11,16,.92)'; C.beginPath(); C.roundRect(150, 1050, 768, 240, 14); C.fill(); C.fillStyle = LIME; C.fillRect(150, 1050, 8, 240); C.restore(); reg('endbar', 150, 1050, 768, 240, 'card');
    const cx = 270, cy = 1170, r = 88; C.save(); C.fillStyle = '#05070a'; C.beginPath(); C.arc(cx, cy, r + 8, 0, 7); C.fill(); C.strokeStyle = LIME; C.lineWidth = 6; C.shadowColor = LIME; C.shadowBlur = 16 * (.6 + .4 * Math.sin(lt * 4)); C.beginPath(); C.arc(cx, cy, r + 4, 0, 7); C.stroke(); C.shadowBlur = 0; C.beginPath(); C.arc(cx, cy, r, 0, 7); C.clip(); C.drawImage(IM.profile, cx - r, cy - r, 2 * r, 2 * r); C.restore();
    txt('nerdlogic.co', 390, 1140, 68, CH, { f: NUM, w: 800, shadow: false, k: 'handle2' });
    [['लाइक', LIME, 380, 140], ['शेयर', CY, 535, 140], ['सब्सक्राइब', OR, 690, 215]].forEach((q, i) => { const sc = 1 + .05 * Math.max(0, Math.sin(lt * 3 - i * .8)); C.save(); C.translate(q[2] + q[3] / 2, 1238); C.scale(sc, sc); C.fillStyle = q[1]; C.beginPath(); C.roundRect(-q[3] / 2, -32, q[3], 64, 32); C.fill(); C.restore(); txt(q[0], q[2] + q[3] / 2, 1252, 40, '#07090d', { al: 'center', shadow: false, k: 'p2' + i }); });
  }
  function endCard(t, lt) {
    board(t); const u = cl(lt / .5), cx = 540;
    // the loop echo: the delivery runs once more across the top, 0.52 s
    const lu = ((lt % 2.2) / .52); if (lu < 1.2) { const bx = lerp(870, 210, cl(lu)); comet([[bx + 120, 420], [bx + 60, 420], [bx, 420]]); ballDot(bx, 420, 14); }
    txt('0.52 सेकंड', cx, 360, 64, OR, { al: 'center', alpha: u, k: 'echo' });
    const pr = 170, py = 720; C.save(); C.globalAlpha = u; C.fillStyle = '#05070a'; C.beginPath(); C.arc(cx, py, pr + 18, 0, 7); C.fill(); C.strokeStyle = LIME; C.lineWidth = 8; C.shadowColor = LIME; C.shadowBlur = 24 * (.6 + .4 * Math.sin(lt * 4)); C.beginPath(); C.arc(cx, py, pr + 10, 0, 7); C.stroke(); C.shadowBlur = 0;
    C.beginPath(); C.arc(cx, py, pr, 0, 7); C.clip(); C.drawImage(IM.profile, cx - pr, py - pr, pr * 2, pr * 2); C.restore(); reg('profile', cx - pr - 18, py - pr - 18, 2 * pr + 36, 2 * pr + 36, 'card');
    txt('nerdlogic.co', cx, 1000, 84, CH, { al: 'center', f: NUM, w: 800, alpha: u, k: 'handle' });
    const pills = [['लाइक', LIME, wt('g13', 10)], ['शेयर', CY, wt('g13', 11)], ['सब्सक्राइब', OR, wt('g13', 13)]], PX = [255, 470, 735], PW = [170, 170, 270];
    pills.forEach((p, i) => { const v = cl((t - p[2] + .2) / .35); if (v <= 0) return; const x = PX[i], w = PW[i], sc = back(v) * (1 + .04 * Math.sin((t - p[2]) * 5)); C.save(); C.translate(x, 1110); C.scale(sc, sc); C.fillStyle = p[1]; C.beginPath(); C.roundRect(-w / 2, -44, w, 88, 44); C.fill(); C.restore(); txt(p[0], x, 1128, 48, '#07090d', { al: 'center', shadow: false, k: 'pill' + i }); reg('pillbox' + i, x - w / 2, 1066, w, 88, 'card'); });
    bug(t, 'END', LIME);
  }

  let READY = false;
  window.__reelDurationSec = DUR; window.__ready = false;
  function render(t) {
    BOX = []; C.setTransform(1, 0, 0, 1, 0, 0); C.globalAlpha = 1; C.filter = 'none'; C.clearRect(0, 0, W, H); C.fillStyle = '#07090d'; C.fillRect(0, 0, W, H);
    let i = 0; for (let k = 0; k < S.length; k++) if (t >= S[k].t0) i = k; const sh = S[i]; sh.fn(t, t - sh.t0);
    // cut: a 0.18 s slanted orange wipe band across each shot change (the show's only transition)
    if (i > 0) { const u = (t - sh.t0) / .2; if (u < 1) { C.save(); C.globalAlpha = 1 - u; C.fillStyle = OR; C.beginPath(); const x = lerp(-300, 1380, u); C.moveTo(x - 160, 0); C.lineTo(x + 60, 0); C.lineTo(x - 160 - 380, H); C.lineTo(x - 380 - 380, H); C.fill(); C.restore(); } }
    captions(t); window.__boxes = BOX; window.__shot = i;
  }
  window.__seek = function (t) { render(Math.max(0, Math.min(DUR - 1e-4, t))); };
  window.__shots = () => S.map(s => s.t0);
  Promise.all([...Object.values(IM).map(i => i.decode()), document.fonts.load(`700 40px ${DEV}`), document.fonts.load(`600 54px ${DEV}`), document.fonts.load(`800 40px ${NUM}`), document.fonts.load(`500 20px ${MONO}`), document.fonts.load('700 40px Khand', 'अ'), document.fonts.load('600 40px Khand', 'अ')])
    .catch(() => {}).then(() => document.fonts.ready).then(() => { buildPages(); setup(); READY = true; window.__ready = true; render(0); });
})();
