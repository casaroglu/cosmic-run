#!/usr/bin/env bash
# Numbers + contact sheet for the hs-qa agent. usage: qa.sh OUT
set -euo pipefail
SV="$(cd "$(dirname "$0")/../../story-video/scripts" && pwd)"
OUT="$1"; V="$OUT/video.mp4"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
LUFS=$(ffmpeg -hide_banner -nostats -i "$V" -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2} END{print v}')
SYNC=$(python3 "$SV/check_sync.py" "$OUT" 2>&1 | tail -1)
# 12 frames, evenly spaced, 180 px wide -> one 6x2 sheet (cheap for the agent)
ffmpeg -v error -y -i "$V" -vf "fps=12/$D,scale=180:-1,tile=6x2:padding=4" -frames:v 1 "$OUT/qa_sheet.jpg"
python3 - "$OUT" "$D" <<'PY'
import sys; out, d = sys.argv[1], float(sys.argv[2])
print("sheet times (s):", " ".join(f"{(i + .5) * d / 12:.1f}" for i in range(12)))
PY
echo "duration ${D}s | loudness ${LUFS} LUFS | sync: ${SYNC} | sheet: $OUT/qa_sheet.jpg"
