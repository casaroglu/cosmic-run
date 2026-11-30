"""TYPES 1 sound: sound.json + work/cues.json."""
import json
T = json.load(open('work/timeline.json'))['shots']; FPS = 30
S = lambda n: round(T[n - 1]['s'] * FPS); Eo = lambda n: round(T[n - 1]['e'] * FPS)
fx = lambda kind, f, db=0: {"t": round(f / FPS, 3), "kind": kind, "gain_db": db}
W = json.load(open('work/words.json')); SG = json.load(open('work/segments.json'))
def wf(i, word):
    a, b = SG[i]['s'] - 0.05, SG[i]['e']
    for w in W:
        if a <= w['s'] <= b and w['w'].lower().strip('!.?,"\'').replace("'", "").startswith(word): return round(w['s'] * FPS)
    return round(SG[i]['s'] * FPS)
sfx = [fx("sting", 2, -2), fx("ding", S(2) + 6, -6)] + [fx("stamp", S(n), -1) for n in (3, 5, 7, 9, 11)]
sfx += [fx("pop", S(4) + 34, -4), fx("tick", S(4) + 36, -6)]
h = wf(3, "spammer") + 4; sfx += [fx("click", h, -2), fx("pop", h + 2, -3)]
sfx += [x for d in (26, 42, 58) for x in (fx("click", S(6) + d, -2), fx("tick", S(6) + d + 2, -6))]
sfx += [fx("pop", S(7) + 40, -4), fx("pop", S(8) + 46, -4), fx("tick", S(8) + 48, -6), fx("footsteps", S(9) + 2, -8), fx("footsteps", S(9) + 58, -8), fx("bell", S(10) + 12, -6)]
for n in (11, 12): d = Eo(n) - S(n); sfx += [fx("click", S(n) + round(d * 0.88) + 3, -2)]
sfx += [fx("footsteps", S(12) + 20, -8), fx("tick", S(12) + 4, -6), fx("ding", S(13), -5)]
sl = wf(14, "definitely") + 6; sfx += [fx("pop", sl + 4, -5), fx("thud", sl + 12, -4), fx("thud", sl + 20, -4), fx("thud", sl + 34, -2), fx("impact", S(15), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "mischief", "bpm": 120, "start": 0, "stop": round(S(15) / FPS - 0.05, 2), "level_db": -18}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["704942", S(6) + 66, 0.7],          # bruh: CASH still $0
        ["581334", wf(6, "vibe"), 0.4],      # air horn: "It's about the vibe."
        ["71853", S(12) + 2, 0.55],          # record scratch: it's night now
        ["438912", sl + 34, 0.5],            # oof: donut hat lands
        ["512389", S(15), 1.0], ["fuuu", S(15) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(15) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
