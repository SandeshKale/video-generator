#!/usr/bin/env python3
"""Independent second method (no ephem): NOAA solar-position equations (Meeus-based, as in the NOAA
spreadsheet). Sunrise = Sun's centre 0.833 deg below the horizon (refraction + semi-diameter), flat sea level.
Run: python3 research/noaa_check.py"""
import math, datetime

def sunrise_ist(lat, lon, y, m, d):
    """Return (sunrise in IST hours after local midnight, declination deg, equation of time min, hour angle deg)."""
    jd0 = datetime.date(y, m, d).toordinal() + 1721424.5 - 5.5 / 24     # IST midnight as Julian date
    est = 6.0                                                           # first guess, IST hours
    for _ in range(4):                                                  # re-evaluate the Sun at the sunrise instant
        T = (jd0 + est / 24 - 2451545.0) / 36525
        L0 = (280.46646 + T * (36000.76983 + T * 0.0003032)) % 360
        M = 357.52911 + T * (35999.05029 - 0.0001537 * T)
        e = 0.016708634 - T * (0.000042037 + 0.0000001267 * T)
        Mr = math.radians(M)
        C = (math.sin(Mr) * (1.914602 - T * (0.004817 + 0.000014 * T))
             + math.sin(2 * Mr) * (0.019993 - 0.000101 * T) + math.sin(3 * Mr) * 0.000289)
        omega = 125.04 - 1934.136 * T
        app = L0 + C - 0.00569 - 0.00478 * math.sin(math.radians(omega))
        eps0 = 23 + (26 + (21.448 - T * (46.815 + T * (0.00059 - T * 0.001813))) / 60) / 60
        eps = eps0 + 0.00256 * math.cos(math.radians(omega))
        decl = math.degrees(math.asin(math.sin(math.radians(eps)) * math.sin(math.radians(app))))
        yy = math.tan(math.radians(eps / 2)) ** 2
        L0r = math.radians(L0)
        eqt = 4 * math.degrees(yy * math.sin(2 * L0r) - 2 * e * math.sin(Mr)
                               + 4 * e * yy * math.sin(Mr) * math.cos(2 * L0r)
                               - 0.5 * yy * yy * math.sin(4 * L0r) - 1.25 * e * e * math.sin(2 * Mr))
        ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(math.radians(lat)) * math.cos(math.radians(decl)))
                                    - math.tan(math.radians(lat)) * math.tan(math.radians(decl))))
        rise_min_utc = 720 - 4 * lon - eqt - 4 * ha
        est = rise_min_utc / 60 + 5.5
    return est, decl, eqt, ha

for name, lat, lon in (("Indira Point (6.7528 N, 93.8267 E)", 6.7528, 93.8267),
                       ("Indira Point (6.7606 N, 93.8267 E; 6deg45'38\")", 6.7606, 93.8267),
                       ("Indira Point (6.7806 N, 93.8259 E)", 6.7806, 93.8259),
                       ("Dong (28.0667 N, 97.0 E)", 28.0667, 97.0),
                       ("Dong (28.17 N, 97.0417 E)", 28.17, 97.0417),
                       ("Guhar Moti (23.6 N, 68.7 E)", 23.6, 68.7)):
    h, decl, eqt, ha = sunrise_ist(lat, lon, 2027, 1, 1)
    print(f"{name}: sunrise {int(h):02d}:{int((h % 1) * 60):02d}:{int(((h * 60) % 1) * 60):02d} IST  (decl {decl:.2f} deg, eq.time {eqt:.1f} min)")
