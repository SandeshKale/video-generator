#!/usr/bin/env python3
"""PLACEHOLDER site/timing.js (same schema as make_timing.py output) so the page can be built before the real voice exists.
words: [text, start, end] per display word of script.json `cap`; group: id,start,end,w0,w1,words. Replace with: python3 tools/make_timing.py
Usage: python3 tools/fake_timing.py [last_group_end_seconds=57.4]"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(R + '/script.json'))['sentences']
G = {}; order = []
for s in S:
    if s['g'] not in G: G[s['g']] = []; order.append(s['g'])
    G[s['g']].append(s)
TARGET = float(sys.argv[1]) if len(sys.argv) > 1 else 57.4
def build(k):
    out = []; cur = 0.0
    for gid in order:
        ss = G[gid]; words = []; t = cur + .05; w0 = t
        for si, s in enumerate(ss):
            for w in s['cap'].split():
                d = k * (.10 + .060 * len(w)); words.append([w, round(t, 3), round(t + d * .92, 3)]); t += d
                if w[-1] in '।?': t += .22 * k * 4
                elif w[-1] in ',:': t += .08 * k * 4
        w1 = words[-1][2]; out.append(dict(id=gid, start=round(cur, 3), end=round(w1 + .1, 3), w0=round(w0, 3), w1=round(w1, 3), words=words))
        cur = w1 + .1 + ss[-1].get('pause_after', .5)
    return out
lo, hi = .3, 1.5
for _ in range(40):
    k = (lo + hi) / 2; g = build(k)
    if g[-1]['end'] > TARGET: hi = k
    else: lo = k
g = build(k)
open(R + '/site/timing.js', 'w').write('window.TIMING=' + json.dumps(dict(dur=60.0, groups=g, placeholder=True), ensure_ascii=False) + ';')
for x in g: print(x['id'], x['start'], x['w0'], x['end'])
print('PLACEHOLDER timing.js written, k=%.3f' % k)
