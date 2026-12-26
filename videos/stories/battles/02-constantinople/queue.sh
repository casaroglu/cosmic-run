#!/bin/bash
# waits until no other local model job (voice/music) runs, then makes voices, then music
cd ~/cizgi/battles/constantinople
busy(){ pgrep -f "Python (gen|voice|tts)[a-z_]*\.py|gen_song\.py" >/dev/null; }
n=0; while [ $n -lt 3 ]; do if busy; then n=0; else n=$((n+1)); fi; sleep 5; done
echo "start $(date +%T)"
(cd voice && HF_HUB_OFFLINE=1 ~/.cache/chatterbox/venv/bin/python gen.py 1,2 > gen.log 2>&1); echo "voice done $(date +%T) $(ls voice/out | wc -l)"
