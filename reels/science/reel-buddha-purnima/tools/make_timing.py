#!/usr/bin/env python3
"""audio/timeline.json + script.json -> site/timing.js (groups with DEVANAGARI script words (exactly as spoken text B), no Whisper spellings, spread by character count between the real first/last spoken word)."""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TL = json.load(open(R + '/audio/timeline.json'))['sentences']; SC = {s['g']: [] for s in json.load(open(R + '/script.json'))['sentences']}
for s in json.load(open(R + '/script.json'))['sentences']: SC[s['g']].append(s)
G = []
for t in TL:
    txt = ' '.join(s['B'] for s in SC[t['group']]); toks = txt.split()
    w0 = t['words'][0][1]; w1 = t['words'][-1][2]; ch = [len(re.sub(r'[,।?!:;]', '', x)) + 1 for x in toks]; tot = sum(ch); a = w0; words = []
    for x, c in zip(toks, ch):
        b = a + (w1 - w0) * c / tot; words.append([x, round(a, 3), round(b, 3)]); a = b
    G.append(dict(id=t['group'], start=t['start'], end=t['end'], w0=round(w0, 3), w1=round(w1, 3), words=words, hw=[[w[0], round(w[1], 3), round(w[2], 3)] for w in t['words']]))
DUR = float(os.environ.get('DUR', '60'))
open(R + '/site/timing.js', 'w').write('window.TIMING=' + json.dumps(dict(dur=DUR, groups=G), ensure_ascii=False) + ';')
print('timing.js', len(G), 'groups; last ends', G[-1]['end'])
