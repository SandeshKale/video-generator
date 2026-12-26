#!/usr/bin/env python3
"""Regenerates site/skychart.js for the Mangal (Mars opposition) reel.

Everything here is COMPUTED, not measured.
  Engine A  : JPL DE421 (PyPI `de421` + `jplephem`) for Mars, Jupiter, Sun, Moon, Earth
              (positions, light-time iterated) + ERFA `atco13` for the observer-apparent
              step (precession-nutation, aberration, light deflection, Earth rotation,
              topocentric parallax, standard refraction). Star positions (J2000 + proper
              motion) are taken from the PyEphem star catalogue.
  Engine B  : PyEphem 4.2.1 (VSOP87/ELP-class), used only as an independent cross-check.
Observer: New Delhi 28.6139 N, 77.2090 E, 0 m (sea level). UT1-UTC taken as 0.
Refraction: 1013.25 hPa, 15 C, 50% humidity, 0.55 um (alt/az in the file are apparent, refracted).
Separations are computed from UNREFRACTED topocentric directions.

Run (from anywhere):  python3 reels/science/reel-mangal/research/sky_check.py
Needs: pip install de421 jplephem ephem pyerfa numpy   (astropy pulls in pyerfa)
Writes ../site/skychart.js and prints the cross-check report (save it as sky_check.txt).
Do not run with other jobs that read the same file; it only reads installed packages.
"""
import os, sys, json, math
from datetime import datetime, timedelta, timezone

import numpy as np
import erfa
import ephem
import de421
from jplephem import Ephemeris

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_JS = os.path.join(HERE, '..', 'site', 'skychart.js')

LAT, LON, ELEV = 28.6139, 77.2090, 0.0
C_KMS = 299792.458
AU_KM = 149597870.7
IST = timedelta(hours=5, minutes=30)
EPH = Ephemeris(de421)
EMRAT = EPH.EMRAT
DEG = math.pi / 180.0

# ------------------------------------------------------------------ time helpers
def utc_dt(y, mo, d, h=0, mi=0, s=0.0):
    return datetime(y, mo, d, h, mi, int(s), int((s % 1) * 1e6), tzinfo=timezone.utc)

def ist_to_utc(y, mo, d, h, mi):
    return utc_dt(y, mo, d, h, mi) - IST

def utc2(dt):
    """two-part UTC JD for ERFA"""
    s = dt.second + dt.microsecond / 1e6
    rc, u1, u2 = 0, *erfa.dtf2d('UTC', dt.year, dt.month, dt.day, dt.hour, dt.minute, s)
    return u1, u2

def jd_tdb(dt):
    """TDB~TT Julian date used for DE421 (TDB-TT < 2 ms ignored)"""
    u1, u2 = utc2(dt)
    t1, t2 = erfa.utctai(u1, u2)
    t1, t2 = erfa.taitt(t1, t2)
    return t1 + t2

def jd_to_dt(jd_tt):
    """inverse of jd_tdb to UTC datetime (for report only)"""
    t1, t2 = jd_tt, 0.0
    a1, a2 = erfa.tttai(t1, t2)
    u1, u2 = erfa.taiutc(a1, a2)
    y, mo, d, fd = erfa.d2dtf('UTC', 6, u1, u2)
    h, mi, s, f = fd
    return utc_dt(y, mo, d, h, mi, s + f / 1e6)

def ist_str(dt, secs=False):
    t = dt + IST
    return t.strftime('%a %d %b %Y %H:%M:%S IST' if secs else '%a %d %b %Y %H:%M IST')

# ------------------------------------------------------------------ DE421 vectors (km, ICRF, SSB origin)
def v_earth(jd):
    emb = np.array(EPH.position('earthmoon', jd)).ravel()
    mo = np.array(EPH.position('moon', jd)).ravel()      # geocentric Moon
    return emb - mo / (1.0 + EMRAT)

def v_moon_geo(jd):
    return np.array(EPH.position('moon', jd)).ravel()

def v_planet(name, jd):
    return np.array(EPH.position(name, jd)).ravel()

