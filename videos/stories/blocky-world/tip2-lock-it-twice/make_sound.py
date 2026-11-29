"""TIP 2 sound: sound.json (voice + mischief music + sfx from the script's Sound column) and work/cues.json (meme cues + Fu—)."""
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
IMP = S(7) + 24; HIT = IMP - 2
sfx = [fx("sting", 2, -2),
       fx("ding", S(2) + 4, -6),
       fx("click", S(4) + 18, -3), fx("pop", S(4) + 36, -4),                                   # key in, sleeve takes it
       fx("footsteps", S(5) + 4, -8), fx("click", S(5) + 38, -3), fx("pop", S(5) + 56, -4), fx("tick", S(5) + 57, -4),
       fx("boing", S(6) + 6, -1),
       fx("impact", HIT, -2), fx("crash", IMP, 0), fx("stamp", IMP + 1, 2),
       fx("stamp", wf(3, "pro") - 1, 0),
       fx("ding", S(9), -5), fx("click", S(9) + 26, -2), fx("tick", S(9) + 32, -5),
       fx("ding", S(10), -5),
       fx("ding", S(11), -5), fx("thud", S(11) + 30, -1),
       fx("ding", S(12), -5),
       fx("click", S(13) + 14, -3), fx("click", S(13) + 20, -3),
       fx("impact", S(14), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "mischief", "bpm": 120, "start": 0, "stop": round(S(14) / FPS - 0.05, 2), "level_db": -18}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["71853", S(4) + 34, 0.6],            # record scratch: the sleeve grabs the key
        ["497092", S(5) + 48, 0.55],          # swanee: Toast drains to grey
        ["704942", S(5) + 59, 0.8],           # bruh: GUEST
        ["438912", HIT + 1, 0.6],             # oof: face on the glass
        ["362206", IMP + 10, 0.7],            # wah-wah: TOASTED
        ["581334", wf(9, "oh"), 0.45],        # air horn: "Oh, staff!"
        ["512389", S(14), 1.0], ["fuuu", S(14) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(14) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
