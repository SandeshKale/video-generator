#!/usr/bin/env python3
"""King trailer reaction — OmniVoice Hindi voice-over (one voice, breath-group takes).
Stage 1  `python3 voice/build_voice.py open [N]`  : voice-DESIGN candidates for the opening group g1 (no reference take exists for this reel); picks the best, saves audio/open_cands/*.wav + audio/takes/g1.wav + audio/qc3.json
Stage 2  `python3 voice/build_voice.py rest`      : every other group CLONED from the accepted g1 take (create_voice_clone_prompt)   env RETRY=g4,g7 re-rolls
Gates per take: Whisper (digits suppressed) coverage 0.93-1.08, no internal gap > 0.75 s, 2.3-6.2 words/s, key terms present, f0 near the opening take, WavLM similarity to it. Speed 1.0, no tempo change, no cutting.
"""
import os, sys, re, json, time, numpy as np, soundfile as sf, torch, librosa
from rapidfuzz import fuzz
from omnivoice import OmniVoice
from faster_whisper import WhisperModel
torch.set_num_threads(4)
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H); OUT = R + '/audio'; TK = OUT + '/takes'; CA = OUT + '/open_cands'
for p in (TK, CA): os.makedirs(p, exist_ok=True)
SR = 24000; SPEED = 1.0; INS = 'male, middle-aged, low pitch, indian accent'
SL = json.load(open(R + '/script.json')); S = {s['id']: s for s in SL['sentences']}
GROUPS = []
for s in SL['sentences']:
    if not GROUPS or GROUPS[-1][0] != s['g']: GROUPS.append((s['g'], []))
    GROUPS[-1][1].append(s['id'])
MERGE = {'ट':'त','ठ':'थ','ड':'द','ढ':'ध','ष':'स','श':'स','ण':'न','ञ':'न','ङ':'न','ज़':'ज','फ़':'फ','क़':'क','ख़':'ख','ग़':'ग','ड़':'र','ढ़':'र','ऑ':'ओ','ऐ':'ए','औ':'ओ','ई':'इ','ऊ':'उ','आ':'अ'}
def skel(t):
    t = re.sub(r'[़्ँंःा-ौ॑-॔।,.?!\'"’‘ \-—]', '', t); return ''.join(MERGE.get(c, c) for c in t)
# key words that must be heard (spoken forms): repo, EMI, the three amounts, floating, fixed, RBI, FD, subscribe, brand
TERMS = {'g1': ['किंग|किन्ग|किंघ|king', 'आ गई|आ गयी|आगई', 'पक्का|पक्का|पका|पक्क', 'रिपोर्टेड|रिपोर्टड|रिपोर्ट'],
         'g2': ['पंद्रह|पन्द्रह|पंदरह|15|पंद्रा|पंद्राइ|पंदल|पन्द्रा|पंद्र', 'चौबीस|चौबिस|24', 'दिसंबर|दिसम्बर|डिसेंबर', 'सिद्धार्थ|सिद्धार्त|सिधार्थ|सिद्धार्थान|सिधार्थान|सिद्धार्तान', 'आनंद|आनन्द|आनन|आनंद'],
         'g3': ['असैसिन|असासिन|असैसीन|असेसिन|असेसीन|एसेसिन', 'शागिर्द|शगिर्द|शागिर्ध|शागिरद', 'रिपोर्ट'],
         'g4': ['एक्शन|ऐक्शन|एक्सन', 'थ्रिलर|ट्रिलर|थ्रीलर', 'पहली बार'],
         'g5': ['अभिषेक|अभिशेक|अभिषेख|अबिशेक|अभीशेक|अबिषेक|अभिसेक|अभीषेक', 'विलेन|विलन|वीलन'],
         'g6': ['दीपिका|दिपिका|दीपीका', 'पादुकोण|पादुकोन|पादुकोणे', 'रानी|रानि', 'मुखर्जी|मुखर्ज़ी|मुखर्जि', 'अनिल|अनील', 'कपूर|कपुर'],
         'g7': ['सचिन|सचन|सचीन|सचन्'], 'g7b': ['तमिल|तमील', 'तेलुगु|तेलुगू|तेलूगू|तेलगु|तेलगू', 'हिंदी|हिन्दी'],
         'g8': ['रिएक्शन|रिऐक्शन|रीएक्शन', 'मिले|मिल'],
         'g9': ['एआई|ए आई|एई|ऐआई|ai', 'इलस्ट्रेशन|इलुस्ट्रेशन|इल्लस्ट्रेशन|इलस्ट्रेसन'],
         'g10': ['वोट|वोठ', 'हिट', 'मिस', 'कमेंट|कमेन्ट|कमैंट'],
         'g11': ['लाइक|लाईक', 'शेयर|शेर|शेअर', 'सब्सक्राइब|सबस्क्राइब|सब्सक्राईब', 'नर्ड लॉजिक|नर्डलॉजिक|नर्ड लोजिक|nerdlogic']}
