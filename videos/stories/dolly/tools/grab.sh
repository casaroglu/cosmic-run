#!/bin/bash
# grab.sh <img|vid> <dest> : move newest Gemini download (modified <3 min ago) to dest
cd ~/Downloads
if [ "$1" = vid ]; then f=$(find . -maxdepth 1 -name 'gemini_generated_video_*.mp4' -mmin -3 -print0 | xargs -0 ls -t 2>/dev/null | head -1)
else f=$(find . -maxdepth 1 -name 'Gemini_Generated_Image_*.jpeg' -mmin -3 -print0 | xargs -0 ls -t 2>/dev/null | head -1); fi
[ -z "$f" ] && { echo "none (no fresh download)"; exit 1; }
mkdir -p "$(dirname "$2")"; mv "$f" "$2" && echo "ok $2"
