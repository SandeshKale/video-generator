#!/usr/bin/env python3
"""Re-download the free 3D assets used by blender/film2.py into /tmp/art (not committed: raw .blend files are never redistributed).
Blendkit free assets (royalty-free / CC0): Elephant (Irena Aidlin Moonin, animated), Draft horse (Irena Aidlin Moonin, rigged),
Indian Warrior (Muhammed Ismayil, rigged), Medieval Banner (Mutanzom3D), Spear (foehn N, CC0), Medieval Shield (Elin Abraz), Diya scan.
ambientCG (CC0): Ground109, Wood099."""
import json, subprocess, urllib.parse, os, zipfile
UA = 'nerdlogic-reel-builder/1.0'; BK = '/tmp/art/bk'; os.makedirs(BK, exist_ok=True)
def get(u, o=None):
    r = subprocess.run(['curl', '-sL', '-A', UA] + (['-o', o] if o else []) + [u], capture_output=True, text=not o); return r.stdout
ASSETS = {'elephant': ('Elephant', 'be14d5a1'), 'draft_horse': ('Draft horse', 'f844b8ab'), 'indian_warrior': ('Indian Warrior', '4d904cfb'),
          'medieval_banner': ('Medieval Banner', 'd064034d'), 'spear': ('Spear', '1ca431f7'), 'medieval_shield': ('Medieval Shield', '6a04a641')}
for fn, (q, pre) in ASSETS.items():
    if os.path.exists(f'{BK}/{fn}.blend'): continue
    d = json.loads(get('https://www.blendkit.com/api/v1/search/?query=' + urllib.parse.quote(q + ' asset_type:model is_free:true')))
    r = next(x for x in d['results'] if x['assetBaseId'].startswith(pre)); dl = next(f['downloadUrl'] for f in r['files'] if f['fileType'] == 'blend')
    get(json.loads(get(dl + '?scene_uuid=00000000-0000-0000-0000-000000000000'))['filePath'], f'{BK}/{fn}.blend'); print(fn, 'ok')
os.makedirs('/tmp/art/dl/bk_diya', exist_ok=True)
if not os.path.exists('/tmp/art/dl/bk_diya/diya.blend'):
    j = json.loads(get('https://www.blendkit.com/api/v1/downloads/a9ff4b7d-8399-4b81-aa41-12ba80e059f3/?scene_uuid=00000000-0000-0000-0000-000000000000')); get(j['filePath'], '/tmp/art/dl/bk_diya/diya.blend')
for g, sub in (('Ground109', 'ground'), ('Wood099', 'wood')):
    d = f'/tmp/art/dl/{sub}/{g}' if sub == 'ground' else f'/tmp/art/dl/{sub}'
    if os.path.exists(d) and any('Color' in x for x in os.listdir(d)): continue
    os.makedirs(d, exist_ok=True); z = d + '/a.zip'; get(f'https://ambientcg.com/get?file={g}_1K-JPG.zip', z); zipfile.ZipFile(z).extractall(d); print(g, 'ok')
