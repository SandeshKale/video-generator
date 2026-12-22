#!/usr/bin/env python3
"""Mix for the Sona gira reel: cloned voice + a synth santoor-over-tanpura bed (raag Bhupali notes, a new genre for this channel) + earshot-bank SFX
placed on the page's own events (site/events.json), voice-activity ducking with a 1.2-4.5 kHz carve, 2-pass loudnorm -14 LUFS / -1.2 dBTP, stereo;
then mux onto the page render at exactly 60.00 s. usage: python3 tools/finish.py page.mp4 [out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'; TMP = os.environ.get('TMPD', '/tmp/sona'); os.makedirs(TMP, exist_ok=True)
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); G = {g['id']: g for g in TM['groups']}
EV = json.load(open(R + '/site/events.json'))
def load(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR: x = resample_poly(x, SR, sr)
    return x.astype('float32')
def put(buf, x, t, g=1.0):
    i = int(round(t * SR)); j = min(len(buf), i + len(x))
    if i < 0: x = x[-i:]; i = 0
    if i < len(buf): buf[i:j] += x[:j - i] * g
def n1(x): return x / (np.abs(x).max() + 1e-9)
def band(x, lo, hi): return sosfilt(butter(2, [lo / (SR / 2), hi / (SR / 2)], btype='band', output='sos'), x).astype('float32')
voice = np.zeros(N, 'float32'); v = load(A + '/voice.wav'); voice[:min(N, len(v))] = v[:N]; voice *= .89 / (np.abs(voice).max() + 1e-9)
rng = np.random.default_rng(5)
def santoor(f, d=1.6, g=1.0):          # struck string: slightly inharmonic partials, fast decay of the highs, a second soft strike (the santoor "double")
    n = int(d * SR); tt = np.arange(n) / SR; y = np.zeros(n)
    for k, a in ((1, 1), (2, .55), (3, .32), (4, .18), (5.02, .1), (6.05, .06)):
        y += a * np.sin(2 * np.pi * f * k * (1 + .0007 * k * k) * tt) * np.exp(-tt * (1.6 + 1.5 * k))
    y[:int(.002 * SR)] *= np.linspace(0, 1, int(.002 * SR)); y2 = np.zeros(n); o = int(.07 * SR); y2[o:] = y[:-o] * .35
    return ((y + y2) * g).astype('float32')
def tanpura(f, d, g=.25):              # drone with a buzzy (jawari) upper spectrum, slow swell
    n = int(d * SR); tt = np.arange(n) / SR; y = np.zeros(n)
    for k in range(1, 12): y += np.sin(2 * np.pi * f * k * tt + k) / (k ** 1.15) * (1 + .3 * np.sin(2 * np.pi * .23 * k * tt))
    env = np.minimum(1, tt / 1.5) * np.minimum(1, (d - tt) / 1.5); return (y * env * g / 4).astype('float32')
BHUP = [0, 2, 4, 7, 9]; SA = 220.0
def note(k): return SA * 2 ** (((k // 5) * 12 + BHUP[k % 5]) / 12)
music = np.zeros(N, 'float32'); BPM = 96; beat = 60 / BPM
put(music, tanpura(SA / 2, DUR + 1, .35), 0); put(music, tanpura(SA * 3 / 4, DUR + 1, .18), .3)        # Sa + Pa drone the whole way
T280 = next(e['t'] for e in EV if e['k'] == 'glock' and e['t'] > G['g4']['w0'])                      # musical hole right before "₹280"
END = G['g12']['w0'] - .3
pats = [[5, 7, 6, 4, 5, 3, 4, 2], [5, 6, 8, 7, 6, 5, 4, 5], [7, 6, 5, 4, 3, 4, 5, 2]]
tt = 0.0; step = 0
while tt < END:
    if not (T280 - .9 < tt < T280):
        p = pats[(step // 16) % 3]; k = p[step % 8]; g = .22 if step % 4 == 0 else .13
        put(music, santoor(note(k), 1.4, g), tt)
        if step % 2 == 1 and step % 8 > 3: put(music, santoor(note(k + 1), 1.2, .07), tt + beat / 4)   # quick tremolo grace
    if step % 2 == 0:   # soft low pulse
        n = int(.5 * SR); x = np.arange(n) / SR; put(music, (np.sin(2 * np.pi * SA / 4 * x) * np.minimum(1, x / .03) * np.exp(-x / .2)).astype('float32'), tt, .28)
    tt += beat / 2; step += 1
# close: a slow Bhupali cadence ringing under the end card, then the loop line
for i, k in enumerate((7, 6, 5, 4, 5)): put(music, santoor(note(k), 2.4, .24), END + .2 + i * .42)
put(music, santoor(note(5), 3.5, .55), G['g13']['w1'] + .1); put(music, santoor(note(0), 3.5, .6), G['g13']['w1'] + .1); put(music, santoor(note(7), 3.5, .4), G['g13']['w1'] + .1)
music[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR)); music[-int(.4 * SR):] *= np.linspace(1, 0, int(.4 * SR))
FX = {k: n1(load(f'{A}/sfx/{k}.wav')) for k in ('boom', 'whoosh', 'punch', 'glock', 'coins', 'thock', 'tick', 'flip')}
GAIN = {'boom': .16, 'whoosh': .24, 'punch': .4, 'glock': .12, 'coins': .3, 'thock': .22, 'tick': .15, 'flip': .16, 'stamp': .3, 'cut': .07}
sfx = np.zeros(N, 'float32')
for e in EV:
    k = e['k']; t = e['t']
    if k == 'stamp': put(sfx, FX['punch'], t, .2); put(sfx, FX['thock'], t, .15)
    elif k == 'cut': put(sfx, FX['whoosh'][int(.06 * SR):], t - .12, GAIN[k])
    else: put(sfx, FX[k], t, GAIN[k])
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
m_act = uniform_filter1d(act, int(.25 * SR)); bed = (music - .8 * band(music, 1200, 4500) * m_act) * (1 - .82 * m_act)
sfx_d = sfx * (1 - .85 * uniform_filter1d(act, int(.08 * SR)))
d = int(.022 * SR); bR = np.concatenate([np.zeros(d, 'float32'), bed[:-d]])
MG = float(os.environ.get('MG', '.24'))
mixL = voice + MG * (.75 * bed + .25 * bR) + .40 * sfx_d; mixR = voice + MG * (.25 * bed + .75 * bR) + .40 * sfx_d
oth = (mixL + mixR) / 2 - voice; rat = []; rt = []; vmax = np.sqrt((voice ** 2).mean())
for i in range(0, N - int(.25 * SR), int(.125 * SR)):
    j = i + int(.25 * SR); vv = voice[i:j]; oo = oth[i:j]; vr = np.sqrt((vv ** 2).mean())
    if vr < vmax * .6: continue
    rat.append(20 * np.log10(vr / max(1e-9, np.sqrt((oo ** 2).mean())))); rt.append(i / SR)
st = np.stack([mixL, mixR], 1); pre = TMP + '/mix-pre.wav'; sf.write(pre, st / (np.abs(st).max() + 1e-9) * .9, SR)
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', pre, '-af', 'loudnorm=I=-14:TP=-2.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', f"loudnorm=I=-14:TP=-2.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', '-t', '60', A + '/final.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-t', '60', '-movflags', '+faststart', OUT], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(measured_on='delivered mp4 (aac)', lufs=lufs, true_peak=tp, voice_over_rest_db=dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)), auditioned=False)
rep['worst']=[(round(float(rt[j]),2),round(float(rat[j]),1)) for j in np.argsort(rat)[:6]]
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep); print('done', OUT)
