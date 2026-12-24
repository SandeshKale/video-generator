#!/usr/bin/env python3
"""Mix for April 01 (Rakesh Sharma, 43 saal): cloned voice (audio/voice.wav) + code-made 'blueprint room' score + SFX keyed to the page's cue words,
ducked under the voice, 2-pass loudnorm -14 LUFS / TP <= -1.0, stereo, exactly 60.00 s, muxed onto the page render.
Score: low drone + slow open-fifth pad that gains a voice per act (launch / station / answer / calendar / orbit / next), glass pings on cuts, drafting-pencil ticks.
usage: python3 tools/mix.py <page.mp4|-> [out.mp4]       Not auditioned by ear: only measured."""
import os, sys, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d, maximum_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE = sys.argv[1] if len(sys.argv) > 1 else '-'; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
WORK = os.environ.get('WORK', '/tmp/claude-0/s/697901682895/scratchpad/apr/mix'); os.makedirs(WORK, exist_ok=True)
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); G = {g['id']: g for g in TM['groups']}
def gs(i): return G[i]['start']
def wk(i, sub, n=0):
    for w in G[i]['words']:
        if sub in w[0]:
            if n == 0: return w[1]
            n -= 1
    return G[i]['start']
v, vsr = sf.read(A + '/voice.wav'); v = v if v.ndim == 1 else v.mean(1); v = resample_poly(v, SR, vsr).astype('float32'); voice = np.zeros(N, 'float32'); voice[:min(N, len(v))] = v[:N]
rng = np.random.default_rng(24)
UI = '/home/user/video-generator/assets/sfx/uisfx/sounds/'
def smp(rel, gain=1.0, maxd=1.6):
    # real CC0 UI sample (assets/sfx/uisfx), decoded to mono float at SR; credit: see audio/CREDITS.md
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', UI + rel, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    x = np.frombuffer(r, dtype='float32').copy(); x = x[:int(maxd * SR)]; x = x / (np.abs(x).max() + 1e-9) * gain
    fade = np.minimum(1, np.arange(len(x)) / (.004 * SR)) * np.minimum(1, (len(x) - np.arange(len(x))) / (.03 * SR)); return (x * fade).astype('float32')
def env(x, ms): return np.sqrt(np.maximum(0, uniform_filter1d(x * x, int(SR * ms / 1000))))
def add(buf, t0, x, g=1.0):
    i = int(t0 * SR); j = min(N, i + len(x))
    if i < N and j > i: buf[i:j] += x[:j - i] * g
def tone(f, d, atk=.01, rel=.2, harm=(1,), kind='sin'):
    t = np.arange(int(d * SR)) / SR; y = sum(np.sin(2 * np.pi * f * (k + 1) * t + k) / (k + 1) ** 1.3 for k in harm); e = np.minimum(1, t / atk) * np.exp(-t / max(rel, .01)); return (y * e).astype('float32')
def noise(d, lo, hi, order=2):
    x = rng.standard_normal(int(d * SR)).astype('float32'); sos = butter(order, [lo / (SR / 2), hi / (SR / 2)], 'band', output='sos'); return sosfilt(sos, x).astype('float32')
def swell(d, lo, hi, peak=.5):
    x = noise(d, lo, hi); t = np.linspace(0, 1, len(x)); return (x * np.sin(np.pi * t ** peak) ** 2).astype('float32')
mus = np.zeros(N, 'float32'); sfx = np.zeros(N, 'float32'); t = np.arange(N) / SR; SFXG = float(os.environ.get('SFXG', '.35'))
# ---- bed: drone D2 + open-fifth pad that opens up as acts arrive ----
acts = [(0, 'g1'), (gs('g2'), 'g2'), (gs('g3'), 'g3'), (gs('g5'), 'g5'), (gs('g7'), 'g7'), (gs('g9'), 'g9'), (gs('g11'), 'g11'), (57, 'end')]
base = 73.42   # D2
drone = (np.sin(2 * np.pi * base * t) + .5 * np.sin(2 * np.pi * base * 2.003 * t) + .25 * np.sin(2 * np.pi * base * 3.01 * t)) * (.8 + .2 * np.sin(2 * np.pi * .08 * t)); mus += drone * .22
chords = {'g1': (1, 1.5), 'g2': (1, 1.5, 2), 'g3': (1, 1.5, 2, 2.25), 'g5': (1.19, 1.78, 2.38, 3), 'g7': (1, 1.5, 2, 2.25), 'g9': (1.12, 1.68, 2.24, 3.36), 'g11': (1, 1.5, 2, 3), 'end': (1, 1.5, 2, 2.5, 3)}
musR = np.zeros(N, 'float32')
for i, (a0, k) in enumerate(acts):
    a1 = acts[i + 1][0] if i + 1 < len(acts) else DUR; d = a1 - a0 + 1.4; tt = np.arange(int(d * SR)) / SR
    e = np.minimum(1, tt / (1.2 * SR / SR)) * np.minimum(1, (d - tt) / 1.2)
    for j, r in enumerate(chords[k]):
        f = base * 2 * r
        yl = (np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * f * 1.004 * tt)).astype('float32'); yr = (np.sin(2 * np.pi * f * 1.003 * tt + 1.1) + .4 * np.sin(2 * np.pi * f * .997 * tt)).astype('float32')
        add(mus, a0 - .6 if a0 > 0 else 0, yl * e.astype('float32'), .075 / (1 + j * .3)); add(musR, a0 - .6 if a0 > 0 else 0, yr * e.astype('float32'), .075 / (1 + j * .3))
