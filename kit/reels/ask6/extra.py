# ASK v6 sound effects on top of mix_ho's sfx.wav (whoosh per step, counter ticks, slam thud, pop per sticker).
# Shajal's crack sound (assets: crack.wav, from his upload 30 Nov) on every back-pain step/mention.
import os, sys, numpy as np, wave
k = 'reels/ask6'; os.environ['CFG'] = k + '/cfg.py'; sys.argv = ['x']
import importlib.util
spec = importlib.util.spec_from_file_location('b', 'build_ho.py'); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
sr = 44100
def rd(p):
    w = wave.open(p); y = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; return y.astype(float)
m = rd(k + '/sfx.wav'); n = len(m)
rng = np.random.default_rng(11)
def put(sig, t, g=1.0):
    j = int(t * sr)
    if j < 0: sig = sig[-j:]; j = 0
    L = min(len(sig), n - j)
    if L > 0: m[j:j + L] += sig[:L] * g
def lp(x, fc):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr); return np.fft.irfft(F / (1 + (f / fc) ** 4), len(x))
def env_t(L): return np.arange(L) / sr
crack = rd(k + '/crack.wav'); crack = crack / np.abs(crack).max()
# first strong crack inside the file (it has several knuckle cracks): take 0.45 s around the loudest peak
pk = int(np.argmax(np.abs(crack))); c1 = crack[max(0, pk - int(0.03 * sr)): pk + int(0.42 * sr)].copy()
c1 *= np.clip(env_t(len(c1)) / 0.004, 0, 1)
def puff(g=0.10):
    L = int(0.35 * sr); t = env_t(L); x = lp(rng.normal(0, 1, L), 900.0); x /= np.abs(x).max()
    return x * np.sin(np.pi * t / 0.35) ** 2 * g
def thump(g=0.7):
    L = int(0.32 * sr); t = env_t(L); f = 45 + 75 * np.exp(-t / 0.035); return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t / 0.09) * g
def creak(dur=0.9, g=0.25):
    L = int(dur * sr); t = env_t(L); f = 95 + 25 * np.sin(2 * np.pi * 2.3 * t)
    ph = 2 * np.pi * np.cumsum(f) / sr; y = np.sign(np.sin(ph)) * (0.5 + 0.5 * np.sin(2 * np.pi * 17 * t)); y = lp(y, 1400.0)
    return y / np.abs(y).max() * np.sin(np.pi * t / dur) * g
def bell(f, dur=1.1, g=0.4):
    L = int(dur * sr); t = env_t(L)
    y = (np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * 2 * f * t) + 0.25 * np.sin(2 * np.pi * 3.01 * f * t)) * np.exp(-t / 0.28) * np.clip(t / 0.002, 0, 1)
    return y / np.abs(y).max() * g
def horn(dur=0.7, g=0.35):         # party blower: buzzy, pitch rising
    L = int(dur * sr); t = env_t(L); f = 330 + 220 * (t / dur) ** 0.5; ph = 2 * np.pi * np.cumsum(f) / sr
    y = sum(np.sin(h * ph) / h for h in range(1, 12)) * (1 + 0.3 * np.sin(2 * np.pi * 28 * t))
    return y / np.abs(y).max() * np.clip(t / 0.03, 0, 1) * np.clip((dur - t) / 0.08, 0, 1) * g
def squeak(dur=0.35, g=0.22, f0=900):
    L = int(dur * sr); t = env_t(L); f = f0 * (1 + 0.6 * t / dur) * (1 + 0.05 * np.sin(2 * np.pi * 22 * t))
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.sin(np.pi * t / dur) * g
def tick(g=0.25):
    L = int(0.02 * sr); t = env_t(L); return np.sin(2 * np.pi * 2600 * t) * np.exp(-t / 0.003) * g
def scratch(g=0.5):
    L = int(0.45 * sr); t = env_t(L); x = rng.normal(0, 1, L); fc = 600 + 2500 * np.abs(np.sin(2 * np.pi * 3.2 * t))
    y = np.zeros(L)
    for i in range(0, L, 512):          # crude moving band-pass for the "zzzip" sweep
        seg = x[i:i + 512]; y[i:i + 512] = lp(seg, fc[i]) - lp(seg, fc[i] * 0.45)
    return y / np.abs(y).max() * np.sin(np.pi * t / 0.45) ** 0.5 * g
