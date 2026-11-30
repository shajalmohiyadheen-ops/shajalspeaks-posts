# full rebuild of ASK v8 preview: bash reels/ask6/make.sh (run from kit/)
set -e
k=reels/ask6
CFG=$k/cfg.py python3 build_ho.py > /tmp/render.log 2>&1
NOTAPS=1 python3 mix_ho.py $k | tail -1
python3 $k/extra.py | tail -1
bash assemble.sh $k
BE=$(python3 -c "import json;T=json.load(open('$k/times_c.json'));print(round(T[-1][1]+0.6,3))"); D=$(python3 -c "print(int(($BE+0.80)*1000))")
ffmpeg -v error -y -i $k/reel_v8.mp4 -i assets/tagline_voice_short.wav -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=0.5[v];[0:a]volume='if(gte(t,$BE),0.45,1)':eval=frame,apad=pad_dur=0.5[a0];[1:a]volume=14dB,adelay=$D:all=1[a1];[a0][a1]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]" -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 44100 -movflags +faststart $k/reel_pre.mp4
EF=$(python3 -c "print(round($BE*30))")
TXT_DELAY=2.25 HOLD=2.5 TAGMATCH=1 python3 patch/patch_endcard_cam.py $k/reel_pre.mp4 $k/reel.mp4 $k/assets/bg.png stickers/cctv_turret.png $EF 999999 0 "FOLLOW AND LET'S DECODE SALES"
echo BUILD_DONE
