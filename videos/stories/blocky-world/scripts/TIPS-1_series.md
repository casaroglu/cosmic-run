# Toast & Pixi — "Don't Be Toast" (tips series, set 1)

Read `../BIBLE.md` first. Camera names, gags and limits are defined there. Table format is the one in
`SHORTS.md` / `SHORTS-2_trending.md`: each row is one shot, "Dur" is seconds, lines are final and recorded
exactly. Six vertical Shorts (1080×1920) and one long outline (1920×1080).
Build order: TIP 1, TIP 2 (same set and props), TIP 5, TIP 3, TIP 4 (same map), TIP 6.

**Rules for this series (where they differ from the bible or set 2, this file wins):**

- **Engine:** hook → Toast does it wrong → **TOASTED!** → Pixi's three numbered steps → loop. The three
  steps replace "escalation ×3" and the small-print twist. Everything else in the bible still holds: one
  location, one fail screen, at most two CRASH, shots ≥ 0.8 s, Pixi warns once before and is right.
- **Every tip is true and checkable.** The facts were checked on 29 Nov 2026 (Roblox's own safety pages
  and common guides). Do not add numbers, menu names, prices, app names or "how to get it back" advice
  that is not in a line or a card below. If a fact has changed by build day, stop and ask.
- **Game details can change.** Anything about one real game (TIP 3, TIP 4) carries a small grey chip,
  bottom-left, `AT THE TIME OF THIS VIDEO`, and the line says the game's name once.
- **Real names:** the platform and real games are named **only in spoken lines and titles**. Everything
  that is *in the world* is our parody: our games (`SNATCH-A-YOLK`, `DONUT TYCOON`), our money (`BUX`),
  our lockers and signs. No logo, no official character, no copy of a real menu, page or game art. Every
  "screen" is a plain card in our own font.
  **One exception, to be confirmed by the user:** our 2D overlay text (never a prop in the world) may use
  the plain words `ROBUX` and `ROBLOX` in our own font where the tip is unclear without them. The full
  list: TIP 1's hook text, step card 1 and cover; the long video's title card, chapter 1 cards and
  thumbnail. `2-STEP VERIFICATION` and `SETTINGS > SECURITY` are plain descriptions and stay either way.
  If the answer is no: `ROBUX` → `BUX` in all of those, and the long's title card reads
  `BEGINNER MISTAKES` (the upload title keeps "Roblox"). Lines and titles do not change.
- **No URLs on screen**, real or invented. A fake site is a cardboard object.
- **Never show a path a kid could follow to a scam.** We show what the scam takes, not where to find it.
  Nothing here tells anyone to break rules, use glitches or install third-party tools.
- **Loop (as in set 2):** the last spoken line is *finished*. Boom (`impact`), hard cut to shot 1's exact
  picture (one shared pose object, without the hook text), Toast says `"Fu—"`, cut before it is a word.
  In this series the finished line is always **Toast repeating the mistake** right after the lesson; that
  is what causes the boom. The CTA is Pixi's line on the recap card, before Toast's last line.
- **Sound:** `sting`, `boing`, `pop`, `ding`, `tick`, `thud`, `impact`, `crash`, `stamp`, `click`, `bell`,
  `magic`, `door`, `footsteps`, plus laughs and burps from `sfx_lib/library.json`. Never whoosh, swish,
  zip or riser. Step cards arrive with `ding`, never with a transition sound.
- **Mute test:** every step is a card *and* a physical action (a padlock snaps on, an egg hatches). With
  the sound off a viewer must be able to write down all three steps.
- **Invented names** (`SNATCH-A-YOLK`, `DONUT TYCOON`, `BUX`, Freebie): check for an existing game or
  trademark before the first upload; if one has to change, change it in every script in this file.

---

## 1. Series bible

**Name:** **Don't Be Toast** (playlist: "Don't Be Toast — Roblox tips"). Better than "Pixi's Pro Tips":
it is the channel's own word, it is the CTA, and it already tells you who gets it wrong. "PRO TIP" stays
as the stamp inside each episode.

**Promise:** one mistake every beginner makes, the right way in three steps, under 40 seconds.

**Format (every Short, in this order):**

| Part | Time | What it is |
| --- | --- | --- |
| Hook | 0–1.5 s | Flash-forward of Toast, toasted, with 3–5 words of text |
| Wrong | ~10 s | Pixi warns once. Toast has a "loophole". It costs him, on a counter |
| Fail | ~2 s | The bible's **TOASTED!** screen, plus the series tag `MISTAKE #n` |
| Pro tip | ~1.3 s | Pixi rolls in. `PRO TIP` stamp |
| Steps 1-2-3 | ~12 s | One card and one action each, 3–5 s per step (long enough to read and to say slowly) |
| Recap + CTA | ~2.3 s | All three cards stacked. PIXI: "Subscribe. Don't be Toast." |
| Loop | ~4 s | Toast repeats the mistake in a finished line → boom → shot 1 → "Fu—" |

**Recurring visual gags (build once, same look every time):**

- **`PRO TIP` stamp** — green rounded rectangle, white text, rotated +6°, slams in at 55% width like the
  ban stamp (`stamp`). Green is the series colour: red = Toast's mistake, green = Pixi's fix.
- **Step cards** — a green tab with a big white number (`1`, `2`, `3`) and one line of dark text on a
  white card, at most seven words, upper case. The cost counter owns the top strip (0–8% of the height);
  step cards sit under it (12–30%), well above the caption band at 65%. A card stays for the whole step, then shrink into a stack in the top-left corner so that by step 3 all
  three are visible small. The recap is that stack growing back to full width.
- **`MISTAKE #n` tag** — small red tag pinned under the TOASTED! banner. `n` is the episode's number in
  the series and never resets: the channel is counting Toast's mistakes. The long video ends on the total.
- **The cost counter** — each episode's own number (items, eggs, rebirths) at the top, as in the bible.
- **Pixi's pointer** — she points at every card with one finger, the same pose as in T1 and T3.
- **Freebie** (TIP 1, TIP 2, long) — the series' scammer. The Toast rig, recoloured: grey hoodie with the
  hood up, square black sunglasses, a fixed wide smile, one thumb always up. Name tag above his head:
  `REAL_STAFF_100`. He is never scary and never wins after the steps. Voice `am_michael` +2 st, speed 1.2,
  a salesman.
- **The locker** (TIP 1, TIP 2, long) — Toast's account is a glass-door locker in the shop,
  `TOAST'S ACCOUNT`, with his things on three shelves. His **password is a big gold key** on a lanyard
  round his neck, tagged `PASSWORD`. What happens to the key is what happens to the account.

