#!/usr/bin/env bash
# Voice-only pass: EP/episode.json -> OUT/timeline.json + OUT/audio.wav + OUT/timeline_brief.txt (and a copy in EP/)
# usage: voice.sh EP_DIR OUT
set -euo pipefail
SV="$(cd "$(dirname "$0")/../../story-video/scripts" && pwd)"
EP="$1"; OUT="$2"; mkdir -p "$OUT"
TTS_PY="${KOKORO_DIR:-$HOME/.cache/kokoro}/venv/bin/python"; [[ -x "$TTS_PY" ]] || TTS_PY=python3
"$TTS_PY" "$SV/build_audio.py" "$EP/episode.json" "$OUT" >/dev/null
python3 - "$OUT" "$EP" <<'PY'
import json, sys, os
tl = json.load(open(os.path.join(sys.argv[1], "timeline.json")))
lines = [f'{i:2d} {b["start"]:6.2f}-{b["end"]:6.2f} {b.get("speaker","narrator"):9s} {b["text"]}' for i, b in enumerate(tl["beats"])]
txt = f'duration {tl["duration"]:.2f}s\n' + "\n".join(lines) + "\n"
for d in sys.argv[1:3]: open(os.path.join(d, "timeline_brief.txt"), "w").write(txt)
print(txt)
PY
