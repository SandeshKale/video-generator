#!/usr/bin/env python3
"""audio/timeline.json + script.json -> site/timing.js (groups with display words spread by character count between the real first/last spoken word)."""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TL = json.load(open(R + '/audio/timeline.json'))['sentences']; SC = {s['g']: [] for s in json.load(open(R + '/script.json'))['sentences']}
for s in json.load(open(R + '/script.json'))['sentences']: SC[s['g']].append(s)
G = []
for t in TL:
    txt = ' '.join(s['cap'] for s in SC[t['group']]); toks = txt.split()
    w0 = t['words'][0][1]; w1 = t['words'][-1][2]
    # sentence boundaries come from the recogniser's own punctuation, so a caption never appears before its sentence is spoken
    END = ('।', '.', '?', '!')
    hs = [[]]
    for x in toks:
        hs[-1].append(x)
        if x.endswith(END): hs.append([])
    hs = [h for h in hs if h]
    ws = [[]]
    for w in t['words']:
        ws[-1].append(w)
        if w[0].strip().endswith(END): ws.append([])
    ws = [w for w in ws if w]
    spans = [(w[0][1], w[-1][2]) for w in ws]
    if len(spans) != len(hs): spans = None; hs = [toks]
    words = []
    for si, h in enumerate(hs):
        a, e = spans[si] if spans else (w0, w1)
        ch = [len(re.sub(r'[,।?!:]', '', x)) + 1 for x in h]; tot = sum(ch)
        for x, c in zip(h, ch):
            b = a + (e - a) * c / tot; words.append([x, round(a, 3), round(b, 3)]); a = b
    G.append(dict(id=t['group'], start=t['start'], end=t['end'], w0=round(w0, 3), w1=round(w1, 3), words=words))
DUR = float(os.environ.get('DUR', '60'))
open(R + '/site/timing.js', 'w').write('window.TIMING=' + json.dumps(dict(dur=DUR, groups=G), ensure_ascii=False) + ';')
print('timing.js', len(G), 'groups; last ends', G[-1]['end'])