def v_sun(jd):
    return np.array(EPH.position('sun', jd)).ravel()

def bary(name, jd):
    if name == 'sun': return v_sun(jd)
    if name == 'moon': return v_earth(jd) + v_moon_geo(jd)
    return v_planet(name, jd)

def emit_position(name, jd):
    """barycentric position of the body at the light-emission instant (km)"""
    E = v_earth(jd)
    d = np.linalg.norm(bary(name, jd) - E)
    for _ in range(6):
        B = bary(name, jd - d / C_KMS / 86400.0)
        d = np.linalg.norm(B - E)
    return B, d

def geo_dist(name, jd):
    return float(np.linalg.norm(bary(name, jd) - v_earth(jd)))

# ------------------------------------------------------------------ observer-apparent via ERFA
def observed(ra, dec, px_arcsec, dt, refract=True):
    u1, u2 = utc2(dt)
    phpa = 1013.25 if refract else 0.0
    aob, zob, hob, dob, rob, eo = erfa.atco13(ra, dec, 0.0, 0.0, px_arcsec, 0.0, u1, u2, 0.0,
                                              LON * DEG, LAT * DEG, ELEV, 0.0, 0.0,
                                              phpa, 15.0, 0.5, 0.55)
    return (90.0 - zob / DEG), (aob / DEG)

def body_altaz(name, dt, refract=True):
    jd = jd_tdb(dt)
    B, d = emit_position(name, jd)
    D = float(np.linalg.norm(B))
    ra = math.atan2(B[1], B[0]); dec = math.asin(B[2] / D)
    px = 206264.806247 * AU_KM / D           # arcsec; ERFA treats the body as at barycentric distance D
    return observed(ra, dec, px, dt, refract)

# stars from the PyEphem catalogue (J2000 astrometric incl. proper motion at the date)
def star_radec(name, dt):
    s = ephem.star(name)
    o = ephem.Observer(); o.date = ephem.Date(dt.replace(tzinfo=None)); o.epoch = '2000'
    s.compute(o)
    return float(s.a_ra), float(s.a_dec), float(s.mag)

def star_altaz(name, dt, refract=True):
    ra, dec, mag = star_radec(name, dt)
    alt, az = observed(ra, dec, 0.0, dt, refract)
    return alt, az, mag

# ------------------------------------------------------------------ magnitudes
def phase_angle_deg(name, jd):
    """Sun-body-Earth angle, deg"""
    E = v_earth(jd)
    B, d = emit_position(name, jd)
    S = v_sun(jd)
    to_sun = S - B; to_earth = E - B
    c = np.dot(to_sun, to_earth) / (np.linalg.norm(to_sun) * np.linalg.norm(to_earth))
    return math.degrees(math.acos(max(-1, min(1, c))))

def mag_planet(name, dt):
    jd = jd_tdb(dt)
    B, d = emit_position(name, jd)
    r = np.linalg.norm(B - v_sun(jd)) / AU_KM
    dd = d / AU_KM
    a = phase_angle_deg(name, jd)
    L = 5 * math.log10(r * dd)
    if name == 'mars':      # Mallama & Hilton 2018
        return -1.601 + L + 0.02267 * a - 0.0001302 * a * a, a, r, dd
    if name == 'jupiter':   # Mallama & Hilton 2018
        return -9.395 + L - 3.7e-4 * a + 6.16e-4 * a * a, a, r, dd
    raise ValueError(name)

def moon_info(dt):
    jd = jd_tdb(dt)
    M = v_moon_geo(jd)                       # Earth -> Moon
    S = v_sun(jd) - v_earth(jd)              # Earth -> Sun
    dm = np.linalg.norm(M); ds = np.linalg.norm(S)
    cpsi = np.dot(M, S) / (dm * ds)
    psi = math.acos(max(-1, min(1, cpsi)))   # elongation
    i = math.atan2(ds * math.sin(psi), dm - ds * math.cos(psi))   # Sun-Moon-Earth phase angle
    k = (1 + math.cos(i)) / 2
    idg = math.degrees(i)
    mag = -12.73 + 0.026 * idg + 4e-9 * idg ** 4       # Allen (Astrophysical Quantities)
    return k, idg, mag, math.degrees(psi), dm

