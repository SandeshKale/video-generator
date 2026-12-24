#!/usr/bin/env python3
"""Provisional timing.js (before the voice exists): ~3.4 words/s + script pause_after. Replaced by make_timing.py once audio/timeline.json exists."""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S0 = json.load(open(R + '/script.json'))['sentences']; t = 0.0; G = []; S = []
for x in S0:
    if S and S[-1]['g'] == x['g']: S[-1]['cap'] += ' ' + x['cap']; S[-1]['pause_after'] = x.get('pause_after', .5)
    else: S.append(dict(x))
for s in S:
    toks = s['cap'].split(); ch = [len(re.sub(r'[,।?!:]', '', x)) + 1 for x in toks]; d = len(toks) / 3.4; a = t; words = []
    for x, c in zip(toks, ch):
        b = a + d * c / sum(ch); words.append([x, round(a, 3), round(b, 3)]); a = b
    G.append(dict(id=s['g'], start=round(t, 3), end=round(t + d, 3), w0=round(t, 3), w1=round(t + d, 3), words=words)); t += d + s.get('pause_after', .5)
open(R + '/site/timing.js', 'w').write('window.TIMING=' + json.dumps(dict(dur=60, groups=G), ensure_ascii=False) + ';')
print('prov timing; last ends', round(G[-1]['end'], 2))
