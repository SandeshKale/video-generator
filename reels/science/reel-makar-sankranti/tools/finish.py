#!/usr/bin/env python3
"""Mix for Makar Sankranti: cloned voice (audio/voice.wav) + a synth festive score (tanpura drone, tabla-like pulse, sitar-like pluck arp, pad, kite sparkle)
+ synthesized SFX on picture moments, ducked under the voice (voice-activity duck + 1.2-4.5 kHz carve), 2-pass loudnorm -14 LUFS / -1.2 dBTP, stereo;
then mux onto the page render at exactly 60.00 s, 30 fps, CRF 18, +faststart.
usage: python3 tools/finish.py <page.mp4> [out.mp4]"""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, lfilter
from scipy.ndimage import uniform_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
WORK = os.environ.get('WORK', '/tmp/claude-0/s/697901682895/scratchpad/mix'); os.makedirs(WORK, exist_ok=True)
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
def lp(x, f): return sosfilt(butter(2, f / (SR / 2), output='sos'), x).astype('float32')
voice = np.zeros(N, 'float32'); v = load(A + '/voice.wav'); voice[:min(N, len(v))] = v[:N]
def compress(x, thr_db=-26.0, ratio=3.5, att=.008, rel=.09):
    e = np.sqrt(np.maximum(lfilter([1 - np.exp(-1 / (att * SR))], [1, -np.exp(-1 / (att * SR))], x * x), 1e-12))
    er = np.sqrt(np.maximum(lfilter([1 - np.exp(-1 / (rel * SR))], [1, -np.exp(-1 / (rel * SR))], x * x), 1e-12)); e = np.maximum(e, er)
    ref = np.abs(x).max(); lv = 20 * np.log10(e / ref); g = np.where(lv > thr_db, (thr_db - lv) * (1 - 1 / ratio), 0.0)
    return (x * 10 ** (g / 20)).astype('float32')
voice = compress(voice); voice *= .89 / (np.abs(voice).max() + 1e-9)
# ---- score: D major pentatonic (Bhoopali), 96 BPM. Tanpura drone from 0, pulse from the maths, pluck arp, pad at the kites, sparkle + final chord ----
BPM = 96; beat = 60 / BPM; SUBG = float(os.environ.get('SUBG', '.3'))
def wk(g, sub, n=0):
    ws = [w for w in G[g]['words'] if sub in w[0]]; return ws[min(n, len(ws) - 1)][1] if ws else G[g]['start']
def pluck(f, d=.6, g=1.0, bright=1.0):
    n = int(d * SR); t = np.arange(n) / SR; y = (np.sin(2 * np.pi * f * t) + .5 * bright * np.sin(4 * np.pi * f * t) + .3 * bright * np.sin(6 * np.pi * f * t) + .12 * bright * np.sin(8 * np.pi * f * t)) * np.exp(-t / .22)
    y[:96] *= np.linspace(0, 1, 96); return (y * g).astype('float32')
def tanpura(f, d=3.0):
    n = int(d * SR); t = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * k * t + .3 * k) / k ** 1.2 for k in range(1, 7)) * np.exp(-t / 1.6) * np.minimum(1, t / .01); return y.astype('float32')
def pad(f, d, g=.3):
    n = int(d * SR); t = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * k * (1 + .002 * k) * t + k) / k for k in (1, 2, 3, 4)); env = np.minimum(1, t / 1.0) * np.minimum(1, (d - t) / 1.0); return (y * env * g / 2).astype('float32')
def subd(f, d):
    n = int(d * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * f * t) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .2)).astype('float32')
def dha(d=.4):
    n = int(d * SR); t = np.arange(n) / SR; f = 70 + 60 * np.exp(-t / .05); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .14)).astype('float32')
def tin(d=.25):
    n = int(d * SR); t = np.arange(n) / SR; return ((np.sin(2 * np.pi * 520 * t) + .5 * np.sin(2 * np.pi * 780 * t)) * np.exp(-t / .05)).astype('float32')
rng = np.random.default_rng(7)
def click(d=.04):
    n = int(d * SR); return (band(rng.standard_normal(n).astype('float32'), 2500, 9000) * np.exp(-np.arange(n) / SR / .008)).astype('float32')
def whoosh(d=.5):
    n = int(d * SR); t = np.arange(n) / SR; x = rng.standard_normal(n).astype('float32'); y = band(x, 600, 5000) * np.sin(np.pi * t / d) ** 2; return y.astype('float32')
def thud(d=.45):
    n = int(d * SR); t = np.arange(n) / SR; f = 90 + 90 * np.exp(-t / .03); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) + .25 * band(rng.standard_normal(n).astype('float32'), 800, 3000) * np.exp(-t / .03)).astype('float32')