**Cover style:** the Gemini cover as for every Short. Left: Toast mid-disaster from the hook, drained to
the fail-screen grey. Right: Pixi in full colour, pointing, with the green `PRO TIP` stamp. Hook text of
4–5 words, top, white with dark outline, the key word in green. Small red `MISTAKE #n` tag in a corner so
the covers read as a numbered set in the playlist.

**Voices:** bible voices. Pixi's step lines are slow and flat: number, pause, the step.

---

## 2. Six Shorts

## TIP 1 — "Free Robux" (34 s)

**Idea:** a stranger offers free money for one tiny password. The machine prints nothing and the locker is empty.
**Facts used:** Roblox has no free Robux generators, sites or extensions; such offers are scams. Staff never
ask for your password. No official browser extensions exist.
**Set:** Donut Planet front area. On the left wall the locker `TOAST'S ACCOUNT`, full: a cap, a skateboard,
a plush Donutsaurus, coin stacks. Freebie's machine: a cardboard box on a trolley, painted gold, hand-written
`FREE BUX GENERATOR`, a slot marked `INSERT PASSWORD`, a crank, a paper-receipt mouth.
**Cast:** Toast (key round his neck), Pixi, Freebie.
**Counter:** top of frame, `TOAST'S ITEMS: 12` → `0`.

| # | Dur | Camera | Action | Line | Text / gag | Sound |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | MED | Flash-forward: Toast sits on the floor with the gold cardboard box upside down over his body, head and arms out, holding a receipt. Behind him the locker stands open and empty | TOAST: "Aaah!" | `HE WANTED FREE ROBUX` | `sting` |
| 2 | 3.1 | WIDE | The shop. The locker is full. Freebie wheels the gold box in through the door, thumb up. Pixi, by the counter, does not look up | FREEBIE: "Free Robux! I just need your password." | box and locker signs readable; `TOAST'S ITEMS: 12` | `door`, `ding` |
| 3 | 3.5 | MED | Toast lifts the key off his neck, smug. Pixi points at the box with one finger | PIXI: "It's a scam." TOAST: "It's free. That's the loophole." | — | — |
| 4 | 2.2 | INSERT | The key goes into the slot. The crank turns by itself. A receipt prints | — | receipt: `YOU GOT: 0 BUX` | `click`, `tick` ×3 |
| 5 | 2.4 | WIDE | Freebie takes the key out of the back of the box, opens the locker and sweeps every shelf into the box | — | counter spins `12` → `0` | `click`, `pop` ×3 falling, `tick` fast |
| 6 | 1.2 | CRASH | Toast sees the empty locker. Eyes pop | — | — | `boing` |
| 7 | 2.2 | MED | Freebie, wearing Toast's cap, tips the emptied box over Toast's head on his way out. Fail screen | — | **TOASTED!** + `MISTAKE #1` | `thud`, `crash` + `stamp` |
| 8 | 1.3 | MED | Pixi rolls in on her board and stops beside the box | PIXI: "Pro tip." | `PRO TIP` stamp | `stamp` |
| 9 | 3.8 | MED | Step 1. Pixi lifts the box off Toast and turns it to camera: empty cardboard, nothing inside | PIXI: "One. Free Robux generators don't exist. Always a scam." | card `1` `"FREE ROBUX" = ALWAYS A SCAM` | `ding` |
| 10 | 3.5 | MED | Step 2. Pixi hangs a new key on Toast's neck (tag `NEW PASSWORD`) and closes his hand around it | PIXI: "Two. Real staff never ask for your password." | card `2` `STAFF NEVER ASK FOR YOUR PASSWORD` | `ding` |
| 11 | 3.1 | MED | Step 3. A cardboard pop-up window on a stick rises from behind the counter: `INSTALL FREE BUX EXTENSION`. Pixi pushes its `X` and it folds flat | PIXI: "Three. No site. No extension. Close it." | card `3` `NO SITE. NO EXTENSION. CLOSE IT.` | `click`, `ding` |
| 12 | 2.3 | MED | Recap: the three cards stacked full width. Pixi points | PIXI: "Subscribe. Don't be Toast." | three cards + chip `SUBSCRIBE` | `ding` |
| 13 | 2.8 | MED | Toast nods, hand on his new key. The door opens: Freebie's thumb, then a bigger gold box, `FREE BUX GENERATOR 2`. Toast is already lifting the key | TOAST: "Never again. Ooh, version two." | — | `door` |
| 14 | 1.2 | MED | Boom. Shot 1's exact picture: Toast under the box, empty locker | TOAST: "Fu—" | cut before the word | `impact` |

**Loop:** "…Ooh, version two." (finished) → boom → shot 1 → "Fu—" → replay.
**Cover hook:** FREE ROBUX? YOU'RE TOAST. **Title:** "Free Robux generators: here's what you actually get (Roblox scam)".
**Note:** the box is never a website and nothing on it could be searched for. Step 2's new key is a
picture only; nobody says "change your password", because it is not on the fact list.

---

## TIP 2 — "Lock It Twice" (38 s)

**Idea:** a link promises a free pet and leads to a copy of Toast's own locker. One key is not enough.
**Facts used:** turn on 2-Step Verification (Settings > Security; authenticator app recommended). Add an
email you control. Fake login pages are spread through links on video sites and chat apps; only log in on
the official site. Staff never ask for your password or your 2-step code.
**Set:** Donut Planet front area, the locker on the left wall. By the door a **cardboard copy** of the
locker, slightly crooked, painted the same colour, name plate `TOAST'S ACC0UNT` (a zero for the O), and an
arrow sign on a stick: `FREE PET — LOG IN HERE`. Props for the fix: a chunky blue padlock marked `2-STEP`
with a small code window; Toast's phone showing a row of big digits and a shrinking ring; a paper envelope
`MY EMAIL`.
**Cast:** Toast (key round his neck), Pixi, Freebie.
**Counter:** top of frame, `LOCKS ON ACCOUNT: 1` → `2`.

