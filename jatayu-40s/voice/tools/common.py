"""Shared engine for the Jatayu 40 s narration: OmniVoice clone (CPU, fp32) + faster-whisper gate."""
import os, re, numpy as np, soundfile as sf, torch, librosa
from rapidfuzz import fuzz
torch.set_num_threads(4)
SR = 24000
ROOT = '/home/user/video-generator'
REF_WAV = ROOT + '/reels/tech/reel-quick-commerce-itna-jaldi/audio/takes3/h1_ref.wav'   # the liked opening take (cloned by every recent Hinglish reel)
REF_TEXT = 'ब्लिंकिट और ज़ेप्टो से कहा गया, दस मिनट बोलना बंद करो।'
INSTRUCT = 'male, middle-aged, low pitch, indian accent'
MERGE = {'ट':'त','ठ':'थ','ड':'द','ढ':'ध','ष':'स','श':'स','ण':'न','ञ':'न','ङ':'न','ज़':'ज','फ़':'फ','क़':'क','ख़':'ख','ग़':'ग','ड़':'र','ढ़':'र','ऑ':'ओ','ऐ':'ए','औ':'ओ','ई':'इ','ऊ':'उ','आ':'अ'}
def skel(t):
    t = re.sub(r'[़्ँंःा-ौ॑-॔।,.?!\'"’‘ \-—…]', '', t); return ''.join(MERGE.get(c, c) for c in t)
_m = _wh = _prompt = None
def model():
    global _m, _prompt
    if _m is None:
        from omnivoice import OmniVoice
        _m = OmniVoice.from_pretrained('k2-fsa/OmniVoice', device_map='cpu', dtype=torch.float32)
        ref, sr = sf.read(REF_WAV); ref = ref.astype('float32')
        if ref.ndim > 1: ref = ref.mean(1)
        _prompt = _m.create_voice_clone_prompt(ref_audio=(torch.tensor(ref).unsqueeze(0), sr), ref_text=REF_TEXT)
    return _m
def gen(text, seed, speed=1.0, instruct=INSTRUCT):
    m = model(); torch.manual_seed(seed)
    kw = dict(text=text, language='hi', num_step=32, voice_clone_prompt=_prompt, speed=speed)
    if instruct: kw['instruct'] = instruct
    return np.asarray(m.generate(**kw)[0]).astype('float32').reshape(-1)
def whisper():
    global _wh
    if _wh is None:
        from faster_whisper import WhisperModel
        _wh = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=4)
    return _wh
def transcribe(a, sr=SR):
    a = librosa.resample(np.asarray(a, dtype='float32'), orig_sr=sr, target_sr=16000)   # ALWAYS 16 kHz into Whisper
    segs, _ = whisper().transcribe(a, language='hi', beam_size=5, word_timestamps=True, condition_on_previous_text=False)
    words = []
    for s in segs: words += [(w.word.strip(), float(w.start), float(w.end)) for w in (s.words or [])]
    return words
LATIN = [('nerdlogic.co', 'नर्डलॉजिक डॉट सी ओ'), ('nerdlogic', 'नर्डलॉजिक'), ('nerd logic', 'नर्डलॉजिक'), ('.co', 'डॉट सी ओ'), ('follow', 'फॉलो'), ('share', 'शेयर'), ('film', 'फिल्म'), ('scene', 'सीन')]
def norm_heard(tx):
    t = tx.lower()
    for a, b in LATIN: t = t.replace(a, b)
    return t
TERMS = ['जटायू', 'चंद्रहास', 'अनुपम', 'खेर', 'सीता', 'रावण', 'लंका', 'लन्का', 'नर्डलॉजिक']
def term_hits(text, heard):
    ts = [t for t in TERMS if C_in(t, text)]
    return {t: fuzz.partial_ratio(skel(t), skel(norm_heard(heard))) for t in ts}
def C_in(t, text): return skel(t) in skel(text)
def coverage(text, words):
    tx = norm_heard(''.join(w[0] for w in words))
    return len(skel(tx)) / max(1, len(skel(text))), fuzz.ratio(skel(text), skel(tx)), tx
