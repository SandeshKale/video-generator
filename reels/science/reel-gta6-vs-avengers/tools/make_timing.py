#!/usr/bin/env python3
"""voice/master_report.json (Whisper words of the final voice) -> site/timing.js.
Per line: tts tokens timed from the matched Whisper words (unmatched ones interpolated), display tokens timed by
character position on that curve. usage: /opt/vo/bin/python -I tools/make_timing.py"""
import os, sys, json, difflib, numpy as np
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, H + '/voice/tools'); import common as C
SC = json.load(open(H + '/voice/script.json'))['lines']; L = {x['id']: x for x in SC}
R = json.load(open(H + '/voice/master_report.json'))
LT = {x['id']: x for x in R['lines']}
DUR = 60.0
def dtoks(text):                       # display tokens; a standalone dash joins the previous token
    out = []
    for w in text.split():
        if w in ('—', '–') and out: out[-1] += ' —'
        else: out.append(w)
    return out
lines_out = []
for g in R['groups']:
    ids = [x['id'] for x in SC if x['g'] == g['gid']]
    toks = []
    for li, i in enumerate(ids):
        for w in L[i].get('tts', L[i]['text']).split():
            if w in ('—', '–'): continue
            toks.append((w, li))
    W = g['words']; sm = difflib.SequenceMatcher(None, [C.skel(t[0]) for t in toks], [C.skel(w[0]) for w in W], autojunk=False)
    tim = [None] * len(toks)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): tim[blk.a + k] = (W[blk.b + k][1], W[blk.b + k][2])
    for li, i in enumerate(ids):
        lt = LT[i]; idx = [k for k, t in enumerate(toks) if t[1] == li]
        # anchor: line start/end from the energy-based report; interpolate gaps by character count
        known = [(k, tim[k]) for k in idx if tim[k] is not None and lt['start'] - .4 <= tim[k][0] <= lt['end'] + .4]
        chars = np.cumsum([0] + [len(toks[k][0]) + 1 for k in idx]); tot = chars[-1]
        xs = [0.0] + [chars[idx.index(k)] / tot for k, _ in known] + [1.0]
        ys = [lt['start']] + [max(lt['start'], min(lt['end'], v[0])) for _, v in known] + [lt['end']]
        xs, ys = np.array(xs), np.maximum.accumulate(np.array(ys))
        tts = []
        for n, k in enumerate(idx):
            a = float(np.interp(chars[n] / tot, xs, ys)); b = float(np.interp(chars[n + 1] / tot, xs, ys))
            tts.append([toks[k][0], round(a, 3), round(max(a + .05, b - .02), 3)])
        dt = dtoks(L[i]['text']); dch = np.cumsum([0] + [len(w) + 1 for w in dt]); dtot = dch[-1]
        tok = [[w, round(float(np.interp(dch[n] / dtot, xs, ys)), 3), round(float(np.interp(dch[n + 1] / dtot, xs, ys)) - .02, 3)] for n, w in enumerate(dt)]
        lines_out.append(dict(id=i, beat=L[i]['beat'], start=lt['start'], end=lt['end'], tts=tts, tok=tok, text=L[i]['text']))
open(H + '/site/timing.js', 'w').write('window.TM=' + json.dumps(dict(dur=DUR, lines=lines_out), ensure_ascii=False) + ';\n')
for l in lines_out: print(l['id'], l['start'], l['end'], ' '.join(f"{w}@{a:.2f}" for w, a, b in l['tts']))
