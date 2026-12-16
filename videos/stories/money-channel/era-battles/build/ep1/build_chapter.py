#!/usr/bin/env python3
"""Winner Stays On ep1 · build one chapter: voice -> beats timing -> story.js -> SFX/music mix.
Usage: ~/cizgi/.venv/bin/python build_chapter.py episode.json ch03 [--novoice]
episode.json: {"chapters":[{"id":"ch03","title":..,"lad":[lit,champ],"beats":[{"text":..,"shot":..,<params>,"ov":{..},"hold":0.0}]}]}
A beat with empty text is a silent beat of length `hold` (default 1.5 s)."""
import json, sys, os, numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.abspath(__file__))
ep = json.load(open(sys.argv[1])); cid = sys.argv[2]; novoice = "--novoice" in sys.argv
ch = next(c for c in ep["chapters"] if c["id"] == cid)
D = os.path.join(ROOT, cid); os.makedirs(D, exist_ok=True); os.makedirs(D + "/stills", exist_ok=True)
for d in ["engine", "vendor", "fonts", "tools"]:
    if not os.path.exists(f"{D}/{d}"): os.symlink(f"../../era-01/{d}", f"{D}/{d}")
for d in ["lib", "img"]:
    if not os.path.exists(f"{D}/{d}"): os.symlink(f"../{d}", f"{D}/{d}")
VSR = 24000; LEAD = 0.4

# ---------- voice ----------
if not novoice:
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.expanduser("~/.cache/kokoro/kokoro-v1.0.onnx"), os.path.expanduser("~/.cache/kokoro/voices-v1.0.bin"))
    clips = []
    for i, b in enumerate(ch["beats"]):
        txt = (b.get("text") or "").strip()
        if txt:
            a, sr = k.create(txt, voice="bm_fable", speed=0.94, lang="en-gb"); clips.append(a.astype(np.float32))
        else: clips.append(np.zeros(0, np.float32))
    np.save(f"{D}/clips.npy", np.array(clips, dtype=object), allow_pickle=True)
clips = list(np.load(f"{D}/clips.npy", allow_pickle=True))
t = LEAD; out = [np.zeros(int(LEAD * VSR), np.float32)]; beats = []
for i, (b, a) in enumerate(zip(ch["beats"], clips)):
    dur = len(a) / VSR
    if dur == 0: dur = b.get("hold", 1.5); gap = 0.0
    else: gap = b.get("gap", 0.55) + b.get("hold", 0.0)
    if b["shot"] in ("belt", "stay") and len(a): gap = max(gap, 1.1)
    bb = {kk: vv for kk, vv in b.items() if kk not in ("text", "gap", "hold")}
    if b["shot"] == "corner": bb["card"] = b.get("text", "")
    bb["t0"] = round(t, 3); bb["t1"] = round(t + dur + gap, 3); bb["say"] = round(dur, 3); beats.append(bb)
    out += [a, np.zeros(int(round((dur if not len(a) else 0) * VSR)) + int(round(gap * VSR)), np.float32)]; t += dur + gap
beats[-1]["t1"] = round(t + 0.6, 3); T = beats[-1]["t1"]; beats[0]["t0"] = 0.0
v = np.concatenate(out); sf.write(f"{D}/voice.wav", v, VSR)
if ch.get("lad"): beats[0].setdefault("lad", ch["lad"])
json.dump({"T": T, "beats": beats}, open(f"{D}/timeline.json", "w"), indent=1)

# ---------- story.js ----------
imgs = ep.get("imgs", {})
open(f"{D}/story.js", "w").write(
    "import { makeChapter } from \"./lib/wso.js\";\n"
    f"const B = {json.dumps(beats)};\n"
    f"const C = makeChapter(B, {{ imgs: {json.dumps(imgs)}, frames: {int(T * 30)} }});\n"
    "export const meta = C.meta; export function build(E) { C.build(E); } export function frame(f, E) { return C.frame(f, E); }\n")

