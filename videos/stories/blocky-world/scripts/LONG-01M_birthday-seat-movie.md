# Long #1 (Movie): "Your Birthday Picks Your Seat FOREVER: The Movie" (about 3:55–4:10, 1920×1080)

Read `../BIBLE.md`, then `ITT-01_birthday-seat.md` (screen mechanics, sets, cast, build notes: all
still apply) and `../research/WHY_THEIRS_WORK.md` (the rules this script follows). Each row is one
shot. "Dur" is seconds. Lines are final and recorded exactly. Where this file and ITT-01 disagree,
this file wins.

## Header

- **Title (48 chars, hook complete at char 37):** `Your Birthday Picks Your Seat FOREVER: The Movie`
- **Turkish (47):** `Doğum Günün Sıranı SONSUZA DEK Belirliyor: Film`
- **Spanish (56):** `Tu Cumpleaños Elige Tu Asiento PARA SIEMPRE: La Película`
- **Description, first line:** `In this town, your birthday picks your seat. Forever. I got the dinosaur.`
  Second line: `The full story of the Short, re-shot in widescreen with new scenes.` Then the chapters.
- **Chapters (7):**
  - `0:00 The worst seat in town`
  - `0:31 How this town works`
  - `1:07 Dee, 364 days away`
  - `1:28 Four bad ideas`
  - `2:14 It says closest`
  - `2:48 Bolting day`
  - `3:33 The chair said no`
- **Comment ask:** on screen only, never spoken, month only: `WHAT MONTH ARE YOU? COMMENT IT` at 1:04
  (shot 21) and `COMMENT YOUR MONTH` from 3:44 (shots 67–68, where shot 68 also shows the next rule). Pinned comment: `Which month are you? One word.`
- **Related video / end screen:** the ITT-01 Short links here as its "related video". End screen on shot 68.
- **Length:** 235.0 s on paper, 68 shots; multi-sentence lines ran slow in ITT-01, so expect up to 4:10. 27 rows reuse ITT-01 voice takes; 39 rows carry new
  Toast narration (335 words, about 2 min at his pace), plus 5 new in-scene lines and the chair's "NOPE!".

## Thumbnail brief (1280×720, engine still, checked with `videos/tools/thumb_check.py`)

Both competitors use **no text** and one to three huge faces (see the research file). Our adopted rule
asks for a 3–5 word hook. So build two and run YouTube's "Test and compare", one variable:

- **A (no words), three elements:** (1) left 50%: Toast's face, `sad`, head about 45% of frame height,
  tag `JAN 1`; (2) Donutsaurus's head pressed against his, chewing; (3) right 40%: Brick, `shock`, shot
  upward on a stretched red coil, tag `DEC 29`. No table, no tray, no chair back. Background: flat peach wall left, mint
  right, split on a slight diagonal. Colours: peach `#FFD3B6`, mint `#BDECD6`, coil red `#E5383B`.
  The only text is the two date tags, which belong to the world.
- **B (two words):** the same picture plus `WRONG SEAT.` in white with a black outline, top right,
  above Brick, not over any face.
- Both: nothing in the bottom-right corner (duration badge), at most three elements, must read at
  phone size next to a TeamDeam thumbnail.

## The hook (0:00–0:31)

| Window | Job | Shots | What the viewer gets |
| --- | --- | --- | --- |
| 0–5 s | Pattern break, readable muted | 1–2 | A kid is fired out of a chair into a basketball hoop. `HE SAT IN MY SEAT.` Chairs punish people here |
| 5–15 s | The rule, then the promise | 3–6 | The rule sentence on screen (ITT-01's opening, which held 67.3% on the Short). Then: worst seat, best seat by Friday, rule not broken |
| 15–31 s | The stakes | 7–11 | What the seat costs him (every lunch), who he wants (Dee, `364 DAYS`), and the deadline (`FRIDAY: ALL SEATS BOLTED DOWN`, `4 DAYS LEFT`) |

**Two openings for the first 5 seconds:**

- **A, "The hoop" (chosen).** Frame 0 is the film's last gag: Brick in mid-air over the coil, then stuck
  in the hoop. Why:
  1. it reads with the sound off;
  2. it shows the rule's consequence but not the loophole: no ring, no Dee, no green chip in frame;
  3. it raises the question the promise answers ("whose seat, and why does a chair do that?");
  4. it is ITT-01 shot 25 with a new camera, so the sample is cheap.
  It follows the Slowpoke model (result first, rule at 18 s). Shot 65 repeats it exactly.
  This is a flash-forward, which ITT-01 dropped and our failed longs used. It differs in three ways:
  it shows the rule's own punishment, the rule sentence starts at 4.8 s, and no title card follows.
- **B, "The face" (fallback).** Start on shot 3: ITT-01's own first frame, Toast's sad face, `JAN 1`, the
  rule text, the dinosaur eating. This is the TeamDeam model (rule spoken at 0:00). It costs nothing:
  drop shots 1–2 and the film is 4.8 s shorter. Render both cuts of the 20 s sample and let the owner
  choose before the full build.

## 16:9 layout (replaces ITT-01's vertical positions)

- One-word captions: centred, 78–90% height. Nothing from the text column in that band.
- Heads between 18% and 62% height. CU: head at most 60% of frame **height**. MED is the default.
- Tags 0.25 m above heads; gap chips between tags; day card and `DAYS LEFT` chip top-left, 5–16% height;
  counters top-right, 5–14% height; hook text and bubbles in the top band, 4–16% height.
- Every reused ITT shot gets a second, 16:9 camera (plan, section 4). Use the extra width for the
  neighbour on each side, never for empty wall.

## Rules for this film

- ITT-01's series rules stand, with one exception: the flash-forward in shots 1–2 and 6 (one narrator, mouth shut while narrating, tags always on, no romance,
  sound list, no whoosh, cuts silent). Shots run 2–5 s; shots 23 and 68 run longer.
