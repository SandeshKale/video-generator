#!/usr/bin/env python3
"""Photoreal stills on CPU with RealVisXL V5.0 Lightning (CreativeML OpenRAIL++-M; commercial use allowed per its card). Every output is an AI image and is labelled so on screen.
usage: python3 tools/imggen.py tools/prompts.json [--only id1,id2]  -> gen/<id>.png"""
import json, os, sys, time, torch
from diffusers import StableDiffusionXLPipeline, EulerAncestralDiscreteScheduler
from huggingface_hub import hf_hub_download
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = json.load(open(sys.argv[1]))
only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
torch.set_num_threads(4); t0 = time.time()
pipe = StableDiffusionXLPipeline.from_single_file(hf_hub_download('SG161222/RealVisXL_V5.0_Lightning', 'RealVisXL_V5.0_Lightning_fp16.safetensors'), torch_dtype=torch.bfloat16, use_safetensors=True)
pipe.scheduler = EulerAncestralDiscreteScheduler.from_config(pipe.scheduler.config, timestep_spacing='trailing'); pipe.set_progress_bar_config(disable=True)
print('loaded', round(time.time() - t0), 's', flush=True)
NEG = 'cartoon, illustration, anime, 3d render, cgi, painting, drawing, text, letters, watermark, logo, signature, deformed, extra legs, extra limbs, extra fingers, gore, blood, corpse, modern clothing, guns, plastic skin, oversaturated'
for p in P:
    if only and p['id'] not in only: continue
    out = f"{R}/gen/{p['id']}.png"
    if os.path.exists(out): continue
    t1 = time.time(); g = torch.Generator('cpu').manual_seed(p.get('seed', 7))
    img = pipe(prompt=p['prompt'] + ', photorealistic, cinematic film still, 35mm lens, natural light, high detail, film grain', negative_prompt=NEG,
               width=p.get('w', 768), height=p.get('h', 1344), num_inference_steps=p.get('steps', 6), guidance_scale=1.7, generator=g).images[0]
    img.save(out); print(p['id'], round(time.time() - t1), 's', flush=True)
print('IMGDONE', flush=True)
