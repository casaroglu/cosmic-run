"""TIP 6 sound: sound.json (voice + happy music + sfx from the script's Sound column) and work/cues.json (meme cues + Fu—)."""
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
IMP = S(7) + 28
sfx = [fx("sting", 2, -2),
       fx("ding", S(2) + 30, -5),                                                          # 2: Pixi's block
       fx("click", S(3) + 25, -2),                                                         # 3: hammer taps the easel
       *[fx("pop", S(4) + h, -3) for h in (12, 36, 60)], *[fx("tick", S(4) + h + 1, -6) for h in (12, 36, 60)],
       fx("thud", S(5) + 12, -3), fx("thud", S(5) + 36, -3), *[fx("tick", S(5) + 40 + k * 4, -8) for k in range(6)],
       fx("boing", S(6) + 5, -1),
       *[fx("thud", S(7) + h, -4) for h in (14, 17, 20)], fx("impact", S(7) + 27, -1), fx("crash", IMP, 0), fx("stamp", IMP + 1, 2),
       fx("stamp", wf(4, "pro") - 1, 0),
       fx("pop", S(9) + 14, -4), fx("thud", S(9) + 36, -6), fx("ding", S(9), -5),
       *[fx("pop", S(10) + a + 14, -4) for a in (24, 38, 52)], fx("ding", S(10), -5),
       fx("thud", S(11) + 40, -3), fx("magic", S(11) + 41, -4), fx("ding", S(11), -5),
       fx("ding", S(12), -5),
       fx("ding", S(13) + 6, -10),
       fx("impact", S(14), 0)]
json.dump({"voice": "work/voice.wav", "music": {"style": "happy", "bpm": 120, "start": 0, "stop": round(S(14) / FPS - 0.05, 2), "level_db": -19}, "sfx": sfx}, open('sound.json', 'w'), indent=1)
meme = [["704942", S(5) + 50, 0.7],           # bruh: FINISHED: 0 flashes
        ["497092", S(7) + 2, 0.55],           # swanee: the pile tips
        ["164572", S(7) + 27, 0.45],          # metal pipe: the dragon lands last
        ["362206", IMP + 10, 0.7],            # wah-wah: TOASTED
        ["403002", S(11) + 41, 0.35],         # dizzy whistle: respawn
        ["581334", wf(9, "dragons"), 0.4],    # air horn: "And dragons."
        ["512389", S(14), 1.0], ["fuuu", S(14) + 4, 1.0]]
json.dump({"meme": meme, "end": Eo(14) / FPS}, open('work/cues.json', 'w'), indent=1); print("sound ok", len(sfx))
