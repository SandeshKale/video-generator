# Independent check of the Cold Supermoon numbers with PyEphem (our calculation, not a press figure)
import ephem, datetime as dt
d=ephem.next_full_moon('2026/12/10'); print('full moon UTC', d, 'IST', ephem.Date(d+5.5/24))
m=ephem.Moon(d); print('distance at full instant km', round(m.earth_distance*149597870.7))
# perigee: scan +-2 days
best=None
t=ephem.Date(d-2)
while t<d+2:
    m=ephem.Moon(t); x=m.earth_distance*149597870.7
    if best is None or x<best[0]: best=(x,t)
    t=ephem.Date(t+1/1440)
print('perigee UTC',best[1],'km',round(best[0]))
AVG=384400; D=round(ephem.Moon(d).earth_distance*149597870.7)
print('AVG-D',AVG-D,'size ratio',AVG/356740,'bright',(AVG/356740)**2)
print('apogee-baseline 406000/356740',406000/356740,(406000/356740)**2)
# closest full moon since: list full-moon distances 2018-2026 and 2027-2028
r=[]
d0=ephem.Date('2017/12/01')
while d0<ephem.Date('2028/12/31'):
    f=ephem.next_full_moon(d0); r.append((str(f)[:10],round(ephem.Moon(f).earth_distance*149597870.7))); d0=ephem.Date(f+1)
print(sorted([x for x in r if x[1]<357500],key=lambda x:x[0]))
