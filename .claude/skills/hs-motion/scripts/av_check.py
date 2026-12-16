#!/usr/bin/env python3
"""Local audio/visual sync check for a finished Short (free, offline).

Watches the final mp4 the way a viewer does: hears it (faster-whisper, word times)
and reads it (Apple Vision OCR on 10 fps frames), then compares the two timelines.

Flags:
  1. caption drift   - a caption word shown > TOL s before/after it is spoken
  2. text early/late - an overlay word (not caption) shown long before it is spoken
  3. number mismatch - a number on screen that is not spoken nearby
  4. missing words   - --must words never spoken

Usage (Kokoro venv has faster_whisper):
  ~/.cache/kokoro/venv/bin/python av_check.py video.mp4 [--must "Harlow,monkey"] [--out report.json]
"""
import argparse, json, os, re, subprocess, sys, tempfile, difflib, shutil, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
OCR_SRC = os.path.join(HERE, "ocr_frames.swift")
OCR_BIN = os.path.expanduser("~/.cache/av_check/ocr_frames")
FPS = 10
TOL = 0.30          # caption drift tolerance (s)
EARLY = 1.0         # overlay text may lead its spoken word by this much
CAP_Y, CAP_H = 0.54, 0.22  # caption band (cizgi captions sit at 65% height)
BIG_TEXT = 0.022  # numbers count only in text >= 2.2% of frame height
NUM_WIN = 5.0       # a shown number must be spoken within +-NUM_WIN s
STOP = set("the a an and or of to in on at is it its it's for with was were be by as that this then so but not no".split())

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}


def ff():
    return shutil.which("ffmpeg") or sys.exit("ffmpeg missing")


def norm(w):
    return re.sub(r"[^a-z0-9$%]+", "", w.lower().replace("’", "'"))


def words_to_numbers(tokens):
    """Turn spoken number words into digit strings: 'nineteen fifty-eight' -> '1958'."""
    merged = []
    for t in tokens:  # whisper may split 'fifty-eight' into 'fifty' + '-eight'
        if merged and t["w"].startswith("-"):
            merged[-1] = dict(merged[-1], w=merged[-1]["w"] + t["w"], e=t["e"])
        else:
            merged.append(dict(t))
    tokens = merged
    out = []
    i = 0
    def small(t):
        if t in ONES: return ONES.index(t)
        if t in TENS: return TENS[t]
        if "-" in t:
            a, b = t.split("-", 1)
            if a in TENS and b in ONES: return TENS[a] + ONES.index(b)
        return None
    while i < len(tokens):
        t = tokens[i]["w"].lower().strip(".,!?;:\"'")
        v = small(t)
        if v is None and t == "a" and i + 1 < len(tokens) and tokens[i + 1]["w"].lower().strip(".,!?") in ("hundred", "thousand", "million"):
            v = 1  # 'a thousand' -> 1000
        if v is None:
            out.append(tokens[i]); i += 1; continue
        j, vals = i, []
        while j < len(tokens):
            tj = tokens[j]["w"].lower().strip(".,!?;:\"'")
            sv = small(tj) if j > i else v
            if sv is not None:
                vals.append(sv); j += 1
                if tokens[j - 1]["w"][-1:] in ".?!,;:": break
                continue
            if tj in ("hundred", "thousand", "million", "billion") and vals:
                vals.append(tj); j += 1; continue
            break
        # compose: year style 'nineteen fifty-eight' or 'four hundred fifty'
        num = None
        if len(vals) == 2 and all(isinstance(x, int) for x in vals) and 10 <= vals[0] <= 99 and 0 <= vals[1] <= 99:
            num = vals[0] * 100 + vals[1]
        else:
            total, cur = 0, 0
            for x in vals:
                if x == "hundred": cur = max(cur, 1) * 100
                elif x in ("thousand", "million", "billion"):
                    total += max(cur, 1) * {"thousand": 10**3, "million": 10**6, "billion": 10**9}[x]; cur = 0
                else: cur += x
            num = total + cur
        out.append({"w": str(num), "s": tokens[i]["s"], "e": tokens[j - 1]["e"], "num": True})
        i = j
    return out


