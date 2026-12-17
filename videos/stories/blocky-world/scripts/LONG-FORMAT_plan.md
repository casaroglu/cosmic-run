# ToastBlox long-video track: plan (17 Dec 2026)

## Evidence

Public YouTube `/videos` tabs, read today:

| Channel | Long videos | Length | Views |
| --- | --- | --- | --- |
| TeamDeam | 10, all titled "Compilation", one every ~3 days | 20:08–30:59 | 9.2K–1.2M; most 200K–630K |
| Blocko | 1: "Slowpoke: The Movie", after its Short "Slowpoke" | 12:24 | 2.7M |
| ToastBlox | 3 originals (LONG-02/03/04) | 6:44–9:33 | 47, 4, 2 |

Competitors' long videos follow Shorts that worked; our stand-alone originals got no reach.
All are 16:9 uploads. Not verified: whether Blocko's movie is new footage; the framing inside the
compilations.

**Cost base (ITT-01 logs):** 79 s, 26 shots, about 3 h build (script and upload excluded), two voice-retake rounds.
Render takes 1.5 min; build and voice QA are the cost. Hours below are extrapolated.

## 1. Formats, ranked

1. **"The Movie": one rule, full story, about 4 min, 16:9** (Blocko model). First because only one
   episode exists. Reuses a finished Short's sets, rigs and takes. About 8–9 h (3× ITT-01).
2. **16:9 compilation of ITT episodes** (TeamDeam model), 8–12 min, once six episodes exist. About 1 h per
   episode if built dual-frame (section 4).
3. **Original 8–12 min multi-rule story.** 20 h or more. Wait for an audience.
4. **Season arc.** No: viewers arrive in any order. Keep running gags only.

## 2. Cadence

- Shorts keep their slots and stay the priority.
- One long every two weeks, in the existing 19:00 slot, set as "related video" on ITT Shorts.
- Movie first. Compilation #1 after ITT-06, then one per six new episodes.
- The owner's request overrides ITT-01's 48 h gate for Long #1. After that, 48 h numbers pick the
  next movie.

## 3. Long #1

**Title:** `Your Birthday Picks Your Seat FOREVER: The Movie`. About 4:00, 1920×1080, Toast narrating.

| Time | Beat | Source |
| --- | --- | --- |
| 0:00–0:10 | Rule sentence. Toast `JAN 1`; Donutsaurus `JAN 2` eats his sandwich | ITT 1–2 |
| 0:10–0:35 | The town: May pair, twins on one chair, wrong-seat eject. New: a new kid shifts the whole table one chair | ITT 3–5 + new |
| 0:35–1:00 | Three lunches eaten three ways; "Dino boy" chant | ITT 6–7 + new |
| 1:00–1:25 | Dee `DEC 31`, `364 DAYS`; Brick `DEC 29`; the Admin signs the chart | ITT 8–10 + new |
| 1:25–1:35 | Notice: `FRIDAY: ALL SEATS BOLTED DOWN` | ITT 11 |
| 1:35–2:25 | Four attempts, each eject bigger. Mon forged certificate, Tue bribe (eaten), Wed seat swap, Thu changed tag | New ×3, ITT 12–14 |
| 2:25–2:55 | Three clues: clock 12→1; calendar flips DEC→JAN; Dee's party ended at midnight as his began | ITT 15–16 + new |
| 2:55–3:10 | Pixi: "It says closest." The chart bends into a loop | ITT 17–18 |
| 3:10–3:40 | Gym: table bent into a ring, `1 DAY`, "Technically correct" | ITT 19–23 |
| 3:40–4:00 | Brick lands in the hoop. Lunch still eaten. `COMMENT YOUR MONTH` | ITT 24–26 |

A third is ITT-01 re-framed; about 55 shots are new. No new set: the calendar is an insert, the
party is the cafeteria at night. Keep existing voice takes. ITT rules unchanged.

**Before the full build:** a 20 s 16:9 sample of beats 1–2 for approval.

## 4. Aspect

**16:9 native, never pillarboxed vertical.** Scenes are 3D, so reuse means re-rendering.

- Add `meta.w` / `meta.h` to `engine/index.html` (line 17 hard-codes 1080×1920).
- Each shot gets a second, 16:9 camera. Tags and chips follow heads; fixed overlays need a 16:9 layout.
- Build every new ITT episode dual-frame from day one.

## Sources

YouTube `/videos` tabs of @TeamDeam, @blockotown, @ToastBloxHQ; vidIQ @blockotown; vidIQ @TeamDeam
snippets; videohighlight.com (no counts). Failed: socialcounts (403), vidIQ @TeamDeam page (308).
