#!/usr/bin/env python3
"""Caption word times for a cizgi project: work/words.json + work/phrases.json.

Replaces work/tts_to_words.py (2026-12-16). Kokoro's own word times drift on spelled
numbers ('nineteen fifty-eight' collapsed into 0.2 s) and on the first word after a
pause; shifting or syllable-stretching whole sentences made captions 0.4-0.6 s late.

Now, from the clean voice track:
  1. Whisper (small.en, local) hears work/voice.wav with word timestamps.
  2. Script words (words_tts.json) are aligned to Whisper's words; matches take Whisper's times.
  3. Phrase-start words snap to the real voice onset (>=150 ms quiet, then voice),
     because Whisper is often 0.3-0.6 s off exactly there.
  4. Unmatched words are spread inside their gap in proportion to Kokoro's durations.

Run from the project dir with the Kokoro venv (has faster_whisper):
  ~/.cache/kokoro/venv/bin/python ~/cosmic-run/.claude/skills/hs-motion/scripts/caption_times.py
"""
import sys, os, re, json, wave, difflib
import numpy as np

sys.path.insert(0, "tools")
from timing import phrases_of  # noqa: E402

PUNCT = ".?!,;:"


def norm(w):
    return re.sub(r"[^a-z0-9]+", "", w.lower())


def load_voice(path="work/voice.wav"):
    w = wave.open(path); sr = w.getframerate(); ch = w.getnchannels()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
    if ch > 1: a = a.reshape(-1, ch).mean(1)
    if sr != 16000:  # whisper wants 16 kHz
        n = int(len(a) * 16000 / sr); a = np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)
    return a


def onsets(a, sr=16000):
    hop = sr // 100
    env = np.sqrt(np.convolve(a ** 2, np.ones(hop * 3) / (hop * 3), "same")[::hop])
    loud = env > env.max() * 0.06  # TTS noise floor sits at 2-4 % of peak
    voiced = env > env.max() * 0.10
    # quiet >=150 ms, then voice that becomes clearly voiced within 100 ms (not a breath/click)
    ons = [k / 100 for k in range(15, len(loud) - 10)
           if loud[k] and not loud[k - 15:k].any() and voiced[k:k + 10].sum() >= 3]
    return ons, loud


def whisper_words(a, prompt):
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    # no text conditioning: on clean TTS audio it can loop ('ou ou ou') and drop whole minutes
    segs, _ = m.transcribe(a, word_timestamps=True, initial_prompt=prompt[:800] if prompt else None,
                           condition_on_previous_text=False, beam_size=5, vad_filter=False)
    out = []
    for s in segs:
        for w in s.words or []:
            t = w.word.strip()
            if out and t.startswith("-"):  # 'fifty' + '-eight'
                out[-1].update(w=out[-1]["w"] + t, e=w.end)
            else:
                out.append({"w": t, "s": float(w.start), "e": float(w.end)})
    return out


