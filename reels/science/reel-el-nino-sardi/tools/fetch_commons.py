#!/usr/bin/env python3
"""Download the chosen Wikimedia Commons originals (upload.wikimedia.org only), honouring Retry-After; skips files already present.
Metadata (licence, author, page URL) is read from the search json and written to site/img/raw/commons_meta.json for caption.md credits."""
import json, sys, time, os, urllib.request, urllib.error
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
d = json.load(open(SRC)); UA = {'User-Agent': 'reel-research-bot/1.0 (educational science video)'}
PICK = [(99,'c_noaa_coastwatch_2026'),(2,'c_indiagate_fog'),(11,'c_coldwave_traffic'),(17,'c_copernicus_fog'),(19,'c_brahmaputra_fog'),(76,'c_wd_2013'),(55,'c_modis_snow_jk'),(4,'c_cp_fog'),(8,'c_tourists_fog'),(0,'c_metro_fog'),(152,'c_noaa_pollution'),(30,'c_mobike_chill'),(21,'c_iss46_nindia_night')]
mp = OUT + '/commons_meta.json'; meta = json.load(open(mp)) if os.path.exists(mp) else {}
for i, name in PICK:
    x = d[i]; ext = x['url'].rsplit('.', 1)[1].lower()
    if os.path.exists(f'{OUT}/{name}.{ext}'): continue
    for k in range(40):
        try:
            data = urllib.request.urlopen(urllib.request.Request(x['url'], headers=UA), timeout=120).read()
            open(f'{OUT}/{name}.{ext}', 'wb').write(data); meta[name] = x; json.dump(meta, open(mp, 'w'), ensure_ascii=False, indent=1); print('OK', name, len(data), flush=True); break
        except urllib.error.HTTPError as e:
            w = int(e.headers.get('retry-after') or 30) + 5; print('429' if e.code == 429 else e.code, name, 'wait', w, flush=True)
            if e.code != 429: break
            time.sleep(min(w, 700))
    time.sleep(8)
print('ALLDONE', flush=True)
