#!/bin/bash
# wait until no other session is generating speech (memory is tight), then make two takes of every line
cd "$(dirname "$0")"
while pgrep -f "Python gen.py" >/dev/null; do sleep 8; done
HF_HUB_OFFLINE=1 ~/.cache/chatterbox/venv/bin/python gen.py 7,21
