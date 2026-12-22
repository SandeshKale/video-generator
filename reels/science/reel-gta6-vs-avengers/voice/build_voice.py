#!/usr/bin/env python3
"""GTA 6 vs Avengers (60 s) -- narration master (voice only). Adapted from jatayu-40s/voice/build_40s.py.

Pipeline (branch method, see CLAUDE.md "natural pauses" + HINGLISH-VOICEOVER-GUIDE):
  1. takes   : OmniVoice 0.2.1, CPU fp32, language='hi', num_step=32, instruct 'male, middle-aged, low pitch, indian accent',
               every take cloned from the ONE liked opening take (REF_WAV in tools/common.py). Breath groups of 1-2 sentences.
               Gate per take: Whisper (medium int8, 16 kHz) coverage 0.93-1.08, plus timbre similarity to the ref and pitch closeness.
               Resumable: accepted takes live in takes/ and qc.json; RETRY=g3,g5 re-rolls groups.
  2. pauses  : punctuation-driven pause injection (comma .26, sentence .55, ? .90, reveal .95, +-12% jitter) by inserting
               band-limited room tone at the take's own noise floor, only inside real silence (never cuts into a word).
  3. premix  : groups placed at exact sample offsets (each line aimed at its shot start, natural pace wins) on one continuous
               room-tone bed, numpy only, exactly 40.00 s, loudness-normalised once to -16 LUFS (pyloudnorm).
usage: /opt/vo/bin/python -I build_40s.py [takes|assemble|all]
"""
import os, sys, json, time, zlib, difflib, numpy as np, soundfile as sf, librosa
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/tools'); sys.path.insert(0, '/home/user/video-generator/scripts')
import common as C, pause_rules as PR
SR = C.SR; TK = H + '/takes'; TKP = H + '/takes_paused'; os.makedirs(TK, exist_ok=True); os.makedirs(TKP, exist_ok=True)
SC = json.load(open(H + '/script.json')); LINES = SC['lines']; L = {x['id']: x for x in LINES}
GROUPS = []
for x in LINES:
    if not GROUPS or GROUPS[-1][0] != x['g']: GROUPS.append((x['g'], []))
    GROUPS[-1][1].append(x['id'])
DUR = 60.0; TAIL_MIN = .20; VOICE_END = float(os.environ.get('VOICE_END', '58.4'))  # voice ends here; the rest is the end-card tail
QP = H + '/qc.json'; qc = json.load(open(QP)) if os.path.exists(QP) else {}
mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
SPEED = float(os.environ.get('SPEED', '1.0'))     # approved speed 1.0; never sped up

def tts_text(ids): return ' '.join(L[i].get('tts', L[i]['text']) for i in ids)

# ---------------------------------------------------------------- 1. takes
def f0med(a):
    y = librosa.resample(a, orig_sr=SR, target_sr=16000); f0, _, _ = librosa.pyin(y, fmin=60, fmax=350, sr=16000, frame_length=1024, hop_length=160); f = f0[~np.isnan(f0)]
    return float(np.median(f)) if len(f) > 20 else 0.0
_sv = None
def timbre(a):
    global _sv
    import torch
    if _sv is None:
        from transformers import AutoFeatureExtractor, WavLMForXVector
        _sv = (AutoFeatureExtractor.from_pretrained('microsoft/wavlm-base-plus-sv'), WavLMForXVector.from_pretrained('microsoft/wavlm-base-plus-sv').eval())
    y = librosa.resample(a, orig_sr=SR, target_sr=16000)
    with torch.no_grad(): return _sv[1](**_sv[0](y, sampling_rate=16000, return_tensors='pt')).embeddings[0]
def cos(u, v):
    import torch; return float(torch.nn.functional.cosine_similarity(u, v, dim=0))
def longest_gap(words):
    return max([b[1] - a[2] for a, b in zip(words, words[1:])] or [0.0])

