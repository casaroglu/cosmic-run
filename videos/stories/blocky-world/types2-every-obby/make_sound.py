"""TYPES 2 sound: sound.json + work/cues.json."""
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
sfx += [fx("bell", wf(3, "just") + 2, -6)] + [x for d in (6, 16, 25, 33, 40) for x in (fx("bell", S(4) + d + 6, -9), fx("tick", S(4) + d + 6, -7))]
sfx += [fx("footsteps", S(5) + 50, -7)] + [fx("pop", S(6) + 6 + 18 * i, -5) for i in range(3)]
sfx += [fx("thud", S(7) + 14, -1), fx("pop", S(8) + 14, -4), fx("pop", S(8) + 66, -4), fx("footsteps", S(8) + 70, -8), fx("thud", S(9) + 66, -1)]
sfx += [fx("ding", S(12), -5), fx("footsteps", S(13) + 10, -8), fx("pop", wf(15, "backwards") + 10, -4), fx("impact", S(14), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "mischief", "bpm": 120, "start": 0, "stop": round(S(14) / FPS - 0.05, 2), "level_db": -18}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["704942", S(6) + 64, 0.7],          # bruh: "Wind."
        ["438912", S(7) + 14, 0.5],          # oof: rage quitter lands
        ["71853", S(9) + 50, 0.55],          # record scratch: wrong way jump
        ["581334", wf(13, "watch"), 0.4],    # air horn: "Watch this."
        ["512389", S(14), 1.0], ["fuuu", S(14) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(14) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