def transcribe(mp4, prompt):
    from faster_whisper import WhisperModel
    wav = os.path.join(tempfile.mkdtemp(), "a.wav")
    subprocess.run([ff(), "-v", "error", "-y", "-i", mp4, "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", wav], check=True)
    import wave, numpy as np
    with wave.open(wav) as wf:
        audio = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768.0
    model = WhisperModel("small.en", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(audio, word_timestamps=True, initial_prompt=prompt[:800] if prompt else None,
                               vad_filter=False, beam_size=5)
    words = []
    for s in segs:
        for w in s.words or []:
            words.append({"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)})
    return words, voice_onsets(audio)


def voice_onsets(audio, sr=16000):
    """Phrase onsets from speech-band energy (>=150 ms quiet, then voice). Whisper is often
    0.3-0.6 s off on the first word after a pause; these onsets are the ground truth there."""
    import numpy as np
    from numpy.fft import rfft, irfft
    # crude speech band-pass (250-3500 Hz) via FFT mask, then 10 ms RMS envelope
    X = rfft(audio); f = np.fft.rfftfreq(len(audio), 1 / sr); X[(f < 250) | (f > 3500)] = 0
    v = irfft(X, len(audio)); hop = sr // 100
    env = np.sqrt(np.convolve(v ** 2, np.ones(hop * 3) / (hop * 3), "same")[::hop])
    env = env / (np.percentile(env, 95) + 1e-9)
    loud = env > 0.08
    QUIET = 15  # >=150 ms of quiet, then voice = a phrase onset
    return [k / 100 for k in range(QUIET, len(loud)) if loud[k] and not loud[k - QUIET:k].any()]


def ocr(mp4):
    if not os.path.exists(OCR_BIN):
        os.makedirs(os.path.dirname(OCR_BIN), exist_ok=True)
        subprocess.run(["swiftc", "-O", OCR_SRC, "-o", OCR_BIN], check=True)
    d = tempfile.mkdtemp()
    subprocess.run([ff(), "-v", "error", "-i", mp4, "-vf", f"fps={FPS},scale=540:960", os.path.join(d, "f%05d.jpg")], check=True)
    r = subprocess.run([OCR_BIN, d], capture_output=True, text=True, check=True)
    frames = {}
    for line in r.stdout.splitlines():
        o = json.loads(line)
        frames[int(o["f"][1:6]) - 1] = o["t"]
    # caption band again, binarized: only near-white pixels become black ink, so
    # white captions read the same on pale faces, sky or walls
    d2 = tempfile.mkdtemp()
    th = "if(gt(val,222),255,0)"
    subprocess.run([ff(), "-v", "error", "-i", mp4, "-vf",
        f"fps={FPS},crop=iw:ih*{CAP_H}:0:ih*{CAP_Y},scale=720:-2,lutrgb=r='{th}':g='{th}':b='{th}',"
        "format=gray,lut=y='if(gt(val,250),0,255)'", os.path.join(d2, "f%05d.jpg")], check=True)
    r2 = subprocess.run([OCR_BIN, d2], capture_output=True, text=True, check=True)
    capband = {}
    for line in r2.stdout.splitlines():
        o = json.loads(line)
        capband[int(o["f"][1:6]) - 1] = [b for b in o["t"] if 0.2 <= b[1] + b[3] / 2 <= 0.8 and b[5] >= 0.5]
    shutil.rmtree(d, ignore_errors=True); shutil.rmtree(d2, ignore_errors=True)
    return frames, capband  # idx -> [[text,x,y,w,h,conf]]


def is_caption(b):
    _, x, y, w, h, c = b
    cx, cy = x + w / 2, y + h / 2
    return 0.56 <= cy <= 0.74 and 0.25 <= cx <= 0.75 and h >= 0.025


def runs(seq):
    """[(t, key)] sorted -> [(key, t_on, t_off)] merging consecutive equal keys."""
    out = []
    for t, k in seq:
        if out and out[-1][0] == k and t - out[-1][2] <= 1.5 / FPS:
            out[-1][2] = t
        else:
            out.append([k, t, t])
    return [(k, a, b + 1 / FPS) for k, a, b in out]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--script", help="script.txt (biases Whisper spelling)")
    ap.add_argument("--must", default="", help="comma-separated words that must be spoken")
    ap.add_argument("--out", help="report json path")
    a = ap.parse_args()
    prompt = open(a.script).read() if a.script and os.path.exists(a.script) else ""

    spoken_raw, onsets = transcribe(a.video, prompt)
    spoken = words_to_numbers(spoken_raw)
    frames, capband = ocr(a.video)
    n = max(frames) + 1 if frames else 0

    # persistent texts (logo badge etc.) appear in > 40% of frames -> ignore
    cnt = {}
    for bs in frames.values():
        for t in {norm(b[0]) for b in bs}: cnt[t] = cnt.get(t, 0) + 1
    persistent = {t for t, c in cnt.items() if n and c > 0.4 * n}

    cap_seq, ovl_seq = [], []
    for k in sorted(frames):
        t = k / FPS
        caps = capband.get(k) or [b for b in frames[k] if is_caption(b) and b[5] >= 0.5]
        key = " ".join(norm(b[0]) for b in sorted(caps, key=lambda b: b[1]))
        if key:
            cap_seq.append((t, key))
        nums_here = sum(bool(re.fullmatch(r"[$]?\d[\d.,]*%?", tok)) for b in frames[k] for tok in b[0].split())
        for b in frames[k]:
            if is_caption(b) or norm(b[0]) in persistent or b[5] < 0.5: continue
            if nums_here >= 3: b = b[:4] + [0.0] + b[5:]  # a dial/scale of numbers: not a stat
            for tok in re.findall(r"[$]?[\w'.,%-]+", b[0]):
                nt = norm(tok)
                if nt: ovl_seq.append((t, nt, b[4]))
    caps = [c for c in runs(cap_seq) if c[0]]

    # 1) caption drift: align caption words to spoken words
    sp_al = []
    for w in spoken_raw:  # 'fifty' + '-eight' -> 'fifty-eight' so it matches the caption
        if sp_al and w["w"].startswith("-"): sp_al[-1] = dict(sp_al[-1], w=sp_al[-1]["w"] + w["w"])
        else: sp_al.append(w)
    sp_tok = [norm(w["w"]) for w in sp_al]
    cap_tok = [c[0] for c in caps]
    sm = difflib.SequenceMatcher(a=cap_tok, b=sp_tok, autojunk=False)
    drift = []
    for blk in sm.get_matching_blocks():
        for i in range(blk.size):
            j = blk.b + i
            c, w = caps[blk.a + i], sp_al[j]
            sp = w["s"]
            phrase_start = j == 0 or sp_al[j - 1]["w"][-1:] in ".?!,;:" or w["s"] - sp_al[j - 1]["e"] >= 0.1
            if phrase_start:  # trust the audio onset nearest to whisper's guess, if one is close
                near = [o for o in onsets if abs(o - w["s"]) <= 0.7 and (j == 0 or o > sp_al[j - 1]["s"])]
                if near: sp = min(near, key=lambda o: abs(o - c[1]))
            drift.append({"word": c[0], "shown": round(c[1], 2), "spoken": round(sp, 2), "d": round(c[1] - sp, 2)})
    bad_drift = [d for d in drift if abs(d["d"]) > TOL]
    matched = len(drift)

    # 2) overlay text early: first appearance of each overlay word vs nearest later spoken
    first = {}
    for t, k, _ in ovl_seq:
        if k not in first: first[k] = t
    sp_by = {}
    for w in spoken: sp_by.setdefault(norm(w["w"]), []).append(w["s"])
    early = []
    for k, t in first.items():
        if len(k) < 4 or k in STOP or k.isdigit(): continue
        later = [s for s in sp_by.get(k, []) if t - 2.0 <= s <= t + 8.0]
        if later and later[0] - t > EARLY:
            early.append({"text": k, "shown": round(t, 2), "spoken": later[0], "lead": round(later[0] - t, 2)})

    # 3) numbers on screen not spoken nearby
    sp_nums = [(re.sub(r"[^0-9]", "", w["w"]), w["s"]) for w in spoken if re.sub(r"[^0-9]", "", w["w"])]
    num_first = {}
    for t, k, h in ovl_seq:
        if h < BIG_TEXT: continue
        d = re.sub(r"[^0-9]", "", k)
        if d and len(d) >= 0.6 * len(k) and not re.search(r"[a-z]", k) and d not in num_first: num_first[d] = t
    num_bad = []
    for d, t in num_first.items():
        near = [s for v, s in sp_nums if v == d and abs(s - t) <= NUM_WIN]
        if not near:
            num_bad.append({"number": d, "shown": round(t, 2),
                            "spoken_nearby": sorted({v for v, s in sp_nums if abs(s - t) <= NUM_WIN})})

    # 4) must-say words
    text_all = " ".join(norm(w["w"]) for w in spoken_raw)
    sp_set = {norm(w["w"]) for w in spoken_raw}
    def said(m):
        m = norm(m)
        return m in text_all or any(difflib.SequenceMatcher(a=m, b=x).ratio() >= 0.8 for x in sp_set)
    missing = [m for m in (x.strip() for x in a.must.split(",")) if m and not said(m)]

    rep = {"video": a.video, "spoken_words": len(spoken_raw), "caption_words": len(caps),
           "caption_matched": matched,
           "caption_drift_median": statistics.median([d["d"] for d in drift]) if drift else None,
           "caption_drift_bad": bad_drift, "text_early": early, "numbers_unspoken": num_bad,
           "must_missing": missing,
           "transcript": " ".join(w["w"] for w in spoken_raw)}
    out = a.out or os.path.splitext(a.video)[0] + "_av.json"
    json.dump(rep, open(out, "w"), indent=1, ensure_ascii=False)

    print(f"AV check: {os.path.basename(a.video)}")
    print(f"  captions: {matched}/{len(caps)} matched to speech, median offset "
          f"{rep['caption_drift_median']:+.2f} s" if drift else "  captions: none matched (no caption band found?)")
    print(f"  caption drift > {TOL:.2f} s: {len(bad_drift)}" + "".join(
        f"\n    {'CLEAR' if abs(d['d']) >= 0.5 else 'mild '} '{d['word']}' shown {d['shown']:.2f} spoken {d['spoken']:.2f} ({d['d']:+.2f})" for d in bad_drift[:15]))
    print(f"  overlay text > {EARLY:.1f} s before narration: {len(early)}" + "".join(
        f"\n    '{e['text']}' shown {e['shown']:.2f} spoken {e['spoken']:.2f}" for e in early[:10]))
    print(f"  numbers on screen not spoken within {NUM_WIN:.0f} s: {len(num_bad)}" + "".join(
        f"\n    {x['number']} at {x['shown']:.2f} (heard nearby: {', '.join(x['spoken_nearby']) or '-'})" for x in num_bad[:10]))
    if a.must: print(f"  must-say missing: {', '.join(missing) or 'none'}")
    issues = len(bad_drift) + len(early) + len(num_bad) + len(missing)
    print(f"  => {'OK' if not issues else str(issues) + ' item(s) to check'}  (report: {out})")


if __name__ == "__main__":
    main()
