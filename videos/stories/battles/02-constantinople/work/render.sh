#!/bin/bash
# renders the film in 3 parallel parts split at scene cuts, joins them, adds the round logo and the mix
cd ~/cizgi/battles/constantinople/work; PY=~/.cache/lineart/venv/bin/python
read A B N <<< $($PY - <<'P'
from timeline import RUNS,TOTAL
n=round(TOTAL*30);c=[round(r['a']*30) for r in RUNS[1:]];f=lambda x:min(c,key=lambda q:abs(q-x));print(f(n*.33),f(n*.66),n)
P
)
echo "parts 0 $A $B $N"; $PY film2.py 0 $A p1.mp4 & $PY film2.py $A $B p2.mp4 & $PY film2.py $B $N p3.mp4 & wait
printf "file p1.mp4\nfile p2.mp4\nfile p3.mp4\n" > l.txt; ffmpeg -v error -y -f concat -i l.txt -c copy joined.mp4
[ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 joined.mp4)" = "$N" ] && echo RENDER_OK || echo RENDER_BAD
