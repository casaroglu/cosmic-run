#!/bin/bash
cd "$(dirname "$0")"
while pgrep -f "Python gen.py|gen_song.py" >/dev/null; do sleep 3; done
HF_HUB_OFFLINE=1 SAY=1 ~/.cache/chatterbox/venv/bin/python gen.py 101,102 s05,s09
