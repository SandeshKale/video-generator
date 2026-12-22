#!/usr/bin/env python3
"""Score + SFX + mix for the Mahabharata akshauhini reel. SFX and score are code-made (drums, drone, bells, whooshes) and placed on the picture cues; python3 audio_mix.py -> audio/final.wav + audio/mix-report.json.
Mix rules: voice-activity ducking with look-ahead, 1.2-4.5 kHz carve, audible bed (voice over music median ~16 dB, min >= 12 dB)."""
import json, os, re, glob, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.abspath(__file__)); A = R + '/audio'; SR = 48000
_tj = open(R + '/site/timing.js').read(); TMJ = json.loads(_tj[_tj.index('=') + 1:].rstrip().rstrip(';')); S = {s['id']: s['t0'] for s in TMJ['sentences']}; DUR = TMJ['end']; N = int(DUR * SR); rng = np.random.default_rng(5)
vp = R + '/voice/narration_master.wav'
if os.path.exists(vp):
    v, sr0 = sf.read(vp); v = v if v.ndim == 1 else v.mean(1); v = resample_poly(v, SR, sr0).astype('float32')
else: v, sr0 = np.zeros(10, 'float32'), SR
voice = np.zeros(N, 'float32'); voice[:min(N, len(v))] = v[:N]
def sec(t): return int(t * SR)
def tone(f, dur, shape='sine', a=.004, dec=.15, f1=None):
    n = max(8, int(dur * SR)); t = np.arange(n) / SR; ff = f if f1 is None else np.linspace(f, f1, n); ph = 2*np.pi*np.cumsum(ff)/SR
    x = np.sin(ph) if shape == 'sine' else (np.sign(np.sin(ph)) * .6 if shape == 'square' else 2*((ph/(2*np.pi)) % 1) - 1)
    e = np.exp(-t / max(dec, .01)); e[:int(a*SR)] *= np.linspace(0, 1, max(1, int(a*SR))); return (x * e).astype('float32')
def noise(dur, lo=None, hi=None):
    x = rng.standard_normal(int(dur*SR)).astype('float32')
    if lo or hi:
        sos = butter(3, [lo/(SR/2), hi/(SR/2)] if lo and hi else (hi/(SR/2) if hi else lo/(SR/2)), btype='band' if lo and hi else ('low' if hi else 'high'), output='sos'); x = sosfilt(sos, x).astype('float32')
    return x
def dec_n(n, tau): return np.exp(-np.arange(int(n*SR))/SR/tau).astype('float32')
def sm(*xs):
    n = max(len(x) for x in xs); y = np.zeros(n, 'float32')
    for x in xs: y[:len(x)] += x
    return y
def put(buf, x, t, g=1.0):
    i = sec(t)
    if i >= len(buf) or i < -len(x): return
    a = max(0, -i); j = min(len(buf), i + len(x)); buf[max(0, i):j] += x[a:a + j - max(0, i)] * g
def whoosh(dur=.5, up=True):
    n = int(dur*SR); x = noise(dur); sw = np.linspace(300, 6000, n) if up else np.linspace(6000, 300, n); y = np.zeros(n, 'float32')
    for k in range(0, n, 512):
        f = sw[k]; sos = butter(2, [max(80, f*.6)/(SR/2), min(.99, f*1.4/(SR/2))], btype='band', output='sos'); y[k:k+512] = sosfilt(sos, x[k:k+512])
    return (y * np.sin(np.linspace(0, np.pi, n))**1.5 * 3.0).astype('float32')
# ---------------- SFX ----------------
sfx = np.zeros(N, 'float32')
def ld(name, gain=1.0, maxdur=None):
    p = A + '/sfx/' + name + '.wav'
    if not os.path.exists(p): return np.zeros(10, 'float32')
    x, s = sf.read(p); x = x if x.ndim == 1 else x.mean(1); x = resample_poly(x, SR, s).astype('float32') * gain
    return x[:int(maxdur * SR)] if maxdur else x
sfx = np.zeros(N, 'float32'); WD = json.load(open(A + '/words.json'))['words']
def soft_off_word(t):
    for _ in range(6):
        hit = [w for w in WD if w[1] - .02 < t < w[2]]
        if not hit: return t
        t = hit[0][2] + .03
    return t
def chime(f, d=.6, g=.3): return sm(tone(f, d, dec=d/3) * g, tone(f * 2.01, d * .7, dec=d/5) * g * .4, tone(f * 3.02, d * .5, dec=d/8) * g * .2)

def putw(buf, x, t, g=1.0): put(buf, x, soft_off_word(t), g)
SKM = {'ट':'त','ठ':'थ','ड':'द','ढ':'ध','ष':'स','श':'स','ण':'न','ज़':'ज','क़':'क','ख़':'ख','ड़':'र','ई':'इ','ऊ':'उ','आ':'अ'}
def sk(t): t = re.sub(r'[़्ँंःा-ौ।,.?!:;—\'" \-]', '', t); return ''.join(SKM.get(c, c) for c in t)
SEN = {s['id']: s for s in TMJ['sentences']}
def C(sid, sub, nth=0):
    s = SEN[sid]; n = 0
    for w in WD[s['k0']:s['k1'] + 1]:
        if any(sk(x) in sk(w[0]) or x == w[0].strip() for x in sub.split('|')):
            if n == nth: return w[1]
            n += 1
    return s['t0'] + (s['t1'] - s['t0']) * .5
