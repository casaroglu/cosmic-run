#!/bin/bash
cd ~/cizgi/battles/waterloo/work
ffmpeg -v error -y -i joined.mp4 -i ../../towton/logo_round.png -i mix.wav -filter_complex "[1]scale=118:-1[l];[0][l]overlay=W-118-44:96,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 256k -shortest -movflags +faststart ../Waterloo_1815_EN.mp4 && ls -la ../Waterloo_1815_EN.mp4
