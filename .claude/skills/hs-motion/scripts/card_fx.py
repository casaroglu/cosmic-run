"""Cut-out card diorama from one still + its depth map, with lip-sync. Local, numpy + Pillow.
usage: python card_fx.py STILL.png DEPTH.png OUT_DIR --sec 5
       [--cuts 0.18,0.42,0.62]   depth thresholds -> layers (back..front); 1 = near in DEPTH.png
       [--move 26] [--push 0.05] [--pan 0]
       [--visemes rhubarb.json --vstart 2.4 --mouth x,y --mw 60]  mouth opens per Rhubarb cue
       [--tear x,y] [--breath x,y] [--snow 1]
Each layer is a flat card: it slides by its own amount (near = more), casts a soft shadow on the
layer behind and has a thin dark cut edge. Hidden areas behind cards are filled by pull-push blur.
"""
import argparse, json, os
import numpy as np
from PIL import Image, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument("still"); ap.add_argument("depth"); ap.add_argument("out")
ap.add_argument("--sec", type=float, default=5); ap.add_argument("--fps", type=int, default=30)
ap.add_argument("--cuts", default="0.18,0.42,0.62"); ap.add_argument("--move", type=float, default=26)
ap.add_argument("--push", type=float, default=0.05); ap.add_argument("--pan", type=float, default=0)
ap.add_argument("--visemes"); ap.add_argument("--vstart", type=float, default=0)
ap.add_argument("--mouth"); ap.add_argument("--mw", type=float, default=60)
ap.add_argument("--tear"); ap.add_argument("--breath"); ap.add_argument("--snow", type=int, default=1)
ap.add_argument("--seed", type=int, default=1); ap.add_argument("--range", help="a-b frames only")
a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
W, H = 1080, 1920
img = np.asarray(Image.open(a.still).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
dep = np.asarray(Image.open(a.depth).convert("L").resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
rng = np.random.default_rng(a.seed)

def blur(x, r):
    if x.ndim == 2: return np.asarray(Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
    return np.stack([blur(x[..., c], r) for c in range(x.shape[2])], 2)

def fill(rgb, known):
    """pull-push: fill unknown pixels from nearby known ones"""
    acc, wt = np.zeros_like(rgb), np.zeros(rgb.shape[:2], np.float32)
    for r in (4, 12, 30, 70, 160):
        k = blur(known, r) + 1e-6; c = blur(rgb * known[..., None], r) / k[..., None]
        m = (wt < 0.5) & (k > 0.02); acc[m] = c[m]; wt[m] = 1
    return np.where(known[..., None] > 0.5, rgb, acc)

# ---- layers: mask_i = depth >= cut_i (soft edge), colour = image with hidden parts filled
cuts = [0.0] + [float(c) for c in a.cuts.split(",")]
L = []
for i, c in enumerate(cuts):
    hi = cuts[i + 1] if i + 1 < len(cuts) else 2
    m = np.clip((dep - c) * 40 + 0.5, 0, 1) if i else np.ones((H, W), np.float32)
    own = np.clip((dep - c) * 40 + 0.5, 0, 1) * (1 - np.clip((dep - hi) * 40 + 0.5, 0, 1)) if i else 1 - np.clip((dep - cuts[1]) * 40 + 0.5, 0, 1)
    col = fill(img, (own > 0.5).astype(np.float32) if i < len(cuts) - 1 else m) if i < len(cuts) - 1 else img
    L.append(dict(mask=blur(m, 1.2), col=col, amt=(i / (len(cuts) - 1)) ** 1.3))
print("layers", len(L))

# ---- mouth
cues = json.load(open(a.visemes))["mouthCues"] if a.visemes else []
OPEN = dict(X=(0, 1), A=(0.02, 1), B=(0.25, 1.05), C=(0.5, 1.08), D=(0.85, 1.05), E=(0.5, 0.85), F=(0.32, 0.72), G=(0.15, 1.0), H=(0.45, 0.95))
def mouth_at(s):
    t = s - a.vstart; o, w = 0.0, 1.0
    for c in cues:
        if c["start"] <= t < c["end"]:
            o, w = OPEN.get(c["value"], (0, 1)); k = min(1, (t - c["start"]) / 0.05)  # 50 ms ease into the shape
            po, pw = prev; o, w = po + (o - po) * k, pw + (w - pw) * k
            break
    return o, w
prev = (0.0, 1.0)

def apply_mouth(fr, mx, my, o, wsc):
    if o < 0.01: return fr
    rx, D = a.mw * wsc, a.mw * 0.55 * o
    x0, x1, y0, y1 = int(mx - 2 * rx), int(mx + 2 * rx), int(my - 0.5 * rx), int(my + 3 * rx)
    sub = fr[y0:y1, x0:x1].copy(); X, Y = xx[y0:y1, x0:x1], yy[y0:y1, x0:x1]
    fx = np.clip(1 - ((X - mx) / (1.6 * rx)) ** 2, 0, 1)                       # strongest at the centre
    fy = np.clip(1 - (Y - my - D) / (2.6 * rx), 0, 1) * (Y > my)               # jaw region below the lip line
    fu = np.clip(1 - (my - Y) / (0.9 * rx), 0, 1) * (Y <= my)                  # upper lip lifts a little
    sy = Y - D * fx * fy + 0.25 * D * fx * fu
    sy = np.clip(sy, 0, H - 1).astype(int); sx = np.clip(X, 0, W - 1).astype(int)
    warped = fr[sy, sx]
    gx = np.clip(1 - ((X - mx) / (0.8 * rx)) ** 2, 0, 1) ** 0.5                # lens-shaped opening
    top, bot = my - 0.25 * D * gx, my + D * gx
    inside = blur(((Y >= top) & (Y < bot)).astype(np.float32), 1.2)[..., None]
    v = np.clip((Y - top) / np.maximum(bot - top, 1), 0, 1)[..., None]
    dark = np.array([0.20, 0.07, 0.07]) * (1 - 0.5 * v)                       # darker towards the throat
    teeth = np.array([0.55, 0.50, 0.45])
    tb = np.clip(1 - v / 0.3, 0, 1) * (o > 0.2) * np.clip(1 - ((X - mx) / (0.55 * rx)) ** 2, 0, 1)[..., None]
    mcol = dark * (1 - tb) + teeth * tb
    fr[y0:y1, x0:x1] = warped * (1 - inside) + mcol * inside
    return fr

def blob(canvas, x, y, r, col, alpha):
    x0, x1 = int(max(0, x - 3 * r)), int(min(W, x + 3 * r + 1)); y0, y1 = int(max(0, y - 3 * r)), int(min(H, y + 3 * r + 1))
    if x1 <= x0 or y1 <= y0: return
    g = np.exp(-(((xx[y0:y1, x0:x1] - x) ** 2 + (yy[y0:y1, x0:x1] - y) ** 2) / (2 * r * r)))[..., None] * alpha
    canvas[y0:y1, x0:x1] = canvas[y0:y1, x0:x1] * (1 - g) + np.array(col) * g

def flakes(n, rmin, rmax, sp):
    return dict(x=rng.uniform(0, W, n), y=rng.uniform(0, H, n), r=rng.uniform(rmin, rmax, n), v=rng.uniform(*sp, n), ph=rng.uniform(0, 6.28, n), a=rng.uniform(0.5, 0.95, n))
SN = [flakes(220, 1.0, 2.2, (40, 80)), flakes(35, 3.5, 7, (120, 220))] if a.snow else []
warm = np.clip((img.mean(2) - 0.55) * 4, 0, 1) * np.clip((img[..., 0] - img[..., 2]) * 5, 0, 1)
vig = 1 - 0.36 * (((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
ease = lambda t: t * t * (3 - 2 * t)
pt = lambda s: [float(v) for v in s.split(",")] if s else None
tear, breath, mouth = pt(a.tear), pt(a.breath), pt(a.mouth)

def shift(arr, dx, dy, z):
    sx = np.clip(W / 2 + (xx - W / 2) / z - dx, 0, W - 1.001); sy = np.clip(H / 2 + (yy - H / 2) / z - dy, 0, H - 1.001)
    x0, y0 = sx.astype(int), sy.astype(int); fx, fy = sx - x0, sy - y0
    if arr.ndim == 3: fx, fy = fx[..., None], fy[..., None]
    return arr[y0, x0] * (1 - fx) * (1 - fy) + arr[y0, x0 + 1] * fx * (1 - fy) + arr[y0 + 1, x0] * (1 - fx) * fy + arr[y0 + 1, x0 + 1] * fx * fy

N = int(a.sec * a.fps)
R = range(N) if not a.range else range(int(a.range.split('-')[0]), int(a.range.split('-')[1]) + 1)
for f in R:
    s = f / a.fps; e = ease(f / max(1, N - 1))
    o, wsc = mouth_at(s); prev = (o, wsc)
    out = None
    for i, ly in enumerate(L):
        k = ly["amt"]; dx = (a.move * k + a.pan) * (e - 0.5); dy = -a.move * 0.15 * k * (e - 0.5)
        z = 1 + a.push * (0.4 + 0.6 * k) * e
        col = ly["col"].copy()
        if mouth: col = apply_mouth(col, mouth[0], mouth[1], o, wsc)
        c, m = shift(col, dx, dy, z), shift(ly["mask"], dx, dy, z)
        if out is None: out = c; continue
        sh = shift(blur(ly["mask"], 14), dx + 10, dy + 14, z) * 0.45          # card shadow on the layer behind
        out = out * (1 - sh[..., None] * (1 - m[..., None]))
        edge = np.clip(m * (1 - m) * 4, 0, 1)[..., None] * 0.5                 # thin cut edge
        out = out * (1 - m[..., None]) + c * m[..., None]
        out = out * (1 - edge * 0.6)
    fl = 0.10 * np.sin(s * 9 + 1.3) + 0.07 * np.sin(s * 23.1) + 0.05 * np.sin(s * 41.7)
    out = out + shift(warm, (a.move * 0.2 + a.pan) * (e - 0.5), 0, 1 + a.push * 0.5 * e)[..., None] * fl * np.array([1, 0.75, 0.35])
    if tear: blob(out, tear[0] + a.move * (e - 0.5), tear[1] + 30 * e, 3.2, (1, 1, 1), 0.5 + 0.35 * np.sin(s * 6) ** 2)
    if breath:
        ph = (s % 2.4) / 2.4
        if ph < 0.6: blob(out, breath[0] + a.move * (e - 0.5) + 30 * ph, breath[1] - 10 * ph, 14 + 40 * ph, (0.85, 0.88, 0.92), 0.3 * np.sin(ph / 0.6 * np.pi))
    for j, S in enumerate(SN):
        ys = (S["y"] + S["v"] * s) % (H + 40) - 20; xs = (S["x"] + 25 * np.sin(s * 0.8 + S["ph"]) + 12 * s) % W
        for x, y, r, al in zip(xs, ys, S["r"], S["a"]): blob(out, x, y, r * (1.6 if j else 1), (0.95, 0.96, 1), al * (0.55 if j else 0.8))
    out = out * (1 + 0.015 * np.sin(s * 47)) * vig[..., None] + rng.normal(0, 0.026, (H, W, 1)).astype(np.float32)
    Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).save(f"{a.out}/f{f:05d}.jpg", quality=92)
    if f % 30 == 0: print(f"{f}/{N}", flush=True)
print("done", N)
