#!/usr/bin/env python3
"""Mix for reel-kohra-kaise-banta-hai: cloned voice + ONE continuous score (cold drone, soft low pulse, glassy plucks, soft lead only in voice gaps)
+ stereo fog-air bed that thickens with the fog in the picture + earshot-bank SFX on picture moments. Music is voice-ducked (VAD envelope, -9 dB) with a 1.2-4.5 kHz carve.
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
mL = np.zeros(N, 'float32'); mR = np.zeros(N, 'float32'); MB = (mL, mR); t = np.arange(N) / SR; BPM = 78; beat = 60 / BPM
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
CH = [[0, 3, 7, 14], [-4, 0, 3, 7], [3, 7, 10, 14], [-2, 2, 5, 9]]   # Am(add9) - F - C - G (bars of 4 beats)
tt = 0.0; k = 0
while tt < DUR - .1:
    bar = int(tt / (4 * beat)) % 4; c = CH[bar]; note = c[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]]
    put(pluck(D0 * 2 * 2 ** (note / 12), 1.4, .09), tt, 1, (-.5 if k % 2 else .5), MB)
    if k % 4 == 0: put(pluck(D0 / 2 * 2 ** (c[0] / 12), 1.8, .5), tt, 1, 0, MB)
    tt += beat; k += 1
# soft lead phrases (sine + breath noise + vibrato) only where the voice is silent for >= 0.5 s
def flute(f, d, g=.12):
    n = int(d * SR); tt = np.arange(n) / SR; vib = 1 + .006 * np.sin(2 * np.pi * 5.2 * tt) * np.minimum(1, tt / .25)
    y = np.sin(2 * np.pi * f * np.cumsum(vib) / SR) + .18 * np.sin(4 * np.pi * f * np.cumsum(vib) / SR); y += .05 * filt(rng.standard_normal(n).astype('float32'), 'band', [f * .8, f * 3])
    e = np.minimum(1, tt / .08) * np.minimum(1, (d - tt) / .25); return (y * e * g).astype('float32')
SCALE = [D0 * 2 * 2 ** (s / 12) for s in (0, 2, 4, 7, 9, 12, 14)]
gaps = []; on = False
for i in range(0, N, int(.05 * SR)):
    q = vad[i] < .05
    if q and not on: g0 = i / SR; on = True
    if not q and on: on = False; (gaps.append((g0, i / SR)) if i / SR - g0 >= .5 else None)
if on: gaps.append((g0, DUR))
for gi, (a, b) in enumerate(gaps):
    tt = a + .05; k = gi * 3
    while tt < b - .25: d = min(.42, b - tt - .05); put(flute(SCALE[(k * 2 + gi) % 7], d), tt, 1, -.25, MB); tt += d; k += 1
# ---------- fog air bed (stereo, thickens with the fog in the picture) ----------
def wf(g, frag, n=0):
    w = G[g]['words']; c = 0
    for x in w:
        if frag in x[0]:
            if c == n: return x[1]
            c += 1
    return G[g]['start']
FOG = {'g1': .35, 'g2': .5, 'g3': .55, 'g4': .6, 'g5': .3, 'g6': .5, 'g7': .15, 'g8': .15, 'g9': .15, 'g10': .15, 'g11': .5, 'g12': .8, 'g13': .5, 'g14': .6}
amt = np.zeros(N, 'float32'); order = sorted(G, key=lambda k: G[k]['start'])
for i, g in enumerate(order):
    a = 0 if i == 0 else G[g]['start'] - .2; b = DUR if i == len(order) - 1 else G[order[i + 1]]['start'] - .2; amt[int(a * SR):int(b * SR)] = FOG[g]
amt = uniform_filter1d(amt, int(.8 * SR))
for ch, seed in ((L, 1), (Rr, 2)):
    r = np.random.default_rng(seed).standard_normal(N).astype('float32'); r = filt(r, 'band', [120, 1400]) * .6 + filt(r, 'low', 160) * .5
    sw = 1 + .35 * np.sin(2 * np.pi * (.11 + .03 * seed) * np.arange(N) / SR + seed)
    ch += r * sw * amt * .10
# ---------- SFX (earshot bank, rendered into audio/sfx) ----------
fx = {os.path.splitext(f)[0]: n1(load(A + '/sfx/' + f)) for f in os.listdir(A + '/sfx') if f.endswith('.wav')}
EV = []
def ev(name, tt, g, pan=0.0, pitch=1.0):
    x = fx[name]
    if pitch != 1.0: x = resample_poly(x, 100, int(100 * pitch)).astype('float32')
    if tt > .3 and name in ('hover_tick_mid', 'pro_sub_drop_soft'): g = g * (1 - .6 * float(vad[max(0, int(tt * SR)):max(1, int((tt + .25) * SR))].max()))      # accent hits that land on speech are pulled down; cut markers (whoosh/tap/pop) stay
    put(x, tt, g, pan); EV.append((round(tt, 3), name))
S = lambda g: G[g]['start']; E_ = lambda g: G[g]['end']
ev('logo_sting_soft_bloom', 0.0, .18); ev('pro_sub_drop_soft', 0.0, .40)                       # g1 hook: frame-0 hit
ev('pro_pop_in_round', wf('g1', 'कोहरा') - .05, .28, .3)
ev('whoosh_fast_crisp', S('g2') - WOFF, .15, -.3); ev('pro_tap_soft', S('g2') - TOFF, TAP)           # g2 cut to Agra
t0 = wf('g2', 'दृश्यता'); t1 = wf('g2', 'शून्य')
for k in range(1, 6): ev('hover_tick_mid', t0 + (t1 - t0) * k / 6, .09, .4)
ev('pro_sub_drop_soft', t1, .42); ev('logo_sting_soft_bloom', t1, .16)
ev('whoosh_fast_crisp', S('g3') - WOFF, .15, .3); ev('pro_tap_soft', S('g3') - TOFF, TAP)           # g3 ladder
d0, d1 = wf('g3', 'पचास'), E_('g3')
for k in range(1, 5): ev('hover_tick_mid', d0 + (d1 - d0) * k / 5 - .02, .09, -.3)
ev('cut_hit_rumble', wf('g3', 'घना') - .05, .16)
ev('reverse_swell_short', wf('g4', 'कितना') - .55, .26); ev('pro_sub_drop_soft', wf('g4', 'कितना'), .30)   # g4 question
ev('whoosh_fast_crisp', S('g5') - WOFF, .15, -.3); ev('pro_tap_soft', S('g5') - TOFF, TAP); ev('cut_hit_rumble', wf('g5', 'गर्मी') - .05, .14)
ev('whoosh_fast_crisp', S('g6') - WOFF, .14, .3); ev('pro_tap_soft', S('g6') - TOFF, TAP); ev('pro_tap_soft', wf('g6', 'ओस'), .25); ev('pro_shimmer_m2', wf('g6', 'बूँदें'), .22)
ev('whoosh_fast_crisp', S('g7') - WOFF, .14); ev('pro_tap_soft', S('g7') - TOFF, TAP)
for k, wd in enumerate(('हेक्टेयर', 'सौ', 'सौ', 'ऊँचा')): ev('mallet_marimba', wf('g7', wd, 1 if k == 2 else 0) + .18, .12, -.3 + .2 * k, [1.0, 1.12, 1.26, 1.5][k])
ev('pro_pop_in_round', S('g8'), .22, -.3); ev('pro_tap_soft', S('g8') - TOFF, TAP)
o0, o1 = S('g8') + .1, wf('g8', 'लाख') + .2; tt = o0
while tt < o1: ev('hover_tick_mid', tt, .05, .2); tt += .22
ev('pro_sub_drop_soft', wf('g8', 'बीसवाँ'), .38); ev('pro_tap_soft', wf('g8', 'हर'), .25, .3)
ev('whoosh_fast_crisp', S('g9') - WOFF, .14, -.2); ev('pro_tap_soft', S('g9') - TOFF, TAP)
j0, j1 = S('g9') + .2, wf('g9', 'पचास') + .3; tt = j0
while tt < j1: ev('hover_tick_mid', tt, .05, -.2); tt += .2
ev('pro_sub_drop_soft', wf('g9', 'पचास') + .15, .42); ev('pro_shimmer_m2', wf('g9', 'तीन'), .20, .3); ev('fit_bell_small_bell', wf('g9', 'कम'), .22)
ev('pro_tap_soft', S('g10') - TOFF, TAP); ev('fit_bell_small_bell', wf('g10', 'बूँद', 0), .17, -.2); ev('pro_pop_in_round', wf('g10', 'बस'), .14, .3)
ev('pro_tap_soft', S('g11') - TOFF, TAP); ev('pro_pop_in_round', wf('g11', 'बारीक') - .1, .1, -.3); ev('pro_shimmer_m2', wf('g11', 'करोड़'), .2, .3)
ev('whoosh_fast_crisp', S('g12') - WOFF, .14); ev('pro_tap_soft', S('g12') - TOFF, TAP); ev('pro_shimmer_m2', wf('g12', 'बिखरती'), .18, -.3)
ev('whoosh_fast_crisp', S('g13') - WOFF, .14); ev('pro_tap_soft', S('g13') - TOFF, TAP); ev('pro_pop_in_round', wf('g13', 'भेजो'), .14)
ev('whoosh_fast_crisp', S('g10') - WOFF, .14, .2); ev('whoosh_fast_crisp', S('g11') - WOFF, .14, -.2); ev('pro_pop_in_round', 43.80, .18); ev('logo_sting_soft_bloom', S('g14') - .1, .26); ev('pro_tap_soft', S('g14') - TOFF, TAP)
# ---------- duck + carve music under the voice ----------
duck = 1 - float(os.environ.get('DUCK', '.84')) * vad   # ~ -13 dB
for m in (mL, mR):
    band = filt(m, 'band', [1200, 4500]); m -= band * .55 * vad
    lowb = filt(m, 'low', 120); m[:] = (m - lowb) * duck + lowb * (1 - float(os.environ.get('LOWD', '.84')) * vad)      # sub/bass underlay ducks less (it barely overlaps the words)
    m *= 1 + float(os.environ.get('GAPB', '2.0')) * (1 - np.clip(uniform_filter1d(vad, int(.35 * SR)) * 1.5, 0, 1))      # the bed opens up in the silent gaps only
rain_duck = 1 - .92 * vad; L *= rain_duck; Rr *= rain_duck     # rain + SFX bus ducks a little too
dl = int(.013 * SR); mR[:] = np.r_[np.zeros(dl, 'float32'), mR[:-dl]] * .9 + mR * .1
VG = float(os.environ.get('VG', '1.35'))
MUS = float(os.environ.get('MUS', '.25')); L *= float(os.environ.get('AMB', '.35')); Rr *= float(os.environ.get('AMB', '.35'))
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
worst = sorted(zip(vals, WT))[:6]; print('worst windows', [(round(a, 1), round(b, 2)) for a, b in worst])
rep = dict(lufs=float(j2['input_i']), true_peak=float(j2['input_tp']), voice_over_rest_db=dict(median=round(float(np.median(vals)), 1), p10=round(float(np.percentile(vals, 10)), 1), min=round(float(np.min(vals)), 1), n=len(vals)), sfx_events=len(EV), music='one continuous synth score (drone + pulse + gap-only flute), fog-air bed synthesized (no Openverse audio used)', auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); json.dump(EV, open(A + '/events.json', 'w')); print(json.dumps(rep, ensure_ascii=False))
if len(sys.argv) > 2:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', sys.argv[1], '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', sys.argv[2]], check=True); print('muxed', sys.argv[2])
