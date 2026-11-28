# Standing rule (Shajal, 28 Nov): emotional track under the emotional lines only, then his rewind sound, then back to normal.
# usage: python3 emo.py reels/<k> <first_emotional_unit> <last_emotional_unit> [wah_unit]
# - inserts a pause after the last emotional unit so the rewind (assets/rewind.wav) gets its own space
# - writes <k>/music.wav (track + rewind [+ cartoon wah-wah under wah_unit]); finish.sh mixes it in
import numpy as np, wave, json, sys, os, shutil
k=sys.argv[1]; s=int(sys.argv[2]); e=int(sys.argv[3]); wah_u=int(sys.argv[4]) if len(sys.argv)>4 else None; sr=44100
def rd(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
def wr(p,y):
    ww=wave.open(p,'wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr); ww.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); ww.close()
if not os.path.exists(k+'/voice_c_orig.wav'):
    shutil.copy(k+'/voice_c.wav',k+'/voice_c_orig.wav'); shutil.copy(k+'/times_c.json',k+'/times_c_orig.json')
T=json.load(open(k+'/times_c_orig.json')); v=rd(k+'/voice_c_orig.wav')
rw=rd('assets/rewind.wav'); RW=1.38; rw=rw[:int(RW*sr)].copy(); tr=np.arange(len(rw))/sr
rw*=np.clip(tr/0.02,0,1)*np.clip((RW-tr)/0.15,0,1); rw=rw/np.abs(rw).max()*0.50
t_cut=T[e][1]+0.05
ins=max(0.0,(t_cut+RW-0.08)-T[e+1][0]); p=T[e][1]+0.06
v=np.concatenate([v[:int(p*sr)],np.zeros(int(ins*sr)),v[int(p*sr):]])
T=[[a,b] if i<=e else [round(a+ins,3),round(b+ins,3)] for i,(a,b) in enumerate(T)]
wr(k+'/voice_c.wav',v); json.dump(T,open(k+'/times_c.json','w'))
n=int((T[-1][1]+0.6)*sr); out=np.zeros(n)
def put(sig,t):
    j=int(t*sr); L=min(len(sig),n-j); out[j:j+L]+=sig[:L]
x=rd('assets/emotional_track.wav'); SRC0=4.45
t_in=T[s-1][1]+0.10; t_full=T[s][0]+0.25
seg=x[int(SRC0*sr):int((SRC0+t_cut-t_in)*sr)].copy()*10**(-11/20); tt=np.arange(len(seg))/sr+t_in
seg*=np.clip((tt-t_in)/(t_full-t_in),0,1)**1.5*np.clip((t_cut-tt)/0.05,0,1); put(seg,t_in); put(rw,t_cut)
if wah_u is not None:
    t0=T[wah_u][0]+0.05; total=T[wah_u][1]-T[wah_u][0]-0.1; pitches=[196,233,208,247,220,185,165]; d=total/len(pitches); parts=[]
    for f0 in pitches:
        L=int(d*sr); t=np.arange(L)/sr
        f=f0*(1+0.03*np.sin(2*np.pi*6*t))*(1-0.06*t/d); ph=2*np.pi*np.cumsum(f)/sr
        saw=sum(np.sin(h*ph)/h for h in range(1,26)); fc=450+1100*np.sin(np.pi*t/d)**1.3
        y=np.zeros(L); x1=x2=y1=y2=0.0; Q=5.0
        for j in range(L):
            w0=2*np.pi*fc[j]/sr; al=np.sin(w0)/(2*Q); a0=1+al
            y[j]=(al/a0)*saw[j]-(al/a0)*x2+(2*np.cos(w0)/a0)*y1-((1-al)/a0)*y2; x2=x1; x1=saw[j]; y2=y1; y1=y[j]
        parts.append(y*np.sin(np.pi*np.clip(t/(d*0.92),0,1))**0.7)
    wah=np.concatenate(parts); put(wah/np.abs(wah).max()*0.20,t0)
wr(k+'/music.wav',out)
print(k,'track',round(t_in,2),'->',round(t_cut,2),'| rewind to',round(t_cut+RW,2),'| pause added',round(ins,2),'| next line',T[e+1][0],'| body end',round(T[-1][1]+0.6,2))
