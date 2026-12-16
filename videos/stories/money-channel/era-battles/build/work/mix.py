import numpy as np, soundfile as sf
sr = 48000; T = 55.0; N = int(T * sr); rng = np.random.default_rng(7)
v, vsr = sf.read("voice.wav", dtype="float32")
v = np.interp(np.linspace(0, len(v) - 1, int(len(v) * sr / vsr)), np.arange(len(v)), v).astype(np.float32)
voice = np.zeros(N, np.float32); voice[:min(N, len(v))] = v[:N]
fx = np.zeros(N, np.float32); bed = np.zeros(N, np.float32)
def add(buf, t, s, g=1.0):
    i = int(t * sr); j = min(N, i + len(s)); 
    if i < N: buf[i:j] += g * s[:j - i]
def env(n, a=0.002, d=0.2):
    t = np.arange(n) / sr; return np.minimum(1, t / a) * np.exp(-t / d)
def lp(x, k):  # one-pole lowpass, k in (0,1)
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)): acc += k * (x[i] - acc); y[i] = acc
    return y
def drum(f0=55, d=0.45, n=0.25):
    m = int(sr * d * 4); t = np.arange(m) / sr
    body = np.sin(2 * np.pi * (f0 * t + 40 * (1 - np.exp(-t / 0.03)) * 0.03)) * np.exp(-t / d)
    hit = lp(rng.standard_normal(m).astype(np.float32), 0.15) * np.exp(-t / 0.03) * n
    return (body + hit).astype(np.float32)
def thunk(f0=180, d=0.06, bright=0.35):  # arrow into wood/ground
    m = int(sr * 0.25); t = np.arange(m) / sr
    s = np.sin(2 * np.pi * f0 * t) * np.exp(-t / d) + lp(rng.standard_normal(m).astype(np.float32), bright) * np.exp(-t / 0.012)
    return (0.6 * s).astype(np.float32)
def slap():  # leather
    m = int(sr * 0.2); t = np.arange(m) / sr; return (lp(rng.standard_normal(m).astype(np.float32), 0.5) * np.exp(-t / 0.018)).astype(np.float32)
def bell(f=880, d=1.4):
    m = int(sr * d * 3); t = np.arange(m) / sr
    s = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / (d / r)) for a, r in [(1, 1), (0.5, 2.76), (0.3, 5.4), (0.2, 8.9)])
    return (0.25 * s * np.minimum(1, t / 0.002)).astype(np.float32)
def hoof():
    m = int(sr * 0.12); t = np.arange(m) / sr
    return ((np.sin(2 * np.pi * 120 * t) * 0.8 + lp(rng.standard_normal(m).astype(np.float32), 0.25)) * np.exp(-t / 0.025)).astype(np.float32)
def gallop(t0, t1, g):
    t = t0
    while t < t1:
        for o in (0, 0.09, 0.18, 0.27): add(fx, t + o, hoof(), g * (0.8 + 0.4 * rng.random()))
        t += 0.42
# --- events ---
add(fx, 0.15, drum(48, 0.6, 0.3), 0.9)
add(fx, 5.55, drum(52, 0.5, 0.35), 1.0); add(fx, 5.55, slap(), 0.5)
add(fx, 12.6, slap(), 0.25)                       # throw
add(fx, 13.5, thunk(110, 0.08, 0.2), 0.9)         # spear into ground
for i in range(6): add(fx, 22.9 + i * 0.16 + 0.35, thunk(150 + 20 * i, 0.04), 0.55)
add(fx, 24.3, drum(70, 0.12, 0.6), 0.7)           # tip over
for i in range(14): add(fx, 30.4 + i * 5.0 / 14 + 0.25, thunk(230 + 15 * (i % 4), 0.05, 0.45), 0.6)  # arrows into shield
add(fx, 36.0, thunk(140, 0.06), 0.7); add(fx, 36.3, drum(70, 0.12, 0.6), 0.7)
for tb in (25.2, 37.0, 49.4): add(fx, tb, slap(), 0.9); add(fx, tb + 0.02, bell(), 0.6)
for ts in (24.9, 36.6, 49.1): add(fx, ts, drum(45, 0.35, 0.3), 0.9)
gallop(37.4, 39.3, 0.9); gallop(46.1, 50.2, 0.35)
add(fx, 47.0, thunk(260, 0.05, 0.45), 0.4)
# --- bed: slow war-drum ostinato + low drone (A minor), off during voice peaks via ducking ---
bpm = 84; beat = 60 / bpm; t = 0.0; i = 0
while t < T - 1:
    pat = [1, 0, 0.5, 0, 0.8, 0, 0.5, 0.4]
    a = pat[i % 8]
    if a: add(bed, t, drum(62 if i % 8 == 0 else 80, 0.25, 0.15), 0.35 * a)
    t += beat / 2; i += 1
tt = np.arange(N) / sr
drone = (0.05 * np.sin(2 * np.pi * 55 * tt) + 0.03 * np.sin(2 * np.pi * 82.4 * tt) + 0.02 * np.sin(2 * np.pi * 110 * tt + np.sin(tt * 0.3))).astype(np.float32)
bed += drone * np.minimum(1, tt / 2.0)
# map section: thinner; payoff end: swell
venv = np.abs(voice); k = int(sr * 0.15); venv = np.convolve(venv, np.ones(k) / k, mode="same"); duck = 1 - 0.55 * np.clip(venv / 0.05, 0, 1)
fade = np.clip((T - tt) / 0.6, 0, 1)
mix = (voice * 1.0 + fx * 0.6 + bed * duck * 0.8) * fade
mix /= max(1e-6, np.abs(mix).max()) / 0.89
sf.write("mix.wav", np.stack([mix, mix], 1), sr)
print("ok", len(mix) / sr)
