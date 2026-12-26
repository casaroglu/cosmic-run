#!/bin/bash
cd "$(dirname "$0")"
ffmpeg -v error -y -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart ../got_daenerys_road_v1.mp4 && ls -la ../*.mp4
