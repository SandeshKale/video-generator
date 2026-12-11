#!/usr/bin/env python3
"""Copy research/photos/*.jpg into site/img (long side 1600 px) and write site/credits.js from CREDITS.json.
A shot whose photo is not downloaded uses FALLBACK (another real photo already credited), so the page always renders."""
import json, os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = R + '/research/photos'; O = R + '/site/img'
NEED = ['bars', 'bangles1', 'bangles3', 'village', 'mangalsutra', 'chipbar', 'goldsmith', 'ingot', 'sovereigns', 'dollar', 'bazaar', 'rbi', 'thali']
FALLBACK = {'bangles3': 'bangles1', 'ingot': 'bars', 'sovereigns': 'bars', 'mangalsutra': 'bangles1', 'thali': 'bangles1', 'goldsmith': 'bangles1', 'village': 'bars', 'bazaar': 'bars', 'dollar': '#plain', 'rbi': '#plain'}   # '#plain' = no photo: a drawn ledger-red ground, nothing credited
cred = json.load(open(P + '/CREDITS.json')); out = {}; used = {}
for k in NEED:
    src = k if os.path.exists(f'{P}/{k}.jpg') and k in cred else FALLBACK.get(k)
    if src == '#plain':
        from PIL import ImageFilter
        g = Image.new('RGB', (1080, 1920), (60, 12, 18)); g.save(f'{O}/{k}.jpg', quality=90); used[k] = '(plain ground)'; continue
    if not src or not os.path.exists(f'{P}/{src}.jpg'): print('MISSING', k); continue
    im = Image.open(f'{P}/{src}.jpg').convert('RGB'); s = 1600 / max(im.size)
    if s < 1: im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    im.save(f'{O}/{k}.jpg', quality=90); c = cred[src]; used[k] = src
    out[k] = dict(author=c['author'][:60], license=c['license'], src=src)
cc = Image.open(P + '/chipbar.jpg').convert('RGB'); sx = cc.width / 1280
cc.crop((round(935*sx), round(290*sx), round(1095*sx), round(545*sx))).save(O + '/chipcrop.jpg', quality=92)
out['chipcrop'] = out.get('chipbar', dict(author=cred['chipbar']['author'], license=cred['chipbar']['license'], src='chipbar'))
open(R + '/site/credits.js', 'w').write('window.CREDITS=' + json.dumps(out, ensure_ascii=False) + ';\n')
print('used', used)
