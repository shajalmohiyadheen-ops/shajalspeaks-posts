# ASK v6 (30 Nov 2026) — dark-humour story: one cigarette, 100 kg table + back pain, birthday, brother's book, courtesy visit.
import json as _j, math as _m
T = _j.load(open(K + '/times_c.json'))
LABEL_RGB = (255, 255, 255)
NSTEPS = 12
BODY_END = T[-1][1] + 0.6
SLAM = T[4][0] + 0.02
TICKS = (T[0][0] + 0.05, T[0][1] + 0.1)
_ST = K + '/st/'
MONTF = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'

def _at(i, frac): return T[i][0] + (T[i][1] - T[i][0]) * frac

LINES = [
 (T[5], 1, [('big', [('W', 'ജിദ്ദയിലെ ഒരു restaurant chain.')]), ('big', [('Y', '96,000 റിയാൽ.')])]),
 (T[6], 2, [('small', [('W', 'ഒന്നാം meeting.')]), ('big', [('W', 'Owner ഒരു '), ('Y', 'സിഗരറ്റ്'), ('W', ' നീട്ടി.')])]),
 (T[7], 2, [('small', [('W', 'Anoop ജീവിതത്തിൽ വലിച്ചിട്ടില്ല.')]), ('big', [('Y', 'പക്ഷേ impress ചെയ്യണമല്ലോ.')])]),
 (T[8], 2, [('big', [('R', 'ചുമ അടക്കിപ്പിടിച്ചു.')]), ('small', [('W', 'കണ്ണിൽ വെള്ളം. മുഖത്ത് ചിരി.')])]),
 (T[9], 3, [('small', [('W', 'രണ്ടാം meeting. Office table മാറ്റണം.')]), ('big', [('W', 'ഏകദേശം '), ('Y', 'നൂറ് കിലോ.')])]),
 (T[10], 3, [('big', [('W', 'Anoop പൊക്കി. '), ('Y', 'Suit ഇട്ട്.')])]),
 (T[11], 3, [('small', [('W', 'Meeting കഴിഞ്ഞ് car വരെ നടന്നത് ഇങ്ങനെ:')])]),
 (T[12], 3, [('big', [('R', 'ഒരാഴ്ച back pain.')])]),
 (T[13], 4, [('small', [('W', 'മൂന്നാം meeting.')]), ('big', [('W', 'മകന്റെ '), ('Y', 'birthday party.')])]),
 (T[14], 4, [('small', [('W', 'Cake-ഉം കൊണ്ട് എത്തി. '), ('R', 'Back pain-ഉം കൊണ്ട്.')]), ('big', [('Y', 'Balloon-ഉം ഊതി.')])]),
 (T[15], 5, [('small', [('W', 'നാലാം meeting.')]), ('big', [('W', 'Brother എഴുതിയ '), ('Y', 'book.')])]),
 (T[16], 5, [('small', [('W', 'ഒരു മണിക്കൂർ വായിച്ചു കേൾപ്പിച്ചു.')]), ('big', [('W', 'Anoop '), ('R', 'കോട്ടുവാ'), ('W', ' അടക്കിപ്പിടിച്ചു.')])]),
 (T[17], 5, [('big', [('G', '"Wonderful, sir."')])]),
 (T[18], 6, [('small', [('W', 'ആറാം meeting. Owner:')]), ('big', [('W', '"Anoop, നീ ഇപ്പോൾ '), ('G', 'family'), ('W', ' പോലെ. പക്ഷേ '), ('Y', 'എന്തിനാ വരുന്നത്?"')])]),
 (T[19], 6, [('big', [('W', 'Anoop: '), ('Y', '"Just courtesy visit, sir."')])]),
 (T[20], 7, [('small', [('W', 'അടുത്ത ആഴ്ച competitor വന്നു.')]), ('big', [('Y', 'ഇരുപത് മിനിറ്റ്.')])]),
 (T[21], 7, [('big', [('W', '"Sir, '), ('G', 'ഈ മാസം start ചെയ്യാമോ?"')]), ('big', [('W', 'Owner: '), ('G', '"OK."')])]),
 (T[22], 8, [('small', [('W', 'ഇപ്പോൾ brother-ന്റെ രണ്ടാമത്തെ book കേൾക്കുന്നത്:')]), ('big', [('R', 'competitor-ന്റെ salesman.')])]),
 (T[23], 8, [('big', [('W', 'Order അവർക്ക്. Anoop-ന്: '), ('R', 'back pain.')])]),
 (T[24], 9, [('small', [('W', 'Basheer sir: "ആറ് തവണ പോയിട്ട് എന്തേ ചോദിച്ചില്ല?"')])]),
 (T[25], 9, [('big', [('W', 'Anoop: '), ('R', '"No കേൾക്കാൻ പേടിയായിരുന്നു, sir."')])]),
 (T[26], 9, [('small', [('W', 'Basheer sir:')]), ('big', [('Y', '"No കേട്ടിരുന്നെങ്കിൽ, നടുവേദന എങ്കിലും ഇല്ലായിരുന്നു."')])]),
 (T[27], 10, [('small', [('W', 'Ismail-ന്റെ ഓരോ meeting-ഉം ഒരു ചോദ്യത്തിൽ തീരും:')])]),
 (T[28], 10, [('big', [('G', '"Sir, ഈ മാസം start ചെയ്യാമോ? ഇല്ലെങ്കിൽ എന്താണ് തടസ്സം?"')])]),
 (T[29], 10, [('big', [('W', 'Ismail-ന് ഇതുവരെ '), ('G', 'back pain ഇല്ല.')])]),
 (T[30], 11, [('big', [('R', '"No" '), ('W', 'ഒരു മിനിറ്റ് വേദനിപ്പിക്കും.')]), ('big', [('W', 'ചോദിക്കാതിരുന്നാൽ, '), ('R', 'മാസങ്ങളോളം.')]), ('big', [('Y', 'നടുവിനും.')])]),
 (T[31], 12, [('small', [('W', 'Order ചോദിക്കാനുള്ള 5 closing lines വേണോ?')])]),
 (T[32], 12, [('big', [('Y', 'ASK '), ('W', 'എന്ന് comment ചെയ്യൂ.')]), ('big', [('G', 'ഞാൻ DM ചെയ്യാം.')])]),
]

