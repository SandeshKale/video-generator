#!/usr/bin/env python3
"""Mix: cloned voice (audio/voice.wav) + code-made score (120 BPM pulse, bass, muted pentatonic pluck, pad) + earshot-bank SFX on picture moments
(the 1x delivery, every wipe cut, each freeze/big number), ducked under the voice, 2-pass loudnorm -14 LUFS / -1.2 dBTP, stereo; mux onto the page render.
usage: python3 tools/finish.py page.mp4 reel.mp4"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, lfilter
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE, OUT = sys.argv[1], sys.argv[2]; TMP = '/tmp/claude-0/s/878485482305/scratchpad'
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); G = {g['id']: g for g in TM['groups']}
SHOTS = json.load(open(A + '/shots.json'))
def wt(g, i): w = G[g]['words']; return w[max(0, min(len(w) - 1, i if i >= 0 else len(w) + i))][1]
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
voice = np.zeros(N, 'float32'); v = load(A + '/voice.wav'); voice[:min(N, len(v))] = v[:N]
def compress(x, thr_db=-26.0, ratio=3.0, att=.008, rel=.09):
    e = np.sqrt(np.maximum(lfilter([1 - np.exp(-1 / (att * SR))], [1, -np.exp(-1 / (att * SR))], x * x), 1e-12))
    ref = np.abs(x).max(); lv = 20 * np.log10(e / ref); g = np.where(lv > thr_db, (thr_db - lv) * (1 - 1 / ratio), 0.0)
    return (x * 10 ** (uniform_filter1d(g, int(.01 * SR)) / 20)).astype('float32')
voice = compress(voice); voice *= .89 / (np.abs(voice).max() + 1e-9)
# ---- score ----
BPM = 120; beat = 60 / BPM; rng = np.random.default_rng(7)
def tone(f, d, dec, harm=(1, .3, .12)):
    n = int(d * SR); tt = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * (k + 1) * tt) for k, a in enumerate(harm)) * np.exp(-tt / dec)
    a = int(.004 * SR); y[:a] *= np.linspace(0, 1, a); return y.astype('float32')
def kick():
    n = int(.35 * SR); tt = np.arange(n) / SR; f = 50 + 90 * np.exp(-tt / .04); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .14); return y.astype('float32')
def hat():
    n = int(.05 * SR); return (band(rng.standard_normal(n).astype('float32'), 6000, 12000) * np.exp(-np.arange(n) / SR / .012)).astype('float32')
def pad(f, d):
    n = int(d * SR); tt = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * k * tt + k) / k for k in (1, 2, 3, 4)); env = np.minimum(1, tt / .6) * np.minimum(1, (d - tt) / .6); return (y * env / 4).astype('float32')
music = np.zeros(N, 'float32'); A2 = 110.0; SC = [0, 3, 5, 7, 10]
def pent(k, root): return root * 2 ** (((k // 5) * 12 + SC[k % 5]) / 12)
order = sorted(G, key=lambda k: G[k]['start']); starts = [G[k]['start'] for k in order] + [DUR]
roots = [A2, A2, A2 * 2 ** (3 / 12), A2 * 2 ** (5 / 12), A2, A2 * 2 ** (7 / 12), A2, A2 * 2 ** (5 / 12), A2 * 2 ** (3 / 12), A2, A2 * 2 ** (7 / 12), A2, A2]
K = kick(); Hh = hat(); tt = 0.0; step = 0
while tt < DUR - .1:
    si = max(i for i in range(len(order)) if starts[i] <= tt + 1e-6); root = roots[si % len(roots)]
    if step % 2 == 0: put(music, K, tt, .55 if step % 4 == 0 else .35)
    put(music, Hh, tt + beat / 2, .10); put(music, tone(root / 2, beat * .9, .18, (1, .2)), tt, .35)
    pat = [0, 2, 4, 3, 5, 4, 2, 1]; put(music, tone(pent(pat[step % 8] + 5, root), .4, .09, (1, .35, .15, .05)), tt + (beat / 2 if step % 3 == 1 else 0), .09)
    tt += beat; step += 1
for si in range(len(order)): put(music, pad(roots[si % len(roots)], starts[si + 1] - starts[si] + 1.2), starts[si] - .3, .10)
end0 = G[order[-1]]['start'] - .1
# ---- sfx ----
fx = {k: n1(load(f'{A}/sfx/{k}.wav')) for k in ('tick_glass', 'tick_metal', 'kick_deep', 'gong_hit', 'slice', 'coins', 'tap', 'whoosh_airy', 'timpani_hit')}
sfxL = np.zeros(N, 'float32'); sfxR = np.zeros(N, 'float32')
def fxp(k, t, g, pan=0.0): put(sfxL, fx[k], t, g * (1 - max(0, pan))); put(sfxR, fx[k], t, g * (1 + min(0, pan)))
fxp('whoosh_airy', 0.0, .45, .5)                                # the delivery at 1x, right to left
fxp('tick_metal', .517, .7); fxp('kick_deep', .517, .7)         # freeze on the bat
for s in SHOTS[1:]: fxp('tap', s, .45, -.3 if int(s * 10) % 2 else .3)
fxp('kick_deep', wt('g5', 8), .55); fxp('tick_metal', wt('g5', 8), .4)
fxp('tick_glass', wt('g6', 2), .5); fxp('tick_glass', wt('g6', 2) + .3, .45)
fxp('timpani_hit', wt('g8', 3), .4); fxp('kick_deep', wt('g9', 9), .35)
fxp('slice', wt('g10', 3), .5); fxp('kick_deep', wt('g10', 3), .5)
fxp('coins', wt('g12', 0), .25); fxp('gong_hit', end0 + .1, .6)
VEND = G[order[-1]]['end']                                      # after the last word the bed lifts to body level and the film ends on a hit, not a fade
fxp('gong_hit', DUR - .45, .9); fxp('kick_deep', DUR - .45, .9); fxp('timpani_hit', DUR - .45, .6); fxp('tick_metal', DUR - .45, .5)
# music hole before the two big answers, then the hit lands
for h in (wt('g5', 8), wt('g10', 3)):
    i0, i1 = int((h - .35) * SR), int(h * SR); music[i0:i1] *= np.linspace(1, .15, i1 - i0)
# ---- duck + carve + stereo ----
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
m_act = uniform_filter1d(act, int(.25 * SR)); bed = (music - .6 * band(music, 1200, 4500) * m_act) * (1 - .45 * m_act)
duck_s = 1 - .85 * uniform_filter1d(act, int(.08 * SR)); sfxL *= duck_s; sfxR *= duck_s
lift = 1 + 1.6 * np.clip((np.arange(N) / SR - VEND) / .4, 0, 1); lift = np.where(np.arange(N) / SR > VEND, lift, 1.0).astype('float32'); bed = bed * lift
sfxL = sfxL * np.where(np.arange(N) / SR > VEND, 1.0, 1.0)
sfxL[int((DUR - .5) * SR):] = sfxL[int((DUR - .5) * SR):] / duck_s[int((DUR - .5) * SR):]; sfxR[int((DUR - .5) * SR):] = sfxR[int((DUR - .5) * SR):] / duck_s[int((DUR - .5) * SR):]
d = int(.028 * SR); bR = np.concatenate([np.zeros(d, 'float32'), bed[:-d]])
# gain riding: wherever the voice is speaking, music+SFX are held >= ~14.7 dB under it over the same 250 ms windows the report measures (soft word tails included)
from scipy.ndimage import minimum_filter1d
W = int(.25 * SR); vrms = np.sqrt(uniform_filter1d(voice ** 2, W)); vref0 = np.sqrt((voice ** 2).mean())
o0 = .30 * (.85 * bed + .15 * bR) + .5 * sfxL; o1 = .30 * (.15 * bed + .85 * bR) + .5 * sfxR
orms = np.sqrt(uniform_filter1d(((o0 + o1) / 2) ** 2, W)) + 1e-9
gr = np.where(vrms > .15 * vref0, np.clip(vrms * 10 ** (-14.7 / 20) / orms, 0, 1), 1.0).astype('float32')
gr = uniform_filter1d(minimum_filter1d(gr, int(.30 * SR)), int(.12 * SR)).astype('float32')
bed = bed * gr; bR = bR * gr; sfxL = sfxL * gr; sfxR = sfxR * gr
mixL = voice + .30 * (.85 * bed + .15 * bR) + .5 * sfxL; mixR = voice + .30 * (.15 * bed + .85 * bR) + .5 * sfxR
oth = (mixL + mixR) / 2 - voice; rat = []; vref = np.sqrt((voice ** 2).mean())
for i in range(0, N - int(.25 * SR), int(.125 * SR)):
    j = i + int(.25 * SR); vr = np.sqrt((voice[i:j] ** 2).mean())
    if vr < vref * .6: continue
    rat.append(20 * np.log10(vr / max(1e-9, np.sqrt((oth[i:j] ** 2).mean()))))
st = np.stack([mixL, mixR], 1); sf.write(TMP + '/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
sf.write(TMP + '/stem_voice.wav', voice, SR); sf.write(TMP + '/stem_rest.wav', oth, SR)
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', TMP + '/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', TMP + '/mix-pre.wav', '-af', f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-t', '60', '-movflags', '+faststart', OUT], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(delivered_file=os.path.basename(OUT), lufs=lufs, true_peak=tp, voice_over_rest_db=dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)), auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
