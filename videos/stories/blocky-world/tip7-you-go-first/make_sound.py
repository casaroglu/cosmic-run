"""TIP 7 sound: sound.json (voice + mischief music + sfx from the script's Sound column) and work/cues.json (meme cues + Fu—)."""
import json
T = json.load(open('work/timeline.json'))['shots']; FPS = 30
S = lambda n: round(T[n - 1]['s'] * FPS); Eo = lambda n: round(T[n - 1]['e'] * FPS)
fx = lambda kind, f, db=0: {"t": round(f / FPS, 3), "kind": kind, "gain_db": db}
W = json.load(open('work/words.json')); SG = json.load(open('work/segments.json'))
def wf(i, word):
    a, b = SG[i]['s'] - 0.05, SG[i]['e']
    for w in W:
        if a <= w['s'] <= b and w['w'].lower().strip('!.?,"').replace("'", "").startswith(word): return round(w['s'] * FPS)
    return round(SG[i]['s'] * FPS)
IMP = S(7) + 30
sfx = [fx("sting", 2, -2),
       fx("door", S(2) + 2, -6), fx("ding", S(2) + 4, -6),
       fx("pop", S(4) + 16, -4), fx("tick", S(4) + 17, -4), fx("pop", S(4) + 50, -6),
       fx("pop", S(5) + 16, -4), fx("tick", S(5) + 17, -4), fx("thud", S(5) + 27, -6), fx("pop", S(5) + 60, -6),
       fx("boing", S(6) + 12, -1),
       fx("door", S(7) + 20, -6), fx("crash", IMP, 0), fx("stamp", IMP + 1, 2),
       fx("stamp", wf(5, "pro") - 1, 0),
       fx("ding", S(9), -5), fx("click", S(9) + 28, -2), fx("click", S(9) + 30, -2), fx("magic", S(9) + 40, -8),
       fx("ding", S(10), -5), fx("pop", S(10) + 40, -4), fx("thud", S(10) + 68, -5),
       fx("ding", S(11), -5), fx("thud", S(11) + 26, -2),
       fx("ding", S(12), -5),
       fx("door", S(13) + 18, -6), fx("footsteps", wf(10, "ill") - 4, -8),
       fx("impact", S(14), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "mischief", "bpm": 120, "start": 0, "stop": round(S(14) / FPS - 0.05, 2), "level_db": -18}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["71853", S(6) + 10, 0.6],             # record scratch: the box is empty
        ["704942", S(6) + 26, 0.8],            # bruh
        ["362206", IMP + 10, 0.7],             # wah-wah: TOASTED
        ["438912", S(11) + 66, 0.55],          # oof: the Admin shrugs
        ["581334", wf(10, "ooh"), 0.45],       # air horn: "Ooh, two dragons"
        ["512389", S(14), 1.0], ["fuuu", S(14) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(14) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
