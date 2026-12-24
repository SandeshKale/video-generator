#!/usr/bin/env python3
"""Mix for reel-love-and-war (mixer copied from reel-golmaal-5): cloned voice (audio/voice.wav) + synth score (minor-key string pad + santoor-like arpeggio, one chord per breath group, war drums under g4-g8, heartbeat in g1/g8) + earshot-bank foley on picture moments,
ducked under the voice, 2-pass loudnorm -14 LUFS / -1.2 dBTP, stereo; then mux onto the page render. usage: python3 tools/finish.py [page.mp4] [out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1])['dur']; N = int(DUR * SR)
PAGE = sys.argv[1] if len(sys.argv) > 1 else R + '/out/page.mp4'; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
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
def pluck(f, d=1.2, g=1.0):   # santoor-like hammered string: bright partials, fast decay, slight inharmonic shimmer
    n = int(d * SR); tt = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * f * k * (1 + .0007 * k * k) * tt) * np.exp(-tt * (2.2 + 1.6 * k)) / k for k in (1, 2, 3, 4, 5))
    y[:int(.003 * SR)] *= np.linspace(0, 1, int(.003 * SR)); return (y * g).astype('float32')
def strings(f, d, g=.3):     # slow string pad: detuned saw-ish stack with long swell
    n = int(d * SR); tt = np.arange(n) / SR; y = np.zeros(n)
    for det in (-.004, 0, .005):
        y += sum(np.sin(2 * np.pi * f * (1 + det) * k * tt + k * 1.3) / k for k in range(1, 7))
    env = np.minimum(1, tt / 1.6) * np.minimum(1, np.maximum(0, d - tt) / 1.4); return (y * env * g / 12).astype('float32')
def drum(d=.9, g=1.0, f0=62):  # war drum: pitch-dropping low tom + skin noise
    n = int(d * SR); tt = np.arange(n) / SR; f = f0 + 55 * np.exp(-tt / .05)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .32) + .18 * np.random.RandomState(11).randn(n) * np.exp(-tt / .02)
    return (y * g).astype('float32')
NOTE = {'Bb': 233.08, 'C#': 277.18, 'A': 220.0, 'B': 246.94, 'C': 261.63, 'D': 293.66, 'E': 329.63, 'F': 349.23, 'G': 392.0, 'G#': 415.3}
CHORD = {'Dm': ('D', 'F', 'A'), 'Bb': ('Bb', 'D', 'F'), 'Gm': ('G', 'Bb', 'D'), 'A7': ('A', 'C#', 'E'), 'Am': ('A', 'C', 'E'), 'F': ('F', 'A', 'C'), 'C': ('C', 'E', 'G'), 'G': ('G', 'B', 'D'), 'Dm': ('D', 'F', 'A'), 'E': ('E', 'G#', 'B')}
music = np.zeros(N, 'float32'); BPM = 84; beat = 60 / BPM
ORDER = sorted(G, key=lambda k: G[k]['start']); starts = [G[k]['start'] for k in ORDER] + [DUR]
PROG = ['Dm', 'Bb', 'F', 'C', 'Gm', 'Bb', 'Dm', 'A7', 'Dm']   # one chord per breath group: romance in a minor key, E (dominant) on the "asli jung" question
for si in range(len(ORDER)):
    s0, s1 = starts[si], starts[si + 1]; ch = [NOTE[x] for x in CHORD[PROG[si % len(PROG)]]]
    put(music, strings(ch[0] / 2, s1 - s0 + 1.2), s0, .5); put(music, strings(ch[1] / 2, s1 - s0 + 1.2), s0, .3); put(music, strings(ch[2], s1 - s0 + 1.2), s0, .18)
    tt = s0; step = 0; arp = [0, 1, 2, 1, 2, 0, 1, 2]
    while tt < s1 - .05:
        f = ch[arp[step % 8]] * (2 if step % 8 >= 4 else 1); put(music, pluck(f, 1.2, .26 if step % 4 == 0 else .14), tt); tt += beat / 2; step += 1
put(music, strings(55.0, DUR + 1.0, .6), 0, .4); put(music, strings(73.42, DUR + 1.0, .5), 0, .3); put(music, strings(110.0, DUR + 1.0, .5), 0, .22); put(music, strings(164.8, DUR + 1.0, .3), 0, .12)   # steady drone: no hole between group chords
music[:int(.3 * SR)] *= np.linspace(0, 1, int(.3 * SR))
tail = strings(110.0, 3.2, .6) + strings(220.0, 3.2, .35); put(music, tail, G[ORDER[-1]]['end'] + .1, 1.0); put(music, pluck(440.0, 2.5, .5), G[ORDER[-1]]['end'] + .1)
put(music, drum(.5, .5, 48), G['g5']['words'][min(9, len(G['g5']['words']) - 1)][1] - .05); put(music, drum(.5, .55, 48), G['g6']['words'][min(3, len(G['g6']['words']) - 1)][1])   # the 'but' and the stamp
fx = {k: n1(load(f'{A}/sfx/{k}.wav')) for k in ('cut_hit_rumble', 'fit_bell_small_bell', 'hover_tick_mid', 'logo_sting_soft_bloom', 'mallet_marimba', 'pro_pop_in_round', 'pro_shimmer_m2', 'pro_sub_drop_soft', 'pro_tap_soft', 'pro_whoosh_big_windy', 'reverse_swell_short', 'whoosh_fast_crisp')}
sfx = np.zeros(N, 'float32')
def _spoken(t0, t1): return any(w[1] - .05 < t1 and w[2] + .05 > t0 for k in G for w in G[k]['words'])
ORD = sorted(G, key=lambda k: G[k]['start']); END0 = G[ORD[-1]]['end'] + .55
for i in range(1, len(ORD)):
    _T = G[ORD[i]]['start'] - .12                      # scene cut = a hair before the first word of the next group
    if not _spoken(_T - .03, _T + .1): put(sfx, fx['pro_tap_soft'], _T - .01, .35)
    if not _spoken(_T - .3, _T - .1): put(sfx, fx['whoosh_fast_crisp'], _T - .28, .16)
put(sfx, fx['cut_hit_rumble'], .05, .3)                                              # calendar page slams in
put(sfx, fx['pro_pop_in_round'], 1.12, .35)                                          # the question mark
s1 = G['g2']['start'] - .12
for k in range(8):                                                                   # countdown ticks while the ring fills (g2)
    if not _spoken(s1 + .3 + k * .45, s1 + .45 + k * .45): put(sfx, fx['hover_tick_mid'], s1 + .3 + k * .45, .3)
for i in (3, 6, 11): put(sfx, fx['pro_pop_in_round'], wt('g3', i) - .05, .35)       # three role plates
put(sfx, fx['reverse_swell_short'], G['g4']['start'] - .1, .3)                      # trident rises
put(sfx, fx['fit_bell_small_bell'], wt('g4', 8), .35)
put(sfx, fx['pro_whoosh_big_windy'], wt('g5', 9) - .1, .3); put(sfx, fx['pro_sub_drop_soft'], wt('g5', 9), .4)   # the strip slides to August
put(sfx, fx['cut_hit_rumble'], wt('g6', 3), .35)                                     # NO OFFICIAL CHANGE stamp
for i in range(3): put(sfx, fx['hover_tick_mid'], G['g7']['start'] + .1 + i * .2, .3)   # three conflicting bars
put(sfx, fx['pro_pop_in_round'], wt('g8', 5), .3); put(sfx, fx['pro_pop_in_round'], wt('g8', 9), .3)   # poll options
put(sfx, fx['logo_sting_soft_bloom'], END0 + .05, .55)                              # end card
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.28 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
m_act = uniform_filter1d(act, int(.25 * SR)); duck = 1 - .72 * m_act; bed = (music - .6 * band(music, 1200, 4500) * m_act) * duck
sfx_d = sfx * (1 - .97 * uniform_filter1d(act, int(.12 * SR))); sfx_d[int((G['g9']['end'] + .2) * SR):] = sfx[int((G['g9']['end'] + .2) * SR):]
d = int(.022 * SR); bR = np.concatenate([np.zeros(d, 'float32'), bed[:-d]])
mixL = voice + .5 * (.85 * bed + .15 * bR) + .55 * sfx_d; mixR = voice + .5 * (.15 * bed + .85 * bR) + .55 * sfx_d
# sidechain safety limiter: wherever the voice is speaking, the non-voice bus is held >= 17 dB under it (fast attack, short release)
from scipy.ndimage import minimum_filter1d
def _rms(x, w): return np.sqrt(np.maximum(0, uniform_filter1d(x.astype('float64') ** 2, int(w * SR))))
_ev = _rms(voice, .06); _vt = .1 * float(np.median(_ev[_ev > _ev.max() * .05])); _va = _ev > _vt
_restL = mixL - voice; _restR = mixR - voice; _er = _rms((_restL + _restR) / 2, .06) + 1e-9
_g = np.where(_va, np.minimum(1.0, _ev * 10 ** (-15 / 20) / _er), 1.0)
_g = uniform_filter1d(minimum_filter1d(_g, int(.14 * SR)), int(.05 * SR)).astype('float32')
mixL = voice + _restL * _g; mixR = voice + _restR * _g
# voice-over-rest report on 250 ms windows inside spoken words
oth = (mixL + mixR) / 2 - voice; rat = []; rat_t = []; raw = []
for k in G:
    for w in G[k]['words']:
        a, b = int(w[1] * SR), int(w[2] * SR)
        for i in range(a, max(a + 1, b - int(.25 * SR)) + 1, int(.125 * SR)):
            j = min(b, i + int(.25 * SR)); vv = voice[i:j]; oo = oth[i:j]
            if len(vv) < SR // 20: continue
            rms_v = float(np.sqrt((vv ** 2).mean())); rms_o = float(np.sqrt((oo ** 2).mean())); raw.append((round(i / SR, 2), rms_v, rms_o))
thr = 0.3 * float(np.median([r[1] for r in raw])); [(rat_t.append(t_), rat.append(20 * np.log10(max(1e-9, a_) / max(1e-9, b_)))) for t_, a_, b_ in raw if a_ >= thr]
os.makedirs(R + '/out', exist_ok=True); st = np.stack([mixL, mixR], 1); sf.write(R + '/out/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
_k = .9 / (np.abs(st).max() + 1e-9); sf.write(R + '/out/stem_voice.wav', (voice * _k).astype('float32'), SR); sf.write(R + '/out/stem_rest.wav', (((mixL + mixR) / 2 - voice) * _k).astype('float32'), SR)   # exact stems at the mix-pre scale, for tools/mix_stem_check.py
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', R + '/out/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-2.2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
_gain = -14.0 + .45 - float(js['input_i'])      # ONE constant gain to -14 LUFS (loudnorm's own pass can run dynamically and change the voice/bed ratio), then a peak limiter at -2.2 dBTP
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', R + '/out/mix-pre.wav', '-af', f"volume={_gain:.3f}dB,alimiter=limit=0.776:attack=5:release=90:level=disabled", '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(lufs=lufs, true_peak=tp, has_voice=bool(voice.any()), voice_over_rest_db=(dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)) if voice.any() else None), lowest=[(rat_t[i], round(float(rat[i]), 1)) for i in np.argsort(rat)[:14]], auditioned=False)
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
if not os.path.exists(PAGE): print('no page render yet, mux skipped'); sys.exit(0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '22', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), '-movflags', '+faststart', OUT], check=True); print('done', OUT)
