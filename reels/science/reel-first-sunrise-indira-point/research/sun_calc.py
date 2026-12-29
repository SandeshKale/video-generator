#!/usr/bin/env python3
"""Sunrise on 1 Jan 2027 (IST) at Indira Point vs Dong vs others, plus the year-long gap Dong - Indira Point.
Method: PyEphem 4.2.1 (pip install ephem), Sun's upper limb at the horizon with standard refraction (1010 hPa, 25 C),
flat sea-level horizon, no terrain. Coordinates are the ones quoted in research/sources.md.
Run:  python3 research/sun_calc.py > research/sun_results.txt
"""
import math, datetime, sys
try:
    import ephem
except ImportError:
    sys.exit("pip install ephem")

IST = 5.5 / 24

def observer(lat, lon, horizon="0", elev=0.0, pressure=1010):
    o = ephem.Observer()
    o.lat, o.lon, o.elevation, o.pressure, o.temp, o.horizon = str(lat), str(lon), elev, pressure, 25, str(horizon)
    return o

def at_ist_midnight(o, y, m, d):
    o.date = ephem.Date(f"{y}/{m}/{d} 00:00") - IST       # local civil midnight (IST) expressed in UTC
    return o

def hms(utc_date):
    return ephem.Date(utc_date + IST).datetime().strftime("%H:%M:%S")

PLACES = {
    "Indira Point (6.7528N 93.8267E, Great Nicobar page 6deg45'10\"N 93deg49'36\"E)": (6.7528, 93.8267),
    "Indira Point (Indira Point page 6.7806N 93.8259E)": (6.7806, 93.8259),
    "Campbell Bay (7.0167N 93.9167E)": (7.0167, 93.9167),
    "Galathea Bay (approx 6.82N 93.87E)": (6.82, 93.87),
    "Little Nicobar (approx 7.0N 93.7E)": (7.0, 93.7),
    "Katchal (approx 7.95N 93.55E)": (7.95, 93.55),
    "Car Nicobar (approx 9.15N 92.8E)": (9.15, 92.8),
    "Port Blair (11.62N 92.73E)": (11.62, 92.73),
    "Barren Island (approx 12.28N 93.86E)": (12.28, 93.86),
    "Narcondam (approx 13.43N 94.27E)": (13.43, 94.27),
    "Dong, Anjaw (Wikipedia 28.17N 97.0417E, 1240 m)": (28.17, 97.0417),
    "Dong (28.0667N 97.0E)": (28.0667, 97.0),
    "Kibithu (approx 28.0N 97.02E)": (28.0, 97.02),
    "Kanyakumari (approx 8.08N 77.55E)": (8.08, 77.55),
    "Guhar Moti, Kutch (approx 23.6N 68.7E)": (23.6, 68.7),
}

print("== Sunrise, 1 Jan 2027, IST (flat sea-level horizon, standard refraction)")
rows = []
for name, (la, lo) in PLACES.items():
    o = at_ist_midnight(observer(la, lo), 2027, 1, 1)
    rows.append((o.next_rising(ephem.Sun()), name))
for r, n in sorted(rows):
    print(hms(r), n)

la, lo = 6.7528, 93.8267
o = at_ist_midnight(observer(la, lo), 2027, 1, 1); r = o.next_rising(ephem.Sun())
o.date = r; s = ephem.Sun(); s.compute(o)
print(f"\nIndira Point sunrise azimuth {math.degrees(s.az):.1f} deg (0 = north, 90 = east)")
for h, label in (("-6", "civil dawn"), ("-12", "nautical dawn"), ("-18", "astronomical dawn")):
    o = at_ist_midnight(observer(la, lo, horizon=h, pressure=0), 2027, 1, 1)
    print(f"{label} (Sun centre {h} deg): {hms(o.next_rising(ephem.Sun(), use_center=True))}")

print("\n== Day length and solar noon, 1 Jan 2027")
for name, (la_, lo_) in (("Indira Point", (6.7528, 93.8267)), ("Dong", (28.0667, 97.0))):
    o = at_ist_midnight(observer(la_, lo_), 2027, 1, 1)
    r, t, st = o.next_rising(ephem.Sun()), o.next_transit(ephem.Sun()), o.next_setting(ephem.Sun())
    print(f"{name}: sunrise {hms(r)}  solar noon {hms(t)}  sunset {hms(st)}  day length {str(datetime.timedelta(days=st - r)).split('.')[0]}")

dip = 1.76 * math.sqrt(1240) / 60
o = at_ist_midnight(observer(28.0667, 97.0, horizon=-dip), 2027, 1, 1)
print(f"\nDong if its 1,240 m height gave a perfect clear eastern horizon (dip {dip:.2f} deg): {hms(o.next_rising(ephem.Sun()))}")

print("\n== Gap (Dong sunrise minus Indira Point sunrise, minutes; positive = Indira Point earlier)")
prev, flips = None, []
d0 = datetime.date(2026, 9, 1)
for i in range(0, 500):
    d = d0 + datetime.timedelta(days=i)
    ri = at_ist_midnight(observer(6.7528, 93.8267), d.year, d.month, d.day).next_rising(ephem.Sun())
    rd = at_ist_midnight(observer(28.0667, 97.0), d.year, d.month, d.day).next_rising(ephem.Sun())
    gap = (rd - ri) * 1440
    if d in (datetime.date(2026, 12, 23), datetime.date(2026, 12, 31), datetime.date(2027, 1, 1), datetime.date(2027, 6, 21)):
        print(d, f"{gap:+.1f}")
    lead = gap > 0
    if prev is not None and lead != prev:
        flips.append((d.isoformat(), "Indira Point earlier from here" if lead else "Dong earlier from here"))
    prev = lead
print("flips:", flips)
