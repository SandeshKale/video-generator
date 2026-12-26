#!/usr/bin/env python3
"""Mix: cloned voice + A-minor club pulse (layers join as the wave travels) + clock ticks + bell per pin + hollow tone + end sting, voice-activity ducking, 2-pass loudnorm -14 LUFS, stereo, mux onto page render.
usage: python3 tools/mix.py out/page.mp4 reel.mp4"""
import os, sys, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE, OUT = sys.argv[1], sys.argv[2]
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); G = {g['id']: g for g in TM['groups']}
def load(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR:
        from scipy.signal import resample_poly; x = resample_poly(x, SR, sr)
    return x.astype('float32')
voice = np.zeros(N, 'float32'); v = load(A + '/voice.wav'); voice[:min(N, len(v))] = v[:N]
def put(b, x, t, g=1.0):
    i = max(0, int(t * SR)); j = min(len(b), i + len(x))
    if i < len(b): b[i:j] += x[:j - i] * g
tt = np.arange(N) / SR
music = np.zeros(N, 'float32'); sfx = np.zeros(N, 'float32')
def CW(g, sub):
    for w in G[g]['words']:
        if sub in w[0]: return w[1]
    return G[g]['words'][0][1]
def midi(m): return 440 * 2 ** ((m - 69) / 12)
# music: A-minor club pulse at 120 BPM (A m - F - C - G). Layers join as the wave travels: kick+bass from 0, hats at g2, pad at g3, arp at g5 (India), lift at g9.
BPM = 120; beat = 60 / BPM
def kick():
    n = int(.28 * SR); x = np.arange(n) / SR; f = 50 + 90 * np.exp(-x / .035); ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) * np.exp(-x / .11)).astype('float32')
def hat():
    n = int(.05 * SR); x = np.arange(n) / SR; z = np.random.RandomState(3).randn(n) * np.exp(-x / .012); return sosfilt(butter(2, 6000, 'hp', fs=SR, output='sos'), z).astype('float32')
def pluck(f, d=.8):
    n = int(d * SR); x = np.arange(n) / SR; y = (np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * 2 * f * x) * np.exp(-x / .2)) * np.exp(-x / .3); y[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return y.astype('float32')
CH = [(45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 59, 62])]
sc = [0, 3, 5, 7, 10]
kk = kick(); hh = hat(); t = 0.0; bar = 0
T_hat = G['g2']['start']; T_pad = G['g3']['start']; T_arp = G['g5']['start']; T_lift = G['g9']['start']
while t < DUR:
    root, tri = CH[bar % 4]
    for b in range(4):
        put(music, kk, t + b * beat, .55 if t + b * beat < T_lift else .7)
        if t + b * beat >= T_hat: put(music, hh, t + b * beat + beat / 2, .16)
    n = int(4 * beat * SR); x = np.arange(n) / SR
    bass = np.sin(2 * np.pi * midi(root) * x) * (np.sin(2 * np.pi * 2 * x / beat * .5) * .25 + .75) * np.minimum(1, x / .05) * np.minimum(1, (4 * beat - x) / .1)
    put(music, bass.astype('float32'), t, .30)
    if t >= T_pad - .1:
        padw = sum(np.sin(2 * np.pi * midi(m) * x) for m in tri) * np.minimum(1, x / .6) * np.minimum(1, (4 * beat - x) / .6) * .08; put(music, padw.astype('float32'), t, 1.0)
    if t >= T_arp - .1:
        for k in range(8):
            note = 69 + sc[([0, 1, 2, 3, 4, 3, 2, 1][k] + bar) % 5] + (12 if k % 4 == 3 else 0); put(music, pluck(midi(note)), t + k * beat / 2, .09)
    t += 4 * beat; bar += 1
def bell(f, d=1.2):
    n = int(d * SR); x = np.arange(n) / SR; return (np.sin(2 * np.pi * f * x) * np.exp(-x / .5) + .4 * np.sin(2 * np.pi * 2.76 * f * x) * np.exp(-x / .25)).astype('float32')
