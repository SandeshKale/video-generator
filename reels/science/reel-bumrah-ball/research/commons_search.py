import urllib.error
import sys, json, urllib.request, urllib.parse
UA={'User-Agent':'reel-research-bot/1.0 (educational video; contact via repo)'}
def q(term, n=12):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch=term+' filetype:bitmap',gsrnamespace=6,gsrlimit=n,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=1600))
    import time
    for k in range(6):
        try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30)); break
        except urllib.error.HTTPError as e: print('http',e.code,flush=True); time.sleep(20*(k+1))
    else: return
    time.sleep(8)
    for p in (d.get('query',{}).get('pages',{}) or {}).values():
        ii=p['imageinfo'][0]; em=ii.get('extmetadata',{})
        print(json.dumps(dict(t=p['title'],w=ii['width'],h=ii['height'],lic=em.get('LicenseShortName',{}).get('value'),art=(em.get('Artist',{}).get('value') or '')[:80],thumb=ii.get('thumburl')),ensure_ascii=False))
for t in sys.argv[1:]: print('##',t); q(t)
