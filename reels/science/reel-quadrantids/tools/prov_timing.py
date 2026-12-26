#!/usr/bin/env python3
"""provisional timing.js from script.json (estimates, only for layout work before the voice exists)"""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(R + '/script.json'))['sentences']; G = {}
for s in S: G.setdefault(s['g'], []).append(s)
t = 0.0; out = []
for gid, ss in G.items():
    txt = ' '.join(s['cap'] for s in ss); toks = txt.split(); dur = len(toks) / 3.3
    ch = [len(re.sub(r'[,।?!:]', '', x)) + 1 for x in toks]; tot = sum(ch); a = t; words = []
    for x, c in zip(toks, ch):
        b = a + dur * c / tot; words.append([x, round(a, 3), round(b, 3)]); a = b
    out.append(dict(id=gid, start=round(t, 3), end=round(t + dur, 3), w0=round(t, 3), w1=round(t + dur, 3), words=words)); t += dur + ss[-1].get('pause_after', .5)
open(R + '/site/timing.js', 'w').write('window.TIMING=' + json.dumps(dict(dur=60, groups=out), ensure_ascii=False) + ';'); print('prov timing ends', round(t, 1))