def tick():
    n = int(.03 * SR); return (np.sin(2 * np.pi * 1800 * np.arange(n) / SR) * np.hanning(n)).astype('float32')
# clock ticks under the hour counter (g1), then a bell on every pin
k = 0.2
while k < G['g1']['end']: put(sfx, tick(), k, .20); k += .25
ARR = [(CW('g2', 'किरिटिमाटी'), 523), (CW('g3', 'चैथम'), 587), (CW('g3', 'ऑकलैंड'), 659), (CW('g4', 'सिडनी'), 698), (CW('g4', 'टोक्यो'), 784), (CW('g5', 'हमारी'), 880), (CW('g6', 'लंदन'), 784), (CW('g6', 'न्यूयॉर्क'), 698), (CW('g7', 'अमेरिकन'), 587)]
for tw, f in ARR: put(sfx, bell(f, 1.4), tw, .32)
put(sfx, bell(880, 2.0) + bell(1320, 2.0), CW('g5', 'हमारी') + .12, .22)      # India: brighter double bell
hol = (np.sin(2 * np.pi * 110 * np.arange(int(1.6 * SR)) / SR) * np.exp(-np.arange(int(1.6 * SR)) / SR / .8)).astype('float32'); put(sfx, hol, CW('g7', 'बेकर'), .45)   # hollow low tone: nobody lives here
put(sfx, bell(523, 2.0) + bell(784, 2.0) + bell(1047, 2.0), CW('g9', 'पचास'), .30)
e = G['g11']['end'] + .15; put(sfx, bell(392, 3.5) + bell(587, 3.5) + bell(784, 3.5) + bell(1175, 3.5), e, 1.6)
# duck under voice with look-ahead
env = np.sqrt(np.maximum(0, uniform_filter1d(voice ** 2, int(.12 * SR)))); act = (env > .01).astype('float32'); duck = 1 - .55 * np.maximum.reduce([np.roll(uniform_filter1d(act, int(.25 * SR)), -int(.08 * SR)), uniform_filter1d(act, int(.25 * SR))])
duck2 = 1 - .65 * uniform_filter1d(act, int(.3 * SR)); bed = music * duck * .075 + sfx * duck2 * .13
for t in (0, ): pass
bed = bed * (1 + 3.0 * np.clip((tt - (G['g11']['end'])) / .5, 0, 1)).astype('float32') * np.minimum(1, tt / .3) * np.minimum(1, (DUR - tt) / .8)
mix = voice * 1.0 + bed; mix = np.tanh(mix * .9) / .9
stereo = np.stack([mix, np.roll(mix, int(.0004 * SR))], 1).astype('float32')
sf.write(A + '/pre.wav', stereo, SR)
def ln(extra=''):
    return subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', A + '/pre.wav', '-af', 'loudnorm=I=-14:TP=-1.8:LRA=9:print_format=json' + extra, '-f', 'null', '-'], capture_output=True, text=True).stderr
o = ln(); j = json.loads(o[o.rfind('{'):o.rfind('}') + 1])
af = f"loudnorm=I=-14:TP=-1.8:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', A + '/pre.wav', '-af', af, '-ar', '48000', A + '/final.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-t', '60', '-movflags', '+faststart', OUT], check=True)
# voice-over-rest on voiced 250 ms windows
vv = voice; rest = bed
win = int(.25 * SR); r = []
for i in range(0, N - win, win):
    a = vv[i:i + win]; b = rest[i:i + win]
    if np.sqrt(np.mean(a ** 2)) > .02: r.append(20 * np.log10(np.sqrt(np.mean(a ** 2)) / (np.sqrt(np.mean(b ** 2)) + 1e-9)))
r = np.array(r); json.dump(dict(median=float(np.median(r)), p10=float(np.percentile(r, 10)), min=float(r.min()), n=len(r)), open(A + '/mix-report.json', 'w')); print('voice over rest dB', json.load(open(A + '/mix-report.json')))
print('done', OUT)
