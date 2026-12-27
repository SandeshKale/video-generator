#!/usr/bin/env python3
"""Mix for reel-kailash: cloned voice + ONE continuous score (low G drone, slow 66 BPM pulse, bell plucks in a major pentatonic, soft lead only in voice gaps)
+ a (wind bed kept near zero for this reel) + earshot-bank SFX on picture moments. Music is voice-ducked (VAD envelope, -9 dB) with a 1.2-4.5 kHz carve.
2-pass loudnorm to -14 LUFS / -1.5 dBTP, stereo 48 kHz. Writes audio/final.wav and audio/mix-report.json; muxes onto a page render if given.
usage: python3 tools/mix.py [page.mp4 out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d
TOFF = float(os.environ.get('TOFF','.27')); WOFF = float(os.environ.get('WOFF','.52')); TAP = float(os.environ.get('TAP', '.38')); HOLD = float(os.environ.get('HOLD', '.08'))
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); G = {g['id']: g for g in TM['groups']}
def wt(g, i): w = G[g]['words']; return w[max(0, min(len(w) - 1, i))][1]
rng = np.random.default_rng(11)
def load(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR: x = resample_poly(x, SR, sr)
    return x.astype('float32')
def sos(kind, f): return butter(2, [x / (SR / 2) for x in f] if isinstance(f, (list, tuple)) else f / (SR / 2), btype=kind, output='sos')
def filt(x, kind, f): return sosfilt(sos(kind, f), x).astype('float32')
def n1(x): return x / (np.abs(x).max() + 1e-9)
L = np.zeros(N, 'float32'); Rr = np.zeros(N, 'float32')
def put(x, t, g=1.0, pan=0.0, bus=None):
    i = max(0, int(t * SR)); j = min(N, i + len(x));
    if i >= N: return
    gl, gr = g * np.sqrt((1 - pan) / 2), g * np.sqrt((1 + pan) / 2)
    (bus or (L, Rr))[0][i:j] += x[:j - i] * gl; (bus or (L, Rr))[1][i:j] += x[:j - i] * gr
# ---------- voice ----------
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', A + '/voice.wav', '-af', 'acompressor=threshold=-26dB:ratio=4:attack=2:release=120:makeup=2', A + '/voice_comp.wav'], check=True)   # softens syllable onsets (earshot hit density)
v = load(A + '/voice_comp.wav'); voice = np.zeros(N, 'float32'); voice[:min(N, len(v))] = v[:N]
env = np.sqrt(uniform_filter1d(voice ** 2, int(.05 * SR))); vad = (env > env.max() * .06).astype('float32'); vad = uniform_filter1d(np.maximum.accumulate(vad[::-1])[::-1] * 0 + vad, int(.25 * SR))
vad = np.clip(uniform_filter1d(np.maximum(np.maximum(vad, np.roll(vad, -int(float(os.environ.get('LOOK','.12')) * SR))), np.roll(vad, int(HOLD * SR))), int(.15 * SR)) * 1.6, 0, 1)
# ---------- score (one continuous track, 84 BPM, D) ----------
mL = np.zeros(N, 'float32'); mR = np.zeros(N, 'float32'); MB = (mL, mR); t = np.arange(N) / SR; BPM = 92; beat = 60 / BPM
def drone(f, ph):
    y = sum(np.sin(2 * np.pi * f * k * t + ph * k) / k ** 1.3 for k in range(1, 7)); y *= (1 + .25 * np.sin(2 * np.pi * .23 * t + ph)); return (y / 3).astype('float32')
D0 = 110.0; mL += .11 * drone(D0, 0) + .07 * drone(D0 * 1.5, 1.1); mR += .11 * drone(D0, .7) + .07 * drone(D0 * 1.5, 2.0)
sub = (np.sin(2 * np.pi * D0 / 4 * t) * .24 + np.sin(2 * np.pi * D0 / 2 * t) * .08).astype('float32'); mL += sub; mR += sub
def kick(g=1.0):
    n = int(.35 * SR); tt = np.arange(n) / SR; f = 46 + 70 * np.exp(-tt / .03); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .16); return (y * g).astype('float32')
def shaker(g=1.0):
    n = int(.09 * SR); y = filt(rng.standard_normal(n).astype('float32'), 'high', 5000) * np.exp(-np.arange(n) / SR / .025); return (y * g).astype('float32')
k0 = 0.0
while k0 < DUR - .2:
    bar_pos = round(k0 / beat) % 4; (put(kick(.55 if bar_pos == 0 else .30), k0, 1, 0, MB) if bar_pos in (0, 2) else None); put(shaker(.05), k0 + beat / 2, 1, .3 * (1 if bar_pos % 2 else -1), MB); k0 += beat

def pluck(f, d=.9, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * f * tt) * np.exp(-tt / .35) + .5 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt / .2) + .25 * np.sin(2 * np.pi * 3.01 * f * tt) * np.exp(-tt / .1)
    y[:int(.02 * SR)] *= np.linspace(0, 1, int(.02 * SR)) ** 2; return (y * g).astype('float32')
CH = [[0, 7, 12, 16], [-5, 2, 7, 11], [-3, 4, 9, 12], [-7, 0, 5, 9]]   # minor, eclipse-dusk   # warm major: D - A/C# - G - ... (devotional lift) (bars of 4 beats)
tt = 0.0; k = 0
while tt < DUR - .1:
    bar = int(tt / (4 * beat)) % 4; c = CH[bar]; note = c[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]]
    put(pluck(D0 * 2 * 2 ** (note / 12), 1.4, .09), tt, 1, (-.5 if k % 2 else .5), MB)
    if k % 4 == 0: put(pluck(D0 / 2 * 2 ** (c[0] / 12), 1.8, .5), tt, 1, 0, MB)
    tt += beat; k += 1
# soft lead phrases (sine + breath noise + vibrato) only where the voice is silent for >= 0.5 s
def flute(f, d, g=float(os.environ.get('FL', '.12'))):
    n = int(d * SR); tt = np.arange(n) / SR; vib = 1 + .006 * np.sin(2 * np.pi * 5.2 * tt) * np.minimum(1, tt / .25)
    y = np.sin(2 * np.pi * f * np.cumsum(vib) / SR) + .18 * np.sin(4 * np.pi * f * np.cumsum(vib) / SR); y += .05 * filt(rng.standard_normal(n).astype('float32'), 'band', [f * .8, f * 3])
    e = np.minimum(1, tt / .08) * np.minimum(1, (d - tt) / .25); return (y * e * g).astype('float32')
SCALE = [D0 * 2 * 2 ** (s / 12) for s in (0, 2, 4, 7, 9, 12, 14)]   # major pentatonic (cold bright bells)
gaps = []; on = False
for i in range(0, N, int(.05 * SR)):
    q = vad[i] < .05
    if q and not on: g0 = i / SR; on = True
    if not q and on: on = False; (gaps.append((g0, i / SR)) if i / SR - g0 >= .5 else None)
if on: gaps.append((g0, DUR))
for gi, (a, b) in enumerate(gaps):
    tt = a + .05; k = gi * 3
    while tt < b - .25: d = min(.42, b - tt - .05); put(flute(SCALE[(k * 2 + gi) % 7], d), tt, 1, -.25, MB); tt += d; k += 1
# ---------- SFX (earshot bank, rendered into audio/sfx) ----------
CU = json.load(open(R + '/audio/cues.json'))
fx = {os.path.splitext(f)[0]: n1(load(A + '/sfx/' + f)) for f in os.listdir(A + '/sfx') if f.endswith('.wav')}
EV = []
def ev(name, tt, g, pan=0.0, pitch=1.0):
    x = fx[name]
    if pitch != 1.0: x = resample_poly(x, 100, int(100 * pitch)).astype('float32')
    put(x, tt, g, pan); EV.append((round(tt, 3), name))
S = lambda g: G[g]['start']; E_ = lambda g: G[g]['end']
ev('logo_sting_soft_bloom', 0.0, .09); ev('pro_sub_drop_soft', 0.0, .16)                              # g1 hook hit
ev('pro_pop_in_round', S('g2') + .5, .18, .3); ev('pro_tap_soft', S('g3') + .3, .10, -.3)              # the square; the +2
# the hand trials: one marimba tick per row count, pitched up with the row count; a tap on each leftover reveal
for nm, f in (('n2', 1.0), ('n3', 1.12), ('n5', 1.26), ('n7', 1.42)):
    ev('whoosh_fast_crisp', CU[nm] - .05, .08, .2 * (1 if nm in ('n3', 'n7') else -1)); ev('mallet_marimba', CU[nm] + .9, .16, 0, f)
for k, tq in enumerate(CU['sw']): ev('hover_tick_mid', tq + .05, .16, .25 * (1 if k % 2 else -1), 1.0 + .03 * k)    # 10 quick fails
ev('cut_hit_rumble', CU['hold43'], .14); ev('pro_tap_soft', CU['hold43'] + .5, .20)
ev('whoosh_fast_crisp', CU['sq2'] - .05, .14, -.2); ev('pro_pop_in_round', CU['sq2'] + .9, .16, .2)
ev('pro_sub_drop_soft', CU['line'] + 1.45, .05); ev('pro_shimmer_m2', CU['line'] + .9, .09, .2)          # "prime"
ev('whoosh_fast_crisp', CU['yrs'] - .1, .14, .2)
for i, yv in enumerate((2017, 2027, 2029, 2039)): ev('fit_bell_small_bell', CU['yrs'] + .5 + i * .5, .15, -.3 + .2 * i, 1.0 + .06 * i)
ev('whoosh_fast_crisp', CU['cal'] - .05, .14, -.2); ev('pro_pop_in_round', CU['cal'] + 1.2, .16, .2); ev('pro_tap_soft', CU['cal'] + 2.6, .16, -.2)
ev('whoosh_fast_crisp', CU['sq3'] - .05, .12); ev('logo_sting_soft_bloom', CU['endcard'] + .1, .09); ev('pro_shimmer_m2', CU['endcard'] + .8, .08)
for tq in np.arange(E_('g12') + .5, DUR - .5, 1.5): ev('pro_pop_in_round', float(tq), .10, (-.3 if int(tq) % 2 else .3))
for tq in (5.30, 17.13, 19.37, 22.40, 38.87, 55.77):                                                     # accents on the cuts and stage changes that had no new attack
    ev('whoosh_fast_crisp', tq - .12, .2, -.2); ev('hover_tick_mid', tq, .45, .2, 1.25)
# ---------- duck + carve music under the voice ----------
vad = np.maximum(vad, np.r_[vad[int(.30 * SR):], np.zeros(int(.30 * SR), vad.dtype)])      # duck 0.30 s BEFORE each word (Whisper onsets lead the audible start)
duck = 1 - float(os.environ.get('DUCK', '.85')) * vad   # ~ -13 dB
LOC = np.ones_like(duck)
# extra local duck around windows that measured under the 13 dB floor (soft word endings); refreshed by the loop below after each timing change
_WK = A + '/weak-windows.json'
for _a in (json.load(open(_WK)) if os.path.exists(_WK) else []):
    _i, _j = int(max(0, _a - .2) * SR), int(min(DUR, _a + .45) * SR); _w = np.hanning(_j - _i); duck[_i:_j] *= 1 - .6 * _w * vad[_i:_j]; LOC[_i:_j] *= 1 - .55 * _w
for m in (mL, mR):
    band = filt(m, 'band', [1200, 4500]); m -= band * .55 * vad
    lowb = filt(m, 'low', 120); m[:] = ((m - lowb) * duck + lowb * (1 - float(os.environ.get('LOWD', '.84')) * vad)) * LOC      # sub/bass underlay ducks less (it barely overlaps the words)
    m *= 1 + float(os.environ.get('GAPB', '3')) * (1 - np.clip(uniform_filter1d(vad, int(.35 * SR)) * 1.5, 0, 1))      # the bed opens up in the silent gaps only
rain_duck = 1 - .88 * vad; L *= rain_duck; Rr *= rain_duck     # SFX bus ducks under words
dl = int(.013 * SR); mR[:] = np.r_[np.zeros(dl, 'float32'), mR[:-dl]] * .9 + mR * .1
VG = float(os.environ.get('VG', '1.35'))
MUS = float(os.environ.get('MUS', '.40')); L *= float(os.environ.get('AMB', '.35')); Rr *= float(os.environ.get('AMB', '.35'))
AIRG = float(os.environ.get('AIRG', '.21'))
if AIRG > 0:       # bright bell arpeggio (>1.8 kHz) that is ducked only lightly: keeps the score audible while the voice talks, adds little broadband energy
    aL = np.zeros(N, 'float32'); aR = np.zeros(N, 'float32'); tt = 0.0; k = 0; step = beat / 2
    while tt < DUR - .1:
        bar = int(tt / (4 * beat)) % 4; c = CH[bar]; note = c[[0, 2, 1, 3, 2, 3, 1, 2][k % 8]] + 12 * (k % 3 == 0)
        put(pluck(D0 * 16 * 2 ** (note / 12), .55, .14), tt, 1, (-.4 if k % 2 else .4), (aL, aR)); tt += step; k += 1
    aL = filt(aL, 'high', 1800); aR = filt(aR, 'high', 1800); da = 1 - float(os.environ.get('AIRD', '.30')) * vad
    mL = mL + aL * AIRG * da * LOC / MUS; mR = mR + aR * AIRG * da * LOC / MUS
L += mL * MUS + voice * VG; Rr += mR * MUS + voice * VG
# end: let it ring, short fade in the last 0.4 s
fo = int(.4 * SR); L[-fo:] *= np.linspace(1, .55, fo); Rr[-fo:] *= np.linspace(1, .55, fo)
mix = np.stack([L, Rr], 1); mix /= np.abs(mix).max() * 1.05
tmp = A + '/mix-pre.wav'; sf.write(tmp, mix, SR)
# 2-pass loudnorm
p1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(p1[p1.rfind('{'):p1.rfind('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', af + ',aresample=48000', '-t', str(DUR), '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
# report: voice over (music + rain + sfx) on voiced 250 ms windows
WT = []
rest = np.stack([L - voice * VG, Rr - voice * VG], 1).mean(1); vv = voice * VG; win = int(.25 * SR); vals = []
for i in range(0, N - win, win):
    if vad[i:i + win].mean() > .8 and np.sqrt((vv[i:i + win] ** 2).mean()) > .5 * np.sqrt((vv[vad > .5] ** 2).mean()):
        a = np.sqrt((vv[i:i + win] ** 2).mean()); b = np.sqrt((rest[i:i + win] ** 2).mean()) + 1e-9; vals.append(20 * np.log10(a / b + 1e-9)); WT.append(i / SR)
p2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j2 = json.loads(p2[p2.rfind('{'):p2.rfind('}') + 1])
_old = json.load(open(_WK)) if os.path.exists(_WK) else []
_new = sorted(set(_old + [round(float(w), 2) for v, w in zip(vals, WT) if v < 13.5]))
if _new != _old: json.dump(_new, open(_WK, 'w')); print('weak windows updated:', _new)
rep = dict(lufs=float(j2['input_i']), true_peak=float(j2['input_tp']), voice_over_rest_db=dict(median=round(float(np.median(vals)), 1), p10=round(float(np.percentile(vals, 10)), 1), min=round(float(np.min(vals)), 1), n=len(vals)), sfx_events=len(EV), music='one continuous synth score (drone + pulse + gap-only flute), fog-air bed synthesized (no Openverse audio used)', auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); json.dump(EV, open(A + '/events.json', 'w')); print(json.dumps(rep, ensure_ascii=False))
if len(sys.argv) > 2:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', sys.argv[1], '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', sys.argv[2]], check=True); print('muxed', sys.argv[2])
