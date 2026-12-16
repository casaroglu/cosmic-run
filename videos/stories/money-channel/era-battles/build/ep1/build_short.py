#!/usr/bin/env python3
"""Vertical Shorts from Winner Stays On chapters. Run with the kokoro venv python (kokoro, soundfile, faster_whisper, PIL?).
Usage: python build_short.py shorts.json s1
Layout 1080x1920: blurred bg, top hook band, middle 16:9 footage (1080x608), bottom word captions, small logo, hidden key text last 1 s.
Timeline: cold open 1.5 s (chapter mix) -> hook line (new voice over the first reused beat's opening frames) -> reused beats (chapter video+mix)
-> bridge (new voice over last beat tail) -> CTA -> loop line over the cold-open footage."""
import json, sys, os, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.abspath(__file__))
S = next(x for x in json.load(open(sys.argv[1])) if x["id"] == sys.argv[2])
CH = S["chapter"]; CD = f"{ROOT}/{CH}"; OUT = f"{ROOT}/shorts/{S['id']}"; os.makedirs(OUT, exist_ok=True)
TL = json.load(open(f"{CD}/timeline.json"))["beats"]; clips = list(np.load(f"{CD}/clips.npy", allow_pickle=True))
FPS, SR, VSR = 30, 48000, 24000
mix, _ = sf.read(f"{CD}/mix.wav", dtype="float32"); mix = mix[:, 0] if mix.ndim > 1 else mix
nfr = len([f for f in os.listdir(f"{CD}/frames") if f.endswith(".jpg")])

from kokoro_onnx import Kokoro
K = Kokoro(os.path.expanduser("~/.cache/kokoro/kokoro-v1.0.onnx"), os.path.expanduser("~/.cache/kokoro/voices-v1.0.bin"))
def tts(t):
    if not t: return np.zeros(0, np.float32)
    a, _ = K.create(t, voice="bm_fable", speed=0.98, lang="en-gb"); return a.astype(np.float32)
up = lambda a: np.interp(np.linspace(0, len(a) - 1, int(len(a) * SR / VSR)), np.arange(len(a)), a).astype(np.float32) if len(a) else np.zeros(0, np.float32)

# segments: (kind, src_frame_start, n_frames, audio(48k) , voice_only(48k), freeze)
segs = []
def seg_from_chapter(t0, dur, voice_beat=None):
    f0 = int(t0 * FPS); n = int(round(dur * FPS)); a = mix[int(t0 * SR): int(t0 * SR) + int(n / FPS * SR)]
    a = np.pad(a, (0, max(0, int(n / FPS * SR) - len(a))))
    vo = np.zeros_like(a)
    if voice_beat is not None:
        b = TL[voice_beat]; v = up(clips[voice_beat]); off = int((b["t0"] - t0) * SR)
        if off < 0: v = v[-off:]; off = 0
        if off < len(vo): vo[off: off + len(v)] = v[: len(vo) - off]
    segs.append(dict(f0=f0, n=n, a=a, vo=vo))
def bed(n):  # quiet drum+drone bed for new lines
    tt = np.arange(n) / SR; d = 0.05 * np.sin(2 * np.pi * 55 * tt) + 0.03 * np.sin(2 * np.pi * 82.4 * tt)
    beat = 60 / 84 / 2; k = (tt % beat); d += 0.12 * np.sin(2 * np.pi * 62 * k) * np.exp(-k / 0.08) * ((np.floor(tt / beat) % 2) == 0)
    return d.astype(np.float32)
def seg_new(line, f0, still=False, pad=0.35):
    v = up(tts(line)); n = int(round((len(v) / SR + pad) * FPS)); L = int(n / FPS * SR)
    vo = np.zeros(L, np.float32); vo[: len(v)] = v[:L]; a = vo + bed(L) * 0.6
    segs.append(dict(f0=f0, n=n, a=a, vo=vo, still=still))

co = S["cold_open"]; cb = TL[co["beat"]]; ct0 = cb["t0"] + co.get("from", 0)
seg_from_chapter(ct0, co.get("dur", 1.5))                         # cold open (has its own voice bits; captions skip it)
segs[-1]["vo"][:] = 0; segs[-1]["nocap"] = True
first = TL[S["beats"][0]]
seg_new(S["hook_line"], int((first["t0"] + float(S.get("trim", {}).get(str(S["beats"][0]), 0))) * FPS))                   # hook over the first beat's opening frames
for bi in S["beats"]:
    b = TL[bi]; tr = float(S.get("trim", {}).get(str(bi), 0)); seg_from_chapter(b["t0"] + tr, b["t1"] - b["t0"] - tr, bi)
