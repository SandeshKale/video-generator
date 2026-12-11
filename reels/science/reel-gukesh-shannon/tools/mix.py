#!/usr/bin/env python3
"""Mix for reel-gukesh-shannon: cloned voice + ONE continuous score (cold clock-tick electro: tick pulse, ice arp that densifies with the numbers, sub pad, kick from the zero wall on)
+ earshot-bank SFX on picture moments. Music is voice-ducked (VAD envelope, -9 dB) with a 1.2-4.5 kHz carve.
2-pass loudnorm to -14 LUFS / -1.5 dBTP, stereo 48 kHz. Writes audio/final.wav and audio/mix-report.json; muxes onto a page render if given.
usage: python3 tools/mix.py [page.mp4 out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d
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
env = np.sqrt(np.maximum(uniform_filter1d(voice ** 2, int(.05 * SR)), 0)); vad = (env > env.max() * .06).astype('float32'); vad = uniform_filter1d(np.maximum.accumulate(vad[::-1])[::-1] * 0 + vad, int(.25 * SR))
vad = np.clip(uniform_filter1d(np.maximum(vad, np.roll(vad, -int(.12 * SR))), int(.15 * SR)) * 1.6, 0, 1)
# ---------- score (one continuous track, 100 BPM, A minor; density follows the story) ----------
mL = np.zeros(N, 'float32'); mR = np.zeros(N, 'float32'); MB = (mL, mR); t = np.arange(N) / SR; BPM = 100; beat = 60 / BPM
GS_ = {g: G[g]['start'] for g in G}
def lvl(pairs):   # piecewise-constant-with-smooth-ramps level curve from [(time, value), ...]
    xs = [p[0] for p in pairs]; ys = [p[1] for p in pairs]; return uniform_filter1d(np.interp(t, xs, ys).astype('float32'), int(.4 * SR))
A0 = 110.0
pad_lv = lvl([(0, .5), (GS_['g3'], .8), (GS_['g5'], 1.0), (GS_['g7'], .6), (GS_['g8'], .9), (GS_['g9'], 1.0), (DUR, 1.0)])
def pad(f, ph):
    y = sum(np.sin(2 * np.pi * f * k * t + ph * k) / k ** 1.6 for k in range(1, 6)); y *= (1 + .2 * np.sin(2 * np.pi * .19 * t + ph)); return (y / 2.5).astype('float32')
mL += .10 * pad(A0, 0) * pad_lv + .06 * pad(A0 * 1.5, 1.1) * pad_lv; mR += .10 * pad(A0, .7) * pad_lv + .06 * pad(A0 * 1.5, 2.0) * pad_lv
sub = (np.sin(2 * np.pi * A0 / 2 * t) * .26 + np.sin(2 * np.pi * A0 * t) * .06).astype('float32') * pad_lv; mL += sub; mR += sub
def kick(g=1.0):
    n = int(.32 * SR); tt = np.arange(n) / SR; f = 48 + 80 * np.exp(-tt / .028); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .14); return (y * g).astype('float32')
def tick(g=1.0, hi=False):
    n = int(.05 * SR); tt = np.arange(n) / SR; x = filt(rng.standard_normal(n).astype('float32'), 'band', [2800 if not hi else 4200, 7800]) * np.exp(-tt / .008); return (n1(x) * g).astype('float32')
def hat(g=1.0):
    n = int(.06 * SR); y = filt(rng.standard_normal(n).astype('float32'), 'high', 6500) * np.exp(-np.arange(n) / SR / .018); return (y * g).astype('float32')
kick_on = lvl([(0, 0), (GS_['g5'] - .5, 0), (GS_['g5'], 1), (GS_['g7'] - .3, 1), (GS_['g7'], 0), (GS_['g8'] + 2.5, 0), (GS_['g8'] + 3.0, .6), (GS_['g9'], 1), (DUR, 1)])
k0 = 0.0; ki = 0
while k0 < DUR - .2:
    bp = ki % 4; acc = (1.0 if bp == 0 else .6)
    put(tick(.30 * acc, bp == 0), k0, 1, .15 if ki % 2 else -.15, MB)
    if kick_on[min(N - 1, int(k0 * SR))] > .5 and bp in (0, 2): put(kick(.5 if bp == 0 else .32), k0, 1, 0, MB)
    if kick_on[min(N - 1, int(k0 * SR))] > .5: put(hat(.06), k0 + beat / 2, 1, .3 if ki % 2 else -.3, MB)
    k0 += beat; ki += 1
def pluck(f, d=.5, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * f * tt) * np.exp(-tt / .22) + .4 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt / .12) + .2 * np.sin(2 * np.pi * 3.01 * f * tt) * np.exp(-tt / .06)
    y[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return (y * g).astype('float32')
CH = [[0, 3, 7, 12], [-4, 0, 3, 8], [-9, -2, 3, 7], [-5, 2, 7, 10]]   # Am - F - C/E... - G voicings (semitones from A)
arp_dens = lvl([(0, .0), (GS_['g2'], .5), (GS_['g3'], 1.0), (GS_['g5'], 2.0), (GS_['g7'], 1.0), (GS_['g8'], 1.0), (GS_['g9'], 2.0), (DUR, 2.0)])
tt = 0.0; k = 0; step = beat / 2
while tt < DUR - .1:
    d = arp_dens[min(N - 1, int(tt * SR))]
    if (d >= 1.5) or (d >= .7 and k % 2 == 0) or (d >= .3 and k % 4 == 0):
        bar = int(tt / (4 * beat)) % 4; c = CH[bar]; note = c[[0, 1, 2, 3, 2, 1, 3, 2][k % 8]]
        put(pluck(A0 * 4 * 2 ** (note / 12), .45, .075), tt, 1, (-.4 if k % 2 else .4), MB)
    tt += step; k += 1
# warm bell phrases in the voice gaps only (airy, reflective: the rice scale + the CTA)
def bell(f, d=1.2, g=.10):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * f * tt) * np.exp(-tt / .55) + .35 * np.sin(2 * np.pi * 2.76 * f * tt) * np.exp(-tt / .25) + .2 * np.sin(2 * np.pi * 5.4 * f * tt) * np.exp(-tt / .12)
    y[:int(.003 * SR)] *= np.linspace(0, 1, int(.003 * SR)); return (y * g).astype('float32')
SC_ = [A0 * 4 * 2 ** (s / 12) for s in (0, 3, 7, 10, 12, 15)]
gaps = []; on = False
for i in range(0, N, int(.05 * SR)):
    q = vad[i] < .05
    if q and not on: g0 = i / SR; on = True
    if not q and on: on = False; (gaps.append((g0, i / SR)) if i / SR - g0 >= .3 else None)
if on: gaps.append((g0, DUR))
for gi, (a, b) in enumerate(gaps): put(bell(SC_[gi % 6], min(1.2, b - a + .3)), a + .03, 1, -.3 if gi % 2 else .3, MB)
# ---------- SFX (earshot bank, rendered into audio/sfx) ----------
fx = {os.path.splitext(f)[0]: n1(load(A + '/sfx/' + f)) for f in os.listdir(A + '/sfx') if f.endswith('.wav')}
EV = []
def ev(name, tt, g, pan=0.0, pitch=1.0):
    x = fx[name]
    if pitch != 1.0: x = resample_poly(x, 100, int(100 * pitch)).astype('float32')
    put(x, tt, g, pan); EV.append((round(tt, 3), name))
AMBG = float(os.environ.get('AMB', '.35')); K = lambda g: g * AMBG / .35
ev('logo_sting_soft_bloom', 0.0, K(.16)); ev('pro_sub_drop_soft', 0.0, K(.40))
tc = .35
while tc < 3.4: ev('hover_tick_mid', tc, K(.07), .3 if int(tc * 10) % 2 else -.3); tc += .42          # exponent counters in the hook
ev('pro_pop_in_round', wt('g1', 11) - .05, K(.28), .2)
ev('whoosh_fast_crisp', G['g2']['start'] - .45, K(.18), -.3); ev('pro_pop_in_round', G['g2']['start'] + .3, K(.26), .2)
ev('pro_pop_in_round', wt('g2', 2) - .05, K(.26), -.2); ev('pro_pop_in_round', wt('g2', 4) - .05, K(.26), .2)
ev('reverse_swell_short', wt('g2', 9) - .6, K(.24)); ev('pro_sub_drop_soft', wt('g2', 11) - .05, K(.34)); ev('pro_shimmer_m2', wt('g2', 11), K(.18))
ev('whoosh_fast_crisp', G['g3']['start'] - .45, K(.16), .3); ev('pro_pop_in_round', wt('g3', 4) - .1, K(.24), -.2)
a, b = wt('g3', 11), G['g3']['end']
for k_ in range(1, 8): ev('hover_tick_mid', a + (b - a) * k_ / 8, K(.08), .4 if k_ % 2 else -.4)
ev('fit_bell_small_bell', wt('g3', 15), K(.20))
ev('whoosh_fast_crisp', G['g4']['start'] - .45, K(.16), -.3)
a, b = wt('g4', 3), wt('g4', 6)
for k_ in range(0, 7): ev('hover_tick_mid', a + (b - a) * k_ / 6, K(.06), -.3 + .1 * k_)
ev('pro_pop_in_round', wt('g4', 7), K(.24), .2); ev('pro_pop_in_round', wt('g4', 10) - .1, K(.22), -.2)
a, b = wt('g4', 14), wt('g4', 16)
for k_ in range(0, 6): ev('hover_tick_mid', a + (b - a) * k_ / 5, K(.06), .3)
ev('whoosh_fast_crisp', G['g5']['start'] - .45, K(.18), .3); ev('pro_tap_soft', wt('g5', 7), K(.34))
a, b = wt('g5', 10), wt('g5', 13) + .3
for k_ in range(0, 14): ev('hover_tick_mid', a + (b - a) * k_ / 13, K(.05 + .004 * k_), -.4 + .06 * k_)
ev('pro_sub_drop_soft', wt('g5', 13) + .3, K(.44)); ev('cut_hit_rumble', wt('g5', 13) + .3, K(.2)); ev('pro_pop_in_round', wt('g5', 14), K(.24))
ev('whoosh_fast_crisp', G['g6']['start'] - .45, K(.16), -.3); ev('pro_pop_in_round', wt('g6', 3), K(.24), -.2)
ev('pro_shimmer_m2', wt('g6', 8) - .05, K(.30)); ev('fit_bell_small_bell', wt('g6', 8) + .4, K(.20), .2)
ev('pro_sub_drop_soft', wt('g6', 14), K(.36)); ev('pro_pop_in_round', wt('g6', 10), K(.22), .2)
ev('whoosh_fast_crisp', G['g7']['start'] - .45, K(.16), .3)
for k_, wi in enumerate((1, 3, 6, 9)): ev('mallet_marimba', wt('g7', wi) - .03, K(.24), -.3 + .2 * k_, [1.0, 1.12, 1.26, 1.5][k_])
ev('pro_pop_in_round', wt('g7', 12) - .05, K(.24)); ev('pro_sub_drop_soft', wt('g7', 15), K(.40)); ev('pro_shimmer_m2', wt('g7', 16), K(.22))
ev('whoosh_fast_crisp', G['g8']['start'] - .45, K(.16), -.2); ev('pro_pop_in_round', G['g8']['start'], K(.22), -.3); ev('pro_tap_soft', wt('g8', 4), K(.24), .3)
ev('pro_pop_in_round', wt('g8', 7) - .05, K(.24)); ev('pro_sub_drop_soft', wt('g8', 17) + .15, K(.28)); ev('logo_sting_soft_bloom', wt('g8', 17) + .15, K(.10))
ev('whoosh_fast_crisp', wt('g8', 19) - .5, K(.16)); ev('pro_pop_in_round', wt('g8', 19), K(.22))
ev('whoosh_fast_crisp', G['g9']['start'] - .45, K(.16), -.2); ev('pro_pop_in_round', G['g9']['start'] + .1, K(.2)); ev('pro_pop_in_round', wt('g9', 6) - .5, K(.22), .2); ev('pro_tap_soft', wt('g9', 9), K(.24))
tE = wt('g9', 18) - .25; ev('whoosh_fast_crisp', tE - .3, K(.2)); ev('logo_sting_soft_bloom', tE, K(.30)); ev('fit_bell_small_bell', tE + .5, K(.20), .2)
tp = tE + 1.5
while tp < DUR - .3: ev('pro_tap_soft', tp, K(.18), 0.0); tp += 1.5
ev('fit_bell_small_bell', 58.6, K(.34), -.1); ev('logo_sting_soft_bloom', 58.6, K(.22)); ev('pro_sub_drop_soft', 58.6, K(.30))
# ---------- duck + carve music under the voice ----------
duck = 1 - .65 * vad   # ~ -9 dB
for m in (mL, mR):
    band = filt(m, 'band', [1200, 4500]); m -= band * .55 * vad; m *= duck
rain_duck = 1 - .6 * vad; L *= rain_duck; Rr *= rain_duck     # SFX bus ducks a little too
dl = int(.013 * SR); mR[:] = np.r_[np.zeros(dl, 'float32'), mR[:-dl]] * .9 + mR * .1
VG = float(os.environ.get('VG', '1.35'))
MUS = float(os.environ.get('MUS', '.25')); L *= float(os.environ.get('AMB', '.35')); Rr *= float(os.environ.get('AMB', '.35'))
# sub weight under the reveals (thin sub band in the last review): a short 49 Hz swell on the question, the tonnage, the tower count, the payoff
def subhit(g=1.0, d=1.2):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * 49 * tt) * np.minimum(1, tt / .03) * np.exp(-tt / .45); return (y * g).astype('float32')
for tt0 in (wt('g5', 13) + .3, wt('g8', 17)):
    x = subhit(.22); put(x, tt0, 1, 0, MB)
# voice protect: music + rain + SFX held >= 16 dB under the voice on every 100 ms of speech (house rule: min >= 13 dB on the report)
mL *= MUS; mR *= MUS
# rain + SFX bus held 16 dB under the voice; the music bed (already ducked and carved) only 11 dB, so it keeps reading as music
from scipy.ndimage import minimum_filter1d
vv0 = voice * VG; w = int(.1 * SR); ve = np.sqrt(np.maximum(uniform_filter1d(vv0 ** 2, w), 0))
def protect(sig, db):
    re = np.sqrt(np.maximum(uniform_filter1d(sig ** 2, w), 0)) + 1e-9
    g = np.where(vad > .3, np.clip(ve / (re * 10 ** (db / 20)), 0, 1), 1.0).astype('float32')
    return uniform_filter1d(minimum_filter1d(g, int(.12 * SR)), int(.06 * SR))
ga = protect((L + Rr) / 2, 16)
L *= ga; Rr *= ga
def protect_on(meas, db):   # gain from a measurement signal (music above 150 Hz, so the steady sub drone doesn't trigger it)
    re = np.sqrt(np.maximum(uniform_filter1d(meas ** 2, w), 0)) + 1e-9
    g = np.where(vad > .3, np.clip(ve / (re * 10 ** (db / 20)), 0, 1), 1.0).astype('float32')
    return uniform_filter1d(minimum_filter1d(g, int(.12 * SR)), int(.06 * SR))
lowL, lowR = filt(mL, 'low', 180), filt(mR, 'low', 180)   # kick + bass + sub: protect only this band; the mid/high band carries the music
gm = protect_on((lowL + lowR) / 2, 14); mL += lowL * (gm - 1); mR += lowR * (gm - 1)
# fader-ride automation: only the 250 ms speech windows still under 14 dB get the music's upper band turned down there (keeps the bed reading as music)
hiL, hiR = mL - lowL * gm, mR - lowR * gm; vv1 = voice * VG; win1 = int(.25 * SR); ride = np.ones(N, 'float32'); vref = np.sqrt((vv1[vad > .5] ** 2).mean())
for i0 in range(0, N - win1, win1 // 2):
    sl = slice(i0, i0 + win1)
    if vad[sl].mean() > .8 and np.sqrt((vv1[sl] ** 2).mean()) > .5 * vref:
        rst = ((L[sl] + Rr[sl] + mL[sl] + mR[sl]) / 2); a1 = np.sqrt((vv1[sl] ** 2).mean()); b1 = np.sqrt((rst ** 2).mean()) + 1e-9; r = 20 * np.log10(a1 / b1)
        if r < 14.5:
            hb = np.sqrt((((hiL[sl] + hiR[sl]) / 2) ** 2).mean()) + 1e-9; need = b1 / (10 ** ((14.5 - r) / 20))   # target rest level
            g1 = max(0.15, 1 - (b1 - need) / hb); ride[sl] = np.minimum(ride[sl], g1)
ride = uniform_filter1d(minimum_filter1d(ride, int(.1 * SR)), int(.08 * SR)); mL += hiL * (ride - 1); mR += hiR * (ride - 1)
# image cuts (painting/photo scene changes): a soft tap + low mallet on the cut itself, added after the protect so the duck can't swallow it
for gid in ('g3', 'g4', 'g5', 'g6', 'g7', 'g8', 'g9'): ev('pro_tap_soft', G[gid]['start'] - .5, .5 * AMBG)
L += mL + voice * VG; Rr += mR + voice * VG
# end: let it ring, short fade in the last 0.4 s
# no end fade: the ring-out of the final bell + pulse carries the close
mix = np.stack([L, Rr], 1); mix /= np.abs(mix).max() * 1.05
tmp = A + '/mix-pre.wav'; sf.write(tmp, mix, SR)
# 2-pass loudnorm
p1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(p1[p1.rfind('{'):p1.rfind('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', af + ',aresample=48000', '-t', str(DUR), '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
os.remove(tmp)
# report: voice over (music + rain + sfx) on voiced 250 ms windows
WT = []
rest = np.stack([L - voice * VG, Rr - voice * VG], 1).mean(1); vv = voice * VG; win = int(.25 * SR); vals = []
for i in range(0, N - win, win):
    if vad[i:i + win].mean() > .8 and np.sqrt((vv[i:i + win] ** 2).mean()) > .5 * np.sqrt((vv[vad > .5] ** 2).mean()):
        a = np.sqrt((vv[i:i + win] ** 2).mean()); b = np.sqrt((rest[i:i + win] ** 2).mean()) + 1e-9; vals.append(20 * np.log10(a / b + 1e-9)); WT.append(i / SR)
p2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j2 = json.loads(p2[p2.rfind('{'):p2.rfind('}') + 1])
worst = sorted(zip(vals, WT))[:6]; print('worst windows', [(round(a, 1), round(b, 2)) for a, b in worst])
rep = dict(lufs=float(j2['input_i']), true_peak=float(j2['input_tp']), voice_over_rest_db=dict(median=round(float(np.median(vals)), 1), p10=round(float(np.percentile(vals, 10)), 1), min=round(float(np.min(vals)), 1), n=len(vals)), sfx_events=len(EV), music='one continuous synth score (clock-tick pulse, ice arp that densifies with the numbers, sub pad, kick from the zero wall on, gap-only bells)', auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); json.dump(EV, open(A + '/events.json', 'w')); print(json.dumps(rep, ensure_ascii=False))
if len(sys.argv) > 2:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', sys.argv[1], '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', sys.argv[2]], check=True); print('muxed', sys.argv[2])
