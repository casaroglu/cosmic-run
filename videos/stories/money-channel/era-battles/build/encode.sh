#!/bin/bash
# frames + mix -> out/winner_stays_on_sample.mp4 (two-pass loudnorm to -14 LUFS) + small copy for phone
set -e; cd "$(dirname "$0")"; mkdir -p out
J=$(ffmpeg -hide_banner -i work/mix.wav -af loudnorm=I=-14:TP=-2.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
gi(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
AF="loudnorm=I=-14:TP=-2.5:LRA=11:measured_I=$(gi input_i):measured_TP=$(gi input_tp):measured_LRA=$(gi input_lra):measured_thresh=$(gi input_thresh):offset=$(gi target_offset):linear=true"
ffmpeg -y -hide_banner -loglevel error -framerate 30 -i frames/f%05d.jpg -i work/mix.wav -af "$AF" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -shortest out/winner_stays_on_sample.mp4
ffmpeg -y -hide_banner -loglevel error -i out/winner_stays_on_sample.mp4 -vf scale=1280:-2 -c:v libx264 -crf 27 -preset slow -c:a aac -b:a 128k out/winner_stays_on_sample_small.mp4
ffmpeg -hide_banner -i out/winner_stays_on_sample.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ls -la out/