if mode in ('takes', 'all'):
    ref, rsr = sf.read(C.REF_WAV); ref = ref.astype('float32')
    if rsr != SR: ref = librosa.resample(ref, orig_sr=rsr, target_sr=SR)
    REF_F0 = f0med(ref); REF_T = timbre(ref); print('ref f0', round(REF_F0), flush=True)
    RETRY = [x for x in os.environ.get('RETRY', '').split(',') if x]
    for x in RETRY: qc.pop(x, None)
    for gi, (gid, ids) in enumerate(GROUPS):
        wp = f'{TK}/{gid}.wav'
        if gid in qc and os.path.exists(wp): continue
        text = tts_text(ids); best = None; tries = []
        for tr in range(8 if gid in RETRY else 5):
            seed = 7000 + 53 * gi + tr + (500 if gid in RETRY else 0)
            t0 = time.time(); sp = min([L[i].get('speed', SPEED) for i in ids]); a = C.gen(text, seed, speed=sp); words = C.transcribe(a); cov, ratio, heard = C.coverage(text, words)
            f0 = f0med(a); sim = cos(timbre(a), REF_T); dur = len(a) / SR; span = (words[-1][2] - words[0][1]) if words else dur
            rate = len(text.split()) / max(.1, span); lg = longest_gap(words); th = C.term_hits(text, heard); term_ok = all(v >= 80 for v in th.values())
            cov_ok = .93 <= cov <= 1.08; flow_ok = lg <= .9 and 2.6 <= rate <= 4.2
            score = .45 * ratio + 25 * max(0, min(1, (sim - .80) / .18)) + max(0, 20 - 1.2 * abs(f0 - REF_F0)) + (10 if flow_ok else 0) + (15 if cov_ok else -40) + (10 if term_ok else -25)
            rec = dict(seed=seed, speed=sp, cov=round(cov, 3), ratio=round(ratio, 1), f0=round(f0), sim=round(sim, 3), rate=round(rate, 2), longest_gap=round(lg, 2), dur=round(dur, 2), score=round(score, 1), terms=th, heard=heard)
            tries.append(rec); print(gid, tr, json.dumps(rec, ensure_ascii=False), f'({time.time()-t0:.0f}s)', flush=True)
            if best is None or score > best[0]: best = (score, a, words, rec)
            if cov_ok and ratio >= 88 and sim >= .90 and abs(f0 - REF_F0) <= 30 and flow_ok and term_ok: break
        sf.write(wp, best[1], SR)
        qc[gid] = dict(text=text, **best[3], tries=len(tries), all_tries=tries, words=[(w[0], round(w[1], 3), round(w[2], 3)) for w in best[2]])
        json.dump(qc, open(QP, 'w'), ensure_ascii=False, indent=1)
    print('takes done', flush=True)

# ---------------------------------------------------------------- 2. pauses (adapted from scripts/pause_inject.py)
def noise_like(n, floor, seed):
    from scipy.signal import butter, sosfilt
    rng = np.random.default_rng(seed); x = rng.standard_normal(n).astype('float32'); sos = butter(2, [100 / (SR / 2), 1800 / (SR / 2)], btype='band', output='sos')
    x = sosfilt(sos, x).astype('float32'); return x / (np.sqrt((x ** 2).mean()) + 1e-9) * floor
def kind_of(tok):
    if tok.strip() in ('—', '-', '–'): return 'C'
    if tok.rstrip().endswith('...') or tok.rstrip().endswith('…'): return 'S'
    return PR.mark_kind(tok)
