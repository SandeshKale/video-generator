#!/usr/bin/env python3
"""Mix: cloned voice (audio/voice.wav) + synth marimba score (restarts at each scene start, one voice added per step) + earshot-bank foley on picture moments,
ducked under the voice, 2-pass loudnorm -14 LUFS / -1.2 dBTP, stereo; then mux onto the page render. usage: python3 tools/finish.py [page.mp4] [out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE = sys.argv[1] if len(sys.argv) > 1 else '/tmp/art_ipl/page.mp4'; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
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
SC = [0, 2, 4, 7, 9]
def pent(k, root): return root * 2 ** (((k // 5) * 12 + SC[k % 5]) / 12)
music = np.zeros(N, 'float32'); BPM = 100; beat = 60 / BPM
ORDER = sorted(G, key=lambda k: G[k]['start']); starts = [G[k]['start'] for k in ORDER] + [DUR]
roots = [196.0, 196.0, 220.0, 246.94, 196.0, 220.0, 261.63, 246.94, 220.0, 196.0, 196.0, 196.0]
for si in range(len(ORDER)):
    s0, s1 = starts[si], starts[si + 1]; tt = s0; step = 0; root = roots[si % len(roots)]; pat = [0, 2, 4, 2, 7, 4, 2, 4]
    put(music, pad(root / 2, s1 - s0 + 1.6, .3), s0 - .8, .75); put(music, pad(root, s1 - s0 + 1.6, .3), s0 - .8, .35)
    while tt < s1 - .05:
        k = pat[step % 8] + (5 if step % 16 >= 8 else 0); put(music, mar(pent(k, root / 2), 1.0, .17 if step % 4 == 0 else .10), tt); tt += beat; step += 1

# groove: soft sustained bass on every beat (slow 30 ms attack, not a salient hit) + quiet off-beat shaker, continuous across scene cuts
rng = np.random.default_rng(11)
def bassn(f, d):
    n = int(d * SR); tt = np.arange(n) / SR; y = (np.sin(2 * np.pi * f * tt) + .3 * np.sin(4 * np.pi * f * tt)) * np.minimum(1, tt / .07) * np.exp(-tt / .45); return y.astype('float32')
def shaker():
    n = int(.06 * SR); y = band(rng.standard_normal(n).astype('float32'), 5000, 11000) * np.exp(-np.arange(n) / SR / .018); return y.astype('float32')
sh = shaker(); tt = .0; k = 0
while tt < DUR - .2:
    si = max(i for i in range(len(ORDER)) if starts[i] <= tt + 1e-6); root = roots[si % len(roots)]
    put(music, bassn(root / 4, beat * .95), tt, .22); put(music, sh, tt + beat / 2, .05); tt += beat; k += 1
music[:int(.3 * SR)] *= np.linspace(0, 1, int(.3 * SR))
# end: let the last chord ring out over the end card, no hard stop
tail = mar(261.63, 3.0, .6) + mar(329.63, 3.0, .45) + mar(392.0, 3.0, .4) + mar(130.81, 3.0, .7); put(music, tail, G[ORDER[-1]]['end'] + .3, 2.2)
fx = {k: n1(load(f'{A}/sfx/{k}.wav')) for k in ('tick_glass', 'tick_metal', 'kick_deep', 'gong_hit', 'slice', 'coins', 'tap', 'whoosh_airy', 'timpani_hit')}
for _k, _g in (('tick_glass', .5), ('tick_metal', .5), ('tap', .65), ('coins', .7)): fx[_k] = fx[_k] * _g   # earshot: too many salient hits, soften the small ticks ~5 dB
sfx = np.zeros(N, 'float32')
def SWf(g, subs, k=0, frac=.3):
    n = 0; al = subs.split('|')
    for w in G[g]['sw']:
        if any(a in w[0] for a in al):
            if n == k: return w[1]
            n += 1
    return G[g]['start'] + frac * (G[g]['end'] - G[g]['start'])
def SWEf(g, subs, k=0, frac=.6):
    n = 0; al = subs.split('|')
    for w in G[g]['sw']:
        if any(a in w[0] for a in al):
            if n == k: return w[2]
            n += 1
    return G[g]['start'] + frac * (G[g]['end'] - G[g]['start'])
gs_ = lambda g: G[g]['start']
# clip cuts (same rule as the page's SCHED): a compass circle grows from c-0.36 to c, the new clip starts at c
CUTS = [gs_('g2') - .1, gs_('g3') - .1, gs_('g4') - .1, gs_('g5') - .1, gs_('g6') - .1, gs_('g7') - .1, gs_('g8') - .1, SWf('g8', 'जेब', 0, .5) - .15, gs_('g9') - .1, SWf('g9', 'लाइक', 0, .55) - .15]
for c in CUTS:
    put(sfx, fx['whoosh_airy'], c - .30, .30); put(sfx, fx['tap'], c, .4)       # the compass circle grows, the new clip starts as it closes
put(sfx, fx['kick_deep'], .05, .5)
put(sfx, fx['tick_metal'], SWf('g1', 'अथाइस|अट्ठा|28', 0, .02) + .02, .5); put(sfx, fx['tick_glass'], SWf('g1', 'अथारा|अठार|18', 0, .17), .5); put(sfx, fx['tick_metal'], SWf('g1', 'उन्नीस|19', 0, .4), .45); put(sfx, fx['tap'], SWf('g1', 'सब', 0, .8), .4)
c2 = SWf('g2', 'अठार|18', 0, .8)
put(sfx, fx['tick_glass'], gs_('g2') + .08, .4); put(sfx, fx['tick_glass'], c2 - .1, .5); put(sfx, fx['tick_metal'], c2 - .05, .3); put(sfx, fx['tap'], c2 + .45, .45)
put(sfx, fx['tick_glass'], SWf('g3', 'दस|10', 0, .15), .45); put(sfx, fx['tick_metal'], SWf('g3', 'सोनी|बेकर', 0, .5) - .05, .45); put(sfx, fx['tick_glass'], SWf('g3', 'चौबीस|24', 0, .65), .4)
tb = SWf('g4', 'बोली', 0, .5); put(sfx, fx['tick_metal'], SWf('g4', 'बेस', 0, .3), .4)
for i in range(0, 5, 2): put(sfx, fx['tick_glass'], tb + .2 + i * .24, .25)
put(sfx, fx['timpani_hit'], tb + 1.4, .45); put(sfx, fx['coins'], tb + .9, .3)
put(sfx, fx['tick_glass'], gs_('g5') + .1, .25); put(sfx, fx['tick_metal'], gs_('g5') + .63, .3)
put(sfx, fx['gong_hit'], gs_('g5') + 1.5, .3)
tL = SWf('g6', 'लखनऊ|लक्न', 0, .25)
for i in range(0, 8, 3): put(sfx, fx['tick_glass'], tL + i * .09, .28)
put(sfx, fx['tick_metal'], SWf('g6', 'छह|च्यह|6', 0, .4) - .1, .45); tG = SWf('g6', 'गुजरा|गुजरात', 0, .55) - .1
for i in range(3): put(sfx, fx['tick_glass'], tG + .1 + i * .15, .3)
put(sfx, fx['tick_metal'], SWf('g6', 'दो|2', 0, .8) - .05, .45)
put(sfx, fx['tick_glass'], SWf('g7', 'दो|2', 0, .2) - .15, .4); put(sfx, fx['timpani_hit'], SWf('g7', 'गुना|गुणा', 0, .45) - .05, .5)
put(sfx, fx['tick_metal'], gs_('g8') + .1, .45); put(sfx, fx['tick_glass'], gs_('g8') + .3, .4)
put(sfx, fx['tick_glass'], SWf('g9', 'दोस्त', 0, .1) - .1, .45)
put(sfx, fx['kick_deep'], SWf('g9', 'लाइक', 0, .55) - .8, .6); put(sfx, fx['tap'], SWf('g9', 'लाइक', 0, .55) - .2, .35)
put(sfx, fx['gong_hit'], G[ORDER[-1]]['end'] + .3, 1.0); put(sfx, fx['kick_deep'], G[ORDER[-1]]['end'] + .3, 1.0)   # end sting
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
m_act = uniform_filter1d(act, int(.25 * SR)); duck = 1 - .30 * m_act; bed = (music - .6 * band(music, 1200, 4500) * m_act) * duck
sfx_d = sfx * (1 - .92 * uniform_filter1d(act, int(.08 * SR))); sfx_d[int((G['g9']['end'] + .2) * SR):] = sfx[int((G['g9']['end'] + .2) * SR):]
d = int(.024 * SR); bR = np.concatenate([np.zeros(d, 'float32'), bed[:-d]])
mixL = voice + .30 * (.75 * bed + .25 * bR) + .40 * sfx_d; mixR = voice + .30 * (.25 * bed + .75 * bR) + .40 * sfx_d
# voice-over-rest report on 250 ms windows inside spoken words
oth = (mixL + mixR) / 2 - voice; rat = []; vmax = np.sqrt((voice ** 2).mean())
for i in range(0, N - int(.25 * SR), int(.125 * SR)):
    j = i + int(.25 * SR); vv = voice[i:j]; oo = oth[i:j]; vr = np.sqrt((vv ** 2).mean())
    if vr < vmax * .6: continue                                                # voiced windows only (the timing words are spread by character share, not real word times)
    rat.append(20 * np.log10(vr / max(1e-9, np.sqrt((oo ** 2).mean()))))
sf.write('/tmp/art_ipl/stem_voice.wav', voice, SR); sf.write('/tmp/art_ipl/stem_rest.wav', (mixL + mixR) / 2 - voice, SR)
st = np.stack([mixL, mixR], 1); sf.write('/tmp/art_ipl/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', '/tmp/art_ipl/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/art_ipl/mix-pre.wav', '-af', f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(lufs=lufs, true_peak=tp, voice_over_rest_db=dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)), auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-t', '60', '-movflags', '+faststart', OUT], check=True); print('done', OUT)
