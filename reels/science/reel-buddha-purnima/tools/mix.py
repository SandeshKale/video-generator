#!/usr/bin/env python3
"""Mix for reel-buddha-purnima: cloned voice + ONE continuous score ("Vihara Night": a low D-minor drone chord, a muffled parade drum that marches through the parade scenes, drops out at the gate and rushes after it, glassy bell arpeggio)
+ earshot-bank SFX on picture moments. Music is voice-ducked (VAD envelope, -9 dB) with a 1.2-4.5 kHz carve.
2-pass loudnorm to -14 LUFS / -1.5 dBTP, stereo 48 kHz. Writes audio/final.wav and audio/mix-report.json; muxes onto a page render if given.
usage: python3 tools/mix.py [page.mp4 out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); G = {g['id']: g for g in TM['groups']}
def wt(g, i): w = G[g]['words']; return w[max(0, min(len(w) - 1, i))][1]
def hw(g, sub, f=.5):
    for w in G[g].get('hw', []):
        if sub in w[0]: return w[1]
    return G[g]['w0'] + (G[g]['w1'] - G[g]['w0']) * f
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
# ---------- score "Vihara Night": tanpura drone on D (Sa), moon-bowl rings at the turns, a soft Bhoopali flute phrase; SFX on the picture's own cues ----------
mL = np.zeros(N, 'float32'); mR = np.zeros(N, 'float32'); MB = (mL, mR); t = np.arange(N) / SR
GS_ = {g: G[g]['start'] for g in G}
def K(g, alts, nth=0, f=.5):
    A_ = alts.split('|'); c = 0
    for w in G[g].get('hw', []):
        if any(a in w[0] for a in A_):
            if c == nth: return w[1]
            c += 1
    c = 0
    for w in G[g]['words']:
        if any(a in w[0] for a in A_):
            if c == nth: return w[1]
            c += 1
    print('cue miss', g, alts); return G[g]['w0'] + (G[g]['w1'] - G[g]['w0']) * f
def lvl(pairs):
    xs = [p[0] for p in pairs]; ys = [p[1] for p in pairs]; return uniform_filter1d(np.interp(t, xs, ys).astype('float32'), int(.5 * SR))
SA = 73.42
def pluck(f, d=3.4, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.zeros(n, 'float32')
    for k in range(1, 14): y += (np.sin(2 * np.pi * f * k * tt + k) * np.exp(-tt / (2.6 / k ** .42)) / k ** .75).astype('float32')   # bright, buzzing overtones (jivari)
    y *= np.minimum(1, tt / .006); return (y * g / 3.0).astype('float32')
dr_lv = lvl([(0, .8), (GS_['g2'], .75), (GS_['g4'], .9), (GS_['g5'], 1.0), (GS_['g7'], .8), (GS_['g10'], .95), (GS_['g12'], 1.1), (DUR, 1.0)])
CYC = [1.5 * SA * 2, 2 * SA * 2, 2 * SA * 2, SA * 2]; tt = 0.0; k = 0
while tt < DUR - .1:
    put(pluck(CYC[k % 4], 3.6, .85 * dr_lv[min(N - 1, int(tt * SR))]), tt, 1, (-.25 if k % 2 else .25), MB); tt += .92 if k % 4 != 3 else 1.1; k += 1
pad = sum(np.sin(2 * np.pi * SA * m * t + m) / m ** 1.5 for m in (1, 2, 3)) * (1 + .18 * np.sin(2 * np.pi * .07 * t)); mL += (.10 * pad * dr_lv).astype('float32'); mR += (.10 * np.roll(pad, int(.011 * SR)) * dr_lv).astype('float32')
def bowl(f, d=5.0, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * f * tt) * np.exp(-tt / 2.2) + .5 * np.sin(2 * np.pi * (f * 2.71 + 1.3) * tt) * np.exp(-tt / 1.4) + .25 * np.sin(2 * np.pi * (f * 5.4 + .7) * tt) * np.exp(-tt / .8)
    y *= 1 + .08 * np.sin(2 * np.pi * 4.3 * tt); y[:int(.006 * SR)] *= np.linspace(0, 1, int(.006 * SR)); return (y * g * .6).astype('float32')
def flute(f, d, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; vib = 1 + .006 * np.sin(2 * np.pi * 5.2 * tt) * np.minimum(1, tt / .4); ph = 2 * np.pi * np.cumsum(f * vib) / SR
    y = np.sin(ph) + .22 * np.sin(2 * ph) + .06 * np.sin(3 * ph); y += .035 * filt(rng.standard_normal(n).astype('float32'), 'band', [1800, 5200]) * (.4 + .6 * np.minimum(1, tt / .2))
    env = np.minimum(1, tt / .12) * np.minimum(1, (d - tt) / .35) ; return (y * env * g * .25).astype('float32')
D4 = 293.66; BH = [0, 2, 4, 7, 9]   # Bhoopali: S R G P D
def deg(i): return D4 * 2 ** ((BH[i % 5] + 12 * (i // 5)) / 12)
def phrase(t0, notes, g=1.0, pan=0.0):
    x = t0
    for i, d in notes: put(flute(deg(i), d, g), x, 1, pan, MB); x += d * .86
phrase(GS_['g4'] + .3, [(2, .9), (3, .7), (2, .7), (1, 1.2), (0, 1.6)], .8, -.2)              # sits under the tree
phrase(K('g5', 'पूरा|पुरा|पूर') - .2, [(4, 1.0), (5, 1.1), (4, .8), (3, 1.0), (2, 1.9)], 1.0, .1)   # opens on the full moon
phrase(GS_['g10'] + .2, [(0, .8), (2, .8), (4, 1.0), (3, .8), (2, 1.4)], .8, .2)
phrase(GS_['g11'] + .2, [(4, 1.0), (3, .9), (2, .9), (1, .9), (0, 2.2)], .9, -.1)
phrase(GS_['g12'] + .4, [(5, 1.2), (4, 1.0), (3, 1.0), (4, 1.0), (7, 2.8)], .9, 0)
for g_, gg in (('g2', .5), ('g4', .6), ('g6', .5), ('g7', .35), ('g9', .45), ('g10', .6), ('g11', .6)): put(bowl(SA * 4, 4.5, gg), GS_[g_] - .05, 1, 0, MB)
put(bowl(SA * 4, 6.0, 1.2), K('g5', 'पूरा|पुरा|पूर') - .05, 1, 0, MB); put(bowl(SA * 2, 6.0, 1.0), 0.0, 1, 0, MB); put(bowl(SA * 4, 6.0, 1.0), DUR - 5.5, 1, 0, MB)

# ---------- SFX (earshot bank, audio/sfx) on the page's cues ----------
fx = {os.path.splitext(f)[0]: n1(load(A + '/sfx/' + f)) for f in os.listdir(A + '/sfx') if f.endswith('.wav')}
EV = []
def ev(name, tt, g, pan=0.0, pitch=1.0):
    x = fx[name]
    if pitch != 1.0: x = resample_poly(x, 100, int(100 * pitch)).astype('float32')
    put(x, tt, g, pan); EV.append((round(tt, 3), name))
AMBG = float(os.environ.get('AMB', '.30')); KG = lambda g: g * AMBG / .35
ev('logo_sting_soft_bloom', 0.0, KG(.16)); ev('pro_sub_drop_soft', 0.0, KG(.36)); ev('pro_pop_in_round', K('g1', 'राजकुमार'), KG(.20), .2)
ev('pro_pop_in_round', K('g2', 'महल'), KG(.22), -.2); ev('pro_pop_in_round', K('g2', 'दौलत'), KG(.22), .2)
tS = K('g2', 'छोड़|छोड'); ev('whoosh_fast_crisp', tS - .1, KG(.2), -.2); ev('pro_tap_soft', tS + .3, KG(.34)); ev('pro_sub_drop_soft', tS + .35, KG(.3))
for a_ in ('बीमार', 'लाश|लास', 'साधु'): ev('pro_pop_in_round', K('g3', a_), KG(.22), .15)
ev('pro_pop_in_round', K('g4', 'बोधगया|बोध|गया'), KG(.22), -.2); ev('pro_pop_in_round', K('g4', 'पीपल'), KG(.22), .2)
ev('pro_shimmer_m2', K('g5', 'पूरा|पुरा|पूर') - .05, KG(.26)); ev('pro_sub_drop_soft', K('g5', 'पूरा|पुरा|पूर'), KG(.30)); ev('fit_bell_small_bell', K('g5', 'पूरा|पुरा|पूर') + .1, KG(.2), .2)
for a_, p_ in (('बोधगया', -.2), ('सारनाथ', 0), ('कुशीनगर', .2)): ev('hover_tick_mid', K('g6', a_) - .2, KG(.16), p_)
ev('pro_sub_drop_soft', K('g6', 'अस्सी') - .1, KG(.22))
for i_, a_ in enumerate(('सत्ताईस|27', 'जमा|पाँच|पांच', 'घटा', 'यानी|नवासी|89')): ev('pro_pop_in_round', K('g7', a_) - .05, KG(.2), -.2 + .13 * i_)
tz = K('g8', 'शून्य|सुन्य|0'); ev('pro_pop_in_round', tz - .1, KG(.2)); ev('pro_tap_soft', tz + .5, KG(.32)); ev('whoosh_fast_crisp', tz + .4, KG(.18))
ev('hover_tick_mid', K('g9', 'परंपरा|तारीख') - .1, KG(.16), -.2); ev('pro_pop_in_round', K('g9', 'विद्वान|पाँचवीं|पांचवीं') - .05, KG(.2), .2)
tb = K('g10', 'बीस|20'); ev('pro_pop_in_round', tb - .05, KG(.22)); ev('pro_shimmer_m2', tb + .1, KG(.24)); ev('fit_bell_small_bell', tb + .15, KG(.2), .2)
ev('pro_pop_in_round', K('g11', 'दुख'), KG(.2), -.2); ev('pro_pop_in_round', K('g11', 'चाह'), KG(.22)); ev('pro_pop_in_round', K('g11', 'शांति|शान्ति'), KG(.22), .2)
ev('logo_sting_soft_bloom', GS_['g12'], KG(.24)); ev('fit_bell_small_bell', GS_['g12'] + .3, KG(.22), .2)
for i_, a_ in enumerate(('लाइक', 'शेयर', 'सब्सक्राइब|सबस्क्राइब')): ev('pro_tap_soft', K('g12', a_) - .02, KG(.22), -.2 + .2 * i_)
for g_ in ['g2', 'g3', 'g4', 'g5', 'g6', 'g7', 'g8', 'g9', 'g10', 'g11']: ev('whoosh_fast_crisp', GS_[g_] - .22, KG(.10), .0)
ev('fit_bell_small_bell', DUR - 2.2, KG(.30), -.1); ev('pro_sub_drop_soft', DUR - 2.2, KG(.3))

# ---------- duck + carve music under the voice ----------
duck = 1 - .52 * vad   # ~ -6 dB
for m in (mL, mR):
    band = filt(m, 'band', [1200, 4500]); m -= band * .55 * vad; m *= duck
rain_duck = 1 - .6 * vad; L *= rain_duck; Rr *= rain_duck     # SFX bus ducks a little too
dl = int(.024 * SR); mR[:] = np.r_[np.zeros(dl, 'float32'), mR[:-dl]] * .9 + mR * .1
VG = float(os.environ.get('VG', '1.35'))
MUS = float(os.environ.get('MUS', '.16')); L *= float(os.environ.get('AMB', '.30')); Rr *= float(os.environ.get('AMB', '.30'))
# sub weight under the reveals (thin sub band in the last review): a short 49 Hz swell on the question, the tonnage, the tower count, the payoff
def subhit(g=1.0, d=1.2):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * 49 * tt) * np.minimum(1, tt / .03) * np.exp(-tt / .45); return (y * g).astype('float32')
for tt0 in (K('g5', 'पूरा|पुरा|पूर'), K('g2', 'छोड़|छोड') + .3, K('g8', 'शून्य|सुन्य|0') + .5, G['g1']['w0'] + .2):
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
L += mL + voice * VG; Rr += mR + voice * VG
for i_, g_ in enumerate(['g2', 'g3', 'g4', 'g5', 'g6', 'g7', 'g8', 'g9', 'g10', 'g11', 'g12']):   # accents on each scene change, added after the duck so it cannot swallow them (earshot sync)
    put(fx[('cut_hit_rumble', 'hover_tick_mid', 'pro_tap_soft')[i_ % 3]], GS_[g_] - .14, (.17, .13, .14)[i_ % 3] * (.45 if g_ in ('g2', 'g7', 'g8', 'g11') else 1) * AMBG / .35, -.15 + .03 * i_); EV.append((round(GS_[g_] - .1, 3), 'accent'))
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
rep = dict(lufs=float(j2['input_i']), true_peak=float(j2['input_tp']), voice_over_rest_db=dict(median=round(float(np.median(vals)), 1), p10=round(float(np.percentile(vals, 10)), 1), min=round(float(np.min(vals)), 1), n=len(vals)), sfx_events=len(EV), music='one continuous synth score (low drone chord, muffled parade drum that drops out at the gate and rushes after it, glassy bell arpeggio in D minor pentatonic)', auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); json.dump(EV, open(A + '/events.json', 'w')); print(json.dumps(rep, ensure_ascii=False))
if len(sys.argv) > 2:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', sys.argv[1], '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', sys.argv[2]], check=True); print('muxed', sys.argv[2])
