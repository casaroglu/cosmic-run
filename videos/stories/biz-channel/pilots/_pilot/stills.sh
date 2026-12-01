#!/bin/bash
# pilots/_pilot/stills.sh <slug> <t1,t2,...>: canvas stills side by side -> <slug>/render/st.jpg
cd "$(dirname "$0")/.."
node _pilot/render.mjs "$1" "$2" 2>&1 | grep pageerror
args=(); n=0
IFS=',' read -ra TS <<< "$2"
for x in "${TS[@]}"; do args+=(-i "$1/render/still_$x.jpg"); n=$((n+1)); done
ffmpeg -y -loglevel error "${args[@]}" -filter_complex "hstack=$n,scale=2400:-1" "$1/render/st.jpg"
