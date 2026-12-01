#!/usr/bin/env python3
"""Narration master for 'Ramayana vs Dangal' (60.0 s news Reel). Deterministic numpy premix, no ffmpeg adelay/amix.
1. takes (audio/takes, cloned OmniVoice, speed 1.0, never sped up/cut) get the natural pauses they lack (scripts/pause_rules.py targets x K, +-12 % jitter,
   cut only inside real silence, band-limited room tone matched to the take's own floor) -- same method as scripts/pause_inject.py, but with a stable hash.
2. K (one global pause scale) is solved so lead + speech + pauses + tail = exactly 60.0 s. K < 1 tightens pauses, K > 1 relaxes them. Words are never touched.
3. level-match takes, join with a continuous room-tone bed, resample to 48 kHz, dual-mono stereo, loudnorm to -16 LUFS (2-pass linear), exact 2,880,000 samples.
usage: python3 voice/master.py [--k K]    -> voice/narration_master.wav, voice/master_report.json, audio/master_words.json"""
import os, sys, re, json, zlib, difflib, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
sys.path.insert(0, '/home/user/video-generator/scripts'); import pause_rules as PR
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H); A = R + '/audio'; TK = A + '/takes'; SR = 24000; OSR = 48000
TARGET = 60.0; LEAD = 0.12; TAIL_MIN = 0.45
SL = json.load(open(R + '/script.json')); S = SL['sentences']; OV = SL.get('pause_after', {}); PW = SL.get('pause_weight', {}); qc = json.load(open(A + '/qc3.json'))
GROUPS = []
for s in S:
    if not GROUPS or GROUPS[-1][0] != s['g']: GROUPS.append((s['g'], []))
    GROUPS[-1][1].append(s)
MERGE = {'ट':'त','ठ':'थ','ड':'द','ढ':'ध','ष':'स','श':'स','ण':'न','ञ':'न','ङ':'न','ज़':'ज','फ़':'फ','क़':'क','ख़':'ख','ग़':'ग','ड़':'र','ढ़':'र','ऑ':'ओ','ऐ':'ए','औ':'ओ','ई':'इ','ऊ':'उ','आ':'अ'}
def skel(t):
    t = re.sub(r'[़्ँंःा-ौ॑-॔।,.?!:;—\'"’‘ \-]', '', t); return ''.join(MERGE.get(c, c) for c in t)
def h16(*a): return zlib.crc32(repr(a).encode()) & 0xffff
def noise_like(n, floor, seed):
    rng = np.random.default_rng(seed); x = rng.standard_normal(n).astype('float32'); sos = butter(2, [100 / (SR / 2), 1800 / (SR / 2)], btype='band', output='sos'); x = sosfilt(sos, x).astype('float32')
    return x / (np.sqrt((x ** 2).mean()) + 1e-9) * floor
def inject(gid, ids, k):
    a, _ = sf.read(f'{TK}/{gid}.wav'); a = a.astype('float32'); W = [[w[0], w[1], w[2]] for w in qc[gid]['words']]
    toks = [(t, si) for si, s in enumerate(ids) for t in s['B'].split() if t != '—']
    sk_s = [skel(t[0]) for t in toks]; sk_w = [skel(w[0]) for w in W]; sm = difflib.SequenceMatcher(None, sk_s, sk_w, autojunk=False); mapw = {}
    for blk in sm.get_matching_blocks():
        for q in range(blk.size): mapw[blk.b + q] = blk.a + q
    bnd = []
    for j in range(len(W) - 1):
        kind = None; stext = ''; ov = None; wgt = 1.0
        if j in mapw:
            t, si = toks[mapw[j]]; kind = PR.mark_kind(t); stext = ids[si]['B']
            if (mapw[j] + 1 >= len(toks)) or (toks[mapw[j] + 1][1] != si):
                if ids[si]['id'] in OV: ov = OV[ids[si]['id']]
                wgt = PW.get(ids[si]['id'], 1.0)
        else: kind = PR.mark_kind(W[j][0])
        if kind: bnd.append((j, kind, PR.target(kind, stext, ov) * wgt))
    out = a.copy(); shifts = []; fr = int(.01 * SR); env = np.sqrt(np.convolve(a ** 2, np.ones(fr) / fr, 'same')); floor = max(float(np.percentile(env[env > 0], 5)), 8e-5)
    fr2 = int(.005 * SR); e5 = np.sqrt(np.convolve(a ** 2, np.ones(fr2) / fr2, 'same')); n_ins = 0
    for j, kind, tgt in sorted(bnd, key=lambda b: -b[0]):
        w0, w1 = W[j], W[j + 1]; gap = max(0.0, w1[1] - w0[2]); tgt = PR.jitter(h16(gid, j), tgt) * k; add = tgt - gap
        if add < .06: continue
        lo = int(max(0, w0[2] - .05) * SR); hi = int(min(len(a), w1[1] + .05) * SR); hi = max(hi, lo + int(.06 * SR))
        quiet = e5[lo:hi] < max(10 * floor, 8e-4); best = None; i = 0
        while i < len(quiet):
            if quiet[i]:
                q = i
                while q < len(quiet) and quiet[q]: q += 1
                if (q - i) >= int(.03 * SR) and (best is None or (q - i) > best[1] - best[0]): best = (i, q)
                i = q
            else: i += 1
        if best is None: continue
        cut = lo + (best[0] + best[1]) // 2; runlvl = float(np.sqrt((a[lo + best[0]: lo + best[1]] ** 2).mean())); n = int(add * SR); f = int(.012 * SR)
        N = noise_like(n, min(runlvl, floor * 1.5) * .8, h16(gid, j, 'n')); N[:f] *= np.sin(np.linspace(0, np.pi / 2, f)) ** 2; N[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2
        A1 = out[:cut].copy(); B1 = out[cut:].copy(); A1[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)); B1[:f] *= np.sin(np.linspace(0, np.pi / 2, f))
        out = np.concatenate([A1, N, B1]); shifts.append((cut / SR, add)); n_ins += 1
    shifts.sort(); NW = []
    for w in W:
        d = sum(ad for ct, ad in shifts if w[1] >= ct - 1e-6); de = sum(ad for ct, ad in shifts if w[2] > ct + 1e-6 and w[1] >= ct - 1e-6 or (w[1] >= ct - 1e-6))
        NW.append([w[0].strip(), round(w[1] + d, 3), round(w[2] + de, 3)])
    return out, NW, n_ins