def f0v(a):
    y = librosa.resample(a, orig_sr=SR, target_sr=16000); f0, _, _ = librosa.pyin(y, fmin=70, fmax=400, sr=16000, frame_length=1024, hop_length=160); f = f0[~np.isnan(f0)]
    return (float(np.median(f)), float(np.std(12*np.log2(f/np.median(f))))) if len(f) > 20 else (0.0, 0.0)
def longest_silence(a):
    fr = librosa.util.frame(a, frame_length=480, hop_length=240); r = np.sqrt((fr**2).mean(0)); v = r > r.max()*0.04; idx = np.where(v)[0]
    if len(idx) < 2: return 0.0
    v = v[idx[0]:idx[-1]+1]; best = cur = 0
    for x in v: cur = 0 if x else cur + 1; best = max(best, cur)
    return best * 0.01
from transformers import AutoFeatureExtractor, WavLMForXVector
_fe = AutoFeatureExtractor.from_pretrained('microsoft/wavlm-base-plus-sv'); _sv = WavLMForXVector.from_pretrained('microsoft/wavlm-base-plus-sv').eval()
def timbre(a):
    y = librosa.resample(a, orig_sr=SR, target_sr=16000)
    with torch.no_grad(): return _sv(**_fe(y, sampling_rate=16000, return_tensors='pt')).embeddings[0]
def sim(u, v): return float(torch.nn.functional.cosine_similarity(u, v, dim=0))
m = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cpu", dtype=torch.float32)
wh = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=4)
_tok = wh.hf_tokenizer; SUP = [-1] + [i for i in range(_tok.get_vocab_size()) if re.search(r'[0-9०-९]', _tok.decode([i]))]
LAT = [('reported','रिपोर्टेड'),('vote','वोट'),('hit','हिट'),('miss','मिस'),('comment','कमेंट'),('trailer','ट्रेलर'),('illustration','इलस्ट्रेशन'),('video','वीडियो'),('videos','वीडियो'),('thriller','थ्रिलर'),('social media','सोशल मीडिया'),('reaction','रिएक्शन'),('reactions','रिएक्शन'),('music','म्यूजिक'),('film','फिल्म'),('king','किंग'),('like','लाइक'),('share','शेयर'),('subscribe','सब्सक्राइब'),('nerd logic','नर्ड लॉजिक'),('nerdlogic','नर्ड लॉजिक'),('thriller','थ्रिलर'),('action','एक्शन'),('ai','एआई')]
def norm_heard(t):
    for k, v in LAT: t = re.sub(k, ' ' + v + ' ', t, flags=re.I)
    return t
def transcribe(a):
    a = librosa.resample(np.asarray(a, dtype='float32'), orig_sr=SR, target_sr=16000)
    segs, _ = wh.transcribe(a, language='hi', beam_size=5, word_timestamps=True, condition_on_previous_text=False, suppress_tokens=SUP); words = []
    for s in segs: words += [(w.word, w.start, w.end) for w in (s.words or [])]
    return words
def analyse(gid, a, ref_f0=None, ref_t=None):
    text = ' '.join(S[i]['B'] for i in dict(GROUPS)[gid]); words = transcribe(a); tx = norm_heard(''.join(w[0] for w in words))
    ratio = fuzz.ratio(skel(text), skel(tx)); cov = len(skel(tx)) / max(1, len(skel(text)))
    miss = [t.split('|')[0] for t in TERMS.get(gid, []) if max(fuzz.partial_ratio(skel(x), skel(tx)) for x in t.split('|')) < 72]
    mg = longest_silence(a); rate = len(words) / max(0.1, (words[-1][2] - words[0][1])) if words else 0; f0, vv = f0v(a)
    td = sim(timbre(a), ref_t) if ref_t is not None else 1.0
    ok = 0.93 <= cov <= 1.08 and mg <= 0.75 and 2.3 <= rate <= float(os.environ.get('RATE_MAX', 6.2)) and not miss
    score = 0.4*ratio + (25 if ok else 0) + min(15, 4*vv) + (20*max(0, min(1, (td-0.8)/0.2)) if ref_t is not None else 10) - 5*len(miss) - (30 if cov < 0.9 else 0)
    if ref_f0: score -= 1.5*max(0, abs(f0 - ref_f0) - 12)
    return dict(score=round(score, 1), ratio=round(ratio, 1), cov=round(cov, 3), miss=miss, f0=round(f0), pitchvar=round(vv, 1), sim=round(td, 3), longest_silence=round(mg, 2), rate=round(rate, 2),
                dur=round(len(a)/SR, 2), ok=bool(ok), heard=' '.join(w[0].strip() for w in words), words=[(w[0], round(w[1], 3), round(w[2], 3)) for w in words]), words
