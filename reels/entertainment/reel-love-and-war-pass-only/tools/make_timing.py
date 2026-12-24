#!/usr/bin/env python3
"""audio/timeline.json + script.json -> site/timing.js. Each caption token is ALIGNED to the words Whisper actually heard (DP on Devanagari skeletons, a token may take 0-3 heard words, e.g. '350' = three words); unmatched tokens are spread by character count between their matched neighbours. So caption highlights follow the real voice, also across designed pauses."""
import json, os, re, sys
try:
    import numpy as np, soundfile as sf
    _v, VSR = sf.read(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'audio/voice.wav')); VOICE = _v if _v.ndim == 1 else _v.mean(1)
except Exception: VOICE = None; VSR = 24000
from difflib import SequenceMatcher
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R + '/voice')
MERGE = {'ट':'त','ठ':'थ','ड':'द','ढ':'ध','ष':'स','श':'स','ण':'न','ञ':'न','ङ':'न','ज़':'ज','फ़':'फ','क़':'क','ख़':'ख','ग़':'ग','ड़':'र','ढ़':'र','ऩ':'न','ऱ':'र','ऴ':'ल','ळ':'ल','व':'ब','ी':'','ू':''}
def skel(t): t = re.sub(r'[़्ँंःा-ौ॑-॔।,.?!\'"’‘ \-]', '', t); return ''.join(MERGE.get(c, c) for c in t)
SPOKEN = {'LOVE': 'लव', '&': 'एंड', 'WAR': 'वॉर', 'WAR.': 'वॉर', '1971': 'उन्नीस सौ इकहत्तर', '350': 'तीन सौ पचास', '425': 'चार सौ पच्चीस', '21': 'इक्कीस', 'nerdlogic.co': 'नर्डलॉजिक डॉट सी ओ', 'nerdlogic.co.': 'नर्डलॉजिक डॉट सी ओ', '2': 'दो'}
HNUM = {'1971': 'उन्नीस सौ इकहत्तर', '350': 'तीन सौ पचास', '425': 'चार सौ पच्चीस', '21': 'इक्कीस', '2': 'दो'}
def spoken(tok):
    t = tok.strip(',।?!:'); return SPOKEN.get(t, SPOKEN.get(t.rstrip('.'), t))
def heard(w):
    t = w.strip(); t = HNUM.get(t.strip(',.?!'), t); t = re.sub(r'(?i)nerd ?logic', 'नर्डलॉजिक', t); t = re.sub(r'(?i)^dot$', 'डॉट', t); t = re.sub(r'(?i)^co$', 'सी ओ', t); return t
def sim(a, b):
    if not a or not b: return .3
    return SequenceMatcher(None, a, b).ratio()
def align(toks, hw):
    n, m = len(toks), len(hw); TS = [skel(spoken(t)) for t in toks]; HS = [skel(heard(w[0])) for w in hw]; NEG = -1e9
    f = [[NEG] * (m + 1) for _ in range(n + 1)]; bk = [[None] * (m + 1) for _ in range(n + 1)]; f[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if f[i][j] == NEG: continue
            if j < m and f[i][j] - .12 > f[i][j + 1]: f[i][j + 1] = f[i][j] - .12; bk[i][j + 1] = (i, j, 's')      # heard word unused
            if i < n:
                for k in range(0, 4):
                    if j + k > m: break
                    sc = (sim(TS[i], ''.join(HS[j:j + k])) - .45) * (len(TS[i]) + 2) if k else -.35 * (len(TS[i]) + 2)
                    if f[i][j] + sc > f[i + 1][j + k]: f[i + 1][j + k] = f[i][j] + sc; bk[i + 1][j + k] = (i, j, k)
    best = max(range(m + 1), key=lambda j: f[n][j]); res = [None] * n; i, j = n, best
    while (i, j) != (0, 0):
        pi, pj, k = bk[i][j]
        if k != 's': res[pi] = (pj, pj + k) if k else None
        i, j = pi, pj
    return res
TL = json.load(open(R + '/audio/timeline.json'))['sentences']; SC = {s['g']: [] for s in json.load(open(R + '/script.json'))['sentences']}
for s in json.load(open(R + '/script.json'))['sentences']: SC[s['g']].append(s)
G = []
for t in TL:
    txt = ' '.join(s['cap'] for s in SC[t['group']]); toks = txt.split(); hw = t['words']
    w0 = hw[0][1]; w1 = hw[-1][2]
    if VOICE is not None:      # Whisper puts a group's first word at the start of the take; use the real voice onset instead (captions were leading by ~0.2 s)
        a0 = max(0, int((w0 - .25) * VSR)); a1 = int((w0 + 1.0) * VSR); seg = VOICE[a0:a1]; k = int(.01 * VSR); n = len(seg) // k
        if n > 3:
            env = np.sqrt((seg[:n * k].reshape(n, k) ** 2).mean(1)); hit = np.where(env > .07 * env.max())[0]
            if len(hit): w0 = max(w0, round((a0 + hit[0] * k) / VSR, 3)); hw = [[hw[0][0], w0, max(w0 + .05, hw[0][2])]] + hw[1:]; ch = [len(re.sub(r'[,।?!:]', '', x)) + 1 for x in toks]
    al = align(toks, hw); st = [None] * len(toks); en = [None] * len(toks)
    for i, r in enumerate(al):
        if r: st[i] = hw[r[0]][1]; en[i] = hw[r[1] - 1][2]
    words = []; i = 0
    while i < len(toks):
        if st[i] is not None: words.append([toks[i], round(st[i], 3), round(en[i], 3)]); i += 1; continue
        j = i
        while j < len(toks) and st[j] is None: j += 1
        a = en[i - 1] if i > 0 else w0; b = st[j] if j < len(toks) else w1; tot = sum(ch[i:j]); x = a
        for q in range(i, j):
            y = x + max(0, b - a) * ch[q] / tot; words.append([toks[q], round(x, 3), round(y, 3)]); x = y
        i = j
    for q in range(1, len(words)):      # keep strictly monotonic starts
        if words[q][1] < words[q - 1][1]: words[q][1] = words[q - 1][1]
    G.append(dict(id=t['group'], start=t['start'], end=t['end'], w0=round(w0, 3), w1=round(w1, 3), words=words))
DUR = float(os.environ.get('DUR', '60'))
open(R + '/site/timing.js', 'w').write('window.TIMING=' + json.dumps(dict(dur=DUR, groups=G), ensure_ascii=False) + ';')
print('timing.js', len(G), 'groups; last ends', G[-1]['end'])
