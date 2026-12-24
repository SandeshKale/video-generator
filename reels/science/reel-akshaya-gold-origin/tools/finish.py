#!/usr/bin/env python3
"""Mix for reel-akshaya-gold-origin: cloned voice (audio/voice.wav) + "forge" score (slow D drone pad, bell arpeggio that gains a voice per scene)
+ synthesized event SFX placed on the same word cues the page uses; music/SFX ducked under the voice (voice-activity, look-ahead);
2-pass loudnorm -14 LUFS, stereo; then mux onto the page render.   usage: python3 tools/finish.py [page.mp4] [out.mp4]
SFX are numpy-synthesized (no third-party audio); earshot critiques the result separately (qa/earshot.txt)."""
import os, sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import uniform_filter1d, maximum_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'; SR = 48000; DUR = 60.0; N = int(DUR * SR); TMP = '/tmp/ak5'; os.makedirs(TMP, exist_ok=True)
PAGE = sys.argv[1] if len(sys.argv) > 1 else TMP + '/page.mp4'; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
TM = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); GR = TM['groups']; NG = len(GR)
def sa(i): return 0.0 if i == 0 else max(GR[i - 1]['end'] - .05, GR[i]['start'] - .14)
def sb(i): return DUR if i >= NG - 1 else sa(i + 1)
def W(gi, sub, f=.5):
    for w in GR[gi]['words']:
        if any(s in w[0] for s in sub.split('|')): return w[1]
    print('cue miss', gi, sub); return GR[gi]['w0'] + (GR[gi]['w1'] - GR[gi]['w0']) * f
def load(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR:
        from scipy.signal import resample_poly; x = resample_poly(x, SR, sr)
    return x.astype('float32')
def put(buf, x, t, g=1.0):
    i = max(0, int(t * SR)); j = min(len(buf), i + len(x))
    if i < len(buf): buf[i:j] += x[:j - i] * g
def band(x, lo, hi): return sosfilt(butter(2, [lo / (SR / 2), hi / (SR / 2)], btype='band', output='sos'), x).astype('float32')
def lp(x, f): return sosfilt(butter(2, f / (SR / 2), btype='low', output='sos'), x).astype('float32')
def T(d): return np.arange(int(d * SR)) / SR
rng = np.random.RandomState(5)
voice = np.zeros(N, 'float32')
if os.path.exists(A + '/voice.wav'): v = load(A + '/voice.wav'); voice[:min(N, len(v))] = v[:N]
else: print('NO VOICE YET')
# ---------------- synthesized sounds ----------------
def bell(f, d=1.4, g=1.0):
    t = T(d); y = (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / .25) + .25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / .12)) * np.exp(-t / (d / 4.2)); y[:int(.003 * SR)] *= np.linspace(0, 1, int(.003 * SR)); return (y * g).astype('float32')
def pop(g=1.0): t = T(.16); return (np.sin(2 * np.pi * (300 + 900 * np.exp(-t / .02)) * t) * np.exp(-t / .045) * g).astype('float32')
def tick(g=1.0): t = T(.05); return (np.sin(2 * np.pi * 2300 * t) * np.exp(-t / .006) * g + .3 * rng.randn(len(t)) * np.exp(-t / .004) * g).astype('float32')
def thud(d=.7, g=1.0): t = T(d); f = 70 + 120 * np.exp(-t / .04); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .22) + .35 * rng.randn(len(t)) * np.exp(-t / .01); return (y * g).astype('float32')
def sub(d=1.6, g=1.0): t = T(d); y = np.sin(2 * np.pi * 46 * t) * np.exp(-t / .9) * np.minimum(1, t / .02); return (y * g).astype('float32')
def swell(d=2.0, g=1.0, lo=200, hi=3500): t = T(d); y = band(rng.randn(len(t)).astype('float32'), lo, hi) * (t / d) ** 2 * np.minimum(1, (d - t) / .08); return (y * g / (np.abs(y).max() + 1e-9)).astype('float32')
def whoosh(d=.5, g=1.0): t = T(d); y = band(rng.randn(len(t)).astype('float32'), 500, 6000) * np.sin(np.pi * t / d) ** 2; return (y * g / (np.abs(y).max() + 1e-9)).astype('float32')
def crash(d=1.8, g=1.0): t = T(d); y = band(rng.randn(len(t)).astype('float32'), 1500, 9000) * np.exp(-t / .5); return (y * g / (np.abs(y).max() + 1e-9)).astype('float32')
def pad(f, d, g=.3, ph=0.0, det=1.0):
    t = T(d); y = sum(np.sin(2 * np.pi * f * det * k * t + k * .7 + ph) / k for k in (1, 2, 3, 4)) * (1 + .15 * np.sin(2 * np.pi * .2 * t)); env = np.minimum(1, t / 1.6) * np.minimum(1, (d - t) / 1.6); return (y * env * g / 3).astype('float32')
