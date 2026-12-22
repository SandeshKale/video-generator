#!/usr/bin/env python3
"""audio/timeline.json + script.json -> site/timing.js (groups with display words spread by character count between the real first/last spoken word)."""
import json, os, re, numpy as np, soundfile as sf
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TL = json.load(open(R + '/audio/timeline.json'))['sentences']; SC = {s['g']: [] for s in json.load(open(R + '/script.json'))['sentences']}
for s in json.load(open(R + '/script.json'))['sentences']: SC[s['g']].append(s)
# voiced-time axis: display words are spread over the time the voice is actually sounding, so pauses inside a group (comma / colon / injected gaps) do not drag the words after them early
_v, _sr = sf.read(R + '/audio/voice.wav'); _v = _v if _v.ndim == 1 else _v.mean(1); _hop = int(.01 * _sr)
_n = len(_v) // _hop; _r = np.sqrt((_v[:_n * _hop].reshape(_n, _hop) ** 2).mean(1)); _on = _r > max(float(os.environ.get('VTH', '.10')) * np.percentile(_r, 95), 1e-4)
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
def _T(v, onset=False):
    i = np.searchsorted(_cum, v, side='right' if onset else 'left'); i = min(max(i, 1), len(_cum) - 1)
    c0, c1 = _cum[i - 1], _cum[i]; f = 0 if c1 == c0 else (v - c0) / (c1 - c0)
    return (i - 1 + f) * .01
import difflib
def _nm(x): return re.sub(r'[,।?!:\-]', '', x)
def _sil(a, b, mn=.25):
    out = []; k = int(a * 100)
    while k < int(b * 100):
        if not _on[k]:
            m = k
            while m < _n and not _on[m]: m += 1
            if (m - k) * .01 >= mn: out.append((k * .01, m * .01))
            k = m
        else: k += 1
    return out
def _align(cap, spk, v0, v1):
    bw = [len(x) + 2 * x.count('-') + 1 for x in spk]; btot = sum(bw); bc = np.concatenate([[0], np.cumsum(bw)]) / btot
    sm = difflib.SequenceMatcher(None, [_nm(x) for x in cap], [_nm(x) for x in spk], autojunk=False); span = [None] * len(cap)
    for op, a0, a1, b0, b1 in sm.get_opcodes():
        if op == 'equal':
            for k in range(a1 - a0): span[a0 + k] = (b0 + k, b0 + k + 1)
        elif a1 > a0:
            if b1 > b0:
                ch = [len(_nm(x)) + 1 for x in cap[a0:a1]]; tc = sum(ch); acc = 0
                for k in range(a1 - a0):
                    lo = b0 + (b1 - b0) * acc / tc; hi = b0 + (b1 - b0) * (acc + ch[k]) / tc; acc += ch[k]; span[a0 + k] = (lo, hi)
            else: span[a0:a1] = [(b0, b0)] * (a1 - a0)
    def bpos(x): i = min(int(x), len(spk)); return bc[i] + ((x - i) * (bc[i + 1] - bc[i]) if i < len(spk) else 0)
    out = []
    for x, sp in zip(cap, span):
        fa, fb = bpos(sp[0]), bpos(sp[1]); a = _T(v0 + (v1 - v0) * fa, True); b = _T(v0 + (v1 - v0) * fb); out.append([x, round(a, 3), round(max(a, b), 3)])
    return out
G = []
for t in TL:
    ss = SC[t['group']]; w0 = t['words'][0][1]; w1 = t['words'][-1][2]
    sil = sorted(sorted([q for q in _sil(max(w0, 0), w1) if _on[int(q[0] * 100) - 1] and _on[int(q[1] * 100):int(w1 * 100)].any() and _on[:int(q[0] * 100)][int(max(w0, 0) * 100):].any()], key=lambda q: q[0] - q[1])[:len(ss) - 1]); rng = []; cur = max(w0, 0)
    for a, b in sil: rng.append((cur, a)); cur = b
    if len(sil) < len(ss) - 1:        # no clean silence between sentences: cut at the energy minimum nearest the spoken-character estimate
        ww = [x for x in t['words'] if x[1] >= max(w0, 0) - .01]; chars = [sum(len(x) for x in sx['B'].split()) for sx in ss]; sil = []; run = 0
        sm_r = np.convolve(_r, np.ones(5) / 5, mode='same')
        for k in range(len(ss) - 1):
            run += chars[k]; est = ww[min(len(ww) - 1, int(round(len(ww) * run / sum(chars))))][1]
            lo, hi = int((est - .45) * 100), int((est + .45) * 100); m = lo + int(np.argmin(sm_r[lo:hi])); sil.append((m * .01 - .02, m * .01 + .02))
    rng = []; cur = max(w0, 0)
    for a, b in sil: rng.append((cur, a)); cur = b
    rng.append((cur, w1)); words = []
    for sx, (ra, rb) in zip(ss, rng):
        words += _align(sx['cap'].split(), sx['B'].split(), _V(ra), _V(rb))
    G.append(dict(id=t['group'], start=t['start'], end=t['end'], w0=round(w0, 3), w1=round(w1, 3), words=words))
# hand anchors (display-token index -> real voice onset, read from faster-whisper on the final audio); the group's times are warped piecewise-linearly through them
ANCH = {'g1': [(7, 1.93)], 'g2': [(4, 7.3), (14, 10.15)], 'g6': [(5, 30.25), (8, 31.95), (9, 32.62), (12, 33.4), (13, 33.86)], 'g9': [(9, 46.4), (13, 47.4)]}
for g in G:
    an = ANCH.get(g['id'])
    if not an: continue
    xs = [g['words'][0][1]] + [g['words'][i][1] for i, _ in an] + [g['words'][-1][2]]; ys = [g['words'][0][1]] + [t for _, t in an] + [g['words'][-1][2]]
    assert all(b > a for a, b in zip(xs, xs[1:])) and all(b > a for a, b in zip(ys, ys[1:])), (g['id'], xs, ys)
    for w in g['words']: w[1] = round(float(np.interp(w[1], xs, ys)), 3); w[2] = round(float(np.interp(w[2], xs, ys)), 3)
DUR = float(os.environ.get('DUR', '60'))
open(R + '/site/timing.js', 'w').write('window.TIMING=' + json.dumps(dict(dur=DUR, groups=G), ensure_ascii=False) + ';')
print('timing.js', len(G), 'groups; last ends', G[-1]['end'])
