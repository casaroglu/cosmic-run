"""Energetic synthesized beat bed for the VS format (no samples, no downloads): kick / snare / hats + bass + plucks,
108 bpm, Am-F-C-G; a build every 8 bars. Level is set later in the mix (engine MUSIC_DB). run after the voice."""
import json, os, wave, numpy as np
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 24000; BPM = 108; beat = 60 / BPM
dur = json.load(open(f"{P}/work/segments.json"))[-1]["e"] + 2.5
n = int(dur * SR); y = np.zeros(n); rng = np.random.default_rng(7)
def add(sig, t, g=1.0):
    s = int(t * SR); e = min(n, s + len(sig))
    if s < n: y[s:e] += g * sig[:e - s]
def kick():
    t = np.arange(int(0.35 * SR)) / SR; f = 50 + 90 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
def snare():
    t = np.arange(int(0.22 * SR)) / SR; nz = rng.normal(0, 1, len(t))
    nz = np.convolve(nz, [1, -0.9], 'same'); return (0.7 * nz + 0.5 * np.sin(2 * np.pi * 190 * t)) * np.exp(-t * 18)
def hat():
    t = np.arange(int(0.05 * SR)) / SR; nz = rng.normal(0, 1, len(t)); nz = np.diff(np.concatenate([[0], nz]))
    return nz * np.exp(-t * 90)
NOTE = {'A': 57, 'F': 53, 'C': 48, 'G': 55}; CH = {'A': [0, 3, 7], 'F': [0, 4, 7], 'C': [0, 4, 7], 'G': [0, 4, 7]}
def tone(midi, L, kind='bass'):
    t = np.arange(int(L * SR)) / SR; fr = 440 * 2 ** ((midi - 69) / 12)
    if kind == 'bass': return (np.sin(2 * np.pi * fr * t) + 0.3 * np.sign(np.sin(2 * np.pi * fr * t)) * 0.4) * np.minimum(1, t / 0.01) * np.exp(-t * 3)
    return (np.sin(2 * np.pi * fr * t) + 0.25 * np.sin(4 * np.pi * fr * t)) * np.exp(-t * 6) * np.minimum(1, t / 0.004)
prog = ['A', 'F', 'C', 'G']; bar = 4 * beat; nb = int(dur / bar) + 1
for b in range(nb):
    t0 = b * bar; root = NOTE[prog[b % 4]]
    for k in range(4):
        add(kick(), t0 + k * beat, 0.9 if k in (0, 2) else 0.55)
        if k in (1, 3): add(snare(), t0 + k * beat, 0.45)
    for k in range(8): add(hat(), t0 + k * beat / 2, 0.18 if k % 2 else 0.1)
    for k, st in enumerate((0, 0.75, 1.5, 2, 2.75, 3.5)): add(tone(root - 24 + (12 if k == 3 else 0), beat * 0.7), t0 + st * beat, 0.35)
    if b % 8 != 7:
        for k in range(8):
            if rng.random() < 0.6: add(tone(root + 12 + CH[prog[b % 4]][k % 3], beat * 0.5, 'pluck'), t0 + k * beat / 2, 0.12)
    else:      # 1-bar build: snare roll, no plucks
        for k in range(16): add(snare(), t0 + k * beat / 4, 0.12 + 0.02 * k)
y[:int(1.0 * SR)] *= np.linspace(0, 1, int(1.0 * SR)); y[-int(2.0 * SR):] *= np.linspace(1, 0, int(2.0 * SR))
y = y / np.abs(y).max() * 0.9
with wave.open(f"{P}/work/music.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes())
print("beat", round(dur, 1))
