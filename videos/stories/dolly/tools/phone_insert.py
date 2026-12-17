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
ap.add_argument("still"); ap.add_argument("shot"); ap.add_argument("out")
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

# screenshot crop with the screen's aspect ratio
shot = Image.open(a.shot).convert("RGB")
qw = (np.linalg.norm(quad[1] - quad[0]) + np.linalg.norm(quad[2] - quad[3])) / 2
qh = (np.linalg.norm(quad[3] - quad[0]) + np.linalg.norm(quad[2] - quad[1])) / 2
ch = int(shot.width * qh / qw)
top = min(a.crop_top, shot.height - ch)
src = shot.crop((0, top, shot.width, top + ch))
sw, sh = src.size

def coeffs(dst, srcpts):
    # PIL perspective maps OUTPUT (still) coords -> INPUT (screenshot) coords
    A, B = [], []
    for (x, y), (u, v) in zip(dst, srcpts):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()

# inset 1.5% so the screenshot sits under the screen glass edge
c = quad.mean(axis=0); q = c + (quad - c) * 1.015
C = coeffs(q, [(0, 0), (sw, 0), (sw, sh), (0, sh)])
mask = Image.fromarray((ndimage.binary_dilation(scr, iterations=2) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))

def compose(screen_img):
    warped = screen_img.transform(st.size, Image.PERSPECTIVE, C, Image.BICUBIC)
    out = st.copy(); out.paste(warped, (0, 0), mask)
    return out

tap = (a.tap[0], a.tap[1] - top) if a.tap else None
def screen_at(t):
    if not tap or t < a.tap_t - 0.25 or t > a.tap_t + 0.6:
        return src
    im = src.copy(); dr = ImageDraw.Draw(im, "RGBA"); cx, cy = tap
    if t < a.tap_t:
        al = int(140 * (t - (a.tap_t - 0.25)) / 0.25); dr.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=(110, 110, 110, al))
    else:
        k = t - a.tap_t; r = 60 + 300 * k; al = int(210 * (1 - k / 0.6))
        dr.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(110, 110, 110, al), width=12)
        dr.ellipse((cx - 55, cy - 55, cx + 55, cy + 55), fill=(90, 90, 90, int(al * 0.7)))
    return im

base = compose(src)
if a.debug:
    base.save(a.debug)
# push-in target: the phone centre
fx, fy = c
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", a.out],
                        stdin=subprocess.PIPE)
SW, SH = st.size
for i in range(int(a.dur * FPS)):
    t = i / FPS
    fr = base if screen_at(t) is src else compose(screen_at(t))
    p = t / a.dur; e = p * p * (3 - 2 * p); z = 1 + a.zoom * e
    cw = SW / z; chh = cw * H / W
    x0 = min(max(SW / 2 + (fx - SW / 2) * e - cw / 2, 0), SW - cw)
    y0 = min(max(SH / 2 + (fy - SH / 2) * e - chh / 2, 0), SH - chh)
    img = fr.crop((round(x0), round(y0), round(x0 + cw), round(y0 + chh))).resize((W, H), Image.LANCZOS)
    proc.stdin.write(np.asarray(img).tobytes())
proc.stdin.close(); proc.wait(); print("ok", a.out)
