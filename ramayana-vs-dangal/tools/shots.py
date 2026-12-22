#!/usr/bin/env python3
"""Shot boundaries (frame-exact) + cue times -> site/shots.js and manifest skeleton. Boundary rule: a shot starts 0.20 s before its narration line (so the card is up when the voice starts), snapped to the 30 fps grid; shots 1/2 split inside line 1 at 3.00 s (the ₹1,855 slam is shot 1, the number card is shot 2). Total = 1800 frames = 60.00 s."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FPS = 30
L = {s['line']: s for s in json.load(open(R + '/audio/line_times.json'))['sentences']}; W = json.load(open(R + '/audio/master_words.json'))['words']
q = lambda t: round(t * FPS) / FPS
def word(g, txt, n=0):
    k = [w for w in W if w[3] == g and (w[0].startswith(txt))]; return k[n]
cue = dict(n1855=word('g1', '1855')[1:3], n2070=word('g2', '270')[1:3], n215=word('g2', '215')[1:3], n1305=word('g3', '1305')[1:3], n765=word('g4', '765')[1:3], n1090=word('g4', '1090')[1:3],
           phasla4=word('g2', 'फासला')[1], mod=word('g3', 'मोड')[1], hata=word('g4', 'हटा')[1], aage=word('g4', 'आगे')[1], ek=word('g5', 'एक')[1], pending=word('g5', 'अभी', 0)[1],
           shuru=word('g6', 'शुरू')[1], phasla12=word('g6', 'फासला')[1], mita=word('g6', 'मिटा')[1], chin_s5=word('g5', 'चीन', 0)[1], l2=L[2]['t0'], l14=L[14]['t0'], l13=L[13]['t0'])
st = lambda line: q(L[line]['t0'] - .20)
starts = [0.0, 3.0, st(3), st(4), st(5), st(6), st(7), st(8), st(9), st(10), st(13), st(15)]
names = ['vs-card', 'ramayana-number', 'dangal-number', 'gap-bars', 'twist', 'china-earnings', 'ex-china', 'ahead', 'verdict', 'china-pending', 'tiwari', 'close']
lines = [[1, 2], [1], [3], [4], [5], [6], [7], [8], [9], [10, 11, 12], [13, 14], [15]]
ends = starts[1:] + [60.0]; shots = []
for i, (a, b) in enumerate(zip(starts, ends)):
    fa, fb = round(a * FPS), round(b * FPS); shots.append(dict(i=i + 1, name=names[i], start=fa / FPS, end=fb / FPS, f0=fa, f1=fb, frames=fb - fa, dur=round((fb - fa) / FPS, 4), lines=lines[i]))
assert sum(s['frames'] for s in shots) == 1800 and shots[0]['f0'] == 0 and shots[-1]['f1'] == 1800
open(R + '/site/shots.js', 'w').write('window.SH=' + json.dumps(dict(shots=shots, cue={k: v for k, v in cue.items()}, lines={k: [v['t0'], v['t1']] for k, v in L.items()}), ensure_ascii=False) + ';')
json.dump(shots, open(R + '/audio/shots.json', 'w'), indent=1)
for s in shots: print(s['i'], s['name'], s['start'], s['end'], s['frames'], s['dur'])
print({k: v for k, v in cue.items()})
