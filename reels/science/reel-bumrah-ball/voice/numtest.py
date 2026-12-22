import os, sys
src = open('voice/build_voice.py').read().split("ONLY = [x for x")[0]
sys.argv = ['x', '1.0']; exec(compile(src, 'h', 'exec'))
from faster_whisper import WhisperModel
lv = WhisperModel('large-v3', device='cpu', compute_type='int8', cpu_threads=4)
def hear(a):
    a16 = librosa.resample(np.asarray(a, dtype='float32'), orig_sr=SR, target_sr=16000)
    segs, _ = lv.transcribe(a16, language='hi', beam_size=5, condition_on_previous_text=False); return ' '.join(s.text.strip() for s in segs)
for text in ['हर सेकंड लगभग उनतालीस मीटर।', 'हर सेकंड लगभग उनचास मीटर।', 'हर सेकंड लगभग अड़तीस दशमलव नौ मीटर।', 'हर सेकंड लगभग उन-तालीस मीटर।']:
    for sd in (1, 2):
        a = gen(text, sd); print('NT', text, sd, '->', hear(a), flush=True)