def bell(f=1318.5, d=1.4):
    n = int(d * SR); t = np.arange(n) / SR; return ((np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.76 * t) + .25 * np.sin(2 * np.pi * f * 5.4 * t)) * np.exp(-t / .5) * np.minimum(1, t / .003)).astype('float32')
PENT = [293.66, 329.63, 370.0, 440.0, 493.88]  # D E F# A B
music = np.zeros(N, 'float32'); musL = np.zeros(N, 'float32'); musR = np.zeros(N, 'float32'); kk = dha(); tn = tin()
t_pulse = 0.0; t_arp = G['g2']['start']; t_pad = G['g3']['start']; t_end = G['g10']['start']
k = 0; t = 0.0
DR = [73.42, 110.0]
while t < DUR - .1:
    if k % 4 == 0: put(musL, tanpura(DR[0], 3.2), t, .5); put(musR, tanpura(DR[1], 3.2), t + .02, .45)
    if k % 4 == 2: put(musL, tanpura(DR[1], 3.0), t, .35); put(musR, tanpura(DR[0] * 2, 3.0), t + .02, .3)
    if k % 4 == 0: put(musL, subd(36.71, beat * 4), t, SUBG); put(musR, subd(36.71, beat * 4), t, SUBG)
    if t >= t_pulse - .01:
        if k % 2 == 0: put(music, kk, t, .22)
        if k % 4 in (1, 3): put(music, tn, t + beat * .5, .10)
    if t >= t_arp - .01:
        pat = [0, 2, 1, 3, 2, 4, 3, 1]
        for h in (0, .5):
            i = (2 * k + int(h * 2)) % 8; f = PENT[pat[i]] * (2 if (t >= t_pad and i % 4 == 3) else 1)
            put(musL if i % 2 == 0 else musR, pluck(f, .5, .13, 1.2), t + h * beat); put(musR if i % 2 == 0 else musL, pluck(f * 1.003, .5, .06, 1.2), t + h * beat + .01)
    k += 1; t += beat
for bar in range(int(DUR / (beat * 4)) + 1):
    t0 = bar * beat * 4
    if t0 >= t_pad - beat * 4 and t0 < t_end + 1:
        for f, gg in ((146.83, .5), (220.0, .4), (293.66, .3)): put(musL, pad(f * 1.003, beat * 4 + .8, .25), t0, gg); put(musR, pad(f * .997, beat * 4 + .8, .25), t0, gg)
