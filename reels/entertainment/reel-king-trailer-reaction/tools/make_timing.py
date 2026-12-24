#!/usr/bin/env python3
"""Per-sentence spans + per-display-word times for captions, from the real voice timeline.
Sentence boundaries inside a group are placed by cumulative character fraction over Whisper's heard words,
snapped to the largest gap within +-2 words. Display words are spread by character weight inside the sentence."""
import json, re
R='reels/entertainment/reel-king-trailer-reaction/'
tl=json.load(open(R+'audio/timeline.json')); sc=json.load(open(R+'script.json'))
G={g['group']:g for g in tl['groups']}
OV={('g1',0):'पर',('g2',0):'निर्देशक',('g8',0):'किसी'}   # first word of the next sentence in a group
out={'speech_end':tl['speech_end'],'sentences':[],'words':{}}
for g in G.values():
    out['words'][g['group']]=[[w[0].strip(),round(w[1],3),round(w[2],3)] for w in g['words']]
for gid,g in G.items():
    W=g['words']; sents=[s for s in sc['sentences'] if s['g']==gid]
    lens=[len(re.sub(r'\s','',w[0])) for w in W]; tot=sum(lens)
    bl=[len(re.sub(r'[\s,।?.!]','',s['B'])) for s in sents]; btot=sum(bl)
    cuts=[0]; acc=0
    for i in range(len(sents)-1):
        acc+=bl[i]/btot; target=acc*tot; c=0; k=0
        for j,l in enumerate(lens):
            c+=l
            if c>=target: k=j+1; break
        best=k; bg=-1
        for j in range(max(1,k-3),min(len(W)-1,k+3)+1):
            gap=W[j][1]-W[j-1][2]
            if gap>bg: bg=gap; best=j
        ov=OV.get((gid,i))
        if ov:
            for j,w in enumerate(W):
                if w[0].strip()==ov: best=j; break
        cuts.append(best)
    cuts.append(len(W))
    for i,s in enumerate(sents):
        a=W[cuts[i]][1]; b=W[cuts[i+1]-1][2]
        toks=s['A'].replace('—',' ').split()
        wt=[max(1,len(re.sub(r'[,।?.!]','',t))) for t in toks]; sw=sum(wt)
        t=a; tt=[]
        for tok,w in zip(toks,wt):
            d=(b-a)*w/sw; tt.append([tok,round(t,3),round(t+d,3)]); t+=d
        out['sentences'].append({'id':s['id'],'g':gid,'a':round(a,3),'b':round(b,3),'toks':tt})
open(R+'site/timing.js','w').write('window.TL='+json.dumps(out,ensure_ascii=False)+';')
for s in out['sentences']: print(s['id'],s['a'],s['b'],' '.join(t[0] for t in s['toks']))
