#!/usr/bin/env python3
"""audio/timeline.json -> audio/cues.json + site/cues.js (stage start times for the Blender scene and the page ledger)."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TL = {s['group']: s for s in json.load(open(R + '/audio/timeline.json'))['sentences']}
def gs(g): return TL[g]['start']
def ge(g): return TL[g]['end']
def find(g, sub, default_k=0, after=0):
    for i, w in enumerate(TL[g]['words']):
        if i >= after and sub in w[0]: return w[1], i
    w = TL[g]['words'][min(default_k, len(TL[g]['words']) - 1)]; return w[1], default_k
c = {}
c['n2'] = max(0.0, TL['g4']['words'][0][1] - 0.15)
c['n3'], i3 = find('g4', '\u0924\u0940\u0928', 5); c['n3'] -= .1       # तीन
c['n5'], i5 = find('g4', '\u092a\u093e\u0901\u091a', 9, i3); c['n5'] -= .1  # पाँच
c['n7'], i7 = find('g4', '\u0938\u093e\u0924', 11, i5); c['n7'] -= .1   # सात
a, b = gs('g5') - .05, ge('g5')
c['sw'] = [round(a + (b - a) * i / 10, 3) for i in range(10)]
c['hold43'] = gs('g6')
c['sq2'], _ = find('g7', '\u0915\u094d\u092f\u094b\u0902\u0915\u093f', 5); c['sq2'] -= .2   # क्योंकि
c['line'], _ = find('g8', '\u0938\u093f\u0930\u094d', 6); c['line'] -= .2                        # सिर्फ़
c['yrs'] = gs('g9') - .2
c['cal'] = gs('g10') + .05
c['sq3'] = gs('g11') + 1.0
c['sq_rise'] = 3.0
c['endcard'] = max(gs('g12') - .3, ge('g12') - 3.0)
c = {k: (round(v, 3) if not isinstance(v, list) else v) for k, v in c.items()}
json.dump(c, open(R + '/audio/cues.json', 'w'), indent=1)
open(R + '/site/cues.js', 'w').write('window.CUES=' + json.dumps(c) + ';')
print(c)
