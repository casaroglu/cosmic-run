# hs-motion director vocabulary (what shot.py can do today)

Coordinates: metres, Z up. Characters stand at `pos [x, y]`, face -Y (towards a camera at negative y).
`turn` rotates the whole character (degrees, + = turns to screen left). Head centre is at z ≈ 1.62 × height.

## Sets (`"set"`)
| set | what it is | good camera |
|---|---|---|
| `parapet` | British trench at night: sandbag wall in front of the cast (chest height), planks behind, candle-warm key light from the front-left, cold rim | close-up from (0.1, -2.2, 1.45) looking at (0, 0, 1.45) |
| `german_parapet` | seen from no man's land: low sandbag line at y=2.2 with candle-lit Christmas trees on top; cast stands behind it at y≈2.6 | wide from (0, -1.5, 1.3) looking at (0, 2.5, 1.0) |
| `nomansland` | open snowy mud, wire posts far away, candle trees at y=7.5 | two-shot from (0, -3.2, 1.5) looking at (0, 0, 1.3) |
New sets = add a function to `SETS` in `scripts/blender/shot.py` and a row here.

## Cast config (`"cast"` in shots.json, one entry per character)
```json
"tommy": {"skin": [0.8,0.5,0.38], "nose": [0.85,0.42,0.33], "iris": [0.22,0.38,0.52], "hair": [0.09,0.055,0.03],
          "coat": [[0.12,0.1,0.05],[0.17,0.14,0.07]], "scarf": [0.55,0.1,0.09], "hat": "brodie"},
"fritz": {"skin": [0.82,0.55,0.42], "nose": [0.85,0.45,0.36], "iris": [0.35,0.3,0.15], "hair": [0.35,0.24,0.12],
          "coat": [[0.18,0.2,0.18],[0.24,0.26,0.23]], "hat": "cap", "hat_color": [0.2,0.22,0.2],
          "band_color": [0.45,0.08,0.07], "moustache": true, "head_w": 1.04}
```
Options: `hat` brodie | cap | none, `scarf` colour or omit, `moustache`, `height` (scale, 1.0 = adult), `head_w`, `jaw`, `nose_size`.

## Acting keys (`"keys"`, t = seconds from shot start)
`{"t": 1.2, "who": "tommy", "expr": "moved", "look": [x, z], "head": [pitch, roll, yaw], "body": [lean, turn, lift], "arm": {"L": "wave"}, "lids": 0.3}`
- `expr`: neutral, sad, moved, happy, surprised, afraid, angry, tired, warm
- `look` degrees: x + = screen right, z + = up. `head` degrees: pitch + = nod down... use small values (±4-15).
- `body`: lean (deg), turn (deg), lift (m, e.g. 0.04 rises over the parapet)
- `arm` poses: down, wave, reach, hug, raise, chest, hold
- Blinks and lip-sync are automatic (lines come from the timeline speaker mapping `"speakers"`).
- `"tears": [{"who": "tommy", "t": 2.0}]` a tear wells and runs.
- `"fx": ["snow"]` (default) or `[]`.

## Camera (`"cam"`)
`{"from": [x,y,z], "to": [x,y,z], "look": [x,y,z], "look_to": [x,y,z], "lens": 50-85, "fstop": 1.8-4, "focus": "tommy"}`
**Framing math (9:16):** visible width at distance d metres with lens L = d × 20.25 / L. A character body is ~0.7 m wide.
Two-shot: put the pair within ±0.3 m of the frame centre and keep d ≥ 3.5 m at 35 mm (width 2.0 m).
Close-up on one head: centred, d 1.8-2.3 m at 70 mm. Camera never closer than 0.9 m to anyone.
`plan.py` prints `FRAMING …` warnings; fix every one before rendering.
Recipes: slow push-in (from → to 0.3-0.4 m closer), drift sideways 0.1-0.2 m, low angle for courage (z 1.1),
high angle for loneliness (z 2.2 looking down). Never cut between two shots with the same framing.

## Restyle
`"style_prompt"`: default "high-end Pixar-style 3D animated film, soft global illumination, expressive faces, subsurface skin,
cinematic depth of field, rich warm-cold colour contrast". Per shot `"look"` adds one sentence (e.g. "candle-lit night, falling snow").
`"restyle": false` keeps the Blender render for that shot.

## Example (Christmas truce, 2 shots)
```json
{"res": [1080, 1920], "speakers": {"brit": "tommy", "ger": "fritz"}, "style_prompt": "…", "cast": {"tommy": {…}, "fritz": {…}},
 "shots": [
  {"id": "s06", "set": "parapet", "beats": [6, 6], "look": "candle-lit night, falling snow",
   "cast": [{"who": "tommy", "pos": [0, 0], "expr": "neutral"}],
   "cam": {"from": [0.14, -2.3, 1.42], "to": [0.06, -1.95, 1.46], "look": [0, 0, 1.42], "look_to": [0, 0, 1.48], "lens": 70, "focus": "tommy"},
   "keys": [{"t": 0, "who": "tommy", "look": [-10, -12], "head": [-6, 0, 8]},
            {"t": 1.1, "who": "tommy", "look": [4, 6]}, {"t": 1.25, "who": "tommy", "head": [4, 0, -4], "expr": "moved"},
            {"t": 2.3, "who": "tommy", "expr": "sad"}],
   "tears": [{"who": "tommy", "t": 2.0}]},
  {"id": "s10", "set": "nomansland", "beats": [9, 10],
   "cast": [{"who": "fritz", "pos": [-0.45, 0.2], "turn": -35, "expr": "warm"}, {"who": "tommy", "pos": [0.45, 0], "turn": 35, "expr": "happy"}],
   "cam": {"from": [0, -3.2, 1.5], "to": [0, -2.8, 1.5], "look": [0, 0, 1.35], "lens": 50, "focus": "tommy"},
   "keys": [{"t": 0.4, "who": "fritz", "arm": {"R": "wave"}}, {"t": 2.0, "who": "tommy", "arm": {"L": "reach"}}]}
 ]}
```
