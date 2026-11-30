# Toast & Pixi — "Don't Be Toast" (tips series, set 2: TIP 7–12)

Read `../BIBLE.md` first (camera names, gags, limits, and "Shorts publishing rules" at the end), then
`TIPS-1_series.md` section 1 (series bible: `PRO TIP` stamp, step cards, `MISTAKE #n` tag, Freebie, the
locker, cover style). Same table format: each row is one shot, "Dur" is seconds, lines are final and
recorded exactly. Six vertical Shorts (1080×1920), 30–40 s each.

**Build order:** TIP 7, TIP 8 (Donut Planet shop, locker, Freebie: all built) → TIP 11 (BUILD MODE: built)
→ TIP 12 (DONUT TYCOON plot: built) → TIP 9 (SNATCH-A-YOLK field re-dressed) → TIP 10 (shop again, plus
the crowd rig). Publish order can differ: TIP 9 is the most time-sensitive (a new game, few explainers).

**Rules for this set (where they differ from the bible or from set 1's file, this file wins):**

- **Engine:** hook → Toast does it wrong → **TOASTED!** → Pixi's three numbered steps → comment ask → loop.
  One location, one fail screen, at most two CRASH, shots ≥ 0.8 s, Pixi warns once before and is right.
- **Face-first frame (bible, publishing rules).** Shot 1 is always a **CU of Toast's face, head 60–70% of
  the frame width, already reacting, with the hook text on screen from frame 0.** The disaster is *on* his
  face or directly behind his head, so the picture explains itself. The last shot is this same picture
  (one shared `LOOP_POSE`, as in the built TIP 6), without the hook text.
- **No "subscribe" anywhere**, spoken or on screen. The recap shot is a **one-word comment ask**: Pixi
  says it and the white `COMMENT "WORD"` bubble (`commentAsk` in `tips_ui.js`) is shown big.
- **Every tip is true and checkable.** Facts were checked on 30 Nov 2026; sources are listed under each
  tip. Roblox's own pages (help centre, Creator docs, Community Standards) could only be read through
  search excerpts that day, not opened directly: **re-open each listed page on build day** and compare it
  with the lines and cards. Do not add numbers, menu names, prices, app names or "how to get it back"
  advice that is not in a line or a card below. If a fact has changed, stop and ask.
- **Game details can change.** Anything about one real game (TIP 9, TIP 10) carries the small grey chip,
  bottom-left, `AT THE TIME OF THIS VIDEO`, and Pixi says the game's name once.
- **Real names:** the platform and real games are named **only in spoken lines and titles**. Everything
  *in the world* is our parody: `FLING-A-SNACK`, `WHO THREW THE PIE?`, `DONUT TYCOON`, `BUX`, our signs.
  No logo, no official character, no copy of a real menu, page or game art. Every "screen" is a plain
  card or a physical prop in our own font. No card in this set needs the words `ROBLOX` or `ROBUX`.
- **No URLs on screen**, real or invented. No real app names (chat apps, video sites) on screen or in
  lines: it is always `ANOTHER APP`.
- **Never show a path a kid could follow to a scam, and never show a way round a safety filter.** We show
  what the scam takes, not where to find it. Nothing here tells anyone to break rules, use glitches or
  exploits, or install third-party tools.
- **Loop:** the last spoken line is *finished*. Boom (`impact`), hard cut to shot 1's exact picture, Toast
  says `"Fu—"`, cut before it is a word. The finished line is always **Toast repeating the mistake** right
  after the lesson; that is what causes the boom.
- **Sound:** `sting`, `boing`, `pop`, `ding`, `tick`, `thud`, `impact`, `crash`, `stamp`, `click`, `bell`,
  `magic`, `door`, `footsteps`, plus laughs and burps from `sfx_lib/library.json`. Never whoosh, swish,
  zip or riser. Step cards arrive with `ding`, never with a transition sound. No `tick` on hook text or
  step cards (counters keep the bible's `tick` on change).
- **Mute test:** every step is a card *and* a physical action. With the sound off a viewer must be able
  to write down all three steps.
- **Step cards:** at most seven words, upper case.
- **Titles:** at most 50 characters, the first words carry the idea, exactly one CAPS word, no hashtags.
- **Invented names** (`FLING-A-SNACK`, `WHO THREW THE PIE?`, `BESTFRIEND_4EVER`): check for an existing
  game or trademark before the first upload; if one has to change, change it everywhere in this file.

**Why these six (checked 30 Nov 2026):**

| Tip | Type | Why now |
| --- | --- | --- |
| 7 Trade scam | Safety | "One person goes first and trusts the other" is a deal Roblox's own help page tells players to avoid; item trading is a big part of Adopt Me and Murder Mystery 2 (both in the top 6 on 18 Nov). Our guess: steady search, not a spike |
| 8 Chat strangers | Safety | Chat rules changed in 2026 (age check to chat, Trusted Friends), so chat safety is in the news; we did not measure search volume |
| 9 Throw Food For Animals | Game | Created 18 Sep 2026, #5 on Top Playing Now on 18 Nov (about 185K players), guides only weeks old: little competition |
| 10 Murder Mystery 2 | Game | #2 by average players in October 2026 (about 423K); lower in November (about 111K at one moment on 18 Nov, #6; about 71K on a wiki counter on 30 Nov) but a top-ten game for years |
| 11 Anchor your parts | Creator | The classic first Studio problem ("why do my parts fall"); follows TIP 6 (make an obby) |
| 12 Fix lag | Skill | An evergreen question with an official three-step answer; works for every game, so it does not go stale |

Popularity sources: https://www.ggrecon.com/articles/roblox-top-games-didnt-exist-before-october/ ·
https://bloxodes.com/stats/reports/roblox-october-2026 · https://www.datarefs.com/?p=3220
Not used on purpose: a dated holiday-event tip (no official platform winter event had been announced by
30 Nov; third-party dates contradict each other) and DONT SPLASH (fell from about 97K players on 2 Nov to
about 10K on 30 Nov).

---

## TIP 7 — "You Go First" (36 s)

**Idea:** a stranger wants Toast's rare things for a dragon, but not on the trade table: "you go first".
Toast goes first three times.
**Facts used:**
- The official Trade feature (and the Sell features) are the only safe ways to exchange items; every
  other method is unofficial and should be treated as suspicious.
- Avoid any deal where one person has to go first and "trust" the other.
- Roblox cannot enforce deals made outside its official features, and cannot help recover the items if
  the other person backs out.

Sources (read via search excerpt 30 Nov; re-open on build day):
https://en.help.roblox.com/hc/en-us/articles/203312390 (How to avoid trading scams) ·
https://about.roblox.com/frauds-and-scams ·
https://en.help.roblox.com/hc/en-us/articles/203313310-Trading-on-Roblox
**Set:** Donut Planet front area. The locker `TOAST'S ACCOUNT` on the left wall with three things under
small glass domes, each tagged `RARE`: a gold cap, a gold skateboard, a crowned plush Donutsaurus. In the
middle of the floor the **trade table**: a round table with two trays, a green `ACCEPT` button on each
side, and a sign `TRADE TABLE: BOTH SIDES ON THE TABLE`. Freebie's prop: a closed cardboard box with air
holes, hand-written `DRAGON INSIDE`.
**Cast:** Toast, Pixi, Freebie (name tag `REAL_STAFF_100`), one crowd-rig kid (step 1 only), the Admin's
hand (step 3 only, no line).
**Counter:** top of frame, `TOAST'S RARE ITEMS: 3` → `0`.

| # | Dur | Camera | Action | Line | Text / gag | Sound |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | CU | Face-first: Toast's face, shocked, a paper note `IOU 1 DRAGON` held up beside his cheek. Behind his head the locker stands open and empty | TOAST: "Aaah!" | `HE WENT FIRST` | `sting` |
| 2 | 3.8 | WIDE | The shop. Full locker, trade table in the middle. Pixi pats one tray of the table. Freebie stands in the doorway hugging the box, thumb up, and shakes his head at the table | PIXI: "Use the trade table." FREEBIE: "No table. You go first. Trust me." | table sign and box readable; `TOAST'S RARE ITEMS: 3` | `door`, `ding` |
| 3 | 2.6 | CU | Toast, smug, already holding the gold cap | TOAST: "He said trust me. That's a guarantee." | — | — |
| 4 | 2.4 | MED | Toast hands the cap across, far from the table. Freebie puts it on and gives him a paper note | — | note `IOU 1 DRAGON`; `RARE ITEMS: 2` | `pop`, `tick` |
| 5 | 2.6 | MED | The skateboard goes the same way. Freebie stands on it. A second note. The box has not moved | FREEBIE: "Dragon's still loading." | second `IOU`; `RARE ITEMS: 1` | `pop`, `tick` |
| 6 | 1.2 | CRASH | Toast has handed over the plush and has the box at last. He lifts the lid and looks in: empty cardboard. Eyes pop | — | inside of the box: nothing | `boing` |
| 7 | 2.0 | MED | Freebie rolls out of the door on the skateboard in the cap, plush under his arm, thumb up. Toast holds two notes and an empty box. Fail screen | — | **TOASTED!** + `MISTAKE #7`; `RARE ITEMS: 0` | `door`, `crash` + `stamp` |
| 8 | 1.3 | MED | Pixi rolls in and stops at the trade table | PIXI: "Pro tip." | `PRO TIP` stamp | `stamp` |
| 9 | 3.6 | MED | Step 1. Pixi puts a donut on her tray, the kid puts a toy robot on his. Both things are in view. Both press `ACCEPT`: the table top turns half a circle and each takes the other's thing | PIXI: "One. Only trade with the official Trade feature." | card `1` `ONLY USE THE OFFICIAL TRADE FEATURE` | `click` ×2, `ding` |
| 10 | 3.8 | MED | Step 2. Freebie leans back in through the door with a new box and beckons Toast away from the table. Pixi takes the `IOU` out of Toast's hand, crumples it and drops it in the bin | PIXI: "Two. Someone has to go first? That's the scam. Say no." | card `2` `"YOU GO FIRST" = SAY NO` | `pop`, `ding` |
| 11 | 4.2 | MED | Step 3. Toast holds the second `IOU` up to the ceiling. The Admin's giant hand comes down, reads it, turns palm-up in a shrug and goes back up | PIXI: "Three. A deal outside it? Roblox can't make them pay." | card `3` `OUTSIDE DEALS CAN'T BE ENFORCED` | `thud`, `ding` |
| 12 | 2.6 | MED | Recap: the three cards stacked full width. Pixi points | PIXI: "Comment TRADE if you'd say no." | three cards + bubble `COMMENT "TRADE"` | `ding` |
| 13 | 3.4 | MED | Toast nods at the table. The door opens: Freebie's thumb, then a bigger box, `2 DRAGONS INSIDE`. Toast puts his shoulder to the empty locker and starts pushing the whole thing towards the door | TOAST: "Never again. Ooh, two dragons. I'll go first." | bigger box readable | `door`, `footsteps` slow |
| 14 | 1.2 | CU | Boom. Shot 1's exact picture: the face, the `IOU`, the empty locker | TOAST: "Fu—" | cut before the word | `impact` |

**Loop:** "…I'll go first." (finished) → boom → shot 1 → "Fu—" → replay.
**Cover hook:** NEVER GO FIRST. EVER. **Title:** "Roblox trade scam: NEVER go first" **Comment word:** TRADE
**Description line:** "The 'you go first' trade is the oldest scam on Roblox. Three rules that stop it."
**Note:** nobody says who is allowed to trade, what trading costs, or that a finished trade can or cannot
be undone: none of that is on the fact list. The trade table is a table, not a picture of any real trade
window. The Admin's hand does not speak and does not punish anyone; the shrug is the whole of step 3 with
the sound off. Freebie's box is never opened by him and is never a website.

---

## TIP 8 — "Three Little Questions" (38 s)

**Idea:** a brand-new "best friend" asks three small questions and then wants to talk somewhere else.
Every answer becomes a luggage tag hanging off Toast.
**Facts used:**
- Roblox's Community Standards restrict sharing or asking for personal information (full real name,
  home address, phone number, email address), depending on the user's age; chat filters are meant to
  block it. Our advice goes one step further and is the same for everyone: never share it.
- Trying to move someone off Roblox to another site or app is against the rules. If a user shares a link
  that leads off the platform: do not click it, and report the user.
- You can block and report other users in the app and on the site.
- Roblox's advice for children: if someone asks for personal information, stop chatting and tell a parent.

Sources (read via search excerpt 30 Nov; re-open on build day):
https://about.roblox.com/community-standards ·
https://en.help.roblox.com/hc/en-us/articles/4407444339348-Safety-Civility-at-Roblox ·
https://about.roblox.com/parent-resources · https://about.roblox.com/safety-tools
**Set:** Donut Planet front area. Freebie in a new disguise: a party hat over the hood, name tag
`BESTFRIEND_4EVER`, a clipboard headed `ALL ABOUT TOAST` with three empty boxes: `REAL NAME`, `PHONE NUMBER`,
`ADDRESS`. Brown paper **luggage tags** with the same three words, each with a strip of sticky tape. A flat **cardboard door**
in a frame on a stand, painted purple, sign `ANOTHER APP — CHAT HERE`. For the fix: a post by the counter
with two big buttons, red `BLOCK` and yellow `REPORT`, and a blue name badge that says only `TOAST`.
**Cast:** Toast, Pixi, Freebie, the Admin's hand (step 3 only, no line).
**Counter:** top of frame, `THINGS A STRANGER KNOWS: 0` → `3`.

| # | Dur | Camera | Action | Line | Text / gag | Sound |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | CU | Face-first: Toast's face, shocked, three luggage tags taped in a row across his forehead: `REAL NAME`, `PHONE NUMBER`, `ADDRESS`. Behind him the purple cardboard door | TOAST: "Aaah!" | `HE TOLD A STRANGER` | `sting` |
| 2 | 3.6 | WIDE | The shop. Freebie in the party hat comes in waving, clipboard under his arm. Pixi, at the counter, points at him without looking up | PIXI: "You don't know him." FREEBIE: "Hi, bestie! What's your real name?" | name tag `BESTFRIEND_4EVER`; `THINGS A STRANGER KNOWS: 0` | `door`, `ding` |
| 3 | 2.4 | CU | Toast, smug, a hand on his heart | TOAST: "He called me bestie. We're friends." | — | — |
| 4 | 2.4 | MED | Toast answers: his speech bubble shows only a name-badge icon. Freebie ticks the first box and sticks the tag `REAL NAME` on Toast's forehead | — | clipboard tick; counter `1` | `pop`, `tick` |
| 5 | 2.4 | MED | Second answer: a phone icon in the bubble. Second tick, second tag | FREEBIE: "And where do you live?" | tag `PHONE NUMBER`; counter `2` | `pop`, `tick` |
| 6 | 2.6 | MED | Third answer: a house icon. Third tick, third tag. Freebie wheels the purple door in front of Toast and holds it open | FREEBIE: "Let's chat on another app." | tag `ADDRESS`; counter `3`; door sign readable | `pop`, `tick`, `door` |
| 7 | 1.2 | CRASH | Toast, one leg through the door frame, looks at its back: bare cardboard, and the clipboard with three ticks. Eyes pop | — | `ALL ABOUT TOAST` ✔✔✔ | `boing` |
| 8 | 2.0 | MED | Freebie shuts the cardboard door on him: Toast is stuck in the frame, tags swinging. Freebie tucks the clipboard under his arm, thumb up. Fail screen | — | **TOASTED!** + `MISTAKE #8` | `thud`, `crash` + `stamp` |
| 9 | 1.3 | MED | Pixi rolls in | PIXI: "Pro tip." | `PRO TIP` stamp | `stamp` |
| 10 | 3.5 | MED | Step 1. Pixi peels the three tags off Toast's forehead and puts them in his pocket. She clips the blue badge on him: `TOAST`, nothing else | PIXI: "One. Never share your real name, address or phone number." | card `1` `NEVER SHARE NAME, ADDRESS OR PHONE` | `pop` ×3, `ding` |
| 11 | 3.6 | MED | Step 2. Freebie holds the purple door open again and beckons. Pixi folds it flat to the floor with one foot | PIXI: "Two. 'Come to another app'? Don't go. Don't click." | card `2` `"ANOTHER APP"? DON'T GO. DON'T CLICK.` | `thud`, `ding` |
| 12 | 4.2 | MED | Step 3. Pixi presses the red button: a grey cardboard box marked `BLOCKED` drops over Freebie, only his thumb sticking out. She presses the yellow one: the Admin's hand comes down and takes the clipboard `ALL ABOUT TOAST` out of the thumb's reach and up through the ceiling | PIXI: "Three. Block. Report. Then tell a grown-up you trust." | card `3` `BLOCK. REPORT. TELL A GROWN-UP.` | `click`, `thud`, `click`, `ding` |
| 13 | 2.6 | MED | Recap: the three cards stacked. Pixi points | PIXI: "Comment BLOCK if you'd block him." | three cards + bubble `COMMENT "BLOCK"` | `ding` |
| 14 | 3.6 | MED | Toast taps his clean badge, proud. A new stranger in the doorway: grey hood, the same sunglasses, a fake moustache, name tag `TOTALLY_A_KID`, an empty clipboard. Toast takes the three tags out of his pocket and holds them out to him in a fan | TOAST: "I never tell strangers anything. Here. Read it yourself." | name tag readable | `door`, `pop` |
| 15 | 1.2 | CU | Boom. Shot 1's exact picture: the face, the three tags, the purple door | TOAST: "Fu—" | cut before the word | `impact` |

**Loop:** "…Read it yourself." (finished) → boom → shot 1 → "Fu—" → replay.
**Cover hook:** NEVER TELL A STRANGER THIS **Title:** "Roblox chat: 3 things to NEVER tell anyone" **Comment word:** BLOCK
**Description line:** "A stranger asks three small questions. What never to share in Roblox chat, and what to do instead."
**Note:** Toast's answers are **icons only**: no name, number or street is ever written or spoken, and the
tags carry only the category words. Never show a filtered message (`####`) or any way round a filter. No
real app is named or drawn; the door is purple cardboard. Do not say who can chat with whom, at what age,
or anything about age checks or Trusted Friends: Roblox's pages give different age bands and some
features are marked "soon". Freebie is a salesman, not a threat: bright light, the `mischief` music, no
dark shots. The buttons are our own props on a post, not a copy of any menu. Reporting is shown as the Admin
taking the clipboard, nothing more: do not show or promise what happens to a reported user.

---

## Parody game for TIP 9: FLING-A-SNACK

Our version of the throw-food-for-animals genre, built on the SNATCH-A-YOLK field (vertical: the field
runs *up* the frame).

- **Map:** the green square. At the bottom, **Toast's base** (blue pad, the straw nest replaced by a low
  fenced **pen**, sign `TOAST'S PEN`) and Pixi's (pink) next to it. In front of the bases a white
  **throw line**. Two zones painted on the grass up the field: a near strip `COMMON`, and at the far top
  a strip `RARE`.
