#!/bin/bash
# Towton videosunu baştan üretir. Çıktı: "Towton 1461.mp4"
set -e; cd "$(dirname "$0")"
cc -O3 -march=native -ffast-math -shared -fPIC eng.c -o eng.so -lm
[ -f bat_t.npy ] || python3 worlds.py
[ "$1" = prep ] && exit 0
python3 snd.py
(python3 film.py A 0 8.6 a && python3 film.py B 0 9.6 b && python3 film.py C 0 21 c1) & p=$!
python3 film.py C 21 62 c2; wait $p
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 23 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -af "volume=2.5dB,alimiter=limit=0.89:level=false" -c:a aac -b:a 192k -shortest -movflags +faststart "Towton 1461.mp4"
