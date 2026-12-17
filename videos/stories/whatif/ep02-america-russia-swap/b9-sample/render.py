"""ep02 What-if — B9 whiteboard sample (first ~22 s). Board 720x1280 logical, output 1080x1920."""
import math, json, sys, os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import b9_sketch_kit as K

FPS = 30
DUR = 22.7
BW, BH = 720, 1280
S = 2                     # board -> work image scale (1440x2560), downsized to 1080x1920
OUT = os.path.join(HERE, "frames")
os.makedirs(OUT, exist_ok=True)
AL = K._letters()


def text_paths(text, x, y, cap, center=False):
    paths, cur = [], 0.0
    for ch in text:
        strokes, adv = AL[ch]
        for st in strokes:
            if len(st) >= 2:
                paths.append([(px * cap + cur, py * cap) for px, py in st])
        cur += (adv + .015) * cap
    dx = x - (cur / 2 if center else 0)
    return [[(px + dx, py + y) for px, py in p] for p in paths], cur


def blob(cx, cy, rx, ry, seed, steps=48):
    pts = []
    for i in range(steps + 1):
        a = -1.7 + i / steps * math.pi * 2.02
        r = 1 + .11 * math.sin(3 * a + seed) + .06 * math.sin(5 * a + seed * 2) + .04 * math.sin(9 * a + seed)
        pts.append((cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r))
    return pts


class Pen(K.SerialPen):
    def label(self, gid, text, x, y, cap, dur, color=K.INK, center=True, role="label", width=None):
        sps, _ = text_paths(text, x, y, cap, center)
        lens = [max(1.5, sum(math.dist(p[i], p[i + 1]) for i in range(len(p) - 1))) for p in sps]
        tot = sum(lens); gap = 0.008
        avail = max(0.1, dur - gap * len(sps))
        for i, (sp, ln) in enumerate(zip(sps, lens)):
            self.add_path(gid, sp, max(0.012, avail * ln / tot), lift=gap, color=color, wobble=0.15,
                          role=role, width=width)


strokes = []
scenes = [(0, 0.0, 4.64), (1, 4.64, 14.36), (2, 14.36, DUR)]

# ---------------- Scene 0: hook — minus forty, eleven time zones ----------------
p = Pen(strokes, 0, 0.04)
p.label("hook", "-40", 360, 150, 120, 0.62, color=K.RED, width=7.5)
# thermometer (right)
tx, ty = 520, 380
p.add_path("thermo", [(tx - 18, ty + 250), (tx - 18, ty), *K.arc_pts(tx, ty, 18, 18, 180, 360, 10)[1:], (tx + 18, ty + 250)], 0.36, role="object")
p.add_path("thermo", K.make_circle(tx, ty + 278, 32, seed=3), 0.24, role="object")
p.add_path("thermo", [(tx, ty + 262), (tx, ty + 215)], 0.16, color=K.RED, width=9)
for i in range(6):
    yy = ty + 30 + i * 36
    p.add_path("thermo", [(tx + 26, yy), (tx + 42, yy)], 0.03, role="detail", lift=0.01)
# Earl, cold trucker (left)
ex, ey = 230, 430
p.advance_to(1.62)
p.add_path("earl", K.make_circle(ex, ey, 46, seed=5), 0.26)                              # head
p.add_path("earl", K.arc_pts(ex, ey - 8, 48, 44, 195, 345, 12), 0.14, role="object")     # cap dome
p.add_path("earl", [(ex - 50, ey - 14), (ex + 78, ey - 20)], 0.08, role="object")        # brim
p.add_path("earl", [(ex - 16, ey + 2), (ex - 16, ey + 10)], 0.03, role="detail", lift=0.01)
p.add_path("earl", [(ex + 16, ey + 2), (ex + 16, ey + 10)], 0.03, role="detail", lift=0.01)
p.add_path("earl", [(ex - 16, ey + 26), (ex - 8, ey + 21), (ex, ey + 27), (ex + 8, ey + 21), (ex + 16, ey + 26)], 0.08, role="detail")
p.add_path("earl", [(ex, ey + 46), (ex - 4, ey + 200)], 0.15)                            # body
p.add_path("earl", [(ex - 2, ey + 80), (ex - 40, ey + 120), (ex - 6, ey + 140)], 0.12)    # arms hugging
p.add_path("earl", [(ex - 2, ey + 80), (ex + 40, ey + 118), (ex + 8, ey + 138)], 0.12)
p.add_path("earl", [(ex - 4, ey + 200), (ex - 36, ey + 300)], 0.1)
p.add_path("earl", [(ex - 4, ey + 200), (ex + 30, ey + 300)], 0.1)
for k, (sx, sy) in enumerate([(ex - 74, ey + 90), (ex + 66, ey + 70)]):                  # shiver marks
    p.add_path("earl", [(sx, sy), (sx - 8, sy + 14), (sx, sy + 28)], 0.05, role="fine", lift=0.02)
