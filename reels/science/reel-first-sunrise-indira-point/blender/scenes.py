# exec'd by film.py: per-scene state as a pure function of t, then the frame loop.
Z3 = Vector((0, 0, 3.0)); S_IP = '05:25:37'; S_DG = '05:53:14'    # PyEphem values (the sourced ones); the film geometry uses the NOAA equations (agree to ~11 s)
CUR = ['globe']
def active(name):
    CUR[0] = name; sc.world = SKY['w'] if name == 'lh' else w; SUNLAMPO.hide_render = name != 'lh'
def apply_vis():
    for nm, objs in SETS.items():
        for o in objs: o.hide_render = not (nm == CUR[0] and o.get('vis', True))
def clocktxt(h, secs=False):
    s = int(h * 3600) if secs else int(h * 60) * 60
    return f'{s // 3600:02d}:{s % 3600 // 60:02d}' + (f':{s % 60:02d}' if secs else '')
def chip(t, text, px, fill, u, v, ton, toff=None, font=KH, outline=(INKD, 5), fade=.25, clamp=True):
    a = rng(t, ton, ton + fade) * (1 - rng(t, toff, toff + fade) if toff else 1)
    if a > .003: show(lab(text, px, fill, font, outline), u, v, a, clamp)
def pin_lab(t, pv, big, small, color, du, dv, ton=0, a=1):
    u, v = proj(pv + pv.normalized() * .3); k = rng(t, ton, ton + .3) * a * (1 if -.5 < u < .5 and v < .5 - 280 / 1920 else 0)
    if k > .003:
        show(lab(big, 46, color, MONO, (INKD, 5)), u + du, v + dv + .022, k); show(lab(small, 40, CREAM, KH, (INKD, 5)), u + du, v + dv - .018, k)
TEND = WC('g9', 'लाइक', 8.0) - .25                                        # the end card fades in here: every g9 picture leaves just before it
def lp(t, t0, per=1.9): return None if (t0 is None or t < t0) else t - ((t - t0) % per)      # a looping pulse start: the rings repeat while a scene holds
def along(pts, f): f = max(0., min(.9999, f)); x = f * (len(pts) - 1); i = int(x); a, b = pts[i], pts[min(i + 1, len(pts) - 1)]; k = x - i; return (a[0] + (b[0] - a[0]) * k, -.1, a[2] + (b[2] - a[2]) * k)
AE = arc_curve(ll(79, 11.5), ll(98.5, 11.5), ICE, w=.05, lift=.04, mat=emat(ICE, 1, 1.0)); AN = arc_curve(ll(101.5, 3.5), ll(101.5, 27), GOLD, w=.05, lift=.04, mat=emat(GOLD, 1, 1.0))
SETS['globe'] += [AE, AN]
HEADS = []
for P_, c_ in ((ll(98.5, 11.5, R + .04), ICE), (ll(101.5, 27, R + .04), GOLD)):
    h_ = obj('uv_sphere', P_, emat(c_, 1, 1.0), radius=.13); SETS['globe'].append(h_); HEADS.append(h_)
def lhcam(back, height, left, look_h=4.0, az=113.0):
    a = math.radians(az); d = Vector((math.sin(a), math.cos(a), 0)); lf = Vector((-d.y, d.x, 0)); Lp = OL + Vector((0, 0, 0))
    P = Lp - d * back - lf * left + Vector((0, 0, height)); look(P, Lp - lf * left * .0 + d * 20 + Vector((0, 0, look_h)), (0, 0, 1)); return d, lf
LHD = Vector((math.sin(math.radians(113)), math.cos(math.radians(113)), 0)); LHL = Vector((-LHD.y, LHD.x, 0))
T_CLEAR = G0['g9'] - .6; RATE = .63; CLK_X = 150.0
def sun_place(elev_deg, side=7.0):
    # the sun sits 280 units out along the sunrise azimuth, `side` units to the right of the camera axis
    e = math.radians(elev_deg); P = OL - LHD * 16 - LHL * 3.5 + LHD * 280 * math.cos(e) - LHL * side; P.z = 280 * math.sin(e) + 3.6; return P
