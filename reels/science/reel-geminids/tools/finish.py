#!/usr/bin/env python3
"""Geminids mix (from the Hanuman reel): cloned voice (audio/voice.wav) + synth marimba score (restarts at each scene start, one voice added per step) + earshot-bank foley on picture moments,
ducked under the voice, 2-pass loudnorm -14 LUFS / -1.2 dBTP, stereo; then mux onto the page render. usage: python3 tools/finish.py [page.mp4] [out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000
PAGE = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/362996985938/scratchpad/page.mp4'; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); G = {g['id']: g for g in TM['groups']}
DUR = float(TM['dur']); N = int(DUR * SR)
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
music = np.zeros(N, 'float32'); BPM = 84; beat = 60 / BPM
ORDER = sorted(G, key=lambda k: G[k]['start']); starts = [G[k]['start'] for k in ORDER] + [DUR]
roots = [220.0, 220.0, 246.94, 246.94, 220.0, 261.63, 196.0, 220.0, 261.63, 293.66, 246.94, 220.0]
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
tail = mar(220.0, 3.0, .6) + mar(277.18, 3.0, .45) + mar(329.63, 3.0, .4) + mar(110.0, 3.0, .7); put(music, tail, G[ORDER[-1]]['end'] + .3, 2.2)
te = G[ORDER[-1]]['end'] + .3; put(music, pad(110.0, DUR - te + .2, .3), te, .9); put(music, pad(220.0, DUR - te + .2, .3), te, .5)   # hold the chord under the end card (no fade-out)
te2 = G[ORDER[-1]]['end'] + .1
lift = np.zeros(N, 'float32')
for k_, f_ in enumerate([220.0, 261.63, 329.63, 392.0, 440.0, 523.25, 659.25, 783.99]):
    put(lift, mar(f_, 1.6, .5), te2 + .15 * k_, 1.0)                      # ascending A-minor run: the lift
put(lift, pad(220.0, 2.4, .5), te2, 1.0); put(lift, pad(329.63, 2.4, .4), te2 + .3, 1.0)
swell = np.clip((np.arange(N) / SR - te2) / 1.5, 0, 1) ** 1.5             # music bed swells +3.5 dB after the last word
music = music * (1 + .5 * swell) + .55 * lift
EVS = json.load(open(R + '/audio/events.json'))
FX = ['whoosh_fast_crisp', 'pro_tap_glass', 'pro_shimmer_m2', 'mallet_celesta', 'pro_sub_drop_soft', 'pro_impact_short', 'logo_sting_soft_bloom', 'riser_air', 'pro_pop_in_round', 'swish_soft']
fx = {k: n1(load(f'{A}/sfx/{k}.wav')) for k in FX}
sfx = np.zeros(N, 'float32'); sfxR = np.zeros(N, 'float32')
def putp(x, t, g, pan=0.0):   # pan -1..1
    put(sfx, x, t, g * (1 - max(0, pan))); put(sfxR, x, t, g * (1 + min(0, pan)))
put(sfx, fx['pro_sub_drop_soft'], 0.0, .55); put(sfxR, fx['pro_sub_drop_soft'], 0.0, .55)      # hook lands on frame 0
putp(fx['pro_shimmer_m2'], .15, .35, -.3)
k = 0
for e in EVS:
    t = e['t']; k += 1
    if e['k'] == 'cut': putp(fx['whoosh_fast_crisp'], t - .12, .45, (-.5 if k % 2 else .5))
    elif e['k'] == 'slam': putp(fx['pro_tap_glass'], t, .35, (.25 if k % 2 else -.25))
    elif e['k'] == 'ping': putp(fx['mallet_celesta'], t, .55, .4); putp(fx['pro_shimmer_m2'], t, .25, -.4)
    elif e['k'] == 'num': putp(fx['pro_pop_in_round'], t, .45, 0)
    elif e['k'] == 'chip': putp(fx['pro_impact_short'], t, .35, 0)
put(sfx, fx['riser_air'], G['g5']['start'] - 1.6, .25); put(sfxR, fx['riser_air'], G['g5']['start'] - 1.6, .25)
put(sfx, fx['logo_sting_soft_bloom'], G['g12']['start'], .5); put(sfxR, fx['logo_sting_soft_bloom'], G['g12']['start'], .5)
put(sfx, fx['pro_sub_drop_soft'], G[ORDER[-1]]['end'] + .3, .6); put(sfxR, fx['pro_sub_drop_soft'], G[ORDER[-1]]['end'] + .3, .6)
for ch in (sfx, sfxR): put(ch, fx['pro_impact_short'], DUR - .9, .8); put(ch, fx['pro_sub_drop_soft'], DUR - .9, .7); put(ch, fx['mallet_celesta'], DUR - .9, .5)   # final sting on the last beat
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
m_act = uniform_filter1d(act, int(.25 * SR)); duck = 1 - float(os.environ.get('DUCK', '.52')) * m_act; bed = (music - .6 * band(music, 1200, 4500) * m_act) * duck
dk = (1 - .94 * uniform_filter1d(act, int(.08 * SR))); sfx_d = sfx * dk; sfxR_d = sfxR * dk
d = int(.024 * SR); bR = np.concatenate([np.zeros(d, 'float32'), bed[:-d]])
# voice priority: wherever voice over (music+SFX) in a 250 ms window would fall under TARGET dB, pull the rest down just enough (smoothed, so no pumping)
TARGET = float(os.environ.get('VOICE_OVER_DB', '16.0')); hop = int(.0625 * SR); win = int(.25 * SR); gy = np.ones(N, 'float32')
rest_m = .30 * (bed + bR) / 2 + .40 * (sfx_d + sfxR_d) / 2; vmx = np.sqrt((voice ** 2).mean())
for i in range(0, N - win, hop):
    vr = np.sqrt((voice[i:i + win] ** 2).mean())
    if vr < vmx * .45: continue
    rr = np.sqrt((rest_m[i:i + win] ** 2).mean()) + 1e-9; ratio = 20 * np.log10(vr / rr)
    if ratio < TARGET: gy[i:i + win] = np.minimum(gy[i:i + win], 10 ** ((ratio - TARGET) / 20))
gy = uniform_filter1d(gy, int(.12 * SR)).astype('float32')
bed = bed * gy; bR = bR * gy; sfx_d = sfx_d * gy; sfxR_d = sfxR_d * gy
mixL = voice + .30 * (.92 * bed + .08 * bR) + .40 * sfx_d; mixR = voice + .30 * (.08 * bed + .92 * bR) + .40 * sfxR_d
# voice-over-rest report on 250 ms windows inside spoken words
oth = (mixL + mixR) / 2 - voice; rat = []; vmax = np.sqrt((voice ** 2).mean())
for i in range(0, N - int(.25 * SR), int(.125 * SR)):
    j = i + int(.25 * SR); vv = voice[i:j]; oo = oth[i:j]; vr = np.sqrt((vv ** 2).mean())
    if vr < vmax * .6: continue                                                # voiced windows only (the timing words are spread by character share, not real word times)
    rat.append(20 * np.log10(vr / max(1e-9, np.sqrt((oo ** 2).mean()))))
sf.write('/tmp/claude-0/s/362996985938/scratchpad/stem_voice.wav', voice, SR); sf.write('/tmp/claude-0/s/362996985938/scratchpad/stem_rest.wav', (mixL + mixR) / 2 - voice, SR)
st = np.stack([mixL, mixR], 1); sf.write('/tmp/claude-0/s/362996985938/scratchpad/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', '/tmp/claude-0/s/362996985938/scratchpad/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-1.7:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/claude-0/s/362996985938/scratchpad/mix-pre.wav', '-af', f"loudnorm=I=-14:TP=-1.7:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(lufs=lufs, true_peak=tp, voice_over_rest_db=dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)), auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-t', f'{DUR:.3f}', '-movflags', '+faststart', OUT], check=True); print('done', OUT)
