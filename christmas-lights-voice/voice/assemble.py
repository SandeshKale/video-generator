#!/usr/bin/env python3
"""Deterministic 60.0 s narration master. Beats are placed at exact sample offsets with numpy (no ffmpeg adelay/amix), over one continuous band-limited room-tone bed
matched to the takes' own noise floor; between-group gaps follow the punctuation rules (. .55 s, ? .90 s, reveal .95 s, +-12 % jitter) and the leftover time is spread
evenly over the gaps (never by speeding a take up). Then ONE loudnorm to -14 LUFS (two-pass, linear), 48 kHz stereo, length forced to exactly 60.000 s."""
import os, sys, json, re, subprocess, numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt
from scipy.ndimage import uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H); A = R + '/audio'; TK = A + '/takes'; SRI = 24000; SR = 48000; DUR = 60.0; N = int(DUR * SR)
S = json.load(open(R + '/script.json'))['sentences']; qc = json.load(open(A + '/qc3.json'))
G = []
for s in S:
    if not G or G[-1][0] != s['g']: G.append((s['g'], []))
    G[-1][1].append(s)
def voiced_rms(a):
    fr = np.lib.stride_tricks.sliding_window_view(a, 960)[::480]; r = np.sqrt((fr ** 2).mean(1)); v = r[r > r.max() * .1]; return float(np.sqrt((v ** 2).mean()))
takes = {}; floors = []
for g, ids in G:
    a, sr = sf.read(f'{TK}/{g}.wav'); a = a.astype('float32'); assert sr == SRI
    fr = np.lib.stride_tricks.sliding_window_view(a, 480)[::240]; r = np.sqrt((fr ** 2).mean(1)); floors.append(float(np.percentile(r, 5)))
    a = resample_poly(a, 2, 1).astype('float32'); a *= 0.085 / voiced_rms(a)
    nz = np.where(np.abs(a) > 0.012)[0]; c0 = max(0, nz[0] - int(.04 * SR)); c1 = min(len(a), nz[-1] + int(.12 * SR)); a = a[c0:c1].copy(); xf = int(.03 * SR)
    a[:xf] *= np.sin(np.linspace(0, np.pi / 2, xf)); a[-xf:] *= np.cos(np.linspace(0, np.pi / 2, xf))
    w = [[x[0], x[1] - c0 / SR / 2, x[2] - c0 / SR / 2] for x in qc[g]['words']]; takes[g] = (a, w)
floor = float(np.median(floors)) * 0.085 / 0.085
def gap_for(text, rng):
    t = text.strip(); k = .55
    if t.endswith('?'): k = .90
    if re.search(r'(कहते हैं|कहलाता|जला।)$', t): k = .95
    return k * (1 + rng.uniform(-.12, .12))
rng = np.random.default_rng(7); gaps = [gap_for(ids[-1]['B'], rng) for g, ids in G[:-1]]
speech = sum(len(takes[g][0]) / SR for g, _ in G); lead = .18; tail_min = 1.3
spare = DUR - tail_min - lead - speech - sum(gaps)
print('speech s', round(speech, 2), 'gaps', round(sum(gaps), 2), 'spare', round(spare, 2))
if spare < 0: sys.exit('takes too long for 60 s without speeding up: shorten a line')
gaps = [g + spare / len(gaps) for g in gaps]
# one continuous room-tone bed (band-limited, level from the takes' own floor)
rr = np.random.default_rng(3); bed = rr.standard_normal(N + 4800).astype('float32'); bed = sosfilt(butter(2, [90 / (SR / 2), 2200 / (SR / 2)], btype='band', output='sos'), bed).astype('float32')[:N]
bed = bed / (np.sqrt((bed ** 2).mean()) + 1e-9) * floor * .85
wave = bed.copy(); t0 = lead; timeline = []
for gi, (g, ids) in enumerate(G):
    a, w = takes[g]; i = int(round(t0 * SR)); wave[i:i + len(a)] += a
    timeline.append(dict(group=g, start=round(t0, 3), end=round(t0 + len(a) / SR, 3), words=[[x[0], round(t0 + x[1], 3), round(t0 + x[2], 3)] for x in w]))
    t0 += len(a) / SR + (gaps[gi] if gi < len(gaps) else 0)
print('last group ends', round(t0, 2))
wave *= .89 / np.abs(wave).max()
sf.write(A + '/master_pre.wav', wave[:N], SR, subtype='FLOAT')
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/master_pre.wav', '-af', 'loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', A + '/master_pre.wav', '-af', f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true:print_format=summary,aresample=48000", '-ac', '2', '-ar', '48000', '-c:a', 'pcm_s24le', A + '/_ln.wav'], check=True)
x, sr = sf.read(A + '/_ln.wav', dtype='float32'); assert sr == 48000 and x.ndim == 2 and x.shape[1] == 2
x = x[:N] if len(x) >= N else np.concatenate([x, np.zeros((N - len(x), 2), 'float32')])
def meas(path):
    s = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', s)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', s)[-1])
sf.write(A + '/_ln2.wav', x, 48000, subtype='PCM_24'); l0, _ = meas(A + '/_ln2.wav'); g = 10 ** ((-14.0 - l0) / 20); x = (x * g).astype('float32')   # loudnorm landed 0.4 LU low; one scalar trim (no limiter, peak stays far below 0 dBFS)
sf.write(R + '/christmas-lights-narration.wav', x, 48000, subtype='PCM_24'); os.remove(A + '/_ln.wav'); os.remove(A + '/_ln2.wav')
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', R + '/christmas-lights-narration.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
# silence stats on the final master
m = x.mean(1); e = np.sqrt(uniform_filter1d(m ** 2, int(.02 * SR))); thr = np.sqrt((m ** 2).mean()) * .12; q = e < thr
runs = []; c = 0
for v in np.r_[q, False]:
    if v: c += 1
    elif c: runs.append(c / SR); c = 0
stops = [r for r in runs if r >= .4]
rep = dict(lufs=lufs, true_peak_dbtp=tp, samples=len(x), duration_s=len(x) / SR, rate=sr, channels=2, silence_pct=round(100 * float(q.mean()), 1), stops_ge_0_4s=len(stops), one_stop_every_s=round(DUR / max(1, len(stops)), 2), timeline=timeline)
json.dump(rep, open(A + '/master-report.json', 'w'), ensure_ascii=False, indent=1); print({k: v for k, v in rep.items() if k != 'timeline'})
