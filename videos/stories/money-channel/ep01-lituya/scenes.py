"""Code-drawn scenes for the Lituya Bay cold open (1920x1080, 30 fps).
usage: python scenes.py map|map2|xsec OUT.mp4 SECONDS
map  : top view of the bay from the real DEM, EDRIE marker, the boat shakes
map2 : top view, a wave front runs from the head of the bay toward three boats
xsec : side cross-section, true vertical scale: slide, splash run-up to 1,720 ft, skyscraper for scale
"""
import sys, subprocess, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from collections import deque

W, H, FPS = 1920, 1080, 30
DIN = "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"
AV = "/System/Library/Fonts/Avenir Next.ttc"
AMBER = (232, 162, 58); WHITE = (238, 238, 232); INK = (14, 18, 24); MUTE = (150, 160, 170)
f = lambda p, s: ImageFont.truetype(p, s)

def writer(out, n):
    return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", out], stdin=subprocess.PIPE)

def ease(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)

def label(d, xy, text, size=34, col=WHITE, font=DIN, anchor="la"):
    d.text((xy[0] + 2, xy[1] + 2), text, font=f(font, size), fill=(0, 0, 0), anchor=anchor)
    d.text(xy, text, font=f(font, size), fill=col, anchor=anchor)

# ---------------- map base from the real DEM ----------------
def map_base():
    Hm = np.load("dem/H_render.npy"); Wt = np.load("dem/water.npy")
    gy, gx = np.gradient(Hm, 19.9)
    shade = np.clip(0.55 + (-gx * 0.7 + gy * 0.7) * 0.9, 0, 1)
    hyp = np.clip(Hm / 2200, 0, 1)
    land = np.stack([60 + 70 * hyp, 66 + 62 * hyp, 64 + 58 * hyp], -1) * shade[..., None] * 1.15
    sea = np.array([22, 38, 54], np.float32)
    img = np.where(Wt[..., None], sea, land).clip(0, 255).astype(np.uint8)
    edge = cv2.morphologyEx(Wt.astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0
    img[edge] = (120, 150, 170)
    return img, Wt

# camera on the map: centre (cx,cy) in DEM px, scale = output px per DEM px
def view(img, cx, cy, s):
    M = np.float32([[s, 0, W / 2 - cx * s], [0, s, H / 2 - cy * s]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(22, 38, 54)), M

def tp(M, x, y): return (M[0, 0] * x + M[0, 2], M[1, 1] * y + M[1, 2])

BOATS = {"EDRIE": (640, 785), "BADGER": (480, 770), "SUNMORE": (455, 805)}  # approximate positions
HEAD = (938, 578)

def boat(d, p, name, shake=0.0, t=0.0, col=AMBER):
    x, y = p
    if shake: x += math.sin(t * 61) * 5 * shake; y += math.cos(t * 47) * 4 * shake
    d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=col, outline=(0, 0, 0), width=2)
    label(d, (x + 16, y - 30), name, 32, col)

def clock(d, t, base=(22, 15, 0), rate=1.0):
    s = base[0] * 3600 + base[1] * 60 + base[2] + t * rate
    hh, mm, ss = int(s // 3600) % 12, int(s // 60) % 60, int(s) % 60
    label(d, (W - 60, 50), f"JULY 9, 1958", 34, MUTE, anchor="ra")
    label(d, (W - 60, 88), f"{hh}:{mm:02d}:{ss:02d} PM", 64, WHITE, anchor="ra")

def scene_map(out, sec, t0clock=0.0):
    base, Wt = map_base(); n = int(sec * FPS); p = writer(out, n)
    for i in range(n):
        t = i / FPS; e = ease(t / sec)
        cx, cy, s = 700 - 40 * e, 700 - 20 * e, 1.25 + 0.35 * e
        fr, M = view(base, cx, cy, s)
        shake = ease((t - 5.0) / 0.4) if t > 5.0 else 0
        if shake:
            fr = np.roll(fr, (int(math.sin(t * 53) * 4 * shake), int(math.cos(t * 41) * 4 * shake)), (0, 1))
        im = Image.fromarray(fr); d = ImageDraw.Draw(im)
        a = ease(t / 0.8)
        bx, by = tp(M, *BOATS["EDRIE"])
        if t > 0.6:
            boat(d, (bx, by), "EDRIE", shake, t)
            if shake:
                for k in range(3):
                    r = ((t * 60 + k * 25) % 75) + 12
                    d.ellipse((bx - r, by - r, bx + r, by + r), outline=AMBER, width=2)
        hx, hy = tp(M, *HEAD)
        label(d, (hx + 20, hy - 70), "HEAD OF THE BAY", 30, MUTE)
        label(d, (tp(M, 420, 860)[0] - 60, tp(M, 420, 860)[1] + 20), "GULF OF ALASKA", 30, MUTE)
        label(d, (60, 50), "LITUYA BAY, ALASKA", 44, WHITE)
        label(d, (60, 100), "Boat position approximate", 24, MUTE, AV)
        clock(d, t0clock + t, base=(22, 15, 20))
        p.stdin.write(np.asarray(im).tobytes())
    p.stdin.close(); p.wait()

def water_dist(Wt, seed):
    """geodesic distance (DEM px) inside the water from seed, on a 2x grid"""
    w2 = Wt[::2, ::2]; h, w = w2.shape; D = np.full((h, w), np.inf, np.float32)
    sy, sx = seed[1] // 2, seed[0] // 2
    ys, xs = np.nonzero(w2); k = np.argmin((ys - sy) ** 2 + (xs - sx) ** 2); sy, sx = ys[k], xs[k]
    D[sy, sx] = 0; q = deque([(sy, sx)])
    st = [(-1, 0, 1), (1, 0, 1), (0, -1, 1), (0, 1, 1), (-1, -1, 1.414), (-1, 1, 1.414), (1, -1, 1.414), (1, 1, 1.414)]
    while q:
        y, x = q.popleft(); dv = D[y, x]
        for dy, dx, c in st:
            yy, xx = y + dy, x + dx
            if 0 <= yy < h and 0 <= xx < w and w2[yy, xx] and D[yy, xx] > dv + c:
                D[yy, xx] = dv + c; q.append((yy, xx))
    D = cv2.resize(np.where(np.isinf(D), 1e4, D) * 2, (Wt.shape[1], Wt.shape[0]), interpolation=cv2.INTER_NEAREST)
    return D

def scene_map2(out, sec, t0clock=0.0):
    base, Wt = map_base(); D = water_dist(Wt, HEAD)
    bay = Wt.copy(); bay[:, :380] = False  # the wave dies out past the entrance
    n = int(sec * FPS); p = writer(out, n); dmax = D[BOATS["SUNMORE"][1], BOATS["SUNMORE"][0]] + 40
    for i in range(n):
        t = i / FPS; e = ease(t / sec)
        front = dmax * min(1, t / (sec * 0.8))
        band = (np.abs(D - front) < 10) & bay
        wake = (D < front) & bay
        fr = base.copy().astype(np.float32)
        fr[wake] = fr[wake] * 0.55 + np.array([120, 120, 110]) * 0.45
        fr[band] = (240, 236, 226)
        cx, cy, s = 760 - 150 * e, 690 + 60 * e, 1.15 + 0.15 * e
        v, M = view(fr.clip(0, 255).astype(np.uint8), cx, cy, s)
        im = Image.fromarray(v); d = ImageDraw.Draw(im)
        for nm, pp in BOATS.items():
            boat(d, tp(M, *pp), nm)
        hx, hy = tp(M, *HEAD)
        if t < 3: label(d, (hx - 30, hy - 80), "WAVE", 40, AMBER)
        label(d, (60, 50), "THE WAVE RUNS DOWN THE BAY", 44, WHITE)
        label(d, (60, 100), "Reconstruction. Positions and timing approximate", 24, MUTE, AV)
        clock(d, t0clock + t, base=(22, 16, 30), rate=4.0)
        p.stdin.write(np.asarray(im).tobytes())
    p.stdin.close(); p.wait()

# ---------------- cross-section ----------------
def scene_xsec(out, sec, t_slide=0.6, t_runup=8.6, t_sky=12.2):
    n = int(sec * FPS); p = writer(out, n)
    WL = 760; FT = 0.36  # px per foot (true vertical scale)
    # left mountain (slide source) and right spur (run-up slope) as polylines in (x, feet)
    left = [(0, 2600), (180, 2500), (330, 2050), (430, 1300), (520, 600), (600, 0), (640, -400)]
    right = [(1240, -400), (1300, 0), (1460, 600), (1600, 1200), (1720, 1800), (1840, 2300), (1920, 2500)]
    trees = [(x, 0) for x in np.linspace(1310, 1900, 46)]
    def yft(ft): return WL - ft * FT
    def slope_y(xx):
        xs, fs = zip(*right); return np.interp(xx, xs, fs)
    sky = Image.new("RGB", (W, H)); sd = ImageDraw.Draw(sky)
    for y in range(H):
        c = int(18 + 18 * y / H); sd.line((0, y, W, y), fill=(c, c + 6, c + 14))
    for i in range(n):
        t = i / FPS
        im = sky.copy(); d = ImageDraw.Draw(im)
        # water
        d.rectangle((0, WL, W, H), fill=(22, 44, 64))
        # slide block: detaches and drops along the left face
        u = ease((t - t_slide) / 2.6)
        blk = [(330, 2050), (430, 1300), (520, 600), (430, 700), (330, 1500), (260, 2000)]
        dx, dft = 190 * u, -1500 * u
        # mountain with a scar after the slide
        poly = [(x, yft(ft)) for x, ft in left] + [(640, H), (0, H)]
        d.polygon(poly, fill=(58, 56, 54))
        if u > 0:
            d.polygon([(x, yft(ft)) for x, ft in blk], fill=(40, 38, 37))
        bp = [(x + dx, yft(ft + dft)) for x, ft in blk]
        d.polygon(bp, fill=(112, 100, 88), outline=(20, 20, 20))
        # right spur with forest
        rp = [(x, yft(ft)) for x, ft in right] + [(W, H), (1240, H)]
        d.polygon(rp, fill=(54, 60, 52))
        ru = ease((t - t_runup) / 3.0)
        top_ft = 1720 * ru
        for x, _ in trees:
            fy = slope_y(x)
            if ru > 0 and fy < top_ft: continue
            y0 = yft(fy); d.polygon([(x - 9, y0), (x + 9, y0), (x, y0 - 30)], fill=(46, 92, 58))
        # splash / run-up sheet
        if t > t_slide + 2.0:
            sp = ease((t - t_slide - 2.0) / 1.2)
            hump = [(640, WL)] + [(x, WL - 60 * sp * math.sin(math.pi * (x - 640) / 660)) for x in range(640, 1301, 20)] + [(1300, WL)]
            d.polygon(hump, fill=(160, 190, 205))
        if ru > 0:
            xs = np.linspace(1300, 1920, 160); fs = slope_y(xs); m = fs <= top_ft
            if m.any():
                pts = [(x, yft(fy)) for x, fy in zip(xs[m], fs[m])]
                sheet = pts + [(x, yft(fy) + 26) for x, fy in zip(xs[m][::-1], fs[m][::-1])]
                d.polygon(sheet, fill=(220, 235, 240))
            xm = float(np.interp(top_ft, slope_y(xs), xs))
            d.line((xm, yft(top_ft), 1500, yft(top_ft)), fill=AMBER, width=3)
            label(d, (1490, yft(top_ft) - 34), f"{int(top_ft):,} FT", 64, AMBER, anchor="rs")
        # skyscraper silhouette for scale (Empire State Building, 1,454 ft to antenna tip)
        if t > t_sky:
            k = ease((t - t_sky) / 1.0); x0 = 980 + (1 - k) * -300
            esb = [(0, 0), (0, 1050), (14, 1050), (14, 1120), (26, 1120), (26, 1250), (34, 1250), (34, 1300), (38, 1300), (38, 1454),
                   (42, 1454), (42, 1300), (46, 1300), (46, 1250), (54, 1250), (54, 1120), (66, 1120), (66, 1050), (80, 1050), (80, 0)]
            d.polygon([(x0 + x * 1.0, yft(ft)) for x, ft in esb], fill=(200, 200, 205))
            label(d, (x0 + 40, yft(1454) - 18), "EMPIRE STATE BUILDING", 30, WHITE, anchor="ms")
            label(d, (x0 + 40, yft(1454) + 18), "1,454 FT", 30, MUTE, anchor="mt")
        if t > t_slide + 1.2:
            label(d, (60, 170), "40 MILLION CUBIC YARDS OF ROCK", 46, AMBER)
            label(d, (60, 222), "drops about 2,000 ft", 30, WHITE, AV)
        label(d, (60, 50), "GILBERT INLET  ·  CROSS-SECTION", 40, WHITE)
        label(d, (60, 98), "True vertical scale, horizontal compressed. Reconstruction", 24, MUTE, AV)
        label(d, (60, WL + 30), "SEA LEVEL", 26, MUTE)
        p.stdin.write(np.asarray(im).tobytes())
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    kind, out, sec = sys.argv[1], sys.argv[2], float(sys.argv[3])
    {"map": scene_map, "map2": scene_map2, "xsec": scene_xsec}[kind](out, sec)
    print("ok", out)
