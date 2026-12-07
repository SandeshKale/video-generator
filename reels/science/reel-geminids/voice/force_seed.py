"""Force a specific seed for one group (when the score picks a take whose heard text shows a mispronunciation).
usage: FORCE=g1:5,g9:2 [INSTALL=1] python3 voice/force_seed.py   (seed = 2000 + 41*group_index + take, same as build_voice.py)"""
import os, sys, json, re, numpy as np, soundfile as sf, torch, librosa
from omnivoice import OmniVoice
from faster_whisper import WhisperModel
torch.set_num_threads(4)
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H); SR = 24000
SL = json.load(open(R + '/script.json'))['sentences']; GROUPS = []
for x in SL:
    if not GROUPS or GROUPS[-1][0] != x['g']: GROUPS.append((x['g'], []))
    GROUPS[-1][1].append(x)
m = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cpu", dtype=torch.float32); wh = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=4)
ref, _ = sf.read(R + '/audio/takes/ref.wav')
PROMPT = m.create_voice_clone_prompt(ref_audio=(torch.tensor(ref.astype('float32')).unsqueeze(0), SR), ref_text='ब्लिंकिट और ज़ेप्टो से कहा गया, दस मिनट बोलना बंद करो।')
qp = R + '/audio/qc3.json'; qc = json.load(open(qp))
for spec in os.environ['FORCE'].split(','):
    gid, tr = spec.split(':'); gi = [g for g, _ in GROUPS].index(gid); text = ' '.join(s['B'] for s in GROUPS[gi][1])
    torch.manual_seed(2000 + 41 * gi + int(tr)); a = np.asarray(m.generate(text=text, language='hi', num_step=32, speed=float(sys.argv[1]) if len(sys.argv) > 1 else 1.0, voice_clone_prompt=PROMPT)[0]).astype('float32')
    y = librosa.resample(a, orig_sr=SR, target_sr=16000); segs, _ = wh.transcribe(y, language='hi', beam_size=5, word_timestamps=True, condition_on_previous_text=False)
    words = [(w.word, round(w.start, 3), round(w.end, 3)) for s in segs for w in (s.words or [])]
    os.makedirs(R + '/audio/cands', exist_ok=True); sf.write(f'{R}/audio/cands/{gid}_{tr}.wav', a, SR); json.dump(words, open(f'{R}/audio/cands/{gid}_{tr}.json', 'w'), ensure_ascii=False)
    if os.environ.get('INSTALL') != '1': print(gid, tr, ':', ' '.join(w[0] for w in words), flush=True); continue
    sf.write(f'{R}/audio/takes/{gid}.wav', a, SR); qc[gid] = dict(forced_seed=2000 + 41 * gi + int(tr), dur=round(len(a) / SR, 2), words=words)
    print(gid, 'forced take', tr, ':', ' '.join(w[0] for w in words), flush=True)
json.dump(qc, open(qp, 'w'), ensure_ascii=False, indent=1)
