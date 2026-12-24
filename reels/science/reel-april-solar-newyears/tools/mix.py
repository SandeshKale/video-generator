#!/usr/bin/env python3
"""Mix: cloned voice + drone pad + soft pulse (from g4) + chips bells + strip ticks + end sting, voice-activity ducking, 2-pass loudnorm -14 LUFS, stereo, mux onto page render.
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
# music: Bhoopali-style pentatonic (D E F# A B) arpeggio over a 4-chord loop + soft pad + sub, continuous 0..end (ducked under VO, never stopped)
BPM = 96; beat = 60 / BPM; sc = [0, 2, 4, 7, 9]
def midi(m): return 440 * 2 ** ((m - 69) / 12)
def pluck(f, d=.9, g=1.0):
    n = int(d * SR); x = np.arange(n) / SR; y = (np.sin(2 * np.pi * f * x) + .45 * np.sin(2 * np.pi * 2 * f * x) * np.exp(-x / .25) + .2 * np.sin(2 * np.pi * 3 * f * x) * np.exp(-x / .12)) * np.exp(-x / .35)
    y[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return (y * g).astype('float32')
CH = [(50, [62, 66, 69]), (47, [59, 62, 66]), (55, [59, 62, 67]), (57, [61, 64, 69])]   # D, Bm, G, A
t = 0.0; bar = 0
while t < DUR:
    root, tri = CH[bar % 4]
    for m in tri + [tri[0] + 12, tri[1] + 12]: pass
    n = int(4 * beat * SR); x = np.arange(n) / SR; padw = sum(np.sin(2 * np.pi * midi(m) * x) for m in tri) * np.minimum(1, x / .8) * np.minimum(1, (4 * beat - x) / .8) * .10
    put(music, padw.astype('float32'), t, 1.0)
    put(music, (np.sin(2 * np.pi * midi(root - 12) * x) * np.minimum(1, x / .1) * np.minimum(1, (4 * beat - x) / .3) * .5).astype('float32'), t, 1.0)
    for k in range(8):
        pat = [0, 1, 2, 3, 2, 1, 2, 4][k]; note = 62 + 12 * (1 if k % 4 == 3 else 0) + sc[(pat + bar) % 5]
        put(music, pluck(midi(note)), t + k * beat / 2, .15 if k % 4 == 0 else .07)
    t += 4 * beat; bar += 1
music = music.astype('float32')
def bell(f, d=1.2):
    n = int(d * SR); x = np.arange(n) / SR; return (np.sin(2 * np.pi * f * x) * np.exp(-x / .5) + .4 * np.sin(2 * np.pi * 2.76 * f * x) * np.exp(-x / .25)).astype('float32')
words = G['g2']['words']
for k, tw in enumerate([w[1] for w in words if any(w[0].startswith(p) for p in ('पंजाब', 'तमिल', 'केरल', 'बंगाल', 'असम'))][:5]): put(sfx, bell(660 + 90 * k), tw, .35)
for t0 in (G['g5']['start'] + 2.0, G['g4b']['start'] + .2): put(sfx, bell(880), t0, .3)
for k in range(5): put(sfx, (np.sin(2 * np.pi * 1400 * np.arange(int(.03 * SR)) / SR) * np.hanning(int(.03 * SR))).astype('float32'), G['g7']['start'] + .6 + k * .5, .12)
put(sfx, bell(523, 2.0) + bell(784, 2.0), G['g11']['start'], .3)
e = G['g12']['end'] + .15; put(sfx, bell(392, 3.5) + bell(587, 3.5) + bell(784, 3.5) + bell(1175, 3.5), e, 1.6)
# duck under voice with look-ahead
env = np.sqrt(np.maximum(0, uniform_filter1d(voice ** 2, int(.12 * SR)))); act = (env > .01).astype('float32'); duck = 1 - .55 * np.maximum.reduce([np.roll(uniform_filter1d(act, int(.25 * SR)), -int(.08 * SR)), uniform_filter1d(act, int(.25 * SR))])
bed = music * duck * .06 + sfx * .13
for t in (0, ): pass
bed = bed * (1 + 3.0 * np.clip((tt - (G['g12']['end'])) / .5, 0, 1)).astype('float32') * np.minimum(1, tt / .3) * np.minimum(1, (DUR - tt) / .8)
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
