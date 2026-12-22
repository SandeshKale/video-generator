#!/usr/bin/env python3
"""Mix for reel-kalpana-24-saal: cloned voice (audio/voice.wav) + quiet synth vigil score (tanpura-like drone, pad, sparse celesta; thins at the loss) + CC0 soft SFX on picture moments,
ducked under the voice, 2-pass loudnorm -14 LUFS / -1.2 dBTP, stereo; then mux onto the page render. usage: python3 tools/finish.py [page.mp4] [out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE = sys.argv[1] if len(sys.argv) > 1 else '/tmp/kp5/page.mp4'; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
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
# ---- score: quiet vigil. tanpura-like drone (D), soft pad swell per scene, sparse celesta over D minor pentatonic; thins out at the loss, opens at the close
def pluck(f, d=3.5, g=.5):
    n = int(d * SR); tt = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * k * tt + k) * (1 / k) * np.exp(-tt / (1.6 / (1 + .35 * k))) for k in (1, 2, 3, 4, 5, 6)); y[:int(.006 * SR)] *= np.linspace(0, 1, int(.006 * SR)); return (y * g / 2.2).astype('float32')
def celesta(f, d=2.2, g=.3):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * f * tt) * np.exp(-tt / .55) + .4 * np.sin(2 * np.pi * 3 * f * tt) * np.exp(-tt / .2) + .15 * np.sin(2 * np.pi * 5.4 * f * tt) * np.exp(-tt / .09)
    y[:int(.003 * SR)] *= np.linspace(0, 1, int(.003 * SR)); return (y * g).astype('float32')
def pad(f, d, g=.3):
    n = int(d * SR); tt = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * k * tt + k) / k for k in (1, 2, 3)); env = np.minimum(1, tt / 1.6) * np.minimum(1, (d - tt) / 1.6); return (y * env * g / 3).astype('float32')
D2 = 73.42; PENT = [0, 3, 5, 7, 10]
def pn(k, root): return root * 2 ** (((k // 5) * 12 + PENT[k % 5]) / 12)
music = np.zeros(N, 'float32'); BPM = 60; beat = 60 / BPM
ORDER = sorted(G, key=lambda k: G[k]['start']); starts = [G[k]['start'] for k in ORDER] + [DUR]
LOSS0 = G['g7']['start']; LOSS1 = G['g8']['start']
for si, gid in enumerate(ORDER):
    s0, s1 = starts[si], starts[si + 1]; put(music, pad(D2 * 2 if gid not in ('g7',) else D2 * 2 * .75, s1 - s0 + 1.2), s0, .34)
tt = 0.0; k = 0
while tt < DUR - 1:
    put(music, pluck(D2 if k % 2 == 0 else D2 * 1.5, 4.0, .55), tt); tt += beat * 2; k += 1       # drone breath every 2 s
rng = np.random.RandomState(11); pat = [4, 2, 3, 0, 2, 5, 3, 2, 4, 7, 5, 3]
tt = 1.0; k = 0
while tt < DUR - 3:
    thin = LOSS0 - .2 <= tt < LOSS1 + 1.0                     # at the loss only the drone stays
    if not thin and k % 2 == 0: put(music, celesta(pn(pat[k % len(pat)] + 5, D2), 2.4, .20 if tt < DUR - 8 else .26), tt)
    tt += beat; k += 1
music[:int(.4 * SR)] *= np.linspace(0, 1, int(.4 * SR))
tail = pad(D2 * 2, 4.2, .5) + pad(D2 * 3, 4.2, .3); put(music, tail, G[ORDER[-1]]['end'] + .05, 1.0); put(music, celesta(D2 * 8, 3, .22), G[ORDER[-1]]['end'] + .05, 1.0)
fx = {k: n1(load(f'{A}/sfx/{k}.wav')) for k in ('fit_bell_small_bell', 'hover_tick_mid', 'logo_sting_soft_bloom', 'pro_pop_in_round', 'pro_shimmer_m2', 'pro_sub_drop_soft', 'pro_tap_soft', 'reverse_swell_short')}
sfx = np.zeros(N, 'float32')
SLOT = 2.5
for i in (1, 4, 6, 8, 10, 13, 14, 16, 18, 19, 20, 21, 22):                           # picture cuts (not continuations): a soft tap, nothing flashy
    put(sfx, fx['pro_tap_soft'], i * SLOT - .02, .26)
put(sfx, fx['pro_sub_drop_soft'], .05, .35)                                           # hook lands
for gid, ws, gain in (('g3', '1997', .4), ('g5', '2003', .4)): put(sfx, fx['fit_bell_small_bell'], max(0, [w for w in G[gid]['words'] if ws in w[0]][0][1] - .05) if any(ws in w[0] for w in G[gid]['words']) else G[gid]['start'] + 3, gain)   # the two flight dates
put(sfx, fx['pro_shimmer_m2'], LOSS0 + .1, .3)                                         # 1 Feb 2003: held breath
for i in range(7): put(sfx, fx['hover_tick_mid'], G['g5']['start'] + 2.4 + i * .28, .22)
put(sfx, fx['fit_bell_small_bell'], G['g8']['start'] + 1.0, .3)                         # memorials
put(sfx, fx['logo_sting_soft_bloom'], DUR - 3.0 + .05, .5)                              # end card
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
m_act = uniform_filter1d(act, int(.25 * SR)); duck = 1 - .74 * m_act; bed = (music - .6 * band(music, 1200, 4500) * m_act) * duck
sfx_d = sfx * (1 - .97 * uniform_filter1d(act, int(.2 * SR))); sfx_d[int((G['g10']['end'] + .2) * SR):] = sfx[int((G['g10']['end'] + .2) * SR):]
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
st = np.stack([mixL, mixR], 1); sf.write('/tmp/kp5/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', '/tmp/kp5/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/kp5/mix-pre.wav', '-af', f"loudnorm=I=-14:TP=-2.0:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(lufs=lufs, true_peak=tp, has_voice=bool(voice.any()), voice_over_rest_db=(dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)) if voice.any() else None), auditioned=False)
print('lowest windows', [(round(LOW[j][0], 2), LOW[j][1], round(rat[j], 1)) for j in np.argsort(rat)[:5]]) if voice.any() else None; json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
if not os.path.exists(PAGE): print('no page render yet, mux skipped'); sys.exit(0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '23', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-t', '60', '-movflags', '+faststart', OUT], check=True); print('done', OUT)