def voiced_rms(a):
    import librosa
    fr = librosa.util.frame(a, frame_length=480, hop_length=240); r = np.sqrt((fr ** 2).mean(0)); v = r[r > r.max() * 0.1]; return float(np.sqrt((v ** 2).mean())) if len(v) else 1e-4
def build(k):
    parts = []; gaps = []
    for gi, (gid, ids) in enumerate(GROUPS):
        a, W, n = inject(gid, ids, k); nz = np.where(np.abs(a) > 0.012)[0]; a0 = max(0, nz[0] - int(0.05 * SR)); a1 = min(len(a), nz[-1] + int(0.12 * SR))
        W = [[w[0], round(w[1] - a0 / SR, 3), round(w[2] - a0 / SR, 3)] for w in W]; parts.append((gid, a[a0:a1], W, n))
        gaps.append(0.0 if gi == len(GROUPS) - 1 else PR.jitter(h16(gid, 'gap'), PR.gap_for([s['B'] for s in ids], OV.get(ids[-1]['id']))) * k * PW.get(ids[-1]['id'], 1.0))
    total = LEAD + sum(len(p[1]) / SR for p in parts) + sum(gaps) + TAIL_MIN
    return parts, gaps, total
def solve():
    lo, hi = 0.2, 4.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if build(mid)[2] > TARGET: hi = mid
        else: lo = mid
    return lo
if __name__ == '__main__':
    K = float(sys.argv[sys.argv.index('--k') + 1]) if '--k' in sys.argv else solve(); parts, gaps, total = build(K)
    print('K =', round(K, 3), 'natural length at K =', round(total, 2), 's  speech+internal =', round(sum(len(p[1]) for p in parts) / SR, 2), 's')
    TOT = int(TARGET * OSR); wave = np.zeros(TOT, 'float32'); cur = int(LEAD * OSR); words = []; groups = []; TARGET_RMS = 0.085
    for (gid, a, W, n), g in zip(parts, gaps + [0]):
        a = a * (TARGET_RMS / voiced_rms(a)); XF = int(0.03 * SR); a = a.copy(); a[:XF] *= np.sin(np.linspace(0, np.pi / 2, XF)); a[-XF:] *= np.cos(np.linspace(0, np.pi / 2, XF))
        y = resample_poly(a, 2, 1).astype('float32'); wave[cur:cur + len(y)] += y[:max(0, TOT - cur)]; t0 = cur / OSR
        words += [[w[0], round(t0 + w[1], 3), round(t0 + w[2], 3), gid] for w in W]; groups.append(dict(group=gid, start=round(t0, 3), end=round(t0 + len(y) / OSR, 3), pauses_inserted=n))
        cur += len(y) + int(g * OSR)
    rng = np.random.default_rng(7); bed = sosfilt(butter(2, [120 / (OSR / 2), 3500 / (OSR / 2)], btype='band', output='sos'), rng.standard_normal(TOT)).astype('float32'); bed = bed / (np.abs(bed).max() + 1e-9) * 0.0035
    wave = wave + bed; stereo = np.stack([wave, wave], 1); tmp = A + '/master_pre.wav'; sf.write(tmp, stereo, OSR, subtype='PCM_24')
    cmd = lambda extra: ['ffmpeg', '-hide_banner', '-nostats', '-i', tmp, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11' + extra, '-f', 'null', '-']
    j = json.loads((lambda s: s[s.rindex('{'):])(subprocess.run(cmd(':print_format=json'), capture_output=True, text=True).stderr))
    out = H + '/narration_master.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true", '-ar', str(OSR), '-ac', '2', '-c:a', 'pcm_s16le', out], check=True)
    y, sr = sf.read(out); print('master', y.shape, sr, round(len(y) / sr, 4), 's')
    json.dump(dict(K=round(K, 4), words=words, groups=groups, gaps=[round(g, 3) for g in gaps]), open(A + '/master_words.json', 'w'), ensure_ascii=False, indent=1)