| # | Dur | Camera | Action | Line | Text / gag | Sound |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | MED | Flash-forward: Freebie stands *inside* Toast's locker behind the glass, wearing Toast's cap, thumb up. Toast outside, drained to grey with a `GUEST` tag, both hands and his face flat on the glass | TOAST: "Aaah!" | `HE CLICKED THE LINK` | `sting` |
| 2 | 3.0 | WIDE | The shop. Real locker left, cardboard copy by the door with its arrow sign. Pixi points at the zero in the name plate. Toast already has the key in his hand | PIXI: "That's not your locker." | both name plates readable, the `0` in red; `LOCKS ON ACCOUNT: 1` | `ding` |
| 3 | 3.1 | CU | Toast, smug, eyes on the arrow sign | TOAST: "It says free pet. Signs don't lie." | — | — |
| 4 | 2.2 | INSERT | The key goes into the cardboard lock. A grey sleeve comes through a flap in the cardboard and takes it | — | `ACC0UNT` plate in frame | `click`, `pop` |
| 5 | 2.6 | WIDE | Freebie steps out from behind the copy, walks to the real locker, opens it with the key, steps in and puts on the cap. Toast's colours drain to grey and a `GUEST` tag pops over his head | — | `GUEST` tag | `click`, `pop`, `tick` |
| 6 | 1.2 | CRASH | Toast looks at his grey hands. Eyes pop | — | — | `boing` |
| 7 | 2.0 | MED | Toast runs at the locker. Freebie pulls the glass door shut and Toast hits it flat. Fail screen | — | **TOASTED!** + `MISTAKE #2` | `impact`, `crash` + `stamp` |
| 8 | 2.4 | MED | Pixi rolls in and the picture snaps back to shot 2's layout: Toast in colour with his key, the locker his, Freebie waiting by the copy. This is what to do *before* it happens | PIXI: "Pro tip. Before that happens." | `PRO TIP` stamp; green chip `DO THIS FIRST` | `stamp` |
| 9 | 3.4 | MED | Step 1. Pixi snaps the blue padlock onto the locker door. Its code window lights up | PIXI: "One. Settings, Security. Turn on 2-Step Verification." | card `1` `SETTINGS > SECURITY > 2-STEP VERIFICATION: ON`; `LOCKS ON ACCOUNT: 2` | `click`, `ding`, `tick` |
| 10 | 3.8 | MED | Step 2. Toast's phone shows the same digits as the padlock, with a ring that runs down. Pixi clips the `MY EMAIL` envelope to the locker | PIXI: "Two. Use an authenticator app. Add your own email." | card `2` `AUTHENTICATOR APP + AN EMAIL YOU CONTROL` | `ding` |
| 11 | 4.9 | MED | Step 3. Pixi tips the cardboard copy over with one foot: there is nothing behind it. She taps the real locker's name plate | PIXI: "Three. Only log in on the official site. Never from a link." | card `3` `OFFICIAL SITE ONLY. NEVER A LINK.` | `thud`, `ding` |
| 12 | 2.3 | MED | Recap: the three cards stacked. Pixi points | PIXI: "Subscribe. Don't be Toast." | three cards + chip `SUBSCRIBE` | `ding` |
| 13 | 4.2 | MED | Freebie tries a copied key in the locker: it turns, but the padlock holds. He turns to Toast, thumb up. Toast holds his phone out to him, screen first | FREEBIE: "Hi! Staff. What's the code?" TOAST: "Oh, staff! Here you go." | red chip `STAFF NEVER ASK FOR YOUR CODE` | `click` ×2 |
| 14 | 1.2 | MED | Boom. Shot 1's exact picture: Freebie in the locker, grey Toast on the glass | TOAST: "Fu—" | cut before the word | `impact` |

**Loop:** "Oh, staff! Here you go." (finished) → boom → shot 1 → "Fu—" → replay.
**Cover hook:** LOCK YOUR ACCOUNT TWICE. **Title:** "Do this before someone takes your Roblox account".
**Note:** the three steps are staged as prevention (shot 8 rewinds to before the theft). Nothing in this
Short may suggest that 2-Step gets a stolen account back. The padlock, phone and cards are our own shapes; nothing imitates the real settings page. The
digits (never say how many) on the phone and padlock change every time they are shown and are never read aloud. Shot 13's red
chip is the fourth lesson and must be readable for a full second.

---

## Shared parody game for TIP 3 and TIP 4: SNATCH-A-YOLK

Our version of the steal-an-egg genre. Vertical framing: the field runs *up* the frame.

- **Map:** a flat green square. At the bottom, **Toast's base**: a blue pad with a straw nest, a sign
  `TOAST'S BASE` and a small **treadmill**. Up the field, on alternate sides, three more bases (red, green,
  purple), each with its owner standing at the gate. Pixi's base (pink) is next to Toast's.
- **Eggs:** close to the blue base, a patch of **white eggs**, sign `COMMON`. At the far top, on a stone
  pedestal, one **gold egg** as tall as Toast's body, sign `LEGENDARY`. The way to it passes all three bases.
- **Rule of the game, on a board at the field's edge:** `GRAB AN EGG. GET IT HOME. ANYONE CAN SNATCH IT ON THE WAY.`
- **Hatching:** an egg set in a nest cracks into a **cube chick** (white egg: yellow chick; gold egg: gold
  chick with a crown) that pops a `+$` sprite once a second.
- **Players:** the T1 crowd rig at Toast's height, one hoodie colour each, a name tag (`xX_Yolk_Xx`,
  `eggboi`, `NotABot`). They never speak.
- **HUD (ours):** a `SPEED` chip beside whoever it belongs to; in TIP 4 a `PLAYERS` chip top-right.
- **Chip on every shot that shows a game detail:** `AT THE TIME OF THIS VIDEO`.

---

## TIP 3 — "The Greedy Egg" (38 s)

**Idea:** Toast walks the longest road on the map, slowly, with the most wanted egg in the game.
**Facts used (Steal An Egg, at the time of this video):** you carry a stolen egg to your base, where it
hatches into a pet that earns money; others can steal it on the way; plan the route; a close egg you get
home beats a great one you lose; speed upgrades (treadmill, trails) matter most.
**Set:** SNATCH-A-YOLK, as above.
**Cast:** Toast, Pixi, three players (red, green, purple).
**Counter:** top of frame, `EGGS LOST: 0` → `1` → `2` → `3`. Beside Toast, `SPEED: 1`.

