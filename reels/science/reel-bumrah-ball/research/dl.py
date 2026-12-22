import sys, hashlib, urllib.request, urllib.parse, time, os
UA={'User-Agent':'nerdlogic-reel-research/1.0 (https://github.com/SandeshKale/video-generator; educational video)'}
for name in sys.argv[1:]:
    n=name.replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest(); q=urllib.parse.quote(n)
    out='research/photos/raw/'+n
    if os.path.exists(out): continue
    for w in (1920,):
        u=f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}' if w else f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}'
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
            if d[:3]==b'\xff\xd8\xff': open(out,'wb').write(d); print('ok',w,len(d),n); break
        except Exception as e: print('err',w,e,n)
        time.sleep(2)
    time.sleep(25)