def pluck(f, d=.9, g=1.0): t = T(d); y = (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / .15)) * np.exp(-t / .32); y[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return (y * g).astype('float32')
# ---------------- score: D drone + pentatonic bell arp, one extra voice per scene ----------------
BPM = 72; beat = 60 / BPM
ROOTS = [73.42, 73.42, 87.31, 87.31, 98.0, 98.0, 110.0, 82.41, 73.42]       # D2 F2 G2 A2 E2 D2
SC = [0, 3, 5, 7, 10]
def pent(k, root): return root * 2 ** (((k // 5) * 12 + SC[k % 5]) / 12)
def build(ch):          # ch 0 = left, 1 = right: decorrelated pad (phase + 0.35 % detune), alternating arp accents, shared kick/sub
    music = np.zeros(N, 'float32'); arp = np.zeros(N, 'float32')
    for si in range(NG):
        s0, s1 = sa(si), sb(si); root = ROOTS[si % len(ROOTS)]
        put(music, pad(root, s1 - s0 + 1.2, .55, ph=ch * 1.9, det=1 + ch * .0035), s0 - .1, .55); put(music, pad(root * 1.5, s1 - s0 + 1.2, .28, ph=ch * 2.6, det=1 - ch * .0035), s0 - .1, .28)
        put(music, sub(1.1, 1.0), s0 - .3, .2)                                       # sub drop at every scene start (low end for phones with a real sub and for the earshot spectrum)
        if si >= 1:
            tt = s0; step = 0; pat = [0, 2, 4, 2, 3, 1, 4, 2]
            while tt < s1 - .05:
                acc = .14 if step % 4 == 0 else .07; side = 1.25 if (step % 2) == ch else .75
                put(arp, pluck(pent(pat[step % 8] + 10, root), .9, acc * side), tt); tt += beat * 2; step += 1
    music[:int(.4 * SR)] *= np.linspace(0, 1, int(.4 * SR)); arp[:int(.4 * SR)] *= np.linspace(0, 1, int(.4 * SR))
    put(music, bell(293.66, 4.0, .5) + bell(440.0, 4.0, .35) + bell(587.33, 4.0, .3), GR[-1]['end'] + .15)
    return music, arp
musL, arpL = build(0); musR, arpR = build(1)
# ---------------- event SFX on the page's own cues ----------------
sfx = np.zeros(N, 'float32'); hitb = np.zeros(N, 'float32'); ev = []
def E(t, x, g): put(sfx, x, t, g); ev.append(round(float(t), 2))
E(.05, sub(1.8), .5); E(.3, bell(880, 1.4), .18)
for i in range(1, NG):
    a = sa(i); E(a - .12, whoosh(.45), .12)
E(sa(1) + .35, pop(), .3)
rate1 = min(1.4, max(.55, 4.9 / (sb(1) - sa(1))))
for k in range(0, 53, 14): E(sa(1) + (2.9 + .025 * k) / rate1, tick(), .3)                 # beta-decay ticks (every 3rd) on the clip's own timetable
E(W(2, 'सत्रह|17') - .1, pop(), .35); E(W(2, 'तेरह|13') - .1, bell(660, 1.2), .25)
c0 = W(0, 'टक्कर|टक्क', .1) - .1; E(c0 - 1.0, swell(1.0, 1, 200, 3000), .25); E(c0, crash(1.0), .3); E(c0, sub(1.4), .4)
a2 = sa(2); flash = W(2, 'टकराए|टकरा') - .05; E(flash - 1.4, swell(1.4, 1, 300, 5000), .3); E(flash, crash(1.4), .35); E(flash, sub(1.8), .5)
E(W(3, 'सोना') - .15, pop(), .3); E(W(3, 'प्लैटिनम|प्लेटिनम') - .15, pop(), .3)
E(W(4, 'एक|1') - .1, pop(), .3); E(W(4, 'सैकड़ों|सैकड़') - .2, swell(1.2, 1, 400, 2500), .4)
for k, w in enumerate(('गैस', 'सूरज', 'अंगूठी')): E(W(5, w) - .2, pop(), .33)
a6 = sa(6); tn = W(6, 'इकतीस|31')
for k in range(3): E(a6 + .3 + k * (3.4 / 3) * (1 + .15 * rng.rand()), tick(), .16 + .1 * rng.rand())      # coin clinks while they fall
for k in range(2): E(tn - .1 + k * 1.3 / 2, tick(), .12)                                                   # odometer ticks
E(W(6, 'अक्षय') - .02, thud(.9), .7); E(W(6, 'अक्षय') - .02, crash(1.0), .25)
a7 = sa(7); tf = W(7, 'मैग्नेटार', .15) - .2; E(tf - 1.0, swell(1.0, 1, 150, 2000), .35); E(tf, thud(1.0), .5); E(tf, crash(.9), .25); E(tf, sub(1.6), .4)
te = W(8, 'रील|भेजिए', .3) - .25; E(te, bell(880, 2.2), .4); E(te, bell(1320, 2.2), .2)
for w in ('लाइक', 'शेयर', 'सब्सक्राइब'): E(W(8, w) - .08, pop(), .38)
END = GR[-1]['end'] + .35; E(END, thud(1.2), .9); E(END, sub(4.5), 1.0); E(END, bell(587.33, 3.4, 1.0), .5); E(END, bell(880.0, 3.4, 1.0), .3); E(END + .02, crash(1.2), .22)
# ---------------- duck under voice ----------------
ve = uniform_filter1d(np.abs(voice), int(.05 * SR)); act = (ve > ve.max() * .012).astype('float32'); la = int(.12 * SR); act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, 'float32')]))
m_act = uniform_filter1d(act, int(.25 * SR)); m_act = np.maximum(m_act, .9 * uniform_filter1d(maximum_filter1d(act, int(.3 * SR)), int(.15 * SR))); DK = float(os.environ.get('DK', '.9')); duck = 1 - DK * m_act; from scipy.ndimage import maximum_filter1d
act_h = uniform_filter1d(maximum_filter1d(act, int(.5 * SR)), int(.2 * SR)); arp_duck = 1 - .95 * act_h
def mkbed(mus, arp): return (mus - .6 * band(mus, 1200, 4500) * m_act) * duck + arp * arp_duck
bedL = mkbed(musL, arpL); bedR = mkbed(musR, arpR)
TT = np.arange(N) / SR; drone = (np.sin(2 * np.pi * 55 * TT) * (.7 + .3 * np.sin(2 * np.pi * TT / 7.0)) * (1 - .5 * m_act) * np.minimum(1, TT / 2.0) * float(os.environ.get('DRN', '.085'))).astype('float32'); bedL = bedL + drone; bedR = bedR + drone; bed = (bedL + bedR) / 2
from scipy.ndimage import maximum_filter1d
act_h = uniform_filter1d(maximum_filter1d(act, int(.5 * SR)), int(.2 * SR)); sfx_d = sfx * (1 - .95 * act_h)
for tt in (W(6, 'अक्षय') - .02,):
    i, j = int((tt - .05) * SR), int((tt + 1.2) * SR); sfx_d[i:j] = sfx[i:j] * (1 - .6 * act_h[i:j])