| # | Dur | Camera | Action | Line | Text / gag | Sound |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | LOW | Flash-forward: three players in a pile on top of flat Toast. The top one holds the gold egg up in one hand. Toast's arm sticks out, still reaching for it | TOAST: "Aaah!" | `GREEDY = TOASTED` | `sting` |
| 2 | 3.0 | TOP | The whole map. A red dotted line runs from the blue base past all three bases to the gold egg. Pixi, at her nest, sets down a white egg | PIXI: "Take the close one." | rule board and `LEGENDARY` readable; `EGGS LOST: 0` | `ding` |
| 3 | 2.4 | CU | Toast, smug, pointing up the field | TOAST: "Close eggs are for beginners." | `SPEED: 1` | — |
| 4 | 2.6 | MED | Toast waddles down the field hugging the gold egg, slower than walking. The red player strolls beside him and lifts it out of his arms | — | `EGGS LOST: 1` | `footsteps` slow, `pop`, `tick` |
| 5 | 2.4 | MED | Again. He holds it over his head this time. Green and purple pass it between them over him like a ball | TOAST: "Hey!" | `EGGS LOST: 2` | `pop` ×2, `tick` |
| 6 | 2.4 | WIDE | Third egg, hidden under his hoodie: an egg-shaped bulge twice his width. He tiptoes. All three players turn their heads together | — | — | `footsteps` slow |
| 7 | 1.2 | CRASH | Toast, mid-tiptoe, eyes pop | — | — | `boing` |
| 8 | 2.0 | LOW | All three jump on him. The gold egg squeezes out of the pile into the top player's hand. Fail screen | — | **TOASTED!** + `MISTAKE #3`; `EGGS LOST: 3` | `thud` ×3, `crash` + `stamp` |
| 9 | 2.4 | MED | Pixi rolls in beside the pile | PIXI: "Pro tip. Steal An Egg." | `PRO TIP` stamp; chip `AT THE TIME OF THIS VIDEO` | `stamp` |
| 10 | 3.2 | MED | Step 1. Pixi runs on her base's treadmill; her chip climbs `SPEED: 1` → `5`; a pink trail appears behind her board | PIXI: "One. Speed first. Treadmill and trails." | card `1` `SPEED UPGRADES FIRST` | `tick` ×4, `ding` |
| 11 | 3.5 | TOP | Step 2. A short green dotted line draws itself from the pink base to the white eggs and back. No base on the way. The red line to the gold egg fades | PIXI: "Two. Plan the way home before you grab." | card `2` `PLAN THE WAY HOME FIRST` | `ding` |
| 12 | 4.9 | MED | Step 3. Pixi's white egg cracks in the nest: a yellow cube chick. `+$` pops from it, then again | PIXI: "Three. A close egg you keep beats a great one you lose." | card `3` `CLOSE EGG KEPT > GREAT EGG LOST` | `pop`, `tick` ×2, `ding` |
| 13 | 2.2 | MED | Recap: the three cards stacked. Pixi points | PIXI: "Subscribe. Don't be Toast." | three cards + chip `SUBSCRIBE` | `ding` |
| 14 | 3.5 | MED | Toast on his treadmill, `SPEED: 5`, counting on his fingers. Far behind him the gold egg glints on its pedestal. His head turns to it | TOAST: "Speed. Route. Close egg. Or the gold one." | glint on the gold egg | `ding` (small) |
| 15 | 1.2 | LOW | Boom. Shot 1's exact picture: the pile, the gold egg held up | TOAST: "Fu—" | cut before the word | `impact` |

**Loop:** "…Or the gold one." (finished) → boom → shot 1 → "Fu—" → replay.
**Cover hook:** STOP LOSING YOUR EGGS. **Title:** "Steal An Egg: why you keep getting robbed (Roblox, 3 fixes)".
**Note:** the players never cheat and never gloat: snatching is the game. Pixi says the real game's name
once (shot 9); nothing of the real game is drawn. Description line: "Game details as of late Nov 2026."

---

## TIP 4 — "The Quiet Server" (35 s)

**Idea:** the best egg on the map and eleven people who also want it. The fix is on the game's page, not in the game.
**Facts used (Steal An Egg, at the time of this video):** joining a server with fewer players makes big
eggs easier; on the game's Roblox page, sort the server list by fewest players.
**Set:** SNATCH-A-YOLK, same map, crowded: eleven players. In steps 1–2 the picture is a plain 2D card in
our font (not a copy of any real page): a title tile `SNATCH-A-YOLK`, a button `SERVERS`, then a list of
three rows with a bar each (`12/12`, `9/12`, `2/12`) and a switch `SORT: FEWEST PLAYERS`.
**Cast:** Toast, Pixi, eleven players (T1 crowd rig).
**Counter:** top-right chip, `PLAYERS: 12/12` → `2/12`.

| # | Dur | Camera | Action | Line | Text / gag | Sound |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | LOW | Flash-forward: Toast on tiptoe holding the gold egg above his head. Eleven players in a tight ring around him, all leaning in, all hands out | TOAST: "Aaah!" | `FULL SERVER. BAD IDEA.` | `sting` |
| 2 | 3.1 | WIDE | The map, busy: players run in every direction. The gold egg sits on its pedestal. Pixi points at the chip in the corner | PIXI: "This server's full." TOAST: "More players, more fun." | `PLAYERS: 12/12`, red | `ding` |
| 3 | 2.4 | MED | Toast lifts the gold egg. Every player on the map stops and turns to him at the same moment. A `!` pops over each head | — | eleven `!` | `pop` ×3, `sting` |
| 4 | 2.4 | TOP | Toast runs for the blue base with a tail of eleven players behind him, like a comet. The tail catches the head. A player trots off with the egg | — | — | `footsteps` fast, `pop` |
| 5 | 2.2 | MED | Second try: he lifts the egg and gets two steps | TOAST: "Mine! Mine—" | — | `pop` |
| 6 | 1.2 | CRASH | Third try. The ring is already closed around him. Eyes pop | — | — | `boing` |
| 7 | 2.0 | LOW | The ring falls in on him. The egg pops up out of the pile and lands in a hand. Fail screen | — | **TOASTED!** + `MISTAKE #4` | `thud` ×3, `crash` + `stamp` |
| 8 | 2.7 | MED | Pixi rolls in | PIXI: "Pro tip for Steal An Egg." | `PRO TIP` stamp; chip `AT THE TIME OF THIS VIDEO` | `stamp` |
| 9 | 3.2 | INSERT | Step 1. The 2D card: title tile `SNATCH-A-YOLK`, button `SERVERS`. Pixi's finger comes in from the side and presses the button | PIXI: "One. Open the game's page on Roblox." | card `1` `OPEN THE GAME'S PAGE` | `click`, `ding` |
| 10 | 3.8 | INSERT | Step 2. The list: `12/12`, `9/12`, `2/12`. Her finger flips the switch; the rows swap so `2/12` is on top and turns green | PIXI: "Two. Find the server list. Sort by fewest players." | card `2` `SERVER LIST → SORT: FEWEST PLAYERS` | `click`, `tick` ×2, `ding` |
| 11 | 3.8 | WIDE | Step 3. The same map, empty and quiet. Pixi lifts the gold egg and rolls home on her board. One player far away waves. The egg hatches in her nest: a gold chick with a crown | PIXI: "Three. Join the quiet one. Big eggs get easier." | card `3` `JOIN THE QUIET SERVER`; `PLAYERS: 2/12`, green | `pop`, `ding` |
| 12 | 2.2 | MED | Recap: the three cards stacked. Pixi points | PIXI: "Subscribe. Don't be Toast." | three cards + chip `SUBSCRIBE` | `ding` |
| 13 | 3.0 | MED | Toast alone on the quiet map with a gold chick in his nest. He looks left, right: nobody. A speech bubble rises from him as he says it | TOAST: "Too quiet. I'll invite everyone." | bubble `EVERYBODY JOIN!!`; chip starts to climb `2/12` → `7/12` | `tick` ×3 |
| 14 | 1.2 | LOW | Boom. Shot 1's exact picture: Toast, the egg, the ring of eleven | TOAST: "Fu—" | cut before the word | `impact` |