last_f = int(TL[S["beats"][-1]]["t1"] * FPS) - 1
if S.get("bridge_line"): seg_new(S["bridge_line"], last_f, still=True)
seg_new(S["cta_line"], last_f, still=True)
seg_new(S["loop_line"], int(ct0 * FPS), pad=0.1)                  # loop line over the cold-open footage -> flows into frame 1

A = np.concatenate([s["a"] for s in segs]); V = np.concatenate([s["vo"] for s in segs]); T = len(A) / SR
fade = np.clip(np.arange(len(A)) / SR / 0.05, 0, 1); A = A * fade
A /= max(1e-6, np.abs(A).max()) / 0.89
sf.write(f"{OUT}/audio.wav", np.stack([A, A], 1), SR); sf.write(f"{OUT}/voice16.wav", np.interp(np.linspace(0, len(V) - 1, int(len(V) * 16000 / SR)), np.arange(len(V)), V).astype(np.float32), 16000)

# ---------- captions: whisper words on the voice-only track ----------
from faster_whisper import WhisperModel
wm = WhisperModel("small.en", device="cpu", compute_type="int8")
vw, _ = sf.read(f"{OUT}/voice16.wav", dtype="float32")
words = []
for sgm in wm.transcribe(vw, word_timestamps=True, language="en")[0]:
    for w in sgm.words: words.append((w.start, w.end, w.word.strip()))
json.dump(words, open(f"{OUT}/words.json", "w"))
import re, difflib
EP = json.load(open(f"{ROOT}/episode.json")); CHB = next(c for c in EP["chapters"] if c["id"] == CH)["beats"]
def btxt(bi):
    t = CHB[bi].get("text", "")
    if str(bi) in S.get("trim", {}): t = re.split(r"(?<=[.!?])\s+", t, 1)[-1]
    return t
script = " ".join([S["hook_line"]] + [btxt(bi) for bi in S["beats"]] + [S.get("bridge_line", ""), S["cta_line"], S["loop_line"]]).split()
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
wn = [norm(w[2]) for w in words]; sn = [norm(w) for w in script]
tm = [None] * len(script)
for blk in difflib.SequenceMatcher(None, sn, wn, autojunk=False).get_matching_blocks():
    for k in range(blk.size): tm[blk.a + k] = (words[blk.b + k][0], words[blk.b + k][1])
known = [i for i, x in enumerate(tm) if x]
for i in range(len(script)):
    if tm[i] is None:
        lo = max([k for k in known if k < i], default=None); hi = min([k for k in known if k > i], default=None)
        if lo is None and hi is None: tm[i] = (0, 0.3)
        elif lo is None: tm[i] = (tm[hi][0] - 0.3 * (hi - i), tm[hi][0] - 0.3 * (hi - i) + 0.28)
        elif hi is None: tm[i] = (tm[lo][1] + 0.3 * (i - lo - 1), tm[lo][1] + 0.3 * (i - lo))
        else:
            f = (i - lo) / (hi - lo); t0 = tm[lo][1] + f * (tm[hi][0] - tm[lo][1]); tm[i] = (t0, t0 + 0.25)
words = [(tm[i][0], tm[i][1], script[i]) for i in range(len(script))]
chunks = []; cur = []
for w in words:
    cur.append(w)
    if len(cur) >= 3 or w[2].endswith((".", ",", "?", "!")): chunks.append(cur); cur = []
if cur: chunks.append(cur)

# ---------- frames ----------
FONT = "/Users/canberkasaroglu/cizgi/era-01/fonts/" + sorted(f for f in os.listdir("/Users/canberkasaroglu/cizgi/era-01/fonts") if f.lower().endswith((".ttf", ".otf")))[0]
def font(px):
    f = ImageFont.truetype(FONT, px)
    try: f.set_variation_by_axes([900])
    except Exception: pass
    return f
F_HOOK, F_CAP, F_LOGO, F_HID = font(104), font(92), font(34), font(64)
def wrap(d, txt, f, maxw):
    lines, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    if cur: lines.append(cur)
    return lines
def outlined(d, xy, txt, f, fill, sw=10, anchor="mm"): d.text(xy, txt, font=f, fill=fill, stroke_width=sw, stroke_fill="#1a1418", anchor=anchor)
cache = {}
FULL = {"meter", "map", "quote", "reach", "dossier", "rules", "endcard", "range", "intro", "lineup", "corner"}
def src(i):
    i = max(0, min(nfr - 1, i))
    if i not in cache:
        if len(cache) > 80: cache.clear()
        cache[i] = Image.open(f"{CD}/frames/f{i:05d}.jpg").convert("RGB")
    return cache[i]