# ------------------------------------------------------------------ objects
HI = {
    'mars': 'मंगल', 'jupiter': 'बृहस्पति', 'moon': 'चंद्रमा',
    'Regulus': 'सिंह तारा रेगुलस', 'Pollux': 'पोलक्स', 'Castor': 'कैस्टर', 'Procyon': 'प्रोसायन',
    'Sirius': 'व्याध (सिरियस)', 'Betelgeuse': 'आर्द्रा (बेटेलज्यूस)', 'Capella': 'ब्रह्महृदय (कैपेला)',
    'Arcturus': 'स्वाति (आर्कटुरस)', 'Aldebaran': 'रोहिणी (एल्डेबारन)', 'Rigel': 'रिगेल',
    'Spica': 'चित्रा (स्पाइका)',
}
EN = {'mars': 'Mars', 'jupiter': 'Jupiter', 'moon': 'Moon'}
STARS = ['Regulus', 'Pollux', 'Castor', 'Procyon', 'Sirius', 'Betelgeuse', 'Capella',
         'Arcturus', 'Aldebaran', 'Rigel', 'Spica']

def all_objects(dt, refract=True):
    """engine A list of dicts incl. alt/az/mag"""
    out = []
    jd = jd_tdb(dt)
    for p in ('mars', 'jupiter'):
        alt, az = body_altaz(p, dt, refract)
        out.append(dict(id=p, nameHi=HI[p], nameEn=EN[p], alt=alt, az=az, mag=mag_planet(p, dt)[0], kind='planet'))
    alt, az = body_altaz('moon', dt, refract)
    out.append(dict(id='moon', nameHi=HI['moon'], nameEn='Moon', alt=alt, az=az, mag=moon_info(dt)[2], kind='moon'))
    for s in STARS:
        alt, az, mag = star_altaz(s, dt, refract)
        out.append(dict(id=s.lower(), nameHi=HI[s], nameEn=s, alt=alt, az=az, mag=mag, kind='star'))
    return out

def unit_altaz(alt, az):
    a, z = alt * DEG, az * DEG
    return np.array([math.cos(a) * math.sin(z), math.cos(a) * math.cos(z), math.sin(a)])

def sep_deg(alt1, az1, alt2, az2):
    c = float(np.dot(unit_altaz(alt1, az1), unit_altaz(alt2, az2)))
    return math.degrees(math.acos(max(-1, min(1, c))))

# ------------------------------------------------------------------ engine B (PyEphem)
def pe_observer(dt):
    o = ephem.Observer()
    o.lat = str(LAT); o.lon = str(LON); o.elevation = ELEV
    o.pressure = 1013.25; o.temp = 15
    o.date = ephem.Date(dt.replace(tzinfo=None))
    return o

def pe_objects(dt):
    o = pe_observer(dt)
    out = {}
    for p, b in (('mars', ephem.Mars()), ('jupiter', ephem.Jupiter()), ('moon', ephem.Moon())):
        b.compute(o)
        out[p] = dict(alt=math.degrees(b.alt), az=math.degrees(b.az), mag=float(b.mag), phase=float(getattr(b, 'phase', 0)))
    for s in STARS:
        b = ephem.star(s); b.compute(o)
        out[s.lower()] = dict(alt=math.degrees(b.alt), az=math.degrees(b.az), mag=float(b.mag))
    return out

# ------------------------------------------------------------------ root finding
def golden_min(f, lo, hi, tol=1e-9):
    g = (math.sqrt(5) - 1) / 2
    a, b = lo, hi
    c, d = b - g * (b - a), a + g * (b - a)
    fc, fd = f(c), f(d)
    while abs(b - a) > tol:
        if fc < fd:
            b, d, fd = d, c, fc; c = b - g * (b - a); fc = f(c)
        else:
            a, c, fc = c, d, fd; d = a + g * (b - a); fd = f(d)
    return (a + b) / 2