musR += drone * .22
# ---- groove under the whole film (kept OUT of the voice band: kick/bass < 150 Hz, hats > 6 kHz): 96 bpm, bass pluck + kick + shaker, so it reads as a music track ----
beat = 60 / 96.; gL = np.zeros(N, 'float32'); gR = np.zeros(N, 'float32'); hL = np.zeros(N, 'float32'); hR = np.zeros(N, 'float32')
def lpf(x, f): return sosfilt(butter(2, f / (SR / 2), output='sos'), x).astype('float32')
def hpf(x, f): return sosfilt(butter(2, f / (SR / 2), btype='high', output='sos'), x).astype('float32')
def kick(): tt = np.arange(int(.32 * SR)) / SR; return (np.sin(2 * np.pi * (52 + 70 * np.exp(-tt * 28)) * tt) * np.exp(-tt * 9)).astype('float32')
def pluck(f): tt = np.arange(int(.5 * SR)) / SR; return lpf(((np.sin(2 * np.pi * f * tt) + .35 * np.sin(2 * np.pi * 2 * f * tt)) * np.exp(-tt * 6.5)).astype('float32'), 220)
def bellhi(f): tt = np.arange(int(.35 * SR)) / SR; return hpf((np.sin(2 * np.pi * f * tt) * np.exp(-tt * 14)).astype('float32'), 3800)
def hatx(d=.07): return hpf(noise(d, 6000, 15000, 1) * np.exp(-np.arange(int(d * SR)) / SR * 55).astype('float32'), 6000)
roots = {'g1': 1, 'g2': 1, 'g3': 1, 'g5': 1.189, 'g7': 1, 'g9': 1.122, 'g11': 1, 'end': 1}; BASSP = [0, None, 0, None, 1.5, None, 1.333, None]
def act_k(t):
    k = acts[0][1]
    for a0, kk in acts:
        if t >= a0: k = kk
    return k
