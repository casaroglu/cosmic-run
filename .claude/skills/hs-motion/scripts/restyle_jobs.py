#!/usr/bin/env python3
"""List the shots that still need the AI restyle pass, with the prompt for each.
usage: restyle_jobs.py EP_DIR OUT   ->  prints compact JSON lines the main session feeds to fal (see SKILL.md step 6)
A shot is done when OUT/shots/<id>_styled.mp4 exists. Shots with "restyle": false in shots.json are skipped.
"""
import json, os, sys

ep, out = sys.argv[1], sys.argv[2]
sj = json.load(open(os.path.join(ep, "shots.json")))
style = sj.get("style_prompt", "")
for s in sj["shots"]:
    raw = os.path.join(out, "shots", f'{s["id"]}_raw.mp4')
    done = os.path.join(out, "shots", f'{s["id"]}_styled.mp4')
    if s.get("restyle", True) is False or os.path.exists(done) or not os.path.exists(raw):
        continue
    prompt = (f"Restyle @Video1 into {style}. Keep exactly the same camera move, framing, timing, character poses, "
              f"eye and mouth movements. {s.get('look', '')} No text, no captions, no logos.").strip()
    print(json.dumps({"id": s["id"], "file": raw, "size": os.path.getsize(raw), "prompt": prompt}))
