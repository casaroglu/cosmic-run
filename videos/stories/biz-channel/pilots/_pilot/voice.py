# ~/.cache/kokoro/venv/bin/python pilots/_pilot/voice.py <pilotDir>: vo.json [{id,text,say?}] -> audio/<id>.wav + audio/vo.json (durations)
import json, os, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
D = os.path.abspath(sys.argv[1]); N = json.load(open(os.path.join(D, 'vo.json'))); M = os.path.expanduser('~/.cache/kokoro')
k = Kokoro(os.path.join(M, 'kokoro-v1.0.onnx'), os.path.join(M, 'voices-v1.0.bin')); os.makedirs(os.path.join(D, 'audio'), exist_ok=True); out = {}
for L in N['lines']:
    s, sr = k.create(L.get('say', L['text']), voice=N['voice'], speed=N.get('speed', .95), lang='en-gb' if N['voice'].startswith('b') else 'en-us')
    nz = np.where(np.abs(s) > .01)[0]; s = s[max(0, nz[0] - 240): nz[-1] + 1200].astype(np.float32)
    sf.write(os.path.join(D, f"audio/{L['id']}.wav"), s, sr); out[L['id']] = round(len(s) / sr, 3); print(L['id'], out[L['id']])
json.dump(out, open(os.path.join(D, 'audio/vo.json'), 'w'))
