"""TIP 1 voice: Toast/Pixi from cb/line_XX.wav (Chatterbox, long pauses squeezed), Freebie = Kokoro am_michael +2 st, speed 1.2 (salesman).
Lays out the 14 shots from the script durations (extended if a line needs it) -> voice.wav, words.json, segments.json, timeline.json"""
import sys, json, os, wave, numpy as np
sys.path.insert(0, os.path.expanduser("~/cosmic-run/.claude/skills/story-video/scripts"))
import build_audio as B, align as A
import soundfile as sf
W = os.path.expanduser("~/cizgi/toast-tip1/work"); SR = B.SR
DUR = [1.5, 3.1, 3.5, 2.2, 2.4, 1.2, 2.2, 1.3, 3.8, 3.5, 3.1, 2.3, 2.8, 1.2]
lines = json.load(open(f"{W}/lines.json"))
RMS_DB = {"toast": -19.0, "pixi": -15.0, "freebie": -17.0}
SPOKEN = {"Robux!": "Robucks!", "Robux": "Robucks"}
spoken = lambda t: " ".join(SPOKEN.get(w, w) for w in t.split())
def lvl(x, sp):
    r = np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2) + 1e-9); x = x * (10 ** (RMS_DB.get(sp, -18) / 20) / r); return (np.tanh(x * 1.2) / 1.2).astype(np.float32)
def squeeze(y, mx=0.28):
    e = np.convolve(np.abs(y), np.ones(480) / 480, "same"); q = e < 0.008; out, i, N, M = [], 0, len(y), int(mx * SR)
    while i < N:
        j = i
        while j < N and q[j] == q[i]: j += 1
        seg = y[i:j]
        if q[i] and j - i > M and i > 0 and j < N: seg = np.concatenate([seg[: M // 2], seg[-M // 2:]])
        out.append(seg); i = j
    return np.concatenate(out)
def kok(text, v, st, spd):
    r = 2 ** (st / 12); x = B.trim(B.tts(text, v, spd / r)); return B.shape_voice(x, pitch=st) if st else x
PICK = {4: f"{W}/cb_re/cand_04_0.wav", 5: f"{W}/cb_re/cand_05_1.wav"}   # retakes: "Pro tip." without the trailing tail; Robux said "Roh-bucks"
clips = []
for i, (sp, text, shot, off) in enumerate(lines):
    cb = PICK.get(i, f"{W}/cb/line_{i:02d}.wav")
    if sp in ("toast", "pixi"):
        y0, sr0 = sf.read(cb, dtype="float32"); y0 = y0 if y0.ndim == 1 else y0.mean(1); x = np.interp(np.arange(int(len(y0) * SR / sr0)) * sr0 / SR, np.arange(len(y0)), y0).astype(np.float32); x = squeeze(B.trim(x))
    elif sp == "freebie": x = kok(spoken(text), "am_michael", 2, 1.2)
    clips.append(lvl(np.concatenate([x, np.zeros(int(0.1 * SR), np.float32)]), sp))
starts, shots, t = [None] * len(lines), [], 0.0
for si, d in enumerate(DUR, 1):
    s0, need, prev = t, d, None
    for i, (sp, text, shot, off) in enumerate(lines):
        if shot != si: continue
        st = (prev + float(off.split("+")[1])) if isinstance(off, str) else s0 + off
        starts[i] = st; prev = st + len(clips[i]) / SR; need = max(need, prev - s0 + 0.25)
    shots.append({"n": si, "s": round(s0, 3), "e": round(s0 + need, 3)}); t = s0 + need
y = np.zeros(int((t + 0.1) * SR), np.float32); words, segs = [], []
for i, (sp, text, shot, off) in enumerate(lines):
    x = clips[i]; a = int(starts[i] * SR); y[a:a + len(x)] += x[: len(y) - a]
    ws = A.word_times(text, spoken(text), x, SR, starts[i])
    try: ws = A.refine(ws, x, SR, starts[i])
    except Exception as e: print("refine skip", e)
    for w in ws: words.append({"w": w["w"], "s": round(w["t0"], 3), "e": round(max(w["t1"], w["t0"] + 0.05), 3), "sp": sp})
    segs.append({"sp": sp, "text": text, "shot": shot, "s": round(starts[i], 3), "e": round(starts[i] + len(x) / SR, 3)})
with wave.open(f"{W}/voice.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(words, open(f"{W}/words.json", "w"), indent=0); json.dump(segs, open(f"{W}/segments.json", "w"), indent=1)
json.dump({"total": round(t, 3), "shots": shots}, open(f"{W}/timeline.json", "w"), indent=1)
print("total", round(t, 2), "frames", round(t * 30)); [print(s) for s in shots]; [print(s["shot"], s["s"], s["e"], round(s["e"] - s["s"], 2), s["sp"], s["text"]) for s in segs]
