"""Solar geometry (NOAA/Meeus equations, same as research/noaa_check.py) for the film: sun vector, altitude arcs, sunrise per day.
Everything here is a pure function of the date and time, so every frame of the film is too."""
import math, datetime
IP = (93.8267, 6.7528)          # lon, lat (Great Nicobar page coordinates; alt. coordinates move sunrise by 3 s)
DONG = (97.0, 28.0667)
def _sun(jd):
    T = (jd - 2451545.0) / 36525
    L0 = (280.46646 + T * (36000.76983 + T * 0.0003032)) % 360; M = 357.52911 + T * (35999.05029 - 0.0001537 * T); e = 0.016708634 - T * (0.000042037 + 0.0000001267 * T)
    Mr = math.radians(M); C = math.sin(Mr) * (1.914602 - T * (0.004817 + 0.000014 * T)) + math.sin(2 * Mr) * (0.019993 - 0.000101 * T) + math.sin(3 * Mr) * 0.000289
    om = 125.04 - 1934.136 * T; app = L0 + C - 0.00569 - 0.00478 * math.sin(math.radians(om))
    eps = 23 + (26 + (21.448 - T * (46.815 + T * (0.00059 - T * 0.001813))) / 60) / 60 + 0.00256 * math.cos(math.radians(om))
    decl = math.degrees(math.asin(math.sin(math.radians(eps)) * math.sin(math.radians(app))))
    yy = math.tan(math.radians(eps / 2)) ** 2; L0r = math.radians(L0)
    eqt = 4 * math.degrees(yy * math.sin(2 * L0r) - 2 * e * math.sin(Mr) + 4 * e * yy * math.sin(Mr) * math.cos(2 * L0r) - 0.5 * yy * yy * math.sin(4 * L0r) - 1.25 * e * e * math.sin(2 * Mr))
    return decl, eqt
def jd_ist(date, hours):            # Julian date for IST clock `hours` after midnight of `date`
    return date.toordinal() + 1721424.5 + (hours - 5.5) / 24
def sunrise_ist(lat, lon, date):
    est = 6.0
    for _ in range(4):
        decl, eqt = _sun(jd_ist(date, est))
        ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(math.radians(lat)) * math.cos(math.radians(decl))) - math.tan(math.radians(lat)) * math.tan(math.radians(decl))))
        est = (720 - 4 * lon - eqt - 4 * ha) / 60 + 5.5
    return est, decl
def sunset_ist(lat, lon, date):
    est = 17.0
    for _ in range(4):
        decl, eqt = _sun(jd_ist(date, est))
        ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(math.radians(lat)) * math.cos(math.radians(decl))) - math.tan(math.radians(lat)) * math.tan(math.radians(decl))))
        est = (720 - 4 * lon + 4 * ha - eqt) / 60 + 5.5
    return est
def noon_ist(lon, date):
    decl, eqt = _sun(jd_ist(date, 11.5)); return (720 - 4 * lon - eqt) / 60 + 5.5
def altitude(lat, lon, date, hours):
    decl, eqt = _sun(jd_ist(date, hours)); utm = (hours - 5.5) * 60
    H = math.radians((utm + eqt) / 4 + lon - 180)           # hour angle: 0 at solar noon
    s = math.sin(math.radians(lat)) * math.sin(math.radians(decl)) + math.cos(math.radians(lat)) * math.cos(math.radians(decl)) * math.cos(H)
    return math.degrees(math.asin(max(-1, min(1, s))))
def sun_vec(date, hours):
    """Unit vector from Earth's centre to the Sun in the globe frame (x toward lon 0 / lat 0, z north)."""
    decl, eqt = _sun(jd_ist(date, hours)); utm = (hours - 5.5) * 60
    lam = math.radians((720 - eqt - utm) / 4)               # sub-solar longitude (deg east)
    d = math.radians(decl); return (math.cos(d) * math.cos(lam), math.cos(d) * math.sin(lam), math.sin(d))
def hms(h):
    s = int(round(h * 3600)); return f'{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}'
def gap_series(start=datetime.date(2026, 9, 1), n=365):
    out = []
    for i in range(n):
        d = start + datetime.timedelta(days=i); a = sunrise_ist(IP[1], IP[0], d)[0]; b = sunrise_ist(DONG[1], DONG[0], d)[0]
        out.append((d, (b - a) * 60))
    return out
def haversine_km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[1], a[0], b[1], b[0])); h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(h))
if __name__ == '__main__':
    D = datetime.date(2027, 1, 1)
    for n, p in (('IP', IP), ('Dong', DONG)):
        r, dec = sunrise_ist(p[1], p[0], D); print(n, hms(r), 'sunset', hms(sunset_ist(p[1], p[0], D)), 'noon', hms(noon_ist(p[0], D)), 'maxalt', round(altitude(p[1], p[0], D, noon_ist(p[0], D)), 1))
    g = gap_series(); fl = [(g[i][0].isoformat(), round(g[i][1], 1)) for i in range(1, len(g)) if (g[i][1] > 0) != (g[i - 1][1] > 0)]; print('flips', fl)
    print('1 Jan gap', [round(x[1], 1) for x in g if x[0] == D], 'IP-Dong km', round(haversine_km(IP, DONG)))
    print('sun vec at IP sunrise', sun_vec(D, 5.4269))
