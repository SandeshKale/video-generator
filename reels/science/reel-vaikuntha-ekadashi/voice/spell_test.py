import sys, json, numpy as np, soundfile as sf, torch, librosa
from omnivoice import OmniVoice
from faster_whisper import WhisperModel
torch.set_num_threads(4); SR=24000
ref,_=sf.read('audio/takes/ref.wav'); m=OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map="cpu", dtype=torch.float32)
P=m.create_voice_clone_prompt(ref_audio=(torch.tensor(ref.astype('float32')).unsqueeze(0),SR), ref_text='ब्लिंकिट और ज़ेप्टो से कहा गया, दस मिनट बोलना बंद करो।')
wh=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
for txt in sys.argv[1:]:
    torch.manual_seed(5); a=np.asarray(m.generate(text=txt,language='hi',num_step=32,speed=1.0,voice_clone_prompt=P)[0]).astype('float32')
    y=librosa.resample(a,orig_sr=SR,target_sr=16000); segs,_=wh.transcribe(y,language='hi',beam_size=5,word_timestamps=True)
    ws=[(w.word,round(w.start,2),round(w.end,2)) for s in segs for w in s.words]
    print(repr(txt), round(len(a)/SR,2), ws, flush=True); sf.write('/tmp/claude-0/s/374119887951/scratchpad/sp_%d.wav'%abs(hash(txt)%1000),a,SR)
