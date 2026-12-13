# Music bed for EP01: "Silent Night" (Franz Xaver Gruber, 1818 — public domain) on a soft music box,
# over a cold pad. Pure numpy, 24 kHz mono 16-bit -> music.wav.  Usage: python make_music.py [melody_start_s] [total_s]
import sys, wave, numpy as np
SR = 24000
START = float(sys.argv[1]) if len(sys.argv) > 1 else 22.0
TOTAL = float(sys.argv[2]) if len(sys.argv) > 2 else 66.0
EIGHTH = 0.27
n = int(TOTAL * SR); out = np.zeros(n); rng = np.random.default_rng(7)
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def hz(name, octv): return 440 * 2 ** ((N[name] + 12 * (octv - 4) - 9) / 12)

# melody in eighths (6/8): (note, octave, length)
M = [('G',4,3),('A',4,1),('G',4,2),('E',4,6), ('G',4,3),('A',4,1),('G',4,2),('E',4,6),
     ('D',5,4),('D',5,2),('B',4,6), ('C',5,4),('C',5,2),('G',4,6),
     ('A',4,4),('A',4,2),('C',5,3),('B',4,1),('A',4,2),('G',4,3),('A',4,1),('G',4,2),('E',4,6),
     ('A',4,4),('A',4,2),('C',5,3),('B',4,1),('A',4,2),('G',4,3),('A',4,1),('G',4,2),('E',4,6),
     ('D',5,4),('D',5,2),('F',5,3),('D',5,1),('B',4,2),('C',5,6),('E',5,6),
     ('C',5,3),('G',4,1),('E',4,2),('G',4,3),('F',4,1),('D',4,2),('C',4,12)]
CH = ['C','C','C','C','G','G','C','C','F','F','C','C','F','F','C','C','G','G','C','C','C','G','C','C']
TRI = {'C': [('C',3),('E',3),('G',3)], 'G': [('G',2),('B',2),('D',3),('F',3)], 'F': [('F',2),('A',2),('C',3)]}

def add(s0, sig):
    s = int(s0 * SR)
    if s >= n: return
    e = min(n, s + len(sig)); out[s:e] += sig[:e - s]

def musicbox(f, dur):
    t = np.arange(int((dur + 1.6) * SR)) / SR
    env = np.exp(-t * 2.6) * np.minimum(1, t / 0.004)
    tone = np.sin(2*np.pi*f*t) + 0.45*np.sin(2*np.pi*2*f*t)*np.exp(-t*4) + 0.18*np.sin(2*np.pi*5.04*f*t)*np.exp(-t*9)
    return 0.16 * env * tone

def pad(notes, dur, amp=0.035):
    t = np.arange(int((dur + 1.2) * SR)) / SR
    env = np.minimum(1, t / 0.9) * np.clip((dur + 1.2 - t) / 1.2, 0, 1)
    sig = np.zeros(len(t))
    for nm, o in notes:
        f = hz(nm, o)
        for det in (-0.08, 0.0, 0.07):
            ff = f * 2 ** (det / 12); ph = rng.uniform(0, 6.28)
            sig += np.sin(2*np.pi*ff*t + ph) + 0.25*np.sin(2*np.pi*2*ff*t + ph)
    return amp * env * sig / len(notes)

# intro: cold pad C / Am / F / G before the singing starts, plus faint wind
bar = 6 * EIGHTH
t0 = 0.0; prog = [[('C',3),('G',3),('E',4)], [('A',2),('E',3),('C',4)], [('F',2),('C',3),('A',3)], [('G',2),('D',3),('B',3)]]
i = 0
while t0 < START - 0.5:
    add(t0, pad(prog[i % 4], 2 * bar, 0.03)); t0 += 2 * bar; i += 1
wind = rng.standard_normal(n)
k = int(0.02 * SR); wind = np.convolve(wind, np.ones(k) / k, mode='same')
wind *= 0.05 * (0.6 + 0.4 * np.sin(np.arange(n) / SR * 0.7)) * np.clip((START + 2 - np.arange(n) / SR) / 4, 0.25, 1)
out += wind

# Silent Night, music box over the chord pad
tt = START
for nm, o, L in M:
    add(tt, musicbox(hz(nm, o + 1), L * EIGHTH)); tt += L * EIGHTH
for b, c in enumerate(CH):
    add(START + b * bar, pad(TRI[c], bar, 0.045))
mel_end = tt
fade = np.clip((TOTAL - np.arange(n) / SR) / 1.5, 0, 1)
out *= fade
out /= np.max(np.abs(out)) + 1e-9
with wave.open('music.wav', 'w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 0.9 * 32767).astype(np.int16).tobytes())
print(f"music.wav {TOTAL}s, melody {START:.1f}-{mel_end:.1f}s")
