#!/usr/bin/env python3
"""Mix for reel-perihelion: voice (audio/voice.wav, never sped up) + one warm almanac score (slow major-7 pad, sub drone, celesta sparkles, a quiet clock tick; a pulse that builds
across the distance/number scenes; soft resolve on the end card) + CC0/earshot SFX placed from the page's own event list (audio/events.json, from tools/events.mjs)
+ a whoosh on every scene change by transition kind. Music/SFX are voice-ducked (VAD) with a 1.2-4.5 kHz carve. 2-pass loudnorm -14 LUFS / -1.5 dBTP, stereo 48 kHz.
usage: python3 tools/mix.py [page.mp4 out.mp4]"""
import os, sys, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); G = {g['id']: g for g in TM['groups']}
ED = json.load(open(A + '/events.json')); BND = ED['BND']; TRK = ED['TRK']
def gs(g): return G[g]['start']
def load(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR: x = resample_poly(x, SR, sr)
    return x.astype('float32')
def filt(x, kind, f): return sosfilt(butter(2, [a / (SR / 2) for a in f] if isinstance(f, (list, tuple)) else f / (SR / 2), btype=kind, output='sos'), x).astype('float32')
def n1(x): return x / (np.abs(x).max() + 1e-9)
L = np.zeros(N, 'float32'); Rr = np.zeros(N, 'float32'); mL = np.zeros(N, 'float32'); mR = np.zeros(N, 'float32'); t = np.arange(N) / SR
def put(x, t0, g=1.0, pan=0.0, bus=None):
    i = max(0, int(t0 * SR)); j = min(N, i + len(x))
    if i >= N: return
    b = bus or (L, Rr); b[0][i:j] += x[:j - i] * g * np.sqrt((1 - pan) / 2); b[1][i:j] += x[:j - i] * g * np.sqrt((1 + pan) / 2)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', A + '/voice.wav', '-af', 'acompressor=threshold=-26dB:ratio=3:attack=3:release=140:makeup=2', A + '/voice_comp.wav'], check=True)
v = load(A + '/voice_comp.wav'); voice = np.zeros(N, 'float32'); voice[:min(N, len(v))] = v[:N]
env = np.sqrt(uniform_filter1d(voice ** 2, int(.05 * SR))); vad = (env > env.max() * .06).astype('float32'); vad = uniform_filter1d(vad, int(.25 * SR))
vad = np.clip(uniform_filter1d(np.maximum(vad, np.roll(vad, -int(.22 * SR))), int(.15 * SR)) * 1.6, 0, 1)
def hz(n): return 440 * 2 ** ((n - 69) / 12)
# ---- pad: Am9 / Fmaj7 / Cmaj7 / Em7, 8 s each, equal-power crossfade; end card resolves to C
CH = [[48, 55, 59, 64, 71], [43, 50, 55, 59, 66], [45, 52, 57, 60, 67], [41, 48, 53, 57, 64]]
def pad(notes, d, ph):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.zeros(n, 'float32')
    for k, m in enumerate(notes):
        f = hz(m)
        for dt in (-.004, .004): y += np.sin(2 * np.pi * f * (1 + dt) * tt + ph + k).astype('float32') / (1 + k * .35)
    return (filt(y, 'low', 1700) * (.55 + .45 * np.sin(2 * np.pi * .09 * tt + ph) ** 2) / 5).astype('float32')
k = 0; t0 = 0.0
while t0 < DUR:
    y = pad(CH[k % 4], 10.0, k * .8); n = len(y); fade = np.minimum(1, np.arange(n) / (2.0 * SR)) * np.minimum(1, (n - np.arange(n)) / (2.0 * SR)); y = (y * np.sqrt(fade)).astype('float32')
    put(y, t0 - 1.0, 1.0, -.2, (mL, mR)); put(y * .8, t0 - .98, 1.0, .25, (mL, mR)); t0 += 8.0; k += 1
sub = np.sin(2 * np.pi * hz(33) * t).astype('float32') * .45 * (1 + .25 * np.sin(2 * np.pi * .125 * t)); mL += sub; mR += sub
def bell(f, d=2.4, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; y = (np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * 2.76 * f * tt) * np.exp(-tt / .5) + .2 * np.sin(2 * np.pi * 5.4 * f * tt) * np.exp(-tt / .25)) * np.exp(-tt / 1.0)
    y[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return (y * g).astype('float32')
rng = np.random.default_rng(7); SCALE = [76, 79, 81, 84, 88, 91]   # A minor-ish glass sparkles = distant stars
tt_ = 1.0; i = 0
while tt_ < DUR - 4:
    put(bell(hz(SCALE[rng.integers(0, len(SCALE))]), 2.4, .03), tt_, 1, float(rng.uniform(-.7, .7)), (mL, mR)); tt_ += float(rng.uniform(1.4, 2.6)); i += 1
# ---- pulse: soft sub pulse that builds from the speed scene to the end of the race (speed -> plane -> race)
P0, P1 = gs('g4') - .1, gs('g7') - .1; beat = 60 / 84
def thump(g=1.0):
    n = int(.4 * SR); tt = np.arange(n) / SR; f = 50 + 55 * np.exp(-tt / .035); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .17) * g).astype('float32')
