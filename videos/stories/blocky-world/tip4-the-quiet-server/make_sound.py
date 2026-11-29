"""TIP 4 sound: sound.json (voice + mischief music + sfx from the script's Sound column) and work/cues.json (meme cues + Fu—)."""
import json
T = json.load(open('work/timeline.json'))['shots']; FPS = 30
S = lambda n: round(T[n - 1]['s'] * FPS); Eo = lambda n: round(T[n - 1]['e'] * FPS)
fx = lambda kind, f, db=0: {"t": round(f / FPS, 3), "kind": kind, "gain_db": db}
W = json.load(open('work/words.json')); SG = json.load(open('work/segments.json'))
def wf(i, word):
    a, b = SG[i]['s'] - 0.05, SG[i]['e']
    for w in W:
        if a <= w['s'] <= b and w['w'].lower().strip('!.?,"').startswith(word): return round(w['s'] * FPS)
    return round(SG[i]['s'] * FPS)
IMP = S(7) + 22
a3, a4, a7, a9, a10, a11 = S(3), S(4), S(7), S(9), S(10), S(11)
bb = round(SG[9]['s'] * FPS) + 6
sfx = [fx("sting", 2, -2), fx("ding", S(2) + 4, -6),
       fx("pop", a3 + 18, -4), fx("pop", a3 + 19, -5), fx("pop", a3 + 20, -4), fx("sting", a3 + 18, -5),
       fx("footsteps", a4 + 2, -6), fx("pop", a4 + 44, -3),
       fx("pop", S(5) + 4, -4),
       fx("boing", S(6) + 4, -1),
       fx("thud", a7 + 8, -2), fx("thud", a7 + 10, -2), fx("thud", a7 + 12, -1), fx("crash", IMP, 0), fx("stamp", IMP + 1, 2),
       fx("stamp", wf(4, "pro") - 1, 0),
       fx("ding", a9, -5), fx("click", a9 + 56, -2),
       fx("ding", a10, -5), fx("click", a10 + 50, -2), fx("tick", a10 + 62, -5), fx("tick", a10 + 72, -5),
       fx("ding", a11, -5), fx("pop", a11 + 80, -3),
       fx("ding", S(12), -5),
       *[fx("tick", bb + x, -4) for x in (10, 22, 34)],
       fx("impact", S(14), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "mischief", "bpm": 120, "start": 0, "stop": round(S(14) / FPS - 0.05, 2), "level_db": -18}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["71853", a3 + 18, 0.55],           # record scratch: everyone stops
        ["497092", a4 + 46, 0.5],           # swanee: the egg trots off
        ["438912", a7 + 12, 0.6],           # oof: the ring falls in
        ["362206", IMP + 10, 0.7],          # wah-wah: TOASTED
        ["581334", bb + 2, 0.45],           # air horn: EVERYBODY JOIN!!
        ["512389", S(14), 1.0], ["fuuu", S(14) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(14) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
