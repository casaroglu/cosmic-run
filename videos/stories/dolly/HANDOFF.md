# Dolly series — HANDOFF

Faceless English Shorts: an original, unbranded fashion doll ("Dolly": freckles, crooked nose,
frizzy platinum hair, purple under-eyes) living relatable daily-life / AI / dating moments.
Never write "Barbie" in any prompt (Gemini refuses it, and it is Mattel IP).

## Pipeline (free, user chose Veo-only on 2026-12-13)
1. Still per shot: Gemini (Brave, Claude in Chrome) → new chat → attach
   `01-front-camera/frames/f1_scrolling.jpg` as character reference →
   `still_prefix + shot.still + still_suffix` from `episodes.json`.
   Save to `<id>-<slug>/frames/s1.jpg s2.jpg s3.jpg`.
2. Clip per shot: Gemini new chat → attach the still → `motion_prefix + shot.motion + motion_suffix`.
   Veo ≈ 2 min, 10 s 720x1280 with sound. Save to `<id>-<slug>/clips/s1.mp4 …`.
   Veo has a low DAILY quota → produce as many as allowed, continue next day.
3. Build: `tools/venv-ace/bin/python videos/stories/dolly/build_episode.py <id>`
   → cuts still moments (keeps 0.6 s of any pause), caps shots at 7/7/8 s,
   overlays caption, end caption and phone-notification bubbles (`ui`).

## Status (updated 2026-12-13 ~09:50)
| ep | slug | stills | clips | built |
|---|---|---|---|---|
| 01 | front-camera | ✅ | ✅ | ✅ 18.2 s |
| 02 | chatgpt-likes-me | ✅ | ✅ | ✅ 22 s (sent) |
| 03 | please-thank-you-ai | ✅ | ✅ | ✅ 22 s (sent) |
| 04 | siri-when-i-need-her | ✅ | ✅ | ✅ 20.5 s (sent) |
| 05 | we-need-to-talk | ✅ | ✅ | ✅ 22 s (sent) |
| 06 | fake-account | ✅ | 0/3 | – |
| 07 | five-minutes-away | ✅ | 0/3 | – |
| 08 | not-checking | ✅ | 0/3 | – |
| 09–17 | see episodes.json | – | – | – |

## Notes
- Quotas seen (Gemini Pro): Veo = 3 clips on 12-12, then only 1 on 12-13 before
  "video limit". Image gen hit its limit on 12-13 after ~7 images ("resets 03:31").
  Realistic free pace: ~3 clips + a handful of stills per day → ~1 episode/day.
- Next step: ep04 s2/s3 stills (Siri car), then ep02 clips s2/s3 when Veo resets.
- Still prompts for ep04–17 can be regenerated with the python one-liner pattern
  (still_prefix on s1 with f1 reference attached; later shots in the same chat).
- Captions are overlaid by code; never ask Veo/Gemini for text.
- Signature ending idea (not yet built): Dolly raises one eyebrow at camera.
- 2026-12-13 ~02:5x tick: gemini.google.com/usage shows ONE shared Pro budget
  (images + Veo + chat): current 100% used, resets 03:31; weekly limit 9% used,
  resets 15 Dec 15:31. Nothing produced this tick.
- Budget math (one shared 5-hour Pro window): Veo clip ≈ 14%, image ≈ 3%.
  → per window ≈ 7 clips OR ~30 images. Weekly cap was 14% after ~1.5 windows.
- 04:45 tick: window 96% used, resets 08:31. Next: Veo clips for ep04, 05, 06.
- Download gotcha: the "Tam boyutlu resmi indir" button sometimes silently
  does nothing (esp. older images); scroll the image into view, hover, click the
  icon by coordinate. grab.sh only takes files modified <3 min ago (an old lion
  sprite sheet was once picked up by mistake; restored to ~/Downloads).
- 09:50 tick: Veo has its OWN cap: "video limit" after 6 clips in the 08:31 window
  even though shared usage was only 86%. Shared usage now 93%, resets 13:31;
  weekly 19% (resets 15 Dec 15:31). Next: Veo for ep06 + ep07, then stills ep08+.