def thump(g=.6): return sm(tone(70, .5, f1=42, dec=.16) * g, noise(.12, 200, 2500) * dec_n(.12, .03) * .25)
def tick(g=.4): return sm(tone(1800, .05, dec=.012) * g, noise(.02, 3000, 9000) * dec_n(.02, .006) * g * .3)
def drum(g=.6, f=62): return sm(tone(f, .7, f1=f * .7, dec=.22) * g, noise(.08, 150, 1800) * dec_n(.08, .02) * g * .35)
def gong(f=98, d=4.0, g=.5): return sm(*[tone(f * m, d, dec=d / (1.5 + i)) * g / (1 + i) for i, m in enumerate((1, 2.41, 3.77, 5.2))])
def stamp(g=.7): return sm(thump(g), noise(.1, 400, 5000) * dec_n(.1, .025) * g * .5)
starts = [SEN[s]['t0'] - .25 for s in ('s2', 's3', 's4', 's5', 's6', 's8', 's9', 's11', 's12', 's14', 's15')]
for t0 in starts: put(sfx, whoosh(.45) * .3, t0 - .75)
for cue in ('रथ|रत', 'हाथी|हाती', 'घोड़े|गोड़े', 'पैदल'): putw(sfx, drum(.55, 70), C('s3', cue) + .05)                # tokens drop in
t3a, t3b = C('s4', 'तीन'), C('s4', 'और') - .1
for k in range(7): put(sfx, tick(.35 + .05 * k), t3a + k * (t3b - t3a) / 7)                         # x3 ladder steps
putw(sfx, stamp(.7), C('s4', 'दस'))
for cue in ('रथ|रत', 'हाथी|हाती', 'घोड़े|गोड़े', 'पैदल'): putw(sfx, tick(.4), C('s5', cue))
a18 = C('s6', 'अठारह|18')
for i in range(18): put(sfx, tick(.18), a18 + i * .045)
ts, tl = SEN['s7']['t0'], C('s7', 'लाख')
for x in np.arange(ts, tl, .07): put(sfx, tick(.12), x)
putw(sfx, thump(.7), tl)
put(sfx, gong(73, 5.0, .55), C('s9', 'करोड़') - .05)
putw(sfx, stamp(.6), C('s10', 'चार'))
putw(sfx, stamp(.6), C('s11', 'मेल'))
for cue in ('दिन', 'अक्षौहिणी', 'पर्व'): putw(sfx, drum(.5, 80), C('s14', cue))
put(sfx, chime(880, 1.4, .2), SEN['s15']['t0'] - 1.0)
# ---------------- v2 picture sounds: march, wind, pillar rumbles, column roar, embers
def rumble2(d=1.6, g=.5, lo=40, hi=260):
    n = int(d * SR); x = noise(d, lo, hi); e = np.minimum(1, np.arange(n) / (.15 * SR)) * np.exp(-np.arange(n) / SR / (d / 3)); return (x * e * g * 3).astype('float32')
hook_end = SEN['s2']['t0'] - .25
for k in range(int(hook_end / .53)):                                             # the column's footfalls (~113 steps/min)
    put(sfx, sm(tone(90, .12, f1=60, dec=.04) * .25, noise(.06, 300, 2500) * dec_n(.06, .015) * .12), .2 + k * .53)
for cue in ('रथ|रत', 'हाथी|हाती', 'घोड़े|गोड़े|घोड़', 'पैदल'): put(sfx, rumble2(1.3, .45), C('s5', cue) - .35)      # pillars rise
put(sfx, rumble2(3.2, .8, 25, 180), C('s9', 'करोड़|करोड') - .2)                                                         # the red column erupts
cr = np.zeros(N, 'float32'); t0s, t1s = SEN['s8']['t0'] - .25, SEN['s9']['t0'] - .25
rng2 = np.random.default_rng(9)
for tt in np.arange(t0s, t1s, .045):
    if rng2.random() < .35: put(cr, noise(.01, 2000, 9000) * dec_n(.01, .003) * rng2.uniform(.05, .25), tt)