qp = OUT + '/qc3.json'; qc = json.load(open(qp)) if os.path.exists(qp) else {}
stage = sys.argv[1] if len(sys.argv) > 1 else 'open'
if stage == 'open':
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 6; text = ' '.join(S[i]['B'] for i in dict(GROUPS)['g1']); res = []
    for k in range(N):
        torch.manual_seed(100 + k); t0 = time.time()
        a = np.asarray(m.generate(text=text, language='hi', num_step=32, speed=SPEED, instruct=INS)[0]).astype('float32'); sf.write(f'{CA}/g1_c{k}.wav', a, SR)
        q, _ = analyse('g1', a); q['cand'] = k; res.append(q)
        print('cand', k, {x: q[x] for x in ('score', 'ratio', 'cov', 'miss', 'f0', 'pitchvar', 'rate', 'longest_silence', 'dur', 'ok')}, '|', q['heard'], f'({time.time()-t0:.0f}s)', flush=True)
        json.dump(res, open(OUT + '/open_cands.json', 'w'), ensure_ascii=False, indent=1)
    best = max(res, key=lambda q: q['score']); print('BEST', best['cand'], best['score'])
    a, _ = sf.read(f"{CA}/g1_c{best['cand']}.wav"); sf.write(f'{TK}/g1.wav', a, SR); sf.write(f'{TK}/ref.wav', a, SR)
    qc['g1'] = {k: v for k, v in best.items() if k != 'cand'}; json.dump(qc, open(qp, 'w'), ensure_ascii=False, indent=1)
else:
    ref, _ = sf.read(R + '/voice/ref_rbi_g1.wav'); ref = ref.astype('float32'); REF_TEXT = open(R + '/voice/ref_rbi_g1.txt', encoding='utf8').read().strip()
    PROMPT = m.create_voice_clone_prompt(ref_audio=(torch.tensor(ref).unsqueeze(0), SR), ref_text=REF_TEXT)
    REF_F0, _v = f0v(ref); REF_T = timbre(ref); print('ref f0', round(REF_F0), flush=True)
    RETRY = [x for x in os.environ.get('RETRY', '').split(',') if x]
    for x in RETRY: qc.pop(x, None)
    PICK = dict(p.split(':') for p in os.environ.get('PICK', '').split(',') if ':' in p)   # PICK=g9:0 -> regenerate exactly that attempt and keep it
    for gi, (gid, ids) in enumerate(GROUPS):
        if (gid in qc and os.path.exists(f'{TK}/{gid}.wav')): continue
        text = ' '.join(S[i]['B'] for i in ids); best = None
        for tr in (range(int(PICK[gid]), int(PICK[gid]) + 1) if gid in PICK else range(int(os.environ.get('TRIES', 10)) if gid in RETRY else 5)):
            t0 = time.time(); torch.manual_seed(2000 + 41*gi + tr)
            a = np.asarray(m.generate(text=text, language='hi', num_step=32, speed=SPEED, voice_clone_prompt=PROMPT)[0]).astype('float32')
            q, _w = analyse(gid, a, REF_F0, REF_T)
            print(gid, tr, {x: q[x] for x in ('score', 'ratio', 'cov', 'miss', 'f0', 'sim', 'rate', 'longest_silence', 'dur', 'ok')}, '|', q['heard'], f'({time.time()-t0:.0f}s)', flush=True)
            if best is None or q['score'] > best[0]['score']: best = (q, a)
            if gid in PICK or (not os.environ.get('ALL') and q['ok'] and q['ratio'] >= 78 and q['sim'] >= 0.90 and abs(q['f0'] - REF_F0) <= 18): break
        sf.write(f'{TK}/{gid}.wav', best[1], SR); qc[gid] = best[0]; json.dump(qc, open(qp, 'w'), ensure_ascii=False, indent=1)
    print('rest done', flush=True)
