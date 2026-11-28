# builds reels/cmp/music.wav = sad music under the sad lines + tape-rewind at the switch back + cartoon wah-wah under Anoop's complaint
import numpy as np, wave, json
k='reels/cmp'; T=json.load(open(k+'/times_c.json')); sr=44100
def rd(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
def wr(p,y):
    ww=wave.open(p,'wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr); ww.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); ww.close()
x=rd(k+'/sad_src.wav'); n=int((T[-1][1]+0.6)*sr); out=np.zeros(n)
def put(sig,t):
    j=int(t*sr); L=min(len(sig),n-j); out[j:j+L]+=sig[:L]
# 1) sad music: in after 'crystal clear', hard stop right after 'reply ചെയ്തില്ല'
t_in=T[16][1]+0.10; t_full=T[17][0]+0.25; t_cut=T[20][1]+0.05
SRC0=4.45
seg=x[int(SRC0*sr):int((SRC0+t_cut-t_in)*sr)].copy()*10**(-11/20)
tt=np.arange(len(seg))/sr+t_in
seg*=np.clip((tt-t_in)/(t_full-t_in),0,1)**1.5*np.clip((t_cut-tt)/0.05,0,1)
put(seg,t_in)
# 2) rewind: the music that just played, reversed and sped up (real tape-rewind squeal), with flutter
RW=0.55; src=x[int((SRC0+t_cut-t_in-4.4)*sr):int((SRC0+t_cut-t_in)*sr)][::-1]
idx=np.linspace(0,len(src)-1,int(RW*sr)); rw=np.interp(idx,np.arange(len(src)),src)
rw=np.diff(rw,prepend=0)*3            # brighten
tr=np.arange(len(rw))/sr
rw*=(0.75+0.25*np.sin(2*np.pi*28*tr))*np.clip(tr/0.03,0,1)*np.clip((RW-tr)/0.10,0,1)
rw=rw/np.abs(rw).max()*0.38
put(rw,t_cut)
# 3) cartoon wah-wah under Anoop's complaint line
t0=T[5][0]+0.05; total=T[5][1]-T[5][0]-0.1; pitches=[196,233,208,247,220,185,165]; d=total/len(pitches); parts=[]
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
wr(k+'/music.wav',out); wr('/home/claude/out/rewind-sample.wav',rw/0.38*0.7)
print('music',round(t_in,2),'->',round(t_cut,2),'| rewind',round(t_cut,2),'->',round(t_cut+RW,2),'| next line starts',T[21][0])
