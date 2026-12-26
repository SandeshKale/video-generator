#!/usr/bin/env python3
"""Variable picture-cut boundaries (replaces the fixed 2.5 s grid).
Cuts land on a spoken word onset (from site/timing.js), slot lengths follow a varied rhythm (1.9-3.2 s) and respect
per-clip window limits. Writes site/bnd.js (window.BND) and site/bnd.json (read by tools/finish.py for the cut SFX)."""
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.loads(re.search(r'=(\{.*\});', open(R + '/site/timing.js').read(), re.S).group(1))
END = 57.5                                           # end-card slot (23) starts here (unchanged from the fixed grid)
ws = sorted({round(w[1], 3) for g in T['groups'] for w in g['words'] if 0.9 < w[1] < END - 1.8})
cand = [0.0] + ws + [END]
# ideal rhythm: short-long alternation, never the same length twice in a row; sums are rescaled to END
P = [2.1, 2.9, 2.2, 3.0, 2.4, 2.0, 2.9, 2.3, 2.6, 2.0, 2.9, 2.5, 2.1, 2.8, 2.6, 2.1, 3.0, 2.3, 2.7, 2.0, 2.8, 2.5, 2.3]
s = END / sum(P); P = [p * s for p in P]
MAXD = {i: 3.2 for i in range(23)}; MIND = {i: 1.9 for i in range(23)}
MAXD[19] = 3.7                                         # typography interlude carries two cues (the line, then the '?' stamp)
MAXD[1] = 3.4                                          # hook slip + counter must hold until the sentence ends (53 lakh crore)
ENDMIN = {2: 5.45}                                     # boundary index -> earliest time
MAXD[4] = 2.5                                         # calculator clip: only its first 2.5 s are clean
for i in (11, 14, 17): MAXD[i] = 2.7                  # night-train clip: clean window 3.2-5.9 s
KEYS = {int(k): v for k, v in json.load(open(R + '/site/keys.json')).items()} if os.path.exists(R + '/site/keys.json') else {}   # tools/_keys.mjs: every cue() the overlays hang on
def keycost(i, a, b):
    c = 0.0
    for w in KEYS.get(i, []):
        r = w - .1; lo = a + .05; hi = b - .9
        if r < lo: c += (lo - r) ** 2
        elif r > hi: c += (r - hi) ** 2
    return c
WA, WR = 20.0, 0.25                                   # alignment of overlays to their words matters more than rhythm
inf = 1e9; n = len(cand)
best = [[inf] * n for _ in range(24)]; prv = [[-1] * n for _ in range(24)]; best[0][0] = 0
for i in range(23):
    for a in range(n):
        if best[i][a] >= inf: continue
        for b in range(a + 1, n):
            d = cand[b] - cand[a]
            if d > MAXD[i] + 1e-6: break
            if d < MIND[i] - 1e-6 or cand[b] < ENDMIN.get(i + 1, 0): continue
            c = best[i][a] + WR * (d - P[i]) ** 2 + WA * keycost(i, cand[a], cand[b])
            if c < best[i + 1][b]: best[i + 1][b] = c; prv[i + 1][b] = a
b = n - 1; assert best[23][b] < inf, 'no feasible boundary set'
out = [END]
for i in range(23, 0, -1): b = prv[i][b]; out.append(cand[b])
BND = out[::-1] + [60.0]                              # 0 .. 57.5, then DUR for slot 23's end
print('BND', [round(x, 2) for x in BND]); print('key-clamp total', round(sum(keycost(i, BND[i], BND[i + 1]) for i in range(23)), 3)); print('durations', [round(BND[i + 1] - BND[i], 2) for i in range(23)])
open(R + '/site/bnd.js', 'w').write('window.BND=' + json.dumps([round(x, 3) for x in BND]) + ';')
json.dump([round(x, 3) for x in BND], open(R + '/site/bnd.json', 'w'))