tp = P0
while tp < P1:
    ramp = (tp - P0) / (P1 - P0); put(thump(.18 + .22 * ramp), tp, 1, 0, (mL, mR))
    if ramp > .4: put(thump(.10 + .12 * ramp), tp + beat * .5, 1, 0, (mL, mR))
    tp += beat
# ---- SFX
fx = {os.path.splitext(f)[0]: n1(load(A + '/sfx/' + f)) for f in os.listdir(A + '/sfx') if f.endswith('.wav')}
EV = []
def ev(name, tt, g, pan=0.0, pitch=1.0):
    x = fx[name]
    if pitch != 1.0: x = resample_poly(x, 100, int(100 * pitch)).astype('float32')
    put(x, tt, g, pan); EV.append((round(tt, 3), name))
KIND = {'stamp': ('stamp_press', .17), 'warn': ('tap_tone', .16), 'tick': ('tick_glass', .07), 'whoosh': ('whoosh_soft', .16), 'rise': ('sub_swell', .20)}
for e in ED['EV']:
    nm, g = KIND.get(e['k'], (None, 0))
    if nm and e['t'] < DUR - .2:
        if e['k'] == 'tick' and int(e['t'] * 1000) % 3: continue          # thin the 80-tick ZHR dial run
        ev(nm, e['t'], g * float(e['v']), float(rng.uniform(-.2, .2)))
ev('boom_deep', .25, .25); ev('riser_tone', .0, .05)
for nm, tb in BND:
    if nm == 'hook' or nm == 'cold': continue   # 'cold' is zero-length (same boundary as 'earth')
    kd = TRK.get(nm, 'dive'); x = {'whip': 'whoosh_airy', 'iris': 'whoosh_soft', 'dive': 'whoosh_soft', 'streak': 'whoosh_airy'}[kd]
    ev(x, tb - .18, .14, -.25 if kd == 'whip' else 0.0); ev('tap_tone', tb, .06); (put(thump(.5), tb - .02, 1, 0, (mL, mR)), put(thump(.25), tb + .21, 1, 0, (mL, mR))) if vad[int(min(tb, DUR - 1) * SR)] < .15 else None   # low-end hit on every cut
ev('success_done', gs('g11') + .2, .10)
TE = G['g11']['end'] + .12   # ending sting: boom + bell chord right after the last word, un-ducked
ev('boom_deep', TE, .9); ev('bell_desk', TE + .02, .5, .2)
for k_, m_ in enumerate((72, 76, 79, 83)): put(bell(hz(m_), 3.2, .4), TE + .05 + k_ * .06, 1, (-.4, -.15, .15, .4)[k_])
# ---- duck + carve under the voice, mix
for m in (mL, mR):
    band = filt(m, 'band', [1200, 4500]); m -= band * .55 * vad; m *= (1 - .80 * vad)
