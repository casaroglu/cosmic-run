#!/bin/sh
# Compose the cold-open sample from work/*.mp4, audio/voice.wav, audio/bed.wav and work/ov_*.png
cd "$(dirname "$0")"
ffmpeg -loglevel error -y \
 -i work/fly.mp4 -i work/map.mp4 -i work/photo.mp4 -i work/xsec.mp4 -i work/map2.mp4 -i work/aerial.mp4 -i audio/voice.wav -i audio/bed.wav \
 -loop 1 -i work/ov_fly.png -loop 1 -i work/ov_credit.png -loop 1 -i work/ov_title.png \
 -filter_complex "\
[8:v]trim=0:7.4,format=rgba[o0];[9:v]split=2[c1][c2];[c1]trim=0:3.6,format=rgba[o2];[c2]trim=0:9.4,format=rgba[o5];[10:v]trim=0:9.4,format=rgba,fade=in:st=6.3:d=0.7:alpha=1[ot];\
[0:v]trim=0:7.4,setpts=PTS-STARTPTS[b0];[b0][o0]overlay=shortest=1,fade=in:0:20[v0];\
[1:v]trim=0:9.8,setpts=PTS-STARTPTS[v1];\
[2:v]trim=0:3.6,setpts=PTS-STARTPTS,noise=alls=10:allf=t,vignette=PI/5[b2];[b2][o2]overlay=shortest=1[v2];\
[3:v]trim=0:17.1,setpts=PTS-STARTPTS[v3];\
[4:v]trim=0:13.7,setpts=PTS-STARTPTS[v4];\
[5:v]trim=0:9.4,setpts=PTS-STARTPTS,noise=alls=10:allf=t,vignette=PI/5[b5];[b5][o5]overlay=shortest=1[b5b];[b5b][ot]overlay=shortest=1,fade=out:st=8.9:d=0.5[v5];\
[v0][v1][v2][v3][v4][v5]concat=n=6:v=1:a=0,format=yuv420p[v];\
[6:a]aresample=48000[va];[7:a]volume=0.9[ba];[va][ba]amix=inputs=2:duration=longest:normalize=0,atrim=0:61,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 192k -r 30 render/lituya_coldopen_sample.mp4
ffmpeg -loglevel error -y -i render/lituya_coldopen_sample.mp4 -vf "scale=1280:-2" -c:v libx264 -crf 26 -preset slow -c:a aac -b:a 128k render/lituya_coldopen_sample_small.mp4
