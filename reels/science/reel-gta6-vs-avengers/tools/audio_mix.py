#!/usr/bin/env python3
"""Final mix: voice/narration.wav + a code-made news bed + earshot bank SFX on the page's own events -> audio/final.wav
(48 kHz stereo, exactly 60.000 s, -14 LUFS integrated, true peak <= -1.0 dBTP) and audio/mix-report.json.
Deterministic (numpy only). usage: /opt/vo/bin/python -I tools/audio_mix.py"""
import os, json, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import uniform_filter1d, maximum_filter1d, minimum_filter1d
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000; DUR = 60.0; N = int(SR * DUR)
v, vsr = sf.read(H + '/voice/narration.wav', dtype='float32'); assert vsr == SR
if v.ndim > 1: v = v.mean(1)
v = np.pad(v, (0, max(0, N - len(v))))[:N]
EV = json.load(open(H + '/audio/events.json')); CUTS = json.load(open(H + '/tools/cuts.json'))
rng = np.random.default_rng(11)
def env_adsr(n, a, d, s, r):
    e = np.ones(n, 'float32') * s; A = int(a * SR); D = int(d * SR); R = int(r * SR)
    e[:A] = np.linspace(0, 1, A); e[A:A + D] = np.linspace(1, s, D)[:max(0, min(D, n - A))]; e[-R:] *= np.linspace(1, 0, R); return e
def tone(f, dur, kind='sine'):
    t = np.arange(int(dur * SR)) / SR
    if kind == 'saw': x = sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 9))
    else: x = np.sin(2 * np.pi * f * t)
    return x.astype('float32')
