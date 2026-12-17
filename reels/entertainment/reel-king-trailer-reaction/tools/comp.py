#!/usr/bin/env python3
"""python3 tools/comp.py OUT t1 t2 ... : composite overlay stills over base.mp4 frames, write comp_*.png and sheet.png (4 per row, half size)"""
import sys,subprocess,os
R='reels/entertainment/reel-king-trailer-reaction/'; out=sys.argv[1]; ts=[float(x) for x in sys.argv[2:]]
subprocess.run(['bun',R+'tools/shots.mjs',out]+[str(t) for t in ts],check=True)
fs=[]
for t in ts:
    ov=f'{out}/ov_{t:.2f}.png'; o=f'{out}/comp_{t:.2f}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-i',R+'build/base.mp4','-i',ov,'-filter_complex',f'[0:v]select=eq(n\\,{round(t*30)})[a];[a][1:v]overlay',  '-frames:v','1',o],check=True); fs.append(o)
for i in range(0,len(fs),4):
    grp=fs[i:i+4]
    cmd=['ffmpeg','-v','error','-y']
    for g in grp: cmd+=['-i',g]
    cmd+=['-filter_complex',''.join(f'[{j}:v]scale=540:-1[s{j}];' for j in range(len(grp)))+''.join(f'[s{j}]' for j in range(len(grp)))+f'hstack=inputs={len(grp)}',f'{out}/sheet_{i//4}.png']
    subprocess.run(cmd,check=True)
