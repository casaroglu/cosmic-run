"""Real-app insert from simulator screenshots: a sequence of steps, each = one screenshot shown
with a slow push-in, optional finger tap (ripple) at a point. Hard cut between steps.
Usage: app_steps.py steps.json out.mp4
steps.json: [{"img": path, "dur": s, "top": y_px_in_1080_scale or "bottom", "tap": [x_pt, y_pt], "tap_t": s, "zoom": 0.04}]
Tap points are in simulator points (722 wide); screenshots are 1320 px wide."""
import json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
W, H, FPS = 1080, 1920, 30
steps, out = json.load(open(sys.argv[1])), sys.argv[2]
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", out],
                        stdin=subprocess.PIPE)
for st in steps:
    src = Image.open(st["img"]).convert("RGB")
    s = W / src.width
    base = src.resize((W, round(src.height * s)), Image.LANCZOS)
    pt = src.width / 722 * s                      # simulator point -> scaled px
    top = base.height - H if st.get("top", "bottom") == "bottom" else int(st["top"])
    top = max(0, min(top, base.height - H))
    tap = st.get("tap"); tt = st.get("tap_t", st["dur"] - 0.6); zoom = st.get("zoom", 0.04)
    n = int(st["dur"] * FPS)
    for i in range(n):
        t = i / FPS
        img = base.copy()
        if tap:
            cx, cy = tap[0] * pt, tap[1] * pt
            d = ImageDraw.Draw(img, "RGBA")
            if tt - 0.25 <= t < tt:
                a = int(130 * (t - (tt - 0.25)) / 0.25)
                d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=(120, 120, 120, a))
            elif tt <= t < tt + 0.6:
                k = t - tt; r = 55 + 240 * k; a = int(200 * (1 - k / 0.6))
                d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(90, 90, 90, a), width=9)
                d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=(90, 90, 90, int(a * 0.7)))
        p = t / st["dur"]; e = p * p * (3 - 2 * p)
        z = 1 + zoom * e
        win = img.crop((0, top, W, top + H))
        cw, ch = W / z, H / z
        fx, fy = (tap[0] * pt, tap[1] * pt - top) if tap else (W / 2, H / 2)
        cx0 = min(max(W / 2 + (fx - W / 2) * e * 0.5 - cw / 2, 0), W - cw)
        cy0 = min(max(H / 2 + (fy - H / 2) * e * 0.5 - ch / 2, 0), H - ch)
        fr = win.crop((round(cx0), round(cy0), round(cx0 + cw), round(cy0 + ch))).resize((W, H), Image.LANCZOS)
        proc.stdin.write(np.asarray(fr).tobytes())
proc.stdin.close(); proc.wait(); print("ok", out)
