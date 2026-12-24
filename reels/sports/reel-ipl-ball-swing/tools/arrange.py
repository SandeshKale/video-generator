"""Arranged synth score for the Azad reel (v2): soft kick + off-beat hats, minor-key bass, sustained pad and a pentatonic-free plucked motif.
Written after earshot/AudioSet showed that a plain pad+marimba bed was not heard as 'Music' under speech (music_frac 0.42): a pulse (kick/hats) plus bass, pad and pluck is,
at the same voice-over-music margin (min >= 13 dB). Everything is a pure function of the arguments (fixed RNG seed)."""
import numpy as np
from scipy.signal import butter, sosfilt
SR=48000; N=60*SR
def band(x,lo,hi): return sosfilt(butter(4,[lo,hi],'bp',fs=SR,output='sos'),x).astype('float32')
def lp(x,f): return sosfilt(butter(4,f,'lp',fs=SR,output='sos'),x).astype('float32')
def put(buf,sig,t,g=1.0):
    i=int(t*SR)
    if i<0: sig=sig[-i:]; i=0
    if i>=len(buf) or len(sig)==0: return
    n=min(len(sig),len(buf)-i); buf[i:i+n]+=sig[:n]*g
rng=np.random.default_rng(5)
BPM=96; beat=60/BPM
def kick():
    n=int(.35*SR); t=np.arange(n)/SR; f=45+90*np.exp(-t/.03); ph=2*np.pi*np.cumsum(f)/SR; return (np.sin(ph)*np.exp(-t/.14)).astype('float32')
def hat(o=False):
    n=int((.25 if o else .05)*SR); y=band(rng.standard_normal(n).astype('float32'),6500,13000)*np.exp(-np.arange(n)/SR/(.09 if o else .015)); return y.astype('float32')
def clap():
    n=int(.18*SR); y=band(rng.standard_normal(n).astype('float32'),1800,5200)*np.exp(-np.arange(n)/SR/.05); return y.astype('float32')
def bassn(f,d):
    n=int(d*SR); t=np.arange(n)/SR; y=lp((np.sign(np.sin(2*np.pi*f*t))*.6+np.sin(2*np.pi*f*t)),220)*np.minimum(1,t/.01)*np.exp(-t/.5); return y.astype('float32')
def pluck(f,d=.6):
    n=int(d*SR); t=np.arange(n)/SR; y=sum(np.sin(2*np.pi*f*k*t)/k for k in (1,2,3,4))*np.exp(-t/.22); y[:int(.003*SR)]*=np.linspace(0,1,int(.003*SR)); return y.astype('float32')
def padc(freqs,d):
    n=int(d*SR); t=np.arange(n)/SR; y=sum(lp(np.sign(np.sin(2*np.pi*f*t+k)),900) for k,f in enumerate(freqs)); env=np.minimum(1,t/.6)*np.minimum(1,(d-t)/.6); return (y*env/len(freqs)).astype('float32')
SCALE=[0,2,3,5,7,8,10]  # natural minor (serious, tribute)
def note(root,deg,oct=0): return root*2**((SCALE[deg%7]+12*(deg//7)+12*oct)/12)
ROOTS=[110,110,98,98,87.3,87.3,110,123.5,110,98,98,110,110,110]
def music(cfg, starts):
    m=np.zeros(N,'float32'); t=0.0; bar=0
    prog=[0,5,3,4]   # i VI iv v style degrees
    step=0
    while t<60-.1:
        si=max(i for i in range(len(starts)-1) if starts[i]<=t+1e-6); rt=ROOTS[si%len(ROOTS)]
        b=int(round(t/beat)); k=b%16; d=prog[(b//4)%4]
        if cfg.get('kick',1) and (k%4==0 or (cfg.get('synk',0) and k%8==6)): put(m,kick(),t,cfg['kick'])
        if cfg.get('clap',0) and k%8 in (4,): put(m,clap(),t,cfg['clap'])
        if cfg.get('hat',0):
            put(m,hat(),t,cfg['hat']*(1 if k%2 else .6)); put(m,hat(),t+beat/2,cfg['hat']*.5)
            if k%4==2: put(m,hat(True),t+beat/2,cfg['hat']*.7)
        if cfg.get('bass',0) and True: put(m,bassn(note(rt/2,d),beat*.9),t,cfg['bass'])
        if cfg.get('sub',0): put(m,(np.sin(2*np.pi*note(rt/2,d)*np.arange(int(beat*3.8*SR))/SR)*np.minimum(1,np.arange(int(beat*3.8*SR))/SR/.05)*np.exp(-np.arange(int(beat*3.8*SR))/SR/2.2)).astype('float32'),t,cfg['sub']) if k%4==0 else None
        if cfg.get('pad',0) and k%4==0: put(m,padc([note(rt,d),note(rt,d+2),note(rt,d+4)],beat*4+.6),t-.3,cfg['pad'])
        if cfg.get('pluck',0):
            for j,dg in enumerate([0,2,4,2][:4]): put(m,pluck(note(rt*2,d+dg)),t+j*beat/4*0 + j*beat/4,cfg['pluck']*(1 if j==0 else .6))
        t+=beat
    return m
