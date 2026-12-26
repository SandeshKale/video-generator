# second-opinion pronunciation gate: transcribe each take with Whisper forced to English (Roman letters), so proper nouns / numbers show how they actually sound
import sys, json, os
from faster_whisper import WhisperModel
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
m = WhisperModel('medium', device='cpu', compute_type='int8')
out = {}
for g in sorted({s['g'] for s in json.load(open(R + '/script.json'))['sentences']}, key=lambda x: int(x[1:])):
    import librosa; y, _s = librosa.load(R + '/audio/takes/%s.wav' % g, sr=16000); segs, _ = m.transcribe(y, language='en', beam_size=5)
    out[g] = ' '.join(s.text.strip() for s in segs); print(g, out[g], flush=True)
json.dump(out, open(R + '/qa/pron_en.json', 'w'), ensure_ascii=False, indent=1)
