import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/Users/canberkasaroglu/.cache/kokoro/kokoro-v1.0.onnx", "/Users/canberkasaroglu/.cache/kokoro/voices-v1.0.bin")
lines = json.load(open("lines.json")); out = []; t = 0.5; tl = []; sr = 24000
out.append(np.zeros(int(0.5 * sr), np.float32))
for i, (bid, txt) in enumerate(lines):
    a, sr = k.create(txt, voice="bm_fable", speed=0.94, lang="en-gb")
    tl.append({"id": bid, "start": round(t, 2), "dur": round(len(a) / sr, 2), "text": txt})
    gap = 1.0 if i < len(lines) - 1 else 0.6
    out += [a.astype(np.float32), np.zeros(int(gap * sr), np.float32)]; t += len(a) / sr + gap
v = np.concatenate(out); sf.write("voice.wav", v, sr)
json.dump(tl, open("timeline.json", "w"), indent=1); print(json.dumps(tl, indent=0)); print("total", round(len(v) / sr, 2))
