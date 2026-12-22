#!/usr/bin/env python3
"""Mix for "Kal raat jo laal bindu dikhega, wo taara nahi, Mangal hai" (Observatory Night score).
Cloned voice (audio/voice.wav) + code-made score + code-made SFX keyed to the real words (site/timing.js display words, Whisper words as fallback),
ducked under the voice (voice-activity duck incl. a hold past the very last word + 1.2-4.5 kHz carve + a measured cap), 2-pass loudnorm -14 LUFS / TP <= -1.0,
stereo, exactly 60.00 s; then muxed onto the page render (30 fps, CRF 18, +faststart).
usage: python3 tools/finish.py <page.mp4|-> [out.mp4]
env (tests only): AUD=<dir with voice.wav, timeline.json, cuts.json> TIMING=<timing.js> OUTA=<dir for final.wav/mix-report/events.json> SPEC=<events-spec.md path> WORK=<scratch>

Sound brief (observatory at night, not festival): low sub drone + slow bowed open-fifth pad (D minor-ish, 72 bpm feel), sparse glass/vibraphone motif,
radar blip -> rising lock click+bell on the red dot (g1 'mangal'), tempo-locked bike-engine pulse under g4 that fades when the year odometer starts (g5),
tick odometers on g3/g5, light-speed sweep + 0.4 s hole in the bed + one clean impact in g6, bright bell on 5 min 38 s, quiet bar-grow ticks (g7),
curved-path whoosh (g8), open-air pad (g9), warm kalimba motif (g10), resolved outro motif + three clicks on LIKE / SHARE / SUBSCRIBE (g11).
Not auditioned by ear: only measured."""
import os, sys, json, subprocess, re, unicodedata, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, lfilter, fftconvolve
from scipy.ndimage import uniform_filter1d, minimum_filter1d, maximum_filter1d
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.environ.get('AUD', R + '/audio'); OUTA = os.environ.get('OUTA', R + '/audio'); os.makedirs(OUTA, exist_ok=True)
SPEC = os.environ.get('SPEC', OUTA + '/events-spec.md')
SR = 48000; DUR = 60.0; N = int(DUR * SR)
PAGE = sys.argv[1] if len(sys.argv) > 1 else '-'; OUT = sys.argv[2] if len(sys.argv) > 2 else R + '/reel.mp4'
WORK = os.environ.get('WORK', '/tmp/claude-0/s/697901682895/scratchpad/mangal/mix'); os.makedirs(WORK, exist_ok=True)
TJS = os.environ.get('TIMING', R + '/site/timing.js')
TM = json.loads(open(TJS).read()[len('window.TIMING='):-1]); G = {g['id']: g for g in TM['groups']}
TLJ = json.load(open(A + '/timeline.json'))['sentences']; RAW = {s['group']: s['words'] for s in TLJ}
PLACEHOLDER = os.environ.get('PLACEHOLDER', '0') == '1'

# ------------------------------------------------------------------ word lookup (never crashes)
def _nm(s): return unicodedata.normalize('NFD', s).replace('\u093c', '')          # strip nukta so फ़ = फ
MISS = []
def _find(g, sub, n):
    subs = [_nm(x) for x in sub.split('|')]
    for src in (G[g]['words'], RAW.get(g, [])):
        ws = [w for w in src if any(s in _nm(w[0]) for s in subs)]
        if ws: return ws[max(-len(ws), min(n, len(ws) - 1))]
    MISS.append((g, sub, n)); return None
def wk(g, sub, n=0):
    w = _find(g, sub, n); return float(w[1]) if w else float(G[g]['start'])
def we(g, sub, n=0):
    w = _find(g, sub, n); return float(w[2]) if w else float(G[g]['start']) + .6
def gs(g): return float(G[g]['start'])
def ge(g): return float(G[g]['end'])

# ------------------------------------------------------------------ dsp helpers
rng = np.random.default_rng(11)
def load(p):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR:
        from scipy.signal import resample_poly; x = resample_poly(x, SR, sr)
    return x.astype('float32')
def n1(x): return (x / (np.abs(x).max() + 1e-9)).astype('float32')
def band(x, lo, hi): return sosfilt(butter(2, [max(20, lo) / (SR / 2), min(hi, SR / 2 - 100) / (SR / 2)], btype='band', output='sos'), x).astype('float32')
def lp(x, f, o=2): return sosfilt(butter(o, f / (SR / 2), output='sos'), x).astype('float32')
def hp(x, f, o=2): return sosfilt(butter(o, f / (SR / 2), btype='high', output='sos'), x).astype('float32')
def T(d): return np.arange(int(d * SR)) / SR
def fade(x, a=.004, b=.01):
    x = x.copy(); na = min(len(x), int(a * SR)); nb = min(len(x), int(b * SR))
    if na: x[:na] *= np.linspace(0, 1, na)
    if nb: x[-nb:] *= np.linspace(1, 0, nb)
    return x
def mkbus(): return [np.zeros(N, 'float32'), np.zeros(N, 'float32')]
def put2(bus, x, t, g=1.0, pan=0.0):
    """x mono (pan -1..1, equal power) or (xl, xr) tuple"""
    i = int(round(t * SR))
    if i >= N or i + (len(x[0]) if isinstance(x, tuple) else len(x)) <= 0: return
    if isinstance(x, tuple): parts = (x[0] * g, x[1] * g)
    else: th = (pan + 1) * np.pi / 4; parts = (x * g * np.cos(th), x * g * np.sin(th))
    for ch in (0, 1):
        p = parts[ch]; s = 0
        if i < 0: s = -i; p = p[s:]
        i0 = max(i, 0); j = min(N, i0 + len(p)); bus[ch][i0:j] += p[:j - i0]
def sweepnoise(d, fc, q=.4, seg=28):
    """band-limited noise whose centre follows fc(u), u in 0..1"""
    n = int(d * SR); x = rng.standard_normal(n).astype('float32'); out = np.zeros(n, 'float32'); u = np.arange(n) / n
    for i in range(seg + 1):
        c = i / seg; w = np.clip(1 - np.abs(u - c) * seg, 0, 1).astype('float32')
        f = float(fc(c)); out += band(x, f * (1 - q), f * (1 + q)) * w
    return out

# ------------------------------------------------------------------ instruments
def glass(f, d=1.6, g=1.0):                                    # glass harmonica / vibraphone ping, slightly inharmonic, soft tremolo
    t = T(d); y = (np.sin(2 * np.pi * f * t) + .28 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / .35) + .12 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / .18)) * np.exp(-t / (d * .32))
    y *= 1 + .16 * np.sin(2 * np.pi * 4.6 * t) * np.minimum(1, t / .3); return fade(y * g, .003, .08)
def vibe(f, d=1.4, g=1.0):                                     # vibraphone bar
    t = T(d); y = (np.sin(2 * np.pi * f * t) + .45 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t / .12) + .15 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t / .05)) * np.exp(-t / (d * .38))
    y *= 1 + .22 * np.sin(2 * np.pi * 5.2 * t); return fade(y * g, .002, .06)
def kalimba(f, d=1.0, g=1.0):                                  # warm thumb piano
    t = T(d); y = (np.sin(2 * np.pi * f * t) + .22 * np.sin(2 * np.pi * f * 5.9 * t) * np.exp(-t / .03) + .1 * np.sin(2 * np.pi * f * 2 * t)) * np.exp(-t / (d * .3)); return fade(y * g, .002, .05)
def marimba(f, d=.45, g=1.0):
    t = T(d); y = (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t / .03)) * np.exp(-t / (d * .3)); return fade(y * g, .001, .03)