- **Animals:** the cube chicks. Yellow chicks wander in `COMMON`; one **gold chick with a crown** stands
  in `RARE`. An animal that eats the food follows the thrower home.
- **Earning:** an animal standing *in the pen* pops a `+$` sprite once a second. An animal in a backpack
  pops nothing.
- **Pull-up bar:** a red frame with a bar beside each base, sign `PULL-UP BAR: FREE`.
- **Food stand:** a blue-and-white striped stall between the bases. A basket of carrots, sign `FREE`.
  On a gold cushion under a glass dome, one **slice of toast**, price tag `$$$$`.
  (True at the time of writing: the real game's food list has a food called Toast.)
- **Throw meter (ours):** a tall narrow card beside the thrower, a marker running up and down it, the top
  fifth green. Not a copy of the real game's meter: no numbers on it.
- **HUD (ours):** `THROW POWER` chip beside whoever it belongs to; `CASH/SEC` at the top.
- **Chip on every shot that shows a game detail:** `AT THE TIME OF THIS VIDEO`.

## TIP 9 — "He Never Trained" (39 s)

**Idea:** Toast buys the fanciest food on the stand, throws it one metre, and keeps every animal in his backpack.
**Facts used (Throw Food For Animals, at the time of this video):**
- The loop: throw food, an animal that goes for it joins you, place animals at your base to earn, buy
  better food and train to throw further.
- The pull-up bar builds Throw Power, which sets how far food flies. Training itself is free.
- Each throw has a meter; tapping when it is high sends the food further.
- Only animals placed at your base earn money; animals left in your collection earn nothing.
- Better food attracts better animals, but if your throw falls short, train before buying food.

Sources: https://bloxodes.com/articles/throw-food-for-animals-beginners-guide (updated 22 Nov 2026) ·
https://games.gg/roblox/guides/roblox-throw-food-for-animals-beginners-guide/ (updated 29 Nov 2026) ·
https://www.theclick.gg/?p=112116 (search excerpt)
**Set:** FLING-A-SNACK, as above.
**Cast:** Toast (with a backpack), Pixi.
**Counter:** top of frame, `CASH/SEC: 0`. Beside Toast, `THROW POWER: 1`.

| # | Dur | Camera | Action | Line | Text / gag | Sound |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | CU | Face-first: Toast's face, shocked, a slice of toast lying flat on top of his head. Far behind him, tiny, the gold chick in the `RARE` strip | TOAST: "Aaah!" | `HE NEVER TRAINED` | `sting` |
| 2 | 3.2 | WIDE | The map from the bases: throw line, `COMMON` and `RARE` strips, the gold chick far away. Pixi hangs from her pull-up bar. Toast is at the food stand, lifting the glass dome | PIXI: "Train first." | bar sign `FREE`, price tag `$$$$`; `CASH/SEC: 0`; `THROW POWER: 1`; chip | `ding` |
| 3 | 2.8 | CU | Toast, smug, holding the slice of toast on its gold cushion | TOAST: "I bought the best food. Toast. Obviously." | — | — |
| 4 | 2.6 | MED | At the throw line. The meter card beside him: he taps with the marker at the very bottom. The toast flops down one step away. A yellow chick walks over and eats it. He stuffs the chick in his backpack | — | meter marker low, red; `CASH/SEC: 0` | `click`, `thud`, `pop` |
| 5 | 2.6 | MED | Again: a second slice, a bigger wind-up, the same one step. A second chick into the backpack; two heads stick out of the top. The counter flashes | TOAST: "Why am I still poor?" | `CASH/SEC: 0` flashes | `click`, `thud`, `pop` |
| 6 | 2.0 | WIDE | Third slice. He aims at the gold chick at the far end, spins his arm three times and lets go. The toast goes straight up | — | — | `pop` |
| 7 | 1.2 | CRASH | Toast looking straight up. Eyes pop | — | — | `boing` |
| 8 | 2.0 | MED | The slice lands flat on his head. The chicks hop out of the backpack and walk off up the field. Fail screen | — | **TOASTED!** + `MISTAKE #9` | `thud`, `crash` + `stamp` |
| 9 | 2.4 | MED | Pixi drops off her bar and rolls in | PIXI: "Pro tip. Throw Food For Animals." | `PRO TIP` stamp; chip `AT THE TIME OF THIS VIDEO` | `stamp` |
| 10 | 3.4 | MED | Step 1. Pixi does pull-ups; with every one her chip climbs, `THROW POWER: 1` → `5` | PIXI: "One. Train on the pull-up bar first. It's free." | card `1` `TRAIN ON THE PULL-UP BAR FIRST` | `tick` ×4, `ding` |
| 11 | 3.6 | MED | Step 2. Her meter card: the marker runs up, she taps in the green top. A plain carrot flies the whole field and lands in `RARE` | PIXI: "Two. Tap when the throw meter is high." | card `2` `TAP WHEN THE METER IS HIGH` | `click`, `pop`, `ding` |
| 12 | 4.0 | MED | Step 3. The gold chick follows the carrot's line home behind Pixi. She lifts it into her pen. `+$` pops from it, then again | PIXI: "Three. Place your animals in your base. Only placed ones earn." | card `3` `PLACE ANIMALS IN YOUR BASE`; `CASH/SEC` climbs | `pop`, `tick` ×2, `ding` |
| 13 | 2.6 | MED | Recap: the three cards stacked. Pixi points | PIXI: "Comment THROW if you play this." | three cards + bubble `COMMENT "THROW"` | `ding` |
| 14 | 3.6 | MED | Toast on his pull-up bar, `THROW POWER: 5`, one chick in his pen popping `+$`. He counts on his fingers. Then he sees the food stand: under the dome a slice twice the size, tag `$$$$$$`. He drops off the bar | TOAST: "Train. Timing. Place them. Ooh, bigger toast." | new price tag | `ding` (small) |
| 15 | 1.2 | CU | Boom. Shot 1's exact picture: the face, the slice on his head | TOAST: "Fu—" | cut before the word | `impact` |

**Loop:** "…Ooh, bigger toast." (finished) → boom → shot 1 → "Fu—" → replay.
**Cover hook:** STOP BUYING FOOD FIRST **Title:** "Throw Food For Animals: do THIS first" **Comment word:** THROW
**Description line:** "Throw Food For Animals beginner tips: train first, time the meter, place your animals. Game details as of late Nov 2026."
**Note:** no price, no meter number and no zone count is spoken or readable: the guides disagree on the
number of zones and the game changes weekly. Price tags are `$` signs only. Pixi's carrot beating Toast's
expensive slice in step 2 is the argument with the sound off: keep both throws from the same camera
position. Pixi says the real game's name once (shot 9); nothing of the real game is drawn.

---

## Parody game for TIP 10: WHO THREW THE PIE?

Our version of the hidden-role genre, with nothing weapon-shaped in it. The **map is the Donut Planet
shop** (front area, counter, tables), closed for the night, so no new set.

- **Roles:** at the start of a round a card flips over every head for one second, then hides.
  `INNOCENT` (white): everyone else. `SHERIFF` (blue): one player, who carries the only **soda squirter**
  (a round glass seltzer bottle with a lever, bright blue, no barrel). `PIE THROWER` (red): one player
  with a cream pie behind their back. Only the viewer sees the red card; in the world it is hidden.
- **Out:** a pie in the face. The player sits down where they are with a grey `OUT` tag.
- **The Sheriff's job:** squirt the Pie Thrower. A squirted Pie Thrower is `OUT` and the round ends.
- **Dropped squirter:** when the Sheriff is out, the squirter lies on the floor and glows. An Innocent
  who picks it up gets a gold card: `HERO`.
- **Coins:** donut-shaped coins lie in lines on the floor and behind the counter.
- **Players:** the T1 crowd rig, one hoodie colour each, name tags. They never speak.
- **HUD (ours):** `ROUND` number top-left; the cost counter top-centre.
- **Chip on every shot that shows a game detail:** `AT THE TIME OF THIS VIDEO`.

## TIP 10 — "Innocent Means Safe" (38 s)

**Idea:** Toast is Innocent, so he stands in the middle of the room. He is first out three rounds running, and steps over the one thing that could have saved him.
**Facts used (Murder Mystery 2, at the time of this video):**
- Each round has one Murderer, one Sheriff (the only one with a way to stop the Murderer) and Innocents,
  who are everyone else.
- For Innocents: move away at the start, then find a hiding spot rather than running about in the open.
- Coins spawn around the map every round; collect them whether you win or lose.
- If the Sheriff is eliminated, any Innocent can pick up what the Sheriff dropped and becomes the Hero.

Sources: https://bloxodes.com/wiki/murder-mystery-2 (updated Oct–Nov 2026) ·
https://www.pocketgamer.com/roblox/roblox-a-few-tips-to-help-you-with-murder-mystery-2 (2021: the
hiding advice only) · https://rblxguide.com/games/murder-mystery-2/updates/mm2-roles-guide (search excerpt)
**Set:** WHO THREW THE PIE?, as above.
**Cast:** Toast, Pixi, four crowd-rig players (one is the Sheriff, one is the Pie Thrower in a red hoodie).
**Counter:** top of frame, `TOAST OUT FIRST: 0` → `3`. Top-left `ROUND 1` → `3`.

