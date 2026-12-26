#!/usr/bin/env python3
"""Mix for reel-union-budget (copied from reel-golmaal-5): cloned voice (audio/voice.wav) + synth marimba score (restarts at each scene start, one voice added per step) + earshot-bank foley on picture moments,
ducked under the voice, 2-pass loudnorm -14 LUFS / -1.2 dBTP, stereo; then mux onto the page render. usage: python3 tools/finish.py [page.mp4] [out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
TMP = R + '/out'; os.makedirs(TMP, exist_ok=True)
PAGE = sys.argv[1] if len(sys.argv) > 1 else TMP + '/page.mp4'; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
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
for k in range(int(DUR / beat)):                                                     # soft tabla-ish pulse under the score, the munim's counting rhythm
    tb = k * beat
    if tb > 57.4: break
    if k % 4 == 0: put(music, dha(.5, .28), tb)
    if k % 4 == 2: put(music, dha(.35, .15), tb)
BND = json.load(open(R + '/site/bnd.json')) if os.path.exists(R + '/site/bnd.json') else [i * 2.5 for i in range(25)]   # variable picture cuts (tools/make_bnd.py)
_ve = np.abs(voice); _av = uniform_filter1d(_ve, int(.05 * SR)) > _ve.max() * .012   # voice-active mask for placing cut sounds
for i in range(1, 24):
    t_c = BND[i]; seg = _av[int((t_c - .35) * SR):int((t_c + .15) * SR)]; busy = seg.mean() > .25
    put(sfx, fx['pro_tap_soft'], t_c - .07, .04 if busy else .16)
    if not busy: put(sfx, fx['whoosh_fast_crisp'], t_c - .28, .07 if i % 2 else 0)   # whoosh on every second quiet cut only (earshot: too many salient hits)   # every picture cut
put(sfx, fx['cut_hit_rumble'], .05, .35)                                             # hook slip lands
put(sfx, fx['mallet_marimba'], wt('g1', 13), .45)                                     # total lands on "53"
for g, i in (('g4', 14), ('g6', 9), ('g8', 7)): put(sfx, fx['pro_sub_drop_soft'], wt(g, i) + .12, .2)   # stamps: ~99, 26 slides out, ~23
for g, i in (('g3', 0), ('g7', 3)): put(sfx, fx['hover_tick_mid'], wt(g, i) + .1, .3)   # counters start
put(sfx, fx['pro_pop_in_round'], wt('g6', 3) + .1, .2)                                   # Rs 100 strip appears
put(sfx, fx['reverse_swell_short'], wt('g6', 0) - .6, .14)                           # "asli twist"
put(sfx, fx['fit_bell_small_bell'], wt('g5', 5), .35)                                # "nakad nahin"
put(sfx, fx['pro_shimmer_m2'], wt('g9', 0), .3)                                      # the question
put(sfx, fx['logo_sting_soft_bloom'], BND[23] + .05, .55)                          # end card
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .012).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
m_act = uniform_filter1d(act, int(.25 * SR)); duck = 1 - .78 * m_act; bed = (music - .6 * band(music, 1200, 4500) * m_act) * duck
sfx_d = sfx * (1 - .985 * np.minimum(1, 2.2 * uniform_filter1d(act, int(.12 * SR)))); sfx_d[int((G[ORDER[-1]]['end'] + .2) * SR):] = sfx[int((G[ORDER[-1]]['end'] + .2) * SR):]
d = int(.012 * SR); bR = np.concatenate([np.zeros(d, 'float32'), bed[:-d]])
mixL = voice + .19 * (.6 * bed + .4 * bR) + .55 * sfx_d; mixR = voice + .19 * (.4 * bed + .6 * bR) + .55 * sfx_d
oth_b=(.19*(.6*bed+.4*bR)); 
if os.environ.get('DBG'):
    a,b=int(29.8*SR),int(30.1*SR); r=lambda x:20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-9); print('DBG voice',r(voice),'bed',r(oth_b),'sfx',r(.55*sfx_d),'music_raw',r(music),'duck',float(duck[a:b].mean()),'m_act',float(m_act[a:b].mean()))
# voice-over-rest report on 250 ms windows inside spoken words
oth = (mixL + mixR) / 2 - voice; rat = []
for k in G:
    for w in G[k]['words']:
        a, b = int(w[1] * SR), int(w[2] * SR)
        for i in range(a, max(a + 1, b - int(.25 * SR)) + 1, int(.125 * SR)):
            j = min(b, i + int(.25 * SR)); vv = voice[i:j]; oo = oth[i:j]
            if len(vv) < SR // 20 or np.sqrt((vv ** 2).mean()) < 0.03: continue
            rat.append((round(i / SR, 2), 20 * np.log10(max(1e-9, np.sqrt((vv ** 2).mean())) / max(1e-9, np.sqrt((oo ** 2).mean())))))
st = np.stack([mixL, mixR], 1); sf.write(TMP + '/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', TMP + '/mix-pre.wav', '-af', 'loudnorm=I=-13.7:TP=-1.9:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', TMP + '/mix-pre.wav', '-af', f"loudnorm=I=-13.7:TP=-1.9:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
RT = [r[1] for r in rat]; WORST = sorted(rat, key=lambda r: r[1])[:10]; print('worst windows (t, dB):', WORST)
rat = RT
rep = dict(lufs=lufs, true_peak=tp, has_voice=bool(voice.any()), voice_over_rest_db=(dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)) if voice.any() else None), auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
if not os.path.exists(PAGE): print('no page render yet, mux skipped'); sys.exit(0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-t', '60', '-movflags', '+faststart', OUT], check=True); print('done', OUT)
