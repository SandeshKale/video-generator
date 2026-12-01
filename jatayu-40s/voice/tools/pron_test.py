import sys, json, time, soundfile as sf
sys.path.insert(0, '/home/user/video-generator/jatayu-40s/voice/tools'); import common as C
OUT = sys.argv[1]
T = json.load(open(sys.argv[2]))
res = {}
SEEDS = (11, 12)
for k, text in T.items():
    for seed in SEEDS:
        t0 = time.time(); a = C.gen(text, seed); w = C.transcribe(a); cov, ratio, tx = C.coverage(text, w)
        sf.write(f'{OUT}/{k}_{seed}.wav', a, C.SR)
        res[f'{k}_{seed}'] = dict(text=text, heard=tx, cov=round(cov, 2), ratio=ratio, dur=round(len(a)/C.SR, 2))
        print(k, seed, f'{time.time()-t0:.0f}s', 'cov', round(cov, 2), 'ratio', ratio, '| heard:', tx, flush=True)
json.dump(res, open(f'{OUT}/pron.json', 'w'), ensure_ascii=False, indent=1)
