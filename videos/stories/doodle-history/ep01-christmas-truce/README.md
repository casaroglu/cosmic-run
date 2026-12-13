# EP01 — The war stopped for one night (Christmas Truce, 1914)

- Script/timing: `episode.json` (story-video, `captions: "word"` = one centred word, @historicaldoodle-like). Narrator bm_fable, soldiers bm_george / am_onyx.
- Images: Gemini (Nano Banana), one chat, same two fictional soldiers; prompts in `PROMPT_frame01.md` + scene prompts (trench, trees, sing, listen, sign, climb, gifts, burial, back). `img/sign_alt.jpg` = unused variant.
- Music: `make_music.py` → music.wav (Silent Night, Gruber 1818, public domain, music box from 22 s), not committed.
- Build: `bash .claude/skills/story-video/scripts/make_video.sh videos/stories/doodle-history/ep01-christmas-truce/episode.json videos/out/doodle-history/ep01` then loudnorm to −14 LUFS. Cover = frame01 + round logo.
- Facts (2+ sources): candle trees on German parapets, carols, "You no shoot, we no shoot" signs (TIME), swaps of food/tobacco/buttons, joint burials, ~100,000 men (London Gazette, Wikipedia, NPR, history.co.uk). Football left out (disputed, OUP blog).
