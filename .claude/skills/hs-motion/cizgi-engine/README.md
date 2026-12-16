Patched cizgi-short engine files (2026-12-14), copy over a new ~/cizgi/<project>/engine/:
- engine.js: cardboard thickness (10 flat-colour slices behind each card, `thick` option), cards turn 0.28 rad off the camera (`turn` per actor), inner bevel shading on the card texture, `candle` light preset, `E.lips(f, rhubarbCues, t0)`.
- cast.js: `brodie` helmet, `st.tear`, `st.vis` = Rhubarb viseme (A-H, X) mouth shapes.
- story.js: EP01 truce test (Rhubarb cues embedded as TOMMY_LINE).
Rhubarb: arch -x86_64 ~/cosmic-run/vendor/rhubarb/Rhubarb-Lip-Sync-1.14.0-macOS/rhubarb -f json -d line.txt line.wav -o vis.json
- finish.py (2026-12-16): after encode, runs `scripts/av_check.py` = audio/visual sync check on the final mp4
  (faster-whisper small.en in the Kokoro venv + Apple Vision OCR via `scripts/ocr_frames.swift`, both local/free).
  Copy over ~/cizgi/<project>/tools/finish.py. Env: AV_CHECK=0 skips it, AV_MUST="Harlow,monkey" = words that must be spoken.
