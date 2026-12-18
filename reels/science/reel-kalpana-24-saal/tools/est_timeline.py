#!/usr/bin/env python3
"""PROVISIONAL timeline while the voice can't be recorded: writes audio/timeline.json in the same shape
voice/build_voice.py writes, with each group placed at its script slot and words spread by syllable weight
at ~2.9 spoken words/s (OmniVoice speed 1.0 pace on earlier reels). Real voice overwrites this file."""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(R + '/script.json'))['sentences']
RATE = 2.9
out = []
for s in S:
    a, lim = s['slot']
    toks = s['B'].split()
    w = [len(re.sub(r'[,।?!:]', '', x)) + 2 + (3 if re.search(r'[,।?!]$', x) else 0) for x in toks]
    dur = min(len(toks) / RATE, lim - a - .3)
    t = a + .12; tot = sum(w); words = []
    for x, k in zip(toks, w):
        d = dur * k / tot; words.append([' ' + x, round(t, 3), round(t + d, 3)]); t += d
    out.append(dict(id=s['id'], group=s['g'], slot=s['slot'], start=a, end=round(t, 3), cap=s['cap'], words=words, provisional=True))
    print(s['g'], a, round(t, 2), 'room', round(lim - t, 2))
os.makedirs(R + '/audio', exist_ok=True)
json.dump(dict(sentences=out, provisional=True), open(R + '/audio/timeline.json', 'w'), ensure_ascii=False, indent=1)
