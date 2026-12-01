#!/usr/bin/env python3
"""Sentence / word / caption times for the film and the page, from the 60 s narration master (audio/master_words.json).
Falls back to a provisional estimate (4.1 words/s) while the voice is still rendering, so Blender scenes can be laid out early.
-> audio/words.json + site/timing.js. Reel duration = master length + TAIL (end card hold over music)."""
import json, re, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'
SL = json.load(open(R + '/script.json'))['sentences']; S = {s['id']: s for s in SL}
TAIL = 2.2; MASTER = 60.0
MERGE = {'ट':'त','ठ':'थ','ड':'द','ढ':'ध','ष':'स','श':'स','ण':'न','ञ':'न','ङ':'न','ज़':'ज','फ़':'फ','क़':'क','ख़':'ख','ग़':'ग','ड़':'र','ढ़':'र','ऑ':'ओ','ऐ':'ए','औ':'ओ','ई':'इ','ऊ':'उ','आ':'अ'}
def skel(t): t = re.sub(r'[़्ँंःा-ौ॑-॔।,.?!:;—\'"’‘ \-]', '', t); return ''.join(MERGE.get(c, c) for c in t)
GROUPS = []
for x in SL:
    if not GROUPS or GROUPS[-1][0] != x['g']: GROUPS.append((x['g'], []))
    GROUPS[-1][1].append(x['id'])
mp = A + '/master_words.json'; prov = not os.path.exists(mp)
if prov:
    words = []; cur = 0.12
    for gid, ids in GROUPS:
        toks = ' '.join(S[i]['B'] for i in ids).replace('—', '').split()
        for t in toks: d = max(.18, len(skel(t)) * .075); words.append([t, round(cur, 3), round(cur + d, 3), gid]); cur += d + .04
        cur += .55
else: words = json.load(open(mp))['words']
sents = []
for gid, ids in GROUPS:
    W = [(k, w) for k, w in enumerate(words) if w[3] == gid]
    wk = []; acc = 0
    for k, w in W: acc += max(1, len(skel(w[0]))); wk.append(acc)
    tot = wk[-1]; sk = [len(skel(S[i]['B'])) for i in ids]; a = 0
    import bisect
    for i, ln in zip(ids, sk):
        k0 = 0 if a == 0 else bisect.bisect_left(wk, a / sum(sk) * tot) + 1; a += ln; k1 = min(len(W) - 1, bisect.bisect_left(wk, a / sum(sk) * tot)); k0 = min(k0, k1)
        sents.append(dict(id=i, t0=W[k0][1][1], t1=W[k1][1][2], k0=W[k0][0], k1=W[k1][0]))
cap = []
for s in sents:
    toks = S[s['id']]['cap'].split(); w = [max(2, len(re.sub(r'[^A-Za-z0-9]', '', t))) + 1 for t in toks]; tot = sum(w); t0, t1 = s['t0'], s['t1'] + .05; a = 0
    for t, ww in zip(toks, w): cap.append(dict(w=t, t0=round(t0 + (t1 - t0) * a / tot, 3), t1=round(t0 + (t1 - t0) * (a + ww) / tot, 3), s=s['id'])); a += ww
end = (MASTER if not prov else words[-1][2] + .5) + TAIL
D = dict(words=words, sentences=sents, cap=cap, end=round(end, 3), provisional=prov)
json.dump(D, open(A + '/words.json', 'w'), ensure_ascii=False, indent=1)
open(R + '/site/timing.js', 'w').write('window.TM=' + json.dumps(D, ensure_ascii=False) + ';')
print('end %.2f' % end, 'PROVISIONAL' if prov else 'master'); print([(s['id'], round(s['t0'], 1), round(s['t1'], 1)) for s in sents])