d = int(.012 * SR); bR = np.concatenate([np.zeros(d, 'float32'), bedR[:-d]]); bL = bedL
G_MUS = float(os.environ.get('MUS', '.9'))
mixL = voice + G_MUS * (.8 * bL + .2 * bR) + .3 * sfx_d; mixR = voice + G_MUS * (.2 * bL + .8 * bR) + .3 * sfx_d
oth = (mixL + mixR) / 2 - voice; rat = []; LOW = []; VRMS = float(np.sqrt((voice[np.abs(voice) > .02 * np.abs(voice).max()] ** 2).mean())) if voice.any() else 1
for g in GR:
    for w in g['words']:
        a, b = int(w[1] * SR), int(w[2] * SR)
        for i in range(a, max(a + 1, b - int(.25 * SR)) + 1, int(.125 * SR)):
            j = min(b, i + int(.25 * SR)); vv = voice[i:j]; oo = oth[i:j]
            if len(vv) < SR // 20 or np.sqrt((vv ** 2).mean()) < .35 * VRMS: continue
            LOW.append((i / SR, w[0])); rat.append(20 * np.log10(max(1e-9, np.sqrt((vv ** 2).mean())) / max(1e-9, np.sqrt((oo ** 2).mean()))))

if os.environ.get('DBG'):
    for tt in (13.9,14.1,14.28,14.5):
        i=int(tt*SR); j=i+int(.25*SR); print(tt,'voice',float(np.sqrt((voice[i:j]**2).mean())),'bed',float(np.sqrt(((G_MUS*bed)[i:j]**2).mean())),'sfx',float(np.sqrt(((.42*sfx_d)[i:j]**2).mean())))
    print([e for e in ev if 12<e<17])
st = np.stack([mixL, mixR], 1); sf.write(TMP + '/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', TMP + '/mix-pre.wav', '-af', 'loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', TMP + '/mix-pre.wav', '-af', f"loudnorm=I=-14:TP=-2.0:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", '-ar', str(SR), '-ac', '2', A + '/final.wav'])
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', A + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m2)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m2)[-1])
rep = dict(lufs=lufs, true_peak=tp, has_voice=bool(voice.any()), voice_over_rest_db=(dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(np.min(rat)), 1), n=len(rat)) if rat else None), sfx_events=len(ev))
if rat: print('lowest windows', [(round(LOW[j][0], 2), LOW[j][1], round(rat[j], 1)) for j in np.argsort(rat)[:5]])
json.dump(rep, open(A + '/mix-report.json', 'w'), indent=1); print('mix', rep)
if not os.path.exists(PAGE): print('no page render yet, mux skipped'); sys.exit(0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', A + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-ac', '2', '-t', str(DUR), '-movflags', '+faststart', OUT])
print('wrote', OUT)
