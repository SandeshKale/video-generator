#!/usr/bin/env python3
"""Mix for reel-el-nino-sardi: cloned voice + ONE continuous score (warm pad + soft sub pulse in the Pacific half, glassy bells + cold pad after "razai mat sameto")
+ wind bed under the fog/winter half + earshot-made SFX on picture moments (cue times mirror site/index.html). Music is voice-ducked (VAD, ~-9 dB) with a 1.2-4.5 kHz carve.
2-pass loudnorm to -14 LUFS / -1.5 dBTP, stereo 48 kHz. Writes audio/final.wav, audio/mix-report.json, audio/events.json; optionally muxes onto a page render.
usage: python3 tools/mix.py [page.mp4 out.mp4]"""
import os, sys, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); G = {g['id']: g for g in TM['groups']}
def wt(g, i): w = G[g]['words']; return w[max(0, min(len(w) - 1, i))][1]
def gs(g): return G[g]['start']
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
    i = max(0, int(t * SR)); j = min(N, i + len(x))
    if i >= N: return
    gl, gr = g * np.sqrt((1 - pan) / 2), g * np.sqrt((1 + pan) / 2)
    b = bus or (L, Rr); b[0][i:j] += x[:j - i] * gl; b[1][i:j] += x[:j - i] * gr
# ---------- voice ----------
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', A + '/voice.wav', '-af', 'acompressor=threshold=-26dB:ratio=4:attack=2:release=120:makeup=2', A + '/voice_comp.wav'], check=True)
v = load(A + '/voice_comp.wav'); voice = np.zeros(N, 'float32'); voice[:min(N, len(v))] = v[:N]
env = np.sqrt(uniform_filter1d(voice ** 2, int(.05 * SR))); vad = (env > env.max() * .06).astype('float32'); vad = uniform_filter1d(vad, int(.25 * SR))
vad = np.clip(uniform_filter1d(np.maximum(vad, np.roll(vad, -int(.12 * SR))), int(.15 * SR)) * 1.6, 0, 1)
# ---------- score: one continuous track, 78 BPM ----------
mL = np.zeros(N, 'float32'); mR = np.zeros(N, 'float32'); MB = (mL, mR); t = np.arange(N) / SR; BPM = 78; beat = 60 / BPM
TURN = gs('g7') - .1      # warm -> cold at "razai mat sameto"
def hz(n): return 440 * 2 ** ((n - 69) / 12)
# chord pads: 8 s per chord, equal-power crossfade between neighbours. warm: Dm9, Bbmaj7 ; cold: Gm9, Fmaj7, Am7 ; end: D major lift
CH = [(0, [50, 57, 62, 65, 72]), (8, [46, 53, 58, 62, 69]), (16, [50, 57, 62, 65, 72]), (24, [43, 50, 55, 58, 65]), (32, [41, 48, 53, 57, 64]),
      (40, [45, 52, 57, 60, 67]), (48, [43, 50, 55, 58, 65]), (54, [50, 57, 62, 66, 73])]
def pad(notes, d, ph):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.zeros(n, 'float32')
    for k, m in enumerate(notes):
        f = hz(m)
        for dt in (-.0035, .0035): y += np.sin(2 * np.pi * f * (1 + dt) * tt + ph + k) .astype('float32') / (1 + k * .35)
        y += .25 * np.sin(2 * np.pi * 2 * f * tt + ph).astype('float32') / (1 + k * .6)
    y = filt(y, 'low', 1900) * (.5 + .5 * np.sin(2 * np.pi * .11 * tt + ph) ** 2); return (y / 6).astype('float32')
for i, (t0, notes) in enumerate(CH):
    t1 = CH[i + 1][0] if i + 1 < len(CH) else DUR; d = t1 - t0 + 2.0; y = pad(notes, d, i * .7); n = len(y)
    fade = np.minimum(1, np.arange(n) / (2.0 * SR)) * np.minimum(1, (n - np.arange(n)) / (2.0 * SR)); y = (y * np.sqrt(fade) * (.55 if i == len(CH) - 1 else 1)).astype('float32')
    put(y, t0 - 1.0 if t0 else 0, 1.0, -.2, MB); put(y * .8, t0 - 1.0 + .02 if t0 else .02, 1.0, .25, MB)
sub = np.sin(2 * np.pi * hz(38) * t).astype('float32') * .30 * (1 + .3 * np.sin(2 * np.pi * (1 / (beat * 2)) * t)); mL += sub; mR += sub
def thump(g=1.0):
    n = int(.4 * SR); tt = np.arange(n) / SR; f = 52 + 60 * np.exp(-tt / .035); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .18); return (y * g).astype('float32')
k0 = 0.0
while k0 < TURN:         # warm half: slow heartbeat (two soft thumps per 2 beats) = ocean heat
    put(thump(.34), k0, 1, 0, MB); put(thump(.20), k0 + beat * .75, 1, 0, MB); k0 += beat * 2