# ---------------- generated art ----------------
def _mf(size, w=800):
    f = ImageFont.truetype(MONTF, size); f.set_variation_by_axes([w]); return f

def _tag(text, bg=(255, 196, 0), fg=(20, 20, 20), size=48, pad=26, r=18):
    f = _mf(size, 900); tw = int(f.getlength(text)); h = int(size * 1.5)
    im = Image.new('RGBA', (tw + 2 * pad + 8, h + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 6, tw + 2 * pad + 4, h + 6), radius=r, fill=(0, 0, 0, 110))
    d.rounded_rectangle((0, 0, tw + 2 * pad, h), radius=r, fill=bg + (255,))
    d.text((pad + tw / 2, h / 2), text, font=f, fill=fg + (255,), anchor='mm')
    return im

def _comic(text, size=80, fill=(255, 214, 0), rot=-8):
    f = _mf(size, 900); tw = int(f.getlength(text)) + 40
    im = Image.new('RGBA', (tw + 20, int(size * 1.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((im.width / 2, im.height / 2), text, font=f, fill=fill + (255,), stroke_width=9, stroke_fill=(20, 20, 20, 255), anchor='mm')
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)

def _desk():
    im = Image.new('RGBA', (420, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((40, 70, 64, 250), fill=(92, 56, 28, 255)); d.rectangle((356, 70, 380, 250), fill=(92, 56, 28, 255))
    d.rectangle((250, 70, 350, 200), fill=(120, 74, 38, 255), outline=(70, 42, 20, 255), width=4)
    d.rounded_rectangle((285, 120, 315, 132), radius=5, fill=(230, 190, 90, 255))
    d.rounded_rectangle((10, 40, 410, 86), radius=10, fill=(160, 100, 52, 255), outline=(90, 55, 25, 255), width=5)
    d.rectangle((22, 48, 398, 56), fill=(196, 132, 74, 255))
    return im

def _badge(text, size=46):
    return _tag(text, bg=(227, 38, 46), fg=(255, 255, 255), size=size)

import os as _os
for _n, _im in [('desk', _desk()), ('kg', _tag('100 KG', size=54)), ('backpain', _badge('BACK PAIN: 7 DAYS')),
                ('hour', _tag('1 HOUR', size=50)), ('min20', _tag('20 MIN', size=56, bg=(43, 196, 106), fg=(255, 255, 255))),
                ('book2', _tag('BOOK 2', size=50)), ('khu', _comic('KHU! KHU!', 84)), ('crack', _comic('CRACK!', 92, (255, 90, 60), 7)),
                ('scratch', _comic('?!', 120, (255, 214, 0), 0)), ('ok', _comic('OK!', 100, (60, 220, 120), -6)),
                ('ouch', _comic('AYYO!', 84, (255, 90, 60), -6))]:
    _im.save(_ST + _n + '.png')

def _xed(name):           # emoji with a red cross over it
    im = Image.open(_ST + name + '.png').convert('RGBA'); im = im.resize((160, int(im.height * 160 / im.width)))
    c = Image.new('RGBA', (190, 190), (0, 0, 0, 0)); c.alpha_composite(im, ((190 - im.width) // 2, (190 - im.height) // 2))
    d = ImageDraw.Draw(c); d.line((22, 22, 168, 168), fill=(227, 38, 46, 255), width=18); d.line((168, 22, 22, 168), fill=(227, 38, 46, 255), width=18)
    c.save(_ST + name + '_x.png')
_xed('cig'); _xed('cake')

_CY = 1150
def _end(i, pad=0.42): return T[i][0] - pad
# (path, t_in, t_out, cx, cy, width[, mode])
STICKERS = [
 # setup
 (_ST + 'restaurant.png', _at(5, 0.15), _end(6), 420, _CY, 200),
 # meeting 1: cigarette (colourful smoke is an overlay)
 # meeting 2: table
 (_ST + 'desk.png', _at(9, 0.40), T[10][0] + 0.02, 540, 1130, 380),
 (_ST + 'kg.png', _at(9, 0.70), T[10][0] + 0.02, 800, 1010, 299, 'punch'),
 (_ST + 'backpain.png', T[12][0] - 0.05, _end(13), 540, 1180, 560, 'blink'),
 # meeting 3: birthday
 (_ST + 'party.png', _at(13, 0.45), _end(14) + 0.4, 820, 1000, 221, 'punch'),
 (_ST + 'cake.png', _at(14, 0.08), _end(15), 300, 1160, 260, 'punch'),
 # meeting 4: book
 (_ST + 'book.png', _at(15, 0.55), _end(16), 540, _CY, 220, 'punch'),
 (_ST + 'hour.png', _at(16, 0.05), _at(16, 0.62), 790, 1020, 286, 'punch'),
 # meeting 6
 (_ST + 'hug.png', _at(18, 0.45), _at(18, 0.80), 380, 1180, 234),
 # competitor
 (_ST + 'stopwatch.png', _at(20, 0.35), _end(21), 300, 1170, 221, 'punch'),
 (_ST + 'min20.png', _at(20, 0.40), _end(21), 300, 1300 - 40, 200),
 (_ST + 'cig_x.png', _at(20, 0.62), _end(21), 580, 1170, 208, 'punch'),
 (_ST + 'cake_x.png', _at(20, 0.82), _end(21), 800, 1170, 208, 'punch'),
 # aftermath
 (_ST + 'books.png', _at(22, 0.35), _end(23), 330, 1180, 234, 'punch'),
 (_ST + 'book2.png', _at(22, 0.40), _end(23), 330, 1300 - 30, 200),
 # Basheer
 # Ismail
 # lesson + CTA
]
FLASHES = []
Y0_STEP = {}

# ---------------- animated overlays ----------------
import random as _r
def _blob(rgb, R=90, blur=13):
    im = Image.new('RGBA', (2 * R + 4 * blur, 2 * R + 4 * blur), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = im.width / 2
    d.ellipse((c - R, c - R, c + R, c + R), fill=rgb + (240,))
    d.ellipse((c - R * 0.55, c - R * 0.75, c + R * 0.15, c - R * 0.05), fill=(255, 255, 255, 120))   # soft highlight
    return im.filter(ImageFilter.GaussianBlur(blur))
_PAL = [(255, 92, 170), (160, 100, 255), (70, 180, 255), (60, 235, 180), (255, 225, 70), (255, 140, 80)]
_BLOBS = [_blob(c) for c in _PAL]
_SPARK = Image.open(_ST + 'sparkle.png').convert('RGBA')
_CIG = Image.open(_ST + 'cig.png').convert('RGBA')
def _cig_img():
    # cigarette only (crop away the emoji's grey smoke: keep the lower part)
    w, h = _CIG.size; im = _CIG.crop((0, int(h * 0.62), w, h)).transpose(Image.FLIP_LEFT_RIGHT); im = im.crop(im.getbbox())
    return im.resize((int(im.width * 1.9), int(im.height * 1.9)), Image.LANCZOS)
_CIGI = _cig_img()

def _paste(canvas, im, cx, cy, sc=1.0, a=1.0, rot=0):
    if sc != 1: im = im.resize((max(2, int(im.width * sc)), max(2, int(im.height * sc))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
    canvas.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

# rainbow smoke: cigarette from "നീട്ടി" to the end of the cough line; puffs every 0.22 s, a big burst at the cough
S_A, S_B = _at(6, 0.70), T[8][1] + 0.3
COUGH = T[7][1] - 0.30
_TIPX, _TIPY = 900, 1190
_rng = _r.Random(7)
PUFFS = []
_t = S_A + 0.3
while _t < S_B - 0.8:
    PUFFS.append((_t, _rng.randrange(6), _rng.uniform(-1, 1), _rng.uniform(0.75, 1.15), 0)); _t += 0.16
for _i in range(26):      # cough burst: puffs fly out in all directions
    PUFFS.append((COUGH + _i * 0.025, _i % 6, _rng.uniform(-1, 1), _rng.uniform(0.9, 1.4), 1))
def ov_smoke(tt, canvas):
    if not (S_A <= tt < S_B): return
    fa = min(1, (tt - S_A) / 0.25) * min(1, (S_B - tt) / 0.3)
    for (t0, ci, sway, s0, kind) in PUFFS:
        age = tt - t0
        life = 2.2 if kind == 0 else 1.3
        if not (0 <= age < life): continue
        q = age / life
        if kind == 0:
            x = _TIPX - 60 * q + 90 * sway * math.sin(q * 5 + t0) ; y = _TIPY - 30 - 420 * (1 - (1 - q) ** 1.6)
            sc = s0 * (0.35 + 1.0 * q)
        else:
            ang = sway * math.pi; dist = 420 * (1 - (1 - q) ** 2)
            x = 600 + math.cos(ang) * dist; y = 1120 + math.sin(ang) * dist * 0.55 - 80 * q
            sc = s0 * (0.4 + 0.9 * q)
        a = fa * (min(1, age / 0.12)) * (1 - q) ** 1.1 * 0.97
        _paste(canvas, _BLOBS[ci], x, y, sc, a)
        if kind == 0 and int(t0 * 100) % 3 == 0 and q < 0.7:       # little sparkle riding some puffs
            _paste(canvas, _SPARK, x + 50, y - 40, 0.42, a, rot=age * 90)
    # cigarette with a pulsing ember
    _paste(canvas, _CIGI, _TIPX - _CIGI.width / 2 + 10, _TIPY + 18, 1.0, fa, rot=10)
    glow = 0.5 + 0.5 * math.sin(tt * 9)
    g = Image.new('RGBA', (60, 60), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((10, 10, 50, 50), fill=(255, 120, 40, int(200 * glow * fa)))
    canvas.alpha_composite(g.filter(ImageFilter.GaussianBlur(8)), (_TIPX - 30, _TIPY - 30 + 8))

# table lift: lifter under the desk, desk shakes, sweat flies
_LIFT = Image.open(_ST + 'lift.png').convert('RGBA'); _DESK = Image.open(_ST + 'desk.png').convert('RGBA')
_SWEAT = Image.open(_ST + 'sweat.png').convert('RGBA')
L_A, L_B = T[10][0] + 0.02, T[11][0] - 0.25
def ov_lift(tt, canvas):
    if not (L_A <= tt < L_B): return
    q = (tt - L_A) / (L_B - L_A); fa = min(1, (tt - L_A) / 0.15) * min(1, (L_B - tt) / 0.2)
    up = min(1, (tt - L_A) / 0.6)
    jx = 7 * math.sin(tt * 47); jy = 5 * math.cos(tt * 39)
    _paste(canvas, _DESK, 540 + jx, 1160 - 90 * up + jy, 1.0, fa, rot=3 * math.sin(tt * 11))
    kg = Image.open(_ST + 'kg.png').convert('RGBA'); _paste(canvas, kg, 830 + jx, 1040 - 90 * up + jy, 0.9, fa, rot=-8)

# walk to the car with back pain: bent walker, a crack on every step
_WALK = Image.open(_ST + 'walk.png').convert('RGBA'); _CAR = Image.open(_ST + 'car.png').convert('RGBA')
_ZAP = Image.open(_ST + 'zap.png').convert('RGBA'); _CRK = Image.open(_ST + 'crack.png').convert('RGBA')
W_A, W_B = T[11][0] + 0.15, T[12][0] - 0.05
STEPS_W = [T[11][1] + 0.10]      # one crack right after "...നടന്നത് ഇങ്ങനെ" (Shajal 08:23: after the word, not before)
def ov_walk(tt, canvas):
    if not (W_A <= tt < W_B + 0.15): return
    fa = min(1, (tt - W_A) / 0.2) * min(1, (W_B + 0.15 - tt) / 0.2)
    q = (tt - W_A) / (W_B - W_A)
    _paste(canvas, _CAR, 880, 1160, 1.45, fa)
    x = 230 + 430 * min(1, q); bob = 10 * abs(math.sin((tt - W_A) * math.pi / 0.62))
    _paste(canvas, _WALK, x + 40, 1130 + bob, 1.45, fa, rot=-28)
    for s in STEPS_W:
        if s <= tt < s + 0.35:
            k = (tt - s) / 0.35
            _paste(canvas, _ZAP, x + 55, 1120, 0.75 + 0.3 * k, fa * (1 - k), rot=20)
            _paste(canvas, _CRK, x + 10, 990, 0.55 + 0.2 * (1 - k) ** 3, fa * (1 - k ** 2))

# back-pain zaps on later mentions
ZAPS = [_at(14, 0.55), _at(23, 0.80), _at(30, 0.88)]
def ov_zaps(tt, canvas):
    for z in ZAPS:
        if z <= tt < z + 0.5:
            k = (tt - z) / 0.5
            _paste(canvas, _ZAP, 980, 1080, 0.9 + 0.4 * k, 1 - k, rot=15)
            _paste(canvas, Image.open(_ST + 'ouch.png').convert('RGBA'), 820, 980, 0.6, (1 - k ** 2))

# confetti + balloons at the birthday
_crng = _r.Random(3)
CONF = [(_crng.uniform(80, 1000), _crng.uniform(-200, 80), _crng.uniform(-90, 90), _crng.randrange(6), _crng.uniform(0, 6.28), _crng.uniform(8, 16)) for _ in range(90)]
C_A = _at(13, 0.45)
def ov_confetti(tt, canvas):
    age = tt - C_A
    if not (0 <= age < 2.6): return
    d = ImageDraw.Draw(canvas)
    for (x0, y0, vx, ci, ph, sz) in CONF:
        x = x0 + vx * age + 25 * math.sin(age * 4 + ph); y = 380 + y0 + 520 * age ** 1.2
        if y > 1290: continue
        a = int(255 * min(1, (2.6 - age) / 0.5))
        w = sz * abs(math.cos(age * 6 + ph)) + 3
        d.rectangle((x, y, x + w, y + sz * 0.6), fill=_PAL[ci] + (a,))
_BALIMG = Image.open(_ST + 'balloon.png').convert('RGBA')
def _hue(im, deg):
    a = im.getchannel('A'); h, s_, v = im.convert('RGB').convert('HSV').split()
    h = h.point(lambda x: (x + int(deg * 255 / 360)) % 256)
    out = Image.merge('HSV', (h, s_, v)).convert('RGB').convert('RGBA'); out.putalpha(a); return out
_BALS = [_hue(_BALIMG, d) for d in (0, 200, 50, 120, 270)]
B_A = _at(14, 0.75)      # Shajal 08:07: balloons were late; start as soon as he says it
def ov_balloons(tt, canvas):
    age = tt - B_A
    if not (0 <= age < (T[15][0] - 0.42) - B_A): return
    for i, bim in enumerate(_BALS):
        g = min(1, max(0, (age - i * 0.12) / 0.5))          # inflate
        if g <= 0: continue
        cx = 470 + 120 * i - 60 * (i % 2); cy = 1170 - 60 * (i % 2) - 25 * age - 6 * math.sin(age * 3 + i)
        _paste(canvas, bim, cx, cy, 0.85 * (0.3 + 0.7 * g), 1, rot=6 * math.sin(age * 2 + i))

# spinning clock while the brother reads
_CLK = Image.open(_ST + 'clock.png').convert('RGBA')
K_A, K_B = _at(16, 0.05), _at(16, 0.62)
def ov_clock(tt, canvas):
    if not (K_A <= tt < K_B): return
    fa = min(1, (tt - K_A) / 0.2) * min(1, (K_B - tt) / 0.2)
    cx, cy = 400, 1160
    _paste(canvas, _CLK, cx, cy, 1.45, fa)
    d = ImageDraw.Draw(canvas); ang = (tt - K_A) * 14
    for L, w, sp in ((58, 7, 1), (40, 9, 1 / 12)):
        a = ang * sp; d.line((cx, cy + 10, cx + L * math.sin(a), cy + 10 - L * math.cos(a)), fill=(40, 40, 40, int(255 * fa)), width=w)
# zzz floating from the yawn
_Z = Image.open(_ST + 'zzz.png').convert('RGBA')
Z_A = _at(16, 0.70)
def ov_zzz(tt, canvas):
    age = tt - Z_A
    if not (0 <= age < 2.2): return
    for i in range(3):
        a2 = age - i * 0.45
        if a2 < 0: continue
        q = (a2 % 1.4) / 1.4
        _paste(canvas, _Z, 680 + 60 * q + 20 * i, 1080 - 160 * q, 0.5 + 0.3 * q, (1 - q) * min(1, (2.2 - age) / 0.3))
# sparkles around "Wonderful, sir."
SP_A = T[17][0] + 0.05
def ov_sparkles(tt, canvas):
    age = tt - SP_A
    if not (0 <= age < 1.5): return
    for i, (dx, dy) in enumerate(((-260, -40), (300, -70), (-120, 90), (200, 110), (380, 40))):
        k = (age - i * 0.08)
        if k < 0: continue
        _paste(canvas, _SPARK, 520 + dx, 1010 + dy, 0.45 + 0.25 * math.sin(k * 8), max(0, 1 - age / 1.5), rot=k * 120)

OVERLAYS = [ov_smoke, ov_lift, ov_confetti, ov_balloons, ov_clock]
SHAKES = [(COUGH, 10), (T[10][0] + 0.55, 8), (T[26][1] - 0.15, 9)] + [(s, 12) for s in STEPS_W]

# ---------------- hook ----------------
_HA = font(ANEK, 116, 800); _HS = font(ANEK, 150, 800); _HT = font(ANEK, 70, 800)
_HI = {n: Image.open(_ST + n + '.png').convert('RGBA') for n in ('cig', 'cake')}
_HDESK = Image.open(_ST + 'desk.png').convert('RGBA'); _HKG = Image.open(_ST + 'kg.png').convert('RGBA')
def hook_layer(tt):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # MEETINGS counter 1 -> 6 during the first unit
    p = min(1, max(0, (tt - T[0][0]) / max(0.2, T[0][1] - T[0][0])))
    n = max(1, int(1 + 5 * p))
    d.text((X0, 700), 'MEETINGS: ', font=_HA, fill=C['W'] + (255,), anchor='ls')
    d.text((X0 + _HA.getlength('MEETINGS: '), 700), str(n), font=_HA, fill=C['Y'] + (255,), anchor='ls')
    # three icons pop in with the list
    items = [(T[1][0], 'cig', 230, None), (T[2][0], 'desk', 540, '100 KG'), (T[3][0], 'cake', 850, None)]
    for t0, nm, cx, lab in items:
        if tt < t0: continue
        k = min(1, (tt - t0) / 0.28); c1 = 2.2; sc = 1 + (c1 + 1) * (k - 1) ** 3 + c1 * (k - 1) ** 2
        im = _HDESK.resize((250, int(_HDESK.height * 250 / _HDESK.width))) if nm == 'desk' else _HI[nm].resize((190, int(_HI[nm].height * 190 / _HI[nm].width)))
        im = im.resize((max(2, int(im.width * sc)), max(2, int(im.height * sc))))
        L.alpha_composite(im, (int(cx - im.width / 2), int(860 - im.height / 2)))
        if lab and k >= 1:
            kg = _HKG.resize((int(_HKG.width * 0.8), int(_HKG.height * 0.8))); L.alpha_composite(kg, (int(cx - kg.width / 2), 940))
    if tt >= SLAM:
        k = np.clip((tt - SLAM) / 0.12, 0, 1); sc = 1.7 - 0.7 * (1 - (1 - k) ** 3)
        txt = 'ORDER: 0'; tw = int(_HS.getlength(txt)) + 20
        im = Image.new('RGBA', (tw, 220), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10, 180), txt, font=_HS, fill=C['R'] + (255,), anchor='ls')
        if sc != 1: im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
        a = int(255 * min(1, k * 2.5))
        if a < 255: im.putalpha(im.getchannel('A').point(lambda v: v * a // 255))
        L.alpha_composite(im, (int(540 - im.width / 2), int(1250 - 180 * sc)))
    return L
