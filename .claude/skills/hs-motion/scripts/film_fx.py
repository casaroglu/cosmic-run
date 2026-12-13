"""35mm still -> moving shot, 100% local. numpy + Pillow only.
usage: python film_fx.py STILL.png OUT_DIR --sec 6 [--depth DEPTH.png] [--push 0.06] [--par 28]
       [--tear x,y] [--breath x,y] [--seed 1]
Writes OUT_DIR/f00000.jpg ... at 1080x1920, 30 fps.
- camera: slow push-in (+ depth parallax if a depth map is given: near pixels drift more)
- snow: two layers (far small, near big + soft), falling with drift
- candle flicker: warm bright pixels in the image pulse a little
- tear glint and breath fog at given points (pixel coords in the 1080x1920 still)
- 35mm look: grain, gate weave, slight flicker, vignette
"""
import argparse, os
import numpy as np
from PIL import Image, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument("still"); ap.add_argument("out")
ap.add_argument("--sec", type=float, default=6); ap.add_argument("--fps", type=int, default=30)
ap.add_argument("--depth"); ap.add_argument("--push", type=float, default=0.06); ap.add_argument("--par", type=float, default=28)
ap.add_argument("--pan", type=float, default=0.0, help="horizontal drift in px over the shot")
ap.add_argument("--tear"); ap.add_argument("--breath"); ap.add_argument("--seed", type=int, default=1)
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)
W, H = 1080, 1920
img = np.asarray(Image.open(a.still).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
dep = None
if a.depth:
    d = np.asarray(Image.open(a.depth).convert("L").resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
    dep = np.asarray(Image.fromarray((d * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255  # 1 = near
rng = np.random.default_rng(a.seed)
N = int(a.sec * a.fps)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

# warm highlights (candles / tree lights): bright + red > blue
lum = img.mean(2)
warm = np.clip((lum - 0.55) * 4, 0, 1) * np.clip((img[..., 0] - img[..., 2]) * 5, 0, 1)
warm = np.asarray(Image.fromarray((warm * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5))).astype(np.float32) / 255

def flakes(n, rmin, rmax, speed):
    return dict(x=rng.uniform(0, W, n), y=rng.uniform(0, H, n), r=rng.uniform(rmin, rmax, n),
                v=rng.uniform(*speed, n), ph=rng.uniform(0, 6.28, n), a=rng.uniform(0.5, 0.95, n))
far, near = flakes(260, 1.0, 2.2, (40, 80)), flakes(40, 3.5, 7.5, (120, 220))

def sample(src, sx, sy):
    x0 = np.clip(np.floor(sx).astype(int), 0, W - 2); y0 = np.clip(np.floor(sy).astype(int), 0, H - 2)
    fx = np.clip(sx - x0, 0, 1)[..., None]; fy = np.clip(sy - y0, 0, 1)[..., None]
    return (src[y0, x0] * (1 - fx) * (1 - fy) + src[y0, x0 + 1] * fx * (1 - fy) + src[y0 + 1, x0] * (1 - fx) * fy + src[y0 + 1, x0 + 1] * fx * fy)

def blob(canvas, x, y, r, col, alpha):
    x0, x1 = int(max(0, x - 3 * r)), int(min(W, x + 3 * r + 1)); y0, y1 = int(max(0, y - 3 * r)), int(min(H, y + 3 * r + 1))
    if x1 <= x0 or y1 <= y0: return
    g = np.exp(-(((xx[y0:y1, x0:x1] - x) ** 2 + (yy[y0:y1, x0:x1] - y) ** 2) / (2 * r * r)))[..., None] * alpha
    canvas[y0:y1, x0:x1] = canvas[y0:y1, x0:x1] * (1 - g) + np.array(col) * g

vig = 1 - 0.38 * (((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
ease = lambda t: t * t * (3 - 2 * t)
tear = [float(v) for v in a.tear.split(",")] if a.tear else None
breath = [float(v) for v in a.breath.split(",")] if a.breath else None

for f in range(N):
    t = f / max(1, N - 1); e = ease(t); s = f / a.fps
    z = 1 + a.push * e
    wx, wy = np.sin(s * 7.3) * 0.6, np.cos(s * 5.1) * 0.6  # gate weave
    cx, cy = W / 2 + a.pan * (e - 0.5), H / 2
    sx = cx + (xx - W / 2) / z + wx; sy = cy + (yy - H / 2) / z + wy
    if dep is not None:  # near layers move more: push them outward + drift
        k = (dep - 0.5) * a.par * e
        sx = sx - (xx - W / 2) / W * k * 2 - k * 0.3
        sy = sy - (yy - H / 2) / H * k * 2
    fr = sample(img, sx, sy)
    wk = sample(warm[..., None], sx, sy)
    fl = 0.10 * np.sin(s * 9 + 1.3) + 0.07 * np.sin(s * 23.1) + 0.05 * np.sin(s * 41.7)
    fr = fr + wk * fl * np.array([1.0, 0.75, 0.35])
    if tear:  # glint slides down slowly and twinkles
        tx, ty = tear[0], tear[1] + 40 * e
        px = W / 2 + (tx - cx) * z; py = H / 2 + (ty - cy) * z
        blob(fr, px, py, 3.2 * z, (1, 1, 1), 0.55 + 0.35 * np.sin(s * 6) ** 2)
    if breath:  # a puff every ~2.4 s
        ph = (s % 2.4) / 2.4
        if ph < 0.6:
            bx, by = breath[0] + 30 * ph, breath[1] - 10 * ph
            px = W / 2 + (bx - cx) * z; py = H / 2 + (by - cy) * z
            blob(fr, px, py, (14 + 40 * ph) * z, (0.85, 0.88, 0.92), 0.22 * np.sin(ph / 0.6 * np.pi))
    for L, blur in ((far, 0), (near, 1)):
        ys = (L["y"] + L["v"] * s) % (H + 40) - 20
        xs = (L["x"] + 25 * np.sin(s * 0.8 + L["ph"]) + 12 * s) % W
        for x, y, r, al in zip(xs, ys, L["r"], L["a"]):
            blob(fr, x, y, r * (1.6 if blur else 1), (0.95, 0.96, 1.0), al * (0.55 if blur else 0.8))
    fr = fr * (1 + 0.015 * np.sin(s * 47)) * vig[..., None]
    fr = fr + rng.normal(0, 0.028, (H, W, 1)).astype(np.float32)
    Image.fromarray((np.clip(fr, 0, 1) * 255).astype(np.uint8)).save(f"{a.out}/f{f:05d}.jpg", quality=92)
    if f % 30 == 0: print(f"{f}/{N}", flush=True)
print("done", N)