def frame(t):
    k = max(i for i in range(9) if t >= B[i] - 1e-6); s0 = B[k]; ts = t - s0
    for nm in ('globe', 'plate', 'chart', 'lh'): pass
    if k <= 3:
        active('globe'); cd.shift_y = -.115
        for h_ in HEADS: h_['vis'] = False
        if k == 0:
            d = lerp(14, 7.8, eo(t / 3.4)); gcam(95.2, 17.4, d, 0); setsun('A', UNIT, lerp(5.30, 5 + 26 / 60, ss(t / 3.6))); setline(1.0, 1.0, 0.0, .0045 * d / 6)
            pinvis(PIN_IP, 1); pinvis(PIN_DG, 1); pulse(PIN_IP[2], t, lp(t, .25, 1.7), .5); pulse(PIN_DG[2], t, lp(t, WC('g1', 'अरुणाचल', 1.5), 1.7), .5)
            RIB.data.bevel_factor_end = 0.0
            chip(t, 'पहला सूरज · अरुणाचल में नहीं?', 84, CREAM, 0, .5 - 195 / 1920, -1, fade=.01); chip(t, '1 JAN 2027 · IST · CALCULATED', 30, GOLD, 0, .5 - 262 / 1920, -1, font=MONO, fade=.01)
            pin_lab(t, IPV, S_IP, 'ग्रेट निकोबार', GOLD, .2, 0, -1); pin_lab(t, DGV, S_DG, 'डोंग', ICE, -.2, -.045, -1)
        elif k == 1:
            u_ = rng(ts, 0, 2.6); gcam(lerp(95.2, 94.3, eo(u_)), lerp(17.4, 9.4, eo(u_)), lerp(7.8, 3.4, eo(u_)), lerp(0, .5, eo(u_)))
            T0s = 4.0 + 15 / 60; ta = s0 + .2; tb = s0 + 3.4; hh = lerp(T0s, T_IP, ss((t - ta) / (tb - ta))); setsun('A', UNIT, hh); setline(1.0, 1.0, 1.0 if t < tb + .6 else .0, .0028)
            pinvis(PIN_IP, 1); pinvis(PIN_DG, 1); pulse(PIN_IP[2], t, lp(t, tb, 1.7), .5, 1.1); pulse(PIN_DG[2], t, lp(t, s0 + .6, 1.7), .5, 1.1)
            chip(t, clocktxt(hh) + ' IST', 96, CREAM, 0, .5 - 200 / 1920, -1, font=MONO, fade=.01)
            fac = (T_IP - T0s) * 3600 / (tb - ta); chip(t, f'समय-लैप्स ×{int(round(fac, -1))}', 40, ICE, 0, .5 - 275 / 1920, -1, fade=.01)
            pin_lab(t, IPV, S_IP, 'ग्रेट निकोबार', GOLD, .2, 0, -1); pin_lab(t, DGV, S_DG, 'डोंग', ICE, -.2, -.045, -1)
            chip(t, '~6.8°N 93.8°E', 28, ICE, .12, proj(IPV)[1] - .06, tb + .3, font=MONO)
        elif k == 2:
            u_ = rng(ts, 0, 2.0); gcam(lerp(94.3, 95.4, eo(u_)), lerp(9.4, 17.4, eo(u_)), lerp(3.4, 7.8, eo(u_)), lerp(.5, 0, eo(u_)))
            ta = s0 + .25; tb = s0 + 3.2; hh = lerp(T_IP, T_DG, ss((t - ta) / (tb - ta))); setsun('A', UNIT, hh); setline(1.0, 1.0, 1.0 if t < tb + .5 else 0., .0045)
            pinvis(PIN_IP, 1); pinvis(PIN_DG, 1); pulse(PIN_IP[2], t, lp(t, s0 + .6, 1.7), .5, 1.1); pulse(PIN_DG[2], t, lp(t, tb, 1.7), .5, 1.1)
            RIB.data.bevel_factor_end = eo(rng(t, s0 + .2, s0 + 2.2)); chip(t, clocktxt(hh) + ' IST', 96, CREAM, 0, .5 - 200 / 1920, -1, font=MONO, fade=.01)
            fac = (T_DG - T_IP) * 3600 / (tb - ta); chip(t, f'समय-लैप्स ×{int(round(fac, -1))}', 40, ICE, 0, .5 - 275 / 1920, -1, fade=.01)
            pin_lab(t, IPV, S_IP, 'ग्रेट निकोबार', GOLD, .2, 0, -1); pin_lab(t, DGV, S_DG, 'डोंग', ICE, -.2, -.045, -1)
            tt = WC('g3', 'सत्ताईस', 2.0); chip(t, '27 मिनट से ज़्यादा', 78, CREAM, -.19, .5 - 640 / 1920, tt, outline=(INKD, 7)); chip(t, f'~{int(round(geo.haversine_km(geo.IP, geo.DONG), -1)):,} km', 34, GOLD, -.19, .5 - 715 / 1920, tt + .2, font=MONO, outline=(INKD, 6))
        else:
            u_ = rng(ts, 0, 3.2); gcam(lerp(96.0, 88.0, eo(u_)), lerp(19.0, 17.5, eo(u_)), lerp(4.4, 10.5, eo(u_)), lerp(.15, 0, eo(u_)))
            setsun('A', UNIT, 5 + 26 / 60); setline(1.0, 1.0, 0.0, .0045 * 1.6); pinvis(PIN_IP, 1); pinvis(PIN_DG, 1); pulse(PIN_IP[2], t, lp(t, s0 + .3, 1.7), .5, 1.1); pulse(PIN_DG[2], t, lp(t, s0 + 1.0, 1.7), .5, 1.1); RIB.data.bevel_factor_end = 1.0
            a_ = WC('g4', 'पूरब', 2.2); b_ = WC('g4', 'उत्तर', 3.4)
            AE.data.bevel_factor_end = eo(rng(t, a_, a_ + 1.0)); AN.data.bevel_factor_end = eo(rng(t, b_, b_ + 1.0)); HEADS[0]['vis'] = t > a_ + .9; HEADS[1]['vis'] = t > b_ + .9
            chip(t, 'यह कहलाता है', 32, ICE, 0, .5 - 195 / 1920, WC('g4', 'घड़ी', .2)); chip(t, 'समय क्षेत्र (IST) · UTC+5:30', 62, CREAM, 0, .5 - 262 / 1920, WC('g4', 'घड़ी', .2) + .1)
            ue, ve = proj(ll(88.5, 11.5)); chip(t, 'पूरब', 56, ICE, ue, ve + .035, a_ + .6); un, vn = proj(ll(101.5, 15)); chip(t, 'उत्तर', 56, GOLD, un - .06, vn, b_ + .6)
    elif k == 4:
        active('plate'); cd.shift_y = -.12; a = lerp(-.11, .11, ss(ts / (B[5] - B[4]))); D_ = 18.6; look((OA.x + D_ * math.sin(a), -D_ * math.cos(a), 2.3), (OA.x, 0, 2.3), (0, 0, 1))
        tn = WC('g5', 'तेरह', 1.0); td = WC('g5', 'दस', 3.2); ti = WC('g5', 'यहाँ', 5.6)
        PL['arc_dg'].data.bevel_factor_end = eo(rng(t, td, td + 1.4)); PL['arc_ip'].data.bevel_factor_end = eo(rng(t, ti, ti + 1.4))
        setalpha(PL['noon_ip'], rng(t, tn, tn + .4) * .8); setalpha(PL['noon_dg'], rng(t, tn, tn + .4) * .8); PL['bracket'].scale.y = .07; PL['bracket']['vis'] = t > tn + .3
        pg_ = eo(rng(t, td, td + 1.4)); pi_ = eo(rng(t, ti, ti + 1.4)); BEAD_DG.location = along(PTS_DG, pg_ if pg_ < 1 else ((t - td - 1.4) * .22) % 1); BEAD_IP.location = along(PTS_IP, pi_ if pi_ < 1 else ((t - ti - 1.4) * .22) % 1); BEAD_DG['vis'] = t > td; BEAD_IP['vis'] = t > ti
        hc_ = lerp(4.6, 17.6, (t - s0) / max(1e-6, B[5] - B[4])); PL['cur'].location.x = ax(hc_); PL['curg'].location.x = ax(hc_); PL['cur']['vis'] = PL['curg']['vis'] = True
        PL['dot_dg']['vis'] = t > td; PL['dot_ip']['vis'] = t > ti; PL['day_dg'].scale.x = max(.0001, abs(ax(SS_DG) - ax(RS_DG)) * eo(rng(t, td + .2, td + 1.6))); PL['day_ip'].scale.x = max(.0001, abs(ax(SS_IP) - ax(RS_IP)) * eo(rng(t, ti + .2, ti + 1.6)))
        chip(t, 'सूरज की ऊँचाई · 1 जनवरी 2027', 44, CREAM, 0, .5 - 165 / 1920, -1, fade=.01)
        for h in range(6, 17, 2): u, v = proj((ax(h), 0, -.4)); chip(t, f'{h:02d}', 34, ICE, u, v, -1, font=MONO, fade=.01)
        u, v = proj((OA.x + 3.3, 0, -.4)); chip(t, 'IST', 34, ICE, u, v, -1, font=MONO, fade=.01)
        u, v = proj(((ax(N_IP) + ax(N_DG)) / 2 + 1.25, 0, 5.75)); chip(t, 'करीब 13 मिनट', 44, CREAM, u, v, tn + .3)
        u, v = proj((ax(RS_DG) - .2, 0, az(altitude_peak_dg) + .5)); u2, v2 = proj((ax(14.7), 0, 3.9)); chip(t, 'डोंग · 10 घंटे 24 मिनट', 44, ICE, u2, v2, td + .5)
        u3, v3 = proj((ax(8.0), 0, 4.8)); chip(t, 'यहाँ · 11 घंटे 45 मिनट', 44, GOLD, u3, v3, ti + .5)
        u4, v4 = proj((ax(RS_IP), 0, -.8)); chip(t, S_IP, 34, GOLD, u4 - .06, v4 - .01, ti + 1.0, font=MONO); u5, v5 = proj((ax(RS_DG), 0, -1.4)); chip(t, S_DG, 34, ICE, u5 + .08, v5 - .01, td + 1.0, font=MONO)
    elif k == 5:
        active('chart'); cd.shift_y = -.12; D_ = 18.6; look((OC.x, -D_, 3.3), (OC.x, 0, 3.3), (0, 0, 1))
        te = s0 + .3; CH['curve'].data.bevel_factor_end = eo(rng(t, te, te + 4.0)); ta = WC('g6', 'सर्दियों', 3.5)
        CH['zone_s'].scale.x = max(.0001, cx_(i_b) - cx_(i_a)) * eo(rng(t, ta, ta + 1.0)); CH['zone_n'].scale.x = max(.0001, cx_(364) - cx_(i_b)) * eo(rng(t, ta + 1.4, ta + 2.4))
        pc_ = eo(rng(t, te, te + 4.0)); BEAD_CH.location = along(PTS_CH, pc_ if pc_ < 1 else ((t - te - 4.0) * .16) % 1); BEAD_CH['vis'] = t > te + .05
        CH['x1']['vis'] = t > ta; CH['x2']['vis'] = t > ta + 1.4; CH['mark']['vis'] = CH['mline']['vis'] = t > s0 + 4.4
        chip(t, 'डोंग बनाम इंदिरा पॉइंट · समतल क्षितिज · मिनट', 36, CREAM, 0, .5 - 190 / 1920, -1, fade=.01)
        for mm, nm_ in ((2, 'NOV'), (4, 'JAN'), (6, 'MAR'), (8, 'MAY'), (10, 'JUL')):
            d_ = datetime.date(2026 + (1 if mm >= 4 else 0), (mm + 8) % 12 + 1, 1); i_ = (d_ - D0).days; u, v = proj((cx_(i_), 0, cz_(-66))); chip(t, nm_, 32, ICE, u + .0, v, -1, font=MONO, fade=.01)
        for m_ in (30, 0, -30): u, v = proj((OC.x - 3.85, 0, cz_(m_))); chip(t, f'{m_:+d}' if m_ else '0', 32, ICE, u, v, -1, font=MONO, fade=.01)
        u, v = proj((cx_((i_a + i_b) // 2), 0, cz_(24))); chip(t, 'दक्षिण पहले', 52, GOLD, u, v, ta + .3); u, v = proj((cx_(300), 0, cz_(-30))); chip(t, 'डोंग पहले', 52, ICE, u, v, ta + 1.8)
        u, v = proj((cx_(i_j) + 2.2, 0, cz_(GAPS[i_j][1]) - .3)); chip(t, f'1 जनवरी: +{GAPS[i_j][1]:.1f} मिनट', 40, CREAM, u, v, s0 + 4.6)
    else:
        active('lh'); cd.shift_y = -.13
        tcl = T_CLEAR; ths = G0['g7']
        sky_at(rng(t, ths - .2, tcl + 3.0) * 1.0 * (.15 + .85 * ss((t - ths) / (tcl + 3 - ths))) if False else lerp(.06, 1.0, ss((t - ths) / (tcl + 3.5 - ths))))
        # camera: crane down then lock; push-in during S9
        uc = eo(rng(t, ths, ths + 3.2)); push = eo(rng(t, tcl - 1.2, tcl + 4.0)); back = lerp(lerp(40, 29, uc), 22, push); height = lerp(lerp(18, 4.4, uc), 3.8, push)
        a_ = math.radians(113); lhcam(back, height, 3.6, lerp(lerp(4.0, 9.5, uc), 12.2, push)); cam.data.lens = 50
        e_sun = -1.28 + RATE * (t - tcl); sp = sun_place(e_sun); SUN.location = sp; SUNGLOW.location = sp; SUNGLOW.scale = (1, 1, 1); SUNLAMPO.location = sp; SUNLAMPO.rotation_euler = (sp - (OL + Vector((0, 0, 3)))).to_track_quat('-Z', 'Y').to_euler()
        SUNLAMP.energy = max(0, min(3.0, (e_sun + 2) * .9)); SUN['vis'] = True; SUNGLOW['vis'] = True; SUNGLOW2.location = sp; SUNGLOW3.location = sp; SUNGLOW2['vis'] = SUNGLOW3['vis'] = True
        sink = ss((t - WC('g7', 'सुनामी', 2.8)) / 1.6) * .85; LHG.location = OL + Vector((0, 0, -sink)); LHG.rotation_euler = (0, 0, t * 1.3); WV.time_offset = t * 1.0
        for (c, dx, dz, sz), i in zip(CLOUDS, range(len(CLOUDS))):
            cover = 1 - ss((t - (T_CLEAR - 2.8)) / 3.6)                                 # the bank drifts away after the verdict
            if t < B[7]: pos_x = -30.0 + 25 * 0.0
            c.location = (OL + LHD * 120 + LHL * (-(dx * 1.4) + (1 - cover) * 60 + 6) + Vector((0, 0, 3.6 + 8 + dz)))
            c.scale = (7 + (i % 4) * 2.4, 2.5, 1.6 + (i % 3) * .5); c['vis'] = (t >= B[7] - 1.0) and (cover > .02)
            c2 = CLOUDS2[i]; c2.location = c.location + Vector((0, 0, -1.3)) + LHL * 1.2; c2.scale = (c.scale.x * .95, 2.3, 1.1); c2['vis'] = c['vis']
            if i < 9: c3 = CLOUDS3[i]; c3.location = c.location + Vector((0, 0, 1.25)) + LHL * (-.6 + i * .15); c3.scale = (c.scale.x * .55, 1.9, 1.05 + (i % 3) * .25); c3['vis'] = c['vis']
        PH = lambda a_, b_: rng(t, a_, b_)
        if k == 6:
            chip(t, 'ग्रेट निकोबार · इंदिरा पॉइंट', 64, CREAM, 0, .5 - 255 / 1920, ths + .1); chip(t, 'भारत का सबसे दक्षिणी बिंदु', 40, GOLD, 0, .5 - 335 / 1920, ths + .5)
            chip(t, 'चित्रण · असली मीनार नहीं · मीनार 35 मी.', 32, ICE, 0, .5 - 395 / 1920, ths + .9)
            ts_ = WC('g7', 'सुनामी', 2.8); chip(t, '2004 की सुनामी: ज़मीन 4.25 मी. धँसी', 46, CORAL, 0, .5 - 470 / 1920, ts_ + .2); chip(t, 'रिपोर्टेड · विकिपीडिया · पैमाने पर', 32, ICE, 0, .5 - 530 / 1920, ts_ + .5)
        elif k == 7:
            chip(t, 'हिसाब है, गारंटी नहीं', 80, CORAL, 0, .5 - 255 / 1920, s0 + .1); chip(t, 'समतल समुद्री क्षितिज मानकर · मौसम नहीं जोड़ा', 38, CREAM, 0, .5 - 345 / 1920, s0 + .7)
            chip(t, 'बादल हुए तो सूरज दिखेगा ही नहीं', 44, CREAM, 0, .5 - 420 / 1920, WC('g8', 'बादल', 1.6)); chip(t, 'रिपोर्ट के मुताबिक पाबंदियाँ · आदेश हमने नहीं देखा', 32, CORAL, 0, .5 - 500 / 1920, WC('g8', 'पाबंदियों', 3.5)); chip(t, 'स्क्रीन से ही देखें', 44, GOLD, 0, .5 - 560 / 1920, WC('g8', 'स्क्रीन', 4.6))
        else:
            clk = geo.hms(5 + 25 / 60 + 37 / 3600 + (t - tcl) * CLK_X / 3600)
            chip(t, clk[:8] + ' IST', 92, CREAM, 0, .5 - 255 / 1920, -1, TEND, font=MONO, fade=.01); chip(t, f'समय-लैप्स ×{int(CLK_X)}', 38, ICE, 0, .5 - 345 / 1920, -1, TEND, fade=.01)
            chip(t, 'सूर्योदय · पहली किरण', 56, GOLD, 0, .5 - 430 / 1920, tcl, TEND); chip(t, 'ग्रेट निकोबार · हिसाब से 05:25:37', 32, CREAM, 0, .5 - 500 / 1920, tcl + .3, TEND, font=KH)
            chip(t, 'नया साल मुबारक', 120, GOLD, 0, .5 - 640 / 1920, WC('g9', 'मुबारक', 1.4), TEND, outline=(INKD, 6))
altitude_peak_ip = geo.altitude(geo.IP[1], geo.IP[0], UNIT, N_IP); altitude_peak_dg = geo.altitude(geo.DONG[1], geo.DONG[0], UNIT, N_DG)
for o in SETS['lh']: o['vis'] = True
os.makedirs(OUT, exist_ok=True)
NONLAB = [o for o in bpy.data.objects if o.type != 'CAMERA' and not o.name.startswith('Plane')]
for f in ([int(x) for x in os.environ['FRAMES'].split(',')] if os.environ.get('FRAMES') else range(F0, F1)):
    fp = f'{OUT}/f{f:05d}.png'
    if os.path.exists(fp): continue
    t = f / FPS; VIS.clear(); frame(t); apply_vis()
    for o in LABELS.values(): o.hide_render = True
    sc.render.filepath = f'{OUT}/b{f:05d}.png'; bpy.ops.render.render(write_still=True)
    labs = list(LABELS.values()); others = [o for o in bpy.data.objects if o.type not in ('CAMERA',) and o not in labs]
    for o in VIS: o.hide_render = False
    BT.render_overlay(f'{OUT}/o{f:05d}.png', VIS, others, samples=4)
    BT.composite(f'{OUT}/b{f:05d}.png', f'{OUT}/o{f:05d}.png', fp); os.remove(f'{OUT}/b{f:05d}.png'); os.remove(f'{OUT}/o{f:05d}.png')
