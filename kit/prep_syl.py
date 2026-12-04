# like prep_cmp.py but places unit boundaries by syllable counts vs detected syllable nuclei, snapped to pauses/dips
import numpy as np, wave, json, sys, os
sys.path.insert(0,'.')
from align import bursts
from syl import syl_text, nuclei
k=sys.argv[1]; vend=float(sys.argv[2]); hook_n=int(sys.argv[3])
lines=json.load(open(f'{k}/lines.json'))
w=wave.open(f'{k}/old.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
x=x[:int(vend*sr)]
bs=[b for b in bursts(f'{k}/old.wav',0.18) if b[1]<=vend+0.05]
nt,db,floor,top=nuclei(f'{k}/old.wav'); nt=nt[(nt>=bs[0][0])&(nt<=bs[-1][1])]
S=np.array([syl_text(l) for l in lines],float); cum=np.cumsum(S)/S.sum()
def align_seg(lines,S,bs,nt):
    n=len(nt); gaps=[(bs[i][1],bs[i+1][0]) for i in range(len(bs)-1)]
    # candidate cut points: every pause, plus the energy dip between each pair of nuclei
    C=[(g0,g1,'g') for g0,g1 in gaps]
    for j in range(n-1):
        if any(g0>=nt[j] and g1<=nt[j+1] for g0,g1 in gaps): continue
        a_,b_=int(nt[j]*100),int(nt[j+1]*100); m=(a_+int(np.argmin(db[a_:b_+1])))/100; C.append((m,m+0.01,'d'))
    C.sort(); M=len(C)
    nb=np.array([np.searchsorted(nt,(c[0]+c[1])/2) for c in C])  # nuclei before each cut
    ratio=n/S.sum(); L=len(lines)
    def bcost(c):
        g0,g1,kd=c
        return -1.2*min(g1-g0,0.7) if kd=='g' else 0.8
    INF=1e18; dp=np.full((L,M),INF); bk=np.zeros((L,M),int)
    for m in range(M):  # first unit ends at cut m
        e=S[0]*ratio; r=S[0]/max(C[m][0]-bs[0][0],0.05); dp[0,m]=(nb[m]-e)**2/max(e,1)+bcost(C[m])+(0.6*(r-9)**2 if r>9 else 0)
    for i in range(1,L-1):
        e=S[i]*ratio
        for m in range(M):
            best=INF;bj=-1
            for p in range(max(0,m-60),m):
                v=dp[i-1,p]
                if v>=INF: continue
                du=max(C[m][0]-C[p][1],0.05); r=S[i]/du; c=v+(nb[m]-nb[p]-e)**2/max(e,1)+(0.6*(r-9)**2 if r>9 else 0)+(0.6*(3.5-r)**2 if r<3.5 else 0)
                if c<best: best=c;bj=p
            if bj>=0: dp[i,m]=best+bcost(C[m]); bk[i,m]=bj
    e=S[-1]*ratio; fin=[dp[L-2,m]+(n-nb[m]-e)**2/max(e,1) for m in range(M)]
    m=int(np.argmin(fin)); cuts_=[m]
    for i in range(L-2,0,-1): m=bk[i,m]; cuts_.append(m)
    cuts_.reverse()
    res=[]; s=bs[0][0]
    for m in cuts_: res.append([s,C[m][0]]); s=C[m][1]
    res.append([s,bs[-1][1]])
    
    return res

# hook = units before hook_n end at the first pause >= 0.55 s after 3 s (Shajal's natural break after the hook line)
hg=[i for i in range(len(bs)-1) if bs[i+1][0]-bs[i][1]>=0.55 and bs[i][1]>3.0]
k0=int(os.environ['HOOKK']) if os.environ.get('HOOKK') else (hg[0]+1 if os.environ.get('HOOKANCHOR','1')=='1' and hg else None)
if k0:
    b1,b2=bs[:k0],bs[k0:]
    n1=nt[nt<=b1[-1][1]]; n2=nt[nt>=b2[0][0]]
    res=align_seg(lines[:hook_n],S[:hook_n],b1,n1)+align_seg(lines[hook_n:],S[hook_n:],b2,n2)
else:
    res=align_seg(lines,S,bs,nt)
for i in range(1,len(res)):
    if res[i][0]<res[i-1][1]: res[i][0]=res[i-1][1]+0.01
hook_end=res[hook_n][0]
LIM=float(os.environ.get('LIM','0.2'))
cuts=[]; out=[]; t_new=0.0; prev_end=None
for (s,e) in bs:
    s0=max(0,s-0.04); e0=min(vend,e+0.06)
    if prev_end is None: gap_new=0.06
    else:
        g=s0-prev_end; gap_new=min(g,0.18 if s<hook_end else LIM)
        if abs(s-hook_end)<0.05: gap_new=0.75
    t_new+=gap_new; cuts.append((s0,e0,t_new)); seg=x[int(s0*sr):int(e0*sr)]
    out.append(np.zeros(int(max(0,gap_new)*sr))); out.append(seg); t_new+=len(seg)/sr; prev_end=e0
y=np.concatenate(out)
def mp(t):
    best=None
    for s0,e0,n0 in cuts:
        if s0<=t<=e0: return n0+(t-s0)
        if t<s0: return n0
    return cuts[-1][2]+(cuts[-1][1]-cuts[-1][0])
newres=[(round(mp(s),3),round(mp(e),3)) for s,e in res]
json.dump(newres,open(f'{k}/times_c.json','w'))
ww=wave.open(f'{k}/voice_c.wav','wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr); ww.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); ww.close()
print(k,'voice',round(len(y)/sr,2),'nuclei',len(nt),'text syl',int(S.sum()),'hook ends burst',k0)
for l,(s,e),sy in zip(lines,newres,S): print(f"{s:6.2f}-{e:6.2f} {sy/(max(e-s,0.05)):4.1f} syl/s {l}")
