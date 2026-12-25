#!/usr/bin/env python3
"""Mix for "एक दिन पहले" (Bhagat Singh, Shaheed Diwas): cloned voice (audio/voice.wav) + a restrained code-made score (low drone, slow open-fifth pad, sparse bell) + SFX keyed to the page's cue words,
ducked under the voice, 2-pass loudnorm -14 LUFS / TP <= -1.0, stereo, exactly 60.00 s, muxed onto the page render.
Score: low drone + slow open-fifth pad that gains a voice per act (launch / station / answer / calendar / orbit / next), glass pings on cuts, drafting-pencil ticks.
usage: python3 tools/mix.py <page.mp4|-> [out.mp4]       Not auditioned by ear: only measured."""
import os, sys, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d, maximum_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE = sys.argv[1] if len(sys.argv) > 1 else '-'; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
WORK = os.environ.get('WORK', '/tmp/claude-0/s/697901682895/scratchpad/bhagat/mix'); os.makedirs(WORK, exist_ok=True)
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
def lpf(x, f): return sosfilt(butter(2, f / (SR / 2), output='sos'), x).astype('float32')
def hpf(x, f): return sosfilt(butter(2, f / (SR / 2), btype='high', output='sos'), x).astype('float32')
def vs(i, sub, n=0):
    try: return wk(i, sub, n)
    except Exception: return gs(i)
# ---- bed: low D drone + slow open-fifth pad that opens with the story, a sparse bell, a soft pulse in the clock act. No groove: the topic is solemn. ----
base = 73.42
drone = (np.sin(2 * np.pi * base * t) + .5 * np.sin(2 * np.pi * base * 2.003 * t) + .25 * np.sin(2 * np.pi * base * 3.01 * t)) * (.8 + .2 * np.sin(2 * np.pi * .07 * t)); mus += drone * .24
acts = [(0, (1, 1.5)), (gs('v3'), (1, 1.5, 2)), (gs('v5'), (1, 1.5, 2, 2.25)), (gs('v7'), (1.19, 1.78, 2.38)), (gs('v11'), (1, 1.5, 2, 3)), (gs('v13'), (1.12, 1.68, 2.24, 3.36)), (gs('v14'), (1, 1.5, 2, 3)), (gs('v17'), (1, 1.5, 2, 2.5, 3))]
musR = np.zeros(N, 'float32')
for i, (a0, ch) in enumerate(acts):
    a1 = acts[i + 1][0] if i + 1 < len(acts) else DUR; d = a1 - a0 + 1.6; tt = np.arange(int(d * SR)) / SR
    e = np.minimum(1, tt / 1.4) * np.minimum(1, (d - tt) / 1.4)
    for j, r in enumerate(ch):
        f = base * 2 * r
        yl = (np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * f * 1.004 * tt)).astype('float32'); yr = (np.sin(2 * np.pi * f * 1.003 * tt + 1.1) + .4 * np.sin(2 * np.pi * f * .997 * tt)).astype('float32')
        add(mus, max(0, a0 - .7), yl * e.astype('float32'), .08 / (1 + j * .3)); add(musR, max(0, a0 - .7), yr * e.astype('float32'), .08 / (1 + j * .3))
musR += drone * .24
def bell(f, d=1.6):
    tt = np.arange(int(d * SR)) / SR; return ((np.sin(2 * np.pi * f * tt) + .45 * np.sin(2 * np.pi * f * 2.76 * tt) + .2 * np.sin(2 * np.pi * f * 5.4 * tt)) * np.exp(-tt * 2.6)).astype('float32')
for k, a0 in enumerate(np.arange(1.0, 52.0, 6.2)): add(mus, a0, bell(base * 8 * (1, 1.5, 1.333, 1.125)[k % 4]), .035); add(musR, a0 + .05, bell(base * 8 * (1, 1.5, 1.333, 1.125)[k % 4]), .035)
# ---- event SFX (all keyed to the same word cues as the page) ----
gL = np.zeros(N, 'float32'); gR = np.zeros(N, 'float32'); hL = np.zeros(N, 'float32'); hR = np.zeros(N, 'float32')
def thud(f=62, d=.5): tt = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * (f + 40 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 9)).astype('float32')
tA = vs('v1', '24'); add(sfx, tA, smp('cinematic/blocked.mp3', 1.0, .9), .5); add(sfx, tA, thud(), .6)                           # 24 struck
tB = vs('v2', 'दिन'); add(sfx, tB - .05, thud(55, .7), .9); add(sfx, tB, smp('glass/achievement.mp3', 1.0, 1.8), .45)             # 23 lands
for g in ['v3', 'v5', 'v7', 'v9', 'v11', 'v12', 'v13', 'v14', 'v15', 'v16', 'v17']: add(sfx, gs(g) - .04, swell(.5, 300, 2600, .4), .10)  # soft air at each beat
for k, w in enumerate(['भगत', 'राजगुरु', 'सुखदेव']): add(sfx, vs('v3', w) if w != 'भगत' else gs('v3') + .05, smp('mechanical/check.mp3', 1.0, .3), .22)   # name cards
a = gs('v5'); t1 = vs('v6', 'दिन'); [add(sfx, a + .6 + k * (t1 - a - .6) / 22, tone(1800 + 40 * k, .02, .0005, .01), .05) for k in range(22)]    # odometer ticks
tC = vs('v7', 'धमाका'); add(sfx, tC, thud(48, .8), .55); add(sfx, tC, swell(.9, 120, 3000, .25), .25)                           # blast, muted
for k in range(11): add(sfx, gs('v9') + 2.4 + k * .32, smp('mechanical/check.mp3', 1.0, .12), .13)                              # typewriter-like ticks under the quote
tD = vs('v11', 'गिरफ'); add(sfx, tD, smp('cinematic/blocked.mp3', 1.0, 1.0), .55); add(sfx, tD, thud(), .55)                    # arrest stamp
a = gs('v12'); [add(sfx, a + 1.0 + k * .045, tone(1500, .015, .0005, .008), .035) for k in range(40)]                              # 116 cells filling
a = gs('v13'); [add(sfx, a + .6 + k * .5, tone(2300, .03, .0005, .012), .05) for k in range(int((G['v13']['end'] - a - .8) / .5))]    # clock ticks
tE = vs('v14', 'दिन'); add(sfx, tE - .03, thud(58, .7), .8); add(sfx, tE, smp('glass/check.mp3', 1.0, 1.2), .4)                  # payoff sheet
a = gs('v15'); add(sfx, a + .1, swell(2.0, 200, 3000, .6), .15)                                                                  # year counter swell
a = gs('v16'); [add(sfx, a + 1.0 + k * .09, tone(2600, .012, .0003, .005), .03) for k in range(11)]                              # typing the tribute word
for w in ['लाइक', 'शेयर', 'सब्सक्राइब']: add(sfx, vs('v17', w), smp('glass/badge.mp3', 1.0, .6), .25)
add(sfx, 55.75, smp('glass/achievement.mp3', 1.0, 2.4), .4); add(sfx, 56.9, smp('glass/badge.mp3', 1.0, .8), .2); add(sfx, 57.7, smp('glass/checkpoint.mp3', 1.0, .7), .2)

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