- **Line numbers:** "REUSE line N" means entry N (0–27) of `~/cizgi/toast-itt01/work/lines.json`, the
  recorded ITT-01 takes, used as they are. Line 0 is cut between "birthday" and "is" as before.
  Line 26 is used twice on purpose (shots 2 and 65). Line 6 is followed by a 1.2 s silent tail.
- **NEW** lines: Toast, same voice and tempo as ITT-01 (Chatterbox, whisper-checked). New in-scene
  lines, lip-synced: Brick and crowd "Dino boy!" (shot 20), The Admin "Rejected." (28), Pixi "Not
  closest on his chart." (47), Brick "Bye, January." (53), the leap-day kid "I've been standing since
  2024." (62).
- **Signature sound, `chair_nope`:** every eject is the chair shouting **"NOPE!"**: one short, loud,
  cartoon voice (free and local: Kokoro `bm_george` +7 st, 0.35 s, hard start) on top of `boing`, with a
  red `NOPE!` bubble from the coil. Five times, louder each time; in shot 65 every chair in the ring
  shouts it together. It replaces plain `boing` on ejects. Pinned-comment option: `NOPE!`
- **The clock:** from shot 11 to shot 49 a `DAYS LEFT` chip stays top-left on every cafeteria and
  hallway shot (4, 3, 2, 1, then `HOURS LEFT: 9`), redder each day. The bolt pile by the cafeteria wall
  grows each day (shots 27, 29, 31, 35, 49). In the gym the `BOLTING IN` counter takes over.
- **Place or scale changes at least every 5 s.** No two neighbouring shots share both set and camera
  size; check on the contact sheet.
- **Spring-eject count:** shots 1, 16, 33, 36, 65. Shot 33 is the biggest before the finale; 65 equals 1.
- **A new beat about every 30 s:** 0:00 hoop · 0:26 deadline · 0:31 the town · 1:04 comment ask ·
  1:07 Dee · 1:28 Monday · 1:52 chair-carry eject · 2:10 napkin · 2:14 night · 2:34 "closest" ·
  2:50 countdown · 3:08 ring · 3:25 verdict · 3:38 hoop again. Check these against the Time column
  after the voice pass.

## Shots

