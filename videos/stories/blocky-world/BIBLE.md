# Toast & Pixi — series bible and production rules

Written 2026-11-25 after the first pilot was rejected ("the episode is nonsense").
Scripts and visual direction live in `scripts/`. Whoever builds an episode follows this file and the script
exactly; when a script and this file disagree, the script wins. Do not add story beats, characters,
props or jokes that are not in the script.

## 1. Why the first pilot failed (do not repeat)

| Problem in the pilot | Rule from now on |
| --- | --- |
| The rule ("no shadow") was shown after the joke | The premise is on screen, as readable text, before anything breaks it |
| Five ideas in 27 s (upside-down head, no shadow, shadow man, toaster, dinosaur) | One idea per Short. Everything in the episode is that idea getting bigger |
| A toaster in a donut shop, only there for the banner | Every prop is shown before it matters and belongs to the place |
| Pixi was in another room | One location per Short. A new location needs a 1 s wide shot first |
| Things happened without cause (shadow eaten, new shadows at the door) | Each beat is caused by the beat before it. Test: "because of that…", never "and then…" |
| Faces so close they were unreadable | Close-up = the head is at most 70% of the frame width |
| The ending was a new, unrelated threat | The ending is the consequence of the first choice, then the loop |

## 2. The story engine

Every Short is: **one rule → Toast breaks it → it escalates three times → twist → loop.**

1. **Hook (0–1.5 s):** a flash-forward of the biggest moment, with 2–4 words of text. No setup first.
2. **Premise (1.5–5 s):** the rule or the curse, as readable text in the scene, plus one spoken line.
3. **Escalation ×3:** each step is the same joke, bigger. Size, count or speed goes up visibly
   (a counter or label on screen helps).
4. **Pixi's one line:** she warns once before, and names what he did once after. She is always right.
5. **Fail screen:** TOASTED! (see 5).
6. **Twist (last 4 s):** one new piece of information that re-frames the rule (the small print,
   who wrote it, what it was protecting).
7. **Loop:** the last line is cut mid-word by the hook's threat, and the camera lands on the hook's exact picture: the last frame and the first frame must be the same composition (same camera, poses and props), so the replay is seamless. Build this as one shared pose object used by both the first and the last shot.

**Mute test:** the story must be understandable with the sound off. If a beat only works through
dialogue, redraw it as an action.

## 3. Characters (behaviour, not looks)

- **Toast** — confident, wrong, never malicious. He breaks rules because he thinks he found a loophole
  ("it's 2:59"). He never learns inside a Short; in long videos he learns one thing at the end.
- **Pixi** — calm, competent, short sentences, never shouts. She does not rescue Toast unless it costs
  her nothing. She is the audience's point of view.
- **Donutsaurus** — a pet. Wants food and affection. Never speaks. Sounds: squeak when small,
  `dino_laugh_oldman` when amused, burp after eating. He is never evil; he is heavy.
- **The Admin** — a giant blocky hand from above and a deep voice. Bureaucratic, bored, literal.
  He bans things. He is the boss of every place Toast works.

## 4. Camera vocabulary (use these names in scripts)

| Name | Meaning | Notes |
| --- | --- | --- |
| WIDE | Whole bodies and the set | Camera 7–9 m away. First shot of any new place |
| MED | Waist up, one or two characters | Default for dialogue |
| CU | Head is 60–70% of frame width | Never closer |
| CRASH | Snap from MED to CU in 6 frames, eyes pop, 0.3 s hold | Boing or sting. Max twice per Short |
| LOW | Camera at floor level looking up | For things that got big |
| TOP | Straight down | For holes, chases, patterns |
| INSERT | A prop or a sign fills the frame | Text must be readable for 1 s minimum |

- Minimum shot length 0.8 s (inserts 1.0 s). No shot with two new things in it.
- Captions sit at 65% height: keep faces, signs and counters out of that band.
- Characters face the camera at three-quarters. Nobody is filmed from behind while speaking.
- Vertical 1080×1920 for Shorts. Long videos are 1920×1080: the engine page hard-codes 1080×1920
  (`engine/index.html`), so add `meta.w` / `meta.h` support before the first long video.

## 5. Gag toolkit (exact behaviour)

| Gag | Picture | Sound | Limit |
| --- | --- | --- | --- |
| CRASH zoom | See camera table; `eyePop` 0→1 with spring, `headScale` 1.1, face `shock` | `boing` or `sting` | 2 per Short |
| Big laugh | Body leans back, bounces each syllable; white speech bubble with pink "HA" added per syllable | one laugh from `sfx_lib` (rotate) | 2 per Short |
| Fail screen | Freeze 4 frames on impact, shake, picture drops to 35% saturation, banner **TOASTED!** slams in at full width, holds 1.2 s | `crash` + `stamp` | once per Short, always the same look |
| Ban stamp | Red rounded rectangle, white text "BANNED: <THING>", rotated −8°, slams like the banner at 60% width | `stamp` | Admin episodes only |
| Counter | Top of frame, yellow number with dark outline, pops on every change | `tick` on change | when something grows or multiplies |
| Rule card | The rule is a physical sign in the set; INSERT on it; red key words | `ding` | every Night Shift |
| Grow | Scale with squash and stretch over 8 frames, overshoot 15% | `boing` | — |
| Ragdoll | Flight arc, limbs flail, impact freeze, then `burst` break-apart, later spring back | `impact`, `thud` per bounce | once per Short unless the script is about falling |
| Flat Toast | After being sat on: body scaled to 8% height, peels up and wobbles | `pop` | — |

