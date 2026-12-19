import sys, json, urllib.request, urllib.parse
UA={'User-Agent':'reel-research-bot/1.0 (educational video)'}
for t in sys.argv[1:]:
    print('##',t)
    u='https://api.openverse.org/v1/images/?'+urllib.parse.urlencode(dict(q=t,page_size=12,license_type='commercial,modification'))
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
    for r in d['results']:
        print(json.dumps({k:r.get(k) for k in ['id','title','creator','license','license_version','source','width','height','url','foreign_landing_url']},ensure_ascii=False))