def bell(f=1318.5, d=1.6, g=1.0):
    t = T(d); y = (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / .5) + .25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / .25)) * np.exp(-t / (d * .3)); return fade(y * g, .002, .1)
def bowed(f, d, g=1.0, det=0.0):                               # slow bowed string pad: additive saw-ish, vibrato, long attack/release, low-passed
    t = T(d); tt = t + 0.00028 * np.sin(2 * np.pi * (4.6 + (f % 7) * .05) * t); y = np.zeros(len(t), 'float32')
    for k in range(1, 9): y += np.sin(2 * np.pi * f * (1 + det) * k * tt + k * 1.7) / k ** 1.25
    env = np.minimum(1, t / 1.5) ** 1.4 * np.minimum(1, (d - t) / 1.7) ** 1.4; y *= env * (1 + .07 * np.sin(2 * np.pi * (.13 + (f % 5) * .01) * t))
    return lp(y.astype('float32'), 2000) * g
def subtone(f, d, g=1.0):
    t = T(d); y = np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t); return (y * np.minimum(1, t / .6) * np.minimum(1, (d - t) / .6) * g).astype('float32')
def boom(d=.9, f0=95, f1=36, g=1.0):
    t = T(d); f = f1 + (f0 - f1) * np.exp(-t / .06); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (d * .3)); y += .2 * lp(rng.standard_normal(len(t)).astype('float32'), 400) * np.exp(-t / .02); return fade(y * g, .001, .1)
def thump(d=.32, f0=120, f1=52, g=1.0):
    t = T(d); f = f1 + (f0 - f1) * np.exp(-t / .035); return fade((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .1)).astype('float32') * g, .001, .03)
def click(d=.05, lo=2500, hi=9000, g=1.0):
    n = int(d * SR); return fade((band(rng.standard_normal(n).astype('float32'), lo, hi) * np.exp(-np.arange(n) / SR / .008)).astype('float32') * g, .0005, .01)
def tick(f=1650, g=1.0):                                       # odometer / metronome wood tick
    t = T(.07); y = np.sin(2 * np.pi * f * t) * np.exp(-t / .012) + .5 * band(rng.standard_normal(len(t)).astype('float32'), 1800, 7000) * np.exp(-t / .004); return fade(y.astype('float32') * g * .7, .0003, .01)
def blip(f0=1500, f1=1050, d=.5, g=1.0, echo=True):            # soft radar / sonar blip with echoes
    t = T(d); f = f1 + (f0 - f1) * np.exp(-t / .05); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .1) * np.minimum(1, t / .002)
    if echo:
        e = y.copy(); k1 = int(.21 * SR); k2 = int(.42 * SR); y = e.copy(); y[k1:] += e[:-k1] * .35; y[k2:] += e[:-k2] * .14
    return fade(y.astype('float32') * g, .001, .06)
def riser(d, f0, f1, g=1.0, noise=.5):                         # tone-cluster glissando + filtered noise swell
    t = T(d); u = t / d; f = f0 * (f1 / f0) ** u; y = (np.sin(2 * np.pi * np.cumsum(f) / SR) + .5 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)) * u ** 2.2
    y += noise * sweepnoise(d, lambda c: 500 * (3600 / 500) ** c, .45) * u ** 2.5 * 1.8; return fade(y.astype('float32') * g, .01, .02)
def clang(d=.9, g=1.0):                                        # clean light-arrives impact: low boom + glass chord + short noise
    y = boom(d, 120, 40, 1.0); t = T(d)
    for f, gg in ((880, .5), (1318.5, .3), (1760, .18)): y = y + np.sin(2 * np.pi * f * t) * np.exp(-t / .35) * gg * .6
    y += .5 * band(rng.standard_normal(len(t)).astype('float32'), 1200, 6000) * np.exp(-t / .05); return fade(y.astype('float32') * g, .0005, .15)
def whoosh_st(d, c0, c1, c2, p0=-.9, p1=.9, g=1.0):            # curved-path whoosh: filter centre c0->c1->c2, pan p0->p1
    x = sweepnoise(d, lambda c: c0 * (c1 / c0) ** (c * 2) if c < .5 else c1 * (c2 / c1) ** ((c - .5) * 2), .5) * np.sin(np.pi * np.linspace(0, 1, int(d * SR))) ** 1.6
    th = (np.linspace(p0, p1, len(x)) + 1) * np.pi / 4; return (x * np.cos(th) * g).astype('float32'), (x * np.sin(th) * g).astype('float32')
def engine(d, f_rev=1.0, g=1.0):
    """single-cylinder bike pulse locked to 16th notes at 72 bpm: low square-ish thump + filtered exhaust noise, accent pattern 1 / .35 / .6 / .35, a little rev-up at the start"""
    st = beat / 4; n = int(d / st); out = np.zeros(int(d * SR) + int(.4 * SR), 'float32'); pat = [1.0, .35, .62, .35]
    for i in range(n):
        u = min(1, i * st / 1.3); f = 46 + 16 * u * f_rev; t = T(.2); y = np.tanh(2.2 * np.sin(2 * np.pi * f * t)) * np.exp(-t / .055)
        y += .55 * band(rng.standard_normal(len(t)).astype('float32'), 140, 650) * np.exp(-t / .035); y = fade(y * pat[i % 4] * (.7 + .3 * u), .001, .03)
        k = int(i * st * SR); out[k:k + len(y)] += y
    return out[:int(d * SR)] * g