sfx += cr
wind = noise(DUR, 120, 900) * .025; wind *= (1 + .5 * np.sin(np.arange(N) / SR * .7)).astype('float32')
amb = np.zeros(N, 'float32'); amb += wind[:N]
# ---------------- score: tanpura-like drone in D all through; a war-drum pulse that builds through the count (s3-s7), a hole before the toll, then a low reflective drone + bells
music = np.zeros(N, 'float32'); D = 73.42; BPM = 92; beat = 60 / BPM
def drone(f, d, g): return sm(tone(f, d, 'saw', a=1.5, dec=60) * g, tone(f * 1.5, d, 'saw', a=2.0, dec=60) * g * .6, tone(f * 2, d, 'sine', a=2.0, dec=60) * g * .5, tone(f / 2, d, 'sine', a=1.0, dec=60) * g * 1.4)
lp = butter(2, 1400 / (SR / 2), output='sos')
tb = C('s9', 'करोड़'); put(music, sosfilt(lp, drone(D, tb - .5, .05)).astype('float32'), 0)
t = SEN['s3']['t0']; n = 0; tend = SEN['s8']['t0'] - .2
while t < tend:
    k = min(1, (t - SEN['s3']['t0']) / max(1, tend - SEN['s3']['t0']))
    if any(abs(t - w[1]) < .14 for w in WD): n += 1; t += beat; continue      # no drum hit on a word onset
    put(music, drum(.22 + .3 * k, 58), t)
    if n % 2 == 1: put(music, drum(.10 + .15 * k, 110), t)
    if n % 4 == 3 and k > .4: put(music, drum(.12 * k, 160), t + beat / 2)
    n += 1; t += beat
put(music, sosfilt(lp, drone(D * 2 ** (-2 / 12), DUR - tb, .045)).astype('float32'), tb + .4)    # after the toll: lower, slower
t = SEN['s12']['t0']; n = 0
while t < DUR - .3:
    put(music, chime(D * 8 * 2 ** ([0, 3, 7, 10, 7, 3][n % 6] / 12), 1.8, .06), t); n += 1; t += beat * 2
music = music + amb
vad = np.convolve(np.abs(voice), np.ones(int(.02 * SR)) / int(.02 * SR), 'same'); on = (vad > .006).astype('float32'); on = np.roll(on, -int(.09 * SR))
duck = np.minimum(1, uniform_filter1d(on, int(.18 * SR)) * 1.6); a_ = np.exp(-1 / (.08 * SR)); r_ = np.exp(-1 / (.3 * SR)); g = np.zeros(N, 'float32'); cur = float(duck[0])
for k in range(0, N, 64):
    tg = duck[k]; cur = tg + (cur - tg) * (a_ if tg > cur else r_)**64; g[k:k+64] = cur
MUS = float(os.environ.get('MUS', .3)); SFXG = float(os.environ.get('SFXG', .4))
sos = butter(2, [1200/(SR/2), 4500/(SR/2)], btype='band', output='sos'); music_d = music * MUS * (1 - float(os.environ.get('DUCK', .6)) * g); music_d = music_d - .55 * sosfilt(sos, music_d) * g * .8
sfx_d = sfx * SFXG * (1 - .92 * g)
oth = music_d + sfx_d; venv = np.sqrt(np.maximum(0, uniform_filter1d(voice.astype('float64') ** 2, int(.25 * SR)))); oenv = np.sqrt(np.maximum(0, uniform_filter1d(oth.astype('float64') ** 2, int(.04 * SR)))) + 1e-9
lim = np.where(g > .25, np.minimum(1, np.maximum(venv, .012) / 6.0 / oenv), 1.0); lim = np.minimum(lim, uniform_filter1d(lim, int(.03 * SR))).astype('float32'); music_d = music_d * lim; sfx_d = sfx_d * lim   # keeps voice >= ~13 dB over the bed while speaking
mix = voice + music_d + sfx_d; mix = mix / max(1, np.max(np.abs(mix)) / .89); sf.write(A + '/mix-pre.wav', mix, SR)
M = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(M[M.rindex('{'):])
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', A + '/mix-pre.wav', '-af', f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true", '-ar', '48000', A + '/final.wav'], check=True)
W = json.load(open(A + '/words.json'))['words']; ratios = []; worst = []
for w in W:
    for t0 in np.arange(w[1], w[2] - .25, .25):
        a, b = sec(t0), sec(t0 + .25); vv = np.sqrt(np.mean(voice[a:b] ** 2)); oo = np.sqrt(np.mean((music_d[a:b] + sfx_d[a:b]) ** 2)) + 1e-9
        if vv > .01 and np.isfinite(oo) and np.isfinite(vv): ratios.append(20 * np.log10(vv / oo)); worst.append((round(20 * np.log10(vv / oo), 1), round(float(t0), 2), w[0]))
r = dict(median_db=round(float(np.median(ratios)), 1), min_db=round(float(np.min(ratios)), 1), p10_db=round(float(np.percentile(ratios, 10)), 1), n=len(ratios), note='250 ms windows inside words; not auditioned by ear')
out = subprocess.run(['ffmpeg', '-v', 'info', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = re.findall(r'I:\s+(-?[\d.]+) LUFS', out); tp = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', out); r['lufs'] = float(m[-1]) if m else None; r['true_peak_dbfs'] = float(tp[-1]) if tp else None
json.dump(r, open(A + '/mix-report.json', 'w'), indent=1); print(r); print(sorted(worst)[:6])
if os.environ.get('DBG'):
    for tq in [float(x) for x in os.environ['DBG'].split(',')]:
        a, b = sec(tq), sec(tq + .25); f = lambda x: 20 * np.log10(np.sqrt(np.mean(x[a:b] ** 2)) + 1e-9)
        print('dbg', tq, 'voice', round(f(voice), 1), 'music', round(f(music_d), 1), 'sfx', round(f(sfx_d), 1))
