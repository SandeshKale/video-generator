#!/usr/bin/env python3
"""Pronunciation-gate proxy: re-transcribe every take with a second, larger ASR (faster-whisper large-v3, Hindi) and print it next to the script.
Not a substitute for a human ear; it flags words a stronger recogniser also cannot recover."""
import json, os, sys, numpy as np, soundfile as sf, librosa
from faster_whisper import WhisperModel
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TK = R + '/audio/takes' if len(sys.argv) < 2 else sys.argv[1]
S = json.load(open(R + '/script.json'))['sentences']; B = {}
for s in S: B.setdefault(s['g'], []).append(s['B'])
m = WhisperModel('large-v3', device='cpu', compute_type='int8', cpu_threads=4); out = {}
for g in B:
    a, sr = sf.read(f'{TK}/{g}.wav'); a = librosa.resample(a.astype('float32'), orig_sr=sr, target_sr=16000)
    segs, _ = m.transcribe(a, language='hi', beam_size=5, condition_on_previous_text=False, initial_prompt='पेरीहीलियन, ऑस्ट्रेलिया, किलोमीटर, करोड़, लाख, झुकाव, सर्दी, नर्डलॉजिक, डॉट को, सब्सक्राइब, लाइक, शेयर')
    tx = ' '.join(s.text.strip() for s in segs); out[g] = tx; print(g, '\n  script:', ' '.join(B[g]), '\n  heard :', tx, flush=True)
json.dump(out, open(R + '/qa/asr_large_v3.json', 'w'), ensure_ascii=False, indent=1)
