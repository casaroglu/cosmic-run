"""TIP 3 sound: sound.json (voice + mischief music + sfx from the script's Sound column) and work/cues.json (meme cues + Fu—)."""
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
IMP = S(8) + 24; LAND = S(8) + 14
a4, a5, a12 = S(4), S(5), S(12); crack = a12 + 26
sfx = [fx("sting", 2, -2), fx("ding", S(2) + 4, -6),
       fx("footsteps", a4 + 2, -9), fx("pop", a4 + 46, -4), fx("tick", a4 + 47, -5),
       fx("pop", a5 + 10, -4), fx("pop", a5 + 26, -4), fx("tick", a5 + 12, -5),
       fx("footsteps", S(6) + 4, -10),
       fx("boing", S(7) + 4, -1),
       fx("thud", LAND - 4, -2), fx("thud", LAND - 2, -2), fx("thud", LAND, -1), fx("crash", IMP, 0), fx("stamp", IMP + 1, 2),
       fx("stamp", wf(4, "pro") - 1, 0),
       *[fx("tick", S(10) + x, -4) for x in (10, 22, 34, 46)], fx("ding", S(10), -5),
       fx("ding", S(11), -5),
       fx("ding", a12, -5), fx("pop", crack, -3), fx("tick", crack + 14, -5), fx("tick", crack + 44, -5),
       fx("ding", S(13), -5),
       fx("ding", wf(9, "or") - 8, -12),
       fx("impact", S(15), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "mischief", "bpm": 120, "start": 0, "stop": round(S(15) / FPS - 0.05, 2), "level_db": -18}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["497092", a4 + 40, 0.5],           # swanee: the red player lifts it
        ["704942", a5 + 30, 0.75],          # bruh: two lost
        ["438912", LAND + 1, 0.6],          # oof: the pile lands
        ["362206", IMP + 10, 0.7],          # wah-wah: TOASTED
        ["71853", wf(9, "or"), 0.55],       # record scratch: "Or the gold one"
        ["512389", S(15), 1.0], ["fuuu", S(15) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(15) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
