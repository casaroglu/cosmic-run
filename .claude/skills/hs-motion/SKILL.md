---
name: hs-motion
description: History Sketches animated Shorts with moving Pixar-style characters. Pipeline - research agent (2 sources per fact), writer agent (episode.json), Kokoro voice, director agent (shots.json), Blender renders the acting with lip-sync (Rhubarb), an AI video pass on fal restyles each shot to Pixar quality, story-video adds captions/logo/loop/CTA. Use for any new History Sketches episode, "hareketli karakter", "Pixar tarzı", or when the user names hs-motion.
---

# hs-motion

Goal: a ~60 s vertical Short where characters really move, talk (lip-sync) and feel, at the lowest token cost.
**Scripts do the work; agents get small inputs and return short answers; the main session only routes.**

Paths: skill `S=~/cosmic-run/.claude/skills/hs-motion`, episode `EP=videos/stories/doodle-history/<NN-slug>`,
output `OUT=videos/out/doodle-history/<NN-slug>`. Topic list: `videos/stories/doodle-history/TOPICS_human_nature.md`.

## Pipeline (one line per step; stop at the two user gates)
1. **Research** → Agent `hs-researcher`: "Topic: …. Takeaway the user wants: …. Folder: EP". Returns facts.md (2 sources per row).
2. **Script** → Agent `hs-writer`: "Folder: EP". Returns episode.json (hook first, "So, …" takeaway, CTA, loop line).
3. **Voice** → `bash $S/scripts/voice.sh EP OUT` (Kokoro, ~20 s). Writes timeline + `timeline_brief.txt`. Target 55-65 s.
   **USER GATE 1:** send hook, takeaway and the brief's line list (text only, no files). Wait for OK.
4. **Shots** → Agent `hs-director`: "Folder: EP". Returns shots.json. Then `python3 $S/scripts/plan.py EP OUT` (lip-sync cues).
5. **Look check (cheap)** → `bash $S/scripts/render_shots.sh OUT --stills` (one half-res still per shot, ~10 s each) and
   look at `OUT/stills_sheet.jpg` yourself (one image). Fix shots.json, re-run plan + stills for the bad shots only (`--only s03,s07`).
6. **Render** → `bash $S/scripts/render_shots.sh OUT` (run in background; ~6 s per frame on the M1 at full res → ~15 min per 10 s).
7. **AI restyle (paid, fal)** → `python3 $S/scripts/restyle_jobs.py EP OUT` prints one JSON line per shot. For each line:
   `upload_file(prepare_upload, file_name, file_size)` → `curl --upload-file FILE "<upload_url>"` → collect URLs, then ONE
   `submit_jobs` with all shots (endpoint in `reference/RESTYLE.md`, input: video URL + prompt), ONE `wait_for_jobs`,
   then download each output to `OUT/shots/<id>_styled.mp4` (`curl -sL -o`). Cost ≈ shot seconds × rate in RESTYLE.md;
   say the total before submitting. Skip this step only if the user says "no AI pass".
8. **Compose** → `python3 $S/scripts/compose.py EP OUT` then
   `bash ~/cosmic-run/.claude/skills/story-video/scripts/make_video.sh EP/episode_motion.json OUT`.
9. **QA** → `bash $S/scripts/qa.sh OUT` then Agent `hs-qa` with: sheet path + the qa.sh line + script lines. Fix max 3 issues
   (re-render/re-style only those shots), max 2 rounds.
10. **Deliver** → **USER GATE 2:** SendUserFile video + cover. Commit EP (json/md only; `videos/out` is gitignored), push.
    Upload to YouTube only when the user asks.

If an `hs-*` agent type is not available (agents load at session start), use Agent `general-purpose` with
`model: sonnet` and the prompt "Act as the agent defined in ~/cosmic-run/.claude/agents/hs-X.md (read it first) …".

## Token rules
- Never read Blender logs or full JSON back into the main context; read only the printed summary lines.
- Agents get file paths, not file contents. Agents never read code.
- Look at images only as sheets (≤ 1300 px wide), never frame by frame.
- When stuck after 2 attempts on the same problem (bad look, model refuses, sync off): ask a Fable subagent
  (Agent model `fable`) with the sheet path and a 5-line description, then follow its advice.

## User rules carried over (all History Sketches Shorts)
Hook/payoff in the first 1.5 s; one big centred word caption; no tick sounds, no whoosh/swish/riser SFX; loop + hidden
key text in the last second; CTA "Follow History Sketches"; corner logo; −14 LUFS; years read naturally; no filler words;
fictional stand-ins for real people (no likeness); "So, …" everyday takeaway before the CTA; short sample before any long
render; ask before spending money beyond the agreed per-video budget.

## Files
- `scripts/blender/charlib.py` character builder + acting helpers; `scripts/blender/shot.py` sets, camera, render.
- `reference/DIRECTOR.md` vocabulary for the director agent; `reference/RESTYLE.md` model choice, prices, prompt notes.
- `reference/episode_template.json` fixed episode fields. Agents: `~/cosmic-run/.claude/agents/hs-*.md`.
- Rhubarb lip-sync binary: `~/cosmic-run/vendor/rhubarb/…/rhubarb`. Reference repos (ideas only): `~/cosmic-run/vendor/`.