def bell(f, d=2.2, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; y = (np.sin(2 * np.pi * f * tt) + .45 * np.sin(2 * np.pi * 2.76 * f * tt) * np.exp(-tt / .5) + .25 * np.sin(2 * np.pi * 5.4 * f * tt) * np.exp(-tt / .25)) * np.exp(-tt / .9)
    y[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return (y * g).astype('float32')
ARP = [74, 77, 81, 84, 81, 77, 74, 79, 82, 86, 82, 79]
tt = TURN + .1; k = 0
while tt < DUR - 6:      # cold half: glassy arpeggio, every other beat, placed only where the voice is quiet (ducking handles the rest)
    put(bell(hz(ARP[k % len(ARP)]), 2.0, .035), tt, 1, (-.5 if k % 2 else .5), MB); tt += beat; k += 1
# ---------- wind bed (stereo) under the winter / fog half ----------
amt = np.zeros(N, 'float32'); a0, a1 = TURN, gs('g10') - .1; amt[int(a0 * SR):int(a1 * SR)] = 1; amt = uniform_filter1d(amt, int(1.2 * SR))
for ch, seed in ((L, 1), (Rr, 2)):
    w = np.random.default_rng(seed).standard_normal(N).astype('float32'); w = filt(w, 'band', [180, 1400]) * (.55 + .45 * np.sin(2 * np.pi * (.13 + .03 * seed) * t + seed)); ch += w * amt * .10
# ---------- SFX (earshot-made, audio/sfx); cue times mirror the page's own entrance times ----------
fx = {os.path.splitext(f)[0]: n1(load(A + '/sfx/' + f)) for f in os.listdir(A + '/sfx') if f.endswith('.wav')}
EV = []
def ev(name, tt, g, pan=0.0, pitch=1.0):
    x = fx[name]
    if pitch != 1.0: x = resample_poly(x, 100, int(100 * pitch)).astype('float32')
    put(x, tt, g, pan); EV.append((round(tt, 3), name))
ev('riser_tone', 0.0, .20); ev('boom_deep', wt('g1', 6), .45); ev('sub_swell', wt('g1', 6) - .1, .22)       # hook: the number lands on "saat"
ev('whoosh_soft', wt('g1', 10) - .15, .18, -.3)                                                          # -> globe
ev('pop_soft', wt('g1', 10) + .35, .16, .2); ev('whoosh_soft', gs('g2') - .2, .16, .3)
ev('pop_bubble', gs('g2') + .35, .2, -.2)
s3 = gs('g2') - .05 + 1.0
for k, tk in enumerate((wt('g2', 5) + .1, wt('g2', 5) + .35, wt('g2', 12) + .1)): ev('tick_glass', tk, .14, -.3 + .3 * k)   # ONI ladder bars rise
ev('stamp_press', wt('g2', 17) + .05, .45, .1)                                                         # "1950 se sabse unchaa" stamp
ev('whoosh_deep', gs('g3') - .25, .22, -.2); ev('boom_deep', gs('g3') + .05, .30)                      # "kitna bada?"
ev('whoosh_airy', gs('g4') - .22, .2, .3)
for k in range(3): ev('tick_glass', gs('g4') + .3 + k * .22, .10, .35)                                   # dimension lines
ev('pop_soft', wt('g4', 11) - .1, .24); ev('tap_tone', wt('g4', 10) + .15, .22, -.3); ev('tap_tone', wt('g4', 15) - .1, .22, .3); ev('pop_soft', wt('g4', 15), .22)
ev('whoosh_soft', gs('g5') - .2, .18, -.3); ev('pop_bubble', gs('g5') + .55, .16, .2); ev('notify_lift', wt('g5', 9) - .05, .20, .3)
ev('whoosh_soft', gs('g6') - .2, .16, .3)
for i in range(5): ev('tap_tone', wt('g6', 2 + i) - .05, .20, -.4 + .2 * i)
ev('pop_soft', wt('g6', 10) - .1, .24)
for i in range(3): ev('tick_glass', wt('g6', 10 + i) - .03, .13, -.2 + .2 * i)
ev('boom_deep', TURN + .1, .55); ev('whoosh_deep', TURN - .25, .26, -.2)                               # "par razai mat sameto"
ev('pop_soft', wt('g7', 2) - .05, .26, .2); ev('whoosh_soft', wt('g7', 4) - .15, .16, -.3)
ev('sub_swell', wt('g7', 17) - .2, .24); ev('glass_tap', wt('g7', 17), .24, .2); ev('glass_tap', wt('g7', 18), .22, -.2)
ev('whoosh_soft', gs('g8') - .2, .16, .3); ev('tap_tone', wt('g8', 0), .16, -.3); ev('tap_tone', wt('g8', 8) - .2, .20, .3); ev('notify_lift', wt('g8', 8), .18, .3)
ev('whoosh_airy', wt('g8', 12) - .15, .18, -.3); ev('tick_glass', wt('g8', 14) - .1, .14, .3)
ev('whoosh_deep', wt('g8', 16) - .2, .22); ev('boom_deep', wt('g8', 16), .40)                          # "shunya drishyata"
ev('whoosh_airy', gs('g9') - .2, .2, .2); ev('pop_soft', gs('g9') + .15, .18, -.2)
for i in range(7): ev('tick_glass', wt('g9', 5) + .05 + i * .07, .08, -.4 + .13 * i)                    # clouds appear
ev('boom_deep', wt('g9', 11) - .05, .34); ev('bell_desk', wt('g9', 13), .20, .2)
ev('whoosh_soft', gs('g10') - .2, .18, -.3)
for i, wi in enumerate((4, 6, 8)): ev('pop_soft', wt('g10', wi) - .05, .22, -.3 + .3 * i)
ev('whoosh_soft', gs('g11') - .2, .16, .3); ev('pop_bubble', gs('g11') + .15, .18, -.3); ev('pop_bubble', wt('g11', 7) - .05, .18, .3); ev('toggle_up', wt('g11', 9), .26, .2)
ev('whoosh_deep', gs('g12') - .3, .22, .2)
for i, wi in enumerate((0, 1, 3)): ev('tap_tone', wt('g12', wi) - .05, .12, -.3 + .3 * i)
ev('success_done', wt('g12', 3) + .7, .10, 0)
# ---------- duck + carve music under the voice ----------
duck = 1 - .80 * vad
for m in (mL, mR):
    band = filt(m, 'band', [1200, 4500]); m -= band * .55 * vad; m *= duck
sfx_duck = 1 - .72 * vad; L *= sfx_duck; Rr *= sfx_duck
# cut accents: one crisp, un-ducked onset exactly on every shot boundary (earshot: visual events need a new attack within 100 ms); boundaries mirror SH[] in site/index.html
W_ = lambda g, i: wt(g, i)
CUTS = [W_('g1', 10), gs('g2') - .05, W_('g2', 5), gs('g3') - .1, gs('g4') - .1, W_('g4', 10), gs('g5') - .1, gs('g6') - .1, W_('g6', 8), gs('g7') - .1, W_('g7', 4), gs('g8') - .1, W_('g8', 12), W_('g8', 16), gs('g9') - .1, W_('g9', 5), gs('g10') - .1, gs('g11') - .1, gs('g12') - .15]
for k, cb in enumerate(CUTS):
    put(fx['tap_tone'], cb - .02, .13, (-.25 if k % 2 else .25)); put(fx['tick_glass'] * .6, cb - .02, .06, (.25 if k % 2 else -.25)); EV.append((round(cb, 3), 'cut_accent'))
dl = int(.027 * SR); dl2 = int(.011 * SR); mR[:] = np.r_[np.zeros(dl, 'float32'), mR[:-dl]] * .75 - np.r_[np.zeros(dl2, 'float32'), mL[:-dl2]] * .25; mL[:] = mL * .85 + np.r_[np.zeros(dl2, 'float32'), mL[:-dl2]] * .15
VG = float(os.environ.get('VG', '1.35')); MUS = float(os.environ.get('MUS', '.11')); AMB = float(os.environ.get('AMB', '.2'))
L *= AMB; Rr *= AMB; L += mL * MUS + voice * VG; Rr += mR * MUS + voice * VG
fo = int(.4 * SR); L[-fo:] *= np.linspace(1, .55, fo); Rr[-fo:] *= np.linspace(1, .55, fo)
mix = np.stack([L, Rr], 1); mix /= np.abs(mix).max() * 1.05
tmp = A + '/mix-pre.wav'; sf.write(tmp, mix, SR)
p1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(p1[p1.rfind('{'):p1.rfind('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', af + ',aresample=48000', '-t', str(DUR), '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
# report: voice over (music + wind + sfx) on voiced 250 ms windows
rest = np.stack([L - voice * VG, Rr - voice * VG], 1).mean(1); vv = voice * VG; win = int(.25 * SR); vals = []; WT = []
for i in range(0, N - win, win):
    if vad[i:i + win].mean() > .8 and np.sqrt((vv[i:i + win] ** 2).mean()) > .5 * np.sqrt((vv[vad > .5] ** 2).mean()):
        a = np.sqrt((vv[i:i + win] ** 2).mean()); b = np.sqrt((rest[i:i + win] ** 2).mean()) + 1e-9; vals.append(20 * np.log10(a / b + 1e-9)); WT.append(i / SR)
p2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j2 = json.loads(p2[p2.rfind('{'):p2.rfind('}') + 1])
worst = sorted(zip(vals, WT))[:6]; print('worst windows', [(round(a, 1), round(b, 2)) for a, b in worst])
rep = dict(lufs=float(j2['input_i']), true_peak=float(j2['input_tp']), voice_over_rest_db=dict(median=round(float(np.median(vals)), 1), p10=round(float(np.percentile(vals, 10)), 1), min=round(float(np.min(vals)), 1), n=len(vals)),
           sfx_events=len(EV), music='one continuous synth score (pad + heartbeat pulse warm half, bell arpeggio + cold pad after the turn), synthesized wind bed, earshot-made SFX (Openverse throttled in this session)', auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); json.dump(EV, open(A + '/events.json', 'w')); print(json.dumps(rep, ensure_ascii=False))
if len(sys.argv) > 2:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', sys.argv[1], '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', sys.argv[2]], check=True); print('muxed', sys.argv[2])
