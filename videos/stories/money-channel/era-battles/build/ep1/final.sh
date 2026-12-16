#!/bin/bash
# concat all chapter mp4s -> two-pass loudnorm -14 LUFS -> out/winner_stays_on_ep1.mp4 + phone previews
set -e; cd "$(dirname "$0")"; mkdir -p out; rm -f out/list.txt
for c in $(ls -d ch[0-9][0-9] | sort); do echo "file '../$c/$c.mp4'" >> out/list.txt; done
ffmpeg -y -hide_banner -loglevel error -f concat -safe 0 -i out/list.txt -c copy out/raw.mp4
J=$(ffmpeg -hide_banner -i out/raw.mp4 -af loudnorm=I=-14:TP=-2.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
gi() { echo "$J" | python3 -c "import json,sys; print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -hide_banner -loglevel error -i out/raw.mp4 -c:v copy -af loudnorm=I=-14:TP=-2.5:LRA=11:measured_I=$(gi input_i):measured_TP=$(gi input_tp):measured_LRA=$(gi input_lra):measured_thresh=$(gi input_thresh):offset=$(gi target_offset):linear=true -c:a aac -b:a 192k -ar 48000 out/winner_stays_on_ep1.mp4
ffmpeg -hide_banner -i out/winner_stays_on_ep1.mp4 -af ebur128 -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
