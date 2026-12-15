#!/usr/bin/env python3
"""Install the chosen take for a breath group and add ONE natural pause inside it (no re-synthesis, no tempo change, no words changed).
The pause goes into a genuine quiet gap after word j (cut at the middle of the longest quiet run, band-limited room tone matched to the take's floor, 12 ms equal-power fades).
usage: add_pause.py <group> <alt-take-number|-> <word index j> <seconds>"""
import sys, json, numpy as np, soundfile as sf, shutil
from scipy.signal import butter, sosfilt
SR = 24000; A = 'audio'; gid, alt, j, add = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
qc = json.load(open(A + '/qc3.json'))
if alt != '-':
    shutil.copy(f'{A}/takes_alt/{gid}_{alt}.wav', f'{A}/takes/{gid}.wav'); W = json.load(open(f'{A}/takes_alt/{gid}_{alt}.json'))
else: W = qc[gid]['words']
W = [[w[0], w[1], w[2]] for w in W]
a, _ = sf.read(f'{A}/takes/{gid}.wav'); a = a.astype('float32')
if len(a.shape) > 1: a = a[:, 0]
fr = int(.01 * SR); env = np.sqrt(np.convolve(a ** 2, np.ones(fr) / fr, 'same')); floor = max(float(np.percentile(env[env > 0], 5)), 8e-5)
w0, w1 = W[j], W[j + 1]; lo = int(max(0, w0[2] - .05) * SR); hi = int(min(len(a), w1[1] + .05) * SR); hi = max(hi, lo + int(.06 * SR))
fr2 = int(.005 * SR); e5 = np.sqrt(np.convolve(a ** 2, np.ones(fr2) / fr2, 'same')); thr = max(10 * floor, 8e-4); quiet = e5[lo:hi] < thr; best = None; i = 0
while i < len(quiet):
    if quiet[i]:
        k = i
        while k < len(quiet) and quiet[k]: k += 1
        if (k - i) >= int(.03 * SR) and (best is None or (k - i) > best[1] - best[0]): best = (i, k)
        i = k
    else: i += 1
if best is None: m = int(np.argmin(e5[lo:hi])); best = (max(0, m - int(.005 * SR)), m + int(.005 * SR))
cut = lo + (best[0] + best[1]) // 2; runlvl = float(np.sqrt((a[lo + best[0]: lo + best[1]] ** 2).mean()))
n = int(add * SR); f = int(.012 * SR); rng = np.random.default_rng(7); x = rng.standard_normal(n).astype('float32'); sos = butter(2, [100 / (SR / 2), 1800 / (SR / 2)], btype='band', output='sos'); x = sosfilt(sos, x).astype('float32')
N = x / (np.sqrt((x ** 2).mean()) + 1e-9) * min(runlvl, floor * 1.5) * .8; N[:f] *= np.sin(np.linspace(0, np.pi / 2, f)) ** 2; N[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2
A1 = a[:cut].copy(); B1 = a[cut:].copy(); A1[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)); B1[:f] *= np.sin(np.linspace(0, np.pi / 2, f))
out = np.concatenate([A1, N, B1]); ct = cut / SR
NW = [[w[0], round(w[1] + (add if w[1] >= ct - 1e-6 else 0), 3), round(w[2] + (add if w[1] >= ct - 1e-6 else 0), 3)] for w in W]
sf.write(f'{A}/takes/{gid}.wav', out, SR)
q = qc[gid]; q['words'] = NW; q['dur'] = round(len(out) / SR, 2)
if alt != '-': q['sim'] = q.get('sim')
json.dump(qc, open(A + '/qc3.json', 'w'), ensure_ascii=False, indent=1)
print(gid, 'pause +%.2fs after word %d (%s) at %.2fs; words %d span %.2fs rate %.2f' % (add, j, W[j][0], ct, len(NW), NW[-1][2] - NW[0][1], len(NW) / (NW[-1][2] - NW[0][1])))
