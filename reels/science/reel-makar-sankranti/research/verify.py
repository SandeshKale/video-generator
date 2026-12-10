#!/usr/bin/env python3
"""Independent check of the Makar Sankranti 2027 numbers (PyEphem, Delhi 28.6139N 77.2090E, IST = UTC+5:30).
Sun entry into sidereal Makara = apparent ecliptic longitude of date minus Lahiri ayanamsa reaches 270 deg."""
import ephem, math, datetime as dt
IST = dt.timedelta(hours=5, minutes=30)
def ist(d): return (ephem.Date(d).datetime() + IST)
obs = ephem.Observer(); obs.lat, obs.lon = '28.6139', '77.2090'; obs.elevation = 216; obs.pressure = 0; obs.horizon = '-0:34'
def rise_set(y, m, d):
    obs.date = dt.datetime(y, m, d, 0, 0) - IST   # local midnight
    sr = ist(obs.next_rising(ephem.Sun(), use_center=False)); ss = ist(obs.next_setting(ephem.Sun(), use_center=False)); return sr, ss
for y, m, d in [(2026, 12, 21), (2026, 12, 22), (2026, 12, 23), (2027, 1, 14), (2027, 1, 15)]:
    sr, ss = rise_set(y, m, d); L = ss - sr
    print(f'{y}-{m:02d}-{d:02d} sunrise {sr:%H:%M:%S} sunset {ss:%H:%M:%S} day {int(L.total_seconds()//3600)}h{int(L.total_seconds()%3600//60):02d}m{int(L.total_seconds()%60):02d}s')
a, b = rise_set(2026, 12, 22), rise_set(2027, 1, 15); la = (a[1] - a[0]).total_seconds(); lb = (b[1] - b[0]).total_seconds()
print('gain 22 Dec -> 15 Jan:', round((lb - la) / 60, 2), 'min over', (dt.date(2027, 1, 15) - dt.date(2026, 12, 22)).days, 'days =', round((lb - la) / 24, 1), 's/day')
# shortest day (solstice) moment
def lon(t):
    s = ephem.Sun(); s.compute(t, epoch=t); return math.degrees(ephem.Ecliptic(s).lon) % 360
def solve(f, lo, hi):
    for _ in range(60):
        mid = (lo + hi) / 2
        if f(mid) > 0: hi = mid
        else: lo = mid
    return (lo + hi) / 2
sol = solve(lambda t: ((lon(ephem.Date(t)) - 270 + 180) % 360) - 180, ephem.Date('2026/12/20').real, ephem.Date('2026/12/23').real)
print('December solstice (true Sun lon 270) :', f'{ist(ephem.Date(sol)):%Y-%m-%d %H:%M} IST')
for name, ay0 in [('Lahiri (Chitrapaksha)', 23.85306 + (2027.04 - 2000.0) * 50.29 / 3600)]:
    ay = ay0; print(name, 'ayanamsa at entry ~', round(ay, 3), 'deg')
    t = solve(lambda t: ((lon(ephem.Date(t)) - 270 - ay + 180) % 360) - 180, ephem.Date('2027/01/13').real, ephem.Date('2027/01/16').real)
    e = ist(ephem.Date(t)); sr, ss = rise_set(2027, 1, 14); print(f'Sun enters sidereal Makara: {e:%Y-%m-%d %H:%M:%S} IST (Delhi sunset that day {ss:%H:%M}) -> after sunset: {e > ss}')
    print('hours after sunset:', round((e - ss).total_seconds() / 3600, 2))
print('solstice -> entry (days):', round((ephem.Date(t) - ephem.Date(sol)), 2), ' ayanamsa drift: ~24 deg at 1 deg/71.6 yr (50.29"/yr) =>', round(24 * 71.6), 'years')
