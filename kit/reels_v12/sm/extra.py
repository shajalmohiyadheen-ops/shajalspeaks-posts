# SMALL extras: sfx.wav = music.wav (emotional track + rewind + wah from emo.py) + icon pops + iPhone ringtone under "Admin Nikhil മൂന്ന് തവണ വിളിച്ചു".
# The Reel's own whoosh/tick/thud are already inside voice_c.wav (taken from the finished Reel), so mix_ho.py is NOT run for this one.
import numpy as np, wave, json
sr=44100; k='reels/sm'
def rd(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
m=rd(k+'/music.wav').copy(); T=json.load(open(k+'/times_c.json'))
ns={'K':k}; exec(open(k+'/cfg.py').read().split("exec(open('reels/fu_v2/hook_fu.py')")[0],ns)
for stk in ns['STICKERS']:
    if len(stk)>6 or 'iphone' in stk[0] or 'dontcare' in stk[0] or 'bf_' in stk[0] or any(g in stk[0] for g in ns.get('GROW',())): continue
    if 'chat' in stk[0]:      # message-received tone: two quick rising bell notes (made from scratch)
        L=int(0.32*sr); t=np.arange(L)/sr; p=np.zeros(L)
        for t0,f in ((0.0,1175.0),(0.085,1568.0)):
            tt=np.clip(t-t0,0,None); p+=(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt))*np.exp(-tt/0.07)*(t>=t0)*np.clip(tt/0.003,0,1)
        p=p/np.abs(p).max()*0.30
    else:
        L=int(0.07*sr); t=np.arange(L)/sr; p=np.sin(2*np.pi*(520+2600*t)*t)*np.exp(-t/0.02)*0.30
    j=int(stk[1]*sr); m[j:j+L]+=p
# butterfly stages: a soft rising "ripple" chime per stage (egg, caterpillar, pupa), then a shimmering run on the butterfly
def chime(f,dur=0.55,g=0.22):
    L=int(dur*sr); t=np.arange(L)/sr
    y=(np.sin(2*np.pi*f*t)+0.4*np.sin(2*np.pi*2.01*f*t)+0.2*np.sin(2*np.pi*3.0*f*t))*np.exp(-t/0.18)*np.clip(t/0.004,0,1)
    y*=1+0.25*np.sin(2*np.pi*9*t)            # gentle ripple
    return y/np.abs(y).max()*g
G=ns.get('GROW',('bf_',)); bf=[s for s in ns['STICKERS'] if any(g in s[0] for g in G) and 'arrow' not in s[0]]
for s,f in zip(bf[:-1],(523.25,659.25,783.99)):
    c=chime(f); j=int(s[1]*sr); m[j:j+len(c)]+=c
if bf:
    t0=bf[-1][1]
    for i,f in enumerate((1046.5,1318.5,1568.0,2093.0)):
        c=chime(f,0.7,0.20); j=int((t0+0.07*i)*sr); m[j:j+len(c)]+=c
r=rd(k+'/ring.wav'); t0=T[5][0]+0.05; t1=T[6][0]-0.10
seg=r[int(0.58*sr):int((0.58+t1-t0)*sr)].copy()*10**(-10/20); tt=np.arange(len(seg))/sr
seg*=np.clip(tt/0.03,0,1)*np.clip(((t1-t0)-tt)/0.15,0,1); j=int(t0*sr); m[j:j+len(seg)]+=seg
ww=wave.open(k+'/sfx.wav','wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr); ww.writeframes((np.clip(m,-1,1)*32767).astype(np.int16).tobytes()); ww.close()
print('ringtone',round(t0,2),'->',round(t1,2))
