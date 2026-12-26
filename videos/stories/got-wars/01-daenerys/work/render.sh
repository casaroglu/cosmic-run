#!/bin/bash
# full film in 3 parts (low priority), joined with the sound
cd "$(dirname "$0")"; PY=~/.cache/lineart/venv/bin/python; mkdir -p parts; rm -f parts/p?.mp4
N=$($PY -c "from timeline import TOTAL;print(int(round(TOTAL*30)))"); a=$((N/3)); b=$((2*N/3))
nice -n 5 $PY film.py 0 $a parts/p0.mp4 & nice -n 5 $PY film.py $a $b parts/p1.mp4 & nice -n 5 $PY film.py $b $N parts/p2.mp4 & wait
for i in 0 1 2; do echo "file '$PWD/parts/p$i.mp4'"; done > parts/l.txt
ffmpeg -v error -y -f concat -safe 0 -i parts/l.txt -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -an video.mp4
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 video.mp4; echo "expected $N"
