# PAYMENT Reel audio pass (28 Nov): overlays on the finished reel; video freezes are done in ffmpeg at A and B
import numpy as np, wave
sr=44100
def rd(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
K='/home/claude/shajalspeaks-posts/kit/'
a=rd('reel_a.wav'); song=rd('song.wav'); rw=rd(K+'assets/rewind.wav'); emo=rd(K+'assets/emotional_track.wav'); bg=rd('bg30.wav')
A,IA=14.90,1.25; B,IB=26.86,1.30; C,IC=31.45,4.17; DL=2.70
dlg=rd('dlg.wav')
a=np.concatenate([a[:int(A*sr)],np.zeros(int(IA*sr)),a[int(A*sr):int(B*sr)],np.zeros(int(IB*sr)),a[int(B*sr):int(C*sr)],np.zeros(int(IC*sr)),a[int(C*sr):]])
def put(sig,t):
    j=int(t*sr); L=min(len(sig),len(a)-j); a[j:j+L]+=sig[:L]
def clip(src,off,dur,db,fin,fout=0.05):
    s=src[int(off*sr):int((off+dur)*sr)].copy()*10**(db/20); t=np.arange(len(s))/sr
    return s*np.clip(t/fin,0,1)*np.clip((len(s)/sr-t)/fout,0,1)
RW=1.32; r=rw[:int(RW*sr)].copy(); tr=np.arange(len(r))/sr; r*=np.clip(tr/0.02,0,1)*np.clip((RW-tr)/0.15,0,1); r=r/np.abs(r).max()*0.5
# background clip: played from 1.25 s into the clip (the spot Shajal marked on the player) to its end, on the "Payment terms 30 ദിവസം" line
put(clip(bg,1.25,len(bg)/sr-1.25,-9,0.03,0.12),6.70)
put(clip(song,0.2,14.88-12.05,-9,0.25),12.05); put(r,14.88)      # birthday song, then rewind
E0,C2=19.62+IA,26.84+IA
put(clip(emo,4.45,C2-E0,-11,0.8),E0); put(r,C2)                  # emotional track under salary + Rajesh lines, then rewind
# film dialogue clip (start -> 2.70 s, the spot Shajal marked) after 'ചോദിക്കാതിരിക്കുന്നത് company-യെ തകർക്കും', then rewind
D0=C+IA+IB+0.03; put(clip(dlg,0,DL,0,0.02,0.08),D0); put(r,D0+DL+0.03)
print('dialogue',round(D0,2),'->',round(D0+DL,2),'rewind ->',round(D0+DL+0.03+RW,2),'resume',round(C+IA+IB+IC,2))
ww=wave.open('pay_a.wav','wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr); ww.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes()); ww.close()
print('len',round(len(a)/sr,2))
