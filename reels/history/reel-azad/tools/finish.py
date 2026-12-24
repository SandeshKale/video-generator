#!/usr/bin/env python3
"""Mix: cloned voice (audio/voice.wav) + synth marimba score (restarts at each scene start, one voice added per step) + earshot-bank foley on picture moments,
ducked under the voice, 2-pass loudnorm -14 LUFS / -1.2 dBTP, stereo; then mux onto the page render. usage: python3 tools/finish.py [page.mp4] [out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE = sys.argv[1] if len(sys.argv) > 1 else '/tmp/art_dd/page.mp4'; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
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
voice = np.zeros(N, 'float32'); v = load(A + '/voice.wav'); voice[:min(N, len(v))] = v[:N]

def compress(x, thr_db=-28.0, ratio=4.0, att=.008, rel=.09):
    # simple feed-forward RMS compressor (evens the syllable-to-syllable jumps earshot counts as salient hits)
    from scipy.signal import lfilter
    e = np.sqrt(np.maximum(lfilter([1 - np.exp(-1 / (att * SR))], [1, -np.exp(-1 / (att * SR))], x * x), 1e-12))
    er = np.sqrt(np.maximum(lfilter([1 - np.exp(-1 / (rel * SR))], [1, -np.exp(-1 / (rel * SR))], x * x), 1e-12)); e = np.maximum(e, er)
    ref = np.abs(x).max(); lv = 20 * np.log10(e / ref); g = np.where(lv > thr_db, (thr_db - lv) * (1 - 1 / ratio), 0.0)
    return (x * 10 ** (g / 20)).astype('float32')
voice = compress(voice)
def soften_attacks(x, amt=float(__import__('os').environ.get('SOFT', '1.3'))):
    # transient shaper: where the 4 ms envelope rises faster than the 60 ms one, pull it back toward the slow one
    from scipy.signal import lfilter
    def env(tc): a_ = np.exp(-1 / (tc * SR)); return np.sqrt(np.maximum(lfilter([1 - a_], [1, -a_], x * x), 1e-12))
    f, s = env(.004), env(.06); g = np.minimum(1.0, (s / f) ** amt); g = uniform_filter1d(g, int(.004 * SR)); return (x * g).astype('float32')
voice = soften_attacks(voice); voice *= .89 / (np.abs(voice).max() + 1e-9)
def mar(f, d=1.0, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * f * tt) * np.exp(-tt / .30) + .35 * np.sin(2 * np.pi * 4 * f * tt) * np.exp(-tt / .09) + .12 * np.sin(2 * np.pi * 9.2 * f * tt) * np.exp(-tt / .04)
    y[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return (y * g).astype('float32')
def pad(f, d, g=.3):
    n = int(d * SR); tt = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * k * tt + k) / k for k in (1, 2, 3)); env = np.minimum(1, tt / .8) * np.minimum(1, (d - tt) / .8); return (y * env * g / 3).astype('float32')
SC = [0, 3, 5, 7, 10]
def pent(k, root): return root * 2 ** (((k // 5) * 12 + SC[k % 5]) / 12)
music = np.zeros(N, 'float32'); BPM = 80; beat = 60 / BPM
ORDER = sorted(G, key=lambda k: G[k]['start']); starts = [G[k]['start'] for k in ORDER] + [DUR]
roots = [196.0, 196.0, 174.61, 174.61, 164.81, 164.81, 196.0, 220.0, 196.0, 174.61, 174.61, 196.0, 196.0, 196.0]
for si in range(len(ORDER)):
    s0, s1 = starts[si], starts[si + 1]; tt = s0; step = 0; root = roots[si % len(roots)]; pat = [0, 2, 4, 2, 7, 4, 2, 4]
    put(music, pad(root / 2, s1 - s0 + 1.6, .3), s0 - .8, 1.0); put(music, pad(root, s1 - s0 + 1.6, .3), s0 - .8, .55); put(music, pad(root * 2, s1 - s0 + 1.6, .3), s0 - .8, .22)
    while tt < s1 - .05:
        k = pat[step % 8] + (5 if step % 16 >= 8 else 0); put(music, mar(pent(k, root / 2), 1.0, .17 if step % 4 == 0 else .10), tt); tt += beat; step += 1

# groove: soft sustained bass on every beat (slow 30 ms attack, not a salient hit) + quiet off-beat shaker, continuous across scene cuts
def glock(f, d=.5, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; y = (np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * 2.76 * f * tt) * np.exp(-tt / .08)) * np.exp(-tt / .16); y[:int(.002 * SR)] *= np.linspace(0, 1, int(.002 * SR)); return (y * g).astype('float32')
gl_ = np.zeros(N, 'float32'); gi = 0; gt = 0.0
while gt < DUR - .3:
    si = max(i for i in range(len(ORDER)) if starts[i] <= gt + 1e-6); rt = roots[si % len(roots)]; k = [0, 2, 4, 2, 7, 4, 2, 4][gi % 8] + (5 if gi % 16 >= 8 else 0)
    put(gl_, glock(pent(k, rt) * 8, .5, .5 if gi % 2 == 0 else .3), gt + (beat / 2 if gi % 2 else 0)); gt += beat / 2 if gi % 2 == 0 else beat / 2; gi += 1
rng = np.random.default_rng(11)
def bassn(f, d):
    n = int(d * SR); tt = np.arange(n) / SR; y = (np.sin(2 * np.pi * f * tt) + .3 * np.sin(4 * np.pi * f * tt)) * np.minimum(1, tt / .07) * np.exp(-tt / .45); return y.astype('float32')
def shaker():
    n = int(.06 * SR); y = band(rng.standard_normal(n).astype('float32'), 5000, 11000) * np.exp(-np.arange(n) / SR / .018); return y.astype('float32')
sh = shaker(); tt = .0; k = 0
while tt < DUR - .2:
    si = max(i for i in range(len(ORDER)) if starts[i] <= tt + 1e-6); root = roots[si % len(roots)]
    put(music, bassn(root / 4, beat * .95), tt, .5); put(music, sh, tt + beat / 2, .05); tt += beat; k += 1
music[:int(.3 * SR)] *= np.linspace(0, 1, int(.3 * SR))
# end: let the last chord ring out over the end card, no hard stop
tail = mar(261.63, 2.2, .6) + mar(329.63, 2.2, .45) + mar(392.0, 2.2, .4) + mar(130.81, 2.2, .7) + bassn(65.41, 2.2) * 1.2; mt_ = np.zeros(N, 'float32'); put(mt_, tail, 57.3, .3)
BED = __import__('os').environ.get('BED', 'arr')
if BED == 'arr':
    sys.path.insert(0, R + '/tools'); import arrange; music = arrange.music(dict(kick=.5, hat=.1, bass=.5, pad=.3, pluck=.3, sub=.5), starts) * float(os.environ.get('ARRG', '.22'))
elif BED:   # recorded CC0 music (audio/ov, see CREDITS.md) replaces the synth bed; levels matched to the synth bed's RMS
    def rec(fn, gain, off=0.0):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', A + '/ov/' + fn, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
        x = np.frombuffer(raw, 'float32').copy(); x = np.tile(x, int(np.ceil((N + 2 * SR) / len(x)))) if len(x) < N else x; y = np.zeros(N, 'float32'); n = min(N - int(off * SR), len(x)); y[int(off * SR):int(off * SR) + n] = x[:n]
        f = int(.8 * SR); y[:f] *= np.linspace(0, 1, f); return y / (np.sqrt((y ** 2).mean()) + 1e-9) * gain
    ref_rms = np.sqrt((music ** 2).mean()); mix_ = np.zeros(N, 'float32')
    for spec in BED.split(','):
        fn, g = spec.split(':'); mix_ += rec({'monk': 'monk-in-the-wind-drums-ethno-choir-monk-cf3eee.mp3', 'tanpura': 'tanpura-drone-3-aif-8976a2.mp3', 'dhol': 'dhol-adibashi-wav-ff4add.mp3', 'action': 'action-music-loop-with-dark-ambient-dron-08409a.mp3'}[fn], float(g) * ref_rms)
    music = mix_
music = music + .45 * mt_
fx = {k: n1(load(f'{A}/sfx/{k}.wav')) for k in ('tick_glass', 'tick_metal', 'kick_deep', 'gong_hit', 'slice', 'coins', 'tap', 'whoosh_airy', 'timpani_hit')}
sfx = np.zeros(N, 'float32')
def WSf(g, sub, k=0):
    n = 0
    for w in G[g]['words']:
        if sub in w[0]:
            if n == k: return w[1]
            n += 1
    return G[g]['start']
def WEf(g, sub, k=0):
    n = 0
    for w in G[g]['words']:
        if sub in w[0]:
            if n == k: return w[2]
            n += 1
    return G[g]['end']
gs_ = lambda g: G[g]['start']
def plan(Gl, DURr):   # same clip schedule as site/clips.js (cut times only)
    order = 12; MAXD = {11: 4.3}; cuts = [g['start'] - .12 for g in Gl[1:]]; out = []; t = 0.0; tl = DURr - 4.3
    for i in range(order):
        left = order - i - 1; mx = MAXD.get(i, 5.9)
        if left == 0: break
        cand = [c for c in cuts if c > t + 2.4 and c <= t + mx]; end = cand[-1] if cand else t + mx
        if tl - end > (left - 1) * 5.9: end = min(t + mx, end + 1)
        if left == 1: end = tl
        out.append(end); t = end
    return out
CUTS = plan([G[k] for k in ORDER], DUR)
for c in CUTS:
    put(sfx, fx['whoosh_airy'], c - .25, .22)          # soft air under each fade-through cut, no hit
put(sfx, fx['kick_deep'], .02, .55); put(sfx, fx['timpani_hit'], .02, .4); put(sfx, fx['slice'], .08, .3)   # hook jolt: flash + count-up land on the first beat
# bespoke-object sounds land on their words
put(sfx, fx['tick_glass'], WSf('g1', 'पंद्रह'), .4)
for key, sfxn in (('आज़ाद', 'tick_metal'), ('स्वतंत्रता', 'tick_metal'), ('जेल', 'kick_deep')): put(sfx, fx[sfxn], WSf('g2', key) - .05, .45)
t0, t1 = WSf('g3', 'पंद्रह'), G['g3a']['end'] - .3
for i in range(15): put(sfx, fx['tap'], t0 + (t1 - t0) * i / 15, .28)
put(sfx, fx['tick_glass'], gs_('g3b') + .1, .35); put(sfx, fx['tick_glass'], gs_('g4') + .1, .35)
put(sfx, fx['kick_deep'], WSf('g5', 'आज़ाद') - .15, .5); put(sfx, fx['timpani_hit'], WSf('g5', 'आज़ाद') - .15, .35)
put(sfx, fx['tick_glass'], gs_('g5b') + .1, .35); put(sfx, fx['tick_glass'], gs_('g5c') + .1, .35)
put(sfx, fx['tick_metal'], gs_('g6') + .1, .4); put(sfx, fx['gong_hit'], WSf('g6', 'आख़िरी') - .05, .45)
put(sfx, fx['tick_glass'], gs_('g7') + .1, .35)
c0 = WSf('g8', 'छियानवे'); c1 = c0 + 1.1
for i in range(8): put(sfx, fx['tick_glass'], c0 + (c1 - c0) * i / 7, .22)
put(sfx, fx['tick_glass'], gs_('g8b') + .1, .35)
e0 = WSf('g9', 'लाइक') - .2; put(sfx, fx['gong_hit'], e0, .4)
END = G['g9']['end'] + .35; put(sfx, fx['gong_hit'], END, .6); put(sfx, fx['timpani_hit'], END, .5); put(sfx, fx['kick_deep'], END, .5)
STING = 57.3; put(sfx, fx['gong_hit'], STING, .65); put(sfx, fx['timpani_hit'], STING, .55); put(sfx, fx['kick_deep'], STING, .65)   # logo sting inside the last 3 s, on the end card's pulse   # logo sting on the last event
for key in ('लाइक', 'शेयर', 'सब्सक्राइब'): put(sfx, fx['tap'], WSf('g9', key) - .1, .4)
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
from scipy.ndimage import maximum_filter1d
act_h = maximum_filter1d(act, int(float(__import__('os').environ.get('HOLD', '.34')) * SR)); m_act = uniform_filter1d(act_h, int(.12 * SR)); ENDSW = np.clip((np.arange(N) / SR - (G['g9']['end'] + .1)) / .5, 0, 1).astype('float32'); music = music * (1 + .6 * ENDSW)   # swell after the last word so the film ends on its loudest music
DK = float(__import__('os').environ.get('DUCKD', '.9')); duck = 1 - DK * m_act; bed = (music - .6 * band(music, 1200, 4500) * m_act) * duck + gl_ * float(__import__('os').environ.get('GLK', '0')) * (1 - .55 * m_act)
sfx_d = sfx * (1 - .97 * uniform_filter1d(act_h, int(.08 * SR))); sfx_d[int((G['g9']['end'] + .2) * SR):] = sfx[int((G['g9']['end'] + .2) * SR):]
np.savez('/tmp/azt/stems.npz', voice=voice, sfx_d=sfx_d, act_h=act_h, music=music); d = int(.040 * SR); bR = np.concatenate([np.zeros(d, 'float32'), bed[:-d]])
MG = float(__import__('os').environ.get('MUSG', '1')); WD = float(__import__('os').environ.get('WIDE', '0'))
mixL = voice + MG * ((1 - .5 * WD * .5) * bed + .25 * WD * bR) + .30 * sfx_d; mixR = voice + MG * (.25 * WD * bed + (1 - .5 * WD * .5) * bR) + .30 * sfx_d
mixL = 1.0 * np.tanh(mixL / 1.0); mixR = 1.0 * np.tanh(mixR / 1.0)   # soft limiter: the logo sting is peaky and would otherwise force the whole mix down
# voice-over-rest report on 250 ms windows inside spoken words
oth = (mixL + mixR) / 2 - voice; rat = []; vmax = np.sqrt((voice ** 2).mean())
for i in range(0, N - int(.25 * SR), int(.125 * SR)):
    j = i + int(.25 * SR); vv = voice[i:j]; oo = oth[i:j]; vr = np.sqrt((vv ** 2).mean())
    if vr < vmax * .6: continue                                                # voiced windows only (the timing words are spread by character share, not real word times)
    rat.append(20 * np.log10(vr / max(1e-9, np.sqrt((oo ** 2).mean()))))
sf.write('/tmp/art_hc2/stem_voice.wav', voice, SR); sf.write('/tmp/art_hc2/stem_rest.wav', (mixL + mixR) / 2 - voice, SR)
st = np.stack([mixL, mixR], 1); sf.write('/tmp/art_dd/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', '/tmp/art_dd/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/art_dd/mix-pre.wav', '-af', f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(lufs=lufs, true_peak=tp, voice_over_rest_db=dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)), auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-t', '60', '-movflags', '+faststart', OUT], check=True); print('done', OUT)