music[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))
musL += music; musR += music
TH = DUR - 1.0
for f in (146.83, 220.0, 293.66, 440.0, 587.33): put(musL, pluck(f, 1.0, .6, 1.3), TH); put(musR, pluck(f * 1.004, 1.0, .6, 1.3), TH + .008)
put(musL, bell(587.33, 1.6), TH, .35); put(musR, bell(587.33, 1.6), TH + .01, .35)
fx = {'click': click(), 'whoosh': whoosh(), 'thud': thud(), 'bell': bell(), 'bellhi': bell(1760.0, 1.2), 'tin': tn}
fx = {k_: n1(v_) for k_, v_ in fx.items()}
sfx = np.zeros(N, 'float32')
put(sfx, fx['thud'], wk('g1', 'नहीं'), .5)                                  # the 14 is struck
put(sfx, fx['bell'], wk('g1', 'पंद्रह'), .35)                               # the 15 is circled
put(sfx, fx['click'], wk('g2', 'नौ') , .5)                                   # sun marker reaches the evening bar
put(sfx, fx['thud'], wk('g2', 'पंचांग'), .45); put(sfx, fx['thud'], wk('g2', 'त्योहार'), .45)   # the two stamps
for w in ('लोहड़ी', 'संक्रांति', 'पोंगल'): put(sfx, fx['click'], wk('g3', w), .55)
put(sfx, fx['click'], wk('g4', 'बाईस'), .55); put(sfx, fx['tin'], wk('g4', 'उन्नीस'), .35)
put(sfx, fx['click'], wk('g5', 'इकतीस'), .55); put(sfx, fx['bell'], wk('g5', 'बारह'), .3)
tc0 = wk('g6', 'आधा') - .2
for i in range(0, 24, 3): put(sfx, fx['click'], tc0 + i * (2.9 / 24), .22)       # the 24 half-minute cells fill
put(sfx, fx['whoosh'], wk('g7', 'खिसक') - .4, .3); put(sfx, fx['bell'], wk('g7', 'चौबीस', 1), .3)
put(sfx, fx['click'], wk('g7b', '6'), .5); put(sfx, fx['whoosh'], wk('g7b', 'लीप') - .2, .3); put(sfx, fx['thud'], wk('g7b', 'रात'), .45); put(sfx, fx['bell'], wk('g7b', '15'), .3)   # 6 h late, leap-year jump back, lands at night
put(sfx, fx['bellhi'], wk('g8', 'पतंग'), .25); put(sfx, fx['click'], wk('g8', 'तिल-गुड़', 0), .5); put(sfx, fx['click'], wk('g8', 'तिल-गुड़', 1), .5); put(sfx, fx['bellhi'], wk('g8', 'सूरज'), .25)
put(sfx, fx['click'], wk('g9', '14'), .55); put(sfx, fx['click'], wk('g9', '15'), .55); put(sfx, fx['click'], wk('g9', 'कमेंट'), .55); put(sfx, fx['whoosh'], wk('g9', 'भेजो') - .2, .35)
for w in ('लाइक', 'शेयर', 'सब्सक्राइब'): put(sfx, fx['click'], wk('g10', w), .7)
put(sfx, fx['thud'], G['g10']['start'] + .55, .3)                           # recap card replaces the clip
# a quiet tap + airy swish on every picture cut
CUTS = json.load(open(A + '/cuts.json')) if os.path.exists(A + '/cuts.json') else []
for c in CUTS: put(sfx, fx['click'], c, .3); put(sfx, lp(fx['whoosh'], 3000), c - .2, .12)
# ---- ducking + stereo ----
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .03).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
def _sh(x, n): return np.concatenate([x[n:], np.zeros(n, 'float32')]) if n > 0 else np.concatenate([np.zeros(-n, 'float32'), x[:n]])
act_d = np.maximum.reduce([act, _sh(act, int(.12 * SR)), _sh(act, int(.25 * SR)), _sh(act, -int(.12 * SR))])   # duck starts 0.25 s before a word and holds 0.12 s after
m_act = uniform_filter1d(act_d, int(.14 * SR)); duck = 1 - float(os.environ.get("DUCK", ".8")) * m_act; dk = np.where(np.arange(N) / SR > max(DUR - 1.0, G['g10']['end'] + .35), 1.0, duck).astype('float32'); _tt = np.arange(N) / SR; _lo = ((_tt > G['g10']['end'] - 1.4) & (_tt < G['g10']['end'] + .5)).astype('float32'); dk = (dk * (1 - .55 * uniform_filter1d(_lo, int(.25 * SR)))).astype('float32'); bedL = (musL - .7 * band(musL, 1200, 4500) * m_act) * dk; bedR = (musR - .7 * band(musR, 1200, 4500) * m_act) * dk; bed = (bedL + bedR) / 2
# stereo width (earshot: nearly mono): a decorrelated, high-passed 17 ms copy of the bed goes +side on L, -side on R
_side = np.concatenate([np.zeros(int(.017 * SR), 'float32'), bed[:-int(.017 * SR)]]); _side = _side - lp(_side, 400); bedL = bedL + .55 * _side; bedR = bedR - .55 * _side
sfx_d = sfx * (1 - .97 * uniform_filter1d(act_d, int(.06 * SR)))   # SFX also duck 0.25 s ahead of a word (cut whooshes must not touch a first syllable)

G_BED = float(os.environ.get('BED', '.18')); G_FX = float(os.environ.get('FX', '.15'))
mixL = voice + G_BED * bedL + G_FX * sfx_d; mixR = voice + G_BED * bedR + G_FX * sfx_d
oth = (mixL + mixR) / 2 - voice; rat = []; RT = []; vmax = np.sqrt((voice ** 2).mean())
for i in range(0, N - int(.25 * SR), int(.125 * SR)):
    j = i + int(.25 * SR); vv = voice[i:j]; oo = oth[i:j]; vr = np.sqrt((vv ** 2).mean())
    if vr < vmax * .6: continue
    rat.append(20 * np.log10(vr / max(1e-9, np.sqrt((oo ** 2).mean())))); RT.append(i / SR)
for j in np.argsort(rat)[:6]:
    i0 = int(RT[j] * SR); i1 = i0 + int(.25 * SR); rm = lambda x: 20 * np.log10(np.sqrt((x[i0:i1] ** 2).mean()) + 1e-9)
    print('worst %.2f s  voice %.1f  bed %.1f  sfx %.1f dBFS' % (RT[j], rm(voice), rm(G_BED * (bedL + bedR) / 2), rm(G_FX * sfx_d)))
st = np.stack([mixL, mixR], 1); sf.write(WORK + '/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', WORK + '/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', WORK + '/mix-pre.wav', '-af', f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', '48000', '-ac', '2', A + '/final.wav'], check=True)
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(lufs=lufs, true_peak=tp, voice_over_rest_db=dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)), auditioned=False)
rep['worst_windows_s'] = [round(RT[j], 2) for j in np.argsort(rat)[:5]]; json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-t', '60', '-movflags', '+faststart', OUT], check=True); print('done', OUT)
