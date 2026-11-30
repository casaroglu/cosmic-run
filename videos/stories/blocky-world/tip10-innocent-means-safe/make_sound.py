"""TIP 10 sound: sound.json + work/cues.json."""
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
IMP = S(8) + 22
sfx = [fx("sting", 2, -2), fx("ding", S(2) + 4, -6), fx("pop", S(2) + 6, -6)]
a = S(4); sfx += [fx("pop", a + 18, -4), fx("thud", a + 30, -2), fx("tick", a + 34, -5)]
hit5 = wf(3, "guy") + 14; sfx += [fx("pop", wf(3, "pie") + 4, -4), fx("thud", hit5, -2), fx("tick", hit5 + 4, -5)]
a = S(6); sfx += [fx("thud", a + 12, -3), fx("pop", a + 14, -5), fx("magic", a + 40, -6)]
sfx += [fx("boing", S(7) + 6, -1), fx("pop", S(8) + 2, -4), fx("thud", S(8) + 12, -1), fx("crash", IMP, 0), fx("stamp", IMP + 1, 2), fx("stamp", wf(4, "pro") - 1, 0)]
a = S(10); sfx += [fx("ding", a, -5), fx("pop", a + 44, -4), fx("thud", a + 62, -2)]
a = S(11); sfx += [fx("ding", a, -5)] + [fx("tick", a + 18 + 10 * k, -5) for k in range(5)]
a = S(12); sq = wf(7, "hero") - 4; sfx += [fx("ding", a, -5), fx("thud", a + 6, -3), fx("magic", a + 28, -6), fx("pop", a + 44, -4), fx("pop", sq, -5), fx("thud", sq + 14, -3)]
sfx += [fx("ding", S(13), -5), fx("magic", S(14) + 6, -7), fx("footsteps", wf(9, "ill") - 4, -8), fx("impact", S(15), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "mischief", "bpm": 120, "start": 0, "stop": round(S(15) / FPS - 0.05, 2), "level_db": -18}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["704942", S(4) + 40, 0.7],          # bruh: out in round 1
        ["438912", hit5, 0.5],               # oof: "Are you the pie guy?"
        ["71853", S(7) + 2, 0.6],            # record scratch: red hoodie winds up
        ["362206", IMP + 10, 0.7],           # wah-wah: TOASTED
        ["581334", wf(9, "next"), 0.45],     # air horn: "next round"
        ["512389", S(15), 1.0], ["fuuu", S(15) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(15) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
