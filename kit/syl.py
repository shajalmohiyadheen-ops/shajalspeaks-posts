import numpy as np, re, wave
from scipy.signal import butter, sosfiltfilt, find_peaks
CONS=set(chr(c) for c in range(0x0D15,0x0D3B)); VIR='്'
IND=set(chr(c) for c in range(0x0D05,0x0D15))
def syl_text(s):
    n=0
    for i,ch in enumerate(s):
        if ch in IND: n+=1
        elif ch in CONS and not (i+1<len(s) and s[i+1]==VIR): n+=1
    for w in re.findall(r'[A-Za-z]+',s):
        w=w.lower(); g=len(re.findall(r'[aeiouy]+',w))
        if w.endswith('e') and g>1 and not w.endswith(('le','ee')): g-=1
        n+=max(1,g)
    n+=len(re.findall(r'\d',s))*2
    return max(1,n)
def nuclei(path):
    w=wave.open(path); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
    y=sosfiltfilt(butter(4,[300,2500],'band',fs=sr,output='sos'),x)
    h=int(sr*0.01); e=np.array([np.sqrt(np.mean(y[i:i+h]**2)) for i in range(0,len(y)-h,h)])
    e=np.convolve(e,np.hanning(7)/np.hanning(7).sum(),'same'); db=20*np.log10(e+1e-6)
    floor=np.percentile(db,20); top=np.percentile(db,97)
    pk,_=find_peaks(db,distance=9,prominence=2.5,height=floor+0.35*(top-floor))
    return pk*0.01, db, floor, top
