# HANDOFF: money channel "Trimline" (2026-12-16, night)

State: research done, channel picked (Fable v2), 60 s cold-open sample for ep01 Lituya Bay rendered and committed. Nothing uploaded, no channel created.
Read first: RAPOR.md (Turkish summary for the user), RESEARCH.md (evidence A-G), FABLE_PLAN.md (v2 plan + 12 titles), ep01-lituya/facts.md.

Waiting on the user: approve look + voice, channel name (Trimline / Run-Up / Earth, Minute by Minute), user creates the channel, first topic (Lituya vs 1859 solar storm).

Rebuild the sample:
1. dem/: terrain tiles (AWS terrarium z12, x480-485 y1217-1221) -> lituya_dem.npy; OSM coastline coast.json -> water.npy; albedo.png + H_render.npy
   (the inline scripts that made these are in the session transcript; port them into tools/ before ep02).
2. blender -b -P ../tools/terrain_fly.py -- dem work/fly --frames 240 --sun 6 --path "250,1150,1000;650,840,750;820,720,700" --look "750,700;980,560"
3. ~/.cache/lineart/venv/bin/python -I ../tools/parallax.py img/usgs_lituya1958.jpg work/photo.mp4 --sec 4.2 --dx 0.03 --zoom 0.16 --fy 0.35   (aerial: --sec 9.5 --dx -0.04 --zoom -0.12 --z0 0.14 --fy 0.45)
4. ~/.cache/lineart/venv/bin/python scenes.py map|xsec|map2 work/X.mp4 SEC  (9.8 / 17.1 / 13.7)
5. voice: Kokoro bm_fable speed 0.92 from lines.json -> audio/voice.wav + timeline.json; bed: audio/bed.wav (numpy drone + rumble)
6. ./ep01-lituya/compose.sh (ffmpeg here has no drawtext: text = PNG overlays work/ov_*.png)

Todo before the full episode: Gilbert Inlet arm missing in the water mask; real music (ACE-Step); bigger USGS photos (ScienceBase, NOAA NCEI, check rights per image);
verify boat anchorages; two-pass loudnorm to -14 LUFS; credit OSM (ODbL) + terrain tile sources in the description.
