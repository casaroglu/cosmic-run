# Winner Stays On — shot templates for the full episode (engine vocabulary)

Every beat in `episode.json` = one narration line + one shot template + optional overlays.
The engine can only draw what is listed here. BUILT = already in the sample code; NEW = must be coded (keep the count of NEW templates low, reuse BUILT ones).
Spacing rule (owner's note): in every field shot the main characters stand at most ~4 m apart and fill at least 45% of frame height; for long-range facts use `range`/`map` overlays or an inset, never tiny figures. 16:9, cartoon cards in a 3D field, ladder panel on the left.

## Cast ids (all exist)
hunter (spear) · archer (self bow) · legion (scutum + pilum) · rider (horse archer, composite bow, horse) ·
knight (mounted, mail + coif, white surcoat with yellow chevron, lance) · samurai (mounted, kabuto, lamellar, tall yumi) ·
arq (arquebusier: wide-brim hat, mustard doublet, matchlock on a forked rest) · rifleman (khaki, cap, bolt-action rifle) ·
mg (machine gunner, grey coat, steel helmet) + `vickers` gun card on a tripod · op (drone operator, FPV goggles, seated, tablet) + `drone` card.
Faces: neutral smug happy laugh grin shock angry sad nervous sly think determined wow scared.
Extra object cards: wagon (barricade), fence (palisade), sandbags, crate (with text), camel, stonewall, chair.

## Shot templates (field `shot`)
| template | params | what it shows |
|---|---|---|
| `payoff` [BUILT (ladder-dependent)] | – | Opening/closing picture: rider with belt centre, knight card tipped flat, samurai standing. Golden light, slow push-in. |
| `rules` [NEW] | `items: [str]` (max 5, ≤ 5 words each) | Ladder fills with 10 rungs; rule cards stack in the centre one by one. |
| `intro` [BUILT] | `who`, `title`, `l1`, `l2` (stat card lines), `vs` (current champion id, optional) | Close shot: fighter walks in, stat card slides up; champion visible across if `vs`. |
| `range` [BUILT (hunter/archer only)] | `a` (attacker id), `b` (defender id), `ra` [min,max] m, `rb` [min,max] m, `label` | Side/overhead field with real-scale range posts and coloured bands for both; hatched NO COVER strip between. |
| `duel` [BUILT: shoot, walkin, circle; NEW: charge, volley, fire, strike] | `a`, `b`, `action`: `shoot` \| `charge` \| `volley` \| `walkin` \| `circle` \| `fire` \| `strike`, `loser` (id or null) | Close two-shot of the fight; projectiles (arrows, bullets, javelin), dust/stars, loser card tips flat (no blood). |
| `meter` [BUILT: counter only; NEW: bar, calendar, stamina, stack] | `kind`: `bar` (two bars + threshold line) \| `counter` (two counters racing) \| `calendar` (weeks vs years) \| `stamina` (bars draining) \| `stack` (N icons beside 1), `rows`: [{label, value, unit, col}], `note` | Full-frame infographic over a darkened field. Numbers must come from facts.md. |
| `map` [BUILT] | `ring` m, `orbit` m, `labels`: [str], `resupply`: bool | Top-down standoff map (illustrative tag). |
| `dossier` [BUILT] | `img` (key), `title`, `l1`, `credit` | Real museum photo card over the current field shot (2-3 s). |
| `quote` [NEW] | `text`, `who` | Big quote card on parchment (e.g. Plutarch). |
| `caption` [BUILT] | `text`, `small` | Place/year caption bar over the current field shot. |
| `belt` [BUILT (round lights NEW)] | `from`, `to`, `lever` (REACH/PROTECTION/MOBILITY/RATE/COST), `rounds`: e.g. ["W","W","="] | Belt flies from loser to winner, lever stamp, DUEL/HUNDRED/SUPPLY round lights fill. |
| `stay` [NEW] | `champ`, `challenger`, `result`: `loss` \| `draw` | Belt stays: challenger tips (loss) or both stand (draw); "BELT STAYS" stamp. |
| `corner` [NEW] | `who`, `text` (≤ 14 words) | "Loser's corner" card: the loser stands in a spotlight with one line of what he still did better. |
| `wall` [NEW] | `kind`: `stonewall` \| `wagon` \| `fence` \| `sandbags`, `who` (defender id), `vs` (attacker id) | Defender behind a barrier, attacker stopped in front. |
| `reach` [NEW] | – | Finale: log-scale reach line 20 m → 10 km with every fighter's icon placed on it. |
| `lineup` [NEW] | `ids`: [..] | All fighters side by side, ladder lit to current rung. |
| `endcard` [NEW] | `question` | Comment question + subscribe + logo. |

## Overlays (field `ov`, optional list)
`source: "text"` (bottom-right source line) · `illustrative` (corner tag) · `stamp: "TEXT"` · `chapter: "TITLE"` (chapter title card at beat start).

## Pace
~2.3 narrated words per second (Kokoro bm_fable, speed 0.94). A beat is 1-3 sentences, 5-14 s. Leave a 0.8-1.2 s gap after each `belt`/`stay`.
