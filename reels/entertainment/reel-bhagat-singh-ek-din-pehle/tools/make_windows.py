#!/usr/bin/env python3
"""qa/used-windows.json + qa/windows/*.mp4: the exact source segments the page plays (FT table in site/index.html, speech-timed shot boundaries from site/timing.js).
Each window is cut from the raw Drive clip with the same bottom crop the page uses (Grok mark), no rescale, no retime, so the semantic gate judges what is on screen."""
import json, os, re, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = open(R + '/site/index.html', encoding='utf-8').read()
FT = json.loads(re.sub(r'(?<=[ ,])\.(?=\d)', '0.', re.search(r"var FT = (\[\[.*?\]\]);", html, re.S).group(1).replace("'", '"')))
T = json.loads(open(R + '/site/timing.js').read()[len('window.TIMING='):-1]); G = {g['id']: g for g in T['groups']}
SM = {'g1': ['v1', 'v2'], 'g2': ['v3', 'v4'], 'g3': ['v5', 'v6'], 'g4': ['v7', 'v8'], 'g5': ['v9'], 'g6': ['v11'], 'g7': ['v12'], 'g8': ['v13'], 'g9': ['v14'], 'g10': ['v15'], 'g11': ['v16'], 'g12': ['v17']}
st = [G[SM[k][0]]['start'] for k in sorted(SM, key=lambda x: int(x[1:]))]; en = [G[SM[k][-1]]['end'] for k in sorted(SM, key=lambda x: int(x[1:]))]
A = lambda i: 0.0 if i == 0 else (en[i - 1] + st[i]) / 2
B = lambda i: 54.4 if i == 11 else A(i + 1)
os.makedirs(R + '/qa/windows', exist_ok=True); out = []
for i, (n, t0, t1) in enumerate(FT):
    d = B(i) - A(i); rate = min(1.0, (t1 - t0) / d); used = d * rate; name = f'g{i+1:02d}_shot{n}'
    src = f'{R}/clips/raw/shot{n}.mp4'; h = int(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src]).split()[0].split(b',')[1]); w = int(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width', '-of', 'csv=p=0', src]).split()[0])
    ch = h - (54 if w == 480 else 48)
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-ss', f'{t0:.3f}', '-i', src, '-t', f'{min(used, 6.04 - t0):.3f}', '-an', '-vf', f'crop={w}:{ch}:0:0', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', f'{R}/qa/windows/{name}.mp4'], check=True)
    out.append(dict(shot=f'g{i+1}', clip=f'shot{n}', src_start=round(t0, 3), src_len=round(min(used, 6.04 - t0), 3), shot_start=round(A(i), 3), shot_len=round(d, 3), play_rate=round(rate, 3), window=name + '.mp4'))
json.dump(out, open(R + '/qa/used-windows.json', 'w'), ensure_ascii=False, indent=1); print(json.dumps([(o['shot'], o['clip'], o['src_len'], o['shot_len'], o['play_rate']) for o in out]))