sd = 1 - .72 * vad; L *= sd; Rr *= sd
# cut accents: a short click + low hit on every picture cut, added after the duck so each cut has its own attack
CUTG = float(os.environ.get('CUTG', '.15'))
for nm, tb in BND:
    if nm in ('hook', 'cold'): continue
    g_ = CUTG * (1 - .65 * float(vad[int(min(tb, DUR - 1) * SR):int(min(tb + .12, DUR) * SR)].max()))
    put(fx['tap_tone'], tb - .004, g_); put(thump(g_ * .8), tb - .004)
dl = int(.024 * SR); dl2 = int(.011 * SR)
def widen(a, b):
    nb = np.r_[np.zeros(dl, 'float32'), b[:-dl]] * .75 - np.r_[np.zeros(dl2, 'float32'), a[:-dl2]] * .25; na = a * .85 + np.r_[np.zeros(dl2, 'float32'), b[:-dl2]] * .15; a[:] = na; b[:] = nb
widen(mL, mR); widen(L, Rr)    # width on music + SFX only; the voice stays centred and untouched
VG = float(os.environ.get('VG', '1.35')); MUS = float(os.environ.get('MUS', '.14')); AMB = float(os.environ.get('AMB', '.9'))
L *= AMB; Rr *= AMB; from scipy.ndimage import maximum_filter1d; vw = uniform_filter1d(maximum_filter1d(vad, int(1.0 * SR)), int(.4 * SR)); mdyn = 1 + .85 * (1 - np.clip(vw * 1.0, 0, 1)); L += mL * MUS * mdyn + voice * VG; Rr += mR * MUS * mdyn + voice * VG   # music opens up in the gaps, ducked under every word
fo = int(.4 * SR); L[-fo:] *= np.linspace(1, .6, fo); Rr[-fo:] *= np.linspace(1, .6, fo)
mix = np.stack([L, Rr], 1); mix /= np.abs(mix).max() * 1.05; tmp = A + '/mix-pre.wav'; sf.write(tmp, mix, SR)
p1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(p1[p1.rfind('{'):p1.rfind('}') + 1])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', 'afade=t=in:st=0:d=0.04,' + af + ',aresample=48000', '-t', str(DUR), '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
rest = np.stack([L - voice * VG, Rr - voice * VG], 1).mean(1); vv = voice * VG; win = int(.25 * SR); vals = []; WT = []
for i in range(0, N - win, win):
    if vad[i:i + win].mean() > .8 and np.sqrt((vv[i:i + win] ** 2).mean()) > .5 * np.sqrt((vv[vad > .5] ** 2).mean()):
        a = np.sqrt((vv[i:i + win] ** 2).mean()); b = np.sqrt((rest[i:i + win] ** 2).mean()) + 1e-9; vals.append(20 * np.log10(a / b + 1e-9)); WT.append(i / SR)
p2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j2 = json.loads(p2[p2.rfind('{'):p2.rfind('}') + 1])
print('worst windows', [(round(a, 1), round(b, 2)) for a, b in sorted(zip(vals, WT))[:6]])
rep = dict(lufs=float(j2['input_i']), true_peak=float(j2['input_tp']), voice_over_rest_db=dict(median=round(float(np.median(vals)), 1), p10=round(float(np.percentile(vals, 10)), 1), min=round(float(np.min(vals)), 1), n=len(vals)),
           sfx_events=len(EV), music='synth almanac score (major-7 pad, sub drone, celesta sparkles, clock tick, building pulse in the distance scenes), CC0/earshot SFX from the page event list', auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print(json.dumps(rep, ensure_ascii=False))
if len(sys.argv) > 2:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', sys.argv[1], '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', sys.argv[2]], check=True); print('muxed', sys.argv[2])
