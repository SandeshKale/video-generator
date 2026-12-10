#!/usr/bin/env python3
"""Motion audit on the delivered MP4: mean abs pixel difference between frames 0.4 s apart (every 0.2 s), per shot, caption band + bottom UI masked.
PASS = every pair inside every shot differs by >= 1.0/255 (no frozen stretch longer than ~0.4 s)."""
import subprocess, numpy as np, json, sys
mp4 = sys.argv[1] if len(sys.argv) > 1 else 'reel.mp4'
S=[0,2.5,5.0,7.5,10.7,12.9,15.0,16.8,18.9,21.1,23.9,26.2,28.8,30.5,32.5,36.9,39.8,43.4,45.3,47.6,50.2,53.6,56.1,56.1,60.0]
W,H=270,480
raw=subprocess.run(['ffmpeg','-v','error','-i',mp4,'-vf',f'fps=30,scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32)
mask=np.ones((H,W),bool); mask[int(1310/4):int(1500/4),:]=False; mask[int(1500/4):,:]=False; mask[:int(140/4),:]=False
rows=[]; fails=[]
for i in range(24):
    a,b=round(S[i]*30),round(S[i+1]*30); d=[]
    for f in range(a,b-12,6):
        d.append(float(np.abs(F[f+12][mask]-F[f][mask]).mean()))
    rows.append((i+1,round(min(d),2) if d else None,round(float(np.mean(d)),2) if d else None))
    if d and min(d)<1.0: fails.append((i+1,round(min(d),2)))
for r in rows: print('shot %2d  min %s  mean %s'%r)
print('FAIL' if fails else 'PASS', fails)
json.dump({'rows':rows,'fails':fails},open('qa/motion_audit.json','w'))
