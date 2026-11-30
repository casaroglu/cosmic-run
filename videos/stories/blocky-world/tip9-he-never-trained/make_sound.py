"""TIP 9 sound: sound.json + work/cues.json."""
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
IMP = S(8) + 30
sfx = [fx("sting", 2, -2), fx("ding", S(2) + 4, -6), fx("pop", S(2) + 30, -7)]
for n in (4, 5): a = S(n); sfx += [fx("click", a + 14, -4), fx("thud", a + 32, -3), fx("pop", a + 70, -4)]
sfx += [fx("pop", S(6) + 42, -4), fx("boing", S(7) + 6, -1),
        fx("thud", S(8) + 12, -1), fx("crash", IMP, 0), fx("stamp", IMP + 1, 2),
        fx("stamp", wf(4, "pro") - 1, 0), fx("ding", S(10), -5)]
sfx += [fx("tick", S(10) + r, -5) for r in (22, 40, 58, 76)]
a = S(11); sfx += [fx("ding", a, -5), fx("click", a + 30, -3), fx("pop", a + 76, -4)]
a = S(12); sfx += [fx("ding", a, -5), fx("pop", a + 74, -4), fx("tick", a + 80, -5), fx("tick", a + 104, -5)]
sfx += [fx("ding", S(13), -5), fx("tick", S(14) + 12, -6), fx("ding", wf(9, "ooh"), -9), fx("impact", S(15), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "mischief", "bpm": 120, "start": 0, "stop": round(S(15) / FPS - 0.05, 2), "level_db": -18}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["71853", S(7) + 2, 0.6],            # record scratch: the toast goes straight up
        ["362206", IMP + 10, 0.7],           # wah-wah: TOASTED
        ["704942", S(5) + 72, 0.7],          # bruh: CASH/SEC still 0
        ["438912", S(8) + 12, 0.5],          # oof: slice lands
        ["581334", wf(9, "ooh"), 0.45],      # air horn: bigger toast
        ["512389", S(15), 1.0], ["fuuu", S(15) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(15) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
