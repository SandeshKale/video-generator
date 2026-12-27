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
c['n2'] = max(0.0, TL['g4a']['words'][0][1] - 0.15)
c['n3'], i3 = find('g4a', '\u0924\u0940\u0928', 8); c['n3'] -= .1            # तीन
c['n5'] = TL['g4b']['words'][0][1] - .1
c['n7'] = next(w[1] for w in TL['g4b']['words'] if '7' in w[0] or '\u0938\u093e\u0924' in w[0]) - .1            # सात
a, b = gs('g5') - .05, gs('g6') + .3
c['sw'] = [round(a + (b - a) * i / 10, 3) for i in range(10)]
c['hold43'] = gs('g6')
c['sq2'] = gs('g7') - .1
c['sq46'], _ = find('g7', '\u0905\u0917\u0930', 4); c['sq46'] -= .1   # अगर
c['line'], _ = find('g8', '\u090f\u0915', 3); c['line'] -= .3                        # एक
c['yrs'] = gs('g9') - .2
c['sq3'] = gs('g11') + .6
c['cal'] = c['sq3']
c['sq_rise'] = 3.0
c['endcard'] = max(gs('g12') - .3, ge('g12') - 3.0)
c = {k: (round(v, 3) if not isinstance(v, list) else v) for k, v in c.items()}
json.dump(c, open(R + '/audio/cues.json', 'w'), indent=1)
open(R + '/site/cues.js', 'w').write('window.CUES=' + json.dumps(c) + ';')
print(c)