bi = 0
for q in np.arange(0, 58.5, beat / 2):
    k = act_k(q); r = roots[k] * (1 if bi % 8 not in (4,) else 1)
    if bi % 4 == 0: x = kick(); add(gL, q, x, .55); add(gR, q, x, .55)
    pat = BASSP[bi % 8]
    if pat is not None: x = pluck(base * r * pat); add(gL, q, x, .5); add(gR, q, x, .5)
    if bi % 2 == 1: x = hatx(.07 if bi % 4 == 1 else .11); pn = (-.4 if (bi // 2) % 2 else .4); add(hL, q, x, .16 * (1 + pn)); add(hR, q, x, .16 * (1 - pn))
    if bi % 8 in (2, 6): x = bellhi(base * 8 * (1, 1.5, 1.333, 2)[(bi // 8) % 4]); add(hL, q + .02, x, .06); add(hR, q + .03, x, .06)
    bi += 1
# glass pings on each cut + a quiet pulse (pencil ticks) 
for i, g in enumerate(['g2', 'g3', 'g4', 'g5', 'g6', 'g7', 'g8', 'g9', 'g10', 'g11', 'g12']):
    add(sfx, gs(g) - .02, smp('glass/checkpoint.mp3' if i % 2 else 'glass/check.mp3', 1.0, 1.2), .22); add(sfx, gs(g), swell(.35, 600, 3000, .35), .12)
pass
# ---- event SFX ----
a = gs('g2'); add(sfx, a + .8, swell(3.4, 40, 400, .8), .85); add(sfx, a + 1.6, swell(5.0, 80, 2200, 1.0), .45)                      # engines ignite, lift-off roar
add(sfx, gs('g3') + 3.4, smp('mechanical/close.mp3', 1.0, .8), .7); add(sfx, gs('g3') + 3.4, tone(110, .6, .001, .1, (1, 2)), .25)                   # docking clunk
a = gs('g4'); add(sfx, a + .1, noise(.8, 800, 6000), .1); add(sfx, a + .1, swell(1.0, 1200, 9000, .4), .08)                              # tv static
tA = wk('g5', 'अच्छा'); add(sfx, tA, tone(70, .7, .001, .16, (1, 2)), .8); add(sfx, tA, smp('cinematic/blocked.mp3', 1.0, 1.0), .6)                         # stamp thud
a = gs('g6'); [add(sfx, wk('g6', '190') - .8 + k * .12, tone(2400, .03, .0005, .012), .06) for k in range(8)]                              # clock ticks
a = gs('g7'); t1 = wk('g7', 'लगे') + .2
for k in range(0, 14, 2): add(sfx, a + .5 + k / 14 * (t1 - a - .85), smp('mechanical/check.mp3', 1.0, .25), .30)                                                 # page flips
a = gs('g9'); add(sfx, a + .3, swell(4.0, 300, 5000, 1.4), .22)                                                                             # sunrise swell
a = gs('g10'); add(sfx, a + .2, swell(2.2, 200, 4000, .6), .16)                                                                             # searchlights sweep
a = gs('g11'); add(sfx, a + .4, np.sin(2 * np.pi * np.cumsum(np.linspace(500, 2100, int((ge := (gs('g12') - a - 1.0)) * SR))) / SR).astype('float32') * .02, 1.0)   # satellite-pass glide
for k, w in enumerate(['लाइक', 'शेयर', 'सब्सक्राइब']):
    try: add(sfx, wk('g12', w), smp('glass/badge.mp3', 1.0, .6), .25)
    except Exception: pass
add(sfx, 57.0, smp('glass/achievement.mp3', 1.0, 2.4), .45); add(sfx, 58.0, smp('glass/badge.mp3', 1.0, .8), .22); add(sfx, 58.7, smp('glass/check.mp3', 1.0, .8), .22); add(sfx, 59.3, smp('glass/checkpoint.mp3', 1.0, .7), .22)
# ---- duck + carve ----
ve = env(voice, 40); ve = ve / (np.percentile(ve, 99) + 1e-6); vad = np.clip((ve - .015) / .05, 0, 1); vad = maximum_filter1d(vad, int(.18 * SR))
dm = 1 - .90 * uniform_filter1d(maximum_filter1d(vad, int(.35 * SR)), int(.25 * SR))      # pads + SFX: ducked hard under the voice
dg = 1 - float(os.environ.get('DG', '.93')) * uniform_filter1d(maximum_filter1d(vad, int(.12 * SR)), int(.10 * SR))      # groove (outside the voice band): ducked 7 dB
sos = butter(2, [1200 / (SR / 2), 4500 / (SR / 2)], 'band', output='sos'); carve = sosfilt(sos, mus + sfx).astype('float32')
MUSG = float(os.environ.get('MUS', '.3')); GRV = float(os.environ.get('GRV', '.6'))
midL = (mus + sfx * SFXG - .45 * carve * (vad > .2)) * dm; midR = (musR + sfx * SFXG * .97 - .45 * carve * (vad > .2)) * dm
dh = 1 - float(os.environ.get('DH', '.6')) * uniform_filter1d(maximum_filter1d(vad, int(.12 * SR)), int(.10 * SR))
bedL = (midL + gL * dg * GRV + hL * dh) * MUSG; bedR = (midR + gR * dg * GRV + hR * dh) * MUSG
bed = .5 * (bedL + bedR); vbal = float(os.environ.get('VBAL', '0.55'))
outL = np.tanh((voice * vbal + bedL) * 1.15) / 1.15; outR = np.tanh((voice * vbal + bedR) * 1.15) / 1.15
mix = .5 * (outL + outR)
sf.write(WORK + '/premix.wav', np.stack([outL, outR], 1), SR)
sp = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', WORK + '/premix.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
m = json.loads(sp[sp.rindex('{'):sp.rindex('}') + 1])
af = f"loudnorm=I=-14:TP=-1.2:LRA=9:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,atrim=0:{DUR},apad,atrim=0:{DUR}"
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', WORK + '/premix.wav', '-af', af, '-ar', '48000', '-ac', '2', WORK + '/final.wav'], check=True)
fa, _ = sf.read(WORK + '/final.wav'); sf.write(A + '/final.wav', fa, SR)
# ---- voice over rest on voiced 250 ms windows ----
fv = env(voice * vbal, 250) ; rest = env(bed, 250); on = ve > .12; idx = np.where(on)[0][::int(SR * .125)]
ratio = 20 * np.log10((fv[idx] + 1e-9) / (rest[idx] + 1e-9)); worst=sorted(zip(ratio, idx/SR))[:8]; rep = dict(worst=[(round(float(r),1),round(float(t0),2)) for r,t0 in worst], voice_over_rest_db=dict(median=round(float(np.median(ratio)), 1), p10=round(float(np.percentile(ratio, 10)), 1), min=round(float(ratio.min()), 1), n=int(len(ratio))), loudnorm_measured_in=m['input_i'])
if os.environ.get('DBG'):
    for _t in (1.84, 3.91, 12.79, 24.93, 40.91, 44.31):
        i0 = int(_t * SR); sl = slice(i0, i0 + int(.25 * SR)); f = lambda x: round(float(20 * np.log10(np.sqrt(np.mean(x[sl] ** 2)) + 1e-9)), 1)
        print('DBG', _t, 'voice', f(voice * vbal), 'padL', f(midL), 'groove', f(gL * dg * GRV * MUSG), 'hats', f(hL * dh * MUSG), 'sfx', f(sfx * SFXG * dm * MUSG))
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
if PAGE != '-':
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), '-movflags', '+faststart', OUT], check=True); print('done', OUT)
