import os, sys, json, re, numpy as np, soundfile as sf, librosa
sys.argv = ['x']; H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H)
src = open(H + '/build_voice.py').read()
ns = {'re': re, 'json': json, 'np': np}
exec(src[src.index("MERGE = {"):src.index("def f0var")], ns)   # skel, TERMS, NUMW, MULT, nn
from faster_whisper import WhisperModel
wh = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=4)
S = json.load(open(R + '/script.json'))['sentences']; groups = {}
for s in S: groups.setdefault(s['g'], []).append(s['B'])
PROMPT = 'एलईडी बल्ब वॉट यूनिट क्रिसमस ट्री एडवर्ड जॉनसन एडिसन नर्डलॉजिक'
out = {}
for g, ts in groups.items():
    a, sr = sf.read(f'{R}/audio/takes/{g}.wav'); a = librosa.resample(a.astype('float32'), orig_sr=sr, target_sr=16000)
    segs, _ = wh.transcribe(a, language='hi', beam_size=5, initial_prompt=PROMPT, condition_on_previous_text=False)
    tx = ' '.join(s.text.strip() for s in segs); text = ' '.join(ts)
    cov = len(ns['skel'](ns['nn'](tx))) / max(1, len(ns['skel'](ns['nn'](text))))
    out[g] = dict(heard=tx, cov=round(cov, 2)); print(g, round(cov, 2), tx, flush=True)
json.dump(out, open(R + '/audio/prompted_check.json', 'w'), ensure_ascii=False, indent=1)
