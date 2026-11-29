"""Whisper check of Chatterbox takes: python check_takes.py <workdir> [indices]"""
import sys, json, os, soundfile as sf
from faster_whisper import WhisperModel
W = sys.argv[1]; lines = json.load(open(f"{W}/lines.json"))
idx = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else range(len(lines))
m = WhisperModel("small.en", device="cpu", compute_type="int8")
for i in idx:
    p = sys.argv[3].replace("{i}", f"{i:02d}") if len(sys.argv) > 3 else f"{W}/cb/line_{i:02d}.wav"
    if not os.path.exists(p): continue
    import numpy as np; y, sr = sf.read(p, dtype="float32"); y = y if y.ndim == 1 else y.mean(1); a = np.interp(np.arange(int(len(y) * 16000 / sr)) * sr / 16000, np.arange(len(y)), y).astype(np.float32); segs, _ = m.transcribe(a, beam_size=5)
    print(i, f"{len(y)/sr:.2f}s", "|", lines[i][1], "| heard:", " ".join(s.text.strip() for s in segs), flush=True)
