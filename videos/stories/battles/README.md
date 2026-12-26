# Battles series (English, 9:16)
Real battles on a moving 3D map: what happened, then why it mattered. Source engine: the user's `savas-videolari.zip` (`source-tr/`), ported to macOS.
- **Voices:** Chatterbox cloned from Kokoro timbres. af_heart asks, bm_fable narrates.
- **Music:** generated locally with ACE-Step, in the style of the winning side (Towton: medieval English march; Ottoman battles: mehter, see `mehter_deneme.mp3`). Original melodies only.
- **Facts:** `facts.md` per battle, two sources per claim. Single-source stories get an on-screen note.
- **Pipeline:** `script.py` -> `voice/gen.py` (chatterbox venv) -> `voice/align.py` (kokoro venv) -> `worlds.py` + `film_en.py` (lineart venv) -> `snd_en.py` (chatterbox venv). `timeline.py` fits every scene to the voice. Compile first: `cc -O3 -mcpu=native -ffast-math -shared -fPIC eng.c -o eng.so -lm`. `work/` needs links to `source-tr/fonts` and `source-tr/01-towton/wa`.
- Full-size video: `~/cizgi/battles/towton/Towton_1461_EN.mp4`. Scheduled on History Sketches for 2026-12-27 16:00: https://youtube.com/shorts/fg8zV4H3_Zs (see `01-towton/UPLOAD.md`).
