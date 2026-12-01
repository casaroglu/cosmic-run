# python3 pilots/_pilot/mix.py <pilotDir> <outMp4>: soft bed (per style) + events + VO -> audio/mix.wav, mux with render/video_silent.mp4
# Rules: no whoosh/swish/zip/riser; no sound on text; 'card' = one soft tick (notification cards only); 'note' = soft discrete bell; 'tap' = soft knock.
import json, os, sys, subprocess, numpy as np, soundfile as sf
D = os.path.abspath(sys.argv[1]); OUT = os.path.abspath(sys.argv[2]); SR = 48000
info = json.load(open(os.path.join(D, 'audio/events.json'))); DUR = info['DUR']; N = int(DUR * SR); t = np.arange(N) / SR
bedkind = json.load(open(os.path.join(D, 'meta.json'))).get('bed', 'pad')
def env(n, a, r): x = np.arange(n) / SR; return np.minimum(1, x / a) * np.exp(-x / r)
def place(buf, x, at, db): i = int(at * SR); j = min(len(buf), i + len(x)); buf[i:j] += x[:j - i] * 10 ** (db / 20)
bed = np.zeros(N)
if bedkind == 'pluck':   # light plucked pattern, 92 bpm, in C (stick figure)
    beat = 60 / 92; prog = [[261.6, 329.6, 392.0], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6], [196.0, 246.9, 293.7]]; k = 0; at = 0.
    while at < DUR:
        ch = prog[(k // 8) % 4]; f = ch[[0, 2, 1, 2][k % 4]]; n = int(.6 * SR); x = np.sin(2 * np.pi * f * np.arange(n) / SR) * env(n, .004, .2)
        place(bed, x, at, -27 if k % 2 else -24)
        if k % 8 == 0: m = int(beat * 4 * SR); place(bed, np.sin(2 * np.pi * ch[0] / 2 * np.arange(m) / SR) * env(m, .08, 1.4), at, -27)
        k += 1; at += beat / 2
else:   # steady soft pad (ink styles): low chord, slow breathing, no noise
    for f, db in [(110, -25), (164.8, -29), (220, -31), (277.2, -35)]: bed += np.sin(2 * np.pi * f * t + .4 * np.sin(t * .5 + f)) * 10 ** (db / 20) * (.75 + .25 * np.sin(t * .35 + f / 50))
    bed *= np.minimum(1, t / .05)
fx = np.zeros(N)
def card(): n = int(.07 * SR); return np.sin(2 * np.pi * 1320 * np.arange(n) / SR) * env(n, .0015, .012) + .4 * np.sin(2 * np.pi * 2640 * np.arange(n) / SR) * env(n, .001, .006)
def note(f=523.25): n = int(1.4 * SR); x = np.arange(n) / SR; return (np.sin(2 * np.pi * f * x) + .25 * np.sin(4 * np.pi * f * x) * np.exp(-x / .2)) * env(n, .006, .55)
def tap(): n = int(.12 * SR); return np.sin(2 * np.pi * np.cumsum(np.geomspace(220, 120, n)) / SR) * env(n, .002, .03)
for e in info.get('EV', []):
    at, kind = e[0], e[1]; arg = e[2] if len(e) > 2 else None
    if kind == 'card': place(fx, card(), at, -20)
    elif kind == 'note': place(fx, note(arg or 523.25), at, -22)
    elif kind == 'tap': place(fx, tap(), at, -16)
    else: raise SystemExit('unknown event ' + kind)
vo = np.zeros(N)
for v in info.get('VO', []):
    s, sr = sf.read(os.path.join(D, f"audio/{v['id']}.wav")); s = np.interp(np.arange(int(len(s) * SR / sr)) * sr / SR, np.arange(len(s)), s); place(vo, s, v['at'], 0)
duck = np.convolve((np.abs(vo) > .02).astype(float), np.ones(int(.25 * SR)) / int(.25 * SR), 'same'); bed *= 1 - .5 * np.clip(duck * 3, 0, 1)
mix = vo + bed + fx
# loop: the last 0.4 s cross-fades toward the opening audio so the restart is seamless
L = int(.4 * SR); w = np.linspace(0, 1, L); mix[-L:] = mix[-L:] * (1 - w) + (bed[:L] + fx[:L] + vo[:L]) * w
raw = os.path.join(D, 'audio/mix_raw.wav'); sf.write(raw, np.stack([mix, mix], 1).astype(np.float32), SR)
subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '48000', os.path.join(D, 'audio/mix.wav')])
os.makedirs(os.path.dirname(OUT), exist_ok=True)
subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(D, 'render/video_silent.mp4'), '-i', os.path.join(D, 'audio/mix.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT])
print('mixed', round(DUR, 2), 's ->', OUT)