- 10:15 tick: made ep08 stills. Shared usage 98%, resets 13:31. Next tick after 13:31: Veo ep06, ep07, ep08 (~6 clips cap), then stills ep09+.
- 10:51 tick: skipped (usage 98%, resets 13:31).

## Channels & publishing (2026-12-13)
- YouTube: @DollyUnbothered (ex Frequency Rooms, account cbasketches@, id UC119kDMUjki1RKyJ1AcQrMw). TikTok: @dollyunbothered (ex History Sketches).
- 1 upload/day per platform, no more. Title "Unbothered #NN: <situation>". Pinned comment "What should Dolly be unbothered by next?". AI label on.
- Every episode ends on the same deadpan Dolly look (signature clip, to be made with Veo and appended in build_episode.py).
- TODO: avatar + banner (Gemini), signature ending clip, then start daily uploads.

## PRIORITY for the next tick (user, 2026-12-13 11:35)
1. ep18 "2am-song-drop" (crazy episode, CRAZY_IDEAS.md #1) FIRST: 3 stills (s1 with f1_scrolling.jpg as reference, s2/s3 same chat), send a still sheet to the user, then the 3 Veo clips, then build (makes dolly18.mp4 for YouTube with audio/drop_track.wav + dolly18_tiktok.mp4 with a silent shot 2 for the trending sound "Manifest - Tralala" added in TikTok).
   - Shot 2 Veo prompt must ask for very fast, frantic dancing and disco light strobes; build speeds it up 1.8x and mutes it.
2. Then the brand assets: Gemini avatar (Dolly deadpan face close-up, square) and banner (2048x1152, safe area centre 1235x338) for YouTube @DollyUnbothered and TikTok; signature ending clip (Dolly deadpan stare, slow blink, ~1.5 s) appended to every episode.
3. Then the normal queue: Veo for ep06, ep07, ep08; stills ep09+.
- 11:51 tick: skipped (usage 98%, resets 13:31).
- 12:57 tick: skipped (usage still full, resets 13:31).
- 15:25 tick: usage 0% (resets 18:31 window not started), weekly 19%. Starting ep18 stills.
- 15:49 tick: Chrome extension connection lost (computer asleep?) before the ep18 s1 upload; nothing generated. Usage was 0%; retry next tick.
- 15:54: ep18 stills s1-s3 done (sheet sent).
- 16:01: ep18 clips + build done, sent (both variants; music volume now 0.5 via music.volume). Usage 49% (resets 18:31), weekly 21%. Next: ep06 clips.
- 16:14: ep06 clips s1,s2 saved; s3 refused by Veo cap ("I can create more videos as soon as your limit resets") after 5 clips this window. ep09 + ep10 stills done (sheet sent). Usage ~92%, resets 18:31; weekly 23% (resets 15 Dec 15:31).
  NEXT tick after 18:31: ep06 s3 clip -> build ep06; then ep07, ep08 clips; then stills ep11+; brand assets.
- 16:29: user approved the ACE-Step drop track (drop_track.wav, seed 314 file 68376b9b) for ep18 YouTube copy.
- 16:31: USER REMINDER: profile picture + banner for Dolly Unbothered (YouTube @DollyUnbothered + TikTok avatar) are REQUIRED. Do them FIRST in the 18:31 window (before ep06 s3 clip): 3-4 avatar options (deadpan face close-up, square, readable at small size) + 2 banner options (2048x1152, keep all key content in centre 1235x338 safe area, Dolly + "Dolly Unbothered" text added by code, not Gemini). Send option sheet to user, user picks, then upload via Studio/TikTok.
- 16:51 tick: skipped (usage ~92%, Veo capped; resets 18:31).
- 17:51 tick: skipped (window resets 18:31).

## PAUSED (user, 2026-12-13 17:57)
User asked to pause all new video + still generation. Cron 8977c5d7 deleted. Do NOT restart production until the user says so. Pending when resumed: avatar+banner first, ep06 s3 clip, ep07/08 clips, stills ep11+. New script ideas: SCENARIOS_v2.md.
- 18:01: user picked SCENARIOS_v2 #5,#3,#2,#1 -> queued as ep19 any-boyfriend, ep20 secret-santa (VO audio/i_love_it.wav ready), ep21 nonchalant, ep22 no-attachment. When production resumes: after avatar/banner and ep06 s3, do ep19+ep20 BEFORE ep11-17 (Christmas topics must post before 25 Dec), then ep21, ep22.

## RESUMED (user, 2026-12-13 ~19:00)
User said "Restart now". New cron 8704d279 (hourly :35, first run ~19:51). Order: avatar+banner options -> ep06 s3 + build -> ep19, ep20 -> ep07-10 clips -> ep11-17 -> ep21, ep22. Gemini window last noted reset 18:31; weekly cap resets 15 Dec 15:31.
- 19:51 tick: usage was 78% at start (used elsewhere), window resets 23:31, weekly 28% (resets 15 Dec 15:31).
  - Brand: brand/avatar_grid_a.jpg + avatar_grid_b.jpg (2x2 Gemini grids) -> 8 crops avatar_A1..B4.png (800px); banner_raw_a/b.jpg -> banner_A.jpg / banner_B.jpg (2048x1152, title "Dolly Unbothered" + "new episode every day" in Arial Rounded, inside safe area). Script brand/scripts/make_brand.py. Option sheet brand/brand_options.jpg SENT to user; WAITING for their pick (one avatar + one banner), then upload to YT @DollyUnbothered + TikTok avatar.
  - ep19 stills s1-s3 done (md5 distinct, sheet frames/sheet.jpg). Usage ~99% after that -> stopped. Next window: ep06 s3 clip + build, then ep19 clips s1-s3.
- 20:45: user picked avatar B1 + banner A. Uploaded: YouTube @DollyUnbothered banner + profile picture (published, verified on channel page); TikTok @dollyunbothered profile photo (JPEG brand/final_avatar.jpg; first PNG save silently did not stick, JPEG retry worked; verified). Brand task DONE.

## 2026-12-13 ~21:40 — FIRST UPLOADS DONE (cadence: 1 per 36 h each platform)
| Ep | YouTube | TikTok |
|---|---|---|
| 01 Front camera | LIVE 13 Dec 20:55 shorts/lmIEinnx9YM, comment pinned | LIVE 13 Dec 20:51 (video/7718847673880612117), comment posted (web can't pin → pin from phone app) |
| 02 AI likes me | sched 15 Dec 06:00 shorts/_AT7a2vvSAM | sched 15 Dec 06:00 |
| 03 Please/thank you AI | sched 16 Dec 18:00 shorts/FIYnKIB_7FA | sched 16 Dec 18:00 |
| 04 Phone assistant | sched 18 Dec 06:00 | sched 18 Dec 06:00 |
| 05 We need to talk | sched 19 Dec 18:00 | sched 19 Dec 18:00 |
- Times are TR (GMT+3) = 22:00 / 10:00 US ET. First gap ~33 h, rest 36 h.
- All: AI label on, not-for-kids (YT), title "Unbothered #NN: …".
- TODO each time one goes live: post + pin "What should Dolly be unbothered by next?" (YT Studio / TikTok phone app).
- NEXT slot: ep18 21 Dec 06:00 (TikTok copy dolly18_tiktok.mp4 → add trending sound in TikTok editor, needs phone/app), then 22 Dec 18:00…
- No custom Shorts covers yet; signature deadpan ending clip not built yet.

## Tick 2026-12-13 21:09 — Gemini usage 100% (resets 23:31; weekly 29%, resets 15 Dec 15:31). No production this tick. Avatar/banner already done → next: ep06 s3 clip + build.

## Tick 2026-12-13 21:50 — still 100% (resets 23:31; weekly 29%). Skipped. New Chrome tab group 926845506, tab 1987243996.
## Tick 2026-12-13 22:50 — still 100% (resets 23:31). Skipped.
## Tick 2026-12-13 23:50 → 00:30 (window reset 23:31)
- ep06 s3 clip + BUILD done (dolly06.mp4 22 s), sent.
- ep19 clips s1-s3 + BUILD done (dolly19.mp4 19 s), sent. Weak spot: shot 2 heads barely turn.
- ep20 stills s1-s3 done (s2 retried as a close-up; old wide version kept as s2_alt_wide.jpg; sheet frames/sheet.jpg). ep20 clips s1, s2 saved.
- Usage 97% (resets 04:31; weekly 33%, resets 15 Dec 15:31). STOPPED.
- NEXT window: ep20 s3 clip → build ep20 (has "I love it." VO beat) → ep07/08 clips → ep09/10 clips → ep11-17 → ep21, ep22.
- NOTE: grab.sh does `cd ~/Downloads` → always pass an ABSOLUTE dest path. Build with tools/venv-ace/bin/python.

## PAUSED 2026-12-14 ~00:35 — user: take a break from video production for a few days (enough videos queued).
Cron 8704d279 deleted. Do NOT restart until the user says so.
Ready & unposted: ep06, ep18 (+ tiktok variant), ep19 (Christmas, must post before 25 Dec). Scheduled: ep02-05 through 19 Dec.
When resumed: ep20 s3 clip + build (Christmas, before 25 Dec!) → ep07/08, ep09/10 clips → ep11-17 → ep21, ep22.

## RESUMED 2026-12-17 — user: continue production + make a Wearwell app ad
- Gemini usage 17 Dec 13:10: 0% (resets 17:31; weekly 6%, resets 22 Dec 15:31). Hourly cron NOT recreated (ask user).
- ep20 Secret Santa: s3 clip done → BUILT render/dolly20.mp4 (19 s). Christmas: post before 25 Dec.
- ep23 Wearwell ad "Me with a full closet and nothing to wear" (hook/script by Fable subagent) → DRAFT render/dolly23.mp4 (19.7 s).
  - Shot 2 = Veo phone close-up (2.0–5.6 s at 1.5x) + code-built REAL app insert (clips/app_insert.mp4 from
    ~/oyun/kombin/pazarlama/ekran/en/01_bugun.png, push-in + tap ripple on "Wear this today"; tools/app_insert.py). Never let Gemini draw UI.
  - Final outfit = the app's pick (cream cable-knit sweater, blue jeans, white sneakers). Ends with her falling back into the heap (loop).
  - CTA pill "Wearwell · on the App Store" (iOS only; Android still closed test). End caption "74. I'll take it."
  - Title: "Unbothered #23: Full closet, nothing to wear". TikTok: "the closet is full. the closet is empty. both are true. #nothingtowear #grwm #relatable #outfitoftheday"
  - Upload: mark as promotion of own product if platform asks (YT "paid promotion" = not needed for own product but harmless; TikTok "Your brand" toggle).
- build_episode.py: new `caption_gap` [shot,t0,t1] (hide top caption over app screen) and `ui` items accept `t`/`t_end`.
- NEXT: user feedback on ep23 → ep07/08, ep09/10 clips → ep11-17 → ep21, ep22. Uploads: ep06, ep18, ep19, ep20 unscheduled (next slots ~21 Dec 06:00, 22 Dec 18:00).

## 2026-12-17 ~14:00 — user approved ep23 ad draft, said continue
- ep07 clips s1, s2 done (good). Usage 97% (resets 17:31; weekly 11%, resets 22 Dec 15:31). STOPPED.
- Hourly cron recreated: ff5d5d91 at :37 (session-only, skips when ≥86%). Order: ep07 s3 → build → ep08-10 clips → ep11-17 stills+clips → ep21, ep22.
- Budget note: a Veo clip ≈ 14-15% of the 5-hour window → ~6 clips per window.
## Tick 2026-12-17 14:07 — usage 97% (resets 17:31; weekly 11%). Skipped.
## Tick 2026-12-17 15:07 — usage 97% (resets 17:31). Skipped.

## 2026-12-17 ~16:30 — Wearwell ads: user approved, start with A (party). RULE: app outfit images = exactly what Dolly wears.
- Scenarios: WEARWELL_ADS.md (A–L). A became ep24 "Me 20 minutes before the New Year's party".
- Real app screens from simulator iPhone 18 Pro Max FBED6A17 (fresh install of the 16 Dec build, language English, seed wardrobe;
  the other sim D9EB068F holds another session's test wardrobe — don't touch). Occasion → New Year's party → app's real suggestion:
  Emerald satin dress + Black leather knee boots. Screens in 24-wearwell-party/app/, seed product photos in ref/ (Dolly's outfit refs).
- New tool tools/app_steps.py (multi-screenshot insert with taps). 24-wearwell-party/clips/app_insert.mp4 (4.8 s) done.
- NEXT (after 17:31 reset): ep24 stills s1–s3 (s3 with dress+boots refs, neat hair/makeup) → show user → clips → build. Then ep07 etc.
## Tick 2026-12-17 16:07 — usage 97% (resets 17:31). Skipped; 17:34 one-shot does ep24 stills first.
## Tick 2026-12-17 17:07 — usage 97% (resets 17:31). Skipped.
## 2026-12-17 17:38 — ep24 stills s1-s3 done (s3 wears the app's emerald satin dress + black knee boots, neat hair). frames/sheet_vs_app.jpg sent. WAITING user OK before clips. Usage ~3 images used after 17:31 reset (resets 22:31).
## Tick 2026-12-17 18:08 — usage 13%→~28% (resets 22:31). ep07 s3 + BUILD done (dolly07.mp4 22 s), sent. Reserving ~3 clips for ep24 (awaiting user OK). Next: ep08 clips.
## 2026-12-18 00:15 — user: 'kliplere revizyon vereceğim' → HOLD clip production until revisions arrive (cron ticks skip).
## 2026-12-18 00:19 — ep23 REVISED per user: app now shown inside Dolly's phone (frames/s2b_phone.jpg + tools/phone_insert.py warps real screenshot, 'Wearwell' visible). s2 = part_a + part_b2 (phone insert + old click audio). Old s2 kept as clips/s2_fullscreen_old.mp4. RULE for all ads: app in phone, never full-screen → ep24 needs an over-shoulder phone still too. Clip hold still on for other revisions.
## 2026-12-18 00:31 — ep23: end_logo added (app icon + 'Wearwell', screen centre, last 5 s; build_episode.py 'end_logo' option, also set on ep24). User asked what '74' means (app's MATCH 74 score) — awaiting answer whether to change end caption.
## 2026-12-18 00:32 — ep23 end caption → "Fine. I'll take it." rebuilt + sent.
## Tick 2026-12-18 01:07 — skipped: clip hold active (user revisions), waiting for user 'devam'.
## 2026-12-18 01:17 — HOLD LIFTED (user: devam et). ep24 BUILT (20.2 s): s2 = veo close-up 2.4 s + phone_insert (over-shoulder still frames/s2b_phone.jpg, upscaled from 756px Gemini preview; app/phone_steps.json: ready sheet → tap New Year's party → dress+boots → tap Save) + click sfx. caption_gap removed (phone in scene). end_logo 3 s on ep24 (5 s covered the payoff look). Audio mean -26.8 dB (quieter than others). Sent. tools/phone_insert.py now takes a steps .json. Next: ep08 clips.
## Tick 2026-12-18 01:21 — ep08 s1+s2 clips done (good). s3 refused: Gemini video limit hit at 75% (resets 03:31). Next: ep08 s3 → build ep08 → ep09.
## Tick 2026-12-18 02:07 — usage 77%, video limit still blocked until 03:31 → skipped. Next: ep08 s3.
## Tick 2026-12-18 03:07 — usage 77%, video limit blocked until 03:31 → skipped.
## Tick 2026-12-18 04:08 — usage reset (0% at 04:07, next 08:31). ep08 s3 + BUILD (dolly08.mp4 22 s), sent. Next: ep09.
## Tick 2026-12-18 04:12 — ep09 clips + BUILD (dolly09.mp4 22 s), sent. Next: ep10.
## Tick 2026-12-18 04:13 — usage 57%→~71% (resets 08:31). ep10 s1 done (good). Stopped before video limit (hit at ~75% last time). Next: ep10 s2, s3 → build.
## Tick 2026-12-18 05:09 — usage 71% at start; ep10 s2 done; s3 refused (video limit). Resets 08:31. Next: ep10 s3 → build ep10 → ep11 stills.
## Tick 2026-12-18 06:07 — usage 86% (resets 08:31) → skipped. Next: ep10 s3.
## Tick 2026-12-18 07:07 — usage 86% (resets 08:31) → skipped.
## Tick 2026-12-18 08:07 — usage 86% (resets 08:31) → skipped.
## Tick 2026-12-18 09:08 — usage reset (0% at 09:07, next 13:31). ep10 s3 + BUILD (dolly10.mp4 19.9 s), sent. ep07-10 ALL BUILT. Next: ep11 stills.
## Tick 2026-12-18 09:16 — ep11 stills (same chat, f1 ref) + clips + BUILD (dolly11.mp4 22 s), sent. New build option caption_y (ep11=1600: top caption covered her face). Usage ~70% (resets 13:31). Next: ep12 stills.
## Tick 2026-12-18 10:11 — usage 59% at start (resets 13:31). ep12 stills s1-s3 (lemon w/ googly eyes) + clip s1 done. Next: ep12 s2, s3 → build.
## Tick 2026-12-18 11:07 — usage 76%; ep12 s2 refused (video limit, resets 13:31). Note: video limit kicks in ~75%.
## Tick 2026-12-18 12:07 — usage 76%, video limit active until 13:31 → skipped.
## Tick 2026-12-18 13:10 — usage 76% (video blocked until 13:31). Used the window for ep13 stills s1-s3 (analog alarm clock instead of digital display; s2 hair puff only moderate). Next: ep12 s2,s3 clips → build; ep13 clips.
## Tick 2026-12-18 14:09 — usage reset (0% at 14:07, next 18:31). ep12 s2,s3 + BUILD (dolly12.mp4 22 s), sent. Next: ep13 clips.
## Tick 2026-12-18 14:13 — ep13 clips + BUILD (dolly13.mp4 22 s, alarm-clock version), sent. Usage 72% (resets 18:31), video cap near. Next: ep14 stills (images still OK).
## Tick 2026-12-18 15:11 — usage 72% at start (video cap; resets 18:31). ep14 stills s1-s3 done (whiteboard = abstract squiggles). Next: ep14 clips after reset, then ep15 stills.
## Tick 2026-12-18 16:10 — usage 76% at start (video cap; resets 18:31). ep15 stills s1-s3 done (unbranded green can; ceiling-spider shot great). Next after reset: ep14 clips, ep15 clips; then ep16/17 stills.
## Tick 2026-12-18 17:12 — usage 78% at start (video cap; resets 18:31). ep16 stills done (s1 retried: first try had no pajamas → s1_try1.jpg kept). Next after reset: ep14, ep15, ep16 clips; ep17 stills.
## Tick 2026-12-18 18:11 — usage 80% at start (video cap; resets 18:31). ep17 stills done (pineapple-crossed signs, no words). ALL stills ep11-17 done. Next after reset: clips ep14, ep15, ep16, ep17 (~12 clips = 2 windows), then ep21/22.
## Tick 2026-12-18 19:16 — usage 0% at 19:07 (reset 23:31), ~80% after 6 clips. ep14 + ep15 clips done, BUILT and sent (22 s each). ep14 s2 needed a 'generate the video now with Veo' nudge (Gemini answered with text first). Next (after 23:31): ep16 clips, ep17 clips, then ep21/22.
## Tick 2026-12-18 20:07 — usage 88% (≥86 → skipped; resets 23:31).
## Tick 2026-12-18 21:07 — usage 88% (≥86 → skipped; resets 23:31).
## Tick 2026-12-18 22:07 — usage 88% (≥86 → skipped; resets 23:31).
## Tick 2026-12-18 23:07 — usage 95% (≥86 → skipped; resets 23:31).
- 23:23 USER: ep13 (monday-7am) REJECTED — do not use/upload (episodes.json rejected flag). ep14: redo all 3 clips with spoken dialogue for both characters (lines in episodes.json motions); old clips → clips/*_nodialog.mp4.
- 23:36 USER: Wearwell ad episodes (ep23, ep24, later A–L) must NOT be uploaded to YouTube/TikTok until the user says so. Rule: every clip gets spoken dialogue + sound where possible (lines added to ep14/16/17/21/22). ep14 rebuilt with dialogue clips (25.5 s, new shot_trim option skips still-trim so speech isn't cut); old clips s*_nodialog.mp4.
- 23:49 USER: Wearwell ads must have dialogue; Dolly praises at the end ('Oh, I adore Wearwell. Thank you, Wearwell.'). ep23 (27.7 s) + ep24 (26.9 s) rebuilt with dialogue clips: s2 = new Veo part_a with line + phone insert; s3 trimmed + 2.5 s freeze hold so the end logo comes after the praise line. Old clips *_nodialog.mp4. Still NO upload of Wearwell ads until user says. Usage ~65% at 23:55 (reset 04:31). Next: ep16, ep17 dialogue clips.
## Tick 2026-12-19 00:11 — usage 65% at 00:07 (reset 04:31), ~87% after. ep16 built with dialogue clips (22.2 s, ui bubble now '400 new messages' to match the line), sent. Next: ep17 dialogue clips, then ep21/22 (stills + clips).
## Tick 2026-12-19 01:07 — usage 87% (≥86 → skipped; resets 04:31).
## Tick 2026-12-19 02:07 — usage 88% (≥86 → skipped; resets 04:31).
## Tick 2026-12-19 03:07 — usage 88% (≥86 → skipped; resets 04:31).
## Tick 2026-12-19 04:07 — usage 88% (≥86 → skipped; resets 04:31).
## Tick 2026-12-19 05:10 — usage 0% at 05:07 (reset 09:31). ep17 built with dialogue (22.8 s), sent. ep07-17 all built (ep13 rejected). Next: ep21, ep22.
- 05:19 ep21 stills + dialogue clips done, built (21.2 s, speed-up removed so speech stays natural), sent. Next: ep22 stills + clips (last one) → then CronDelete + summary.
- 05:26 ep22 stills + dialogue clips done, built (20 s), sent. ALL queued episodes built (ep07-17 except rejected ep13, ep21, ep22, Wearwell ep23/24). Cron ff5d5d91 deleted.
  Not scheduled/uploaded yet: ep06, ep07-12, ep14-22 (non-ad). Wearwell ep23/24: NO upload until user says. ep13 rejected.
  Next on request: Wearwell ads B-L (phone_insert + dialogue + praise ending).

## 2026-12-19 — Upload batch scheduled (YT + TikTok)
- 16 non-Wearwell episodes (#06–#21) are scheduled on BOTH YouTube and TikTok; see SCHEDULE.md. Christmas eps: ep20 Secret Santa 22 Dec, ep19 Christmas dinner 24 Dec, ep14 25 Dec.
- Last slot is 12 Jan 2027 18:00 (TikTok max is ~30 days ahead). ep18 on TikTok uses dolly18_tiktok.mp4 → add trending sound for shot 2 in the phone app before 12 Jan.
- Wearwell ads (ep23, ep24) NOT uploaded — wait for the user. ep13 rejected, never upload.
- After each goes live: post + pin "What should Dolly be unbothered by next?" (TikTok pin needs phone app).
- Next free slot for new episodes: 14 Jan 06:00.
