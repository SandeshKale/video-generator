#!/usr/bin/env python3
"""Narration with the repo's OmniVoice clone. One take per script group; resumable (cached takes are kept).
usage: <python with omnivoice> voice.py <project_dir>      env RETRY=g2,g5 re-rolls groups"""
import os, sys, json, re, difflib
import numpy as np, soundfile as sf, torch, librosa
P = os.path.abspath(sys.argv[1]); cfg = json.load(open(P + '/reel.config.json')); sc = json.load(open(P + '/' + cfg['script']))
TK = P + '/audio/takes'; os.makedirs(TK, exist_ok=True); SR = 24000
redo = set(filter(None, os.environ.get('RETRY', '').split(',')))
todo = [g for g in sc['groups'] if g['id'] in redo or not os.path.exists(f"{TK}/{g['id']}.wav")]
if todo:
    from omnivoice import OmniVoice
    from faster_whisper import WhisperModel
    torch.set_num_threads(4)
    m = OmniVoice.from_pretrained('k2-fsa/OmniVoice', device_map='cpu', dtype=torch.float32)
    wh = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4)
    ref, sr = sf.read(os.path.join(P, cfg['voice']['ref_wav']), dtype='float32')
    if sr != SR: ref = librosa.resample(ref, orig_sr=sr, target_sr=SR)
    prompt = m.create_voice_clone_prompt(ref_audio=(torch.tensor(ref).unsqueeze(0), SR), ref_text=cfg['voice']['ref_text'])
    norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
    for g in todo:
        best = None
        for seed in (11, 23, 37):
            torch.manual_seed(seed + (100 if g['id'] in redo else 0))
            a = np.asarray(m.generate(text=g['say'], language=sc['lang'], num_step=24, speed=cfg['voice']['speed'], voice_clone_prompt=prompt)[0], dtype='float32')
            heard = ' '.join(s.text for s in wh.transcribe(librosa.resample(a, orig_sr=SR, target_sr=16000), language=sc['lang'])[0])
            r = difflib.SequenceMatcher(None, norm(g['text']), norm(heard)).ratio()
            print(g['id'], seed, round(r, 2), round(len(a) / SR, 2), heard, flush=True)
            if best is None or r > best[0]: best = (r, a, heard)
            if r >= 0.86: break
        sf.write(f"{TK}/{g['id']}.wav", best[1], SR)
        json.dump({'ratio': round(best[0], 3), 'heard': best[2]}, open(f"{TK}/{g['id']}.json", 'w'))
# assemble: trim edge silence, level-match, fixed short gaps (no cutting inside a take, no tempo change)
out = []
for i, g in enumerate(sc['groups']):
    a, _ = sf.read(f"{TK}/{g['id']}.wav", dtype='float32'); a, _ = librosa.effects.trim(a, top_db=38)
    a = a * (0.09 / (np.sqrt(np.mean(a ** 2)) + 1e-9))
    f = int(.01 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    out.append(a); out.append(np.zeros(int(SR * (.14 if i < len(sc['groups']) - 1 else .9)), 'float32'))
y = np.concatenate(out); y *= min(1, .95 / np.abs(y).max())
sf.write(P + '/audio/narration.wav', y, SR); print('narration', round(len(y) / SR, 2), 's')
