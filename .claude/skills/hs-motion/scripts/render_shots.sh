#!/usr/bin/env bash
# Render every shot in OUT/plan.json with Blender, then encode OUT/shots/<id>_raw.mp4.
# usage: render_shots.sh OUT [--stills] [--only s03,s05] [--res 0.5]
#   --stills : one half-res still per shot (middle frame) + a contact sheet, for the look check (fast)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="$1"; shift
BL=/Applications/Blender.app/Contents/MacOS/Blender
STILLS=0; ONLY=""; RES=1.0
while [[ $# -gt 0 ]]; do case "$1" in
  --stills) STILLS=1; RES=0.5 ;; --only) ONLY="$2"; shift ;; --res) RES="$2"; shift ;; esac; shift; done
mkdir -p "$OUT/shots" "$OUT/frames"
IDS=$(python3 -c "import json;print(' '.join(s['id'] for s in json.load(open('$OUT/plan.json'))['shots']))")
for id in $IDS; do
  [[ -n "$ONLY" && ",$ONLY," != *",$id,"* ]] && continue
  N=$(python3 -c "import json;print(next(s['frames'] for s in json.load(open('$OUT/plan.json'))['shots'] if s['id']=='$id'))")
  if [[ $STILLS == 1 ]]; then
    "$BL" -b -P "$HERE/blender/shot.py" -- "$OUT/plan.json" "$id" "$OUT/frames" --still $((N/2)) --res 0.5 >"$OUT/frames/$id.log" 2>&1 \
      || { echo "$id FAILED (see frames/$id.log)"; tail -5 "$OUT/frames/$id.log"; continue; }
    echo "$id still ok"
  else
    rm -f "$OUT/frames/${id}_"*.png
    "$BL" -b -P "$HERE/blender/shot.py" -- "$OUT/plan.json" "$id" "$OUT/frames" --res "$RES" >"$OUT/frames/$id.log" 2>&1 \
      || { echo "$id FAILED (see frames/$id.log)"; tail -5 "$OUT/frames/$id.log"; continue; }
    ffmpeg -v error -y -framerate 30 -i "$OUT/frames/${id}_%04d.png" -vf "scale=1080:1920" -c:v libx264 -pix_fmt yuv420p -crf 16 "$OUT/shots/${id}_raw.mp4"
    rm -f "$OUT/frames/${id}_"*.png
    echo "$id rendered ($N frames)"
  fi
done
if [[ $STILLS == 1 ]]; then
  ls "$OUT"/frames/*_still_*.png >/dev/null 2>&1 && \
  ffmpeg -v error -y -pattern_type glob -i "$OUT/frames/*_still_*.png" -vf "scale=216:384,tile=8x2:padding=4" -frames:v 1 "$OUT/stills_sheet.jpg" && echo "sheet: $OUT/stills_sheet.jpg"
fi