| # | Dur | Camera | Action | Line | Text / gag | Sound |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | CU | Face-first: Toast's face covered in cream pie, both eyes wide through the cream, the tin sliding off one cheek. A white `INNOCENT` card still over his head | TOAST: "Aaah!" | `INNOCENT. FIRST OUT.` | `sting` |
| 2 | 3.2 | WIDE | The shop at night. Role cards flip over six heads and hide again. Coins on the floor. Pixi is already rolling behind the counter. Toast stands in the exact middle of the room | PIXI: "Hide." | cards: `INNOCENT` ×4, `SHERIFF`, one red `PIE THROWER`; `ROUND 1`; `TOAST OUT FIRST: 0`; chip | `ding` |
| 3 | 2.6 | CU | Toast, smug, arms wide, not moving | TOAST: "I'm innocent. Innocent means safe." | — | — |
| 4 | 2.2 | MED | Round 1. He waves at everyone. A pie comes in from the side. He sits down | — | `OUT` tag; `OUT FIRST: 1` | `pop`, `thud`, `tick` |
| 5 | 2.6 | MED | Round 2. He walks behind the player in the red hoodie and taps a shoulder. The player turns round with the pie | TOAST: "Are you the pie guy?" | `ROUND 2`; `OUT FIRST: 2` | `pop`, `thud`, `tick` |
| 6 | 2.4 | WIDE | Round 3. The Sheriff gets a pie and sits down. The blue squirter spins across the floor, stops at Toast's feet and glows. He looks at it, shrugs and steps over it | — | `ROUND 3`; glow on the squirter | `pop`, `thud`, `magic` |
| 7 | 1.2 | CRASH | Toast sees the red hoodie winding up. Eyes pop | — | — | `boing` |
| 8 | 1.8 | MED | Pie. He sits down next to the squirter. Fail screen | — | **TOASTED!** + `MISTAKE #10`; `OUT FIRST: 3` | `thud`, `crash` + `stamp` |
| 9 | 2.4 | MED | Pixi's head and one finger come up from behind the counter | PIXI: "Pro tip. Murder Mystery 2." | `PRO TIP` stamp; chip `AT THE TIME OF THIS VIDEO` | `stamp` |
| 10 | 3.4 | MED | Step 1. New round. Pixi rolls off her starting spot at once and ducks behind the counter. A pie flies across where she was and hits the wall | PIXI: "One. Innocent? Move at the start. Then hide." | card `1` `MOVE FIRST. THEN HIDE.` | `pop`, `thud`, `ding` |
| 11 | 3.0 | MED | Step 2. Behind the counter she rolls along a line of donut coins; each one hops into her pocket | PIXI: "Two. Grab coins every round. Win or lose." | card `2` `GRAB COINS EVERY ROUND`; small `COINS +5` | `tick` ×5, `ding` |
| 12 | 4.2 | MED | Step 3. The Sheriff sits down with a pie; the squirter slides out and glows. Pixi picks it up: a gold card flips over her head. She squirts the red hoodie, who sits down | PIXI: "Three. Sheriff down? Grab what they dropped. You're the Hero." | card `3` `SHERIFF DOWN? PICK IT UP.`; gold `HERO` card | `magic`, `pop`, `ding` |
| 13 | 2.6 | MED | Recap: the three cards stacked. Pixi points | PIXI: "Comment HERO if you've been the Hero." | three cards + bubble `COMMENT "HERO"` | `ding` |
| 14 | 3.4 | MED | New round: the role cards flip, his is `INNOCENT`. The squirter glows on the floor beside him. He counts the three steps on his fingers, steps over the squirter into the exact middle of the room and spreads his arms. Behind him the red hoodie winds up | TOAST: "Move. Hide. Hero. Easy. I'll start next round." | `INNOCENT` card; glow on the squirter | `magic`, `footsteps` |
| 15 | 1.2 | CU | Boom. Shot 1's exact picture: the face, the pie, the `INNOCENT` card | TOAST: "Fu—" | cut before the word | `impact` |

