"""TIP 5 sound: sound.json (voice + happy music + sfx from the script's Sound column) and work/cues.json (meme cues + Fu—)."""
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
IMP = S(8) + 36
sfx = [fx("sting", 2, -2),
       fx("ding", S(2) + 14, -5),                                                          # 2: his button lights
       fx("click", S(4) + 8, -2), *[fx("pop", S(4) + 12 + k * 5, -4 - k) for k in range(3)], fx("tick", S(4) + 13, -5), fx("pop", S(4) + 38, -6),   # 4
       fx("pop", S(5) + 14, -5), fx("click", S(5) + 26, -2), *[fx("pop", S(5) + 29 + k * 5, -4 - k) for k in range(3)], fx("tick", S(5) + 30, -5),  # 5
       fx("ding", S(6) + 40, -4),                                                          # 6: roof button
       fx("boing", S(7) + 5, -1),                                                          # 7 CRASH
       fx("click", S(8) + 3, -2), *[fx("pop", S(8) + d, -4) for d in (7, 12, 21)], fx("impact", S(8) + 32, -1), fx("crash", IMP, 0), fx("stamp", IMP + 1, 2),
       fx("stamp", wf(4, "pro") - 1, 0),                                                   # 9 PRO TIP
       fx("ding", S(10), -5), fx("pop", S(10) + 18, -4), fx("pop", S(10) + 48, -4), fx("tick", S(10) + 50, -5),
       fx("ding", S(11), -5),
       fx("ding", S(12), -5), *[fx("tick", S(12) + 8 + k * 12, -7) for k in range(4)], fx("click", S(12) + 66, -2),
       fx("ding", S(13), -5),
       fx("tick", S(14) + 20, -5),
       fx("impact", S(15), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "happy", "bpm": 120, "start": 0, "stop": round(S(15) / FPS - 0.05, 2), "level_db": -19}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["704942", S(4) + 44, 0.8],           # bruh: CASH/SEC back to 1
        ["581334", wf(3, "bonus"), 0.4],      # air horn: "Bonus!"
        ["497092", S(8) + 8, 0.55],           # swanee: the factory vanishes
        ["438912", S(8) + 33, 0.6],           # oof: he lands
        ["362206", IMP + 10, 0.7],            # wah-wah: TOASTED
        ["403002", S(9) + 4, 0.4],            # dizzy whistle
        ["512389", S(15), 1.0], ["fuuu", S(15) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(15) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
