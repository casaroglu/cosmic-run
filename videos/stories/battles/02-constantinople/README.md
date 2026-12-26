# 02 Constantinople 1453 (approved 2026-12-26, in production)
- Working folder: `~/cizgi/battles/constantinople/`. Script `work/script.py` (27 timed lines), facts `facts.md`.
- Scenes: `work/film2.py` (uses `film.py`, `lib.py`). Maps: `worlds.py` (city, wall), `region.py` (eastern Mediterranean, real coastline).
- Steps: `queue.sh` (voices, waits while another model job runs) -> `voice/align.py` -> music (`song.json`) -> `work/render.sh` -> `snd2.py MUSIC` (chatterbox venv) -> `mux.sh`.
- `eng.c` terrain is now threaded with a max-height grid: about 6x faster than the Towton version, and cleaner edges.
- Only one voice/music model at a time: the Mac has 16 GB and stalls with two.