# ---------- SFX + bed ----------
sr = 48000; N = int(T * sr); rng = np.random.default_rng(abs(hash(cid)) % 999)
vv = np.interp(np.linspace(0, len(v) - 1, int(len(v) * sr / VSR)), np.arange(len(v)), v).astype(np.float32)
voice = np.zeros(N, np.float32); voice[:min(N, len(vv))] = vv[:N]
fx = np.zeros(N, np.float32); bed = np.zeros(N, np.float32)
def add(buf, t, s, g=1.0):
    i = int(t * sr); j = min(N, i + len(s))
    if 0 <= i < N: buf[i:j] += g * s[:j - i]
def lp(x, k):
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)): acc += k * (x[i] - acc); y[i] = acc
    return y
def noise(m, k): return lp(rng.standard_normal(m).astype(np.float32), k)
def drum(f0=55, d=0.45, n=0.25):
    m = int(sr * d * 4); tt = np.arange(m) / sr
    return (np.sin(2 * np.pi * (f0 * tt + 1.2 * (1 - np.exp(-tt / 0.03)))) * np.exp(-tt / d) + noise(m, 0.15) * np.exp(-tt / 0.03) * n).astype(np.float32)
def thunk(f0=180, d=0.06, bright=0.35):
    m = int(sr * 0.25); tt = np.arange(m) / sr
    return (0.6 * (np.sin(2 * np.pi * f0 * tt) * np.exp(-tt / d) + noise(m, bright) * np.exp(-tt / 0.012))).astype(np.float32)
def slap():
    m = int(sr * 0.2); tt = np.arange(m) / sr; return (noise(m, 0.5) * np.exp(-tt / 0.018)).astype(np.float32)
def bell(f=880, d=1.4):
    m = int(sr * d * 3); tt = np.arange(m) / sr
    return (0.25 * sum(a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt / (d / r)) for a, r in [(1, 1), (0.5, 2.76), (0.3, 5.4), (0.2, 8.9)]) * np.minimum(1, tt / 0.002)).astype(np.float32)
def hoof():
    m = int(sr * 0.12); tt = np.arange(m) / sr
    return ((np.sin(2 * np.pi * 120 * tt) * 0.8 + noise(m, 0.25)) * np.exp(-tt / 0.025)).astype(np.float32)
def gallop(t0, t1, g):
    t = t0
    while t < t1:
        for o in (0, 0.09, 0.18, 0.27): add(fx, t + o, hoof(), g * (0.8 + 0.4 * rng.random()))
        t += 0.42
def shot(big=1.0):  # musket / rifle crack (no whoosh: short noise burst + low thump)
    m = int(sr * 0.5); tt = np.arange(m) / sr
    return (big * (noise(m, 0.7) * np.exp(-tt / 0.02) * 0.9 + np.sin(2 * np.pi * 70 * tt) * np.exp(-tt / 0.12) * 0.7)).astype(np.float32)
def clack():
    m = int(sr * 0.08); tt = np.arange(m) / sr; return (noise(m, 0.8) * np.exp(-tt / 0.006) * 0.6).astype(np.float32)
def buzz(t0, t1, g):  # drone motor hum (steady, not a riser)
    i0, i1 = int(t0 * sr), min(N, int(t1 * sr)); tt = np.arange(i1 - i0) / sr
    s = (0.5 * np.sign(np.sin(2 * np.pi * 190 * tt)) * 0.3 + 0.2 * np.sin(2 * np.pi * 380 * tt)) * np.minimum(1, tt / 0.3) * np.minimum(1, (tt[-1] - tt + 1e-3) / 0.3) if len(tt) else tt
    fx[i0:i1] += g * lp(s.astype(np.float32), 0.3)
def boom():
    m = int(sr * 1.2); tt = np.arange(m) / sr; return (noise(m, 0.08) * np.exp(-tt / 0.25) * 1.4 + np.sin(2 * np.pi * 45 * tt) * np.exp(-tt / 0.3)).astype(np.float32)

