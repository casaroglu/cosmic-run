# 02 Constantinople 1453 (finished 2026-12-26, 93 s; waiting for the user to watch it, not uploaded)
- Working folder: `~/cizgi/battles/constantinople/`. Script `work/script.py` (27 timed lines), facts `facts.md`.
- Scenes: `work/film2.py` (uses `film.py`, `lib.py`). Maps: `worlds.py` (city, wall), `region.py` (eastern Mediterranean, real coastline).
- Steps: `queue.sh` (voices, waits while another model job runs) -> `voice/align.py` -> music (`song.json`) -> `work/render.sh` -> `snd2.py MUSIC` (chatterbox venv) -> `mux.sh`.
- `eng.c` terrain is now threaded with a max-height grid: about 6x faster than the Towton version, and cleaner edges.
- Only one voice/music model at a time: the Mac has 16 GB and stalls with two.
- Voice: after `align.py` run `voice/pause.py` once (adds .5 s before "So is the second"). `pins` in `script.py` tie scene moments to spoken words.
- Music: `gen_song_lowmem.py` with `song_1453.json`; the shared `gen_song.py` ran out of memory three times. Used `mehter_1453.mp3` (seed 1453).
- Checks: `work/qa.py` (freeze, black, jumps), `work/camjump.py`, `work/sweep.py`, `work/capcheck.py` (captions vs audio), `work/muscheck.py` (gaps in music).
- Full quality: `~/cizgi/battles/constantinople/Constantinople_1453_EN.mp4` (99 MB, not in git).
