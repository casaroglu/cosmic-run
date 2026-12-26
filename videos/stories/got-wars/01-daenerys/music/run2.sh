#!/bin/bash
cd "$(dirname "$0")"
while pgrep -f "Python gen.py|gen_song.py" >/dev/null; do sleep 3; done
R=~/cosmic-run; PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.0 $R/tools/venv-ace/bin/python $R/videos/stories/pov-music/scripts/gen_song.py v2/song.json v2/gen
