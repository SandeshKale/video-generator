#!/usr/bin/env python3
"""Narration with the repo's OmniVoice clone. One take per script group; resumable (cached takes are kept).
usage: <python with omnivoice> voice.py <project_dir>      env RETRY=g2,g5 re-rolls groups"""
import os, sys, json, re, difflib
import numpy as np, soundfile as sf, torch, librosa
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from textnorm import coverage
P = os.path.abspath(sys.argv[1]); cfg = json.load(open(P + '/reel.config.json')); sc = json.load(open(P + '/' + cfg['script']))
TK = P + '/audio/takes'; os.makedirs(TK, exist_ok=True); SR = 24000
redo = set(filter(None, os.environ.get('RETRY', '').split(',')))
# breath groups: one take per group (the reel sessions' rule: short lone takes drift in pitch, never cut inside a take)
G = {g['id']: g for g in sc['groups']}
UNITS = [{'id': '-'.join(ids), 'text': ' '.join(G[i]['text'] for i in ids), 'say': ' '.join(G[i]['say'] for i in ids), 'expect': ' '.join(G[i].get('expect', G[i]['say'] if sc['lang'] == 'hi' else G[i]['text']) for i in ids)} for ids in sc.get('breaths', [[g['id']] for g in sc['groups']])]
todo = [u for u in UNITS if u['id'] in redo or not os.path.exists(f"{TK}/{u['id']}.wav")]
if todo:
    from omnivoice import OmniVoice
    from faster_whisper import WhisperModel
    from transformers import AutoFeatureExtractor, WavLMForXVector
    torch.set_num_threads(4)
    m = OmniVoice.from_pretrained('k2-fsa/OmniVoice', device_map='cpu', dtype=torch.float32)
    wh = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4)
    fe = AutoFeatureExtractor.from_pretrained('microsoft/wavlm-base-plus-sv'); sv = WavLMForXVector.from_pretrained('microsoft/wavlm-base-plus-sv').eval()
    d = cfg['voice'].get('design'); rp = os.path.join(P, cfg['voice']['ref_wav'])
    if d and not os.path.exists(rp):                 # OmniVoice voice design: make the reference once, then clone every group from it (one voice)
        torch.manual_seed(d['seed'])
        sf.write(rp, np.asarray(m.generate(text=cfg['voice']['ref_text'], instruct=d['instruct'], language=sc['lang'], num_step=cfg['voice']['num_step'], speed=cfg['voice']['speed'])[0], dtype='float32'), SR)
    ref, sr = sf.read(rp, dtype='float32')
    if sr != SR: ref = librosa.resample(ref, orig_sr=sr, target_sr=SR)
    prompt = m.create_voice_clone_prompt(ref_audio=(torch.tensor(ref).unsqueeze(0), SR), ref_text=cfg['voice']['ref_text'])
    def emb(a):
        with torch.no_grad(): return sv(**fe(librosa.resample(a, orig_sr=SR, target_sr=16000), sampling_rate=16000, return_tensors='pt')).embeddings[0]
    RE = emb(ref)
    for u in todo:
        best = None; sp = cfg['voice']['speed']
        for seed in (11, 23, 37):
            torch.manual_seed(seed + (100 if u['id'] in redo else 0))
            a = np.asarray(m.generate(text=u['say'], language=sc['lang'], num_step=cfg['voice']['num_step'], speed=sp, voice_clone_prompt=prompt, **({'instruct': cfg['voice']['instruct']} if cfg['voice'].get('instruct') else {}))[0], dtype='float32')
            heard = ' '.join(s.text for s in wh.transcribe(librosa.resample(a, orig_sr=SR, target_sr=16000), language=sc['lang'])[0])
            cov = coverage(u.get('expect', u['text']), heard)                   # no dropped words
            sim = float(torch.cosine_similarity(RE, emb(a), dim=0)); wps = len(u['say'].split()) / (len(librosa.effects.trim(a, top_db=38)[0]) / SR)
            score = cov + .5 * sim - .4 * max(0, wps - 3.6)
            print(u['id'], seed, 'cov', round(cov, 3), 'sim', round(sim, 3), 'wps', round(wps, 2), heard, flush=True)
            if best is None or score > best[0]: best = (score, a, {'coverage': round(cov, 3), 'similarity': round(sim, 3), 'words_per_s': round(wps, 2), 'heard': heard})
            if cov >= (.85 if sc['lang'] == 'hi' else .97) and sim >= .9 and wps <= (3.9 if sc["lang"] == "hi" else 3.6): break
            if wps > (3.9 if sc["lang"] == "hi" else 3.6): sp = max(.82, sp * 3.45 / wps)        # the reel sessions slow down, never speed up
        sf.write(f"{TK}/{u['id']}.wav", best[1], SR)
        json.dump(best[2], open(f"{TK}/{u['id']}.json", 'w'))
# assemble: trim edges, level-match, 30 ms fades, designed gaps over a continuous room-tone bed (no digital silence)
out = []
for i, u in enumerate(UNITS):
    a, _ = sf.read(f"{TK}/{u['id']}.wav", dtype='float32'); a, _ = librosa.effects.trim(a, top_db=38)
    a = a * (0.09 / (np.sqrt(np.mean(a ** 2)) + 1e-9))
    if sc['lang'] == 'hi':                           # natural pauses: lengthen silences the take already has, never cut into a word
        h = 240; q = np.array([np.sqrt(np.mean(a[j:j + h] ** 2)) for j in range(0, len(a) - h, h)]) < .006
        parts, last, j = [], 0, 0
        while j < len(q):
            k = j
            while k < len(q) and q[k]: k += 1
            if (k - j) * h >= .2 * SR and j > 0 and k < len(q):
                mid = (j + k) // 2 * h; parts += [a[last:mid], np.zeros(max(0, int(.5 * SR) - (k - j) * h), 'float32')]; last = mid
            j = k + 1
        a = np.concatenate(parts + [a[last:]])
    f = int(.03 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    gap = .9 if i == len(UNITS) - 1 else (.65 if u['text'].rstrip().endswith('?') else (.55 if sc['lang'] == 'hi' else .32))
    out.append(a); out.append(np.zeros(int(SR * gap), 'float32'))
y = np.concatenate(out)
n = np.convolve(np.random.default_rng(3).standard_normal(len(y)), np.ones(6) / 6, 'same').astype('float32')
y = y + n * (10 ** (-52 / 20) / (np.sqrt(np.mean(n ** 2)) + 1e-9)); y *= min(1, .95 / np.abs(y).max())
sf.write(P + '/audio/narration.wav', y, SR); print('narration', round(len(y) / SR, 2), 's')
