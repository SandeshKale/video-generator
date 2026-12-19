#!/usr/bin/env python3
"""Mix for reel-govardhan-weight: cloned voice + ONE continuous score (tanpura-style drone, soft low pulse, bansuri-like synth phrases only in voice gaps)
+ stereo monsoon rain bed that follows the picture + earshot-bank SFX on picture moments. Music is voice-ducked (VAD envelope, -9 dB) with a 1.2-4.5 kHz carve.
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
env = np.sqrt(uniform_filter1d(voice ** 2, int(.05 * SR))); vad = (env > env.max() * .06).astype('float32'); vad = uniform_filter1d(np.maximum.accumulate(vad[::-1])[::-1] * 0 + vad, int(.25 * SR))
vad = np.clip(uniform_filter1d(np.maximum(vad, np.roll(vad, -int(.12 * SR))), int(.15 * SR)) * 1.6, 0, 1)
# ---------- score (one continuous track, 84 BPM, D) ----------
mL = np.zeros(N, 'float32'); mR = np.zeros(N, 'float32'); MB = (mL, mR); t = np.arange(N) / SR; BPM = 84; beat = 60 / BPM
def drone(f, ph):
    y = sum(np.sin(2 * np.pi * f * k * t + ph * k) / k ** 1.3 for k in range(1, 7)); y *= (1 + .25 * np.sin(2 * np.pi * .23 * t + ph)); return (y / 3).astype('float32')
D0 = 146.83; mL += .11 * drone(D0, 0) + .07 * drone(D0 * 1.5, 1.1); mR += .11 * drone(D0, .7) + .07 * drone(D0 * 1.5, 2.0)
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
CH = [[0, 3, 7, 10], [5, 8, 12, 15], [3, 7, 10, 14], [-2, 2, 5, 9]]   # Dm7 - Gm7 - Fmaj - C (bars of 4 beats)
tt = 0.0; k = 0
while tt < DUR - .1:
    bar = int(tt / (4 * beat)) % 4; c = CH[bar]; note = c[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]]
    put(pluck(D0 * 2 * 2 ** (note / 12), 1.4, .09), tt, 1, (-.5 if k % 2 else .5), MB)
    if k % 4 == 0: put(pluck(D0 / 2 * 2 ** (c[0] / 12), 1.8, .5), tt, 1, 0, MB)
    tt += beat; k += 1
# bansuri-like phrases (sine + breath noise + vibrato) only where the voice is silent for >= 0.5 s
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
# ---------- rain bed (stereo, follows the scenes) ----------
RAIN = {'g1': .55, 'g2': .55, 'g3': .7, 'g4': .6, 'g5': .25, 'g6': .2, 'g7': .15, 'g8': .15, 'g9': .15, 'g10': .55, 'g11': .3, 'g12': .2, 'g13': .2}
amt = np.zeros(N, 'float32'); order = sorted(G, key=lambda k: G[k]['start'])
for i, g in enumerate(order):
    a = 0 if i == 0 else G[g]['start'] - .2; b = DUR if i == len(order) - 1 else G[order[i + 1]]['start'] - .2; amt[int(a * SR):int(b * SR)] = RAIN[g]
amt = uniform_filter1d(amt, int(.6 * SR))
for ch, seed in ((L, 1), (Rr, 2)):
    r = np.random.default_rng(seed).standard_normal(N).astype('float32'); r = filt(r, 'band', [700, 9000]) * .5 + filt(r, 'low', 400) * .3
    drops = np.zeros(N, 'float32'); idx = np.random.default_rng(seed + 5).integers(0, N, 900); drops[idx] = np.random.default_rng(seed + 9).uniform(.2, .5, 900); drops = filt(drops, 'band', [2000, 7000]) * .8
    ch += (r + drops) * amt * .09
def thunder(d=3.5, g=1.0, seed=3):
    n = int(d * SR); tt = np.arange(n) / SR; x = np.random.default_rng(seed).standard_normal(n).astype('float32'); x = filt(x, 'low', 180) * 3 + filt(x, 'band', [180, 900]) * .6
    e = np.minimum(1, tt / .15) * np.exp(-tt / 1.1) * (1 + .5 * np.sin(2 * np.pi * 2.3 * tt) ** 2); return (n1(x * e) * g).astype('float32')
put(thunder(), G['g3']['start'] - .3, .55, -.4); put(thunder(3, seed=8), wt('g4', 5) - .4, .35, .4)
# ---------- SFX (earshot bank, rendered into audio/sfx) ----------
fx = {os.path.splitext(f)[0]: n1(load(A + '/sfx/' + f)) for f in os.listdir(A + '/sfx') if f.endswith('.wav')}
EV = []
def ev(name, tt, g, pan=0.0, pitch=1.0):
    x = fx[name]
    if pitch != 1.0: x = resample_poly(x, 100, int(100 * pitch)).astype('float32')
    put(x, tt, g, pan); EV.append((round(tt, 3), name))
ev('logo_sting_soft_bloom', 0.0, .18); ev('pro_sub_drop_soft', 0.0, .40)
ev('pro_pop_in_round', wt('g2', 11) - .05, .28, .3)
ev('pro_tap_soft', wt('g1', 0) + .05, .6 * float(os.environ.get('AMB', '.35')) / .35 * .5); ev('pro_tap_soft', wt('g1', 5) - .05, .6 * float(os.environ.get('AMB', '.35')) / .35 * .5)
ev('pro_whoosh_big_windy', G['g3']['start'] - .45, .25, -.3)
dn0, dn1 = wt('g3', 4), G['g3']['end']
for k in range(1, 7): ev('hover_tick_mid', dn0 + (dn1 - dn0) * k / 6 - .02, .09, .4)
ev('reverse_swell_short', wt('g4', 5) - .55, .26); ev('pro_sub_drop_soft', wt('g4', 5), .30)
ev('whoosh_fast_crisp', G['g5']['start'] - .45, .15, -.3); ev('cut_hit_rumble', wt('g5', 10) - .05, .18)
ev('whoosh_fast_crisp', G['g6']['start'] - .45, .14, .3); ev('pro_tap_soft', wt('g6', 4), .25)
for k, wi in enumerate((0, 2, 5, 7)): ev('mallet_marimba', wt('g7', wi) - .03, .26, -.3 + .2 * k, [1.0, 1.12, 1.26, 1.5][k])
ev('pro_shimmer_m2', wt('g7', 9) - .05, .22)
ev('pro_pop_in_round', G['g8']['start'], .22, -.3); ev('pro_tap_soft', wt('g8', 4), .24, .3)
o0, o1 = wt('g8', 9), wt('g8', 13); tt = o0
while tt < o1: ev('hover_tick_mid', tt, .05, .2); tt += .45
ev('pro_sub_drop_soft', wt('g8', 13), .42); ev('logo_sting_soft_bloom', wt('g8', 13), .22)
ev('whoosh_fast_crisp', G['g9']['start'] - .45, .14, -.2); ev('pro_shimmer_m2', wt('g9', 8), .20, .3); ev('fit_bell_small_bell', wt('g9', 11), .22)
ev('fit_bell_small_bell', wt('g10', 9), .17, -.2)
ev('pro_pop_in_round', G['g11']['start'] - .12, .1, -.3); ev('pro_pop_in_round', wt('g11', 6) - .1, .08, .3)
ev('whoosh_fast_crisp', G['g12']['start'] - .45, .14); ev('logo_sting_soft_bloom', G['g13']['start'] - .1, .26)
# image cuts (painting/photo scene changes) get a soft low hit on the cut itself (earshot: visual events need an onset within 100 ms)
for gid in ('g3', 'g10', 'g11', 'g12'): ev('cut_hit_rumble', G[gid]['start'] - .2, .10)
# ---------- duck + carve music under the voice ----------
duck = 1 - .65 * vad   # ~ -9 dB
for m in (mL, mR):
    band = filt(m, 'band', [1200, 4500]); m -= band * .55 * vad; m *= duck
rain_duck = 1 - .6 * vad; L *= rain_duck; Rr *= rain_duck     # rain + SFX bus ducks a little too
dl = int(.013 * SR); mR[:] = np.r_[np.zeros(dl, 'float32'), mR[:-dl]] * .9 + mR * .1
VG = float(os.environ.get('VG', '1.35'))
MUS = float(os.environ.get('MUS', '.25')); L *= float(os.environ.get('AMB', '.35')); Rr *= float(os.environ.get('AMB', '.35'))
# sub weight under the reveals (thin sub band in the last review): a short 49 Hz swell on the question, the tonnage, the tower count, the payoff
def subhit(g=1.0, d=1.2):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * 49 * tt) * np.minimum(1, tt / .03) * np.exp(-tt / .45); return (y * g).astype('float32')
for tt0 in (wt('g4', 5), wt('g8', 13), wt('g9', 11), wt('g10', 9)):
    x = subhit(.22); put(x, tt0, 1, 0, MB)
# voice protect: music + rain + SFX held >= 16 dB under the voice on every 100 ms of speech (house rule: min >= 13 dB on the report)
mL *= MUS; mR *= MUS
# rain + SFX bus held 16 dB under the voice; the music bed (already ducked and carved) only 11 dB, so it keeps reading as music
from scipy.ndimage import minimum_filter1d
vv0 = voice * VG; w = int(.1 * SR); ve = np.sqrt(uniform_filter1d(vv0 ** 2, w))
def protect(sig, db):
    re = np.sqrt(uniform_filter1d(sig ** 2, w)) + 1e-9
    g = np.where(vad > .3, np.clip(ve / (re * 10 ** (db / 20)), 0, 1), 1.0).astype('float32')
    return uniform_filter1d(minimum_filter1d(g, int(.12 * SR)), int(.06 * SR))
ga = protect((L + Rr) / 2, 16)
L *= ga; Rr *= ga
def protect_on(meas, db):   # gain from a measurement signal (music above 150 Hz, so the steady sub drone doesn't trigger it)
    re = np.sqrt(uniform_filter1d(meas ** 2, w)) + 1e-9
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
AMBG = float(os.environ.get('AMB', '.35'))
for gid in ('g8', 'g9'): ev('pro_tap_soft', G[gid]['start'] - .19, .5 * AMBG)
for gid in ('g3', 'g10', 'g11', 'g12'): ev('pro_tap_soft', G[gid]['start'] - .19, .55 * AMBG); ev('mallet_marimba', G[gid]['start'] - .19, (.12 if gid == 'g11' else .30) * AMBG, 0.0, .75)
L += mL + voice * VG; Rr += mR + voice * VG
# end: let it ring, short fade in the last 0.4 s
fo = int(.4 * SR); L[-fo:] *= np.linspace(1, .55, fo); Rr[-fo:] *= np.linspace(1, .55, fo)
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
rep = dict(lufs=float(j2['input_i']), true_peak=float(j2['input_tp']), voice_over_rest_db=dict(median=round(float(np.median(vals)), 1), p10=round(float(np.percentile(vals, 10)), 1), min=round(float(np.min(vals)), 1), n=len(vals)), sfx_events=len(EV), music='one continuous synth score (drone + pulse + gap-only flute), rain bed synthesized (Openverse blocked in this session)', auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); json.dump(EV, open(A + '/events.json', 'w')); print(json.dumps(rep, ensure_ascii=False))
if len(sys.argv) > 2:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', sys.argv[1], '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', sys.argv[2]], check=True); print('muxed', sys.argv[2])
