# SMALL rebuild from the finished Reel's audio: python3 emo.py reels/sm 11 13 6 first (once), then this
k=reels/sm
python3 $k/extra.py && cp $k/voice_c.wav $k/voice_eq.wav && CFG=$k/cfg.py python3 build_ho.py >/dev/null 2>&1; bash assemble.sh $k >/dev/null
BE=$(python3 -c "import json;T=json.load(open('$k/times_c.json'));print(round(T[-1][1]+0.6,3))"); D=$(python3 -c "print(int(($BE+0.80)*1000))")   # short tagline (no "Shajal Speaks") starts as the tagline types under the logo
ffmpeg -v error -y -i $k/reel_v8.mp4 -i assets/tagline_voice_short.wav -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=0.5[v];[0:a]volume='if(gte(t,$BE),0.45,1)':eval=frame,apad=pad_dur=0.5[a0];[1:a]volume=14dB,adelay=$D:all=1[a1];[a0][a1]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]" -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 44100 -movflags +faststart $k/reel.mp4
echo $k $(ffprobe -v error -show_entries format=duration -of csv=p=0 $k/reel.mp4)
