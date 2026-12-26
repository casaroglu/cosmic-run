#!/bin/bash
# History Sketches logo, same place and size as on Towton (118 px, top right); the sound is copied untouched
cd "$(dirname "$0")"; ffmpeg -v error -y -i ../got_daenerys_road_v1.mp4 -i ../logo_round.png -filter_complex "[0:v][1:v]overlay=918:96:format=auto,format=yuv420p" -c:v libx264 -preset fast -crf 17 -c:a copy -movflags +faststart ../got_daenerys_road_hs.mp4
