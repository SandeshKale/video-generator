#!/usr/bin/env python3
"""audio/timeline.json + script.json -> site/timing.js (groups with display words spread by character count between the real first/last spoken word)."""
import difflib, json, os, re, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, wave
_wv = wave.open(R + '/audio/voice.wav'); _sr = _wv.getframerate(); _ch = _wv.getnchannels()
_x = np.frombuffer(_wv.readframes(_wv.getnframes()), np.int16).reshape(-1, _ch).mean(1) / 32768.
_h = _sr // 100; _rms = np.sqrt((_x[:len(_x) // _h * _h].reshape(-1, _h) ** 2).mean(1))
_thr = 10 ** (-38 / 20)
def voiced_span(a, b):
    """the recogniser folds a preceding pause into a word; move the start to where sound resumes after it"""
    i, j = max(0, int(a * 100)), min(len(_rms), int(b * 100))
    q = _rms[i:j] >= _thr
    best, run, end = 0, 0, 0
    for k, v in enumerate(q):
        run = 0 if v else run + 1
        if run > best: best, end = run, k + 1
    if len(q) and q.mean() < .2:  # the whole word sits in silence: move it to the next onset
        k = i
        while k < len(_rms) - 5 and not (_rms[k:k + 5] >= _thr).all(): k += 1
        return k / 100, max(b, k / 100 + .2)
    if best >= 25 and end < len(q) - 8: a = (i + end) / 100
    return a, b
TL = json.load(open(R + '/audio/timeline.json'))['sentences']; SC = {s['g']: [] for s in json.load(open(R + '/script.json'))['sentences']}
for s in json.load(open(R + '/script.json'))['sentences']: SC[s['g']].append(s)
G = []
for t in TL:
    txt = ' '.join(s['cap'] for s in SC[t['group']]); toks = txt.split()
    w0 = t['words'][0][1]; w1 = t['words'][-1][2]
    # align the display text to the recogniser's words character by character, so every caption word
    # takes its time from the audio (pauses included)
    NUM = {'एक': '1', 'दो': '2', 'तीन': '3', 'चार': '4', 'पाच': '5', 'सात': '7'}
    def norm(x):  # whole number words become digits so display "3" matches spoken "तीन"
        y = re.sub(r'[^0-9\u0900-\u0963\u0966-\u097Fa-z]', '', unicodedata.normalize('NFD', x.lower()).replace('\u093c', '').replace('\u0901', '').replace('\u0902', ''))
        return NUM.get(y, y)
    hc, ht = '', []
    for wi, w in enumerate(t['words']):
        w = [w[0], *voiced_span(w[1], w[2])]
        c = norm(w[0]); n = len(c)
        for i in range(n): ht.append((w[1] + (w[2] - w[1]) * i / n, w[1] + (w[2] - w[1]) * (i + 1) / n))
        hc += c
    dc = [norm(x) for x in toks]; ds = ''.join(dc); at = [None] * len(ds)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ds, hc, autojunk=False).get_opcodes():
        if op == 'equal':
            for k in range(i2 - i1): at[i1 + k] = ht[j1 + k]
        elif op == 'replace':
            for k in range(i2 - i1): at[i1 + k] = ht[j1 + min(j2 - j1 - 1, k * (j2 - j1) // (i2 - i1))]
    words, pos = [], 0
    for x, c in zip(toks, dc):
        got = [q for q in at[pos:pos + len(c)] if q]; pos += len(c)
        words.append([x, got[0][0] if got else None, got[-1][1] if got else None])
    for i, q in enumerate(words):
        if q[1] is None:
            prev = words[i - 1][2] if i else w0
            nxt = next((r[1] for r in words[i + 1:] if r[1] is not None), w1)
            # a word the recogniser wrote differently (digits for number words): if a pause follows the previous word, it starts just before the next one
            q[1], q[2] = (nxt - .3, nxt) if nxt - prev > .5 else (prev, max(prev, nxt))
        q[1], q[2] = round(q[1], 3), round(q[2], 3)
    G.append(dict(id=t['group'], start=t['start'], end=t['end'], w0=round(w0, 3), w1=round(w1, 3), words=words))
DUR = float(os.environ.get('DUR', '60'))
open(R + '/site/timing.js', 'w').write('window.TIMING=' + json.dumps(dict(dur=DUR, groups=G), ensure_ascii=False) + ';')
print('timing.js', len(G), 'groups; last ends', G[-1]['end'])