# road with eleven ticks
p.advance_to(2.72)
road = [(60 + i * 30, 850 + 7 * math.sin(i * .7)) for i in range(21)]
p.add_path("road", road, 0.5, role="scenery")
for i in range(11):
    x = 80 + i * 56
    y = 850 + 7 * math.sin((x - 60) / 30 * .7)
    p.add_path("road", [(x, y - 16), (x, y + 16)], 0.026, role="detail", lift=0.012)
p.label("road", "11 time zones", 360, 900, 42, 0.62)

# ---------------- Scene 1: swap the labels (editor drag) ----------------
p = Pen(strokes, 1, 4.7)
p.add_path("home", blob(360, 300, 190, 120, 1.3), 0.72, role="contour")
p.add_path("big", blob(360, 740, 300, 215, 4.1), 0.9, role="contour")
p.label("lblUSA", "USA", 360, 278, 50, 0.4)
p.label("lblRU", "RUSSIA", 360, 660, 50, 0.55)
# midnight clock, top-right
p.advance_to(8.12)
p.add_path("clock", K.make_circle(620, 110, 46, seed=2), 0.28, role="object")
p.add_path("clock", [(620, 110), (620, 76)], 0.08, role="detail")
p.add_path("clock", [(620, 110), (626, 84)], 0.07, role="detail")
p.label("clock", "12", 620, 178, 26, 0.2)
# drags happen 9.0 -> 11.0 (pen paused)
p.advance_to(11.05)
# small truck in the big land
bx, by = 430, 850
p.add_path("truck", [(bx, by), (bx, by - 60), (bx + 110, by - 60), (bx + 110, by), (bx, by)], 0.22, role="object")
p.add_path("truck", [(bx + 110, by - 40), (bx + 150, by - 40), (bx + 166, by - 18), (bx + 166, by), (bx + 110, by)], 0.16, role="object")
p.add_path("truck", K.make_circle(bx + 28, by + 8, 13, seed=7), 0.08, role="detail")
p.add_path("truck", K.make_circle(bx + 136, by + 8, 13, seed=8), 0.08, role="detail")
# dashed copy of the home outline inside the big land -> "nearly twice as big"
p.advance_to(12.3)
hb = blob(300, 740, 190, 120, 1.3)
for i in range(0, len(hb) - 3, 4):
    p.add_path("dash", hb[i:i + 3], 0.035, color=K.GRAY, role="detail", lift=0.008)
p.label("twice", "nearly 2x", 470, 455, 48, 0.6, color=K.RED, width=5.5)

# ---------------- Scene 2: the routes ----------------
p = Pen(strokes, 2, 14.42)
y1, xa, xb = 330, 220, 500
p.add_path("route1", K.make_circle(xa, y1, 9, steps=14, seed=1), 0.08, role="object")
p.add_path("route1", [(xa + 10, y1), (xb - 10, y1 - 4)], 0.45, color=K.RED, width=6)
p.add_path("route1", K.make_circle(xb, y1 - 4, 9, steps=14, seed=2), 0.08, role="object")
p.label("route1", "NY", xa, y1 + 26, 30, 0.22)
p.label("route1", "LA", xb, y1 + 22, 30, 0.22)
p.advance_to(16.2)
p.label("route1", "2,800 mi", 360, y1 - 110, 54, 0.75)
p.advance_to(18.4)
y2, xc, xd = 760, 60, 660
p.add_path("route2", K.make_circle(xc, y2, 9, steps=14, seed=3), 0.08, role="object")
p.label("route2", "Moscow", xc + 70, y2 + 26, 30, 0.42)
rail = [(xc + 10 + i * 30, y2 + 6 * math.sin(i * .5)) for i in range(20)]
p.add_path("route2", rail, 0.75, role="contour", width=6)
for i in range(1, 19):
    x, yy = rail[i]
    p.add_path("route2", [(x, yy - 9), (x, yy + 9)], 0.012, role="fine", lift=0.004)
