# History Sketches VS #01: Europe VS East Asia (pilot of the "X VS Y" format)

16:9, 1920x1080, 30 fps, on twos; 3:00. Collage-map style on the Chip Wars engine in landscape mode (`../../chipwar/_shorts/engine.py`, `CW_ORIENT=h`).

- **Rounds**: `rounds.py` is the single source of truth (lines, on-screen facts, winner, props). `python3 rounds.py` writes `work/lines.json` + `work/index.json`.
- **Voice**: `~/.cache/kokoro/venv/bin/python ../../chipwar/_shorts/gen_voice.py .` (Q = af_heart, A = bm_fable fast; `["pause", s]` entries are silent beats).
- **Beat bed**: `~/cizgi/.venv/bin/python work/gen_beat.py` (synthesized kick/snare/hats/bass/plucks, 108 bpm; mixed at -22 dB under the voice).
- **Animation**: `render.py` (`sheet [frames]`, `video`, `chapters`). Europe is painted yellow, East Asia teal (`stills.PAINT_COLOR`). The scoreboard strip sits outside the content margin by design.
- **Facts**: `FACTS.md` (2+ sources per claim; dropped rounds listed). Script: `SCRIPT.md`. YouTube text: `YOUTUBE.md`.
- No burned-in subtitles. Text appears silently; soft object slaps only; no whoosh. No real people drawn; no logos; no film clips.

## Short cuts (not rendered yet)
Hook-first: each cut opens on its punchline frame for ~1.5 s, then jumps back to the round start.

| # | Name | In → out | Length | Hook frame |
|---|---|---|---|---|
| 1 | "Gutenberg was 400 years late" (Printing + Steam) | 0:28 → 0:54 | 26 s | 0:39 "400 years early" |
| 2 | "Marco Polo didn't bring pasta" (Noodles + Porcelain) | 1:53 → 2:19 | 26 s | 2:04 DRAW / "Marco Polo: not guilty" |
| 3 | "Who blew it up first?" (Gunpowder + Telescope + Compass) | 0:54 → 1:30 | 36 s | 1:03 "+1 · 1044" |
| 4 | "Biggest empire ever?" (Empire + Walls + Final score) | 2:19 → 3:00 | 41 s | 2:28 "Split decision" |