def revverb(L, Rr, rt=2.6, wet=1.0):
    nI = int(rt * SR); t = np.arange(nI) / SR; outs = []
    for x, sd in ((L, 1), (Rr, 2)):
        r2 = np.random.default_rng(100 + sd); ir = r2.standard_normal(nI).astype('float32') * np.exp(-t / (rt / 6.9)); ir = lp(ir, 5200) * np.minimum(1, t / .03); ir[:int(.018 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum()) + 1e-9; outs.append(fftconvolve(x, ir)[:N].astype('float32') * wet)
    return outs
def compress(x, thr_db=-26.0, ratio=3.5, att=.008, rel=.09):
    e = np.sqrt(np.maximum(lfilter([1 - np.exp(-1 / (att * SR))], [1, -np.exp(-1 / (att * SR))], x * x), 1e-12))
    er = np.sqrt(np.maximum(lfilter([1 - np.exp(-1 / (rel * SR))], [1, -np.exp(-1 / (rel * SR))], x * x), 1e-12)); e = np.maximum(e, er)
    ref = np.abs(x).max(); lv = 20 * np.log10(e / ref); g = np.where(lv > thr_db, (thr_db - lv) * (1 - 1 / ratio), 0.0)
    return (x * 10 ** (g / 20)).astype('float32')

# ------------------------------------------------------------------ voice + activity
voice = np.zeros(N, 'float32'); v = load(A + '/voice.wav'); voice[:min(N, len(v))] = v[:N]
voice = hp(voice, 70); voice = compress(voice); voice *= .89 / (np.abs(voice).max() + 1e-9)
ve = uniform_filter1d(np.abs(voice), int(.04 * SR)); vthr = float(np.percentile(ve[ve > ve.max() * .01], 60)) * .12 if (ve > ve.max() * .01).any() else ve.max() * .02
act_env = (ve > vthr).astype('float32')
act_w = np.zeros(N, 'float32')                                  # word spans from the timeline (soft word tails the envelope can miss)
for gid in G:
    for w in RAW.get(gid, []): act_w[max(0, int((w[1] - .04) * SR)):min(N, int((w[2] + .12) * SR))] = 1
act = np.maximum(act_env, act_w)
LAST_END = max(ge(g) for g in G)                                # the very last word: the duck holds until it is over
act[int(max(0, LAST_END - .6) * SR):min(N, int((LAST_END + .25) * SR))] = 1
def _sh(x, n): return np.concatenate([x[n:], np.zeros(n, 'float32')]) if n > 0 else np.concatenate([np.zeros(-n, 'float32'), x[:n]])
def quiet_near(t, win=.45, need=.10, lead=.05):
    """nearest time to t (within +-win) where the voice is silent for `need` s; soft cues are moved there (falls back to t)"""
    i0 = int(max(0, t - win) * SR); i1 = int(min(DUR - need - .05, t + win) * SR); k = int(need * SR); best = None
    cs = np.concatenate([[0], np.cumsum(act[i0:i1 + k])])
    for s in range(0, i1 - i0, int(.01 * SR)):
        if cs[min(len(cs) - 1, s + k)] - cs[s] == 0:
            tt = (i0 + s) / SR + lead
            if best is None or abs(tt - t) < abs(best - t): best = tt
    return t if best is None else best

# ------------------------------------------------------------------ timing / cue table
BPM = 72; beat = 60 / BPM; BED = mkbus(); AIR = mkbus(); REV = mkbus(); FXR = mkbus(); ENG = mkbus(); FX = mkbus(); EV = []
def ev(id_, g, anchor, t, kind, what): EV.append(dict(id=id_, group=g, anchor=anchor, t=round(float(t), 3), kind=kind, page=what))
def bar_t(t): return np.ceil((t - 1e-6) / beat) * beat         # next beat on the 72 bpm grid

# ---- bed: pad chords, sub drone, pulse, glass motif, air
CH = {'D': ([73.42, 110.0, 146.83, 220.0], [.9, .8, .6, .35], 440.0), 'Bb': ([58.27, 87.31, 116.54, 174.61], [.9, .8, .6, .4], 293.66),
      'Gm': ([49.0, 73.42, 98.0, 146.83], [.9, .8, .6, .4], 233.08), 'A': ([55.0, 82.41, 110.0, 164.81], [.9, .8, .6, .4], 220.0),
      'C': ([65.41, 98.0, 130.81, 196.0], [.9, .8, .6, .4], 293.66), 'F': ([87.31, 130.81, 174.61, 261.63], [.8, .7, .6, .5], 440.0),
      'Dsus': ([73.42, 110.0, 164.81, 220.0], [.9, .8, .6, .5], 329.63), 'Dmaj': ([73.42, 110.0, 185.0, 220.0], [.9, .8, .7, .6], 370.0)}
I_IMPACT = we('g6', 'सेकंड|सेंकेंड|second')                        # light reaches Mars = end of the word "सेकंड"
secs = [(0.0, 'D', .85, 'g1'), (gs('g2') - .4, 'Bb', .8, 'g2'), (gs('g3') - .4, 'Gm', .8, 'g3'), (gs('g4') - .4, 'D', .75, 'g4'), (gs('g5') - .3, 'Bb', .75, 'g5'),
        (gs('g6') - .4, 'A', .8, 'g6'), (I_IMPACT - .05, 'D', 1.0, 'g6b'), (gs('g7') - .4, 'Gm', .75, 'g7'), (gs('g8') - .4, 'C', .75, 'g8'),
        (gs('g9') - .6, 'Dsus', 1.0, 'g9'), (gs('g10') - .5, 'F', .9, 'g10'), (gs('g11') - .4, 'D', .85, 'g11')]
secs = sorted(secs, key=lambda s: s[0]); T_OUT = min(LAST_END + .22, DUR - 1.3)
for i, (t0, ch, gain, tag) in enumerate(secs):
    t1 = secs[i + 1][0] if i + 1 < len(secs) else T_OUT + .1; d = (t1 - t0) + 1.9; notes, gg, top = CH[ch]
    for f, g_ in zip(notes, gg):
        for ch_i, det in ((0, .0013), (1, -.0013)): put2(BED, bowed(f, d, .20 * g_ * gain, det), t0, 1.0, -1.0 + 2.0 * ch_i)
    put2(REV, bowed(top, d, .06 * gain, 0), t0, 1.0, (-.4 if i % 2 else .4))
# outro: resolved D major pad swelling after the last word, plus the bright motif
_od = max(2.6, DUR - T_OUT + .3)      # the end card can hold for several seconds after the last word: sustain the resolved chord to the end
put2(BED, bowed(146.83, _od, .30), T_OUT, 1.0, -.8); put2(BED, bowed(220.0, _od, .26), T_OUT, 1.0, .8)
put2(BED, bowed(293.66, _od, .22), T_OUT, 1.0, -.4); put2(BED, bowed(370.0, _od, .20), T_OUT, 1.0, .4)
# sub drone D1 + A1, breathing, from frame 0 (a hole is cut into it before the impact)
SUBG = float(os.environ.get('SUBG', '.15')); PULG = float(os.environ.get('PULG', '.12')); ARPG = float(os.environ.get('ARPG', '1.1'))
sub = subtone(36.71, DUR + 1, SUBG) + subtone(55.0, DUR + 1, SUBG * .28) * (1 + .3 * np.sin(2 * np.pi * .09 * T(DUR + 1))); put2(BED, sub[:N], 0, 1.0, 0)
# soft heartbeat pulse (not while the bike runs or the light travels)
PULSE = [(0.0, DUR - .8, 1.0)]                                   # one continuous soft pulse under the whole film (the cap + duck keep it under the voice)
bt = 0.0; k = 0
while bt < DUR - .5:
    for (a, b, lvl) in PULSE:
        if a <= bt < b: put2(BED, boom(.6, 90, 40, PULG * lvl * (1.0 if k % 4 == 0 else (.55 if k % 4 == 2 else .22))), bt, 1.0, 0)
    k += 1; bt += beat
# continuous 8th-note arpeggio on the current chord (vibraphone, ping-pong pan): the "music" the ear can hold on to, ducked under every word
ARPN = {'D': [293.66, 349.23, 440.0, 587.33], 'Bb': [233.08, 349.23, 466.16, 587.33], 'Gm': [196.0, 293.66, 392.0, 466.16], 'A': [220.0, 329.63, 440.0, 659.25],
        'C': [261.63, 392.0, 523.25, 659.25], 'F': [261.63, 349.23, 440.0, 523.25], 'Dsus': [293.66, 440.0, 493.88, 587.33], 'Dmaj': [293.66, 370.0, 440.0, 587.33]}
ARPP = [0, 2, 1, 3, 2, 1, 3, 1]; arp_secs = [(t0, ch) for (t0, ch, _g, _tag) in secs] + [(T_OUT, 'Dmaj')]
st8 = beat / 2; ai = 0; at = 0.0
while at < DUR - .6:
    ch_ = [c for (t0, c) in arp_secs if t0 <= at + .05][-1] if any(t0 <= at + .05 for (t0, c) in arp_secs) else 'D'
    f = ARPN[ch_][ARPP[ai % 8]]; put2(BED, vibe(f, 1.1, ARPG * (1.0 if ai % 2 == 0 else .7)), at, 1.0, -.7 + .35 * (ai % 5)); ai += 1; at += st8
# rhythmic "music" cues placed OUTSIDE the voice band (so they cost little loudness but read as music): a plucked bass line below 150 Hz and a hi-hat / shaker + glass-dust shimmer above 4.8 kHz
BASSN = {'D': (73.42, 110.0), 'Bb': (58.27, 87.31), 'Gm': (49.0, 73.42), 'A': (55.0, 82.41), 'C': (65.41, 98.0), 'F': (87.31, 130.81), 'Dsus': (73.42, 110.0), 'Dmaj': (73.42, 110.0)}
def bassp(f, d=.5, g=1.0):
    t = T(d); y = (np.sin(2 * np.pi * f * t) + .45 * np.sin(4 * np.pi * f * t) * np.exp(-t / .2) + .2 * np.sin(6 * np.pi * f * t) * np.exp(-t / .1)) * np.exp(-t / (d * .4)); return fade(y.astype('float32') * g, .004, .06)
def hat(d=.09, g=1.0):
    n = int(d * SR); return fade((hp(rng.standard_normal(n).astype('float32'), 5200, 3) * np.exp(-np.arange(n) / SR / .018)).astype('float32') * g, .0005, .01)
BP = [0, None, 1, None, 0, None, 1, 0]; ai = 0; at = 0.0
while at < DUR - .6:
    ch_ = [c for (t0, c) in arp_secs if t0 <= at + .05][-1] if any(t0 <= at + .05 for (t0, c) in arp_secs) else 'D'
    if BP[ai % 8] is not None: put2(BED, bassp(BASSN[ch_][BP[ai % 8]], .55, .55 * (1.0 if ai % 8 == 0 else .7)), at, 1.0, 0)
    put2(AIR, hat(.09 if ai % 2 else .14, (.35 if ai % 2 else .22) * (1.2 if ai % 4 == 3 else 1.0)), at + (0 if ai % 2 == 0 else .012), 1.0, -.35 + .7 * (ai % 2))
    ai += 1; at += st8
for tt_ in np.arange(0, DUR - 1, 4 * beat * 2): put2(AIR, hp(sweepnoise(1.8, lambda u: 6000 + 1500 * np.sin(2 * np.pi * u), .3), 5200) * np.sin(np.pi * np.linspace(0, 1, int(1.8 * SR))) ** 2 * .2, tt_, 1.0, -.6 + 1.2 * ((tt_ / (8 * beat)) % 2))
# glass motif A5 F5 D5 E5 (and an answering lower one), sparse, on the beat grid
MOT = [880.0, 698.46, 587.33, 659.25]
def motif(t0, octv=1.0, g=.26, step=1, n=4, pan0=-.5):
    for i in range(n): put2(REV, glass(MOT[i % 4] * octv, 2.0, g), bar_t(t0) + i * beat * step, 1.0, pan0 + .35 * i)
motif(gs('g2') + .6, 1.0, .26); motif(gs('g3') + .4, .5, .26, 1, 3, .3); motif(gs('g7') + 1.0, .5, .2, 1, 3, -.3); motif(gs('g9') + 1.4, 1.0, .22, 1, 4, -.4)
# open-air breath under g9 (and a hint of g10): band noise with a slow swell
air_a = gs('g9') - .6; air_d = (gs('g10') - air_a) + 1.5; air = band(rng.standard_normal(int(air_d * SR)).astype('float32'), 350, 2600) * (np.sin(np.pi * np.clip(T(air_d) / air_d, 0, 1)) ** 1.4) * (.7 + .3 * np.sin(2 * np.pi * .18 * T(air_d)))
put2(BED, (air * .09).astype('float32'), air_a, 1.0, 0); put2(BED, (air[::-1] * .05).astype('float32'), air_a + .1, 1.0, .0)

# ---- SFX: HARD = exact word anchors (the page verifies against these), SOFT = moved into the nearest silence
def hard(bus, x, t, g, pan=0.0): put2(bus, x, t, g, pan)
def soft(bus, x, t, g, pan=0.0, win=.45): tt = quiet_near(t, win); put2(bus, x, tt, g, pan); return tt
# g1 hook: radar sweeps -> red dot -> 'nahi' strike -> LOCK on 'mangal'
t_b1 = gs('g1') + .12; hard(FX, blip(1250, 900, .6, 1.0), t_b1, .5, -.4); ev('g1-blip1', 'g1', 'group start', t_b1, 'radar blip (soft)', 'rooftop sky scan / the dot is a faint hint')
t_b2 = wk('g1', 'बिंदु|बिन्दु|bindu'); hard(FX, blip(1700, 1250, .6, 1.0), t_b2, .6, .3); ev('g1-blip2', 'g1', 'बिंदु', t_b2, 'radar blip', 'the red dot becomes visible in the slit')
t_no = wk('g1', 'नहीं'); hard(FX, thump(.3, 140, 60, 1.0), t_no, .55, 0); ev('g1-nahi', 'g1', 'नहीं', t_no, 'low strike', '"सितारा नहीं": the star label is crossed out')
t_lock = wk('g1', 'मंगल'); hard(FX, click(.05, 2500, 9000, 1.0), t_lock - .02, .8, 0); hard(FX, blip(2200, 1500, .9, 1.0), t_lock, .8, 0)
for i, f in enumerate((1174.7, 1568.0, 2349.3)): hard(FXR, bell(f, 1.8, 1.0), t_lock + .05 + i * .07, .42 - .06 * i, (-.3, .3, 0)[i])
hard(FX, boom(1.4, 100, 38, 1.0), t_lock, .7, 0); ev('g1-lock', 'g1', 'मंगल', t_lock, 'LOCK: click + rising bell + radar ping + sub swell', 'lock ring snaps onto the red dot (spring), headline "तारा नहीं. मंगल."')
# g2 line-up: three pieces on their words, snap on "seedh", sunrise rise, "saari raat"
for nm, sub_, f, pan in (('सूर्य', 'सूर्य|सूरज', 880.0, .0), ('पृथ्वी', 'पृथ्वी|धरती', 587.33, -.5), ('मंगल', 'मंगल', 698.46, .5)):
    t_ = wk('g2', sub_); hard(FXR, glass(f, 1.6, 1.0), t_, .45, pan); ev('g2-' + nm, 'g2', nm, t_, 'glass note (piece appears)', {'पृथ्वी': 'Earth disc appears on the diagram', 'सूर्य': 'Sun disc appears', 'मंगल': 'Mars disc appears (rust)'}[nm])
t_fe = wk('g2', '19'); hard(FX, tick(1500, 1.0), t_fe, .55, .2); ev('g2-19', 'g2', '19', t_fe, 'date tick', '"19 फ़रवरी" date stamp lands')
t_sd = wk('g2', 'सीध'); hard(FX, click(.04, 1800, 6500, 1.0), t_sd, .6, 0); hard(FX, glass(1174.7, 1.2, 1.0), t_sd + .02, .3, 0); ev('g2-seedh', 'g2', 'सीध', t_sd, 'snap click + glass', 'the three bodies lock onto one straight line')
t_ug = wk('g2', 'उगेगा'); tt = soft(FX, riser(.9, 300, 1400, 1.0, .25), t_ug - .45, .35, .5); ev('g2-uge', 'g2', 'उगेगा', tt + .9, 'soft rising swell (ends at the rise)', 'Mars rise marker climbs at the ENE horizon (18:05 IST)')
t_sr = wk('g2', 'रात', -1); hard(FXR, glass(440.0, 2.2, 1.0), t_sr, .3, 0); ev('g2-raat', 'g2', 'रातभर', t_sr, 'low glass note', 'sky arc sweeps through the night / star-trail sweep')
# g3 distance question + odometer roll to 10,14,15,244 km
t_sv = wk('g3', 'सवाल'); hard(FXR, glass(587.33, 1.6, 1.0), t_sv, .3, -.3); hard(FXR, glass(659.25, 1.8, 1.0), t_sv + .28, .3, .3); ev('g3-sawaal', 'g3', 'सवाल', t_sv, 'two-note question (unresolved)', 'question headline "कितनी दूर?" appears')
t_dr = wk('g3', 'दूर'); tt = soft(FX, whoosh_st(.8, 500, 2200, 1000, -.6, .6, .5), t_dr - .15, .5, 0); ev('g3-door', 'g3', 'दूर', tt, 'stretch whoosh (soft)', 'Earth→Mars true-length lane draws across')
ta = wk('g3', 'लगभग'); tb = wk('g3', 'किलोमीटर|किलोमिटर|km'); n_ = 26
for i in range(n_):                                            # tick roll: dense in the middle, settling to land on "kilometre"
    u = i / (n_ - 1); tt = ta + (tb - ta - .05) * (u ** 1.15); hard(FX, tick(1500 + 900 * u, 1.0), tt, .5 * (.6 + .4 * np.sin(np.pi * min(1, u * 1.2))), -.3 + .6 * u)
hard(FX, bell(1568.0, 1.2, 1.0), tb, .4, 0); ev('g3-odo', 'g3', 'लगभग … किलोमीटर', ta, 'tick roll (26 ticks, ends on landing bell at "किलोमीटर")', f'km odometer rolls to 10,14,15,244 and lands at t={tb:.2f}')
for i in range(10): soft(FX, tick(1900 + 60 * i, 1.0), we('g3', 'किलोमीटर|किलोमिटर|km') + .1 + i * .07, .22, .4, .6)
ev('g3-moon', 'g3', 'after "किलोमीटर"', we('g3', 'किलोमीटर|किलोमिटर|km') + .1, 'quiet 10-tick row (soft)', '264 Moon-distance tick row runs along the lane')
# g4 bike: engine from "bike" until the odometer starts in g5
t_bk = wk('g4', 'मोटरसाइकिल|मोटर|बाइक|bike'); t_eng_a = bar_t(t_bk - .35); t_eng_b = gs('g5') + .35
eng = engine(t_eng_b - t_eng_a + .2, 1.0, 1.0) * np.minimum(1, T(t_eng_b - t_eng_a + .2) / .5) * np.clip((t_eng_b - t_eng_a + .2 - T(t_eng_b - t_eng_a + .2)) / 1.1, 0, 1)
put2(ENG, eng, t_eng_a, .6, -.1); ev('g4-engine', 'g4', 'मोटरसाइकिल', t_eng_a, 'bike engine pulse (16ths @ 72 bpm), rev-up then steady, fades out through g5 start', f'motorcycle appears on the road at "मोटरसाइकिल"; engine fully gone by t={t_eng_b:.2f}')
hard(FX, riser(.5, 90, 260, 1.0, .1), t_bk - .3, .35, .0)
t_60 = wk('g4', '60'); hard(FX, tick(1400, 1.0), t_60, .55, .3); ev('g4-60', 'g4', '60', t_60, 'speed-tag tick', '"60 km/h" speed tag pops')
t_mg = wk('g4', 'मंगल'); tt = soft(FX, whoosh_st(.6, 800, 2600, 1400, -.7, .7, .4), t_mg - .15, .4, 0); ev('g4-mars', 'g4', 'मंगल की ओर', tt, 'forward whoosh (soft)', 'arrow / road points toward Mars')
# g5 odometer
t_od0 = wk('g5', 'तक़रीबन|तकरीबन|लगभग'); t_193 = we('g5', '193|तिरानवे|सौ'); n_ = 22
for i in range(n_):
    u = i / (n_ - 1); tt = t_od0 + (t_193 - t_od0 - .05) * (u ** 1.1); hard(FX, tick(1350 + 700 * u, 1.0), tt, .5 * (.55 + .45 * np.sin(np.pi * min(1, u * 1.15))), .0)
hard(FX, bell(932.33, 1.6, 1.0), t_193, .42, 0); hard(FX, thump(.4, 100, 46, 1.0), t_193, .5, 0); ev('g5-193', 'g5', 'तक़रीबन … 193', t_od0, 'tick roll ends on bell+thump at the end of "193"', f'year odometer 2027→2220 rolls; "193" lands at t={t_193:.2f}')
t_y0 = wk('g5', 'साल', -1); t_y1 = we('g5', '2220|दो हज़ार|हजार', -1)
if t_y1 - t_y0 < .8: t_y0 = t_y1 - .9
for i in range(9): u = i / 8; hard(FX, tick(1800 - 500 * u, 1.0), t_y0 + (t_y1 - t_y0 - .05) * u, .38, .2)
hard(FXR, bell(466.16, 2.4, 1.0), t_y1, .4, 0); ev('g5-2220', 'g5', 'साल 2220', t_y1, 'short roll + low bell', '"2220" year lands on the odometer')
# g6 light: sweep, bell on first "5", rewind on "purana", hole, impact
T_HOLE = .4; T_SWEEP = 3.38; t_sw0 = wk('g6', 'रोशनी|रोशिनी|रौशनी|roshni'); t_sw1 = I_IMPACT - T_HOLE
hard(FX, riser(t_sw1 - t_sw0, 220, 5200, 1.0, .9), t_sw0, .55, 0); ev('g6-sweep', 'g6', 'light dot departs', t_sw0, 'light-speed rising sweep', f'light dot leaves Earth on the true-scale lane at "रोशनी" (printed ×{338 / (I_IMPACT - t_sw0):.0f} time compression), arrives at t={I_IMPACT:.2f} ({I_IMPACT - t_sw0:.2f} s run)')
for i_, f_ in enumerate((440.0, 523.25, 587.33, 698.46, 880.0, 1046.5, 1174.7, 1396.9, 1760.0)): hard(FXR, glass(f_, .9, 1.0), t_sw0 + (t_sw1 - t_sw0 - .12) * i_ / 8, .22, -.6 + .15 * i_)      # rising glass run on the sweep (tonal, so it reads as music)
t_5 = wk('g6', '5'); hard(FXR, bell(2093.0, 1.5, 1.0), t_5, .4, .2); ev('g6-5min', 'g6', '5 मिनट 38 सेकंड', t_5, 'bright bell', 'clock 5:38 starts / "5 मिनट 38 सेकंड" readout')
hard(FX, thump(.3, 140, 70, 1.0), I_IMPACT, .75, 0); hard(FX, clang(1.0, 1.0), I_IMPACT, .75, 0); hard(FXR, glass(1760.0, 2.2, 1.0), I_IMPACT + .02, .4, 0)
ev('g6-impact', 'g6', 'end of "सेकंड"', I_IMPACT, 'single clean impact (after a 0.4 s hole in the whole bed)', 'light dot reaches Mars (flash), clock reads 5:38')
ev('g6-hole', 'g6', 'before impact', I_IMPACT - T_HOLE, '0.4 s silence in bed and sweep', 'dot is in its last stretch before Mars; page keeps motion going')
t_pu = wk('g6', 'पुराना|पुराणा|purana', -1); tt = soft(FX, np.ascontiguousarray(glass(1318.5, 1.1, 1.0)[::-1]), t_pu - .6, .3, .3, .5); ev('g6-purana', 'g6', 'पुराना', tt + 1.1, 'reversed glass swell (soft)', 'Mars appears 5 minutes old: `−5:38` tag')
# g7 honest beat: bars grow
t_im = wk('g7', 'यह|कोई'); hard(FXR, marimba(146.83, 1.0, 1.0), t_im, .4, 0); ev('g7-honest', 'g7', 'यह (sentence start)', t_im, 'low marimba note', 'tone shifts to the honest caveat; bar chart frame appears')
BARS = [('2018', 'रिकॉर्ड|रिकार्ड', 392.0, 8), ('2025', 'नज़दीकी|नजदीकी|नजदिकी', 440.0, 8), ('2027', 'नहीं', 493.88, 8), ('2003', '2003', 329.63, 4)]
for i, (yr, sub_, f, nt) in enumerate(BARS):
    tw = wk('g7', sub_)
    for j in range(nt): hard(FX, marimba(f * (1 + .06 * j), .25, 1.0), tw + .03 * j + j * .045, .11 + .008 * j, -.5 + .33 * i)
    ev('g7-bar' + yr, 'g7', sub_.split('|')[0], tw, f'bar-grow tick set ({nt} ticks)', f'bar {yr} grows on this word' + (' (2003 = about half the others)' if yr == '2003' else ''))
t_ad = wk('g7', 'आधी'); hard(FXR, marimba(392.0, .6, 1.0), t_ad, .26, -.3); hard(FXR, marimba(293.66, .8, 1.0), t_ad + .16, .26, .3); ev('g7-half', 'g7', 'आधी', t_ad, 'descending two-note', 'ratio mark (≈1.8× closer) on the 2003 bar')
# g8 curved path
t_sd8 = wk('g8', 'सीधे'); hard(FX, tick(2200, 1.0), t_sd8, .35, -.5); ev('g8-straight', 'g8', 'सीधे', t_sd8, 'thin tick', 'straight dashed line to Mars drawn')
t_gh = wk('g8', 'घुमावदार|घुमावदर|घूमावदार'); tt = soft(FX, whoosh_st(1.3, 450, 3000, 900, -.9, .9, 1.0), t_gh - .25, .62, 0, .5); ev('g8-curve', 'g8', 'घुमावदार', tt, 'curved-path whoosh (soft, L→R, 1.3 s)', 'real transfer path curves out and in')
t_my = wk('g8', 'मंगलयान|मंगल'); 
for i, f in enumerate((783.99, 987.77, 1174.7)): hard(FXR, glass(f, 1.5, 1.0), t_my + i * .13, .34, -.3 + .3 * i)
ev('g8-yaan', 'g8', 'मंगलयान', t_my, 'three-note chime', 'Mangalyaan label + dates 5 Nov 2013 → 24 Sep 2014 on the path')
t_10 = wk('g8', '10|दस'); 
for i in range(3): hard(FX, tick(1500 - 120 * i, 1.0), t_10 + i * .11, .3, .3)
ev('g8-10m', 'g8', '10 महीने', t_10, 'three clock ticks', '"10 months" tag on the path')
# g9 where to look
t_pu9 = wk('g9', 'पूर्व|पूरब'); hard(FXR, glass(440.0, 2.0, 1.0), t_pu9, .4, -.7); ev('g9-east', 'g9', 'पूर्व', t_pu9, 'compass glass note (left)', 'sky chart: east horizon marker')
t_br = wk('g9', 'बृहस्पति|ब्रहस्पति|बृहस्पती'); hard(FXR, bell(392.0, 2.4, 1.0), t_br, .38, .3); ev('g9-jupiter', 'g9', 'बृहस्पति', t_br, 'warm low bell', 'Jupiter (brighter dot) highlighted on the chart')
t_nr = wk('g9', 'नारंगी|नारंगि|narangi'); hard(FX, blip(1500, 1050, .6, 1.0), t_nr, .5, .2); ev('g9-orange', 'g9', 'नारंगी', t_nr, 'radar blip', 'orange dot highlighted')
t_m9 = wk('g9', 'मंगल', -1); hard(FX, click(.05, 2500, 9000, 1.0), t_m9 - .02, .7, 0); hard(FX, blip(2200, 1500, .9, 1.0), t_m9, .7, 0)
for i, f in enumerate((1174.7, 1568.0, 2349.3)): hard(FXR, bell(f, 1.8, 1.0), t_m9 + .05 + i * .07, .36 - .05 * i, (-.3, .3, 0)[i])
ev('g9-lock', 'g9', 'वही मंगल है (मंगल)', t_m9, 'LOCK again (callback to g1)', 'reticle locks on Mars in the sky chart')
# g10 comment ask
t_ch = wk('g10', 'छत'); 
for i, f in enumerate((293.66, 349.23, 440.0, 587.33)): hard(FXR, kalimba(f, 1.4, 1.0), t_ch + .05 + i * .16, .3, -.4 + .27 * i)
ev('g10-roof', 'g10', 'छत', t_ch, 'warm kalimba motif D F A D', 'chai clip / rooftop; warm tone for the family on the roof')
t_cm = wk('g10', 'कमेंट|कमैंट|comment'); hard(FX, click(.04, 1800, 6500, 1.0), t_cm, .6, 0); hard(FX, marimba(880.0, .3, 1.0), t_cm, .26, 0); ev('g10-comment', 'g10', 'कमेंट', t_cm, 'pop tick', 'comment prompt chip pops in')
t_bj = wk('g10', 'भेजिए|भेजिये|भेजीए|भेजिये'); tt = soft(FX, whoosh_st(.55, 900, 3600, 2200, -.5, .9, .6), t_bj - .2, .38, 0, .5); ev('g10-send', 'g10', 'भेजिए', tt, 'send whoosh (soft, rising)', 'prompt chip flies off / share arrow')
# g11 like / share / subscribe + resolved outro
for i, (nm, sub_, f) in enumerate((('LIKE', 'लाइक|लाईक|like', 1174.7), ('SHARE', 'शेयर|शेअर|share', 1480.0), ('SUBSCRIBE', 'सब्सक्राइब|सबस्क्राइब|subscribe', 1760.0))):
    t_ = wk('g11', sub_); hard(FX, click(.045, 2500, 9000, 1.0), t_ - .01, .75, -.3 + .3 * i); hard(FX, glass(f, .8, 1.0), t_ + .01, .26, -.3 + .3 * i)
    ev('g11-' + nm.lower(), 'g11', sub_.split('|')[0], t_, f'click + glass ping ({nm})', f'{nm} button pops on the end card')
t_nl = wk('g11', 'nerdlogic|नर्डलॉजिक'); ev('g11-handle', 'g11', 'nerdlogic.co', t_nl, '(no cue; the motif waits for the last word)', 'handle chip is already on the end card')
# outro motif after the very last word: D F# A D6 F# A bright arpeggio + bell + a last boom
for i, f in enumerate((293.66, 440.0, 587.33, 739.99, 880.0, 1174.7)): hard(FXR, glass(f, 2.8, 1.0), T_OUT + .02 + i * .11, .30 - .01 * i, -.5 + .2 * i)
hard(FXR, bell(1174.7, 2.6, 1.0), T_OUT + .7, .26, 0);
T_ST = DUR - 2.6                                              # closing sting: a clear last hit so the film does not fade away (earshot: final moment vs body)
for f_, g_, p_ in ((73.42, .0, 0), (293.66, .34, -.5), (440.0, .34, .5), (587.33, .3, -.2), (739.99, .28, .2), (880.0, .26, 0), (1174.7, .2, .3)):
    if g_: hard(FXR, glass(f_, 2.4, 1.0), T_ST, g_, p_)
hard(FX, boom(2.2, 100, 34, 1.0), T_ST, 1.0, 0); hard(FXR, bell(1174.7, 2.2, 1.0), T_ST + .03, .3, 0)
ev('g11-sting', 'g11', 'closing sting (60 s − 2.6)', T_ST, 'D-major chord hit + sub boom', 'end card final beat: a last pulse / settle on the end card (any change is optional)')
if False:
    for i, f in enumerate((587.33, 880.0, 1174.7)): hard(FXR, glass(f, 2.4, 1.0), T_OUT + 3.1 + i * .16, .16, .3 - .3 * i)
hard(FX, boom(1.4, 90, 36, 1.0), T_OUT, .5, 0); ev('g11-outro', 'g11', 'after last word', T_OUT, 'bright resolved outro motif (D major) + sub', 'end card holds; last visual pulse; page may fade the loop-echo here')
# soft tap + airy swish on every picture cut (page cuts, if audio/cuts.json exists)
CUTS = json.load(open(A + '/cuts.json')) if os.path.exists(A + '/cuts.json') else []
for c in CUTS: hard(FX, click(.04, 2000, 7000, 1.0), c, .3, 0); hard(FX, lp(sweepnoise(.4, lambda u: 1500 + 2500 * u, .5), 3500) * np.sin(np.pi * np.linspace(0, 1, int(.4 * SR))) ** 2, c - .22, .12, 0)

# ------------------------------------------------------------------ hole before the impact (bed + sweep), ducking, carve, hold, cap
t_all = np.arange(N) / SR
hole = np.ones(N, 'float32'); hs = int((I_IMPACT - T_HOLE) * SR); he = int(I_IMPACT * SR); hole[hs:he] = 0; hole = uniform_filter1d(hole, int(.03 * SR)).astype('float32')
act_d = np.maximum.reduce([act, _sh(act, int(.12 * SR)), _sh(act, int(.25 * SR)), _sh(act, -int(.12 * SR))]); act_d[int(LAST_END * SR):int((LAST_END + .2) * SR)] = 1
m_act = uniform_filter1d(act_d, int(.14 * SR)); m_slow = uniform_filter1d(m_act, int(.3 * SR))
DUCK = float(os.environ.get('DUCK', '.5')); duck = 1 - DUCK * m_act
# gap swell: in every real pause (>= .3 s without voice) the bed opens up, so the music is clearly there between sentences; the voiced-frame cap below is unaffected
SW = float(os.environ.get('SW', '1'))
_gap = (act < .5).astype('float32'); _gr = np.zeros(N, 'float32'); _i = 0
while _i < N:
    if _gap[_i]:
        _j = _i
        while _j < N and _gap[_j]: _j += 1
        if (_j - _i) >= int(.25 * SR): _gr[_i + int(.08 * SR):min(_j - int(.1 * SR), _i + int(1.0 * SR))] = 1
        _i = _j
    else: _i += 1
swell = 1 + SW * uniform_filter1d(uniform_filter1d(_gr, int(.12 * SR)), int(.12 * SR)).astype('float32')
side_rev = revverb(REV[0], REV[1], 2.6, 1.0); fx_rev = revverb(FXR[0], FXR[1], 2.2, 1.0)
def mid(x): return band(x, 1200, 4500)
bedL = BED[0] + .7 * side_rev[0] + .35 * REV[0]; bedR = BED[1] + .7 * side_rev[1] + .35 * REV[1]
def split_duck(x):
    lo = lp(x, 130, 2); hi = x - lo; hi = hi - .75 * mid(hi) * m_act
    return (lo * (1 - DUCK_LO * m_act) + hi * duck) * hole * swell
SIDEG = float(os.environ.get('SIDEG', '.9'))
DUCK_LO = float(os.environ.get('DUCK_LO', '.6'))
bedL = split_duck(bedL); bedR = split_duck(bedR)
_bm = (bedL + bedR) / 2; _k = int(.017 * SR); _side = np.concatenate([np.zeros(_k, 'float32'), _bm[:-_k]]); _side = hp(_side, 400)      # earshot: nearly mono -> decorrelated side on the bed
bedL = bedL + SIDEG * _side; bedR = bedR - SIDEG * _side
DUCK_AIR = float(os.environ.get('DUCK_AIR', '.2')); AIRG = float(os.environ.get('AIRG', '3'))
airL = hp(AIR[0], 4800) * (1 - DUCK_AIR * m_act) * hole * AIRG * swell; airR = hp(AIR[1], 4800) * (1 - DUCK_AIR * m_act) * hole * AIRG * swell
engL = lp(ENG[0], 320) * (1 - .62 * m_act); engR = lp(ENG[1], 320) * (1 - .62 * m_act)
fxduck = 1 - .55 * uniform_filter1d(act_d, int(.06 * SR))                    # anchored hits keep ~45%; the cap below protects the ratio
fxL = (FX[0] + .8 * fx_rev[0] + .3 * FXR[0]) * fxduck; fxR = (FX[1] + .8 * fx_rev[1] + .3 * FXR[1]) * fxduck
# the sweep is part of FX; the hole cuts everything except the impact itself (which starts at I_IMPACT)
G_BED = float(os.environ.get('BED', '.12')); G_FX = float(os.environ.get('FX', '.36')); G_ENG = float(os.environ.get('ENG', '.3'))
mixL = G_BED * bedL + G_BED * airL + G_ENG * engL + G_FX * fxL; mixR = G_BED * bedR + G_BED * airR + G_ENG * engR + G_FX * fxR
# fade the bed's final 0.25 s so the file ends clean (exactly 60.00 s)
endf = np.ones(N, 'float32'); endf[-int(.2 * SR):] = np.linspace(1, 0, int(.2 * SR)); mixL *= endf; mixR *= endf

if os.environ.get('DEBUG'):
    sf.write(WORK + '/others.wav', np.stack([mixL, mixR], 1) * 3, SR)
    sp = act > .5; rr = lambda x: 20 * np.log10(np.sqrt((x[sp] ** 2).mean()) + 1e-9)
    print('speech-frame rms dBFS: voice %.1f bed %.1f eng %.1f fx %.1f | gap-frame bed %.1f' % (rr(voice), rr(G_BED * (bedL + bedR) / 2), rr(G_ENG * (engL + engR) / 2), rr(G_FX * (fxL + fxR) / 2), 20 * np.log10(np.sqrt(((G_BED * bedL)[~sp] ** 2).mean()) + 1e-9)))
if os.environ.get('DEBUG'):
    for nm_, x_ in (('voice', voice), ('bedL', bedL), ('airL', airL), ('engL', engL), ('fxL', fxL), ('mixL pre-cap', mixL)): print('peak', nm_, round(float(np.abs(x_).max()), 3), round(float(np.argmax(np.abs(x_)) / SR), 2), 'rms', round(float(np.sqrt((x_ ** 2).mean())), 4))
# measured cap: others (music+SFX) never exceed voice - TCAP dB in a 125 ms window while the voice is speaking
TCAP = float(os.environ.get('TCAP', '17.5')); WC = int(.25 * SR); HC = int(.02 * SR)
def cap_pass(mL, mR, target):
    """slide the SAME 250 ms windows the report uses; wherever the voice is present and music+SFX are closer than `target` dB, pull them down over the whole window"""
    oth_ = (mL + mR) / 2; ev_ = np.sqrt(uniform_filter1d(voice ** 2, WC) + 1e-14)[::HC]; eo_ = np.sqrt(uniform_filter1d(oth_ ** 2, WC) + 1e-14)[::HC]
    need = np.where(ev_ >= float(os.environ.get('CAPTH', '.15')) * V50, np.minimum(1.0, ev_ * 10 ** (-target / 20) / eo_), 1.0)
    need = minimum_filter1d(need, int((.25 + .14) / .02) | 1); g = np.interp(np.arange(N), np.arange(len(need)) * HC, need).astype('float32')
    g = uniform_filter1d(g, int(.05 * SR)).astype('float32'); return mL * g, mR * g
vr_win = np.sqrt(uniform_filter1d(voice ** 2, WC) + 1e-14); V50 = float(np.median(vr_win[::int(.125 * SR)][vr_win[::int(.125 * SR)] > .05 * vr_win.max()]))
for _ in range(int(os.environ.get("NCAP", "3"))): mixL, mixR = cap_pass(mixL, mixR, TCAP)

# ------------------------------------------------------------------ measure (voiced frames only), master, report
oth = (mixL + mixR) / 2; rat = []; RT = []; W = int(.25 * SR); H = int(.125 * SR)
vr_all = np.array([np.sqrt((voice[i:i + W] ** 2).mean()) for i in range(0, N - W, H)]); V50 = float(np.median(vr_all[vr_all > .05 * vr_all.max()]))
for n_i, i in enumerate(range(0, N - W, H)):
    vr = vr_all[n_i]
    if vr < .25 * V50: continue
    rat.append(20 * np.log10(vr / max(1e-9, np.sqrt((oth[i:i + W] ** 2).mean())))); RT.append(i / SR)
rat = np.array(rat)
for j in np.argsort(rat)[:5]:
    i0 = int(RT[j] * SR); i1 = i0 + W; rm = lambda x: 20 * np.log10(np.sqrt((x[i0:i1] ** 2).mean()) + 1e-9)
    print('worst %.2f s  voice %.1f dBFS  others %.1f dBFS  ratio %.1f dB' % (RT[j], rm(voice), rm(oth), rat[j]))
st = np.stack([voice + mixL, voice + mixR], 1); sf.write(WORK + '/mix-pre.wav', st / (np.abs(st).max() + 1e-9) * .9, SR)
def _meas(p):
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m)[-1])
# master: linear gain to -14 LUFS, a brickwall true-peak limiter at -1.5 dBFS, re-trim and repeat until -14.0 LUFS and TP <= -1.2 (no loudnorm: its dynamic fallback ignores the target)
_x, _ = sf.read(WORK + '/mix-pre.wav'); _x = _x.astype('float64'); _g = 10 ** ((-14.0 - _meas(WORK + '/mix-pre.wav')[0]) / 20)
for _it in range(6):
    sf.write(WORK + '/mg.wav', np.clip(_x * _g, -4, 4), SR, subtype='FLOAT')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', WORK + '/mg.wav', '-af', 'alimiter=limit=0.80:attack=5:release=60:level=0,atrim=0:60,apad=whole_dur=60', '-ar', '48000', '-ac', '2', '-t', '60', '-c:a', 'pcm_f32le', WORK + '/mo.wav'], check=True)
    _I, _TP = _meas(WORK + '/mo.wav'); print('master it', _it, _I, _TP)
    if abs(_I + 14) < .04 and _TP <= -1.15: break
    _g *= 10 ** ((-14.0 - _I) / 20)
