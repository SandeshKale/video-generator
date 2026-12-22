#!/usr/bin/env python3
"""Resize raw downloads (site/img/raw) to <=1700 px JPEGs in site/img and write site/imgs.js (which image each shot uses + its on-screen credit).
Commons photos are used when present; otherwise the NASA/NOAA fallback is used, so the reel always builds. Also writes credits.json for caption.md."""
import json, os, re
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RAW = R + '/site/img/raw'; OUT = R + '/site/img'
meta = json.load(open(RAW + '/commons_meta.json')) if os.path.exists(RAW + '/commons_meta.json') else {}
def conv(src, dst, maxe=1700):
    p = f'{RAW}/{src}'
    if not os.path.exists(p): return False
    im = Image.open(p).convert('RGB'); s = maxe / max(im.size)
    if s < 1: im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    im.save(f'{OUT}/{dst}', quality=88); return True
def find(name):
    for e in ('jpg', 'jpeg', 'png', 'webp'):
        if os.path.exists(f'{RAW}/{name}.{e}'): return f'{name}.{e}'
def cc(name, short):
    m = meta.get(name, {}); a = re.sub(r'\s+', ' ', m.get('artist', '')).strip(); lic = m.get('lic', '')
    if 'Ministry' in a: a = 'MoEFCC'
    return f'फ़ोटो: {a[:26] or short} · {lic}'
NASA = {'himalaya_night': ('nasa_iss074e0351753.jpg', 'ISS-74, फ़रवरी 2026'), 'nindia_night': ('nasa_iss046e012758.jpg', 'ISS-46, 18 जनवरी 2016'),
        'delhi_night': ('nasa_iss072e757452.jpg', 'ISS-72, 6 मार्च 2025'), 'kashmir_snow': ('nasa_iss070e091714.jpg', 'ISS-70, 10 फ़रवरी 2024'),
        'misr_delhi': ('nasa_PIA21100.jpg', 'NASA MISR, 16 नवंबर 2016'), 'pacific_eq': ('nasa_sts054-95-042.jpg', 'STS-54, 1993')}
for k, (f, _) in NASA.items(): conv(f, f'n_{k}.jpg')
IM = {}; CR = []
def pick(shot, commons, fallback, kind, nasa_note=''):
    f = find(commons) if commons else None
    if f and conv(f, f'p_{shot}.jpg'):
        IM[shot] = f'p_{shot}.jpg'; IM[shot + 'Cred'] = cc(commons, 'Wikimedia Commons'); CR.append(dict(shot=shot, file=commons, **{k: meta[commons][k] for k in ('title', 'lic', 'artist', 'page')}))
    else:
        k = fallback; IM[shot] = f'n_{k}.jpg'; IM[shot + 'Cred'] = 'NASA: ' + NASA[k][1] + (' · ' + nasa_note if nasa_note else '')
        CR.append(dict(shot=shot, file=NASA[k][0], title=NASA[k][1], lic='Public domain (NASA)', artist='NASA', page='https://images.nasa.gov'))
pick('states', None, 'nindia_night', 'n', 'उत्तर भारत, रात')
pick('razai', 'c_indiagate_fog', 'kashmir_snow', 'c')
pick('drop', 'c_coldwave_traffic', 'misr_delhi', 'c', 'सांकेतिक: 2016 का दिल्ली')
pick('delhi', 'c_cp_fog', 'delhi_night', 'c', 'सांकेतिक')
pick('sat', 'c_copernicus_fog', 'nindia_night', 'c', 'उत्तर भारत, रात')
pick('zero', 'c_tourists_fog', 'misr_delhi', 'c', 'सांकेतिक')
pick('why', None, 'kashmir_snow', 'n', 'हिमालय')
pick('vbot', 'c_brahmaputra_fog', 'kashmir_snow', 'c')
pick('send', None, 'delhi_night', 'n')
IM['globe'] = 'topex97.jpg'; IM['globeCred'] = 'तस्वीर: NASA/JPL TOPEX, 10 दिसंबर 1997'
json.dump(CR, open(R + '/qa/credits.json', 'w'), ensure_ascii=False, indent=1)
open(R + '/site/imgs.js', 'w').write('window.IMGS=' + json.dumps(IM, ensure_ascii=False) + ';')
print(json.dumps(IM, ensure_ascii=False, indent=1))
