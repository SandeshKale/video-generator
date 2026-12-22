"""Pronunciation gate for numbers: re-transcribe every take with all digit tokens suppressed, so Whisper must write number WORDS; then compare with the script's number words."""
import json, sys, numpy as np, soundfile as sf, librosa, re
from faster_whisper import WhisperModel
wh = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=4)
tok = wh.hf_tokenizer; vocab = tok.get_vocab(); sup = [i for t, i in vocab.items() if re.search(r'[0-9०-९]', tok.convert_tokens_to_string([t]) if False else t)]
sup += [-1]
TK = sys.argv[1] if len(sys.argv) > 1 else 'audio/takes'
for g in sorted(json.load(open('audio/qc3.json'))):
    a, sr = sf.read(f'{TK}/{g}.wav'); a = librosa.resample(a.astype('float32'), orig_sr=sr, target_sr=16000)
    segs, _ = wh.transcribe(a, language='hi', beam_size=5, condition_on_previous_text=False, suppress_tokens=sup)
    print(g, ' '.join(s.text.strip() for s in segs), flush=True)