total = int(round(T * FPS)); seq = []
for s in segs:
    for j in range(s["n"]): seq.append(s["f0"] if s.get("still") else s["f0"] + j)
seq = seq[:total] + [seq[-1]] * max(0, total - len(seq))
capoff = segs[0]["n"] / FPS  # captions start after the cold open
p = subprocess.Popen(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                      "-i", f"{OUT}/audio.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", f"{OUT}/{S['id']}.mp4"], stdin=subprocess.PIPE)
for fi, si in enumerate(seq):
    t = fi / FPS; im = src(si)
    bg = im.resize((96, 54)).filter(ImageFilter.GaussianBlur(2)).resize((3413, 1920)).crop((1166, 0, 2246, 1920))
    bg = Image.blend(bg, Image.new("RGB", bg.size, (16, 12, 20)), 0.55)
    zoom = 1.0 + (0.06 if t < 1.5 else 0.0) * (1 - t / 1.5)  # punch-in on the cold open
    sb = next((bb for bb in TL if bb["t0"] <= si / FPS < bb["t1"]), TL[-1])
    if sb["shot"] in FULL:
        fz = im.resize((int(1080 * zoom), int(608 * zoom)), Image.LANCZOS); ox = (fz.width - 1080) // 2; oy = (fz.height - 608) // 2
        mid = Image.new("RGB", (1080, 810), (16, 12, 20)); mid.paste(im.resize((1080, 810)).filter(ImageFilter.GaussianBlur(18)), (0, 0))
        mid = Image.blend(mid, Image.new("RGB", mid.size, (16, 12, 20)), 0.5); mid.paste(fz.crop((ox, oy, ox + 1080, oy + 608)), (0, 101))
        bg.paste(mid, (0, 540)); d = ImageDraw.Draw(bg)
        d.rectangle((0, 532, 1080, 540), fill="#ffcf4a"); d.rectangle((0, 1350, 1080, 1358), fill="#ffcf4a")
    else:
      W0, H0 = im.size; cw = int(H0 * 4 / 3 / zoom); chh = int(H0 / zoom); x0 = (W0 - cw) // 2 + int(S.get("crop_dx", 0) * W0); y0 = (H0 - chh) // 2
      x0 = max(0, min(W0 - cw, x0)); mid = im.crop((x0, y0, x0 + cw, y0 + chh)).resize((1080, 810), Image.LANCZOS)
      bg.paste(mid, (0, 540)); d = ImageDraw.Draw(bg)
      d.rectangle((0, 532, 1080, 540), fill="#ffcf4a"); d.rectangle((0, 1350, 1080, 1358), fill="#ffcf4a")
    hl = wrap(d, S["hook_text_top"].upper(), F_HOOK, 980)
    for k_, ln in enumerate(hl): outlined(d, (540, 290 + (k_ - (len(hl) - 1) / 2) * 118), ln, F_HOOK, "#ffcf4a", 12)
    tc = t - capoff
    ch = None
    for ci, c in enumerate(chunks):
        nxt = chunks[ci + 1][0][0] - 0.05 if ci + 1 < len(chunks) else 1e9
        if c[0][0] - 0.05 <= tc < min(nxt, c[-1][1] + 0.6): ch = c; break
    if ch and t >= capoff:
        txt = " ".join(w[2] for w in ch).upper(); cl = wrap(d, txt, F_CAP, 1000)
        pop = min(1.0, (tc - ch[0][0] + 0.05) / 0.12)
        for k_, ln in enumerate(cl): outlined(d, (540, 1540 + (k_ - (len(cl) - 1) / 2) * 104), ln, F_CAP, "#ffffff" if pop >= 1 else "#ffe9a8", 11)
    d.text((40, 1830), "HISTORY SKETCHES", font=F_LOGO, fill=(255, 255, 255, 200), stroke_width=4, stroke_fill="#1a1418")
    if T - t < 1.0 and S.get("hidden_text"):
        for k_, ln in enumerate(wrap(d, S["hidden_text"].upper(), F_HID, 900)): outlined(d, (540, 1720 + k_ * 74), ln, F_HID, "#ffcf4a", 8)
    p.stdin.write(bg.tobytes())
p.stdin.close(); p.wait()
print(S["id"], "T =", round(T, 1), "s ->", f"{OUT}/{S['id']}.mp4")
