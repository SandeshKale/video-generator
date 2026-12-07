"""re-transcribe cached takes (fixed digit suppression) -> refresh qc3 words; print heard text + missing / repeated words per group"""
import os, sys, re, json, librosa, numpy as np
from faster_whisper import WhisperModel
from rapidfuzz import fuzz
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = R + '/audio'
wh = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=4); tk = wh.hf_tokenizer
NODIG = [-1] + [i for i in range(tk.get_vocab_size()) if re.search(r'[0-9]', tk.decode([i]))]
S = json.load(open(R + '/script.json'))['sentences']; qc = json.load(open(A + '/qc3.json'))
MERGE = {'ट':'त','ठ':'थ','ड':'द','ढ':'ध','ष':'स','श':'स','ण':'न','ञ':'न','ङ':'न','ज़':'ज','फ़':'फ','क़':'क','ख़':'ख','ग़':'ग','ड़':'र','ढ़':'र','ऑ':'ओ','ऐ':'ए','औ':'ओ','ई':'इ','ऊ':'उ','आ':'अ'}
def skel(t): t = re.sub(r'[़्ँंःा-ौ॑-॔।,.?!\'"’‘ \-]', '', t); return ''.join(MERGE.get(c, c) for c in t)
only = sys.argv[1:] or sorted(qc, key=lambda g: int(g[1:]))
for g in only:
    a, _ = librosa.load(f'{A}/takes/{g}.wav', sr=16000)
    segs, _ = wh.transcribe(a, language='hi', beam_size=5, word_timestamps=True, condition_on_previous_text=False, suppress_tokens=NODIG)
    W = [(w.word, round(w.start, 3), round(w.end, 3)) for s in segs for w in (s.words or [])]
    text = ' '.join(x['B'] for x in S if x['g'] == g); hw = [skel(w[0]) for w in W]
    miss = [t for t in text.split() if len(skel(t)) > 2 and max([fuzz.ratio(skel(t), h) for h in hw] + [0]) < 55]
    rep = [W[i][0] for i in range(len(hw) - 1) if hw[i] and hw[i] == hw[i + 1] and len(hw[i]) > 1]
    if g in qc: qc[g]['words'] = W
    print(g, '|', ' '.join(w[0] for w in W), '| miss', miss, 'rep', rep, flush=True)
json.dump(qc, open(A + '/qc3.json', 'w'), ensure_ascii=False, indent=1)
