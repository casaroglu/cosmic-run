#!/bin/zsh
# pilots/_pilot/build.sh <nn-slug>: (voice if vo.json) -> frames -> mix -> videos/out/biz-channel/pilots/<slug>/video.mp4 + render/sheet.jpg
set -e; cd "$(dirname $0)/.."; S=$1; PY=~/.cache/kokoro/venv/bin/python; OUT=../../../out/biz-channel/pilots/$S/video.mp4
[ -f $S/vo.json ] && $PY _pilot/voice.py $S
node _pilot/render.mjs $S 2>&1 | grep -v -e favicon -e 'Failed to load resource' || true
$PY _pilot/mix.py $S $OUT
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT)
# contact sheet from the final mp4: frame 0 + 10 evenly spaced + last frame
F=""; for i in 0 1 2 3 4 5 6 7 8 9 10 11; do T=$(python3 -c "print(round(min($D-0.2, $i*$D/11),2))"); ffmpeg -y -loglevel error -ss $T -i $OUT -frames:v 1 -vf scale=270:-1 $S/render/c$i.jpg; F="$F -i $S/render/c$i.jpg"; done
eval ffmpeg -y -loglevel error $F -filter_complex "'[0][1][2][3][4][5]hstack=6[a];[6][7][8][9][10][11]hstack=6[b];[a][b]vstack'" $S/render/sheet.jpg
ffmpeg -y -loglevel error -i $OUT -frames:v 1 $S/render/frame0.jpg
ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 $OUT; echo "dur $D"
