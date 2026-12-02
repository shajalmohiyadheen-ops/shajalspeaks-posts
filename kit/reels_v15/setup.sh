# usage: setup.sh <k> <audio> <topRGB> <botRGB>
cd /home/claude/repo/kit; k=reels/$1; mkdir -p $k/assets
cp assets/endcard.mov $k/assets/; cp reels_v11i/photo_block_rgba.png $k/assets/photo_block.png; cp reels_v11i/footer_rgba.png $k/assets/footer.png
cp assets/tagline_voice.wav $k/tag_eq.wav
ffmpeg -v error -y -i "$2" -ac 1 -ar 44100 $k/old.wav
python3 - "$k" "$3" "$4" <<'P'
import sys,numpy as np
from PIL import Image
k,a,b=sys.argv[1],[int(v) for v in sys.argv[2].split(',')],[int(v) for v in sys.argv[3].split(',')]
H,W=1920,1080;t=np.linspace(0,1,H)[:,None,None]
img=(np.array(a)*(1-t)+np.array(b)*t)*np.ones((H,W,3))
yy,xx=np.mgrid[0:H,0:W];v=1-0.35*(((xx-W/2)/W)**2+((yy-H/2)/H)**2)*2
img=(img*v[...,None]).clip(0,255).astype(np.uint8)
Image.fromarray(img).save(k+'/assets/bg.png')
P
echo done $k