for b in beats:
    t0, t1, s = b["t0"], b["t1"], b["shot"]; dur = t1 - t0; ov = b.get("ov", {})
    if ov.get("chapter"): add(fx, t0 + 0.05, drum(48, 0.6, 0.3), 0.9)
    if ov.get("stamp"): add(fx, t0 + ov.get("stampAt", 0.4), drum(45, 0.35, 0.3), 0.8)
    if s in ("belt",): add(fx, t0 + 0.7, slap(), 0.9); add(fx, t0 + 0.72, bell(), 0.6); add(fx, t0 + 0.75, drum(45, 0.35, 0.3), 0.9)
    if s == "stay":
        if b.get("result", "loss") != "draw": add(fx, t0 + 0.55, drum(70, 0.12, 0.6), 0.7)
        add(fx, t0 + 0.7, drum(45, 0.35, 0.3), 0.9)
    if s == "intro" and b.get("who") in ("rider", "knight", "samurai"): gallop(t0, t0 + 1.6, 0.7)
    if s == "duel":
        att = b.get("attacker", b["a"]); wpn = b.get("wpn") or {"hunter": "spear", "archer": "arrow", "legion": "pilum", "rider": "arrow", "knight": "lance", "samurai": "arrow", "arq": "bullet", "rifleman": "bullet", "mg": "mg", "op": "drone"}[att]
        a0 = t0 + dur * b.get("at", 0.25); a1 = t0 + dur * b.get("until", 0.7); n = b.get("n", 6)
        if b.get("action") == "charge": gallop(t0, a1, 0.8)
        if wpn == "arrow":
            for i in range(n): add(fx, a0 + (a1 - a0) * (i + 0.9) / (n + 2), thunk(160 + 20 * (i % 4), 0.05, 0.4), 0.55)
        elif wpn in ("spear", "pilum"): add(fx, a0, slap(), 0.3); add(fx, a1, thunk(110, 0.08, 0.2), 0.9)
        elif wpn == "bullet": add(fx, a0 - 0.15, clack(), 0.5); add(fx, a0, shot(1.0 if att == "arq" else 0.8), 0.9)
        elif wpn == "mg":
            tt = a0
            while tt < a1: add(fx, tt, shot(0.45), 0.6); tt += 60 / 480
        elif wpn == "drone": buzz(t0 + 0.2, a1, 0.12); add(fx, a1, boom(), 0.8)
        if b.get("loser"): add(fx, a1 + dur * 0.03, drum(70, 0.12, 0.6), 0.7)
    if s == "wall" and b.get("vs") and b.get("attack") != "charge":
        for i in range(6): add(fx, t0 + dur * (0.2 + 0.08 * i), thunk(240, 0.04, 0.5), 0.5)
    if s == "wall" and b.get("attack") == "charge":
        gallop(t0, t0 + dur * 0.3, 0.7); tt = t0 + dur * 0.25
        for i in range(5): add(fx, tt + i * 0.28, shot(0.9), 0.8)
    if s == "rules": add(fx, t0 + 0.3, slap(), 0.35)
    if s == "lineup": pass
    if s == "endcard": add(fx, t0 + 0.1, drum(48, 0.6, 0.3), 0.8)

bpm = ep.get("bpm", 84); beat = 60 / bpm; t = 0.0; i = 0
pat = [1, 0, 0.5, 0, 0.8, 0, 0.5, 0.4]
while t < T - 1:
    a = pat[i % 8]
    if a: add(bed, t, drum(62 if i % 8 == 0 else 80, 0.25, 0.15), 0.3 * a)
    t += beat / 2; i += 1
tt = np.arange(N) / sr
bed += (0.05 * np.sin(2 * np.pi * 55 * tt) + 0.03 * np.sin(2 * np.pi * 82.4 * tt) + 0.02 * np.sin(2 * np.pi * 110 * tt + np.sin(tt * 0.3))).astype(np.float32) * np.minimum(1, tt / 2.0)
quiet = np.ones(N, np.float32)  # thin the bed under meters/maps/quotes
for b in beats:
    if b["shot"] in ("quote", "corner"): quiet[int(b["t0"] * sr):int(b["t1"] * sr)] = 0.45
venv = np.convolve(np.abs(voice), np.ones(int(sr * 0.15)) / int(sr * 0.15), mode="same"); duck = 1 - 0.55 * np.clip(venv / 0.05, 0, 1)
fade = np.clip(tt / 0.3, 0, 1) * np.clip((T - tt) / 0.5, 0, 1)
mix = (voice + fx * 0.6 + bed * duck * quiet * 0.75) * fade
mix /= max(1e-6, np.abs(mix).max()) / 0.89
sf.write(f"{D}/mix.wav", np.stack([mix, mix], 1), sr)
print(cid, "T =", round(T, 2), "s ·", len(beats), "beats")