| # | Time | Dur | Shot | Picture | On-screen tags / chips / text | Line (narration unless marked) | SFX | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | **0:00** | | | **Chapter: The worst seat in town** | | | | |
| 1 | 0:00 | 2.6 | WIDE | Gym. **Frame 0, no fade:** Brick is already in the air above an empty red chair, `shock`, arms and legs spread, the red coil fully extended under him. At 0.5 s he jams waist-deep in the basketball hoop; legs kick. The chair wobbles. Brick is 30% of frame height; the hoop is centre-right. The ring of the table is OUT of frame (camera low, behind the chair, looking up at the gym wall). | Top band, from frame 0: `HE SAT IN MY SEAT.` (`MY SEAT` yellow). Red bubble from the coil, frames 0-20: `NOPE!` Tag `DEC 29` stuck up at the hoop. Chair plate `JAN 1` flashing red | NEW: That's Brick. He sat in my seat. | **`chair_nope`** (frame 0), `impact`, `bell` | ITT 25 re-framed |
| 2 | 0:02 | 2.2 | MED | Same place. Toast stands beside the wobbling chair, `deadpan`, looks up at the hoop, then turns to camera and shrugs. Gym wall pads behind him only: no table, no Dee | Tag `JAN 1`; chair plate `JAN 1` | REUSE line 26: The chair said no. | `thud` (one shoe lands) | NEW |
| 3 | 0:04 | 2.3 | CU | Cafeteria. Toast `sad`, eyes slide right, slow `blink`. Crumbs fly in from frame right. Head on the left third, rule text on the right two-thirds | Rule text from the first frame of the shot: `SIT NEXT TO THE` / `CLOSEST BIRTHDAY.` / `FOREVER.`; tag `JAN 1` | REUSE line 0 (first half): In this town, you sit next to whoever's birthday | `sting` (soft), `pop` per crumb | ITT 1 |
| 4 | 0:07 | 3.3 | MED | Toast and Donutsaurus side by side. Donutsaurus `happy`, half of Toast's sandwich in his mouth. Toast `deadpan`, empty plate. The rule text shrinks onto the wall as the rule sign | Tags `JAN 1`, `JAN 2`; green chip `1 DAY`; rule sign | REUSE line 0 (second half): is closest to yours. Forever. | `ding`, `pop` (gulp) | ITT 2 |
| 5 | 0:10 | 2.6 | WIDE | The long table from Toast's end, running into the distance. Toast small at the near end, Donutsaurus leaning on him. A hand-drawn yellow arrow points at him | `WORST SEAT IN TOWN` with the arrow | NEW: I had the worst seat in town. | `thud` | ITT 8 framing, static |
| 6 | 0:13 | 3.4 | CU | Flash-forward, 3 s only: Toast `grin`, looking up. The Admin's green stamp slams onto the table in front of him. Tight crop: only Toast, the stamp and wall pads. No neighbours, no ring. The stamp text stays readable: it is the promise | Verdict stamp `TECHNICALLY CORRECT`; small card top-left `FRIDAY` | NEW: By Friday I had the best one. Without breaking the rule. | `stamp` | ITT 23 cropped |
| 7 | 0:16 | 2.9 | MED | Back to lunch. Toast `sad`, thumb at Donutsaurus, who drops his whole head on Toast's shoulder | Tags `JAN 1`, `JAN 2` green; chip `1 DAY` | REUSE line 4: I got Donutsaurus. January second. | `thud` | ITT 6 |
| 8 | 0:19 | 2.6 | CU | Donutsaurus's face. Sandwich, apple, juice box and the tray fly into his mouth. Burp. Toast's empty hands in the bottom corner | Tag `JAN 2` | REUSE line 5: He ate my lunch. Every single day. | `pop` x4 rising, `dino_burp_short` | ITT 7 |
| | 0:21 | | | **End of the first-20 s sample (shots 1-8, 21.9 s).** | | | | |
| 9 | 0:21 | 4.2 | WIDE | Fast dolly along the table past the shrinking tags to the plant at the far end. It stops on Dee, `happy`, small wave. A red dotted line runs from her tag back out of frame left. Last 1.2 s is silent | Tags in date order `JAN 9` ... `NOV 30`; then `DEC 31`; red chip `364 DAYS` | REUSE line 6: The girl I wanted to sit with? Dee. | `tick` x5, `thud` (red chip) | ITT 8 + 9 |
| 10 | 0:26 | 3.7 | INSERT | Hallway. The cork board with the straight chart strip. The Admin's hand slaps the notice up | Strip `JAN 1 ---- DEC 31`; notice `FRIDAY: ALL SEATS BOLTED DOWN` | REUSE line 9: On Friday, the Admin bolts every seat down. | `stamp` | ITT 11 |
| 11 | 0:29 | 1.8 | CU | Toast in front of the board, `scared`, gulps | Day card `MONDAY`; red chip under it `4 DAYS LEFT` | NEW: I had four days. | `stamp` (day card) | NEW |
| | **0:31** | | | **Chapter: How this town works** | | | | |
| 12 | 0:31 | 3.0 | MED | May pair, `grin`, double high-five, link arms | Tags `MAY 4`, `MAY 5` green; chip `1 DAY` | REUSE line 1: Born a day apart? Best friends for life. | `ding`, `click` | ITT 3 |
| 13 | 0:34 | 2.4 | MED | The twins squashed on one chair, `deadpan`, an elbow in the pudding | Tags `AUG 8`, `AUG 8`; chip `0 DAYS` | REUSE line 2: Twins? They get one chair. | `ding`, `pop` | ITT 4 |
| 14 | 0:36 | 3.8 | MED | Two kids sit back to back, arms crossed, `angry`, as far apart as two touching chairs allow. The green chip between them stays green | Tags `SEP 9`, `SEP 10`; green chip `1 DAY` | NEW: Had a fight with your best friend? The chairs don't care. | `ding` (flat) | NEW, crowd rig |
| 15 | 0:40 | 3.8 | MED | A kid stands at the table with his tray, `deadpan`, in the gap between two chairs. There is no chair for him. He eats standing up | Tag `FEB 29`; floor label where a chair would be: `BACK IN 2028` | NEW: Leap-day kid? He gets a chair every four years. | `pop` | NEW, crowd rig |
| 16 | 0:44 | 3.8 | MED | Tiptoe kid sits beside the May pair, chip goes red, the coil fires him out of frame | His tag `OCT 3`; plate `MAY 6`; red chip `151 DAYS`; red bubble `NOPE!` | REUSE line 3: Sit in the wrong seat, and the chair says no. | `thud`, **`chair_nope`**, `thud` | ITT 5 |
| 17 | 0:48 | 4.4 | TOP | Straight down on six table segments. A new kid walks in carrying his own chair and sets it down in his place. Every chair from there to the end hops one place along, in a wave, kids riding them. The last kid at the plant end is pushed off the end into the plant | New kid's tag `MAR 3`, chair plate `MAR 3`; every plate keeps its own date | NEW: One new kid moves in, and everybody shifts one chair. | `tick` per chair, `thud` (plant) | NEW |
| 18 | 0:52 | 3.8 | MED | Hallway. An empty red chair hops along the lockers on its coil, plate first, turns its back to camera to show the plate, and hops out | Chair plate `NOV 12`; small card `ABSENT TODAY` | NEW: Stay home sick? Your chair comes to get you. | `boing` x3 | NEW, hallway |
| 19 | 0:56 | 4.6 | MED | Three hits, 1.5 s each, same framing: (1) sandwich leaves Toast's hand; (2) Donutsaurus drinks the soup, bowl and spoon; (3) Toast pulls his hood shut over a hidden lunch: Donutsaurus's mouth closes over the whole hood. Toast `deadpan` each time | Counter top-right `LUNCHES EATEN: 211 / 212 / 213` | NEW: Sandwich. Gone. Soup. Gone. I hid one in my hood. | `pop`, `tick` per hit | NEW |
| 20 | 1:01 | 3.2 | MED | Brick stands on his chair at the far end, `smug`, hands round his mouth. Kids around him chant with him, bouncing on each syllable. A dotted line from the chant bubble runs off frame left | White bubble `DINO BOY!` grows per chant | NEW: The whole school called me Dino Boy. BRICK + crowd (in scene), NEW: "Dino boy!" | `click` (claps) | NEW |
| 21 | 1:04 | 3.4 | MED | Toast to camera, `deadpan`, drool on his hair, Donutsaurus chewing the hood string. **First CTA (on screen only).** The bubble pops in at 0.6 s and leaves with the shot | White bubble, top band: `WHAT MONTH ARE YOU? COMMENT IT` | NEW: If you're a January kid, I'm sorry. | `ding` (bubble) | NEW |
| | **1:07** | | | **Chapter: Dee, 364 days away** | | | | |
| 22 | 1:07 | 4.0 | MED | Far end, by the plant. Dee waves towards the far-away camera side with both arms, `happy`. Nobody else at the table looks up | Tag `DEC 31`; red chip `364 DAYS` on the dotted line | NEW: Dee was the only kid who waved back. Every lunch. | `thud` (red chip, soft) | ITT 9 framing |
| 23 | 1:11 | 5.2 | TOP | Dee pushes her juice box. It slides the whole length of the table past every tray (camera travels with it). At the near end Toast's hand opens for it. A pink tongue takes it 10 cm from his fingers | Tags pass in reverse `NOV 30` ... `JAN 9` | NEW: She slid me her juice box once. The whole table. Guess who caught it. | `tick` per tag, `pop`, `dino_burp_short` | NEW, existing juice box |
| 24 | 1:16 | 3.7 | MED | Dee, small wave, shrug | Tag `DEC 31`; red chip `364 DAYS` | REUSE line 7: December thirty-first. The far end of the table. | - | ITT 9 |
| 25 | 1:20 | 3.5 | MED | Brick beside Dee, elbow on her tray, drinks her juice box at camera. Dee `sad` | Tags `DEC 29`, `DEC 31`; chip `2 DAYS`; label `ADMIN'S NEPHEW` | REUSE line 8: Next to Brick. December twenty-ninth. The Admin's nephew. | `ding` (flat), `pop` | ITT 10 |
| 26 | 1:24 | 4.6 | INSERT | Hallway board. The Admin's finger runs along the paper strip from the left end to the right end, then taps it twice | Strip `JAN 1 ---- DEC 31`; small print on it `ADMIN'S CHART. DO NOT BEND.` | NEW: The Admin drew the chart himself. One straight line. January to December. | `tick` (finger), `click` x2 | NEW, ITT 11 set |
| | **1:28** | | | **Chapter: Four bad ideas** | | | | |
| 27 | 1:28 | 5.0 | MED | Cafeteria. Toast, `grin`, holds a sheet of paper up to the Admin's giant hand. Crayon letters, a drawn-on gold star. Behind them, by the wall: one giant bolt, standing on its head | Day card `MONDAY`; paper `OFFICIAL BIRTHDAY: DEC 30` | NEW: Monday. I made a new birth certificate. Very official. | `stamp` (day card) | NEW; paper = notice mesh |
| 28 | 1:33 | 3.2 | INSERT | The hand turns the paper over. The back is the lunch menu. The red stamp slams across it, then the hand flicks Toast in the forehead; he slides back along the bench out of frame | Back of paper `TODAY: SOUP`; stamp `REJECTED` | THE ADMIN (in scene), NEW: "Rejected." | `stamp`, `pop` (flick) | NEW; ban-stamp look |
| 29 | 1:36 | 4.4 | MED | Toast holds one pink donut up to the hand with both arms, `grin`. The hand's fingers open, interested. Donutsaurus's snout rises into the bottom of frame. By the wall: a pile of six giant bolts | Day card `TUESDAY`; chip `3 DAYS LEFT` | NEW: Tuesday. I tried a bribe. One donut, for one small favour. | `stamp`, `ding` | NEW, existing donut |
| 30 | 1:41 | 3.4 | CU | Donutsaurus takes the donut and licks the giant hand from wrist to fingertip. The hand shakes itself dry over Toast's head. Toast `deadpan`, dripping | Tag `JAN 2` | NEW: It never reached him. | `pop`, `dino_burp_short` | NEW |
| 31 | 1:44 | 4.2 | MED | Toast walks along the table carrying his own chair over his head, `grin`. Kids lean out of his way. By the wall: an open crate of bolts and the chair-sized wrench leaning on it | Day card `WEDNESDAY`; chip `2 DAYS LEFT`; chair plate `JAN 1` | NEW: Wednesday. If I can't change seats, I'll move my seat. | `stamp`, `footsteps` | NEW |
| 32 | 1:49 | 3.6 | MED | He sets the chair down between Brick and Dee and sits, arms crossed, `smug`. Dee `happy`. Both chips beside him go red. The plate flashes | Tags `DEC 29`, `JAN 1`, `DEC 31`; red chips `362 DAYS`, `364 DAYS` | NEW: My chair. My rules. | `thud` x2 | ITT 13 staging |
| 33 | 1:52 | 2.4 | WIDE | Whole cafeteria. The coil fires. Toast and the chair go up together and out through the top of frame. A Toast-shaped dent of dust. Every head tilts up | Rule sign visible; red bubble `NOPE!`, twice the size | NEW: Not my rules. | **`chair_nope`** (louder), `impact` | NEW |
| 34 | 1:55 | 3.2 | MED | Hallway. Toast hits the cork board flat, slides down it, `dizzy`, and ends with his cheek against the straight chart strip. The chair lands on its feet beside him | Strip `JAN 1 ---- DEC 31`; notice `FRIDAY: ALL SEATS BOLTED DOWN` | NEW: Two days left. | `impact`, `thud` | NEW, hallway |
| 35 | 1:58 | 3.8 | MED | Toast crosses out `JAN 1` on his tag, writes `DEC 30`, wedges a spare chair between Brick and Dee. The wall behind them is now stacked with bolt crates to the windows; the Admin's hand is test-turning a bolt into the floor | Day card `THURSDAY`; chip `1 DAY LEFT`; tag struck through, hand-written `DEC 30` | REUSE line 10: So I changed my tag and sat next to her. | `stamp`, `tick`, `footsteps` | ITT 12 |
| 36 | 2:02 | 2.7 | MED | Tag snaps back. Red chips. Brick leans in; on his last word the coil fires | Tag `JAN 1`; red chips `364 DAYS`, `362 DAYS`; red bubble `NOPE!` | REUSE line 11: The chair knew. REUSE line 12, BRICK (in scene): "Nice try, January!" | `thud`, **`chair_nope`** | ITT 13 |
| 37 | 2:04 | 2.0 | MED | Toast drops face-down into his own chair. Donutsaurus licks his head | Tags `JAN 1`, `JAN 2`; chip `1 DAY` | REUSE line 13: Back to the dinosaur. | `impact`, `pop` | ITT 14 |
| 38 | 2:06 | 3.4 | MED | Toast face-down. Four small red crosses pop up over his head, one by one | Crosses `MON` `TUE` `WED` `THU`; red chip `1 DAY LEFT` | NEW: Four tries. Four fails. One day left. | `thud` x4 | NEW |
| 39 | 2:10 | 4.6 | MED | Far end. Dee holds a paper napkin up over her head with both hands, towards Toast, small smile. Brick drinks her juice behind it. Hold on her; the smile wobbles | Napkin, hand-written: `IT'S OK` | NEW: Dee held up a napkin. It said, it's okay. It was not okay. | - | NEW; napkin = paper mesh |
| | **2:14** | | | **Chapter: It says closest** | | | | |
| 40 | 2:14 | 5.0 | WIDE | New look: the cafeteria at night. Blue moonlight through the windows, chairs empty, one lamp over Toast's end. Toast alone in his chair. Donutsaurus asleep against him | Day card `THURSDAY NIGHT` | NEW: Thursday night, I didn't go home. Why would I? My seat was here forever. | `stamp` (soft) | NEW, night cafeteria |
| 41 | 2:19 | 2.2 | MED | Toast, chin on his hands, `sad`. Eyes drift up to the wall | Tag `JAN 1`; chip `CLUE 1` | REUSE line 14: Then I looked at the clock. | - | ITT 15, night light |
| 42 | 2:21 | 2.4 | INSERT | Wall clock. The hand ticks from 12 to 1. `12` and `1` glow yellow, a bracket joins them | Yellow bracket `12`-`1` | REUSE line 15: Twelve sits right next to one. | `tick`, `ding` | ITT 16 |
| 43 | 2:24 | 5.0 | INSERT | A memory, drawn as a photo with a white border, split in two: left Dee CU at her end, wearing a paper party hat; right Toast CU at his end, no hat. A clock sits on the split at `11:59`. It ticks to `12:00`. The hat hops off her head, over the split, onto his | Photo caption `NEW YEAR'S EVE`; tags `DEC 31`, `JAN 1`; chip `CLUE 2`; at 12:00 a small green `0 MINUTES` on the split | NEW: Every New Year's Eve, Dee's birthday ends at midnight. That's when mine starts. | `tick`, `pop` (hat) | NEW; party hat = cone |
| 44 | 2:29 | 1.8 | CU | Toast sits bolt upright, `shock`. Donutsaurus slides off his shoulder and hits the floor without waking | - | NEW: Wait. | `thud` | NEW |
| 45 | 2:31 | 3.2 | MED | Pixi rolls in on her skateboard between the tables, `deadpan`, the paper chart strip from the hallway in one hand | Tag `JUN 15` | NEW: Pixi skates the halls at night. Don't ask. | `footsteps` (wheels: `tick` loop) | NEW |
| 46 | 2:34 | 4.1 | MED | Pixi beside Toast, points up at the rule sign. `CLOSEST` turns yellow and pulses | Sign with `CLOSEST` yellow; chip `CLUE 3` | REUSE line 16: Pixi read the rule again. REUSE line 17, PIXI (in scene): "It says closest." | `ding` | ITT 17 |
| 47 | 2:38 | 2.4 | MED | Same two-shot. She holds the straight strip up flat between them and taps the small print | Strip small print `ADMIN'S CHART. DO NOT BEND.` | PIXI (in scene), NEW: "Not closest on his chart." | `click` | NEW |
| 48 | 2:40 | 3.4 | CU | Pixi bends the strip into a loop. `DEC 31` meets `JAN 1`. Green chip. Toast's face rises into frame, `shock` | Strip ends touching; green chip `1 DAY`; fact card, bottom-left, 1.5 s: `REAL LIFE: DEC 31 -> JAN 1 = 1 DAY. CHECK A CALENDAR.` | REUSE line 18: And a year isn't a line. It's a circle. | `click`, `ding` | ITT 18 |
| 49 | 2:44 | 4.0 | WIDE | **The film's one huge establishing shot.** Starts on Toast `grin`, then the camera cranes up to the ceiling corner: the whole night cafeteria, the table running its full length and on into fog, more than sixty chairs, the wall of bolt crates, Toast and Pixi tiny at the near end. `grin` drops to `scared` (read by his arms dropping) | Chip `HOURS LEFT: 9` | NEW: One problem. The table was straight. And very, very long. | `tick` x3 (fading) | ITT 8 framing, night |
| | **2:48** | | | **Chapter: Bolting day** | | | | |
| 50 | 2:48 | 2.0 | WIDE | The gym. The table and all the kids in a straight line. The Admin's hand over the first chair with the giant wrench | Day card `FRIDAY`; rule sign | REUSE line 19: Friday. Bolting day. | `stamp`, `click` | ITT 19 |
| 51 | 2:50 | 5.0 | LOW | Floor level by a chair leg. The hand sets down a bolt as big as a head. It rolls and stops against Toast's shoe. Toast and Pixi look down at it | Counter top-right, yellow: `BOLTING IN 0:20`, counting | NEW: The Admin carried the whole table to the gym. His bolts were bigger than my head. | `thud` (bolt), `tick` per second | NEW; counter gag |
| 52 | 2:55 | 3.2 | MED | Toast and Pixi push the near end of the table. Their feet slide backwards on the wood. The table does not move | Counter `0:14` | NEW: We pushed. It didn't even squeak. | `footsteps`, `tick` | NEW |
| 53 | 2:58 | 3.2 | MED | Brick beside Dee, `smug`, gives a slow little wave with two fingers. Dee `scared`, watching the counter | Tags `DEC 29`, `DEC 31`; counter `0:11` | NEW: Brick waved. BRICK (in scene), NEW: "Bye, January." | `tick` | NEW |
| 54 | 3:01 | 3.4 | CU | Toast looks at the fresh sandwich in his hand. Then at Donutsaurus, whose eyes are already locked on it, drooling. Toast `grin` | Tags `JAN 1`, `JAN 2`; counter `0:09` | NEW: Then I remembered who I sit next to. | `ding` | NEW |
| 55 | 3:04 | 4.0 | WIDE | Toast runs round the far side of the table end holding the sandwich out behind him. Donutsaurus charges after it, head down, and his shoulder takes the table end with him. The segments start to hinge, kids riding their chairs | Counter `0:06` | NEW: For once, I wanted him to chase my lunch. | `footsteps`, `thud`, `tick` per segment | NEW |
| 56 | 3:08 | 3.4 | TOP | Straight down. The line curls into a closed ring. The ends meet and click: chair `JAN 1` lands beside Dee's. The counter stops | Plates `JAN 1`, `DEC 31`; faint yellow circle; counter freezes at `0:01` | REUSE line 20: So we bent the whole table into a ring. | `tick` x4, `click` | ITT 20 |
| 57 | 3:12 | 3.6 | MED | Toast sits. Toast `grin`, Dee `happy`. Red chip flips green. Fist bump | Tags `JAN 1`, `DEC 31`; chip `364 DAYS` -> green `1 DAY` | REUSE line 21: January first. December thirty-first. One day apart. | `ding` (bright), `pop` | ITT 21 |
| 58 | 3:15 | 2.4 | MED | Toast's other side: Donutsaurus, panting. Toast gives him the sandwich on purpose. It is gone before his hand opens | Tags `JAN 1`, `JAN 2`; green chip `1 DAY` | NEW: He earned that one. | `pop` | NEW |
| 59 | 3:18 | 2.6 | MED | Brick, Dee, Toast. Brick `shock`; his chip shrinks grey beside Toast's green one | Grey chip `2 DAYS`; green chip `1 DAY` | REUSE line 22: Brick? Two days. I win. | `thud`, `ding` | ITT 22 |
| 60 | 3:20 | 4.2 | LOW | The Admin's hand stops above the ring, wrench frozen. One finger slowly traces the circle of the table in the air. Every kid looks up. Two seconds of nothing | Counter `0:01`, blinking | NEW: The Admin stopped. Nobody had ever bent his chart. | silence, then one `tick` | NEW |
| 61 | 3:25 | 3.7 | LOW | The hand opens the rule book, runs a finger along a line, slams the verdict stamp, bolts Toast's chair | Stamp `TECHNICALLY CORRECT`; book page with `CLOSEST` yellow | REUSE line 23: The Admin checked his own rule. REUSE line 24, THE ADMIN (in scene): "Technically correct." | `stamp`, `click` | ITT 23 |
| 62 | 3:28 | 5.0 | TOP | Straight down on the ring. The hand goes round it once, a bolt per chair. On the far side of the ring the hand sets the spare blank-plate chair down between `FEB 2` and `MAR 3`. The leap-day kid sits for the first time; the plate prints `FEB 29`. Cut-in for his line: MED, he leans back, eyes closed, `happy` | Counter becomes `BOLTED 40/40`; plate `FEB 29` | NEW: He bolted every chair. In a circle. Forever. LEAP-DAY KID (in scene, deadpan, to nobody), NEW: "I've been standing since 2024." | `click` x6 speeding up, `ding` | NEW |
| | **3:33** | | | **Chapter: The chair said no** | | | | |
| 63 | 3:33 | 2.6 | MED | Brick stomps round, lifts Toast out by the hood, drops him, sits in his chair, `smug`. Plate flashes red | Plate `JAN 1` red; tag `DEC 29` red | REUSE line 25: Brick grabbed my seat anyway. | `footsteps`, `thud` | ITT 24 |
| 64 | 3:36 | 2.4 | CU | The chair leg and the coil under Brick, squeezing down, shaking. Tilt up to his face: `smug` turns `scared` | Plate `JAN 1` flashing faster | NEW: And my chair remembered. | `tick` x3 rising in speed (no riser) | NEW |
| 65 | 3:38 | 2.2 | WIDE | **Same camera and pose as shot 1.** The coil fires. Brick jams in the hoop | `HE SAT IN MY SEAT.`; red bubble `NOPE!` at full frame width; tag `DEC 29` at the hoop | REUSE line 26: The chair said no. | **`chair_nope`** (loudest, the whole ring of chairs joins in), `impact`, `bell` | ITT 25 = shot 1 |
| 66 | 3:41 | 3.8 | WIDE | The ring of kids looks up. The Admin's hand pulls Brick's legs once, gives up, and hangs a small sign on his shoe | Sign `OUT OF ORDER` | NEW: He's the Admin's nephew. He stayed up there till Monday. | `pop`, `click` | NEW |
| 67 | 3:44 | 4.1 | MED | Dee, Toast, Donutsaurus at the ring. Toast lifts a fresh sandwich; Donutsaurus swallows it, then eyes Dee's tray. Toast `deadpan` to camera, then a small `grin` | All tags green; chips `1 DAY`, `1 DAY`; bubble `COMMENT YOUR MONTH` | REUSE line 27: Best seat in town. Donutsaurus still eats my lunch. | `pop`, `dino_burp_short`, `ding` | ITT 26 |
| 68 | 3:48 | 6.0 | WIDE | End-screen hold and next-rule tease. The gym, the ring at lunch, lower-left third. The Admin's hand unrolls a new banner over the old rule sign. Every head turns to the leap-day kid, who stops chewing. Pixi rolls through the background on her skateboard eating lunch: she has no chair and no plate in the whole film (never explained). Brick's legs kick in the hoop. Right half kept clear for end-screen cards | New banner: `NEXT RULE: WHOEVER HAD MORE BIRTHDAYS IS ALWAYS RIGHT.` Bubble stays: `COMMENT YOUR MONTH` | NEW: Then the Admin hung up a new rule. | `stamp` (banner), `dino_burp_short` | NEW |

