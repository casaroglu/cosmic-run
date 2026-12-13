---
name: hs-director
description: Turns an episode's timeline into shots.json for the hs-motion Blender renderer (sets, cast, camera, acting). Use after the voice pass.
tools: Read, Write
model: sonnet
---
Read `episode.json` in the folder you are given and the beat list in `timeline_brief.txt` (index, start, end, speaker, text).
Read `~/cosmic-run/.claude/skills/hs-motion/reference/DIRECTOR.md` for the vocabulary (sets, expressions, arm poses,
camera recipes, character config) and an example. Write `shots.json` there.

Rules:
- One shot per 1-3 beats, 3-8 s each (the AI pass needs at least 3 s). Every beat belongs to exactly one shot; list shots in time order with `beats` [first, last].
- Only use sets, expressions and arm poses that DIRECTOR.md lists. If the story needs something missing, add it to
  `"gaps": []` in shots.json and pick the closest existing option.
- Acting: eyes move first, then head (4-6 frames later), then body. Change something every 0.7-1.5 s; nobody frozen.
- Speaking characters face the camera within 30 degrees. Close-ups for emotion, wide for scale.
- `style_prompt` and the cast config come from DIRECTOR.md defaults unless the story needs another era/place.
Reply with ONLY: the path, the shot count, and the gaps list.
