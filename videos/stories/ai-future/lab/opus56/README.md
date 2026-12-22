# Opus 5.6 character lab: the 2031 scam call, rebuilt in code

An 11 s remake of the scam-call shot from "I Asked Claude". Everything is procedural (Blender/Cycles, numpy); no downloaded models, no generated video.
Working copy and rendered frames: `~/cizgi/opus56-lab/` (scripts expect that path).

1. `voice/lines.py` (Kokoro) then `voice/mix.py`: dialogue, music, -14 LUFS, `timeline.json`
2. `blender -b --python scene.py -- <outdir> 1600x900 16 0-263`: resumable, skips existing frames
3. `post.py <framesdir> <out.mp4>`: grade, logo, captions (absolute paths)
4. `compare.sh`, `board.py`: before/after video and emotion board

Cost on the M1: about 19 s per frame at 1600x900/16 samples when nothing else uses the GPU, 27-46 s when shared.

## Fast mode (2026-12-22)
`LITE=1 ENG=EEVEE blender -b -P scene.py -- fast 1920x1080 12 0-263` = sculpted lock hair + EEVEE.

| setup (same frames, M1) | s/frame |
|---|---|
| Cycles 1600x900, 16 spp, hair strands | 15.2 |
| Cycles, sculpted hair | 14.8 |
| Cycles 1280x720, 8 spp | 7.0 |
| EEVEE 1920x1080, 12 spp, sculpted hair | 3.3-3.5 (GPU mostly free), 7+ when other jobs run |

- Hair strands are not the cost; path-traced light is. Full 264-frame scene took 22.7 min on a shared GPU.
- EEVEE needs: raytracing off, small lights without shadows, teeth without SSS/coat, brow radius x1.9.
- The rendered `fast/` frames predate the teeth/brow fix (see `fast_fix_stills.jpg`).