## Mute test

- 1–2: a kid fired from a chair into a hoop; `HE SAT IN MY SEAT.`
- 3–8: the rule in words; sad kid `JAN 1`, dinosaur `JAN 2` eating his food; `WORST SEAT`; a green stamp.
- 9–11: the girl is `364 DAYS` away; seats are bolted Friday; `4 DAYS LEFT`.
- 12–21: one day apart = friends, same date = one chair, leap day = no chair, wrong seat = ejected,
  a new kid moves everyone; every lunch eaten; `DINO BOY!`.
- 22–26: she waves, her juice box is eaten too, the bully sits by her, the chart is a straight line.
- 27–39: `MONDAY` paper `REJECTED`; `TUESDAY` donut eaten; `WEDNESDAY` chair and boy fired into the
  hallway; `THURSDAY` tag snaps back; four crosses; `IT'S OK`.
- 40–49: night; clock 12 beside 1; the party hat jumps from `DEC 31` to `JAN 1` at midnight; `CLOSEST`
  lights up; the strip bent into a loop gives `1 DAY`; the table is long and straight.
- 50–62: a countdown; pushing fails; the dinosaur chases the sandwich and bends the table; `364 DAYS`
  turns to `1 DAY`; the stamp; every chair bolted in a circle.
- 63–68: the bully takes the chair and ends up in the hoop, exactly as in shot 1; a new rule banner goes up.

