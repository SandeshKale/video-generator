#!/usr/bin/env python3
"""Mix for reel-maa-ki-awaaz: cloned voice (audio/voice.wav) + warm score (C-major pentatonic marimba plucks, soft pad on C / Am / F / G, a quiet two-beat heartbeat pulse
that is the 'maa' motif and drops out while the text message is discussed) + earshot-made SFX (MIT, code-made) on picture moments, ducked under the voice,
2-pass loudnorm -14 LUFS / -2.0 dBTP, stereo; then mux onto the page render. usage: python3 tools/finish.py [page.mp4] [out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE = sys.argv[1] if len(sys.argv) > 1 else R + '/out/page.mp4'; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
TMP = '/tmp/maa_mix'; os.makedirs(TMP, exist_ok=True)
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); G = {g['id']: g for g in TM['groups']}
def wf(g, frag, fb=None):
    for w in G[g]['words']:
        if frag in w[0]: return w[1]
    return G[g]['start'] + 1.0 if fb is None else fb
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
def marimba(f, d=1.6, g=.4):
    n = int(d * SR); tt = np.arange(n) / SR; y = np.sin(2 * np.pi * f * tt) * np.exp(-tt / .38) + .30 * np.sin(2 * np.pi * 4 * f * tt) * np.exp(-tt / .08) + .1 * np.sin(2 * np.pi * 9.2 * f * tt) * np.exp(-tt / .04)
    y[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return (y * g).astype('float32')
def pad(f, d, g=.3):
    n = int(d * SR); tt = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * k * tt + k) / k for k in (1, 2, 3)); env = np.minimum(1, tt / 1.4) * np.minimum(1, (d - tt) / 1.4); return (y * env * g / 3).astype('float32')
def pluck(f, d=3.5, g=.5):
    n = int(d * SR); tt = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * k * tt + k) * (1 / k) * np.exp(-tt / (1.6 / (1 + .35 * k))) for k in (1, 2, 3, 4, 5, 6)); y[:int(.006 * SR)] *= np.linspace(0, 1, int(.006 * SR)); return (y * g).astype('float32')
def thump(g=.5):
    n = int(.22 * SR); tt = np.arange(n) / SR; f = 62 - 22 * tt / .22; y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .07); y[:int(.003 * SR)] *= np.linspace(0, 1, int(.003 * SR)); return (y * g).astype('float32')
C3 = 130.81; PENT = [0, 2, 4, 7, 9]
def pn(k, root): return root * 2 ** (((k // 5) * 12 + PENT[k % 5]) / 12)
music = np.zeros(N, 'float32'); BPM = 72; beat = 60 / BPM
ORDER = sorted(G, key=lambda k: G[k]['start']); starts = [G[k]['start'] for k in ORDER] + [DUR]
CH = [1, 0.8909 * 1.0, 1.3348, 1.4983]      # C, A(minor-ish root via ratio .89 ~ Bb?) replaced below by simple roots
ROOTS = [C3, C3 * 5 / 3 / 2 * 2 / 2 * 2, C3 * 4 / 3, C3 * 3 / 2 / 2 * 2]        # C, A, F, G (an octave-equivalent set)
for si, gid in enumerate(ORDER):
    r = [C3, C3 * 5 / 3, C3 * 4 / 3, C3 * 3 / 2][si % 4]; r = r / 2 if r > C3 * 1.5 else r
    put(music, pad(r * 2, starts[si + 1] - starts[si] + 1.2, .36), starts[si], 1.0)
TEXT = [(wf('g1', 'मैसेज') - .1, wf('g1', 'आवाज़') - .1), (wf('g6', 'मैसेज', 33) - .1, G['g6']['end'] + .2), (G['g7']['start'], G['g7']['start'] + 3.0)]
tt = 0.0; k = 0
while tt < DUR - 2:                                         # heartbeat: lub-dub every 1.67 s, quietly, absent in the 'text' windows
    if not any(a <= tt < b for a, b in TEXT): put(music, thump(.30), tt); put(music, thump(.2), tt + .26)
    tt += beat * 2; k += 1
pat = [4, 2, 3, 5, 4, 2, 6, 5, 3, 4, 7, 5]
tt = .8; k = 0
while tt < DUR - 3:
    if not any(a <= tt < b for a, b in TEXT): put(music, marimba(pn(pat[k % len(pat)] + 5, C3), 1.8, .30), tt)
    put(music, pluck(C3 / 2 if (k // 2) % 2 == 0 else C3 * .75, 3.6, .5), tt) if k % 2 == 0 else None
    tt += beat; k += 1
music[:int(.3 * SR)] *= np.linspace(0, 1, int(.3 * SR))
put(music, pad(C3 * 2, 4.2, .5) + pad(C3 * 3, 4.2, .3), G[ORDER[-1]]['end'] + .05, 1.0)
fx = {k: n1(load(f'{A}/sfx/{k}.wav')) for k in ('bell_desk', 'heal_chime', 'hover_tick_mid', 'logo_sting_soft_bloom', 'swipe_hand', 'pro_pop_in_round', 'pro_sub_drop_soft', 'pro_tap_soft')}
sfx = np.zeros(N, 'float32')
put(sfx, fx['pro_sub_drop_soft'], .05, .30)                                                    # hook lands
for gid in ORDER[1:]: put(sfx, fx['pro_tap_soft'], G[gid]['start'] - .1, .22); pass           # scene changes: a soft tap + a hand-swipe whoosh that peaks on the dissolve
for gid in ('g2', 'g4', 'g8', 'g9', 'g10'): put(sfx, fx['swipe_hand'], G[gid]['start'] - .46, .5)      # footage scene fading out
for gid in ('g3', 'g7', 'g8', 'g9', 'g10'): put(sfx, fx['swipe_hand'], G[gid]['start'] - .12, .5)      # footage scene dissolving in
put(sfx, fx['swipe_hand'], DUR - 3.0 - .03, .5)                                                          # end card                                                                                                  # into the end card                  # scene changes: a soft tap
put(sfx, fx['pro_pop_in_round'], wf('g1', 'मैसेज') - .05, .3); put(sfx, fx['pro_pop_in_round'], wf('g1', 'आवाज़') - .05, .3)
for i in range(8): put(sfx, fx['hover_tick_mid'], wf('g2', 'स्कैन', G['g2']['start'] + 3) + i * .3, .16)   # fMRI scan ticks
put(sfx, fx['heal_chime'], wf('g4', 'माँ', G['g4']['start'] + 2.6) - .05, .3)                  # the mother's-voice brain lights up
put(sfx, fx['pro_pop_in_round'], wf('g6', 'आमने', G['g6']['start'] + 1.2), .3); put(sfx, fx['pro_pop_in_round'], wf('g6', 'फ़ोन', G['g6']['start'] + 2.6), .3)
put(sfx, fx['pro_tap_soft'], wf('g6', 'मैसेज', G['g6']['start'] + 4.6), .3)
for i in range(3): put(sfx, fx['pro_pop_in_round'], G['g7']['start'] + 1.9 + i * 1.1, .24)
put(sfx, fx['bell_desk'], wf('g9', 'कॉल', G['g9']['start'] + 3) - .05, .3)                       # the call
put(sfx, fx['logo_sting_soft_bloom'], DUR - 3.0 + .05, .5)                                        # end card
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.30 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
from scipy.ndimage import maximum_filter1d
m_act = uniform_filter1d(maximum_filter1d(act, int(.35 * SR)), int(.12 * SR)); duck = 1 - .90 * m_act; bed = (music - .6 * band(music, 1200, 4500) * m_act) * duck
sfx_d = sfx * (1 - .97 * uniform_filter1d(act, int(.2 * SR))); e0 = int((G['g10']['end'] + .2) * SR); sfx_d[e0:] = sfx[e0:]
d = int(.012 * SR); bR = np.concatenate([np.zeros(d, 'float32'), bed[:-d]])
mixL = voice + .34 * (.6 * bed + .4 * bR) + .42 * sfx_d; mixR = voice + .34 * (.4 * bed + .6 * bR) + .42 * sfx_d
oth = (mixL + mixR) / 2 - voice; rat = []; LOW = []; VRMS = float(np.sqrt((voice[np.abs(voice) > .02 * np.abs(voice).max()] ** 2).mean()))
for k in G:
    for w in G[k]['words']:
        a, b = int(w[1] * SR), int(w[2] * SR)
        for i in range(a, max(a + 1, b - int(.25 * SR)) + 1, int(.125 * SR)):
            j = min(b, i + int(.25 * SR)); vv = voice[i:j]; oo = oth[i:j]
            if len(vv) < SR // 20 or np.sqrt((vv ** 2).mean()) < .35 * VRMS: continue
            LOW.append((i / SR, w[0])); rat.append(20 * np.log10(max(1e-9, np.sqrt((vv ** 2).mean())) / max(1e-9, np.sqrt((oo ** 2).mean()))))
if os.environ.get('DBG'):
    for t0 in (40.95, 55.05):
        a=int(t0*SR); b=a+int(.25*SR); f=lambda x: round(20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-9),1)
        print('DBG', t0, 'voice', f(voice), 'bed', f(.34*(.6*bed+.4*bR)), 'sfx', f(.42*sfx_d), 'm_act', round(float(m_act[a:b].mean()),2), 'duck', round(float(duck[a:b].mean()),2))
st = np.stack([mixL, mixR], 1); sf.write(TMP + '/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', TMP + '/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', TMP + '/mix-pre.wav', '-af', f"loudnorm=I=-14:TP=-2.0:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', '48000', A + '/final.wav'], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(lufs=lufs, true_peak=tp, voice_over_rest_db=dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)), auditioned=False)
print('lowest windows', [(round(LOW[j][0], 2), LOW[j][1], round(rat[j], 1)) for j in np.argsort(rat)[:5]]); json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
if not os.path.exists(PAGE): print('no page render yet, mux skipped'); sys.exit(0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '23', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-t', '60', '-movflags', '+faststart', OUT], check=True); print('done', OUT)
