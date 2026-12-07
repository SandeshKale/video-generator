"""Moon + Geminid radiant for India, 13-15 Dec 2026 (PyEphem). Radiant RA 7h28m Dec +32 (IMO)."""
import ephem, math
for name, lat, lon in [('Delhi','28.61','77.21'),('Hanle','32.78','78.96'),('Bengaluru','12.97','77.59')]:
    o = ephem.Observer(); o.lat, o.lon, o.elevation = lat, lon, 200
    rad = ephem.FixedBody(); rad._ra, rad._dec = '7:28', '32:00'; rad._epoch = ephem.J2000
    for d in ['2026/12/13', '2026/12/14']:
        o.date = d + ' 12:00'   # 17:30 IST
        mo = ephem.Moon(o); ms = o.next_setting(ephem.Moon()); tr = o.next_transit(rad)
        o.date = tr; rad.compute(o)
        print(name, d, 'moon illum %.0f%%' % ephem.Moon(ephem.Date(d+' 14:00')).phase,
              'moonset IST', ephem.Date(ms + 5.5*ephem.hour), 'radiant transit IST', ephem.Date(tr + 5.5*ephem.hour), 'alt %.0f' % math.degrees(rad.alt))
print('new moon', ephem.next_new_moon('2026/12/1'))
print('3600/150 =', 3600/150, 's ; 3600/120 =', 3600/120, 's ; per minute', 150/60, 120/60)