**Loop:** "…I'll start next round." (finished) → boom → shot 1 → "Fu—" → replay.
**Cover hook:** INNOCENT? DON'T STAND THERE. **Title:** "Murder Mystery 2: stop dying FIRST" **Comment word:** HERO
**Description line:** "Murder Mystery 2 tips for Innocents: move, hide, grab coins, and what to do when the Sheriff is down. Game details as of late Nov 2026."
**Note:** nothing in the world looks like a knife or a gun, and neither word is spoken or written: Pixi
says "what they dropped". Do not state what happens when a Sheriff hits an Innocent (sources disagree),
how roles are chosen, or what coins buy. Step 1 is advice, not a rule of the game; it is dated 2021 in
its source, so if a newer guide contradicts it on build day, ask. The pie is cream and comedy: no
character is afraid, and "out" is sitting down.

---

## TIP 11 — "Floating Things Don't Fall" (38 s)

**Idea:** in build mode Toast's obby floats in the air, so he is sure it will float when the game starts. Three ways of not anchoring it.
**Facts used (Roblox Studio):**
- When the game runs, the engine simulates gravity: platforms that are not anchored fall straight away.
- The fix: select the parts and turn on Anchor.
- An anchored part never changes position because of gravity or any other force, and stays in place when
  players bump into it. Most parts in a game should be anchored.