def bp(x, lo, hi): return sosfilt(butter(2, [lo / (SR / 2), hi / (SR / 2)], btype='band', output='sos'), x).astype('float32')
def lp(x, hi): return sosfilt(butter(2, hi / (SR / 2), output='sos'), x).astype('float32')
# ---------------- music: steady news bed, 100 BPM, A minor -> F -> C -> G, no lead melody (nothing in the speech band on top)
BPM = 100; beat = 60 / BPM; bar = 4 * beat
mus = np.zeros((N, 2), 'float32')
CH = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]          # midi
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
nb = int(DUR / bar) + 1
for b in range(nb):
    t0 = b * bar; ch = CH[b % 4]; i0 = int(t0 * SR); n = int(bar * SR)
    pad = sum(tone(mtof(m), bar, 'saw') for m in ch) * .05; pad = lp(pad, 1400) * env_adsr(n, .4, .3, .8, .5)
    bass = tone(mtof(ch[0] - 24), bar) * .22 * env_adsr(n, .02, .2, .7, .3)
    seg = pad + bass; L = min(n, N - i0)
    if L <= 0: break
    pd = np.pad(pad, (int(.014 * SR), 0))[:len(pad)]                      # Haas-delayed copy of the pad on the right: real stereo width
    mus[i0:i0 + L, 0] += (pad + bass)[:L] * .95; mus[i0:i0 + L, 1] += (pd + bass)[:L] * 1.05
    for q in range(4):                                                    # kick on every beat (soft), hats on 8ths
        tk = t0 + q * beat; k0 = int(tk * SR); kn = int(.25 * SR)
        if k0 + kn < N:
            tt = np.arange(kn) / SR; kick = np.sin(2 * np.pi * (50 + 70 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14) * (.42 if q % 2 == 0 else .2)
            mus[k0:k0 + kn] += kick[:, None].astype('float32')
        for h in (0, .5):
            h0 = int((tk + h * beat) * SR); hn = int(.05 * SR)
            if h0 + hn < N:
                hat = bp(rng.standard_normal(hn).astype('float32'), 6000, 12000) * np.exp(-np.arange(hn) / SR * 90) * (.09 if h else .06)
                pan = .35 if (q + (h > 0)) % 2 else 1.65; mus[h0:h0 + hn, 0] += hat * .6 * pan; mus[h0:h0 + hn, 1] += hat * .6 * (2 - pan)
mus *= np.minimum(1, np.arange(N) / (SR * .02))[:, None]
fade = np.ones(N, 'float32'); fe = int(.6 * SR); fade[-fe:] = np.linspace(1, 0, fe) ** 1.5; mus *= fade[:, None]
# ---------------- SFX from the page's events + a whoosh on every clip cut
SFX = {}
def sfx(name):
    if name not in SFX:
        a, sr = sf.read(H + f'/audio/sfx/{name}.wav', dtype='float32')
        if a.ndim > 1: a = a.mean(1)
        if sr != SR: a = resample_poly(a, SR, sr).astype('float32')
        SFX[name] = a / (np.abs(a).max() + 1e-9)
    return SFX[name]
GAIN = {'cut_hit_sub': .5, 'pro_shimmer_m2': .12, 'pro_riser_nblips': .2, 'pro_impact_short': .30, 'pro_pop_in_round': .15, 'cut_hit_punch': .15,
        'pro_pop_thup': .09, 'pro_whoosh_big_swell': .28, 'pro_riser_roll': .18, 'notify_mid_wood': .3, 'pro_logo_sting_swell_sting': .6, 'whoosh_fast_tight': .17}
fx = np.zeros(N, 'float32'); evs = list(EV) + [[c['dst_in'] + .02, 'whoosh_fast_tight'] for c in CUTS[1:]]
for t, name in evs:
    a = sfx(name) * GAIN.get(name, .3); pk = int(np.argmax(np.abs(a)))   # align the effect's peak on the event time
    i0 = int(t * SR) - (pk if name not in ('pro_riser_nblips', 'pro_riser_roll', 'pro_shimmer_m2') else 0); i0 = max(0, i0)
    L = min(len(a), N - i0); fx[i0:i0 + L] += a[:L]
    if name in ('pro_impact_short', 'cut_hit_punch', 'cut_hit_sub', 'pro_logo_sting_swell_sting'):   # sub drop under the reveals
        tt = np.arange(int(1.3 * SR)) / SR; sub = (np.sin(2 * np.pi * (38 + 14 * np.exp(-tt * 6)) * tt) * np.exp(-tt * 3.2) * .2).astype('float32')
        j0 = int(t * SR); Ls = min(len(sub), N - j0); fx[j0:j0 + Ls] += sub[:Ls]
# ---------------- voice-activity ducking with look-ahead (music + SFX under every word)
e = np.sqrt(np.maximum(0, uniform_filter1d(v.astype('float64') ** 2, int(.03 * SR))))
vad = (e > max(1e-4, np.percentile(e, 99) * .05)).astype('float32')
vad = maximum_filter1d(vad, int(.25 * SR)); vad = np.roll(vad, -int(.06 * SR))
duck = uniform_filter1d(vad, int(.12 * SR))
MUSG = 10 ** (-13.5 / 20); MD = 10 ** (-8.5 / 20)         # bed level; extra duck under speech
FXD = 10 ** (-15 / 20)
mg = MUSG * (1 - duck * (1 - MD)); fg = 1 - duck * (1 - FXD)
vend = np.where(vad[:N - int(.3 * SR)] > .5)[0][-1] / SR                                      # voice has finished: the end card gets a full-level bed and a real ending
mg = mg * (1 + 1.6 * np.clip((np.arange(N) / SR - vend - .25) / .6, 0, 1))
# carve the speech band out of the bed while the voice talks
carve = bp(mus.mean(1), 1200, 4500)
musc = mus - (duck * .6)[:, None] * carve[:, None]
bedst = musc * mg[:, None] + (fx * fg)[:, None]
# floor guard: wherever a voiced 250 ms window would sit < 13.5 dB over music+SFX, dip the bed there (smoothed), never the voice
kw = int(.25 * SR); gd = np.ones(N, 'float32'); thr = np.percentile(e, 99) * .12
for i in range(0, N - kw, kw):
    vv = v[i:i + kw]; vr = np.sqrt((vv ** 2).mean())
    if vr > thr:
        br = np.sqrt((bedst[i:i + kw].mean(1) ** 2).mean()) + 1e-9; d = 20 * np.log10(vr / br)
        if d < 13.5: gd[max(0, i - kw // 2):i + kw + kw // 2] = np.minimum(gd[max(0, i - kw // 2):i + kw + kw // 2], 10 ** (-(13.5 - d + .7) / 20))
gd = uniform_filter1d(minimum_filter1d(gd, int(.08 * SR)), int(.08 * SR)).astype('float32')
bedst = bedst * gd[:, None]
mm = bedst.mean(1, keepdims=True); sd = (bedst[:, :1] - bedst[:, 1:]) / 2            # widen the bed (side x3.5); the voice stays centred
bedst = np.concatenate([mm + 3.5 * sd, mm - 3.5 * sd], 1).astype('float32')
mix = bedst + v[:, None]
# ---------------- loudness to -14 LUFS with a look-ahead limiter at -1.0 dBTP
CEIL = 10 ** (-1.0 / 20); LA = int(.003 * SR); REL = .06
def limit(x):
    up = np.abs(resample_poly(x, 4, 1, axis=0)).max(1).reshape(-1, 4).max(1)[:len(x)]
    need = np.minimum(1.0, CEIL / np.maximum(up, 1e-9)); g = minimum_filter1d(need, 2 * LA + 1)
    a = np.exp(-1 / (REL * SR)); out = np.empty_like(g); cur = 1.0
    for i in range(len(g)): cur = g[i] if g[i] < cur else a * cur + (1 - a) * g[i]; out[i] = cur
    sm = np.convolve(out, np.ones(LA) / LA, 'same'); return x * np.minimum(sm, out)[:, None]
meter = pyln.Meter(SR); y = mix.astype('float64')
for it in range(5): y = y * 10 ** ((-14.0 - meter.integrated_loudness(y)) / 20); y = limit(y)
y = y.astype('float32')[:N]
sf.write(H + '/audio/final.wav', y, SR, subtype='PCM_24')
lufs = meter.integrated_loudness(y); tp = 20 * np.log10(np.abs(resample_poly(y, 4, 1, axis=0)).max())
# voice over (music + SFX) on voiced 250 ms windows inside speech
gs = y.mean(1) / (np.abs(mix).max() + 1e-9)
k = int(.25 * SR); bed = bedst.mean(1)
r = []
for i in range(0, N - k, k):
    vv = v[i:i + k]; bb = bed[i:i + k]
    if np.sqrt((vv ** 2).mean()) > np.percentile(e, 99) * .12:
        r.append(20 * np.log10(np.sqrt((vv ** 2).mean()) / (np.sqrt((bb ** 2).mean()) + 1e-9)))
r = np.array(r)
rep = dict(duration_s=len(y) / SR, channels=2, lufs=round(lufs, 2), true_peak_dbtp=round(float(tp), 2), voice_over_bed_db=dict(n=int(len(r)), median=round(float(np.median(r)), 1),
           p10=round(float(np.percentile(r, 10)), 1), min=round(float(r.min()), 1)), events=len(evs), note='measured, not auditioned by ear')
json.dump(rep, open(H + '/audio/mix-report.json', 'w'), indent=1); print(json.dumps(rep))
if os.environ.get('LOWS'):
    lows = []
    for i in range(0, N - k, k):
        vv = v[i:i + k]; bb = bed[i:i + k]
        if np.sqrt((vv ** 2).mean()) > np.percentile(e, 99) * .12:
            d = 20 * np.log10(np.sqrt((vv ** 2).mean()) / (np.sqrt((bb ** 2).mean()) + 1e-9))
            if d < 13: lows.append((round(i / SR, 2), round(d, 1), [n for t, n in evs if -1.5 < i / SR - t < .6]))
    print(lows)
