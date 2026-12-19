"""Carrier test (as docs/HINGLISH-PRONUNCIATION-LEXICON.md): each phrase spoken in the cloned voice, heard back by Whisper with digit tokens suppressed."""
import re, sys, numpy as np, soundfile as sf, torch, librosa
from omnivoice import OmniVoice
from faster_whisper import WhisperModel
torch.set_num_threads(4); SR = 24000
m = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cpu", dtype=torch.float32); wh = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=4)
tok = wh.hf_tokenizer; sup = [i for t, i in tok.get_vocab().items() if re.search(r'[0-9]', t)]
ref, _ = sf.read('/home/user/video-generator/reels/tech/reel-quick-commerce-itna-jaldi/audio/takes3/h1_ref.wav')
P = m.create_voice_clone_prompt(ref_audio=(torch.tensor(ref.astype('float32')).unsqueeze(0), SR), ref_text='ब्लिंकिट और ज़ेप्टो से कहा गया, दस मिनट बोलना बंद करो।')
phr = sys.argv[1:]
for p in phr:
    for seed in (1, 2):
        torch.manual_seed(seed); a = np.asarray(m.generate(text=f'सुनिए, {p}, बस यही बोलना है।', language='hi', num_step=32, speed=1.0, voice_clone_prompt=P)[0]).astype('float32')
        y = librosa.resample(a, orig_sr=SR, target_sr=16000); segs, _ = wh.transcribe(y, language='hi', beam_size=5, suppress_tokens=sup + [-1], condition_on_previous_text=False)
        print(p, '| seed', seed, '|', ' '.join(s.text.strip() for s in segs), flush=True)
