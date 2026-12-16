#!/bin/bash
# encode one chapter: frames + mix -> chNN/chNN.mp4 (loudness handled at final concat)
set -e; C=$1; cd "$(dirname "$0")/$C"
ffmpeg -y -hide_banner -loglevel error -framerate 30 -i frames/f%05d.jpg -i mix.wav -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest $C.mp4
echo "$C ok $(ffprobe -v error -show_entries format=duration -of csv=p=0 $C.mp4)"
