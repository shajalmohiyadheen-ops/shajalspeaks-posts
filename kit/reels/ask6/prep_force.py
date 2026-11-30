import numpy as np, wave, json, sys, subprocess
sys.path.insert(0,'.')
from align import bursts, align
k=sys.argv[1]; vend=float(sys.argv[2]); hook_n=int(sys.argv[3])   # hook = first hook_n lines
lines=json.load(open(f'{k}/lines.json'))
w=wave.open(f'{k}/old.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
x=x[:int(vend*sr)]
bs=[b for b in bursts(f'{k}/old.wav',0.18) if b[1]<=vend+0.05]
res,groups,rate=align(lines,bs)
# ASK v10 fix (Shajal 08:32: 'Wonderful' voice comes during the yawn line): force units 13-19 onto these bursts
FORCE={13:(20,20),14:(21,22),15:(23,24),16:(25,26),17:(27,28),18:(29,31),19:(32,32),20:(33,35),21:(36,37),22:(38,40),23:(41,43)}
res=[list(r) for r in res]
for u,(b0,b1) in FORCE.items(): res[u]=[bs[b0][0],bs[b1][1]]

# refine internal splits using energy dips
h=int(sr*0.01); en=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)])
res=[list(r) for r in res]
for i in range(1,len(res)):
    if abs(res[i][0]-res[i-1][1])<1e-6:  # split inside a burst
        t=res[i][0]; a=int((t-0.35)/0.01); b=int((t+0.35)/0.01)
        j=a+int(np.argmin(en[a:b])); tt=j*0.01
        res[i-1][1]=tt; res[i][0]=tt+0.01
# compress gaps between bursts
hook_end=res[hook_n][0]
import os
LIM=float(os.environ.get('LIM','0.45')); BEATS={int(a):float(b) for a,b in (x.split(':') for x in os.environ.get('BEATS','').split(',') if x)}
USTART={round(r[0],2):i for i,r in enumerate(res)}
cuts=[]  # (old_start, old_end, new_start)
out=[]; t_new=0.0; prev_end=None
for (s,e) in bs:
    s0=max(0,s-0.04); e0=min(vend,e+0.06)
    if prev_end is None: gap_new=0.06
    else:
        g=s0-prev_end; lim=0.18 if s<hook_end else BEATS.get(USTART.get(round(s,2),-1),LIM)
        gap_new=min(g,lim)
        if abs(s-hook_end)<0.05: gap_new=0.75
    t_new+=gap_new
    cuts.append((s0,e0,t_new)); seg=x[int(s0*sr):int(e0*sr)]
    out.append(np.zeros(int(gap_new*sr))); out.append(seg); t_new+=len(seg)/sr; prev_end=e0
y=np.concatenate(out)
def mp(t):
    for s0,e0,n0 in cuts:
        if s0-0.5<=t<=e0+0.001: return n0+max(0,t-s0)
    return t
newres=[(round(mp(s),3),round(mp(e),3)) for s,e in res]
json.dump(newres,open(f'{k}/times_c.json','w'))
ww=wave.open(f'{k}/voice_c.wav','wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr); ww.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); ww.close()
print(k,'voice len',round(len(y)/sr,2),'old',vend)
for l,(s,e) in zip(lines,newres): print(f"{s:6.2f}-{e:6.2f} {l}")
