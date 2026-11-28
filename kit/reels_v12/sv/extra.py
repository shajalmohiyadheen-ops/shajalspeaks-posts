# SERVICE extras, SMALL treatment: sfx.wav = music.wav (emotional track + rewind + wah from emo.py) + pop per sticker
# + phone ringing under the hook ("customer 20 തവണ വിളിച്ചു. Anoop എടുത്തില്ല.") + a ring tone for each of Ismail's three calls
# + truck horn (sound only) on "AMC മറ്റൊരു company-ക്ക്".
import numpy as np, wave, json
sr=44100; k='reels/sv'
def rd(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
m=rd(k+'/music.wav').copy(); T=json.load(open(k+'/times_c.json'))
ns={'K':k}; exec(open(k+'/cfg.py').read().split("exec(open('reels/fu_v2/hook_fu.py')")[0],ns)
def put(sig,t0):
    j=int(t0*sr); L=min(len(sig),len(m)-j); m[j:j+L]+=sig[:L]
def brr(g=0.26):                      # short double "ring-ring" (made from scratch) for Ismail's calls
    L=int(0.5*sr); t=np.arange(L)/sr
    y=(np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t))*(0.6+0.4*np.sin(2*np.pi*22*t))
    env=((t<0.18)|((t>0.26)&(t<0.44))).astype(float); env=np.convolve(env,np.ones(200)/200,'same')
    return y/np.abs(y).max()*env*g
STAMPS=[]
seal=rd('assets/seal.wav'); seal=seal/np.abs(seal).max()*0.95       # Shajal's stamp sound, loud
for stk in ns['STICKERS']:
    if len(stk)>6 and stk[6]=='blink': continue
    if 'stamp_' in stk[0]: STAMPS.append(stk[1]); continue
    L=int(0.07*sr); t=np.arange(L)/sr; p=np.sin(2*np.pi*(520+2600*t)*t)*np.exp(-t/0.02)*0.30
    put(p,stk[1])
    if 'iphone_ismail' in stk[0]: put(brr(),stk[1]+0.06)
rng=np.random.default_rng(4)
def lp(x,fc):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/sr); return np.fft.irfft(F/(1+(f/fc)**4),len(x))
def thump(g=0.45):
    L=int(0.32*sr); t=np.arange(L)/sr; f=45+75*np.exp(-t/0.035); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t/0.09)*g
def click(g=0.30):
    L=int(0.012*sr); t=np.arange(L)/sr; n=rng.normal(0,1,L)*np.exp(-t/0.002); return n/np.abs(n).max()*g
def bell(f,dur=1.1,g=0.42):
    L=int(dur*sr); t=np.arange(L)/sr
    y=(np.sin(2*np.pi*f*t)+0.45*np.sin(2*np.pi*2*f*t)+0.25*np.sin(2*np.pi*3.01*f*t)+0.12*np.sin(2*np.pi*4.2*f*t))*np.exp(-t/0.26)*np.clip(t/0.002,0,1)
    return y/np.abs(y).max()*g
def buzz(f,dur=0.5,g=0.42):
    L=int(dur*sr); t=np.arange(L)/sr; ff=f*(1-0.18*t/dur); ph=2*np.pi*np.cumsum(ff)/sr
    y=sum(np.sin(h*ph)/h for h in range(1,9))*np.exp(-t/0.17); return y/np.abs(y).max()*g
def horn(t_app,t_tail=0.45,g=0.62):
    # truck air horn: two brassy notes, swelling as it approaches, pitch dropping as it passes (doppler), with engine rumble
    L=int((t_app+t_tail)*sr); t=np.arange(L)/sr
    dop=np.where(t<t_app,1.045,1.045-0.13*np.clip((t-t_app)/0.22,0,1))
    y=np.zeros(L)
    for f0 in (277.2,349.2):
        ph=2*np.pi*np.cumsum(f0*dop*(1+0.004*np.sin(2*np.pi*5.5*t)))/sr
        y+=sum(np.sin(h*ph)/h**0.8 for h in range(1,15))
    y=lp(y,3200.0)
    amp=np.where(t<t_app,0.04*(1/0.04)**((t/t_app)**1.6),np.exp(-(t-t_app)/0.16))
    rum=lp(rng.normal(0,1,L),110.0); rum=rum/np.abs(rum).max()
    ws=lp(rng.normal(0,1,L),1800.0); ws=ws/np.abs(ws).max()*np.exp(-((t-t_app)/0.12)**2)
    out=(y/np.abs(y).max())*amp+0.55*rum*amp+0.35*ws
    out*=np.clip(t/0.03,0,1); return out/np.abs(out).max()*g
t0=ns['_HIT']-0.90; put(horn(0.90),t0)
def slam():        # Shajal's seal sound at full level, backed by a heavy desk thud so it carries on a phone speaker
    L=int(0.5*sr); t=np.arange(L)/sr; y=np.zeros(L)
    y[:len(seal)]+=seal/np.abs(seal).max()*1.0
    f=55+90*np.exp(-t/0.03); y+=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t/0.12)*0.9
    n=lp(rng.normal(0,1,L),2500.0); y+=n/np.abs(n).max()*np.exp(-t/0.03)*0.6
    return np.clip(y,-1,1)
for ts in STAMPS:
    j0=int((ts-0.02)*sr); j1=int((ts+0.45)*sr); m[j0:j1]*=0.25        # clear the bed (horn tail, music) under the seal
    put(slam(),ts)
r=rd('reels/sm/ring.wav'); t0=T[1][0]+0.10; t1=T[2][1]+0.15       # Shajal's iPhone ringtone, same level as in SMALL
seg=r[int(0.58*sr):int((0.58+t1-t0)*sr)].copy()*10**(-10/20); tt=np.arange(len(seg))/sr
seg*=np.clip(tt/0.03,0,1)*np.clip(((t1-t0)-tt)/0.15,0,1); put(seg,t0)
ww=wave.open(k+'/sfx.wav','wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr); ww.writeframes((np.clip(m,-1,1)*32767).astype(np.int16).tobytes()); ww.close()
print('sfx placed')
