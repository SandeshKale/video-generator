#!/usr/bin/env python3
"""provisional site/timing.js from the script alone (2.7 words/s + the designed pauses) so the page can be laid out before the voice exists. Overwritten by make_timing.py."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = json.load(open(R + '/script.json'))['sentences']; t = 0.0; G = []
for s in S:
    cap = s['cap'].split(); d = len(s['B'].split()) / 3.05; ws = []
    for i, w in enumerate(cap): ws.append([w, round(t + d * i / len(cap), 3), round(t + d * (i + .9) / len(cap), 3)])
    G.append(dict(id=s['g'], start=round(t, 3), end=round(t + d, 3), w0=round(t, 3), w1=round(t + d, 3), words=ws)); t += d + s["pause_after"] * .45
open(R + '/site/timing.js', 'w').write('window.TIMING=' + json.dumps(dict(dur=60.0, groups=G), ensure_ascii=False) + ';'); print('provisional', round(G[-1]['end'], 1))