_y, _ = sf.read(WORK + '/mo.wav'); sf.write(OUTA + '/final.wav', _y.astype('float32'), SR, subtype='PCM_24')
m2 = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUTA + '/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
def _meas(p):
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', m)[-1])
lufs, tp = _meas(OUTA + '/final.wav')
if abs(lufs + 14) > .04 and tp + (-14 - lufs) <= -1.05:          # trim to exactly -14 LUFS when the peak allows
    _x, _ = sf.read(OUTA + '/final.wav'); sf.write(OUTA + '/final.wav', (_x * 10 ** ((-14 - lufs) / 20)).astype('float32'), SR, subtype='PCM_24'); lufs, tp = _meas(OUTA + '/final.wav')
fdur = len(sf.read(OUTA + '/final.wav')[0]) / SR
# stereo width + strict variant (windows down to -20 dB of the voiced median)
strict = []
for n_i, i in enumerate(range(0, N - W, H)):
    if vr_all[n_i] >= .1 * V50: strict.append(20 * np.log10(vr_all[n_i] / max(1e-9, np.sqrt((oth[i:i + W] ** 2).mean()))))
rep = dict(lufs=lufs, true_peak_dbtp=tp, duration_s=round(fdur, 3), channels=2,
           voice_over_rest_db=dict(median=round(float(np.median(rat)), 1), p10=round(float(np.percentile(rat, 10)), 1), min=round(float(rat.min()), 1), n=len(rat), definition='250 ms windows, hop 125 ms, voice rms >= 0.25 x voiced median; rest = music+SFX after ducking/cap'),
           strict_incl_soft_tails=dict(median=round(float(np.median(strict)), 1), min=round(float(np.min(strict)), 1), n=len(strict), definition='same, windows down to 0.1 x voiced median'),
           worst_windows_s=[round(RT[j], 2) for j in np.argsort(rat)[:5]], missed_word_anchors=[list(m) for m in MISS], cuts_used=len(CUTS), placeholder_timeline=PLACEHOLDER, auditioned=False)