def bisect(f, lo, hi, n=80):
    flo = f(lo)
    for _ in range(n):
        mid = (lo + hi) / 2; fm = f(mid)
        if (fm < 0) == (flo < 0): lo, flo = mid, fm
        else: hi = mid
    return (lo + hi) / 2

def ecl_lon(v, jd):
    eps = math.radians(23.439291111)
    x, y, z = v
    return math.degrees(math.atan2(y * math.cos(eps) + z * math.sin(eps), x)) % 360

def opposition_jd(jd_lo, jd_hi):
    def f(jd):
        E = v_earth(jd)
        d = (ecl_lon(bary('mars', jd) - E, jd) - ecl_lon(v_sun(jd) - E, jd)) % 360 - 180
        return d
    return bisect(f, jd_lo, jd_hi)

def closest_jd(center_dt, half_days):
    c = jd_tdb(center_dt)
    j = golden_min(lambda jd: geo_dist('mars', jd), c - half_days, c + half_days)
    return j, geo_dist('mars', j)

# ================================================================== main
def main():
    P = lambda *a: print(*a)
    P('Mars reel sky check  (all values COMPUTED, not measured)')
    P('Engine A: JPL DE421 (de421 %s, jplephem) + ERFA atco13 | Engine B: PyEphem %s' % ('2008.1', ephem.__version__))
    P('Observer: New Delhi %.4f N %.4f E, %.0f m; refraction 1013.25 hPa 15 C; UT1-UTC = 0' % (LAT, LON, ELEV))
    P()

    snaps_ist = {'19': (2027, 2, 19, 19, 0), '21': (2027, 2, 19, 21, 0), '23': (2027, 2, 19, 23, 0)}
    snap = {}
    worst = dict(alt=0, az=0, ang=0, mag=0, who='')
    moon21 = None
    seps21 = None
    for key, spec in snaps_ist.items():
        dt = ist_to_utc(*spec)
        A = all_objects(dt)
        B = pe_objects(dt)
        P('=== %s IST (%s UTC)  apparent (refracted) alt/az; az from N through E' % (dt.__add__(IST).strftime('%H:%M'), dt.strftime('%H:%M')))
        P('%-11s %7s %7s %6s | %7s %7s %6s | %6s %6s %6s %7s' % ('object', 'alt', 'az', 'mag', 'altPE', 'azPE', 'magPE', 'dAlt', 'dAz', 'dMag', 'dAng'))
        keep = []
        for o in A:
            b = B[o['id']]
            dalt = o['alt'] - b['alt']
            daz = (o['az'] - b['az'] + 180) % 360 - 180
            dang = sep_deg(o['alt'], o['az'], b['alt'], b['az'])
            dmag = o['mag'] - b['mag']
            P('%-11s %7.2f %7.2f %6.2f | %7.2f %7.2f %6.2f | %6.2f %6.2f %6.2f %7.3f' % (o['nameEn'], o['alt'], o['az'], o['mag'], b['alt'], b['az'], b['mag'], dalt, daz, dmag, dang))
            if o['alt'] > -1.0 or o['kind'] != 'star':
                worst_check = True
                for k, v in (('alt', abs(dalt)), ('az', abs(daz) * math.cos(max(o['alt'], 0) * DEG)), ('ang', dang)):
                    if v > worst[k]:
                        worst[k] = v; worst['who'] += ''
                if o['kind'] != 'star' or o['alt'] > 0:
                    if abs(dmag) > worst['mag']: worst['mag'] = abs(dmag)
            # keep for the file: planets+moon always, stars only if above the horizon
            if o['kind'] != 'star' or o['alt'] > 0.0:
                keep.append(dict(id=o['id'], nameHi=o['nameHi'], nameEn=o['nameEn'],
                                 alt=round(o['alt'], 1), az=round(o['az'], 1),
                                 mag=round(o['mag'], 2), kind=o['kind']))
        below = ', '.join(o['nameEn'] for o in A if o['kind'] == 'star' and o['alt'] <= 0) or 'none'
        P('  (stars below the horizon at this time are omitted from the file: %s)' % below)
        snap[key] = keep
        P()
        if key == '21':
            # separations from unrefracted topocentric directions
            U = {o['id']: o for o in all_objects(dt, refract=False)}
            sj = sep_deg(U['mars']['alt'], U['mars']['az'], U['jupiter']['alt'], U['jupiter']['az'])
            sm = sep_deg(U['mars']['alt'], U['mars']['az'], U['moon']['alt'], U['moon']['az'])
            sr = sep_deg(U['mars']['alt'], U['mars']['az'], U['regulus']['alt'], U['regulus']['az'])
            seps21 = dict(marsJupiter=round(sj, 1), marsMoon=round(sm, 1), marsRegulus=round(sr, 1))
            # PyEphem separations (apparent, refracted) as cross-check
            o = pe_observer(dt)
            mars, jup, moon = ephem.Mars(), ephem.Jupiter(), ephem.Moon()
            reg = ephem.star('Regulus')
            for b in (mars, jup, moon, reg): b.compute(o)
            pe_s = dict(marsJupiter=math.degrees(ephem.separation((mars.az, mars.alt), (jup.az, jup.alt))),
                        marsMoon=math.degrees(ephem.separation((mars.az, mars.alt), (moon.az, moon.alt))),
                        marsRegulus=math.degrees(ephem.separation((mars.az, mars.alt), (reg.az, reg.alt))))
            P('Separations at 21:00 IST (A: unrefracted topocentric; B: PyEphem alt/az, refracted):')
            for k in ('marsJupiter', 'marsMoon', 'marsRegulus'):
                P('  %-12s A %.2f deg   B %.2f deg   diff %.3f' % (k, {'marsJupiter': sj, 'marsMoon': sm, 'marsRegulus': sr}[k], pe_s[k], {'marsJupiter': sj, 'marsMoon': sm, 'marsRegulus': sr}[k] - pe_s[k]))
                worst['ang'] = max(worst['ang'], abs({'marsJupiter': sj, 'marsMoon': sm, 'marsRegulus': sr}[k] - pe_s[k]))
            k, idg, mmag, elong, dm = moon_info(dt)
            moon_pe = ephem.Moon(); moon_pe.compute(pe_observer(dt))
            P('Moon: illuminated fraction %.4f (PyEphem %.2f%%), phase angle %.2f deg, elongation %.2f deg, distance %.0f km, mag %.2f (Allen) vs PyEphem %.2f'
              % (k, float(moon_pe.phase), idg, elong, dm, mmag, float(moon_pe.mag)))
            moon21 = dict(fraction=round(k, 3), phaseDeg=round(idg, 1), sepFromMarsDeg=round(sm, 1))
            worst['moonFrac'] = abs(k * 100 - float(moon_pe.phase))
            for p in ('mars', 'jupiter'):
                m, a, r, d = mag_planet(p, dt)
                P('%s: mag %.2f (Mallama&Hilton 2018), phase angle %.2f deg, r_sun %.4f AU, d_earth %.4f AU' % (p, m, a, r, d))
            P()

    # ------------------------------------------------------------ rise, transit, opposition
    t0 = ist_to_utc(2027, 2, 19, 16, 0)
    # rise = geometric (unrefracted) altitude -0.5667 deg (standard 34' refraction at the horizon);
    # ERFA's refraction model is not valid right at the horizon, so the refracted alt is not used here.
    def alt_mars(sec):
        return body_altaz('mars', t0 + timedelta(seconds=sec), refract=False)[0] + 0.5667
    secs = list(range(0, 4 * 3600, 60))
    rise_sec = None
    for a, b in zip(secs[:-1], secs[1:]):
        if alt_mars(a) < 0 <= alt_mars(b):
            rise_sec = bisect(alt_mars, a, b, 40); break
    rise_dt = t0 + timedelta(seconds=rise_sec)
    rise_az = body_altaz('mars', rise_dt, refract=False)[1]
    tc0 = ist_to_utc(2027, 2, 20, 0, 0)
    tc_sec = golden_min(lambda s: -body_altaz('mars', tc0 + timedelta(seconds=s))[0], 0, 5400, 0.5)
    tc_dt = tc0 + timedelta(seconds=tc_sec)
    tc_alt, tc_az = body_altaz('mars', tc_dt)
    # PyEphem cross-check of rise / transit
    o = pe_observer(t0); o.horizon = '0'
    pe_rise = o.next_rising(ephem.Mars()).datetime().replace(tzinfo=timezone.utc)
    pe_tr = o.next_transit(ephem.Mars()).datetime().replace(tzinfo=timezone.utc)
    alt21 = body_altaz('mars', ist_to_utc(2027, 2, 19, 21, 0))[0]
    P('Mars rise (geometric alt -0.5667): %s  az %.1f   [PyEphem %s, diff %.0f s]' % (ist_str(rise_dt, True), rise_az, ist_str(pe_rise, True), (rise_dt - pe_rise).total_seconds()))
    P('Mars culmination: %s  alt %.1f az %.1f   [PyEphem %s, diff %.0f s]' % (ist_str(tc_dt, True), tc_alt, tc_az, ist_str(pe_tr, True), (tc_dt - pe_tr).total_seconds()))
    P('Mars altitude at 21:00 IST: %.1f deg' % alt21)
    times = dict(marsRiseIST=(rise_dt + IST + timedelta(seconds=30)).strftime('%H:%M'), marsRiseAz=round(rise_az, 1),
                 marsAlt21=round(alt21, 1), marsCulminationIST=(tc_dt + IST + timedelta(seconds=30)).strftime('%H:%M'))
    worst['rise_s'] = abs((rise_dt - pe_rise).total_seconds()); worst['tr_s'] = abs((tc_dt - pe_tr).total_seconds())
    P()

    jo = opposition_jd(jd_tdb(utc_dt(2027, 2, 10)), jd_tdb(utc_dt(2027, 3, 1)))
    opp_dt = jd_to_dt(jo)
    jc, dmin = closest_jd(utc_dt(2027, 2, 20), 6.0)
    close_dt = jd_to_dt(jc)
    d_opp = geo_dist('mars', jo)
    P('Opposition 2027 (ecliptic longitude diff = 180, geometric): %s UTC = %s ; distance %.0f km (%.4f AU)' % (opp_dt.strftime('%Y-%m-%d %H:%M:%S'), ist_str(opp_dt), d_opp, d_opp / AU_KM))
    P('Closest approach 2027: %s UTC = %s ; distance %.0f km = %.3f crore km (%.4f AU); light time %.1f s' % (close_dt.strftime('%Y-%m-%d %H:%M:%S'), ist_str(close_dt), dmin, dmin / 1e7, dmin / AU_KM, dmin / C_KMS))
    P()

    # ------------------------------------------------------------ historical closest approaches
    cases = [(2003, utc_dt(2003, 8, 27), 6.0), (2018, utc_dt(2018, 7, 27), 8.0),
             (2025, utc_dt(2025, 1, 12), 6.0), (2027, utc_dt(2027, 2, 20), 6.0)]
    hist = []
    P('%-6s %-20s %-16s %-10s %-9s %-9s | PyEphem km  diff km' % ('year', 'date UTC', 'km', 'crore', 'AU', 'x/2027'))
    for yr, dt, hd in cases:
        j, dk = closest_jd(dt, hd)
        hist.append((yr, jd_to_dt(j), dk))
    d27 = hist[-1][2]
    out_d = []
    for yr, dt, dk in hist:
        ob = ephem.Observer(); ob.date = ephem.Date(dt.replace(tzinfo=None)); m = ephem.Mars(); m.compute(ob)
        pe_km = float(m.earth_distance) * AU_KM
        P('%-6d %-20s %-16.0f %-10.3f %-9.4f %-9.3f | %-12.0f %.0f' % (yr, dt.strftime('%Y-%m-%d %H:%M'), dk, dk / 1e7, dk / AU_KM, d27 / dk, pe_km, dk - pe_km))
        rec = dict(year=yr, date=dt.strftime('%Y-%m-%d'), km=int(round(dk)), crore=round(dk / 1e7, 2), ratioTo2027=round(d27 / dk, 2))
        if yr == 2018: rec['note'] = 'minimum distance 2018-07-31; the opposition itself was 2018-07-27'
        out_d.append(rec)
        worst['dist_km'] = max(worst.get('dist_km', 0), abs(dk - pe_km))
    # task also named 2018-07-27 (the opposition date); report the distance on that date too
    j27 = jd_tdb(utc_dt(2018, 7, 27, 12))
    P('(2018-07-27 12:00 UTC itself, the opposition day: %.0f km; the true minimum is on %s)' % (geo_dist('mars', j27), hist[1][1].strftime('%Y-%m-%d')))
    P('ratioTo2027 = distance in 2027 / distance in that year ("2027 is N times farther"). Dates are the true minimum-distance days.')
    P()
    for yr, dt, dk in hist:
        P('  %d: Mars at %.2f crore km  | Earth-Moon distances: %.0f | light %.0f s = %.2f min' % (yr, dk / 1e7, dk / 384400.0, dk / C_KMS, dk / C_KMS / 60))
    P()

    # ------------------------------------------------------------ summary of disagreement
    P('MAX ENGINE DISAGREEMENT (A = DE421+ERFA vs B = PyEphem), objects above the horizon, snapshots 19/21/23 IST:')
    P('  altitude  %.3f deg' % worst['alt'])
    P('  azimuth   %.3f deg (x cos alt)' % worst['az'])
    P('  (stars below the horizon excluded; ERFA refraction is not valid right at the horizon, so alt < ~5 deg is less certain)')
    P('  on-sky    %.3f deg (great circle between the two alt/az directions, incl. separations)' % worst['ang'])
    P('  magnitude %.2f' % worst['mag'])
    P('  Moon illuminated %% %.2f' % worst['moonFrac'])
    P('  Mars rise/transit time %.0f s / %.0f s' % (worst['rise_s'], worst['tr_s']))
    P('  Mars-Earth distance (DE421 geometric vs PyEphem) %.0f km' % worst['dist_km'])

    # ------------------------------------------------------------ write the file
    sky = dict(
        place='New Delhi 28.6139 N, 77.2090 E, 0 m',
        utc='2027-02-19T15:30:00Z',
        ist='2027-02-19 21:00 IST',
        objects=snap['21'],
        snap=snap,
        moon=moon21,
        seps=seps21,
        times=times,
        distances=out_d,
        oppositionUTC=opp_dt.strftime('%Y-%m-%d %H:%M'),
        oppositionIST=(opp_dt + IST).strftime('%Y-%m-%d %H:%M'),
        oppositionKm=int(round(d_opp)),
        closestUTC=close_dt.strftime('%Y-%m-%d %H:%M'),
        closestIST=(close_dt + IST).strftime('%Y-%m-%d %H:%M'),
    )
    hdr = ('// NOTE: every value in this file is COMPUTED, not measured (regenerate with research/sky_check.py).\n'
           '// Engine: JPL DE421 (PyPI de421 + jplephem) for Mars/Jupiter/Sun/Moon/Earth with light-time, ERFA atco13 for the\n'
           '// observer-apparent step (precession-nutation, aberration, topocentric, refraction 1013.25 hPa 15 C); star positions\n'
           '// from the PyEphem catalogue. Cross-checked against PyEphem 4.2.1 (max disagreement: see research/sky_check.txt).\n'
           '// Site: New Delhi 28.6139 N 77.2090 E, 0 m. Angles in degrees (alt = apparent/refracted, az from North through East).\n'
           '// ratioTo2027 = how many times FARTHER 2027 is than that year. Separations use unrefracted topocentric directions.\n'
           '// Magnitudes: Mars/Jupiter Mallama & Hilton 2018, Moon Allen formula, stars from the catalogue. Not a published ephemeris table.\n')
    with open(OUT_JS, 'w', encoding='utf-8') as f:
        f.write(hdr)
        f.write('window.SKY = ' + json.dumps(sky, ensure_ascii=False, indent=1) + ';\n')
    P()
    P('wrote', os.path.normpath(OUT_JS))

if __name__ == '__main__':
    main()
