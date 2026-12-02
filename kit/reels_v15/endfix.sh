# usage: endfix.sh <k>  -> reels/<k>/reel_final.mp4 with the approved blinking follow line
cd /home/claude/repo/kit; k=reels/$1
BD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $k/body.mp4)
EF=$(python3 -c "print(int(round($BD*30)))")
TAGMATCH=1 python3 patch/patch_endcard_cam.py $k/reel.mp4 $k/reel_final.mp4 $k/assets/bg.png stickers/chat.png $EF 999999 0 "FOLLOW AND LET'S DECODE SALES" | tail -1
rm -f $k/reel_final.mp4.v.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $k/reel_final.mp4
