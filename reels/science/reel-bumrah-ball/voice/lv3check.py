import sys, json, glob, numpy as np, soundfile as sf, librosa
from faster_whisper import WhisperModel
wh = WhisperModel('large-v3', device='cpu', compute_type='int8', cpu_threads=4)
S = {s['g']: s['B'] for s in json.load(open('script.json'))['sentences']}
S = {}
for s in json.load(open('script.json'))['sentences']: S.setdefault(s['g'], []).append(s['B'])
ids = sys.argv[1:] or [f'g{i}' for i in range(1, 14)]
for g in ids:
    p = f'audio/takes/{g}.wav' if not g.endswith('.wav') else g
    a, sr = sf.read(p); a = librosa.resample(a.astype('float32'), orig_sr=sr, target_sr=16000)
    segs, _ = wh.transcribe(a, language='hi', beam_size=5, condition_on_previous_text=False)
    print(g, '|', ' '.join(S.get(g, [''])), '\n   HEARD:', ' '.join(s.text.strip() for s in segs), flush=True)
