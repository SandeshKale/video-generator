#!/usr/bin/env python3
"""Mix for reel-dandi-namak: cloned voice + ONE continuous score ("Salt Road": a low sine drone chord, a soft footstep pulse at a walking tempo, glassy bell arpeggio that opens when the walk starts, a sub swell on the stamps)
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
# ---------- score "Observatory Night": drone chord + ticking night clock + glassy bell arpeggio (A minor pentatonic) ----------
mL = np.zeros(N, 'float32'); mR = np.zeros(N, 'float32'); MB = (mL, mR); t = np.arange(N) / SR; BPM = 72; beat = 60 / BPM
GS_ = {g: G[g]['start'] for g in G}
def lvl(pairs):
    xs = [p[0] for p in pairs]; ys = [p[1] for p in pairs]; return uniform_filter1d(np.interp(t, xs, ys).astype('float32'), int(.4 * SR))
A1 = 55.0
def pad(f, ph, det=0.0):
    y = sum(np.sin(2 * np.pi * (f * (1 + det)) * k * t + ph * k) / k ** 1.6 for k in range(1, 5)); y *= (1 + .22 * np.sin(2 * np.pi * (.09 + f / 5000) * t + ph)); return (y / 2.0).astype('float32')
pad_lv = lvl([(0, .8), (GS_['g2'], .7), (GS_['g3'] - .3, 1.0), (GS_['g4'], 1.1), (GS_['g6'], .9), (GS_['g8'], 1.0), (GS_['g9'], .9), (GS_['g10'], 1.0), (GS_['g11'] - .3, 1.2), (DUR, 1.0)])
fif = lvl([(0, 0), (GS_['g2'], 0), (GS_['g3'], 1), (GS_['g5'] - .2, 1), (GS_['g6'], 0), (DUR, 0)])        # the fifth lifts while the opposition and the distance are explained
mL += .12 * pad(A1, 0) * pad_lv + .08 * pad(A1 * 2, 1.0, .002) * pad_lv + .05 * pad(A1 * 3 / 2 * 2, 2.1) * pad_lv * (.4 + .6 * fif)
mR += .12 * pad(A1, .6) * pad_lv + .08 * pad(A1 * 2, 2.0, -.002) * pad_lv + .05 * pad(A1 * 3 / 2 * 2, 3.0) * pad_lv * (.4 + .6 * fif)
sub = (np.sin(2 * np.pi * A1 * t) * .20).astype('float32') * pad_lv; mL += sub; mR += sub
def tick(g=1.0, hi=False):
    n = int(.22 * SR); tt = np.arange(n) / SR; x = filt(rng.standard_normal(n).astype('float32'), 'low', 260) * np.exp(-tt / .045) * 1.2 + .7 * np.sin(2 * np.pi * (78 if hi else 64) * tt) * np.exp(-tt / .07)
    x[:int(.002 * SR)] *= np.linspace(0, 1, int(.002 * SR)); return (n1(x) * g).astype('float32')
clk = lvl([(0, 1.0), (GS_['g2'], .6), (GS_['g3'], .9), (GS_['g6'], 1.0), (GS_['g9'], .4), (GS_['g10'], .7), (GS_['g11'] - .3, .0), (DUR, 0)])
tt = 0.0; k = 0
while tt < DUR - .1:
    cv = clk[min(N - 1, int(tt * SR))]
    if cv > .05: put(tick(.55 * min(cv, 1.2), k % 4 == 0), tt, 1, -.25 if k % 2 else .25, MB)
    tt += beat; k += 1
def bellp(f, d=1.6, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * f * tt) * np.exp(-tt / .7) + .38 * np.sin(2 * np.pi * 2.76 * f * tt) * np.exp(-tt / .28) + .22 * np.sin(2 * np.pi * 5.4 * f * tt) * np.exp(-tt / .12) + .3 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt / .4)
    y[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return (y * g).astype('float32')
SC = [0, 3, 5, 7, 10]   # A minor pentatonic
ARP = [0, 2, 4, 3, 2, 1, 0, 2, 3, 4, 3, 2]
arp_lv = lvl([(0, .0), (GS_['g2'], .0), (GS_['g3'] - .2, .9), (GS_['g5'], 1.1), (GS_['g6'] - .2, .5), (GS_['g8'], .7), (GS_['g9'], .5), (GS_['g10'] - .2, .9), (GS_['g11'] - .3, 1.2), (DUR, 1.0)])
tt = 0.0; k = 0; step2 = beat / 2
while tt < DUR - .1:
    ml = arp_lv[min(N - 1, int(tt * SR))]
    if ml > .25 and (k % 2 == 0 or ml > 1.0):
        deg = ARP[k % 12]; note = SC[deg % 5] + 12 * (deg // 5)
        put(bellp(A1 * 8 * 2 ** (note / 12), 1.5, .07 * min(ml, 1.1)), tt, 1, (-.4 if k % 4 < 2 else .4), MB)
    tt += step2; k += 1

# ---------- SFX (earshot bank, rendered into audio/sfx) ----------
fx = {os.path.splitext(f)[0]: n1(load(A + '/sfx/' + f)) for f in os.listdir(A + '/sfx') if f.endswith('.wav')}
EV = []
def ev(name, tt, g, pan=0.0, pitch=1.0):
    x = fx[name]
    if pitch != 1.0: x = resample_poly(x, 100, int(100 * pitch)).astype('float32')
    put(x, tt, g, pan); EV.append((round(tt, 3), name))
AMBG = float(os.environ.get('AMB', '.30')); K = lambda g: g * AMBG / .35
PE = json.load(open(A + '/page-events.json'))   # [time, kind] published by the page itself (cuts, wipes, pops, stamps, ticks)
last = {}
def once(kind, tt, gap): 
    if tt - last.get(kind, -9) < gap: return False
    last[kind] = tt; return True
ev('logo_sting_soft_bloom', 0.0, K(.16)); ev('pro_sub_drop_soft', 0.0, K(.40))
for tt_, kd in PE:
    pan = (-.25 if int(tt_ * 7) % 2 else .25)
    if kd == 'wipe': ev('whoosh_fast_crisp', max(0, tt_ - .02), K(.20), pan)
    elif kd == 'cut' and tt_ > .5: ev('pro_tap_soft', tt_, K(.30), pan)
    elif kd == 'pop' and once('pop', tt_, .35): ev('pro_pop_in_round', tt_, K(.22), pan)
    elif kd == 'stamp' and once('stamp', tt_, .5): ev('pro_sub_drop_soft', tt_, K(.34)); ev('pro_pop_in_round', tt_, K(.22), pan)
    elif kd == 'tick' and once('tick', tt_, .4): ev('hover_tick_mid', tt_, K(.12), pan)
# bespoke object sounds (aligned with the page's own parameters)
d0, d1 = hw('g2', '78', .6) - .1, hw('g2', '78', .6) + .9
for k_ in range(0, 14): ev('hover_tick_mid', d0 + (d1 - d0) * k_ / 13, K(.06), -.3 + .045 * k_)                    # the 78 dots
r0, r1 = G['g3']['w0'] + (G['g3']['w1'] - G['g3']['w0']) * .12, G['g3']['w0'] + (G['g3']['w1'] - G['g3']['w0']) * .92
for k_ in range(0, 16): ev('hover_tick_mid', r0 + (r1 - r0) * k_ / 15, K(.06), .4 - .05 * k_)                         # the km odometer
ev('fit_bell_small_bell', r1, K(.22), .2)
for k_ in range(0, 12): ev('hover_tick_mid', G['g6']['start'] + .4 + .22 * k_, K(.05), (-1) ** k_ * .3)                # salt grains landing
e0, e1 = hw('g8', 'देश', .3), hw('g8', 'हाथार', .9)
for k_ in range(0, 14): ev('hover_tick_mid', e0 + max(.8, e1 - e0) * k_ / 13, K(.06), -.4 + .06 * k_)                  # the 60,000 grid
ev('mallet_marimba', G['g10']['start'] + .3, K(.16), -.2); ev('mallet_marimba', G['g10']['start'] + 1.2, K(.16), .2, 1.26); ev('mallet_marimba', G['g10']['start'] + 2.0, K(.18), 0, 1.5)
ev('pro_shimmer_m2', G['g1']['w0'], K(.2))
tE = G['g11']['start'] + .3; ev('logo_sting_soft_bloom', tE, K(.30)); ev('fit_bell_small_bell', tE + .5, K(.20), .2)
tp = tE + 1.5
while tp < DUR - .3: ev('pro_tap_soft', tp, K(.18), 0.0); tp += 1.5
ev('fit_bell_small_bell', 57.6, K(.5), -.1); ev('logo_sting_soft_bloom', 57.6, K(.5)); ev('pro_sub_drop_soft', 57.6, K(.6)); ev('mallet_marimba', 58.4, K(.3), .2, 1.5); ev('fit_bell_small_bell', 58.9, K(.45), .1)

# ---------- duck + carve music under the voice ----------
duck = 1 - .65 * vad   # ~ -9 dB
for m in (mL, mR):
    band = filt(m, 'band', [1200, 4500]); m -= band * .55 * vad; m *= duck
rain_duck = 1 - .6 * vad; L *= rain_duck; Rr *= rain_duck     # SFX bus ducks a little too
dl = int(.013 * SR); mR[:] = np.r_[np.zeros(dl, 'float32'), mR[:-dl]] * .9 + mR * .1
VG = float(os.environ.get('VG', '1.35'))
MUS = float(os.environ.get('MUS', '.16')); L *= float(os.environ.get('AMB', '.30')); Rr *= float(os.environ.get('AMB', '.30'))
# sub weight under the reveals (thin sub band in the last review): a short 49 Hz swell on the question, the tonnage, the tower count, the payoff
def subhit(g=1.0, d=1.2):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * 49 * tt) * np.minimum(1, tt / .03) * np.exp(-tt / .45); return (y * g).astype('float32')
for tt0 in (hw('g7', 'उठा', .8), hw('g8', 'हाथार', .9)):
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
rep = dict(lufs=float(j2['input_i']), true_peak=float(j2['input_tp']), voice_over_rest_db=dict(median=round(float(np.median(vals)), 1), p10=round(float(np.percentile(vals, 10)), 1), min=round(float(np.min(vals)), 1), n=len(vals)), sfx_events=len(EV), music='one continuous synth score (low drone chord, footstep pulse at 72 BPM, glassy bell arpeggio in A minor pentatonic)', auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); json.dump(EV, open(A + '/events.json', 'w')); print(json.dumps(rep, ensure_ascii=False))
if len(sys.argv) > 2:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', sys.argv[1], '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', sys.argv[2]], check=True); print('muxed', sys.argv[2])