json.dump(rep, open(OUTA + '/mix-report.json', 'w'), indent=1, ensure_ascii=False); print('mix', json.dumps(rep, ensure_ascii=False))
json.dump(sorted(EV, key=lambda e: e['t']), open(OUTA + '/events.json', 'w'), indent=1, ensure_ascii=False)
# ------------------------------------------------------------------ events-spec.md (cues -> word anchors -> what the page should show)
lines = ['# Audio events spec — reel-mangal ("Observatory Night" score)', '',
         ('**TIMES BELOW ARE FROM A PLACEHOLDER TIMELINE (the voice is not finished); `tools/finish.py` rewrites this file on the real run.**' if PLACEHOLDER else 'Times are from the real voice timeline (`audio/timeline.json` + `site/timing.js`); `audio/events.json` is the machine-readable copy.'), '',
         'Anchors: display words of `site/timing.js` first, Whisper words second, group start if a word is missing (listed in `audio/mix-report.json` → `missed_word_anchors`). "hard" = exactly on the word onset; "soft" cues are moved into the nearest silence (time shown is where they actually sit).', '',
         'Score: low sub drone D1/A1 from frame 0; bowed open-fifth pad changing per group (D, Bb, Gm, D, Bb, A → D at the impact, Gm, C, Dsus2, F, D; 72 bpm grid); glass/vibraphone motif A5 F5 D5 E5 sparse in g2, g3, g7, g9; soft heartbeat on the grid except g4–g6; bike-engine pulse under g4 only; music ducked ~19 dB under every word, held until the last word of g11 ends; 1.2–4.5 kHz carve; a 0.4 s hole in the whole bed before the g6 impact; outro motif after the last word.', '',
         '| t (s) | group | anchor word | sound | the page should show at this moment |', '|---|---|---|---|---|']
