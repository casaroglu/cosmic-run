# Winner Stays On (era battles) — handoff, 2026-12-16
Concept: one belt, warriors from caveman to AI drone; winner stays on; each fight scored with sourced numbers. Plan: FABLE_S1.md (4b = current script). Facts: facts.md (2 sources each).
Sample: winner_stays_on_sample_small.mp4 (55 s, 1280p copy). Full-res lives in ~/cizgi/era-01/out/ (gitignored size).
Build: ~/cizgi/era-01 (copy of sources in build/). Engine = hs-harlow cizgi engine + 16:9 + era costumes in engine/cast.js (fur, mail, plate, lamellar, coat, vest; hats kabuto/nasal/galea/steppe/hood/tricorn/ops/wild; weapons club/spear/bow/recurve/sword/katana/pilum/scutum/musket/rifle/shield; horse card with gallop).
Rebuild: work/voice.py (Kokoro bm_fable 0.94) -> work/mix.py (numpy SFX + bed) -> python tools/render.py . frames -> ./encode.sh (two-pass loudnorm -14).
Photos: Met 717707 arrowhead (PD), Met 32139 composite bow (PD, unused), Yale 5959 Dura scutum (CC0).
Open: channel name check, owner approval, remaining rungs 5-10 facts (Chaldiran, Nagashino, Hakata), machine-gunner vs infantryman decision.

## Full episode (started 2026-12-16)
- Owner: "Hangisi daha efektif olacaksa o sırayla yap ama uzun versiyon düzgün şekilde elimde olsun en sonunda".
- Ladder reworked after fact check: FABLE_S2_LADDER.md (knight REAL loss Legnica+Mohi, samurai NO CONTEST, arquebusier HYPOTHETICAL anchored Chaldiran + Molodi wagon fort, High Wood million = legend, diary ~99,500).
- Script: episode.json (Fable) -> engine ~/cizgi/era-ep1:
  - lib/wso.js = template engine (SHOT_TEMPLATES.md), lib/props3d.js = object cards
  - build_chapter.py (kokoro venv: ~/.cache/kokoro/venv/bin/python) -> chNN/{voice.wav,timeline.json,story.js,mix.wav}
  - render: cd chNN && ~/cizgi/.venv/bin/python tools/render.py . frames
  - ./encode_chapter.sh chNN ; ./final.sh -> out/winner_stays_on_ep1.mp4 (-14 LUFS)
- Full mp4 stays on disk (too big for git/phone); phone gets per-chapter previews under 30 MB.

## 2026-12-16 — Full episode + Shorts shipped
- Long: ~/cizgi/era-ep1/out/winner_stays_on_ep1.mp4 (17:20, −14.6 LUFS; not in git). Upload copy out/wso_ep1_upload.mp4 (crf 21).
- Shorts (build_short.py shorts.json sN, kokoro venv): s1 High Wood, s2 Hakata 1274, s3 drone, s4 Legnica/Mohi. Captions = script text aligned to Whisper timings; panel shots shown full-frame, character shots 4:3 crop.
- History Sketches schedule: s1 16 Dec 22:00 (c84jNxgmrAs), s2 17 Dec 16:00 (T-PuzwUSqEg), s3 17 Dec 22:00 (IU15OoI-rX4), s4 18 Dec 16:00 (UzVMBchsDOU). Covers in covers/.
- Upload path: Brave blocks fetch to localhost → split into 9 MB parts, file_upload each to a helper input, join with new File([...]) into Studio's input.
- Long video LIVE 2026-12-16: https://youtu.be/-1mg8Zj_sJo — title "10 Warriors From 10 Eras Fight for One Belt. Who Keeps It?", cover "THE WINNER ISN'T HERE" (Fable). All 4 Shorts have it as related video. Metadata: upload_meta.md.
