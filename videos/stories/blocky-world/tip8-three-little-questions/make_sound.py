"""TIP 8 sound: sound.json + work/cues.json."""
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
sfx = [fx("sting", 2, -2), fx("door", S(2) + 2, -6), fx("ding", S(2) + 4, -6)]
for n in (4, 5, 6): sfx += [fx("pop", S(n) + 3, -5), fx("tick", S(n) + 18, -4), fx("pop", S(n) + 40, -4)]
sfx += [fx("door", S(6) + 64, -6), fx("boing", S(7) + 8, -1),
        fx("thud", IMP - 2, -2), fx("crash", IMP, 0), fx("stamp", IMP + 1, 2),
        fx("stamp", wf(6, "pro") - 1, 0),
        fx("ding", S(10), -5), fx("pop", S(10) + 10, -5), fx("pop", S(10) + 22, -5), fx("pop", S(10) + 34, -5), fx("click", S(10) + 70, -4),
        fx("ding", S(11), -5), fx("thud", S(11) + 60, -2),
        fx("ding", S(12), -5), fx("click", S(12) + 10, -2), fx("thud", S(12) + 22, -1), fx("click", wf(9, "report"), -2), fx("magic", wf(9, "report") + 30, -8),
        fx("ding", S(13), -5),
        fx("door", S(14) + 20, -6), fx("pop", wf(11, "here"), -4),
        fx("impact", S(15), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "mischief", "bpm": 120, "start": 0, "stop": round(S(15) / FPS - 0.05, 2), "level_db": -18}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["71853", S(7) + 6, 0.6],            # record scratch: the door is cardboard
        ["704942", S(7) + 22, 0.8],          # bruh
        ["362206", IMP + 10, 0.7],           # wah-wah: TOASTED
        ["438912", S(12) + 24, 0.55],        # oof: BLOCKED box lands
        ["581334", wf(11, "here"), 0.45],    # air horn: "Here."
        ["512389", S(15), 1.0], ["fuuu", S(15) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(15) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
