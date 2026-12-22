#!/usr/bin/env python3
"""Cut list from the voice timing (site/timing.js), so a re-voice re-times the picture. Writes tools/cuts.json.
Hard cuts (xf = 1 frame) where the overlay also cuts hard: hook -> queue (the $3.79 headline ends on the cut) and
panel -> hill (the to-scale panel ends on the cut, so clip 4's off-scale stacks never show without it)."""
import json, re, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TM = json.loads(re.search(r'window\.TM\s*=\s*(\{.*\})\s*;?', open(H + '/site/timing.js', encoding='utf8').read(), re.S).group(1))
S = {l['id']: l['start'] for l in TM['lines']}
HARD = 1 / 30
pre02 = open(H + '/tools/pre02.txt').read().strip()
c1 = S['L2'] - .15; c2 = S['L5'] - .70; c3 = S['L8'] - .12; c4 = S['L12'] + 1.45; c5 = S['L14'] - .24
cuts = [
 dict(clip='01.mp4', src_in=1.8, src_out=4.6, dst_in=0.0, dst_out=c1, zoom=.07, why='hook: frame 0 already shows gold light in the opening door; ends before the controller rises out of the coins'),
 dict(clip='02.mp4', src_in=0.0, src_out=7.5, dst_in=c1, dst_out=c2, zoom=-.06, xf=HARD, pre=pre02, why='stakes L2-L4: queue (warped hands after 7.5 s cut); generated GYRE sign blurred; hard cut with the hook headline'),
 dict(clip='03.mp4', src_in=0.0, src_out=10.0, dst_in=c2, dst_out=c3, zoom=.06, why='beat a L5-L7: vault opens on the day-one number'),
 dict(clip='04.mp4', src_in=0.0, src_out=10.0, dst_in=c3, dst_out=c4, zoom=.04, xf=HARD, why='beat b L8-L11: background only under the scrim + opaque to-scale panel (stacks ~1.9:1, not 1.29:1)'),
 dict(clip='05.mp4', src_in=2.5, src_out=7.5, dst_in=c4, dst_out=c5, zoom=.06, xf=HARD, why='beat c L12-L13: cinema screen (materialises before 2 s; sun shows through the screen after ~8 s); hard cut as the panel ends'),
 dict(clip='06.mp4', src_in=0.0, src_out=10.0, dst_in=c5, dst_out=60.0, zoom=-.05, why='payoff L14-L16 + end card: friends share the phone'),
]
for c in cuts: c['dst_in'] = round(c['dst_in'], 3); c['dst_out'] = round(c['dst_out'], 3)
json.dump(cuts, open(H + '/tools/cuts.json', 'w'), ensure_ascii=False, indent=1)
print([(c['clip'], c['dst_in'], c['dst_out']) for c in cuts])
