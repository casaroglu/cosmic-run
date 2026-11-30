"""TIP 11 sound: sound.json + work/cues.json."""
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
IMP = S(8) + 40
a = S(4); pr = a + 12
sfx = [fx("sting", 2, -2), fx("ding", S(2) + 4, -6), fx("pop", round(SG[1]['s'] * FPS) + 9, -5),
       fx("click", pr, -3), fx("thud", pr + 16, -1), fx("thud", pr + 18, -3), fx("thud", pr + 21, -4), fx("tick", pr + 16, -5)]
a = S(5); sfx += [fx("click", a + 40, -3), fx("thud", a + 66, 0), fx("tick", a + 66, -5)]
sfx += [fx("click", S(6) + 46, -3), fx("boing", S(7) + 6, -1)]
sfx += [fx("thud", S(8) + 4 + 4 * i, -2 - (i % 2)) for i in range(6)] + [fx("crash", IMP, 0), fx("stamp", IMP + 1, 2)]
sfx += [fx("stamp", wf(4, "pro") - 1, 0)]
p10 = wf(5, "loose") - 4; sfx += [fx("ding", S(10), -5), fx("click", p10, -3), fx("thud", p10 + 14, -2)]
sw = wf(6, "turn") + 4; sfx += [fx("ding", S(11), -5), fx("click", sw, -2)] + [fx("tick", sw + 6 + 4 * i, -6) for i in range(6)]
a = S(12); sfx += [fx("ding", a, -5), fx("click", a + 6, -3), fx("thud", a + 16 + 13 * 3 - 6, -5), fx("ding", S(13), -5)]
sfx += [fx("pop", wf(9, "this"), -4), fx("click", wf(9, "float") + 4, -3), fx("impact", S(15), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "mischief", "bpm": 120, "start": 0, "stop": round(S(15) / FPS - 0.05, 2), "level_db": -18}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["704942", S(4) + 34, 0.7],          # bruh: everything fell
        ["71853", S(7) + 2, 0.6],            # record scratch: the blocks shake
        ["438912", S(8) + 4, 0.5],           # oof: first block lands
        ["362206", IMP + 10, 0.7],           # wah-wah: TOASTED
        ["581334", wf(9, "float"), 0.45],    # air horn: "It'll float."
        ["512389", S(15), 1.0], ["fuuu", S(15) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(15) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