def main():
    tts = json.load(open("work/words_tts.json"))
    words = [{"w": x["w"], "s": x["s"], "e": x["e"]} for x in tts]
    a = load_voice()
    ons, _ = onsets(a)

    def align(wh):
        return difflib.SequenceMatcher(a=[norm(x["w"]) for x in words], b=[norm(x["w"]) for x in wh], autojunk=False)
    wh = whisper_words(a, " ".join(x["w"] for x in words)); sm = align(wh)
    if sum(b.size for b in sm.get_matching_blocks()) < 0.8 * len(words):
        print("Whisper with prompt matched poorly; retrying without prompt")
        wh = whisper_words(a, ""); sm = align(wh)
    if sum(b.size for b in sm.get_matching_blocks()) < 0.6 * len(words):
        sys.exit("Whisper could not follow the voice track; keep the old words.json")

    # 2) align script words to whisper words
    got = [None] * len(words)
    span = {}  # script run start -> (s, e) of the whisper tokens heard in its place ('1958', '$4.50')
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for d in range(i2 - i1): got[i1 + d] = [wh[j1 + d]["s"], wh[j1 + d]["e"]]
        elif op == "replace":
            span[i1] = (wh[j1]["s"], wh[j2 - 1]["e"])
    print(f"matched {sum(g is not None for g in got)}/{len(words)} script words to Whisper")

    # 4) fill unmatched runs inside their gap, proportional to Kokoro durations
    i = 0
    while i < len(words):
        if got[i] is not None: i += 1; continue
        j = i
        while j < len(words) and got[j] is None: j += 1
        lo = got[i - 1][1] if i > 0 else max(0.0, words[i]["s"])
        if i in span and j - i <= 6:  # whisper heard these words as something else: use its time span
            lo, hi0 = span[i]
        elif j < len(words):  # a run that starts after a pause starts at the voice onset, not in the silence
            o = [x for x in ons if lo < x < got[j][0] - 0.1]
            if o and (i == 0 or words[i - 1]["w"][-1:] in ".?!"): lo = o[0]
        hi = got[j][0] if j < len(words) else words[j - 1]["e"]
        if i in span and j - i <= 6: hi = min(hi, max(hi0, lo + 0.1 * (j - i)))
        # split the run at sentence ends: each sentence ends where the voice stops,
        # the next one starts at the following onset (e.g. 'four hundred fifty. Ow!')
        cuts = [k + 1 for k in range(i, j - 1) if words[k]["w"][-1:] in ".?!"] + [j]
        a0, cur = i, lo
        for c in cuts:
            sub_hi, nxt_start = hi, None
            if c < j:  # where does the next sentence start? onset nearest to Kokoro's prediction
                pred = lo + (tts[c]["s"] - tts[i]["s"])
                cand = [o for o in ons if cur + 0.1 < o < hi and abs(o - pred) <= 0.6]
                if cand:
                    nxt_start = min(cand, key=lambda o: abs(o - pred))
                    # this sentence lasts as long as Kokoro said, but never into the next one
                    sub_hi = min(nxt_start - 0.05, cur + (tts[c - 1]["e"] - tts[a0]["s"]))
                else:
                    sub_hi = cur + (tts[c]["s"] - tts[a0]["s"]); nxt_start = sub_hi
            kd = [max(0.05, words[k]["e"] - words[k]["s"]) for k in range(a0, c)]
            if sub_hi - cur < 0.05 * (c - a0): sub_hi = cur + sum(kd)
            T, acc = sum(kd), 0.0
            for n, k in enumerate(range(a0, c)):
                s0 = cur + (sub_hi - cur) * acc / T; acc += kd[n]
                got[k] = [s0, cur + (sub_hi - cur) * acc / T]
            if c < j: cur = nxt_start
            a0 = c
        print("filled:", " ".join(words[k]["w"] for k in range(i, j)), f"{lo:.2f}-{hi:.2f}")
        i = j

    # 3) phrase starts -> nearest real onset between the neighbours
    used = set()
    for k in range(len(words)):
        start = k == 0 or words[k - 1]["w"][-1:] in PUNCT or got[k][0] - got[k - 1][1] >= 0.1
        if not start: continue
        lo = got[k - 1][0] + 0.1 if k else 0.0
        hi = got[k + 1][0] - 0.05 if k + 1 < len(words) else got[k][1]
        cand = [o for o in ons if lo < o < hi and abs(o - got[k][0]) <= 0.7 and o not in used]
        if cand:
            kok = tts[k]["s"]  # Kokoro's start is a second opinion (good at pauses, bad on numbers)
            o = min(cand, key=lambda o: min(abs(o - got[k][0]), abs(o - kok))); used.add(o)
            if abs(o - got[k][0]) > 0.05: print(f"onset {words[k]['w']:14s} {got[k][0]:.2f} -> {o:.2f}")
            got[k][0] = o
            if k and got[k - 1][1] > o - 0.02: got[k - 1][1] = max(got[k - 1][0] + 0.05, o - 0.02)

    # monotonic, no overlaps, minimum 50 ms
    for k in range(len(words)):
        s, e = got[k]
        if k: s = max(s, words[k - 1]["s"] + 0.05)
        e = max(e, s + 0.05)
        if k + 1 < len(words): e = min(e, max(got[k + 1][0], s + 0.05))
        words[k]["s"], words[k]["e"] = round(s, 3), round(e, 3)

    big = [(x["w"], t["s"], x["s"]) for x, t in zip(words, tts) if abs(x["s"] - t["s"]) > 0.3]
    for w, k, n in big: print(f"moved >0.3 s vs Kokoro: {w:14s} {k:.2f} -> {n:.2f}")
    json.dump(words, open("work/words.json", "w"), indent=0)
    json.dump(phrases_of(words), open("work/phrases.json", "w"), indent=1)
    print(f"wrote work/words.json ({len(words)} words) + work/phrases.json")


if __name__ == "__main__":
    main()
