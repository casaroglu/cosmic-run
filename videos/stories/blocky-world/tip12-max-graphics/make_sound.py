"""TIP 12 sound: sound.json + work/cues.json."""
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
IMP = S(8) + 14
a = S(2); sfx = [fx("sting", 2, -2), fx("click", a + 10, -3), fx("pop", a + 24, -5), fx("pop", a + 29, -5), fx("pop", a + 34, -5), fx("tick", a + 22, -6)]
sfx += [fx("thud", S(4) + 12 * k, -8) for k in range(1, 5)] + [fx("tick", S(4), -6), fx("thud", S(5) + 50, -4), fx("tick", S(5), -6)]
sfx += [fx("pop", S(6) + 15, -4), fx("thud", S(6) + 45, -3), fx("boing", S(7) + 15, -1), fx("impact", S(8) + 10, -1), fx("crash", IMP, 0), fx("stamp", IMP + 1, 2)]
sfx += [fx("stamp", wf(4, "pro") - 1, 0), fx("ding", S(10), -5), fx("click", wf(5, "manual"), -2)]
a = S(11); sfx += [fx("ding", a, -5)] + [fx("tick", a + 20 + 10 * k, -6) for k in range(4)]
a = S(12); sfx += [fx("ding", a, -5)] + [fx("pop", a + 24 + 24 * k, -4) for k in range(3)]
sfx += [fx("ding", S(13), -5), fx("tick", S(14) + 16, -5), fx("click", wf(9, "all") + 2, -2), fx("impact", S(15), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "mischief", "bpm": 120, "start": 0, "stop": round(S(15) / FPS - 0.05, 2), "level_db": -18}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["704942", S(4) + 52, 0.7],          # bruh: one step past the button
        ["71853", S(7) + 12, 0.6],           # record scratch: he turns too late
        ["438912", S(8) + 10, 0.5],          # oof: donut lands
        ["362206", IMP + 10, 0.7],           # wah-wah: TOASTED
        ["581334", wf(9, "all"), 0.45],      # air horn: "All the notches."
        ["512389", S(15), 1.0], ["fuuu", S(15) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(15) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
