"""Patch a rendered @shajalspeaks Reel:
 1. replace the white-card CCTV image with a transparent camera PNG
 2. end card: enlarge logo + tagline (scale about their centre), add a red REC-style blinking
    follow line in the tagline font, justified to the logo width; hold the end card a little longer.
Usage: python3 patch_v5.py IN.mp4 OUT.mp4 CLEAN.png CAM.png END_FRAME CARD_FROM CARD_TO "TEXT"
"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont

IN, OUT, CLEAN, CAM = sys.argv[1:5]
END_F, CARD_A, CARD_B = map(int, sys.argv[5:8])
TEXT = sys.argv[8]
W, H, FPS = 1080, 1920, 30
SCALE = 1.3
CX, CY = 540, 988                 # centre of logo + tagline block in the original end card
LOGO_L, LOGO_R = 302, 778         # logo width in the original end card
TAG_BOTTOM = 1104
TXT_DELAY = float(__import__("os").environ.get("TXT_DELAY", "2.2"))   # s after end card starts
HOLD = float(__import__("os").environ.get("HOLD", "1.5"))
import os as _o
RED = (230, 66, 66) if _o.environ.get('TAGMATCH') == '1' else (235, 30, 38)   # TAGMATCH: same red as 'Speaks' in the logo
MONT = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'

clean = np.asarray(Image.open(CLEAN).convert('RGB')).copy()
cam = Image.open(CAM).convert('RGBA'); cam = cam.crop(cam.getbbox())

# ---- follow line, justified to the scaled logo width ----
L = int(CX + (LOGO_L - CX) * SCALE); R = int(CX + (LOGO_R - CX) * SCALE)
target = R - L
import os
MATCH = os.environ.get('TAGMATCH') == '1'    # Shajal 30 Nov: follow line in the same font as the tagline (Montserrat 500, tight tracking, centred)
f = ImageFont.truetype(MONT, 32 if MATCH else 29); f.set_variation_by_axes([600 if MATCH else 700])
chars = list(TEXT)
widths = [f.getlength(c) for c in chars]
track = -0.4 if MATCH else (target - sum(widths)) / (len(chars) - 1)
if MATCH:
    tw = sum(widths) + track * (len(chars) - 1); L = int(540 - tw / 2); target = int(tw) + 2
asc = f.getbbox('H')
line = Image.new('RGBA', (target + 4, 60), (0, 0, 0, 0))
d = ImageDraw.Draw(line); x = 0.0
for c, w in zip(chars, widths):
    d.text((x, 10), c, font=f, fill=RED + (255,)); x += w + track
gap = (871 * 0 + 1087 - 1047) * SCALE     # same gap as logo -> tagline
TY = int(CY + (TAG_BOTTOM - CY) * SCALE + gap - 10 - asc[1])
glow = line.copy()
from PIL import ImageFilter
glow = glow.filter(ImageFilter.GaussianBlur(6))

def blink(t):
    """REC-style: on 0.6 s, off 0.4 s, short 80 ms edges"""
    if t < TXT_DELAY: return 0.0
    p = (t - TXT_DELAY) % 1.0
    if p < 0.08: return p / 0.08
    if p < 0.60: return 1.0
    if p < 0.68: return 1 - (p - 0.60) / 0.08
    return 0.0

def endcard(fr, t):
    im = Image.fromarray(fr)
    big = im.resize((int(W * SCALE), int(H * SCALE)), Image.LANCZOS)
    ox, oy = int(CX * SCALE - CX), int(CY * SCALE - CY)
    im = big.crop((ox, oy, ox + W, oy + H)).convert('RGBA')
    q = blink(t)
    if q > 0:
        g = glow.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * 0.55 * q)))
        l = line.copy(); l.putalpha(l.getchannel('A').point(lambda v: int(v * q)))
        im.alpha_composite(g, (L, TY)); im.alpha_composite(l, (L, TY))
    return np.asarray(im.convert('RGB'))

DEF_BOX = (385, 952, 687, 1241)   # card box when it is static
def patch_card(fr):
    reg = fr[880:1300, 330:750]
    white = (reg.min(2) > 205)
    d = np.abs(fr[952:1241, 385:687].astype(int) - clean[952:1241, 385:687].astype(int)).sum(2) > 25
    vis = min(1.0, d.sum() / 77000)
    if vis < 0.01:
        out = fr.copy(); out[940:1262, 365:712] = clean[940:1262, 365:712]; return out
    if white.sum() > 20000:
        ys, xs = np.where(white)
        x0, x1, y0, y1 = 330 + xs.min(), 330 + xs.max(), 880 + ys.min(), 880 + ys.max()
    else:
        x0, y0, x1, y1 = DEF_BOX
    out = fr.copy()
    X0c, Y0c, X1c, Y1c = min(x0, 365) - 0, min(y0, 940), max(x1, 712), max(y1, 1262)
    out[Y0c:Y1c, X0c:X1c] = clean[Y0c:Y1c, X0c:X1c]
    dw = int(x1 - x0)
    dd = cam.resize((dw, int(cam.height * dw / cam.width)), Image.LANCZOS)
    if vis < 0.99: dd.putalpha(dd.getchannel('A').point(lambda v: int(v * vis)))
    im = Image.fromarray(out).convert('RGBA')
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    im.alpha_composite(dd, (int(cx - dd.width / 2), int(cy - dd.height / 2)))
    return np.asarray(im.convert('RGB'))

dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', IN, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', OUT + '.v.mp4'], stdin=subprocess.PIPE)
i = 0; raw_last = None
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    if CARD_A <= i <= CARD_B: fr = patch_card(fr)
    if i >= END_F:
        raw_last = fr; fr = endcard(fr, (i - END_F) / FPS)
    enc.stdin.write(fr.tobytes()); i += 1
for k in range(int(HOLD * FPS)):
    enc.stdin.write(endcard(raw_last, (i + k - END_F) / FPS).tobytes())
enc.stdin.close(); enc.wait()
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.v.mp4', '-i', IN, '-map', '0:v', '-map', '1:a',
    '-af', f'apad=pad_dur={HOLD}', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', OUT])
print('frames', i, 'line x', L, R, 'y', TY, 'track', round(track, 2))