- Playtest to check (from TIP 6).

Sources (read via search excerpt 30 Nov; re-open on build day):
https://create.roblox.com/docs/parts ·
https://create.roblox.com/docs/tutorials/curriculums/building/work-with-parts
(these two are the best matches for the excerpts; the "platforms fall as soon as the game runs" sentence
comes from Roblox's obby-building tutorial, so confirm the exact page on build day)
**Set:** BUILD MODE (TIP 6): the grey gridded floor, pale sky, chip `BUILD MODE` in the corner. Toast in
his hard hat. His obby: six coloured blocks in a rising staircase **floating in mid-air**, a finish flag
on the top one. A post with a big green `PLAY` button and, under it, a blue switch `ANCHOR` (off). An
**anchor mark**: a small blue anchor icon that sits on a block's side when it is anchored. A roll of
sticky tape.
**Cast:** Toast, Pixi.
**Counter:** top of frame, `PARTS STILL UP: 6` → `0` (Toast's six only; back to `6` at each rebuild). The corner chip reads `BUILD MODE` or `PLAYING`.

| # | Dur | Camera | Action | Line | Text / gag | Sound |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | CU | Face-first: Toast's face under the hard hat, shocked, one big red block, twice the size of his head, sitting on the hat and squashing it down over his eyebrows | TOAST: "Aaah!" | `HIS OBBY FELL DOWN` | `sting` |
| 2 | 3.0 | WIDE | The grid. Six blocks float in a staircase up to the flag. The post with its two controls. Beside it Pixi has one block of her own floating; she taps it and a blue anchor mark appears on it | PIXI: "Anchor them." | `PLAY` and `ANCHOR` readable; `PARTS STILL UP: 6`; chip `BUILD MODE` | `ding` |
| 3 | 2.6 | CU | Toast waves a hand under a floating block, smug | TOAST: "They float. Floating things don't fall." | — | — |
| 4 | 2.4 | MED | He presses `PLAY`. The chip flips to `PLAYING`. All six of his blocks drop at once into a heap and the flag flops over. Behind the heap Pixi's marked block has not moved | — | `PARTS STILL UP: 0`; chip `PLAYING` | `click`, `thud` ×3, `tick` |
| 5 | 2.4 | MED | Rebuilt, this time with strips of sticky tape between the blocks. He presses `PLAY`. The whole taped chain comes down in one piece | TOAST: "Tape!" | `PARTS STILL UP: 0` | `click`, `thud`, `tick` |
| 6 | 2.2 | WIDE | Rebuilt again. He stands underneath with both hands flat under the lowest block, and stretches one foot out to the `PLAY` button | — | chip `BUILD MODE` | `click` |
| 7 | 1.2 | CRASH | Toast's face, arms up. The blocks above him start to shake. Eyes pop | — | chip `PLAYING` | `boing` |
| 8 | 2.0 | LOW | They land on him one after another, the flag last, stuck in the top of the pile. Fail screen | — | **TOASTED!** + `MISTAKE #11`; `PARTS STILL UP: 0` | `thud` ×3, `crash` + `stamp` |
| 9 | 1.6 | MED | Pixi rolls in | PIXI: "Pro tip. Roblox Studio." | `PRO TIP` stamp | `stamp` |
| 10 | 3.8 | MED | Step 1. Two blocks float side by side, one with the anchor mark, one without. Pixi presses `PLAY`: the bare one drops, the marked one does not move | PIXI: "One. When the game runs, gravity is on. Loose parts fall." | card `1` `NOT ANCHORED = IT FALLS` | `click`, `thud`, `ding` |
| 11 | 3.6 | MED | Step 2. The six blocks float again. Pixi draws a dotted box round all of them with one finger, then flips the blue switch: an anchor mark pops onto every block | PIXI: "Two. Select your parts. Turn on Anchor." | card `2` `SELECT YOUR PARTS. TURN ON ANCHOR.`; switch `ANCHOR: ON` | `click`, `tick` ×6, `ding` |
| 12 | 4.0 | MED | Step 3. She presses `PLAY`. Nothing moves. She hops up the staircase, shoulders one block on the way (it stays), and reaches the flag | PIXI: "Three. Playtest. Anchored parts stay put, even when you bump them." | card `3` `PLAYTEST. ANCHORED PARTS STAY PUT.`; `PARTS STILL UP: 6`, green | `click`, `thud`, `ding` |
| 13 | 2.6 | MED | Recap: the three cards stacked. Pixi points | PIXI: "Comment ANCHOR if yours fell too." | three cards + bubble `COMMENT "ANCHOR"` | `ding` |
| 14 | 3.4 | MED | Toast in front of the anchored obby, six blue marks, proud. He lifts one more block, red, twice the size and with no mark, sets it floating right above his own head, and reaches for `PLAY` | TOAST: "All anchored. This one's new. It'll float." | the big block has no anchor mark | `pop`, `click` |
| 15 | 1.2 | CU | Boom. Shot 1's exact picture: the face, the big red block on the hat | TOAST: "Fu—" | cut before the word | `impact` |

**Loop:** "…It'll float." (finished) → boom → shot 1 → "Fu—" → replay.
**Cover hook:** YOUR OBBY KEEPS FALLING? **Title:** "Roblox Studio: why your parts FALL" **Comment word:** ANCHOR
**Description line:** "Parts falling when you press Play in Roblox Studio? They are not anchored. Here is the fix in three steps."
**Note:** the post, `PLAY` button and `ANCHOR` switch are our own props, not a picture of the Studio
toolbar. Do not name a tab, a menu or a keyboard shortcut, and do not show code. The only named real
things are "Roblox Studio" and "Anchor", spoken once each by Pixi. Shot 1's big red block is shot 14's new block: same size, same colour, no anchor mark.

---

## TIP 12 — "Max Graphics" (37 s)

**Idea:** Toast pushes the graphics slider to the top and opens everything he owns. His world turns into a slide show, and things arrive without the frames in between.
**Facts used:**
- Choppy, stuttering play is usually graphics lag: the device cannot keep up.
- In the in-experience Settings, change Graphics Mode to Manual, then move the Graphics Quality slider
  down for better performance. The picture is less sharp, the game runs more smoothly.
- If lowering graphics does not help, close other apps you do not need so the game has enough resources.

Sources (read via search excerpt 30 Nov; re-open on build day):
https://en.help.roblox.com/hc/en-us/articles/203314310-Graphics-Quality (wording used for steps 1–2) ·
https://en.help.roblox.com/hc/en-us/articles/203314150-How-to-Reduce-Lag-and-Speed-Up-Play
**Set:** DONUT TYCOON (TIP 5): Toast's plot in front, Pixi's behind. One dropper, a belt, a collector with
a big `COLLECT` button on the floor in front of it. New: a **settings stand** at the edge of Toast's
plot, a board with a switch `GRAPHICS MODE: AUTO / MANUAL` and a tall slider `GRAPHICS QUALITY` with a
round knob. Three cardboard **windows** on sticks floating over his plot: `VIDEO`, `MUSIC`, `40 TABS`.
At max graphics every donut sparkles, everything has a rainbow rim and the sky fills with fireworks.
**Lag look:** while `FPS` is low, Toast and everything on his plot are posed on a stepped clock (the pose
time rounded down to 1/3 s, then 1/2 s), so they jump from position to position. Pixi and her plot are
always smooth. This is the mute test: the difference must be visible in the same frame.
**Cast:** Toast, Pixi.
**Counter:** top of frame, `FPS: 60` → `3` (red under 15, green at 60).

| # | Dur | Camera | Action | Line | Text / gag | Sound |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | CU | Face-first: Toast's face frozen mid-yell, not moving at all, a giant sparkling donut filling the frame behind his head. A small spinning loading ring on his forehead is the only thing that moves | TOAST: "Aaah!" | `MAX GRAPHICS. 3 FPS.` | `sting` |
| 2 | 3.4 | WIDE | Both plots. Toast shoves the slider knob to the top with both hands: sparkles, rainbow rims, fireworks, and the three cardboard windows pop up over his plot. Pixi, behind, points down with one finger | PIXI: "Turn it down." | stand readable; `FPS: 60` → `12` | `click`, `pop` ×3, `tick` |
| 3 | 2.4 | CU | Toast, smug, in jumps: his head is in three positions during the line | TOAST: "Max graphics. Max skill." | `FPS: 12` | — |
| 4 | 2.4 | MED | He walks to the `COLLECT` button in four jumps. The last jump puts him one step past it. He stamps on bare floor | — | `FPS: 6` | `footsteps` (four single steps), `tick` |
| 5 | 2.6 | MED | He turns round and tries again: now he is one step past it on the other side. A donut on the belt jumps past him too | TOAST: "Hold still!" | `FPS: 3`, red | `thud`, `tick` |
| 6 | 2.0 | WIDE | The dropper lets go of one giant sparkling donut. It is at the top of the belt. Then it is half-way | — | — | `pop`, `thud` |
| 7 | 1.2 | CRASH | Toast's face, turning to look, one position late. Eyes pop | — | — | `boing` |
| 8 | 1.8 | MED | The donut is on top of him. There was no frame in between. Fail screen | — | **TOASTED!** + `MISTAKE #12` | `impact`, `crash` + `stamp` |
| 9 | 1.4 | MED | Pixi rolls in, smooth, and stops at the settings stand | PIXI: "Pro tip. Any game." | `PRO TIP` stamp | `stamp` |
| 10 | 3.6 | MED | Step 1. Pixi flips the switch on the stand from `AUTO` to `MANUAL`. The slider's knob lights up | PIXI: "One. Open Settings. Set Graphics Mode to Manual." | card `1` `SETTINGS: GRAPHICS MODE TO MANUAL` | `click`, `ding` |
| 11 | 3.8 | MED | Step 2. She pulls the knob down. The fireworks stop, the rainbow rims and sparkles go, the donuts are plain. Toast, under the donut, starts to move smoothly and crawls out | PIXI: "Two. Slide Graphics Quality down. Less pretty. Much smoother." | card `2` `SLIDE GRAPHICS QUALITY DOWN`; `FPS: 3` → `40` | `tick` ×4, `ding` |
| 12 | 3.8 | MED | Step 3. She pokes the three cardboard windows one after another; each folds flat and drops | PIXI: "Three. Still slow? Close the apps you don't need." | card `3` `CLOSE APPS YOU DON'T NEED`; `FPS: 60`, green | `pop` ×3, `ding` |
| 13 | 2.6 | MED | Recap: the three cards stacked. Pixi points | PIXI: "Comment LAG if your game does this." | three cards + bubble `COMMENT "LAG"` | `ding` |
| 14 | 3.4 | MED | Toast, smooth, steps on `COLLECT` first time: coins. He looks at a plain donut and pulls a face. His hand goes to the knob and slams it to the top | TOAST: "Smooth. But ugly. One notch up. All the notches." | `FPS: 60`; fireworks start | `tick`, `click` |
| 15 | 1.2 | CU | Boom. Shot 1's exact picture: the frozen face, the donut, the loading ring | TOAST: "Fu—" | cut before the word | `impact` |

**Loop:** "…All the notches." (finished) → boom → shot 1 → "Fu—" → replay.
**Cover hook:** LAGGING? TURN THIS DOWN. **Title:** "How to fix Roblox LAG in 3 steps" **Comment word:** LAG
**Description line:** "Roblox lagging or stuttering? Graphics Mode to Manual, Graphics Quality down, close other apps. Works in any game."
**Note:** this Short is about **graphics lag** only. Do not mention internet speed, ping, FPS caps, or
any outside program or "booster": none is on the fact list. No FPS number is spoken; the counter is our
gag, not a promise. The stand is our own board, not a picture of the real settings menu; the only real
names are "Settings", "Graphics Mode", "Manual" and "Graphics Quality". Do not name a key or a button
for opening Settings (it differs by device). In shot 1 the picture really is frozen for 1.5 s apart from
the loading ring and the hook text: that is the joke and it is safe for the loop, because the last shot
is the same frozen frame. Toast's voice is never stepped or stuttered: the lag is in the picture only.

---

## New assets to build

Reused as they are: Donut Planet front area, locker `TOAST'S ACCOUNT`, Freebie and his name tag, the
Admin's hand, fail screen, counters, `PRO TIP` stamp, step cards, `MISTAKE #n` tag, `commentAsk` bubble,
`AT THE TIME OF THIS VIDEO` chip, crowd-rig kids, SNATCH-A-YOLK field, base pads, cube chicks (yellow and
crowned gold), `+$` sprite, DONUT TYCOON plot with dropper, belt and collector, BUILD MODE grid, hard
hat, obby blocks, finish flag, `solid` / `unclip` staging.

1. **Trade kit (TIP 7)** — trade table with two trays, two `ACCEPT` buttons, turning top and sign; three
   glass domes with `RARE` tags (gold cap, gold skateboard, crowned plush); `DRAGON INSIDE` box (and the
   bigger `2 DRAGONS INSIDE`); `IOU 1 DRAGON` note; toy robot; bin.
2. **Chat kit (TIP 8)** — party hat and fake moustache for Freebie, name tags `BESTFRIEND_4EVER` and
   `TOTALLY_A_KID`; clipboard `ALL ABOUT TOAST`; three luggage tags with tape; purple cardboard door on a stand;
   `BLOCK` / `REPORT` button post; grey `BLOCKED` box; blue `TOAST` badge; three bubble icons (badge,
   phone, house).
3. **FLING-A-SNACK dressing (TIP 9)** — pen fence, throw line, `COMMON` / `RARE` strips, pull-up bar,
   food stand with carrot basket, gold cushion, glass dome and toast slices (normal and double), backpack
   with chick heads, throw-meter card, `THROW POWER` and `CASH/SEC` chips.
4. **WHO THREW THE PIE? kit (TIP 10)** — night lighting for the shop; role cards (`INNOCENT`, `SHERIFF`,
   `PIE THROWER`, `HERO`); cream pie and pie-face state for any rig; `OUT` tag; blue soda squirter with
   glow and a water stream; donut coins; `ROUND` chip.
5. **Anchor kit (TIP 11)** — post with `PLAY` button and `ANCHOR` switch; blue anchor mark; dotted
   selection box; tape strips; `BUILD MODE` / `PLAYING` chip states; one double-size block.
6. **Lag kit (TIP 12)** — settings stand (switch and slider); three cardboard windows on sticks; sparkle,
   rainbow-rim and firework layers that the slider scales; stepped pose clock for one plot; loading ring;
   `COLLECT` floor button; giant donut; `FPS` counter with colour states.
7. **One `LOOP_POSE` object per Short** (shot 1 = last shot, CU on the face).

## Build-day checklist (per tip)

1. Re-open every source under "Facts used". Lines and cards still true? If not, stop and ask.
2. TIP 9 and TIP 10: is the game still on the front page of the charts? If it has collapsed, hold the Short.
3. Shot 1 still: head 60–70% of the width, hook text readable, the disaster visible without sound.
4. Grep the story for `subscribe`: there must be none. The recap shows `COMMENT "WORD"`.
5. Title ≤ 50 characters, one CAPS word. Cover: 4–5 words, series look, `MISTAKE #n` tag.
6. Tips live on search: fill the description (the line given above plus the three steps as text) and tags.