def inject(gid, ids):
    a, _ = sf.read(f'{TK}/{gid}.wav'); a = a.astype('float32'); W = [list(w) for w in qc[gid]['words']]
    toks = []                                    # (token, line index, is_last_of_line)
    for li, i in enumerate(ids):
        tt = L[i].get('tts', L[i]['text']).split()
        for k, t in enumerate(tt): toks.append((t, li, k == len(tt) - 1))
    # a standalone dash carries its pause to the previous word
    T2 = []
    for t, li, last in toks:
        if t in ('—', '–') and T2: T2[-1] = (T2[-1][0] + ',', T2[-1][1], T2[-1][2])
        else: T2.append((t, li, last))
    toks = T2; sk_s = [C.skel(t[0]) for t in toks]; sk_w = [C.skel(w[0]) for w in W]
    sm = difflib.SequenceMatcher(None, sk_s, sk_w, autojunk=False); mapw = {}
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): mapw[blk.b + k] = blk.a + k
    bnd = []
    for j in range(len(W) - 1):
        if j not in mapw: continue
        t, li, last = toks[mapw[j]]; kind = kind_of(t)
        if kind: bnd.append((j, kind, PR.target(kind, L[ids[li]]['text'], L[ids[li]].get('pause_after') if last else None)))
    fr = int(.01 * SR); env = np.sqrt(np.convolve(a ** 2, np.ones(fr) / fr, 'same')); floor = max(float(np.percentile(env[env > 0], 5)), 8e-5)
    e5 = np.sqrt(np.convolve(a ** 2, np.ones(int(.005 * SR)) / int(.005 * SR), 'same'))
    out = a.copy(); shifts = []; rep = []
    for j, kind, tgt in sorted(bnd, key=lambda b: -b[0]):
        w0, w1 = W[j], W[j + 1]; gap = max(0.0, w1[1] - w0[2]); tgt = PR.jitter((zlib.crc32(gid.encode()) + 7919 * j) & 0xffff, tgt); add = tgt - gap
        if add < .06: rep.append(dict(after=w0[0], kind=kind, gap=round(gap, 2), added=0)); continue
        lo = int(max(0, w0[2] - .05) * SR); hi = max(int(min(len(a) / SR, w1[1] + .05) * SR), lo + int(.06 * SR))
        quiet = e5[lo:hi] < max(10 * floor, 8e-4); best = None; i = 0
        while i < len(quiet):
            if quiet[i]:
                k = i
                while k < len(quiet) and quiet[k]: k += 1
                if (k - i) >= int(.03 * SR) and (best is None or (k - i) > best[1] - best[0]): best = (i, k)
                i = k
            else: i += 1
        if best is None: rep.append(dict(after=w0[0], kind=kind, gap=round(gap, 2), added=0, note='no silence, skipped')); continue
        cut = lo + (best[0] + best[1]) // 2; runlvl = float(np.sqrt((a[lo + best[0]: lo + best[1]] ** 2).mean()))
        n = int(add * SR); f = int(.012 * SR); N = noise_like(n, min(runlvl, floor * 1.5) * .8, (zlib.crc32(gid.encode()) + j) & 0xffff)
        N[:f] *= np.sin(np.linspace(0, np.pi / 2, f)) ** 2; N[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2
        A1 = out[:cut].copy(); B1 = out[cut:].copy(); A1[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)); B1[:f] *= np.sin(np.linspace(0, np.pi / 2, f))
        out = np.concatenate([A1, N, B1]); shifts.append((cut / SR, add)); rep.append(dict(after=w0[0], kind=kind, gap=round(gap, 2), added=round(add, 2)))
    NW = [[w[0], round(w[1] + sum(d for c, d in shifts if w[1] >= c - 1e-6), 3), round(w[2] + sum(d for c, d in shifts if w[1] >= c - 1e-6), 3)] for w in W]
    # line start/end inside the group (first/last matched word of each line)
    lt = {}
    for j, w in enumerate(NW):
        if j in mapw:
            li = toks[mapw[j]][1]; s, e = lt.get(li, (w[1], w[2])); lt[li] = (min(s, w[1]), max(e, w[2]))
    return out, NW, rep, floor, [lt.get(li) for li in range(len(ids))]