**Loop:** "Too quiet. I'll invite everyone." (finished) → boom → shot 1 → "Fu—" → replay.
**Cover hook:** JOIN THE QUIET SERVER. **Title:** "The server trick that makes Steal An Egg easier (Roblox)".
**Note:** `12/12` is our parody game's number, not a claim about any real game; never say a player count
aloud. Steps 1–2 are set dressing for "the game's page" and must not look like the real site: plain white
card, our font, pink and green only. Choosing a server is a normal feature, not a glitch. No loading
card between shots 10 and 11: the cut from the list to the empty map is the join.

---

## TIP 5 — "Don't Press It Yet" (36 s)

**Idea:** a button that resets everything and gives a bonus. Toast presses it every time it lights up.
**Facts used (any tycoon):** buy the early money upgrades first. Rebirth resets your progress for a
permanent bonus. Only rebirth when progress slows.
**Set:** new — **DONUT TYCOON**: two square grey plots side by side on a flat green ground, Toast's (blue
edge) in front, Pixi's (pink edge) behind and to the right so that it is always visible over his shoulder.
Each plot starts with one **dropper** (a tap that drops donuts), a **conveyor** and a **collector** box
`CASH`. Green floor pads with price signs: `DROPPER 2`, `FASTER BELT`. A red button on a pedestal,
`REBIRTH`, dark until it lights; in a finished factory the pedestal stands on the roof. Sign on the
pedestal: `REBIRTH: RESET EVERYTHING. KEEP A PERMANENT BONUS.` Floors are stacked boxes with open fronts.
**Cast:** Toast, Pixi.
**Counter:** top of frame, `REBIRTHS: 0` → `3`; under it, small, `CASH/SEC` (Toast's keeps falling back to 1).

| # | Dur | Camera | Action | Line | Text / gag | Sound |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | LOW | Flash-forward: Toast in mid-air, one finger still on the lit REBIRTH button, the three-floor factory under him breaking into cubes and vanishing from the bottom up | TOAST: "Aaah!" | `REBIRTHED TOO EARLY` | `sting` |
| 2 | 3.0 | WIDE | Both plots, one dropper each. Toast's REBIRTH button lights up. Pixi, stepping onto her `DROPPER 2` pad, points at his button without looking | PIXI: "Don't press it yet." | pedestal sign readable, red word `RESET`; `REBIRTHS: 0` | `ding` |
| 3 | 3.1 | CU | Toast reads the sign, smug | TOAST: "Reset, and keep a bonus? Free power." | — | — |
| 4 | 2.4 | MED | He presses. His dropper and belt break into cubes and vanish; one new dropper appears. Behind him Pixi's plot has two floors | — | `REBIRTHS: 1`; `CASH/SEC: 1` | `click`, `pop` ×3 falling, `tick` |
| 5 | 2.4 | MED | He buys one pad, the button lights, he presses again at once. Cubes. Behind him Pixi's plot has three floors and coins flying into the collector | TOAST: "Bonus!" | `REBIRTHS: 2`; `CASH/SEC: 1` | `click`, `pop` ×3 falling, `tick` |
| 6 | 2.2 | WIDE | Later: Toast finally has three floors too. He climbs onto his roof, arms up. The button on the roof lights | — | `CASH/SEC` climbing fast | `ding` |
| 7 | 1.2 | CRASH | His finger over the button. Eyes pop with joy | — | — | `boing` |
| 8 | 2.0 | LOW | He presses. The factory vanishes under his feet from the bottom up and he drops onto the bare plot. Fail screen | — | **TOASTED!** + `MISTAKE #5`; `REBIRTHS: 3` | `click`, `impact`, `crash` + `stamp` |
| 9 | 1.3 | MED | Pixi rolls in from her plot | PIXI: "Pro tip. Any tycoon." | `PRO TIP` stamp | `stamp` |
| 10 | 3.2 | MED | Step 1. Pixi steps on `DROPPER 2`, then `FASTER BELT`: a second tap, the belt speeds up, donuts pour into the collector | PIXI: "One. Buy the early money upgrades first." | card `1` `EARLY MONEY UPGRADES FIRST`; `CASH/SEC` jumps | `pop` ×2, `tick`, `ding` |
| 11 | 3.5 | INSERT | Step 2. The pedestal sign. Pixi's finger under each half in turn | PIXI: "Two. Rebirth resets you, for a permanent bonus." | card `2` `REBIRTH = RESET + PERMANENT BONUS` | `ding` |
| 12 | 3.4 | MED | Step 3. Above Pixi's factory a bar graph draws itself: bars rise steeply, then go flat. On the flat bars she presses her button | PIXI: "Three. Rebirth only when progress slows down." | card `3` `REBIRTH WHEN PROGRESS SLOWS`; the flat bars turn green | `tick` ×4, `click`, `ding` |
| 13 | 2.2 | MED | Recap: the three cards stacked. Pixi points | PIXI: "Subscribe. Don't be Toast." | three cards + chip `SUBSCRIBE` | `ding` |
| 14 | 3.5 | MED | Toast's plot: one dropper again, the button lit. One donut rolls down the belt, slowly. He watches it, then his hand moves to the button | TOAST: "When it slows down. That donut was slow." | — | `tick` (one) |
| 15 | 1.2 | LOW | Boom. Shot 1's exact picture: Toast in mid-air, finger on the button | TOAST: "Fu—" | cut before the word | `impact` |

**Loop:** "…That donut was slow." (finished) → boom → shot 1 → "Fu—" → replay.
**Cover hook:** DON'T PRESS REBIRTH YET. **Title:** "Roblox tycoons: when to rebirth (not the second you can)".
**Note:** no numbers for the bonus and no prices are spoken; price signs show `$` and digits too small to
read except in INSERTs, where they are not needed. Pixi's plot growing behind Toast in shots 4–5 is the
whole argument with the sound off: keep it in frame and in focus.

---

## TIP 6 — "First Game: Make an Obby" (38 s)

**Idea:** Toast's first game is an open world with a hundred cars and dragons. Pixi's is three blocks and a flag, and it is finished.
**Facts used:** an obby is the easiest first project (less building and scripting). Roblox Studio's Obby
template has reusable checkpoint code. Playtest often. After the obby, a tycoon.
**Set:** new — **BUILD MODE**: a grey gridded floor to the horizon under a plain pale sky, a chip in the
corner `BUILD MODE`. Toast in a yellow hard hat with a hammer. An easel with his plan:
`MY FIRST GAME: OPEN WORLD + 100 CARS + DRAGONS`. Things he "builds" are all half-finished: half a car
(two wheels, no back), a grey dragon in a T-pose with no wings, a door in a frame with no house, one piece
of road. Pixi's course: a start pad, three coloured blocks at jump distance, a finish flag. A wooden crate
stencilled `OBBY TEMPLATE`. **Checkpoints** are flat glowing green pads with a tick on them.
**Cast:** Toast, Pixi.
**Counter:** top of frame, two lines: `TO-DO: 3` → `300` → `9,999` and `FINISHED: 0`.

| # | Dur | Camera | Action | Line | Text / gag | Sound |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.5 | LOW | Flash-forward: a leaning tower of half-built things (half car, wingless dragon, door, road) tipping over Toast. He holds the hammer up against it | TOAST: "Aaah!" | `FIRST GAME. TOO BIG.` | `sting` |
| 2 | 3.0 | WIDE | The empty grid. Toast at his easel, hammer on his shoulder. Beside him Pixi sets down a start pad and one block | PIXI: "Start small." | easel readable, red `100` and `DRAGONS`; `TO-DO: 3`, `FINISHED: 0` | `ding` |
| 3 | 2.2 | CU | Toast taps the easel with the hammer | TOAST: "Small? I'm making everything." | — | `click` |
| 4 | 2.6 | MED | He hammers the ground three times: half a car, the wingless dragon, the door. Each pops up unfinished and he moves on | — | `TO-DO: 300` | `pop` ×3, `tick` |
| 5 | 2.6 | WIDE | No room left, so he stacks them. The pile is three times his height and leans. He adds the piece of road on top | TOAST: "Almost done." | `TO-DO: 9,999`; `FINISHED: 0` flashes | `thud` ×2, `tick` fast |
| 6 | 1.2 | CRASH | The pile's shadow covers him. Eyes pop | — | — | `boing` |
| 7 | 2.0 | LOW | The pile comes down on him. The dragon lands last, still in its T-pose. Fail screen | — | **TOASTED!** + `MISTAKE #6` | `impact`, `crash` + `stamp` |
| 8 | 2.7 | MED | Pixi rolls in | PIXI: "Pro tip. First game? An obby." | `PRO TIP` stamp | `stamp` |
| 9 | 3.8 | MED | Step 1. Pixi puts down the third block and plants the finish flag. The counter's second line changes | PIXI: "One. Make an obby first. Less building, less scripting." | card `1` `FIRST GAME = AN OBBY`; `FINISHED: 1` | `pop`, `ding` |
| 10 | 5.3 | MED | Step 2. She opens the crate. Three glowing checkpoint pads hop out and snap onto the start pad and two blocks | PIXI: "Two. In Roblox Studio, the Obby template has checkpoint code you can reuse." | card `2` `START FROM THE OBBY TEMPLATE`; crate stencil readable | `pop` ×3, `ding` |
| 11 | 3.2 | MED | Step 3. Pixi runs the course, misses the last jump, reappears on the nearest checkpoint, slides that block a little closer and makes it | PIXI: "Three. Playtest often. Fix it. Play again." | card `3` `PLAYTEST OFTEN`; a small `PLAYTESTS: 1` → `2` | `thud`, `magic`, `ding` |
| 12 | 3.1 | MED | Recap: the three cards stacked, and under them a fourth, smaller, grey | PIXI: "Next, a tycoon. Subscribe. Don't be Toast." | three cards + `NEXT: A TYCOON` + chip `SUBSCRIBE` | `ding` |
| 13 | 3.8 | MED | Toast stands in front of his own clean three-block obby, flag and all, proud. Then he unrolls the plan from behind his back | TOAST: "Fine. An obby. With a hundred cars. And dragons." | `FINISHED: 1`; the plan now reads `OBBY + 100 CARS + DRAGONS` | `ding` (small) |
| 14 | 1.2 | LOW | Boom. Shot 1's exact picture: the tower tipping over Toast | TOAST: "Fu—" | cut before the word | `impact` |

**Loop:** "…And dragons." (finished) → boom → shot 1 → "Fu—" → replay.
**Cover hook:** MAKE AN OBBY FIRST. **Title:** "Your first Roblox game should be an obby. Here's why".
**Note:** BUILD MODE is a bare grid, not a picture of any real editor: no toolbars, no windows, no menus.
The only named real things are "Roblox Studio" and "Obby template", spoken once. Do not show code.

---

## 3. Long video — "Roblox Beginner Mistakes (Don't Be Toast)" (about 6:40, 1920×1080)

Outline in the `LONG-02` style. Six chapters, each one mistake and its fix. The Shorts above are the
chapters' short forms: reuse their sets, props and step cards, but restage for 16:9 and do not paste the
Shorts in. In 16:9 the step cards sit on the right third; Pixi stands left of them.

### Spine

- **Want:** Toast made a new account this morning (`DAY 1`). He wants to be "a pro by tonight".
- **Device:** Pixi's clipboard, `BEGINNER CHECKLIST`, six empty boxes. A box is ticked only when Toast
  can say the fix back. Each tick is a `ding` and the chapter's cards shrink onto the clipboard.
- **Engine:** every chapter is mistake → a small `TOASTED` stamp (40% width, no freeze, no grade) → fix.
  The full bible fail screen is used **once**, in chapter 6.
- **Always on screen:** top-left `MISTAKES: 0/6`, yellow, pops on every change; top-right `DAY 1` and a
  clock that runs from 9:00 to 21:00 across the film.
- **Set-ups that pay off:** the blue `2-STEP` padlock (chapter 2 → ending); Freebie's sunglasses under
  three different disguises (chapters 1–3 → Toast recognises them in the ending); the wingless T-pose
  dragon (cold open → chapter 6 → the finish-line statue).
- **What Toast learns (one thing):** if a stranger is giving it away, he is the one being taken.
- **Travel between places:** the `JOINING SERVER…` loading card from Long 2; each loading tip is a real
  tip from the next chapter.

### Cold open (0:00–0:20)

| Beat | Picture | Lines |
| --- | --- | --- |
| 1 | Flash-forward to chapter 6, beat 3 (same picture, shared pose): on the grey grid the pile of half-built things comes down on Toast, the wingless dragon last. HUD: `MISTAKES: 6/6` | TOAST: "In my defence, it was almost done." |
| 2 | Pixi's hand holds the clipboard into frame: six empty boxes | PIXI: "Six mistakes. One day. Let's go back." |
| 3 | Title: **ROBLOX BEGINNER MISTAKES**, under it in green `(DON'T BE TOAST)`. The clock spins back to 9:00 | — |

### Chapter 1 — "Free" Robux (0:20–1:20) · shop

| Beat | Picture | Lines |
| --- | --- | --- |
| 1 | 9:00. The locker, new and nearly empty: one cap. Toast polishes the key on his neck | TOAST: "Day one. By tonight: legend." |
| 2 | Freebie wheels in the gold box, `FREE BUX GENERATOR`. Name tag `REAL_STAFF_100` | FREEBIE: "Free Robux! I just need your password." |
| 3 | Pixi warns, Toast hands over the key. The receipt prints `YOU GOT: 0 BUX`. Freebie leaves wearing the cap | PIXI: "It's a scam." TOAST: "It's free. That's the loophole." |
| 4 | Small `TOASTED` stamp. `MISTAKES: 1/6` | — |
| 5 | Fix, three cards: `"FREE ROBUX" = ALWAYS A SCAM` · `NO GENERATOR, NO SITE, NO EXTENSION` · `STAFF NEVER ASK FOR YOUR PASSWORD`. Pixi shows the box is empty cardboard | PIXI: "There is no generator. No site, no extension, no exceptions. And real staff never ask for your password." |
| 6 | Toast says it back, badly. Box one ticked | TOAST: "Free is… a scam. Unless it's really free." PIXI: "No." TOAST: "Free is a scam." |

### Chapter 2 — One key, one fake door (1:20–2:30) · shop

| Beat | Picture | Lines |
| --- | --- | --- |
| 1 | Toast has a new key. By the door, the cardboard locker `TOAST'S ACC0UNT` and the sign `FREE PET — LOG IN HERE`. A man in a pet-shop apron stands beside it: Freebie's sunglasses | TOAST: "This one's different. This one is a pet." |
| 2 | Key into the cardboard lock; the grey sleeve takes it. Freebie walks into the real locker. Toast drains to grey, `GUEST` | — |
| 3 | Small `TOASTED` stamp. `MISTAKES: 2/6` | PIXI: "You logged in to a cardboard box." |
| 4 | Fix, staged as prevention: a green `REWIND` chip, the clock runs back one minute, Toast is in colour with his key and the locker is his. Then Pixi snaps on the blue padlock; the phone shows the code; the envelope `MY EMAIL`; she tips the copy over. Cards: `SETTINGS > SECURITY > 2-STEP VERIFICATION: ON` · `AUTHENTICATOR APP + AN EMAIL YOU CONTROL` · `OFFICIAL SITE ONLY. NEVER A LINK.` | PIXI: "Rewind. Do this first. Settings, Security, 2-Step Verification. Use an authenticator app, and add an email that's yours. And only log in on the official site, never from a link in a video or a chat." |
| 5 | Freebie tries a copied key: it turns, the padlock holds. He asks for the code. Toast starts to read it out; Pixi turns the phone face down with one finger. Card: `STAFF NEVER ASK FOR YOUR CODE` | FREEBIE: "Staff. What's the code?" TOAST: "It's four, n—" PIXI: "Staff never ask." |
| 6 | Box two ticked | TOAST: "Two locks. Zero codes for strangers." |

### Chapter 3 — The real-money trade (2:30–3:15) · shop

| Beat | Picture | Lines |
| --- | --- | --- |
| 1 | The locker has one rare thing now: a gold cap under a small glass dome, tag `RARE`. A man in a suit and Freebie's sunglasses opens a briefcase: stacks of paper, a band on each: `REAL MONEY` | FREEBIE: "Real money for the hat. You go first." |
| 2 | Toast hands over the cap. The briefcase shuts; what he is left holding is one paper stack. He fans it: blank paper and one note, `IOU` | TOAST: "This is the best trade of my— it's blank." |
| 3 | Small `TOASTED` stamp. `MISTAKES: 3/6` | — |
| 4 | Fix, one card (the only fact we have, so only one): `REAL-MONEY TRADE OFFER = COMMON SCAM` Pixi closes an empty second briefcase with her foot | PIXI: "Someone offers real money for your items? That's a common scam. Say no." |
| 5 | Box three ticked | TOAST: "No money. Got it. …I had money?" |

### Chapter 4 — The greedy egg in the full server (3:15–4:35) · SNATCH-A-YOLK

Loading card tip: `TIP: THE BEST EGG IS THE ONE THAT GETS HOME.`

| Beat | Picture | Lines |
| --- | --- | --- |
| 1 | WIDE, the map across the frame, base left, gold egg far right, eleven players. Chip `AT THE TIME OF THIS VIDEO` | PIXI: "Steal An Egg. The most-played game when we made this. Grab an egg, get it home, it hatches into a pet that earns." |
| 2 | Toast ignores the white eggs and marches for the gold one at `SPEED: 1`. Lost once (one player), twice (passed over his head), three times (the whole server piles on) | TOAST: "Close eggs are for beginners." |
| 3 | Small `TOASTED` stamp. `MISTAKES: 4/6`. `EGGS LOST: 3` | — |
| 4 | Fix A, in the game: treadmill and trail (`SPEED UPGRADES FIRST`), the short green route (`PLAN THE WAY HOME FIRST`), the white egg hatching (`CLOSE EGG KEPT > GREAT EGG LOST`) | PIXI: "Speed first: treadmill, trails. Plan the way home before you grab. And a close egg you keep beats a great one you lose." |
| 5 | Fix B, outside the game: the 2D server card, sorted, `2/12` on top (`SERVER LIST → SORT: FEWEST PLAYERS`). The quiet map; now Toast walks the gold egg home untouched | PIXI: "Want the big egg? On the game's page, sort the servers by fewest players. Fewer people, fewer hands." |
| 6 | Bonus beat: three yellow chicks in Pixi's nest hop together and become one silver chick (`3 IDENTICAL PETS → FUSE → RARER PET`) | PIXI: "And three identical pets fuse into a rarer one." TOAST: "I have zero identical pets." |
| 7 | Box four ticked | — |

### Chapter 5 — The rebirth button (4:35–5:30) · DONUT TYCOON

Loading card tip: `TIP: A BUTTON THAT LIGHTS UP IS NOT AN ORDER.`

| Beat | Picture | Lines |
| --- | --- | --- |
| 1 | Two plots. Toast spends his first coins on a pad `GOLD TOAST STATUE`; Pixi buys `DROPPER 2`. Her `CASH/SEC` doubles, his does not move | TOAST: "First, the important things." |
| 2 | His REBIRTH button lights. He presses it three times in a row, each time with less factory. Pixi's plot grows a floor per press | TOAST: "Reset, and keep a bonus? Free power." |
| 3 | Small `TOASTED` stamp as the third factory vanishes under him. `MISTAKES: 5/6` | — |
| 4 | Fix, three cards with Pixi's plot as the proof: `EARLY MONEY UPGRADES FIRST` · `REBIRTH = RESET + PERMANENT BONUS` · `REBIRTH WHEN PROGRESS SLOWS` (the bar graph going flat) | PIXI: "Buy the early money upgrades first. Rebirth resets everything for a permanent bonus, so it's worth it when your progress slows down. Not when the button lights up." |
| 5 | Box five ticked. Toast sits on his hands next to the lit button | TOAST: "It's still lit." PIXI: "I know." |

### Chapter 6 — The first game that was too big (5:30–6:15) · BUILD MODE

Loading card tip: `TIP: FINISHED AND SMALL BEATS HUGE AND NEVER.`

| Beat | Picture | Lines |
| --- | --- | --- |
| 1 | The grey grid. Easel: `MY FIRST GAME: OPEN WORLD + 100 CARS + DRAGONS` | TOAST: "I'm done playing games. I'm making one. All of them, in one." |
| 2 | Half a car, a wingless T-pose dragon, a door. `TO-DO: 9,999`, `FINISHED: 0`. The pile leans | PIXI: "Start small." TOAST: "Almost done." |
| 3 | The pile falls. **Full fail screen: TOASTED!** `MISTAKES: 6/6` | — |
| 4 | Fix: Pixi's three blocks and a flag; the `OBBY TEMPLATE` crate and its checkpoint pads; she playtests, falls, fixes, passes. Cards: `FIRST GAME = AN OBBY` · `START FROM THE OBBY TEMPLATE` · `PLAYTEST OFTEN` · small `NEXT: A TYCOON` | PIXI: "First game: an obby. Less building, less scripting. Roblox Studio's Obby template already has the checkpoint code. Playtest often. When that's done, try a tycoon." |
| 5 | Toast builds three blocks and a flag. `FINISHED: 1`. He puts the dragon at the finish line as a statue. Box six ticked | TOAST: "It's a feature." |

### Ending — Day one, 21:00 (6:15–6:40) · shop

| Beat | Picture | Lines |
| --- | --- | --- |
| 1 | Night. The clipboard: six ticks. The locker: the padlock, one white-egg chick plush, nothing else. A new kid comes in, grey, `GUEST`, `DAY 1` over his head, key on a lanyard | — |
| 2 | Freebie wheels in the gold box, in a fourth disguise (party hat). The kid lifts his key. Toast's hand comes down on it | FREEBIE: "Free Robux! I just need—" TOAST: "Nice sunglasses." |
| 3 | Toast, to the kid, counting on his fingers while the six cards flick past small on the right | TOAST: "It's a scam. It's always a scam. Staff never ask. Lock it twice." |
| 4 | Freebie backs out through the door. `MISTAKES: 6/6` does not move. Pixi ticks a seventh box she has just drawn: `TEACH SOMEONE` | PIXI: "Seven." |
| 5 | Tag. Toast, proud, to the kid, pointing at the lit REBIRTH button on a poster. Pixi slaps the green card over the poster without looking: `REBIRTH WHEN PROGRESS SLOWS`. `MISTAKES: 6/6` wobbles and holds | TOAST: "Now. Rebirth. You press it the second it lights up." PIXI: "Toast." |

### End card (6:40–6:50)

The six step-card stacks as a 3×2 grid, each with its `MISTAKE #n` tag, for a screenshot. Text:
`WHICH ONE GOT YOU? COMMENT THE NUMBER.` Under it, grey: `GAME DETAILS AS OF LATE NOV 2026.`

### Notes for the build

- Chapters for the description: Free Robux · Fake login + 2-Step · Real-money trades · Steal An Egg ·
  Tycoon rebirth · Your first game.
- Thumbnail idea: grey Toast under the pile with the wingless dragon, Pixi in colour holding the clipboard with six
  red crosses, text `6 BEGINNER MISTAKES`, green `PRO TIP` stamp.
- Pixi's fix lines are the only place facts are spoken. Record them exactly; do not let a rewrite add a
  number, a menu name or a promise. Chapter 3 has one card on purpose.
- Chapter 4, beat 1: "the most-played game when we made this" is true for November 2026; the chip stays on
  for the whole chapter. If the film ships later than December, re-check or cut the phrase.
- Mute test: every chapter must read as key/egg/factory lost → green cards → tick on the clipboard.
- Music by place, as in Long 2: `mischief` (shop), `happy` (SNATCH-A-YOLK), `tense` under each mistake.

---

## 4. New assets to build

Reused as they are: Donut Planet front area, fail screen, counter, banner and stamp (`ui.js`), `GUEST`
tag, `JOINING SERVER…` loading card, tile-flip break-apart (for the vanishing factory), crowd-rig kid
(T1) as players, T-pose and the Turbo City car (cut in half) for TIP 6, Donutsaurus rig recoloured grey
for the wingless dragon, Pixi's pointing pose, speech bubble, `solid` / `unclip` staging.

1. **Tips UI kit** — green `PRO TIP` stamp; step card (number tab + one line) with the shrink-to-stack
   and recap states; `MISTAKE #n` tag; grey `AT THE TIME OF THIS VIDEO` chip; `SUBSCRIBE` chip; small
   `TOASTED` stamp for the long video; 16:9 layout of all of them.
2. **Account kit** — glass-door locker `TOAST'S ACCOUNT` with twelve small items; gold `PASSWORD` key on
   a lanyard (and `NEW PASSWORD` tag); blue `2-STEP` padlock with a code window; phone with digits
   and ring; `MY EMAIL` envelope; cardboard copy `TOAST'S ACC0UNT` with flap and arrow sign; grey
   "guest" material state for Toast.
3. **Freebie** — recolour of the Toast rig (grey hood up, square sunglasses, fixed smile, thumb-up pose,
   name tag) and four clip-on disguises (cap, apron, suit, party hat); gold cardboard generator on a
   trolley with slot, crank and receipt (plus the bigger `2`); cardboard pop-up window on a stick;
   briefcase with paper stacks (long only).
4. **SNATCH-A-YOLK map** — green field, five base pads with nests and gates, treadmill, rule board,
   pedestal; white and gold eggs; cube chick in yellow, silver and crowned gold; `+$` sprite; `SPEED`
   and `PLAYERS` chips; dotted route lines for the TOP shot; pink trail; the 2D server card (title tile,
   `SERVERS` button, three rows, sort switch).
5. **DONUT TYCOON plot** — plot with coloured edge, dropper, conveyor, collector, floor pad with price
   sign, stackable open-front floor, `REBIRTH` button on a pedestal with its sign (lit and dark), bar
   graph, `REBIRTHS` and `CASH/SEC` counters, gold Toast statue (long only).
6. **BUILD MODE** — gridded floor and pale sky, hard hat, hammer, easel with two plan texts, door in a
   frame, road piece, start pad, three obby blocks, finish flag, `OBBY TEMPLATE` crate, checkpoint pad,
   `TO-DO` / `FINISHED` counter.
7. **One LOOP_POSE object per Short** (shot 1 = last shot), and Pixi's clipboard with seven boxes (long).
