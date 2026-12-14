# words.json <- Kokoro word times; each phrase start snapped to the nearest speech onset (<=0.35 s)
import sys, json, wave, numpy as np
sys.path.insert(0, "tools"); from timing import phrases_of
t = json.load(open("work/words_tts.json"))
w = wave.open("work/voice.wav"); sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float)
if w.getnchannels() == 2: a = a[::2]
hop = sr // 100; rms = np.array([np.sqrt(np.mean(a[i:i+hop]**2)) for i in range(0, len(a)-hop, hop)]); on = rms > rms.max()*0.03
ons = [i/100 for i in range(1, len(on)) if on[i] and not on[max(0, i-15):i].any()]
words = [{"w": x["w"], "s": x["s"], "e": x["e"]} for x in t]
starts = [i for i in range(len(words)) if i == 0 or words[i-1]["w"][-1] in ".?!"] + [len(words)]
sent = list(zip(starts, starts[1:])); lo = 0.0
for n, (a0, a1) in enumerate(sent):
    s0 = words[a0]["s"]; c = [o for o in ons if o >= lo and abs(o - s0) <= 0.5]
    d = (min(c, key=lambda o: abs(o - s0)) - s0) if c else 0
    for k in range(a0, a1): words[k]["s"] = round(words[k]["s"] + d, 3); words[k]["e"] = round(words[k]["e"] + d, 3)
    lo = words[a0]["e"] + 0.05
    if abs(d) > 0.02: print(f"{words[a0]['w']:12s} {d:+.2f}")
# squeeze a sentence that now runs into the next one
for n, (a0, a1) in enumerate(sent[:-1]):
    nxt = words[a1]["s"] - 0.03; S0 = words[a0]["s"]; E0 = words[a1-1]["e"]
    if E0 > nxt:
        f = (nxt - S0) / (E0 - S0)
        for k in range(a0, a1): words[k]["s"] = round(S0 + (words[k]["s"] - S0) * f, 3); words[k]["e"] = round(S0 + (words[k]["e"] - S0) * f, 3)
        print("sıkıştırıldı:", words[a0]["w"], round(f, 2))
# sentences with a collapsed word (Kokoro hyphen/number glitch): re-time by syllables inside the sentence span
import re
def syl(x): return max(1, len(re.findall(r"[aeiouy]+", x.lower().replace("-", " "))))
for a0, a1 in sent:
    if any(words[k]["e"] - words[k]["s"] < 0.06 or (k + 1 < a1 and words[k + 1]["s"] <= words[k]["s"]) for k in range(a0, a1)):
        S0, E0 = words[a0]["s"], words[a1 - 1]["e"]; ss = [syl(words[k]["w"]) for k in range(a0, a1)]; T = sum(ss); acc = 0
        for j, k in enumerate(range(a0, a1)):
            words[k]["s"] = round(S0 + (E0 - S0) * acc / T, 3); acc += ss[j]; words[k]["e"] = round(S0 + (E0 - S0) * acc / T, 3)
        print("hece ile yeniden:", " ".join(words[k]["w"] for k in range(a0, a1)))
json.dump(words, open("work/words.json", "w"), indent=0)
json.dump(phrases_of(words), open("work/phrases.json", "w"), indent=1)
