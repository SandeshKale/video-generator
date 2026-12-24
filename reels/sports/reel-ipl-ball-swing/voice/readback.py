#!/usr/bin/env python3
"""Pronunciation / coverage read-back with Whisper large-v3 (16 kHz) + words/s per take."""
import json, re, sys, os, soundfile as sf, librosa, numpy as np
from faster_whisper import WhisperModel
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SL = json.load(open(R + '/script.json'))['sentences']
G = {}
for s in SL: G.setdefault(s['g'], []).append(s['B'])
m = WhisperModel('large-v3', device='cpu', compute_type='int8'); out = {}
for g, tx in G.items():
    y, sr = sf.read(f'{R}/audio/takes/{g}.wav'); y = librosa.resample(y.astype('float32'), orig_sr=sr, target_sr=16000)
    segs, _ = m.transcribe(y, language='hi', beam_size=5, vad_filter=False); heard = ' '.join(x.text.strip() for x in segs)
    n = len(' '.join(tx).split()); d = len(y) / 16000
    out[g] = dict(script=' '.join(tx), heard=heard, words=n, dur=round(d, 2), wps=round(n / d, 2)); print(g, out[g]['wps'], '|', out[g]['script'], '|', heard, flush=True)
json.dump(out, open(R + '/qa/readback-large-v3.json', 'w'), ensure_ascii=False, indent=1)