## Build notes

- **Build first (the 16:9 sample): shots 1–8, 21.9 s**, in `~/cizgi/toast-movie01` (its engine already
  reads `meta.w` / `meta.h`; overlays must use `k = min(w,h)/1080`). Needs: 16:9
  cameras for ITT shots 1, 2, 6, 7, 8, 23 and 25, the gym re-frame for shot 1, the top-band text style
  and three new Toast lines (shots 1, 5, 6). Render opening B from the same build by dropping shots 1–2.
- **Sets:** cafeteria, hallway, gym, cafeteria at night. Nothing else. Shot 43's "memory" is a 2D photo
  frame over two CUs shot in the night cafeteria.
- **New props, all small:** a paper sheet with three textures (certificate, menu back, napkin) on the
  notice mesh; `REJECTED` stamp (ban-stamp look); party hat (one cone); the `BOLTING IN` counter and the
  `DAYS LEFT` chip (2D overlays); `OUT OF ORDER` sign. Donut, juice box, trays, the spare blank-plate
  chair and the chart strip exist already. The soup bowl in shot 19 is new if the tray set has none.
- **New voices:** `chair_nope`; the leap-day kid's one line (Kokoro `am_puck`, flat).
- **Giant bolts and crates** are the gym's bolt prop, repeated; no new mesh.
- **New crowd recolours:** `SEP 9`, `SEP 10`, `FEB 29`, `MAR 3`.
- **Date maths on screen:** ITT-01's list stands. New: SEP 9–SEP 10 = 1; Toast between Brick and Dee
  on the straight chart = 362 and 364 (shot 32, as ITT shot 13); `BACK IN 2028` is the next leap year;
  Monday to Friday = `4 DAYS LEFT`, then 3, 2, 1.
