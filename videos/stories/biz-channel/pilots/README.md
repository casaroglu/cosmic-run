# Discipline channel: 5 pilot Shorts (2026-12-02)

Scripts 1, 3, 4, 7, 8 from `videos/stories/FABLE_GROWTH_ADVICE_2026-12-02.md` Part B, in the three launch styles.
Output: `videos/out/biz-channel/pilots/<nn-slug>/video.mp4` (1080x1920, 30 fps, not uploaded). Channel has no name yet.

| # | Folder | Style | Voice | Length | Title idea | Hidden ~1 s line |
|---|---|---|---|---|---|---|
| 1 | `01-ninety-six` | notification stack | none (one soft tick per card) | 17.4 s | You picked up your phone 96 times | Distance beats willpower. |
| 3 | `03-weeks` | life grid | none (soft notes while it fills) | 17.6 s | Every square is one week | One week. One thing. |
| 4 | `04-shoes` | stick figure | 2 lines, bm_lewis | 18.0 s | Shoes on. Five minutes. | Shoes first. Feelings later. |
| 7 | `07-four-hours` | progress bar | none (one soft note per segment) | 17.8 s | The 15 minutes you keep for last | First 15 minutes. Not the last. |
| 8 | `08-if-then` | stick figure | 1 line, bm_lewis | 17.9 s | "I'll try" is not a plan | Tie it to something you already do. |

Rules kept: palette only (Ink, Paper, Charcoal, Ember, Steel); hook on screen at 0.0 s and frame 0 is the cover;
last 0.4 s cross-fades (picture and sound) into frame 0 so it loops; no whoosh/swish/zip/riser; no sound on text;
original UI (no real OS/app look); all numbers are props about a fictional "you"; the weeks grid is labelled
"about 80 years" as an illustration. bm_lewis is the voice of the earlier `m01-go-anyway` sample; no voice is cast
for this channel yet.

## Build

Engine: `_pilot/` (time-based composer on top of `../_engine/lib.js`; the shared `_engine` is untouched).

```bash
videos/stories/biz-channel/pilots/_pilot/build.sh 01-ninety-six
```

`build.sh` = Kokoro VO if `vo.json` exists → frames (`render.mjs`) → mix (`mix.py`, bed from `meta.json`) →
mp4 in `videos/out/...` → `render/sheet.jpg` contact sheet and `render/frame0.jpg` cover from the final mp4.
`_pilot/stills.sh <slug> 0,3.5,9` renders canvas stills side by side for quick checks.