# ---------------------------------------------------------------- 3. premix
if mode in ('assemble', 'all'):
    import pyloudnorm as pyln
    G = []
    for gid, ids in GROUPS:
        out, NW, rep, floor, lt = inject(gid, ids)
        nz = np.where(np.abs(out) > max(.01, 6 * floor))[0]; a0 = max(0, nz[0] - int(.04 * SR)); a1 = min(len(out), nz[-1] + int(.10 * SR))
        seg = out[a0:a1].copy(); f = int(.02 * SR); seg[:f] *= np.sin(np.linspace(0, np.pi / 2, f)); seg[-f:] *= np.cos(np.linspace(0, np.pi / 2, f))
        sf.write(f'{TKP}/{gid}.wav', seg, SR)
        lt = [(s - a0 / SR, e - a0 / SR) if s is not None else None for s, e in (x if x else (None, None) for x in lt)]
        G.append(dict(gid=gid, ids=ids, a=seg, floor=floor, rep=rep, lines=lt, words=[[w[0], w[1] - a0 / SR, w[2] - a0 / SR] for w in NW],
                      gap=PR.gap_for([L[ids[-1]]['text']], L[ids[-1]].get('pause_after'))))
    # placement in VOICE coordinates: on/off = first/last frame above 6% of the group's peak 10 ms energy (the files carry soft
    # onsets and tails, so file-edge gaps would add ~.3 s of hidden silence). Voice of the group's first line aims at its shot start + .04.
    for g in G:
        e = np.sqrt(np.convolve(g['a'] ** 2, np.ones(240) / 240, 'same')); v = np.where(e > e.max() * .06)[0]; g['on'] = v[0] / SR; g['off'] = v[-1] / SR
    lens = [len(g['a']) / SR for g in G]
    # sequential placement: first voice onset at .04 s; between groups the punctuation gap (pause_rules), scaled uniformly so the voice ends at VOICE_END
    gaps = [G[k]['gap'] for k in range(len(G) - 1)]; speech = sum(g['off'] - g['on'] for g in G)
    room = VOICE_END - .04 - speech
    # reveal gaps (pause_after >= .9: a number landing) keep >= .80 s; ordinary sentence gaps share what is left (floor .30)
    rev = [x >= .9 for x in gaps]; rv = [min(x, .95) if r else 0 for x, r in zip(gaps, rev)]
    rest = room - sum(rv); ordn = sum(x for x, r in zip(gaps, rev) if not r)
    scale = max(.30 / max(gaps), min(2.0, rest / ordn))
    gaps = [rv[k] if rev[k] else max(.30, gaps[k] * scale) for k in range(len(gaps))]
    starts = []; t = .04
    for k, g in enumerate(G):
        s0 = t - g['on']; starts.append(s0); t = s0 + g['off'] + (gaps[k] if k < len(gaps) else 0)
    fits = starts[-1] + G[-1]['off'] <= DUR - .5 and starts[0] + G[0]['on'] >= 0
    print('gap scale', round(scale, 3), 'speech', round(speech, 2), 'voice end', round(starts[-1] + G[-1]['off'], 2))
    N = int(round(DUR * SR)); wave = np.zeros(N, dtype='float32')
    TARGET = .085
    def vrms(a):
        fr = librosa.util.frame(a, frame_length=480, hop_length=240); r = np.sqrt((fr ** 2).mean(0)); v = r[r > r.max() * .1]; return float(np.sqrt((v ** 2).mean()))
    floors = []
    for g, s in zip(G, starts):
        gain = TARGET / vrms(g['a']); a = g['a'] * gain; floors.append(g['floor'] * gain)
        i0 = int(round(s * SR))
        if i0 < 0: a = a[-i0:]; i0 = 0           # file's leading pad (pre-voice) falls before 0 s
        n = min(len(a), N - i0); wave[i0:i0 + n] += a[:n]
    # continuous band-limited room tone under the whole track, at the takes' own (gain-matched) noise floor; ducked under the takes so it never doubles
    fl = float(np.median(floors)); bed = noise_like(N, fl * .8, 7)
    mask = np.zeros(N, dtype='float32')
    for g, s in zip(G, starts):
        i0 = int(round(s * SR)); mask[max(0, i0):max(0, i0 + len(g['a']))] = 1
    k = int(.03 * SR); mask = np.convolve(mask, np.ones(k) / k, 'same'); wave = wave + bed * (1 - mask)
    # loudness: -16 LUFS integrated with a deterministic look-ahead peak limiter (ceiling -1.5 dBTP, 4x oversampled detection), iterated
    from scipy.signal import resample_poly
    from scipy.ndimage import minimum_filter1d
    OSR = 48000; wave = resample_poly(wave, 2, 1).astype('float32')             # deliver at 48 kHz for video assembly (exactly 1,920,000 samples)
    CEIL = 10 ** (-1.5 / 20); LA = int(.003 * OSR); REL = .060
    def limit(x):
        up = np.abs(resample_poly(x, 4, 1)).reshape(-1, 4).max(1)[:len(x)]       # inter-sample peak estimate per sample
        need = np.minimum(1.0, CEIL / np.maximum(up, 1e-9))
        g = minimum_filter1d(need, size=2 * LA + 1)                              # look-ahead: gain is already down when the peak arrives
        a = np.exp(-1 / (REL * OSR)); out = np.empty_like(g); cur = 1.0
        for i in range(len(g)):                                                  # instant attack (via look-ahead), smooth release
            cur = g[i] if g[i] < cur else a * cur + (1 - a) * g[i]; out[i] = cur
        sm = np.convolve(out, np.ones(LA) / LA, 'same'); return x * np.minimum(sm, out)
    meter = pyln.Meter(OSR); y = wave.copy(); lufs0 = meter.integrated_loudness(wave)
    for it in range(6):
        cur = meter.integrated_loudness(y); y = y * 10 ** ((-16.0 - cur) / 20); y = limit(y)
    wave = y.astype('float32'); lufs = meter.integrated_loudness(wave)
    tp = 20 * np.log10(np.abs(resample_poly(wave, 4, 1)).max()); peak = tp
    sf.write(H + '/narration.wav', wave, OSR, subtype='PCM_24')
    # report
    # line times: Whisper word starts snapped to the real voice onset/offset in the group audio (Whisper words run ~.15 s early and
    # merged/Latin-spelled last words can't be matched, so ends come from energy: last voiced frame before the next line's onset)
    lines = []
    for g, s0 in zip(G, starts):
        e = np.sqrt(np.convolve(g['a'] ** 2, np.ones(240) / 240, 'same')); thr = e.max() * .06; v = e > thr; n = len(v)
        ons = []
        for li, lt in enumerate(g['lines']):
            if li == 0:
                i = 0
                while i < n and not v[i]: i += 1
                ons.append(i); continue
            t = lt[0] if lt else 0.0; lo = int(max(0, t - .45) * SR); hi = int(min(n / SR, t + .45) * SR); best = None; i = lo
            while i < hi:
                if not v[i]:
                    k = i
                    while k < hi and not v[k]: k += 1
                    if best is None or k - i > best[1] - best[0]: best = (i, k)
                    i = k
                else: i += 1
            ons.append(best[1] if best else int(t * SR))
        for li, i in enumerate(g['ids']):
            j = (ons[li + 1] if li + 1 < len(ons) else n) - 1
            while j > ons[li] and not v[j]: j -= 1
            st, en = s0 + ons[li] / SR, s0 + j / SR
            lines.append(dict(id=i, beat=L[i]['beat'], start=round(st, 3), end=round(en, 3), text=L[i]['text']))
    env = np.sqrt(np.convolve(wave ** 2, np.ones(960) / 960, 'same')); speech = env > env.max() * .03
    rep = dict(sample_rate=OSR, samples=len(wave), duration_s=round(len(wave) / OSR, 4), lufs=round(lufs, 2), true_peak_dbtp=round(float(peak), 2), lufs_before_norm=round(lufs0, 2), fits_60s=bool(fits), gap_scale=round(scale, 3), gaps=[round(x, 2) for x in gaps],
               speech_end=round(starts[-1] + G[-1]['off'], 2), silence_pct=round(100 * (1 - speech.mean()), 1),
               groups=[dict(gid=g['gid'], start=round(s, 3), len=round(len(g['a']) / SR, 2), pauses=g['rep'], words=[[w[0], round(s + w[1], 3), round(s + w[2], 3)] for w in g['words']]) for g, s in zip(G, starts)], lines=lines)
    json.dump(rep, open(H + '/master_report.json', 'w'), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in rep.items() if k not in ('groups', 'lines')}))
    for x in lines: print(x['id'], x['beat'], x['start'], x['end'])