- **Logic guards:**
  - The spare chair has a blank plate until shot 62, where it stands between `FEB 2` and `MAR 3`, not at the join.
  - Dee's end is the plant end.
  - After shot 56, frame only the join (Brick, Dee, Toast, Donutsaurus), except in the TOP shot 62.
  - The counter stops at `0:01` in shot 56 and is replaced in shot 62.
  - Shots 1, 2 and 6 must not show the ring, Dee or a green `1 DAY` chip beside Toast.
- **Durations** follow recorded word timings. Reused rows keep their ITT-01 lengths. If the total passes
  4:05, shorten 23, 27 and 51 first; never the first eleven shots.
- **Comment puzzle (leave it alone):** Pixi `JUN 15` is never seen in a chair. Do not explain it on
  screen, in the description or in the pinned comment.
- **After 48 h, measure:** CTR against the 4–5% typical range in our data file; retention at 0:30
  against the 70% target; the second where the curve drops. Fix that spot in the next movie.

## Changes from SensBlox lessons

Source: `../../competitor-research/sensblox-ocean/ANALIZ.md` ("The Ocean Pulls Back", 37M views).

| # | Lesson | What changed here |
| --- | --- | --- |
| 1 | Real, checkable fact | Shot 48: a 1.5 s fact card, `REAL LIFE: DEC 31 -> JAN 1 = 1 DAY. CHECK A CALENDAR.` Shots 15 and 62: the leap-day kid (`BACK IN 2028`, "standing since 2024": both real leap years) |
| 2 | Consequence as a picture in 4 s | Hook A already did this: Brick is in the air at frame 0 and in the hoop at 0.5 s. Added the `NOPE!` bubble so the chair's refusal also reads muted |
| 3 | Visible, growing deadline | A `DAYS LEFT` chip on screen from shot 11 to 49; the bolt pile grows from one bolt to a wall of crates; then the gym counter |
| 4 | One signature sound | `chair_nope`: the chair shouts "NOPE!" on all five ejects (shots 1, 16, 33, 36, 65) |
| 5 | Quotable side-character line | Shot 62, the leap-day kid finally sitting: "I've been standing since 2024." |
| 6 | New place or scale every 5 s; one huge wide | Shot 49 is now a crane-up over the whole night cafeteria; the neighbouring-shot rule is in "Rules for this film" |
| 7 | A harmless puzzle | Pixi never has a chair. Unexplained on purpose |
| 8 | End on the next rule | Shot 68: banner `NEXT RULE: WHOEVER HAD MORE BIRTHDAYS IS ALWAYS RIGHT.`, every head turns to the leap-day kid. No subscribe ask |

Not taken: photoreal water and light, and any lookalike of a known game character.
The first-20 s sample (shots 1-8) keeps its shots, order and durations; only shot 1 gains `chair_nope` and the `NOPE!` bubble.
