"""Put a REAL app screenshot onto the blank white phone screen of a Gemini still, then animate:
slow push-in toward the phone + finger-tap ripple on a button (drawn in screen space, so it follows the perspective).
Fingers/hands in front of the screen stay on top (only near-white screen pixels are replaced).

Usage: phone_insert.py still.jpg screenshot.png out.mp4 --tap X Y --tap-t 2.6 --dur 4.2 [--crop-top 0] [--zoom 0.35]
--tap X Y : tap point in SCREENSHOT pixels (1320-wide simulator screenshot)
"""
import argparse, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

ap = argparse.ArgumentParser()
ap.add_argument("still"); ap.add_argument("shot", help="screenshot, or a steps .json: [{img,dur,tap:[x,y],tap_t,crop_top}]"); ap.add_argument("out")
ap.add_argument("--tap", nargs=2, type=float); ap.add_argument("--tap-t", type=float, default=2.6)
ap.add_argument("--dur", type=float, default=4.2); ap.add_argument("--crop-top", type=int, default=0)
ap.add_argument("--zoom", type=float, default=0.35); ap.add_argument("--debug")
a = ap.parse_args()
W, H, FPS = 1080, 1920, 30

st = Image.open(a.still).convert("RGB")
arr = np.asarray(st).astype(np.int16)
white = (arr.min(axis=2) > 222) & ((arr.max(axis=2) - arr.min(axis=2)) < 28)
lab, n = ndimage.label(white)
sizes = ndimage.sum(white, lab, range(1, n + 1))
scr = lab == (1 + int(np.argmax(sizes)))
scr = ndimage.binary_fill_holes(scr)
ys, xs = np.nonzero(scr)
# corners: extremes of x+y and x-y
s, d = xs + ys, xs - ys
tl = (xs[s.argmin()], ys[s.argmin()]); br = (xs[s.argmax()], ys[s.argmax()])
tr = (xs[d.argmax()], ys[d.argmax()]); bl = (xs[d.argmin()], ys[d.argmin()])
quad = np.array([tl, tr, br, bl], float)
print("screen quad", quad.tolist(), "area", int(scr.sum()))

import json, os
if a.shot.endswith(".json"):
    base_dir = os.path.dirname(os.path.abspath(a.shot))
    steps = json.load(open(a.shot))
    for st_ in steps:
        st_["img"] = os.path.join(base_dir, st_["img"]) if not os.path.isabs(st_["img"]) else st_["img"]
else:
    steps = [{"img": a.shot, "dur": a.dur, "tap": a.tap, "tap_t": a.tap_t, "crop_top": a.crop_top}]

qw = (np.linalg.norm(quad[1] - quad[0]) + np.linalg.norm(quad[2] - quad[3])) / 2
qh = (np.linalg.norm(quad[3] - quad[0]) + np.linalg.norm(quad[2] - quad[1])) / 2
c = quad.mean(axis=0); q = c + (quad - c) * 1.015
mask = Image.fromarray((ndimage.binary_dilation(scr, iterations=2) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))

def coeffs(dst, srcpts):
    # PIL perspective maps OUTPUT (still) coords -> INPUT (screenshot) coords
    A, B = [], []
    for (x, y), (u, v) in zip(dst, srcpts):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()

for stp in steps:
    shot = Image.open(stp["img"]).convert("RGB")
    ch = int(shot.width * qh / qw)
    if ch > shot.height:  # screen taller than screenshot: pad bottom with the screenshot's last row colour
        pad = Image.new("RGB", (shot.width, ch), shot.getpixel((shot.width // 2, shot.height - 2)))
        pad.paste(shot, (0, 0)); shot = pad
    top = max(0, min(stp.get("crop_top", 0), shot.height - ch))
    stp["src"] = shot.crop((0, top, shot.width, top + ch))
    sw, sh = stp["src"].size
    stp["C"] = coeffs(q, [(0, 0), (sw, 0), (sw, sh), (0, sh)])
    stp["tapxy"] = (stp["tap"][0], stp["tap"][1] - top) if stp.get("tap") else None

def compose(stp, screen_img):
    warped = screen_img.transform(st.size, Image.PERSPECTIVE, stp["C"], Image.BICUBIC)
    out = st.copy(); out.paste(warped, (0, 0), mask)
    return out

def screen_at(stp, t):
    tap, tt = stp["tapxy"], stp.get("tap_t", 99)
    if not tap or t < tt - 0.25 or t > tt + 0.6:
        return None
    im = stp["src"].copy(); dr = ImageDraw.Draw(im, "RGBA"); cx, cy = tap
    if t < tt:
        al = int(140 * (t - (tt - 0.25)) / 0.25); dr.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=(110, 110, 110, al))
    else:
        k = t - tt; r = 60 + 300 * k; al = int(210 * (1 - k / 0.6))
        dr.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(110, 110, 110, al), width=12)
        dr.ellipse((cx - 55, cy - 55, cx + 55, cy + 55), fill=(90, 90, 90, int(al * 0.7)))
    return im

for stp in steps:
    stp["base"] = compose(stp, stp["src"])
if a.debug:
    steps[-1]["base"].save(a.debug)
fx, fy = c
total = sum(stp["dur"] for stp in steps)
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", a.out],
                        stdin=subprocess.PIPE)
SW, SH = st.size
for i in range(int(round(total * FPS))):
    T = i / FPS; acc = 0
    for stp in steps:
        if T < acc + stp["dur"] or stp is steps[-1]:
            break
        acc += stp["dur"]
    t = T - acc
    sc = screen_at(stp, t)
    fr = stp["base"] if sc is None else compose(stp, sc)
    p = T / total; e = p * p * (3 - 2 * p); z = 1 + a.zoom * e
    cw = SW / z; chh = cw * H / W
    x0 = min(max(SW / 2 + (fx - SW / 2) * e - cw / 2, 0), SW - cw)
    y0 = min(max(SH / 2 + (fy - SH / 2) * e - chh / 2, 0), SH - chh)
    img = fr.crop((round(x0), round(y0), round(x0 + cw), round(y0 + chh))).resize((W, H), Image.LANCZOS)
    proc.stdin.write(np.asarray(img).tobytes())
proc.stdin.close(); proc.wait(); print("ok", a.out, f"{total:.2f}s")
