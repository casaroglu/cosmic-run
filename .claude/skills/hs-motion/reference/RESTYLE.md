# DISABLED 2026-12-14: the user said no paid generation. Kept only as a record; do not run.

# AI restyle pass (fal) — model notes

Prices checked 2026-12-13 with fal get_pricing (list price, USD):
| endpoint | rate | input rules | use |
|---|---|---|---|
| `fal-ai/kling-video/o3/pro/video-to-video/edit` | $0.14 / s of output | `video_url` mp4 3-15 s, ≥720 px, 23-60 fps; `prompt` (≤2500 chars, refer to the clip as @Video1); `keep_audio` false; optional `image_urls` style refs (@Image1) and `elements` (character sheets) | default: true edit, keeps motion; p50 ≈ 7 min per job |
| `alibaba/happy-wan/edit-video` | $0.025 / s, input AND output seconds billed (≈ $0.05 per shot second) | `video_url` (Video 1), `prompt`, `resolution` 1080p, `audio` false, `reference_image_urls` | cheap alternative; output follows source length |
| `minimax/h3-max/reference-to-video` | $0.05 / s | reference_video_urls (2-15 s), new generation guided by the clip | fallback when edits drift |

Budget: a 60 s Short ≈ $8.4 with Kling O3, ≈ $3 with HappyWan. Shots must be 3-15 s for Kling (merge short shots or pad).
Status: neither model tested on our renders yet (account had no credits on 2026-12-13). First run: test both on one
5 s shot, pick by eye, write the winner here as the default.

Prompt pattern (restyle_jobs.py builds it):
"Restyle @Video1 into <style_prompt>. Keep exactly the same camera move, framing, timing, character poses, eye and mouth
movements. <shot look>. No text, no captions, no logos."
Keep the same seed / style reference image for every shot of an episode so the characters stay the same person.
For identity across shots, pass one approved restyled frame of each character as `image_urls`/`elements` (Kling) or
`reference_image_urls` (HappyWan).
