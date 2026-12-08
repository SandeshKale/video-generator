#!/usr/bin/env python3
"""audio/timeline.json + script.json -> site/timing.js (groups with display words spread by character count between the real first/last spoken word)."""
import json, os, re, numpy as np, soundfile as sf
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TL = json.load(open(R + '/audio/timeline.json'))['sentences']; SC = {s['g']: [] for s in json.load(open(R + '/script.json'))['sentences']}
for s in json.load(open(R + '/script.json'))['sentences']: SC[s['g']].append(s)
# voiced-time axis: display words are spread over the time the voice is actually sounding, so pauses inside a group (comma / colon / injected gaps) do not drag the words after them early
_v, _sr = sf.read(R + '/audio/voice.wav'); _v = _v if _v.ndim == 1 else _v.mean(1); _hop = int(.01 * _sr)
_n = len(_v) // _hop; _r = np.sqrt((_v[:_n * _hop].reshape(_n, _hop) ** 2).mean(1)); _on = _r > max(.04 * np.percentile(_r, 95), 1e-4)
for _i in range(_n):                                           # bridge gaps shorter than 120 ms
    pass
_k = 0
while _k < _n:
    if not _on[_k]:
        _j = _k
        while _j < _n and not _on[_j]: _j += 1
        if _j - _k < 12 and _k > 0 and _j < _n: _on[_k:_j] = True
        _k = _j
    else: _k += 1
_cum = np.concatenate([[0], np.cumsum(_on.astype('float64') * .01)])
def _V(t): return float(np.interp(t, np.arange(len(_cum)) * .01, _cum))
def _T(v): return float(np.interp(v, _cum, np.arange(len(_cum)) * .01))
G = []
for t in TL:
    txt = ' '.join(s['cap'] for s in SC[t['group']]); toks = txt.split()
    w0 = t['words'][0][1]; w1 = t['words'][-1][2]; ch = [len(re.sub(r'[,।?!:]', '', x)) + 1 for x in toks]; tot = sum(ch); a = w0; words = []
    v0, v1 = _V(w0), _V(w1); va = v0
    for x, c in zip(toks, ch):
        vb = va + (v1 - v0) * c / tot; words.append([x, round(_T(va), 3), round(_T(vb), 3)]); va = vb
    G.append(dict(id=t['group'], start=t['start'], end=t['end'], w0=round(w0, 3), w1=round(w1, 3), words=words))
DUR = float(os.environ.get('DUR', '60'))
open(R + '/site/timing.js', 'w').write('window.TIMING=' + json.dumps(dict(dur=DUR, groups=G), ensure_ascii=False) + ';')
print('timing.js', len(G), 'groups; last ends', G[-1]['end'])