Sound rules: never whoosh, swish, zip or riser. Laughs and burps only from `sfx_lib/library.json`.
Voices: Toast `am_liam` +5 st · Pixi `af_bella` 0.95 · The Admin `bm_george` −4 st with reverb.

## 6. New rig features the scripts need

| Feature | Used in | Note |
| --- | --- | --- |
| Donutsaurus at any scale (0.35 "puppy" to 2.5) | S1, long N1 | Root scale; ceiling contact at 2.2 |
| Extra arms on Toast (up to ~30) | S2 | Clone the arm group around the torso at seeded angles; each gets its own phase |
| Vacuum eating (props fly into the mouth along a curve) | S1, S4 | — |
| Saturation drop for the fail screen | all | `grade.uSat` 0.35 |
| Hide Toast's mouth / legs | S3 | A face with no mouth; hide leg groups |
| Mini-Toast donut disguise (donut with Toast's eyes, legs pop out) | S4 | — |
| Staircase set, elevator box | S5 | 8 steps, 0.35 m each |
| Several Toasts at once | long N2 | `makeToast` called up to 8 times |
| Eyes in the dark (2D overlay on black) | long N3 | — |
| Burnt Donutsaurus (dark chocolate icing, red eyes) | long N4, N7 | recolour |

## 7. Production order for each episode

1. Read the script. List its props, sets and rig features. Build only those.
2. Voice: `lines` from the script, exactly as written. Generate, get word timings.
3. Block every shot from the script's table with stills first. Compare each still with its row:
   camera name, who is in frame, what text is readable.
4. Run the mute test on a contact sheet: can someone tell the story from the stills alone?
5. Sound from the script's Sound column. Then render, finish, check sync, small copy.
6. Do not send it as final before the stills match the script row by row.

## 8. Scripts

- `scripts/SHORTS.md` — five Shorts, ready to build, in this order: S1 (rewritten pilot), S3, S5, S2, S4.
- `scripts/SHORTS-2_trending.md` — six trend Shorts (T1 6-7, T2 "Why would I deceive you?", T3 home café, T4 de-influencing, T5 launch-day game parody, T6 Zubbit blind boxes). New loop ending: finished line → boom → "Fu—". Holds the shared ZUBBIT collectible design.
- `scripts/LONG-01_7-nights.md` — first long video.
- Later: the "Wrong Server" crossover worlds (Snap City, Cubelands, Cape City, Turbo City, Drop Island)
  use the same story engine; each world's physics rule replaces the written rule.

- `scripts/LONG-02_wrong-servers.md` — long video 2 (user story, 2026-11-25): Cape City snap, Cubelands Fuse Box, Turbo City, pause menu "Return to My Universe". Parody worlds only; new character designs inside. Plus three more long outlines (Drop Island, tycoon, obby).
- `scripts/LONG-03_zubbit-drop.md` — long video 3, "I Queued All Night for a $9,999 Mystery Box": the Zubbit craze (all-night line, reseller Flip, fake `ZUBBLT`, the ticker, craze over at 3 AM). Uses the shared ZUBBIT design from `SHORTS-2_trending.md`.
- `scripts/LONG-04_13-years-no-disc.md` — long video 4, "I Waited 13 Years for This Game": launch day of MEGA DONUT HEIST 2 (same game as Short T5) on the Turbo City server; patch bar, `IS IT READY YET?` button, workshop under the map.
- `scripts/TIPS-1_series.md` — tips series "Don't Be Toast" (2026-11-29): Toast does it wrong, TOASTED!, Pixi's three numbered step cards, loop. Six Roblox-tips Shorts (free Robux scam, 2-Step Verification, steal-an-egg route, quiet server, tycoon rebirth, obby first) and the long outline "Roblox Beginner Mistakes". Real names spoken only; on screen our parodies (`SNATCH-A-YOLK`, `DONUT TYCOON`, Freebie).

## Staging guard (no clipping)
Characters standing side by side must never pass into each other. Every scene wraps its character rigs with `solid(...)` from `long-02/common/staging.js` and calls `unclip([...rigs])` once per frame after all `pose()` calls; it pushes visible, grounded rigs apart so no two centres are closer than their footprints plus a gap (Pixi's board moves with her). Leave out rigs that touch on purpose (carried, eaten, hugging) with `skip`, or hold one in place with `pinned`.

## Shorts publishing rules (from the user's reference, 2026-11-29)
Production:
- First frame = Toast's face large (head 60-70% of width), already reacting, with the hook title written on top from frame 0. The loop's last frame is this same picture.
- No "subscribe" ask anywhere in a Short. At the end, ask for a ONE-WORD comment, spoken and shown big on screen (e.g. COMMENT "EGG").
- Every video must be something only this channel would make (our cast, a new story each time) — never mass-produced near-copies.
Upload (Studio, desktop):
- Title: max 50 characters, the first words carry the idea, one CAPS word when it fits, no hashtags in the title.
- Covers: since 2026-11-30 no custom covers on Shorts (user decision; the daily thumbnail limit kept blocking them). The face-first first frame does the job of the cover.
- Story Shorts live on the feed: a short description is enough. Tips/tutorial Shorts live on search: fill description and tags.
- Set "Related video" to a ToastBlox long video.
- Altered/synthetic content: answer honestly; our cartoons are not realistic, so "No".
- Schedule (never publish instantly), always at the same time of day.
After 48 h: check "stayed to watch" (target 75%+), average view duration vs length, and the second where the retention curve drops; fix that spot in the next Short. Never delete a Short that stalled.
