# Opus 5.6 character lab: the 2031 scam call, rebuilt in code

An 11 s remake of the scam-call shot from "I Asked Claude". Everything is procedural (Blender/Cycles, numpy); no downloaded models, no generated video.
Working copy and rendered frames: `~/cizgi/opus56-lab/` (scripts expect that path).

1. `voice/lines.py` (Kokoro) then `voice/mix.py`: dialogue, music, -14 LUFS, `timeline.json`
2. `blender -b --python scene.py -- <outdir> 1600x900 16 0-263`: resumable, skips existing frames
3. `post.py <framesdir> <out.mp4>`: grade, logo, captions (absolute paths)
4. `compare.sh`, `board.py`: before/after video and emotion board

Cost on the M1: about 19 s per frame at 1600x900/16 samples when nothing else uses the GPU, 27-46 s when shared.
