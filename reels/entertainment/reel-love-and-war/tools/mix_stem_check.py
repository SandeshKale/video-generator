#!/usr/bin/env python3
"""Stem-based mix check (resolves the 'subtraction on the delivered file' dispute).
voice stem and bed (music + SFX after ducking and the speech-protection limiter) are exported by finish.py at the mix-pre scale; the final chain
(constant gain + peak limiter) is broadband, i.e. it multiplies BOTH stems by the same gain curve, so voice-over-bed must be read from the stems.
This script (1) measures voice over bed on 250 ms windows inside spoken words from the stems, (2) measures how much the final limiter took off
per window (final.wav vs mix-pre * constant gain) so the delivered-file subtraction artefact is explained, not hidden. usage: /opt/vo/bin/python -I tools/mix_stem_check.py"""
import json, os, numpy as np, soundfile as sf
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
v, sr = sf.read(R + '/out/stem_voice.wav'); b, _ = sf.read(R + '/out/stem_rest.wav'); n = min(len(v), len(b)); v, b = v[:n].astype('float64'), b[:n].astype('float64')
tm = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); W = int(.25 * sr); rows = []
for g in tm['groups']:
    for w in g['words']:
        a0, b0 = int(w[1] * sr), int(w[2] * sr)
        for i in range(max(0, a0), max(a0 + 1, b0 - W) + 1, int(.125 * sr)):
            x, o = v[i:i + W], b[i:i + W]
            if len(x) < W: continue
            rows.append((i / sr, float(np.sqrt((x * x).mean())), float(np.sqrt((o * o).mean()))))
med = float(np.median([r[1] for r in rows])); vals = sorted([(round(t, 2), round(20 * np.log10(a / max(c, 1e-9)), 1)) for t, a, c in rows if a >= .5 * med], key=lambda x: x[1])
db = [x[1] for x in vals]; out = dict(method='stems at mix-pre scale, 250 ms windows inside spoken words, voiced windows only', n=len(vals), median=round(float(np.median(db)), 1), p10=round(float(np.percentile(db, 10)), 1), min=min(db), lowest=vals[:8])
fin = R + '/audio/final.wav'
if os.path.exists(fin):
    f, fsr = sf.read(fin); m = f.mean(1) if f.ndim > 1 else f
    from scipy.signal import resample_poly
    vm = v + b; vm = resample_poly(vm, fsr, sr) if fsr != sr else vm; from scipy.signal import correlate
    sl = slice(int(10 * fsr), int(14 * fsr)); lag = int(correlate(m[sl], vm[sl], 'full', method='fft').argmax() - (len(vm[sl]) - 1))   # limiter look-ahead delay, measured
    k = min(len(m) - lag, len(vm)); mm = m[lag:lag + k]; vm = vm[:k]; g = 10 ** ((-14.0 + .45 - float(json.load(open(R + '/audio/mix-report.json')).get('pre_lufs', -19.7))) / 20) if False else (mm @ vm) / (vm @ vm); out['limiter_lag_samples'] = lag
    Wf = int(.25 * fsr); gr = []
    for i in range(0, k - Wf, int(.125 * fsr)):
        e1 = np.sqrt((mm[i:i + Wf] ** 2).mean()); e0 = np.sqrt((vm[i:i + Wf] ** 2).mean())
        if e0 > 1e-4: gr.append((round(i / fsr, 2), 20 * np.log10(max(e1, 1e-9) / e0)))
    cg = float(np.median([x[1] for x in gr])); gr = [(t, round(x - cg, 2)) for t, x in gr]; g = 10 ** (cg / 20)
    gr.sort(key=lambda x: x[1]); out['limiter_gain_change_db'] = dict(constant_gain_db=round(cg, 2), worst=gr[:6], windows_over_1db=sum(1 for x in gr if x[1] < -1), windows=len(gr))
json.dump(out, open(R + '/qa/mix-stem-check.json', 'w'), ensure_ascii=False, indent=1); print(json.dumps(out, ensure_ascii=False)[:900])