p.add_path("route2", K.make_circle(xd, y2 + 4, 9, steps=14, seed=4), 0.08, role="object")
p.label("route2", "Vladivostok", xd - 120, y2 + 26, 30, 0.5)
p.advance_to(20.3)
p.label("six", "6,000 mi", 360, y2 + 95, 66, 0.8, color=K.RED, width=6)

json.dump({"strokes": [{k: v for k, v in s.items() if k in ("id", "scene", "gid", "start", "end")} for s in strokes]},
          open(os.path.join(HERE, "strokes.json"), "w"))

# ---------------- editor drags: (gid, t_acquire, t_move0, t_move1, t_release, dx, dy) ----------------
DRAGS = [
    ("lblUSA", 9.0, 9.3, 9.95, 10.12, 0, 560),
    ("lblRU", 10.12, 10.35, 10.95, 11.05, 0, -380),
    ("route1", 21.15, 21.45, 22.15, 22.35, xc + 10 - xa, y2 - 75 - y1),
]


def bounds_of(gid):
    xs = [x for s in strokes if s["gid"] == gid for x, _ in s["pts"]]
    ys = [y for s in strokes if s["gid"] == gid for _, y in s["pts"]]
    return min(xs) - 12, min(ys) - 12, max(xs) - min(xs) + 24, max(ys) - min(ys) + 24


def offset(gid, t):
    for g, ta, m0, m1, tr, dx, dy in DRAGS:
        if g != gid:
            continue
        if t <= m0:
            return 0, 0
        u = K.ease_in_out((t - m0) / (m1 - m0))
        return dx * u, dy * u
    return 0, 0


def ui(t):
    for g, ta, m0, m1, tr, dx, dy in DRAGS:
        if ta <= t < tr:
            x, y, w, h = bounds_of(g)
            ox, oy = offset(g, t)
            box = (x + ox, y + oy, w, h)
            # cursor glides in during acquire, rides the box during the move
            gx, gy = box[0] + w * .55, box[1] + h * .55
            if t < m0:
                u = K.ease_in_out((t - ta) / (m0 - ta))
                cx, cy = K.lerp(gx + 120, gx, u), K.lerp(gy + 160, gy, u)
                return box if t > ta + (m0 - ta) * .6 else None, (cx, cy)
            return box, (gx, gy)
    return None, None


MOVABLE = {d[0] for d in DRAGS}
CAPS = [(0.0, 1.62, "It's minus forty,"), (1.62, 2.7, "and my route crosses"), (2.7, 4.64, "eleven time zones."),
        (4.64, 5.92, "What if America and Russia"), (5.92, 8.05, "swapped places?"),
        (8.05, 8.6, "At midnight,"), (8.6, 10.8, "the two countries trade maps."),
        (10.8, 12.25, "Earl, a trucker, wakes up"), (12.25, 14.36, "in a land nearly twice as big."),
        (14.36, 15.85, "His old coast to coast run"), (15.85, 16.95, "was about twenty-eight"), (16.95, 18.4, "hundred miles."),
        (18.4, 20.25, "Moscow to Vladivostok by rail"), (20.25, DUR, "is nearly six thousand.")]


def scene_at(t):
    for sid, a, b in scenes:
        if a <= t < b:
            return sid
    return scenes[-1][0]


def render(fi):
    t = fi / FPS
    sid = scene_at(t)
    img = Image.new("RGB", (BW * S, BH * S), K.CANVAS_BG)
    d = ImageDraw.Draw(img)
    for s in strokes:
        if s["scene"] != sid or t <= s["start"]:
            continue
        K.draw_stroke(d, s, t, offset=tuple(o * S for o in offset(s["gid"], t)) if s["gid"] in MOVABLE else (0, 0), ss=1, scale=S)
    box, cur = ui(t)
    if box:
        K.draw_handles(d, box, ss=S)
    if cur:
        K.draw_cursor(d, cur[0], cur[1], ss=S)
    img = img.resize((1080, 1920), Image.Resampling.LANCZOS)
    for a, b, txt in CAPS:
        if a <= t < b:
            K.paint_b9_caption(img, txt)
    img.save(os.path.join(OUT, f"f{fi:04d}.png"))


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which == "all":
        frames = range(int(DUR * FPS))
    else:
        frames = [int(float(x) * FPS) for x in which.split(",")]
    for fi in frames:
        render(fi)
    print("ok", len(list(frames)) if not isinstance(frames, range) else len(frames))
