# synthesized sound effects (no outside audio): applause(dur), pour(dur). add(k, sig, t) mixes into <k>/music.wav
import numpy as np, wave
sr=44100
def _bp(sig,fc,bw):
    F=np.fft.rfft(sig); f=np.fft.rfftfreq(len(sig),1/sr); return np.fft.irfft(F*np.exp(-0.5*((f-fc)/bw)**2),len(sig))
def applause(dur,n=45,seed=3):
    rng=np.random.default_rng(seed); N=int(dur*sr); out=np.zeros(N+sr)
    for c in range(n):
        rate=rng.uniform(3.0,4.6); t=rng.uniform(0,0.35); fc=rng.uniform(1100,2600); amp=rng.uniform(0.5,1.0)
        K=int(0.045*sr); kern=_bp(rng.normal(0,1,K)*np.exp(-np.arange(K)/(0.007*sr)),fc,700)
        while t<dur:
            j=int(t*sr); out[j:j+K]+=kern*amp*rng.uniform(0.7,1.0); t+=1/rate*rng.uniform(0.88,1.12)
    out=out[:N]; room=rng.normal(0,1,int(0.22*sr))*np.exp(-np.arange(int(0.22*sr))/(0.06*sr))
    out=out+0.12*np.convolve(out,room)[:N]/np.sqrt(len(room))*8
    tt=np.arange(N)/sr; env=np.clip(tt/0.18,0,1)*np.clip((dur-tt)/0.6,0,1)
    out*=env; return out/np.abs(out).max()
def pour(dur,seed=5):
    rng=np.random.default_rng(seed); N=int(dur*sr); tt=np.arange(N)/sr; x=rng.normal(0,1,N)
    fc=450+1100*(tt/dur)**0.8; y=np.zeros(N); x1=x2=y1=y2=0.0; Q=3.0
    for j in range(N):
        w0=2*np.pi*fc[j]/sr; al=np.sin(w0)/(2*Q); a0=1+al
        y[j]=(al/a0)*x[j]-(al/a0)*x2+(2*np.cos(w0)/a0)*y1-((1-al)/a0)*y2; x2=x1; x1=x[j]; y2=y1; y1=y[j]
    lf=np.convolve(rng.normal(0,1,N),np.ones(1500)/1500,'same'); lf=lf/np.abs(lf).max()
    y=y/np.abs(y).max()*(0.7+0.3*lf)+0.10*_bp(rng.normal(0,1,N),3200,900)/3
    t=0.03
    while t<dur-0.06:                      # bubbles: short rising blips, higher as the cup fills
        L=int(rng.uniform(0.018,0.035)*sr); f0=rng.uniform(500,900)*(1+0.9*t/dur); b=np.arange(L)/sr
        j=int(t*sr); y[j:j+L]+=0.5*np.sin(2*np.pi*(f0*b+0.5*f0*8*b*b))*np.sin(np.pi*b*sr/L)**2; t+=rng.exponential(0.035)
    y*=np.clip(tt/0.06,0,1)*np.clip((dur-tt)/0.28,0,1); return y/np.abs(y).max()
def click(seed=9):
    # mouse click (press + release) followed by a soft two-note 'like' blip
    rng=np.random.default_rng(seed); N=int(0.5*sr); y=np.zeros(N)
    def tick(t,g,fc):
        L=int(0.012*sr); b=np.arange(L)/sr; k=_bp(rng.normal(0,1,L)*np.exp(-b/0.0015),fc,1500)+0.6*np.sin(2*np.pi*180*b)*np.exp(-b/0.004)
        j=int(t*sr); y[j:j+L]+=k/np.abs(k).max()*g
    tick(0.0,1.0,3200); tick(0.075,0.6,4200)
    for t0,f in ((0.16,880),(0.25,1320)):
        L=int(0.16*sr); b=np.arange(L)/sr; j=int(t0*sr); y[j:j+L]+=0.45*np.sin(2*np.pi*f*b)*np.exp(-b/0.05)*np.clip(b/0.004,0,1)
    return y/np.abs(y).max()
def rd(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
def wr(p,y):
    ww=wave.open(p,'wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr); ww.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); ww.close()
def add(k,sig,t,gain):
    m=rd(k+'/music.wav').copy(); j=int(t*sr); L=min(len(sig),len(m)-j); m[j:j+L]+=sig[:L]*gain; wr(k+'/music.wav',m)