for e in sorted(EV, key=lambda e: e['t']): lines.append(f"| {e['t']:.2f} | {e['group']} | {e['anchor']} | {e['kind']} | {e['page']} |")
lines += ['', f'Key sync points for the page builder: LOCK (red dot ring snaps) at t={t_lock:.2f}; light dot must ARRIVE at Mars at t={I_IMPACT:.2f} (end of "सेकंड"; it departs at the word "रोशनी", t={t_sw0:.2f}, {I_IMPACT - t_sw0:.2f} s run = 338 s ÷ {338 / (I_IMPACT - t_sw0):.0f}); bed hole {I_IMPACT - T_HOLE:.2f}–{I_IMPACT:.2f}; year/km odometer landings at t={t_193:.2f} ("193") and t={tb:.2f} ("किलोमीटर"); bike engine audible from t={t_eng_a:.2f} to t={t_eng_b:.2f}; end card buttons LIKE/SHARE/SUBSCRIBE on the three words in g11; outro motif at t={T_OUT:.2f}.']
os.makedirs(os.path.dirname(SPEC), exist_ok=True); open(SPEC, 'w').write('\n'.join(lines) + '\n'); print('spec', SPEC, 'missed anchors:', MISS)
if PAGE != '-':
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', PAGE, '-i', OUTA + '/final.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-t', '60', '-movflags', '+faststart', OUT], check=True); print('done', OUT)
