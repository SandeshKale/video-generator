#!/usr/bin/env python3
"""Mix for reel-golmaal-5 (copied from reel-gukesh-shannon): cloned voice (audio/voice.wav) + synth marimba score (restarts at each scene start, one voice added per step) + earshot-bank foley on picture moments,
ducked under the voice, 2-pass loudnorm -14 LUFS / -1.2 dBTP, stereo; then mux onto the page render. usage: python3 tools/finish.py [page.mp4] [out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE = sys.argv[1] if len(sys.argv) > 1 else '/tmp/gm5/page.mp4'; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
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
voice = np.zeros(N, 'float32')
if os.path.exists(A + '/voice.wav'): v = load(A + '/voice.wav'); voice[:min(N, len(v))] = v[:N]
else: print('NO VOICE YET: music + SFX only (voice models not reachable)')
def mar(f, d=1.0, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * f * tt) * np.exp(-tt / .30) + .35 * np.sin(2 * np.pi * 4 * f * tt) * np.exp(-tt / .09) + .12 * np.sin(2 * np.pi * 9.2 * f * tt) * np.exp(-tt / .04)
    y[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return (y * g).astype('float32')
def pad(f, d, g=.3):
    n = int(d * SR); tt = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * k * tt + k) / k for k in (1, 2, 3)); env = np.minimum(1, tt / 1.2) * np.minimum(1, (d - tt) / 1.2); return (y * env * g / 3).astype('float32')
SC = [0, 2, 4, 7, 9]
def pent(k, root): return root * 2 ** (((k // 5) * 12 + SC[k % 5]) / 12)
music = np.zeros(N, 'float32'); BPM = 104; beat = 60 / BPM
ORDER = sorted(G, key=lambda k: G[k]['start']); starts = [G[k]['start'] for k in ORDER] + [DUR]
roots = [261.63, 261.63, 293.66, 293.66, 329.63, 329.63, 329.63, 349.23, 392.0, 261.63, 261.63, 261.63]
for si in range(len(ORDER)):
    s0, s1 = starts[si], starts[si + 1]; tt = s0; step = 0; root = roots[si % len(roots)]; pat = [0, 2, 4, 2, 7, 4, 2, 4]
    put(music, pad(root / 2, s1 - s0 + .6), s0, .35)
    while tt < s1 - .05:
        k = pat[step % 8] + (5 if step % 16 >= 8 else 0); put(music, mar(pent(k, root / 2), 1.0, .3 if step % 4 == 0 else .12), tt); tt += beat / 2; step += 1
music[:int(.3 * SR)] *= np.linspace(0, 1, int(.3 * SR))
# end: let the last chord ring out over the end card, no hard stop
tail = mar(261.63, 3.0, .6) + mar(329.63, 3.0, .45) + mar(392.0, 3.0, .4); put(music, tail, G[ORDER[-1]]['end'] + .1, 1.0)
fx = {k: n1(load(f'{A}/sfx/{k}.wav')) for k in ('cut_hit_rumble', 'fit_bell_small_bell', 'hover_tick_mid', 'logo_sting_soft_bloom', 'mallet_marimba', 'pro_pop_in_round', 'pro_shimmer_m2', 'pro_sub_drop_soft', 'pro_tap_soft', 'pro_whoosh_big_windy', 'reverse_swell_short', 'whoosh_fast_crisp')}
sfx = np.zeros(N, 'float32')
def dha(d=.5, g=1.0):   # dholak-ish low thump: pitch-dropping sine with a short skin click
    n = int(d * SR); tt = np.arange(n) / SR; f = 95 + 70 * np.exp(-tt / .03); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .16) + .25 * np.random.RandomState(7).randn(n) * np.exp(-tt / .006)
    return (y * g).astype('float32')
for k in range(int(DUR / beat)):                                                     # masala groove under the score: dha on 1 and the "and" of 2
    tb = k * beat
    if tb > 57.4: break
    if k % 4 == 0 or k % 4 == 2: put(music, dha(.5, .5), tb)
    if k % 4 == 1: put(music, dha(.35, .3), tb + beat / 2)
SLOT = 2.5
_TL = json.load(open(A + '/timeline.json'))['sentences']; _WS = [(w[1], w[2]) for g in _TL for w in g['words']]
def _on_word(t0, t1): return any(w0 < t1 and w1 > t0 for w0, w1 in _WS)
for i in range(1, 24):       # every 2.5 s picture cut: soft effects only in the gaps between spoken words (voice over rest stays >= 13 dB)
    if not _on_word(i * SLOT - .06, i * SLOT + .12): put(sfx, fx['pro_tap_soft'], i * SLOT - .01, .5)
    if not _on_word(i * SLOT - .30, i * SLOT - .08): put(sfx, fx['whoosh_fast_crisp'], i * SLOT - .28, .22)
put(sfx, fx['cut_hit_rumble'], .05, .35)                                             # hook ticket lands
put(sfx, fx['reverse_swell_short'], 2.5 - .45, .3); put(sfx, fx['pro_sub_drop_soft'], 2.6, .45)      # villain teaser
for i in (2, 6, 10, 16): put(sfx, fx['pro_pop_in_round'], i * SLOT + .15, .35)      # title / big news / name / release tickets
for i in (0, 1, 2, 3, 5): put(sfx, fx['hover_tick_mid'], wt('g3', i) - .03, .35)          # cast names light up
put(sfx, fx['fit_bell_small_bell'], wt('g3', 15), .4)                              # "Sharman Joshi wapas"
put(sfx, fx['pro_shimmer_m2'], wt('g6', 0), .3)
put(sfx, fx['mallet_marimba'], 21 * SLOT + .2, .5)                                   # 8 Jan stamp
put(sfx, fx['logo_sting_soft_bloom'], 23 * SLOT + .05, .55)                          # end card
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
m_act = uniform_filter1d(act, int(.25 * SR)); duck = 1 - .74 * m_act; bed = (music - .6 * band(music, 1200, 4500) * m_act) * duck
sfx_d = sfx * (1 - .97 * uniform_filter1d(act, int(.2 * SR))); sfx_d[int((G['g8']['end'] + .2) * SR):] = sfx[int((G['g8']['end'] + .2) * SR):]
d = int(.012 * SR); bR = np.concatenate([np.zeros(d, 'float32'), bed[:-d]])
mixL = voice + .15 * (.6 * bed + .4 * bR) + .42 * sfx_d; mixR = voice + .15 * (.4 * bed + .6 * bR) + .42 * sfx_d
# voice-over-rest report on 250 ms windows inside spoken words
oth = (mixL + mixR) / 2 - voice; rat = []; LOW = []; VRMS = float(np.sqrt((voice[np.abs(voice) > .02 * np.abs(voice).max()] ** 2).mean()))
for k in G:
    for w in G[k]['words']:
        a, b = int(w[1] * SR), int(w[2] * SR)
        for i in range(a, max(a + 1, b - int(.25 * SR)) + 1, int(.125 * SR)):
            j = min(b, i + int(.25 * SR)); vv = voice[i:j]; oo = oth[i:j]
            if len(vv) < SR // 20 or np.sqrt((vv ** 2).mean()) < .35 * VRMS: continue   # voiced windows only (word spans include silence)
            LOW.append((i / SR, w[0])); rat.append(20 * np.log10(max(1e-9, np.sqrt((vv ** 2).mean())) / max(1e-9, np.sqrt((oo ** 2).mean()))))
st = np.stack([mixL, mixR], 1); sf.write('/tmp/gm5/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', '/tmp/gm5/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/gm5/mix-pre.wav', '-af', f"loudnorm=I=-14:TP=-2.0:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(lufs=lufs, true_peak=tp, has_voice=bool(voice.any()), voice_over_rest_db=(dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)) if voice.any() else None), auditioned=False)
print('lowest windows', [(round(LOW[j][0], 2), LOW[j][1], round(rat[j], 1)) for j in np.argsort(rat)[:5]]) if voice.any() else None; json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
if not os.path.exists(PAGE): print('no page render yet, mux skipped'); sys.exit(0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '23', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-t', '60', '-movflags', '+faststart', OUT], check=True); print('done', OUT)
