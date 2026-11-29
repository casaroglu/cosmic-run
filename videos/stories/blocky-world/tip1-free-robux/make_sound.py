"""TIP 1 sound: sound.json (voice + mischief music + sfx from the script's Sound column) and work/cues.json (meme cues + Fu—)."""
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
S5 = S(5); CAPF, ITEM0, FLY = S5 + 22, S5 + 30, 10
IMP = S(7) + 26; LAND = S(7) + 22
sfx = [fx("sting", 2, -2),
       fx("door", S(2), -2), fx("ding", S(2) + 12, -6),                                   # shot 2
       fx("click", S(4) + 22, -3), *[fx("tick", S(4) + 26 + k * 10, -4) for k in range(3)],  # shot 4 key, crank
       fx("click", S5 + 18, -5),                                                          # shot 5 locker opens
       *[fx("pop", ITEM0 + (i - 1) * 3 + FLY, -5 - (i % 3)) for i in range(1, 12, 3)], fx("pop", CAPF + FLY, -4),
       *[fx("tick", ITEM0 + (i - 1) * 3 + FLY, -9) for i in range(1, 12)],
       fx("boing", S(6) + 6, -1),                                                         # CRASH
       fx("thud", LAND, -1), fx("crash", IMP, 0), fx("stamp", IMP + 1, 2),               # fail screen
       fx("stamp", wf(4, "pro") - 1, 0),                                                  # PRO TIP
       fx("ding", S(9), -5), fx("ding", S(10), -5), fx("click", S(11) + 48, -3), fx("ding", S(11), -5), fx("ding", S(12), -5),
       fx("door", S(13) + 14, -2), fx("impact", S(14), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "mischief", "bpm": 120, "start": 0, "stop": round(S(14) / FPS - 0.05, 2), "level_db": -18}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["71853", S(4) + 24, 0.6],            # record scratch: the crank starts
        ["497092", ITEM0 + 4, 0.55],          # swanee: the shelves empty
        ["704942", Eo(5) - 4, 0.8],           # bruh: 0 items
        ["438912", LAND + 1, 0.6],            # oof: box over his head
        ["362206", IMP + 10, 0.7],            # wah-wah: TOASTED
        ["403002", S(9) + 22, 0.45],          # dizzy whistle: he gets up
        ["581334", wf(9, "ooh"), 0.45],       # air horn: version two
        ["512389", S(14), 1.0], ["fuuu", S(14) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(14) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