def wah(dur=1.4, g=0.22):            # sad trombone: four falling notes
    out = []
    for f0, d in ((233, 0.28), (220, 0.28), (208, 0.28), (196, dur - 0.84)):
        L = int(d * sr); t = env_t(L); f = f0 * (1 + 0.025 * np.sin(2 * np.pi * 6 * t)) * (1 - (0.06 * t / d if d > 0.3 else 0))
        ph = 2 * np.pi * np.cumsum(f) / sr; y = sum(np.sin(h * ph) / h for h in range(1, 14)); y = lp(y, 900 + 500 * np.sin(np.pi * t / d).mean())
        out.append(y / np.abs(y).max() * np.sin(np.pi * np.clip(t / (d * 0.95), 0, 1)) ** 0.6)
    return np.concatenate(out) * g
def badum(g=0.6):                     # ba-dum-tss
    def tom(f, d=0.18):
        L = int(d * sr); t = env_t(L); ff = f * (1 + 0.5 * np.exp(-t / 0.02)); return np.sin(2 * np.pi * np.cumsum(ff) / sr) * np.exp(-t / 0.07)
    L = int(1.2 * sr); y = np.zeros(L)
    a = tom(190); y[:len(a)] += a
    c = tom(140); j = int(0.17 * sr); y[j:j + len(c)] += c
    cy = rng.normal(0, 1, int(0.7 * sr)); cy = cy - lp(cy, 5000.0); tt = env_t(len(cy)); cy *= np.exp(-tt / 0.22)
    j = int(0.36 * sr); y[j:j + len(cy)] += cy / np.abs(cy).max() * 0.8
    return y / np.abs(y).max() * g
def chime(g=0.3):
    out = np.zeros(int(1.2 * sr))
    for i, f in enumerate((784, 988, 1175, 1568)):
        s = bell(f, 0.9, 1.0); j = int(i * 0.07 * sr); out[j:j + len(s)] += s
    return out / np.abs(out).max() * g

c = b  # cfg globals live in the build module
# smoke: soft puff on every other puff, a big burst at the cough
for i, (t0, ci, sway, s0, kind) in enumerate(c.PUFFS):
    if kind == 0 and i % 2 == 0: put(puff(0.07), t0)
put(puff(0.28), c.COUGH)
# table: wood creak while lifting, thump when it goes up
put(creak(0.9, 0.22), c.L_A + 0.05); put(thump(0.8), c.T[10][0] + 0.55)
# walk to the car: Shajal's crack on every step
for s in c.STEPS_W: put(c1, s, 1.6)
# back-pain mentions later
put(c1, c.ZAPS[2], 1.4)      # crack on "നടുവിനും" (Shajal 08:16: keep the sound there, no icon)
# birthday: party blower + balloon squeaks
# (no party blower: Shajal 08:24 'background tone, remove it')
for i in range(5): put(squeak(0.32, 0.16, 800 + 90 * i), c.B_A + i * 0.12)
# brother's book: fast clock ticks
t = c.K_A
while t < c.K_B: put(tick(0.22), t); t += 0.11
# "Just courtesy visit, sir." record scratch
put(scratch(0.42), c.T[19][0] + 0.42)
# competitor "OK." ding
put(bell(1320, 1.0, 0.38), c._at(21, 0.82))
# competitor arrives: boot steps from the Baasha theme (Shajal's file, 30 Nov) under "അടുത്ത ആഴ്ച competitor വന്നു"
boots = rd(k + '/boots.wav'); boots = boots / np.abs(boots).max(); put(boots, c.T[20][0] - 0.35, 0.55)
# aftermath: sad trombone under "Order അവർക്ക്..."
# (no sad trombone / wah-wah: Shajal 30 Nov 08:13 'lousy sound, dont ever use it')
# punchline: ba-dum-tss right after Basheer sir's line
# (no ba-dum-tss: Shajal 30 Nov 08:14 'fun filled track, avoid it')
# Ismail: bright chime on the trophy
# (no trophy chime: Shajal 30 Nov 08:15)
m = np.clip(m, -1, 1)
ww = wave.open(k + '/sfx.wav', 'wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr); ww.writeframes((m * 32767).astype(np.int16).tobytes()); ww.close()
print('sfx ok', len(c.STEPS_W), 'cracks on the walk')
