"""Build the real-app insert for ep23: the English Wearwell 'Today' screen,
slow push-in, finger-tap ripple + button press on 'Wear this today'. Output 1080x1920 30fps."""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
SRC = os.path.expanduser("~/oyun/kombin/pazarlama/ekran/en/01_bugun.png")
OUT = sys.argv[1]
W, H, FPS, DUR = 1080, 1920, 30, 4.2
TAP = 3.1                      # seconds: tap moment
src = Image.open(SRC).convert("RGB")           # 1320x2868
s = W / src.width
base = src.resize((W, round(src.height * s)), Image.LANCZOS)  # 1080x2347
# button 'Wear this today' in source px -> scaled
bx0, by0, bx1, by1 = [round(v * s) for v in (567, 1727, 1221, 1859)]
pressed = base.copy()
d = ImageDraw.Draw(pressed, "RGBA")
d.rounded_rectangle((bx0, by0, bx1, by1), radius=60, fill=(0, 0, 0, 70))
cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
top0 = 0                                      # crop window y start
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
    "-crf", "16", OUT], stdin=subprocess.PIPE)
N = int(DUR * FPS)
for i in range(N):
    t = i / FPS
    img = pressed if TAP <= t < TAP + 0.35 else base
    img = img.copy()
    if t >= TAP - 0.25:                       # finger shadow + ripple
        dd = ImageDraw.Draw(img, "RGBA")
        k = max(0.0, t - TAP)
        if t < TAP:
            r, a = 70, int(120 * (t - (TAP - 0.25)) / 0.25)
            dd.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, a))
        elif k < 0.6:
            r = 60 + 260 * k
            a = int(200 * (1 - k / 0.6))
            dd.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255, a), width=10)
            dd.ellipse((cx - 55, cy - 55, cx + 55, cy + 55), fill=(255, 255, 255, int(a * 0.8)))
    # push-in 1.00 -> 1.10 easing, centred on the pick card; window slides down a bit
    p = min(1.0, t / DUR); e = p * p * (3 - 2 * p)
    z = 1.0 + 0.05 * e
    cw, ch = W / z, H / z
    ccx = W / 2
    ccy = H / 2 + 170 * e
    box = (ccx - cw / 2, ccy - ch / 2, ccx + cw / 2, ccy + ch / 2)
    fr = img.crop(tuple(round(v) for v in box)).resize((W, H), Image.LANCZOS)
    proc.stdin.write(np.asarray(fr).tobytes())
proc.stdin.close(); proc.wait()
print("ok", OUT)
