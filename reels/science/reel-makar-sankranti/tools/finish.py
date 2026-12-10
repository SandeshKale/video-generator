#!/usr/bin/env python3
"""Mix for RAPP-8: cloned voice (audio/voice.wav) + a synth "grid hum" score (pulsing bass + plucked arp that gains a voice per act)
+ earshot SFX on picture moments, ducked under the voice (voice-activity duck + 1.2-4.5 kHz carve), 2-pass loudnorm -14 LUFS / -1.2 dBTP, stereo;
then mux onto the page render at exactly 60.00 s, 30 fps, CRF 18, +faststart.
usage: python3 tools/finish.py <page.mp4> [out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, lfilter
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
WORK = os.environ.get('WORK', '/tmp/claude-0/s/697901682895/scratchpad/mix'); os.makedirs(WORK, exist_ok=True)
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); G = {g['id']: g for g in TM['groups']}
def wt(g, i): w = G[g]['words']; return w[max(0, min(len(w) - 1, i))][1]
def load(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR:
        from scipy.signal import resample_poly; x = resample_poly(x, SR, sr)
    return x.astype('float32')
def put(buf, x, t, g=1.0):
    i = max(0, int(t * SR)); j = min(len(buf), i + len(x))
    if i < len(buf): buf[i:j] += x[:j - i] * g
def n1(x): return x / (np.abs(x).max() + 1e-9)
def band(x, lo, hi): return sosfilt(butter(2, [lo / (SR / 2), hi / (SR / 2)], btype='band', output='sos'), x).astype('float32')
def lp(x, f): return sosfilt(butter(2, f / (SR / 2), output='sos'), x).astype('float32')
voice = np.zeros(N, 'float32'); v = load(A + '/voice.wav'); voice[:min(N, len(v))] = v[:N]
def compress(x, thr_db=-26.0, ratio=3.5, att=.008, rel=.09):
    e = np.sqrt(np.maximum(lfilter([1 - np.exp(-1 / (att * SR))], [1, -np.exp(-1 / (att * SR))], x * x), 1e-12))
    er = np.sqrt(np.maximum(lfilter([1 - np.exp(-1 / (rel * SR))], [1, -np.exp(-1 / (rel * SR))], x * x), 1e-12)); e = np.maximum(e, er)
    ref = np.abs(x).max(); lv = 20 * np.log10(e / ref); g = np.where(lv > thr_db, (thr_db - lv) * (1 - 1 / ratio), 0.0)
    return (x * 10 ** (g / 20)).astype('float32')
voice = compress(voice); voice *= .89 / (np.abs(voice).max() + 1e-9)
# ---- score: D minor-ish, 100 BPM; bass pulse from 0, arp from the name, pad from the maths, bell motif at the reveal ----
BPM = 100; beat = 60 / BPM
def pluck(f, d=.6, g=1.0):
    n = int(d * SR); t = np.arange(n) / SR; y = (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t) + .15 * np.sin(6 * np.pi * f * t)) * np.exp(-t / .16)
    y[:96] *= np.linspace(0, 1, 96); return (y * g).astype('float32')
def bass(f, d):
    n = int(d * SR); t = np.arange(n) / SR; y = np.tanh(1.6 * (np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t))) * np.minimum(1, t / .02) * np.exp(-t / .22); return y.astype('float32')
def pad(f, d, g=.3):
    n = int(d * SR); t = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * k * (1 + .002 * k) * t + k) / k for k in (1, 2, 3, 4)); env = np.minimum(1, t / 1.0) * np.minimum(1, (d - t) / 1.0); return (y * env * g / 3).astype('float32')
rng = np.random.default_rng(7)
def hat():
    n = int(.05 * SR); return (band(rng.standard_normal(n).astype('float32'), 6000, 12000) * np.exp(-np.arange(n) / SR / .012)).astype('float32')
def kick():
    n = int(.35 * SR); t = np.arange(n) / SR; f = 50 + 70 * np.exp(-t / .04); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .16)).astype('float32')
CH = [[73.42, 146.83, 220.0, 293.66, 349.23], [58.27, 116.54, 174.61, 233.08, 293.66], [65.41, 130.81, 196.0, 261.63, 329.63], [55.0, 110.0, 164.81, 220.0, 277.18]]  # Dm Bb C A
music = np.zeros(N, 'float32'); musL = np.zeros(N, 'float32'); musR = np.zeros(N, 'float32'); hk = hat(); kk = kick()
t_arp = G['g2']['start']; t_pad = G['g6']['start']; t_drop = G['g8']['start']; t_end = G['g10']['start']
k = 0; t = 0.0
while t < DUR - .1:
    bar = int(t / (beat * 4)); ch = CH[bar % 4]
    put(music, bass(ch[0], beat * .9), t, .30 if t < t_drop else .36); put(music, bass(ch[0] / 2, beat * .95), t, .16)
    if k % 2 == 1: put(music, hk, t, .07)
    if t >= t_arp - .01:
        pat = [1, 3, 2, 4, 3, 2, 4, 3]
        for h in (0, .5):
            bus = musL if (2 * k + int(h * 2)) % 2 == 0 else musR; put(bus, pluck(ch[pat[(2 * k + int(h * 2)) % 8]] * 2, .5, .13), t + h * beat); put(musR if bus is musL else musL, pluck(ch[pat[(2 * k + int(h * 2)) % 8]] * 2, .5, .015), t + h * beat + .019)
    if t >= G['g4']['start'] and k % 4 == 0: put(music, kk, t, .32)
    k += 1; t += beat
for bar in range(int(DUR / (beat * 4)) + 1):
    t0 = bar * beat * 4
    if t0 >= t_pad - beat * 4: ch = CH[bar % 4]; put(musL, pad(ch[2] * 1.003, beat * 4 + .8, .25), t0, .5); put(musR, pad(ch[2] * .997, beat * 4 + .8, .25), t0, .5); put(musL, pad(ch[3] * .997, beat * 4 + .8, .25), t0, .35); put(musR, pad(ch[3] * 1.003, beat * 4 + .8, .25), t0, .35)
# 0.35 s hole before the answer, then the reveal motif
hole = int(wt('g8', 4) * SR); music[hole - int(.35 * SR):hole] *= np.linspace(1, .15, int(.35 * SR))
for i, f in enumerate((587.33, 698.46, 880.0)): put(musL if i % 2 == 0 else musR, pluck(f, 1.2, .3), wt('g8', 6) + i * .12)
music[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))
musL += music; musR += music
musL[-int(.04 * SR):] *= np.linspace(1, 0, int(.04 * SR)); musR[-int(.04 * SR):] *= np.linspace(1, 0, int(.04 * SR))
def subhit(d=1.4):
    n = int(d * SR); t = np.arange(n) / SR; f = 44 + 40 * np.exp(-t / .05); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .5)).astype('float32')
TH = DUR - .95
for f in (146.83, 220.0, 293.66, 440.0, 587.33): put(musL, pluck(f, .9, .7), TH); put(musR, pluck(f * 1.004, .9, .7), TH + .008)
put(music, subhit(), TH, 2.2); put(music, kk, TH, 1.0)
fx = {f[:-4]: n1(load(f'{A}/sfx/{f}')) for f in os.listdir(A + '/sfx') if f.endswith('.wav')}
sfx = np.zeros(N, 'float32')
put(sfx, fx['switch_big'], 0.0, .45)                                         # frame 0: the big switch closes, the meter starts running
put(sfx, fx['success'], 6.857, .35)                                          # the meter fills one home's year at 6.86 s
put(sfx, fx['timpani'], wt('g1', 10) - .05, .45)                             # "7 सेकंड"
put(sfx, fx['tick_metal'], wt('g2', 2), .4)                                  # map pin
for lv in range(4): put(sfx, fx['blip'], wt('g2', 10) - .3 + lv * .55, .12)   # chain-reaction steps
put(sfx, fx['pulse'], wt('g2', 14), .15)                                      # "testing continues" chip
put(sfx, fx['toggle'], G['g3']['start'], .35); put(sfx, fx['toggle'], wt('g3', 11) - .1, .35)
put(sfx, fx['boom'], wt('g4', 4) - .15, .35)                                 # "कितने घर?"
for i in range(3): put(sfx, fx['drop'], wt('g5', 8 + i) - .1, .3)            # fuel / inspection / repair blocks
put(sfx, fx['bell'], wt('g5', 13), .3)                                       # 80%
for i in (0, 5, 8): put(sfx, fx['tick_metal'], wt('g6', i) - .15, .45)        # multiplication chips
put(sfx, fx['timpani'], wt('g6', 13), .4)
put(sfx, fx['switch_wall'], wt('g7', 6), .4)
put(sfx, fx['boom'], wt('g8', 6) - .05, .28); put(sfx, fx['success'], wt('g8', 7) + .3, .15)
put(sfx, fx['drop'], wt('g9', 4), .3); put(sfx, fx['blip'], wt('g9', 18), .35)
for i in range(3): put(sfx, fx['tap'], wt('g10', i), .5)
# a quiet tap + airy swish on every picture cut
CUTS = json.load(open(A + '/cuts.json')) if os.path.exists(A + '/cuts.json') else []
for c in CUTS: put(sfx, fx['tap'], c, .14); put(sfx, lp(fx['whoosh'], 3000), c - .18, .05)
# ---- ducking + stereo ----
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
def _sh(x, n): return np.concatenate([x[n:], np.zeros(n, 'float32')]) if n > 0 else np.concatenate([np.zeros(-n, 'float32'), x[:n]])
act_d = np.maximum.reduce([act, _sh(act, int(.12 * SR)), _sh(act, int(.25 * SR)), _sh(act, -int(.12 * SR))])   # duck starts 0.25 s before a word and holds 0.12 s after
m_act = uniform_filter1d(act_d, int(.14 * SR)); duck = 1 - float(os.environ.get("DUCK", ".62")) * m_act; dk = np.where(np.arange(N) / SR > DUR - 1.0, 1.0, duck).astype('float32'); bedL = (musL - .7 * band(musL, 1200, 4500) * m_act) * dk; bedR = (musR - .7 * band(musR, 1200, 4500) * m_act) * dk; bed = (bedL + bedR) / 2
# stereo width (earshot: nearly mono): a decorrelated, high-passed 17 ms copy of the bed goes +side on L, -side on R
_side = np.concatenate([np.zeros(int(.017 * SR), 'float32'), bed[:-int(.017 * SR)]]); _side = _side - lp(_side, 400); bedL = bedL + .55 * _side; bedR = bedR - .55 * _side
sfx_d = sfx * (1 - .97 * uniform_filter1d(act_d, int(.06 * SR)))   # SFX also duck 0.25 s ahead of a word (cut whooshes must not touch a first syllable)

G_BED = float(os.environ.get('BED', '.36')); G_FX = float(os.environ.get('FX', '.40'))
mixL = voice + G_BED * bedL + G_FX * sfx_d; mixR = voice + G_BED * bedR + G_FX * sfx_d
oth = (mixL + mixR) / 2 - voice; rat = []; RT = []; vmax = np.sqrt((voice ** 2).mean())
for i in range(0, N - int(.25 * SR), int(.125 * SR)):
    j = i + int(.25 * SR); vv = voice[i:j]; oo = oth[i:j]; vr = np.sqrt((vv ** 2).mean())
    if vr < vmax * .6: continue
    rat.append(20 * np.log10(vr / max(1e-9, np.sqrt((oo ** 2).mean())))); RT.append(i / SR)
for j in np.argsort(rat)[:6]:
    i0 = int(RT[j] * SR); i1 = i0 + int(.25 * SR); rm = lambda x: 20 * np.log10(np.sqrt((x[i0:i1] ** 2).mean()) + 1e-9)
    print('worst %.2f s  voice %.1f  bed %.1f  sfx %.1f dBFS' % (RT[j], rm(voice), rm(G_BED * (bedL + bedR) / 2), rm(G_FX * sfx_d)))
st = np.stack([mixL, mixR], 1); sf.write(WORK + '/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', WORK + '/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', WORK + '/mix-pre.wav', '-af', f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(lufs=lufs, true_peak=tp, voice_over_rest_db=dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)), auditioned=False)
rep['worst_windows_s'] = [round(RT[j], 2) for j in np.argsort(rat)[:5]]; json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-t', '60', '-movflags', '+faststart', OUT], check=True); print('done', OUT)
