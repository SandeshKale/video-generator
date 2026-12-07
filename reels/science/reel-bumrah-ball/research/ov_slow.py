import sys, json, time, urllib.request, urllib.parse, urllib.error
UA={'User-Agent':'reel-research-bot/1.0 (educational video)'}
out=open(sys.argv[1],'a')
for t in sys.argv[2:]:
    for attempt in range(8):
        try:
            u='https://api.openverse.org/v1/images/?'+urllib.parse.urlencode(dict(q=t,page_size=20,license_type='commercial,modification'))
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30)); break
        except urllib.error.HTTPError as e:
            print(t,'http',e.code,flush=True); time.sleep(30*(attempt+1))
    else: continue
    for r in d['results']:
        r['_q']=t; out.write(json.dumps(r,ensure_ascii=False)+'\n')
    out.flush(); print(t,len(d['results']),flush=True); time.sleep(25)
