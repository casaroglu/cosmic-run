"""Code-drawn collage pieces shared by the Chip Wars Part 1 Shorts and the long-form (generic, no logos, no real people).
Collected from the Short episodes; import after engine."""
import math
from engine import Image, ImageDraw, YEL, INK, BEIGE, np

def draw_quartz():
    """a cluster of clear quartz crystals (hexagonal prisms with pointed tips), grey shading for the halftone."""
    im = Image.new('RGBA', (360, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for cx, h, w, tilt, g in ((110, 230, 70, -0.35, 215), (250, 210, 64, 0.3, 200), (180, 290, 84, 0.0, 235), (300, 150, 48, 0.55, 190), (60, 160, 50, -0.6, 205)):
        base = (cx, 320); dx, dy = math.sin(tilt), -math.cos(tilt)
        top = (base[0] + dx * h, base[1] + dy * h); px, py = -dy, dx
        body = [(base[0] - px * w / 2, base[1] - py * w / 2), (top[0] - px * w / 2, top[1] - py * w / 2), (top[0] + dx * w * 0.6, top[1] + dy * w * 0.6),
                (top[0] + px * w / 2, top[1] + py * w / 2), (base[0] + px * w / 2, base[1] + py * w / 2)]
        d.polygon(body, fill=(g, g, g, 255), outline=(80, 80, 80, 255), width=3)
        d.line([(base[0], base[1]), (top[0] + dx * w * 0.6, top[1] + dy * w * 0.6)], fill=(150, 150, 150, 255), width=3)
        d.line([(top[0] - px * w / 2, top[1] - py * w / 2), (top[0] + px * w / 2, top[1] + py * w / 2)], fill=(120, 120, 120, 255), width=2)
    d.ellipse((20, 300, 340, 330), fill=(120, 120, 120, 255))
    return im

def draw_crucible():
    """a fused-quartz crucible (bowl) on a heater; the melt is drawn separately in yellow."""
    im = Image.new('RGBA', (420, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((30, 150, 390, 290), fill=(90, 90, 90, 255))
    for x in range(50, 380, 40): d.line((x, 170, x, 280), fill=(60, 60, 60, 255), width=6)
    d.pieslice((40, -60, 380, 250), 0, 180, fill=(225, 225, 225, 255), outline=(70, 70, 70, 255), width=5)
    d.ellipse((40, 40, 380, 110), fill=(200, 200, 200, 255), outline=(70, 70, 70, 255), width=5)
    d.ellipse((60, 52, 360, 98), fill=(30, 30, 30, 255))
    return im

def draw_melt():
    im = Image.new('RGBA', (310, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((5, 5, 305, 55), fill=YEL + (255,), outline=INK + (255,), width=4)
    for x in (60, 120, 190, 250): d.arc((x - 18, 18, x + 18, 42), 200, 340, fill=INK + (255,), width=3)
    return im

def draw_ingot():
    """a single-crystal silicon ingot: a long cylinder with a cone at the top and a thin seed rod."""
    im = Image.new('RGBA', (170, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((80, 0, 90, 70), fill=(80, 80, 80, 255))
    d.polygon([(85, 60), (20, 150), (150, 150)], fill=(150, 150, 150, 255), outline=(70, 70, 70, 255))
    d.rectangle((20, 150, 150, 480), fill=(170, 170, 170, 255), outline=(70, 70, 70, 255), width=3)
    d.rectangle((36, 160, 62, 470), fill=(230, 230, 230, 255))
    d.ellipse((20, 462, 150, 500), fill=(120, 120, 120, 255), outline=(70, 70, 70, 255), width=3)
    return im

def draw_cart():
    """a generic mine cart full of white quartz."""
    im = Image.new('RGBA', (300, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x, y in ((40, 60), (90, 30), (150, 45), (210, 25), (250, 60), (120, 70), (190, 70)): d.ellipse((x - 38, y - 30, x + 38, y + 30), fill=(235, 235, 235, 255), outline=(110, 110, 110, 255), width=3)
    d.polygon([(10, 80), (290, 80), (260, 190), (40, 190)], fill=(100, 100, 100, 255), outline=(50, 50, 50, 255))
    for x in (70, 150, 230): d.line((x, 90, x - 5, 180), fill=(70, 70, 70, 255), width=4)
    for cx in (85, 215): d.ellipse((cx - 30, 170, cx + 30, 230), fill=(60, 60, 60, 255)); d.ellipse((cx - 10, 190, cx + 10, 210), fill=(160, 160, 160, 255))
    return im

def draw_storm():
    """a hurricane symbol on paper: yellow disc with ink spiral arms."""
    s = 300; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = s / 2
    for arm in (0, math.pi):
        pts = [(c + (12 + t * 26) * math.cos(arm + t), c + (12 + t * 26) * math.sin(arm + t)) for t in np.linspace(0, 4.6, 60)]
        d.line(pts, fill=INK + (255,), width=16, joint='curve')
    d.ellipse((c - 44, c - 44, c + 44, c + 44), fill=YEL + (255,), outline=INK + (255,), width=6)
    d.ellipse((c - 14, c - 14, c + 14, c + 14), fill=BEIGE + (255,), outline=INK + (255,), width=4)
    return im

def draw_laptop():
    im = Image.new('RGBA', (300, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 0, 260, 150), 10, fill=(60, 60, 60, 255)); d.rectangle((52, 12, 248, 138), fill=(210, 210, 210, 255))
    for r in range(3):
        d.rectangle((70, 30 + r * 34, 230 - r * 30, 46 + r * 34), fill=(150, 150, 150, 255))
    d.polygon([(10, 200), (290, 200), (262, 150), (38, 150)], fill=(120, 120, 120, 255), outline=(60, 60, 60, 255))
    d.rectangle((10, 200, 290, 214), fill=(90, 90, 90, 255))
    return im

def draw_cylinder():
    """a tall industrial gas cylinder with a valve and a blank paper label band."""
    im = Image.new('RGBA', (150, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((58, 0, 92, 40), fill=(70, 70, 70, 255)); d.rectangle((40, 14, 110, 30), fill=(90, 90, 90, 255))
    d.ellipse((15, 40, 135, 120), fill=(185, 185, 185, 255), outline=(70, 70, 70, 255), width=4)
    d.rectangle((15, 80, 135, 400), fill=(185, 185, 185, 255)); d.line((15, 80, 15, 400), fill=(70, 70, 70, 255), width=4); d.line((135, 80, 135, 400), fill=(70, 70, 70, 255), width=4)
    d.ellipse((15, 380, 135, 420), fill=(150, 150, 150, 255), outline=(70, 70, 70, 255), width=4)
    d.rectangle((30, 90, 52, 390), fill=(232, 232, 232, 255))
    d.rectangle((15, 220, 135, 280), fill=(110, 110, 110, 255))
    return im

def draw_factory():
    """a generic industrial gas plant: a hall, two chimneys, a column and round tanks."""
    im = Image.new('RGBA', (300, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((20, 110, 200, 220), fill=(170, 170, 170, 255), outline=(70, 70, 70, 255), width=3)
    d.polygon([(20, 110), (65, 80), (110, 110), (155, 80), (200, 110)], fill=(130, 130, 130, 255), outline=(70, 70, 70, 255))
    for x in (50, 90): d.rectangle((x, 20, x + 18, 90), fill=(100, 100, 100, 255))
    d.rectangle((215, 30, 245, 220), fill=(140, 140, 140, 255), outline=(70, 70, 70, 255), width=3)
    for cx in (270,): d.ellipse((cx - 26, 150, cx + 26, 202), fill=(200, 200, 200, 255), outline=(70, 70, 70, 255), width=3)
    for x in range(40, 190, 34): d.rectangle((x, 150, x + 18, 175), fill=(90, 90, 90, 255))
    return im

def draw_blueprint():
    """a chip design drawing on cream paper: engraved line art of a floorplan (cores, cache, I/O), no text, no halftone."""
    im = Image.new('RGBA', (440, 340), BEIGE + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((10, 10, 429, 329), outline=INK + (255,), width=3); d.rectangle((18, 18, 421, 321), outline=INK + (255,), width=1)
    d.rectangle((60, 50, 380, 290), outline=INK + (255,), width=4)
    for i in range(4):
        x = 80 + i * 72; d.rectangle((x, 70, x + 56, 150), outline=INK + (255,), width=3)
        for k in range(3): d.line((x + 8, 86 + k * 20, x + 48, 86 + k * 20), fill=INK + (255,), width=1)
    d.rectangle((80, 170, 360, 230), outline=INK + (255,), width=3)
    for x in range(92, 352, 14): d.line((x, 176, x, 224), fill=INK + (255,), width=1)
    for x in (80, 180, 280): d.rectangle((x, 244, x + 80, 274), outline=INK + (255,), width=2)
    for k in range(9):
        d.line((60 + k * 40, 290, 60 + k * 40, 310), fill=INK + (255,), width=3); d.line((60 + k * 40, 30, 60 + k * 40, 50), fill=INK + (255,), width=3)
    return im

def draw_key():
    im = Image.new('RGBA', (420, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((10, 30, 150, 170), fill=(170, 170, 170, 255), outline=(70, 70, 70, 255), width=5); d.ellipse((50, 70, 110, 130), fill=(0, 0, 0, 0), outline=(70, 70, 70, 255), width=5)
    d.ellipse((52, 72, 108, 128), fill=(0, 0, 0, 0))
    d.rectangle((140, 84, 400, 116), fill=(170, 170, 170, 255), outline=(70, 70, 70, 255), width=4)
    for x, h in ((300, 50), (345, 34), (380, 56)): d.rectangle((x, 116, x + 26, 116 + h), fill=(170, 170, 170, 255), outline=(70, 70, 70, 255), width=4)
    d.rectangle((150, 90, 390, 98), fill=(230, 230, 230, 255))
    return im

def draw_gavel():
    im = Image.new('RGBA', (380, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(150, 120), (170, 100), (360, 270), (340, 290)], fill=(120, 120, 120, 255), outline=(60, 60, 60, 255))
    d.polygon([(60, 70), (170, -10), (240, 80), (130, 160)], fill=(160, 160, 160, 255), outline=(60, 60, 60, 255))
    d.polygon([(40, 90), (70, 66), (140, 160), (110, 184)], fill=(110, 110, 110, 255), outline=(60, 60, 60, 255))
    d.polygon([(230, 70), (260, 46), (330, 140), (300, 164)], fill=(110, 110, 110, 255), outline=(60, 60, 60, 255))
    d.rounded_rectangle((20, 250, 260, 292), 12, fill=(90, 90, 90, 255))
    return im

def draw_coin():
    im = Image.new('RGBA', (110, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((4, 4, 106, 106), fill=YEL + (255,), outline=INK + (255,), width=5); d.ellipse((22, 22, 88, 88), outline=INK + (255,), width=3)
    return im

def draw_fab():
    """a generic chip factory: long low cleanroom hall, a support block, tanks and vents."""
    im = Image.new('RGBA', (460, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((20, 100, 380, 230), fill=(205, 205, 205, 255), outline=(70, 70, 70, 255), width=4)
    d.rectangle((20, 80, 380, 104), fill=(150, 150, 150, 255))
    for x in range(40, 370, 46): d.rectangle((x, 130, x + 28, 150), fill=(110, 110, 110, 255))
    d.rectangle((300, 30, 360, 82), fill=(130, 130, 130, 255)); d.rectangle((60, 50, 130, 82), fill=(130, 130, 130, 255))
    for cx in (410, 440): d.ellipse((cx - 22, 150, cx + 22, 230), fill=(175, 175, 175, 255), outline=(70, 70, 70, 255), width=3)
    d.rectangle((0, 228, 460, 240), fill=(90, 90, 90, 255))
    return im

def draw_shield():
    """a yellow paper shield with an ink outline and a chip drawn on it."""
    im = Image.new('RGBA', (300, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(20, 30), (150, 4), (280, 30), (276, 170)] + [(150 + 126 * math.cos(t), 170 + 160 * math.sin(t)) for t in np.linspace(0, math.pi, 20)] + [(24, 170)]
    d.polygon(pts, fill=YEL + (255,), outline=INK + (255,), width=6)
    d.rectangle((100, 110, 200, 210), outline=INK + (255,), width=6)
    for k in range(4):
        for x0, y0, x1, y1 in ((108 + k * 25, 98, 108 + k * 25, 110), (108 + k * 25, 210, 108 + k * 25, 222), (88, 118 + k * 25, 100, 118 + k * 25), (200, 118 + k * 25, 212, 118 + k * 25)):
            d.line((x0, y0, x1, y1), fill=INK + (255,), width=5)
    return im
def draw_steelmill():
    """a generic Soviet-era steel works: a blast furnace, a chimney and a tall air-separation column."""
    im = Image.new('RGBA', (420, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(60, 320), (90, 120), (150, 120), (180, 320)], fill=(120, 120, 120, 255), outline=(60, 60, 60, 255))
    d.rectangle((95, 70, 145, 122), fill=(150, 150, 150, 255), outline=(60, 60, 60, 255), width=3)
    d.line((120, 70, 200, 20), fill=(80, 80, 80, 255), width=10); d.rectangle((190, 10, 230, 320), fill=(100, 100, 100, 255))
    d.rectangle((280, 40, 330, 320), fill=(200, 200, 200, 255), outline=(60, 60, 60, 255), width=4)
    for y in range(70, 310, 40): d.line((280, y, 330, y), fill=(120, 120, 120, 255), width=3)
    d.ellipse((345, 230, 405, 320), fill=(175, 175, 175, 255), outline=(60, 60, 60, 255), width=3)
    d.rectangle((10, 300, 415, 326), fill=(80, 80, 80, 255))
    return im

def draw_reticle():
    """a photomask (the 'stencil'): a square glass plate with a circuit pattern, line art on cream paper."""
    im = Image.new('RGBA', (300, 300), BEIGE + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((6, 6, 293, 293), outline=INK + (255,), width=4); d.rectangle((40, 40, 260, 260), outline=INK + (255,), width=3)
    for y in range(60, 250, 24): d.line((55, y, 245 - (y % 48), y), fill=INK + (255,), width=3)
    for x in (90, 150, 210): d.line((x, 55, x, 245), fill=INK + (255,), width=2)
    return im

# ---- Part 2 pieces
def draw_radar():
    """a generic air-defence radar truck: a flat panel array on a mast and a truck chassis."""
    im = Image.new('RGBA', (360, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(110, 20), (270, 50), (260, 200), (100, 170)], fill=(170, 170, 170, 255), outline=(60, 60, 60, 255))
    for k in range(1, 6): d.line((110 + k * 27, 25 + k * 5, 102 + k * 27, 172 + k * 5), fill=(110, 110, 110, 255), width=2)
    for k in range(1, 5): d.line((106, 20 + k * 30, 268, 50 + k * 30), fill=(110, 110, 110, 255), width=2)
    d.rectangle((175, 180, 195, 250), fill=(90, 90, 90, 255))
    d.rectangle((40, 240, 330, 290), fill=(120, 120, 120, 255), outline=(60, 60, 60, 255), width=3); d.rectangle((260, 210, 330, 245), fill=(140, 140, 140, 255))
    for cx in (80, 150, 290): d.ellipse((cx - 26, 270, cx + 26, 322), fill=(60, 60, 60, 255)); d.ellipse((cx - 9, 287, cx + 9, 305), fill=(170, 170, 170, 255))
    return im

def draw_fibre():
    """a cable drum with fibre-optic cable unspooling, ending in glowing strands."""
    im = Image.new('RGBA', (380, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((20, 40, 220, 260), fill=(150, 150, 150, 255), outline=(60, 60, 60, 255), width=4)
    for r in (80, 60, 40): d.ellipse((120 - r, 150 - r, 120 + r, 150 + r), outline=(90, 90, 90, 255), width=5)
    d.ellipse((105, 135, 135, 165), fill=(60, 60, 60, 255))
    d.line([(190, 110), (260, 120), (320, 150), (350, 180)], fill=(60, 60, 60, 255), width=14, joint='curve')
    for a in (-0.5, -0.2, 0.1, 0.4): d.line((350, 180, 350 + 26 * math.cos(a), 180 + 26 * math.sin(a)), fill=(230, 230, 230, 255), width=3)
    return im

def draw_magnets():
    """a stack of small round rare-earth magnets and one block magnet."""
    im = Image.new('RGBA', (300, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(5):
        y = 200 - k * 30; d.ellipse((30, y - 12, 170, y + 26), fill=(130, 130, 130, 255), outline=(60, 60, 60, 255), width=3)
        d.ellipse((30, y - 26, 170, y + 12), fill=(210, 210, 210, 255), outline=(60, 60, 60, 255), width=3)
    d.polygon([(190, 150), (280, 130), (290, 190), (200, 215)], fill=(180, 180, 180, 255), outline=(60, 60, 60, 255))
    d.polygon([(190, 150), (280, 130), (270, 110), (182, 130)], fill=(225, 225, 225, 255), outline=(60, 60, 60, 255))
    return im

def draw_car():
    """a generic sedan silhouette, shaded grey."""
    im = Image.new('RGBA', (400, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(20, 130), (40, 95), (120, 85), (170, 40), (280, 40), (330, 85), (380, 95), (390, 140), (20, 150)], fill=(170, 170, 170, 255), outline=(60, 60, 60, 255))
    d.polygon([(180, 50), (240, 50), (240, 85), (140, 85)], fill=(220, 220, 220, 255)); d.polygon([(250, 50), (275, 50), (315, 85), (250, 85)], fill=(220, 220, 220, 255))
    for cx in (100, 310): d.ellipse((cx - 36, 115, cx + 36, 187), fill=(50, 50, 50, 255)); d.ellipse((cx - 14, 137, cx + 14, 165), fill=(170, 170, 170, 255))
    return im

def draw_server():
    """a generic AI server rack: a tall cabinet with stacked server trays."""
    im = Image.new('RGBA', (200, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((10, 10, 190, 370), fill=(70, 70, 70, 255), outline=(40, 40, 40, 255), width=4)
    for k in range(8):
        y = 26 + k * 42; d.rectangle((24, y, 176, y + 32), fill=(170, 170, 170, 255), outline=(90, 90, 90, 255), width=2)
        for x in range(34, 120, 14): d.line((x, y + 8, x, y + 24), fill=(110, 110, 110, 255), width=2)
        d.ellipse((150, y + 11, 160, y + 21), fill=(240, 240, 240, 255))
    return im

def draw_box():
    """a plain cardboard shipping box with a blank paper label area."""
    im = Image.new('RGBA', (300, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(20, 70), (200, 70), (200, 230), (20, 230)], fill=(175, 175, 175, 255), outline=(70, 70, 70, 255))
    d.polygon([(20, 70), (90, 20), (280, 20), (200, 70)], fill=(210, 210, 210, 255), outline=(70, 70, 70, 255))
    d.polygon([(200, 70), (280, 20), (280, 180), (200, 230)], fill=(130, 130, 130, 255), outline=(70, 70, 70, 255))
    d.rectangle((100, 20, 120, 70), fill=(150, 150, 150, 255)); d.rectangle((40, 120, 180, 190), fill=(235, 235, 235, 255), outline=(90, 90, 90, 255), width=2)
    return im

def draw_downchart():
    """a stock chart on cream paper, the line crashing down (ink line art, no text)."""
    im = Image.new('RGBA', (360, 260), BEIGE + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((6, 6, 353, 253), outline=INK + (255,), width=4)
    for y in range(50, 230, 40): d.line((30, y, 330, y), fill=INK + (90,), width=1)
    pts = [(30, 90), (80, 70), (120, 85), (170, 60), (210, 70), (240, 65), (262, 200), (300, 190), (330, 205)]
    d.line(pts, fill=INK + (255,), width=7, joint='curve')
    return im

# ---- Part 3 pieces
def draw_booth():
    """a generic diner booth: two padded benches and a table with two coffee cups (no brand)."""
    im = Image.new('RGBA', (420, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x in (20, 300):
        d.rounded_rectangle((x, 40, x + 100, 280), 24, fill=(150, 150, 150, 255), outline=(60, 60, 60, 255), width=4)
        for y in range(70, 260, 40): d.line((x + 14, y, x + 86, y), fill=(110, 110, 110, 255), width=3)
    d.rectangle((110, 140, 310, 165), fill=(210, 210, 210, 255), outline=(60, 60, 60, 255), width=3)
    d.rectangle((200, 165, 220, 280), fill=(90, 90, 90, 255))
    for cx in (160, 260):
        d.rectangle((cx - 18, 108, cx + 18, 140), fill=(240, 240, 240, 255), outline=(60, 60, 60, 255), width=3)
        d.arc((cx + 10, 112, cx + 32, 132), 270, 90, fill=(60, 60, 60, 255), width=3)
    return im

def draw_gpu():
    """a generic gaming graphics card: board, two fans, bracket."""
    im = Image.new('RGBA', (440, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((20, 30, 410, 160), fill=(80, 80, 80, 255), outline=(40, 40, 40, 255), width=4)
    for cx in (130, 300):
        d.ellipse((cx - 58, 37, cx + 58, 153), fill=(140, 140, 140, 255), outline=(40, 40, 40, 255), width=4)
        for k in range(7):
            a = k * 2 * math.pi / 7; d.line((cx, 95, cx + 50 * math.cos(a), 95 + 50 * math.sin(a)), fill=(70, 70, 70, 255), width=6)
        d.ellipse((cx - 14, 81, cx + 14, 109), fill=(60, 60, 60, 255))
    d.rectangle((410, 20, 428, 170), fill=(170, 170, 170, 255)); d.rectangle((60, 160, 300, 178), fill=(200, 200, 200, 255))
    return im

def draw_tower():
    """a nuclear cooling tower with a steam cloud."""
    im = Image.new('RGBA', (300, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(60, 350), (95, 200), (80, 120), (220, 120), (205, 200), (240, 350)], fill=(185, 185, 185, 255), outline=(60, 60, 60, 255))
    for y in (230, 280, 320): d.line((80 + (350 - y) * 0.1, y, 220 - (350 - y) * 0.1, y), fill=(140, 140, 140, 255), width=3)
    for x, y, r in ((120, 90, 40), (170, 70, 50), (215, 95, 38), (150, 40, 34)): d.ellipse((x - r, y - r, x + r, y + r), fill=(235, 235, 235, 255), outline=(150, 150, 150, 255), width=2)
    return im

def draw_pylon():
    """a high-voltage transmission pylon."""
    im = Image.new('RGBA', (260, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = (70, 70, 70, 255)
    d.line((130, 10, 60, 370), fill=c, width=6); d.line((130, 10, 200, 370), fill=c, width=6)
    for y, w in ((80, 120), (150, 110)): d.line((130 - w, y, 130 + w, y), fill=c, width=6)
    for y in range(60, 360, 45):
        xl, xr = 130 - (y - 10) * 70 / 360, 130 + (y - 10) * 70 / 360; d.line((xl, y, xr, y + 40), fill=c, width=3); d.line((xr, y, xl, y + 40), fill=c, width=3)
    for x in (10, 30, 230, 250): d.line((x, 80, x, 100), fill=c, width=4)
    return im

def draw_turbine():
    """a generic trailer-mounted gas turbine with an exhaust stack and smoke."""
    im = Image.new('RGBA', (420, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((20, 150, 380, 250), fill=(150, 150, 150, 255), outline=(60, 60, 60, 255), width=4)
    for x in range(40, 370, 30): d.line((x, 160, x, 240), fill=(110, 110, 110, 255), width=3)
    d.rectangle((300, 60, 350, 150), fill=(120, 120, 120, 255), outline=(60, 60, 60, 255), width=3)
    for x, y, r in ((325, 40, 26), (345, 14, 20), (300, 24, 18)): d.ellipse((x - r, y - r, x + r, y + r), fill=(90, 90, 90, 255))
    for cx in (70, 140, 320): d.ellipse((cx - 26, 236, cx + 26, 288), fill=(50, 50, 50, 255)); d.ellipse((cx - 9, 253, cx + 9, 271), fill=(170, 170, 170, 255))
    return im

def draw_ship():
    """a generic cargo ship listing, with an anchor chain hanging down."""
    im = Image.new('RGBA', (440, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(10, 120), (420, 100), (380, 190), (40, 200)], fill=(120, 120, 120, 255), outline=(50, 50, 50, 255))
    for k in range(4): d.rectangle((90 + k * 60, 60 - (k % 2) * 10, 140 + k * 60, 115), fill=(175 - k * 15, 175 - k * 15, 175 - k * 15, 255), outline=(60, 60, 60, 255), width=2)
    d.rectangle((330, 40, 380, 105), fill=(200, 200, 200, 255), outline=(60, 60, 60, 255), width=3)
    for k in range(7): d.ellipse((60 - 5, 200 + k * 12, 60 + 5, 210 + k * 12), outline=(60, 60, 60, 255), width=3)
    d.line((60, 286, 60, 296), fill=(60, 60, 60, 255), width=5); d.arc((36, 272, 84, 298), 0, 180, fill=(60, 60, 60, 255), width=6)
    return im

def draw_cable():
    """a cut-away of a submarine cable: armour wires, sheath, glass fibre core."""
    s = 300; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = s / 2
    d.ellipse((10, 10, s - 10, s - 10), fill=(70, 70, 70, 255))
    for k in range(18):
        a = k * 2 * math.pi / 18; x, y = c + 112 * math.cos(a), c + 112 * math.sin(a); d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=(170, 170, 170, 255), outline=(60, 60, 60, 255), width=2)
    d.ellipse((c - 86, c - 86, c + 86, c + 86), fill=(200, 200, 200, 255), outline=(60, 60, 60, 255), width=3)
    d.ellipse((c - 52, c - 52, c + 52, c + 52), fill=(130, 130, 130, 255))
    for k in range(6):
        a = k * 2 * math.pi / 6; x, y = c + 24 * math.cos(a), c + 24 * math.sin(a); d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(245, 245, 245, 255))
    return im

def draw_bell():
    """a generic opening bell on a stand (stock exchange), no logo."""
    im = Image.new('RGBA', (300, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.pieslice((50, 40, 250, 280), 180, 360, fill=(170, 170, 170, 255), outline=(60, 60, 60, 255), width=4)
    d.rectangle((50, 155, 250, 200), fill=(170, 170, 170, 255), outline=(60, 60, 60, 255), width=4); d.ellipse((130, 195, 170, 235), fill=(90, 90, 90, 255))
    d.rectangle((140, 10, 160, 45), fill=(90, 90, 90, 255)); d.rectangle((20, 280, 280, 310), fill=(100, 100, 100, 255))
    d.line((40, 280, 90, 200), fill=(100, 100, 100, 255), width=8); d.line((260, 280, 210, 200), fill=(100, 100, 100, 255), width=8)
    return im

# ---- VS format pieces (Europe VS East Asia), generic, no logos, no real people
def _g(v): return (v, v, v, 255)
def draw_paperstack():
    im = Image.new('RGBA', (300, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(5):
        o = k * 9; d.polygon([(30 + o, 90 - o), (230 + o, 60 - o), (270 + o, 160 - o), (70 + o, 190 - o)], fill=_g(240 - k * 6), outline=_g(90))
    for k in range(4): d.line((110, 120 + k * 14, 220, 104 + k * 14), fill=_g(150), width=3)
    return im
def draw_glasses():
    im = Image.new('RGBA', (340, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for cx in (85, 255):
        d.ellipse((cx - 70, 30, cx + 70, 140), fill=(230, 230, 230, 255), outline=_g(50), width=9)
        d.arc((cx - 45, 50, cx + 10, 90), 200, 280, fill=(255, 255, 255, 255), width=6)
    d.arc((140, 40, 200, 100), 200, 340, fill=_g(50), width=9)
    return im
def draw_press():
    im = Image.new('RGBA', (300, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x in (40, 240): d.rectangle((x, 20, x + 24, 330), fill=_g(110), outline=_g(50), width=3)
    d.rectangle((30, 20, 274, 60), fill=_g(140), outline=_g(50), width=3); d.rectangle((140, 60, 164, 170), fill=_g(90))
    d.line((60, 110, 244, 120), fill=_g(60), width=10); d.rectangle((90, 170, 214, 200), fill=_g(170), outline=_g(50), width=3)
    d.rectangle((30, 230, 274, 260), fill=_g(130), outline=_g(50), width=3); d.rectangle((70, 210, 234, 232), fill=_g(235))
    return im
def draw_type():
    im = Image.new('RGBA', (320, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for r in range(3):
        for c in range(4):
            x, y = 20 + c * 74 + r * 6, 40 + r * 66
            d.rectangle((x, y, x + 62, y + 56), fill=_g(170 - (r + c) % 2 * 25), outline=_g(50), width=3)
            d.rectangle((x + 16, y + 12, x + 46, y + 42), outline=_g(40), width=4); d.line((x + 16, y + 27, x + 46, y + 27), fill=_g(40), width=4)
    return im
def draw_beamengine():
    im = Image.new('RGBA', (400, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((150, 120, 250, 310), fill=_g(150), outline=_g(50), width=4)
    for y in range(140, 300, 24): d.line((150, y, 250, y), fill=_g(110), width=2)
    d.polygon([(20, 70), (380, 40), (380, 62), (20, 92)], fill=_g(100), outline=_g(40)); d.ellipse((188, 44, 212, 68), fill=_g(60))
    d.rectangle((40, 90, 70, 300), fill=_g(170), outline=_g(50), width=3); d.rectangle((330, 60, 350, 300), fill=_g(120))
    d.ellipse((260, 210, 330, 300), fill=_g(200), outline=_g(50), width=3); d.rectangle((10, 300, 390, 318), fill=_g(80))
    for x, y, r in ((300, 190, 22), (320, 160, 18), (290, 135, 14)): d.ellipse((x - r, y - r, x + r, y + r), fill=_g(230), outline=_g(170))
    return im
def draw_cannon():
    im = Image.new('RGBA', (380, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(40, 80), (300, 50), (330, 60), (330, 120), (300, 130), (40, 140)], fill=_g(110), outline=_g(40))
    d.ellipse((20, 75, 70, 145), fill=_g(90), outline=_g(40), width=3); d.ellipse((310, 55, 350, 125), fill=_g(40))
    for cx in (120, 230): d.ellipse((cx - 50, 120, cx + 50, 220), fill=_g(140), outline=_g(40), width=5); d.ellipse((cx - 12, 158, cx + 12, 182), fill=_g(60))
    return im
def draw_rocket():
    im = Image.new('RGBA', (200, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((96, 120, 104, 370), fill=_g(120)); d.rectangle((70, 60, 130, 190), fill=YEL + (255,), outline=INK + (255,), width=4)
    d.polygon([(70, 60), (100, 10), (130, 60)], fill=_g(200), outline=INK + (255,))
    for y in (90, 130, 160): d.line((70, y, 130, y), fill=INK + (255,), width=3)
    for a in (-0.6, -0.2, 0.2, 0.6): d.line((100, 190, 100 + 70 * math.sin(a), 190 + 70 * math.cos(a)), fill=INK + (255,), width=5)
    return im
def draw_telescope():
    im = Image.new('RGBA', (420, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, (w, g) in enumerate(((50, 150), (40, 120), (30, 170))):
        x0 = 40 + k * 110; d.polygon([(x0, 150 - w + k * -18), (x0 + 120, 150 - w - (k + 1) * 18), (x0 + 120, 150 + w - (k + 1) * 18), (x0, 150 + w - k * 18)], fill=_g(g), outline=_g(40))
    d.line((180, 150, 120, 290), fill=_g(70), width=8); d.line((180, 150, 240, 290), fill=_g(70), width=8); d.line((180, 150, 180, 290), fill=_g(70), width=8)
    return im
def draw_compassrose():
    s = 300; im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = s / 2
    d.ellipse((10, 10, s - 10, s - 10), fill=_g(215), outline=_g(50), width=8); d.ellipse((40, 40, s - 40, s - 40), outline=_g(120), width=3)
    d.polygon([(c, 30), (c + 22, c), (c, c - 6), (c - 22, c)], fill=(200, 60, 50, 255), outline=_g(40))
    d.polygon([(c, s - 30), (c + 22, c), (c, c + 6), (c - 22, c)], fill=_g(240), outline=_g(40)); d.ellipse((c - 10, c - 10, c + 10, c + 10), fill=_g(50))
    return im
def draw_loco():
    im = Image.new('RGBA', (440, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((40, 90, 300, 190), fill=_g(110), outline=_g(40), width=4); d.rectangle((300, 50, 420, 190), fill=_g(150), outline=_g(40), width=4)
    d.rectangle((70, 30, 110, 90), fill=_g(80)); d.rectangle((330, 70, 390, 120), fill=_g(230))
    for cx, r in ((90, 40), (200, 40), (360, 32)): d.ellipse((cx - r, 190 - r + 30, cx + r, 190 + r + 30), fill=_g(60), outline=_g(30), width=4); d.ellipse((cx - 10, 210, cx + 10, 230), fill=_g(170))
    for x, y, r in ((90, 18, 22), (120, -2, 18)): d.ellipse((x - r, y - r + 20, x + r, y + r + 20), fill=_g(230), outline=_g(160))
    return im
def draw_banknote():
    im = Image.new('RGBA', (380, 220), BEIGE + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((6, 6, 373, 213), outline=INK + (255,), width=6); d.rectangle((24, 24, 355, 195), outline=INK + (255,), width=2)
    d.ellipse((140, 60, 240, 160), outline=INK + (255,), width=4); d.rectangle((170, 90, 210, 130), outline=INK + (255,), width=3)
    for y in (60, 90, 120, 150): d.line((40, y, 110, y), fill=INK + (255,), width=3); d.line((270, y, 340, y), fill=INK + (255,), width=3)
    return im
def draw_noodlebowl():
    im = Image.new('RGBA', (360, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.pieslice((30, 60, 330, 300), 0, 180, fill=_g(200), outline=_g(50), width=5); d.ellipse((30, 120, 330, 200), fill=_g(235), outline=_g(50), width=5)
    for k in range(9): d.arc((70 + k * 22, 60, 130 + k * 22, 200), 200, 340, fill=(230, 200, 120, 255), width=5)
    d.line((230, 20, 300, 170), fill=_g(90), width=8); d.line((260, 14, 320, 165), fill=_g(90), width=8)
    return im
def draw_pastaplate():
    im = Image.new('RGBA', (360, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((20, 150, 340, 270), fill=_g(235), outline=_g(50), width=5); d.ellipse((70, 165, 290, 250), fill=_g(215))
    for k in range(10): d.arc((90 + (k % 5) * 25, 160 + (k // 5) * 20, 190 + (k % 5) * 25, 240 + (k // 5) * 10), 0, 300, fill=(230, 200, 120, 255), width=5)
    d.line((250, 30, 200, 190), fill=_g(90), width=8)
    for k in range(4): d.line((255 + k * 8 - 12, 10, 252 + k * 8 - 12, 45), fill=_g(90), width=4)
    return im
def draw_vase():
    im = Image.new('RGBA', (220, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(80, 10), (140, 10), (135, 60), (190, 150), (195, 250), (150, 345), (70, 345), (25, 250), (30, 150), (85, 60)]
    d.polygon(pts, fill=(240, 240, 240, 255), outline=_g(50))
    for y in (90, 300): d.line((50 if y > 200 else 90, y, 170 if y > 200 else 130, y), fill=(60, 90, 150, 255), width=6)
    for k in range(3): d.arc((60 + k * 30, 160, 120 + k * 30, 240), 180, 360, fill=(60, 90, 150, 255), width=5)
    return im
def draw_crown():
    im = Image.new('RGBA', (300, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(30, 190), (20, 50), (90, 120), (150, 30), (210, 120), (280, 50), (270, 190)], fill=YEL + (255,), outline=INK + (255,))
    d.rectangle((30, 170, 270, 205), fill=YEL + (255,), outline=INK + (255,), width=4)
    for x in (20, 150, 280): d.ellipse((x - 14, 16 + (0 if x == 150 else 20), x + 14, 44 + (0 if x == 150 else 20)), fill=(200, 60, 50, 255), outline=INK + (255,))
    return im
def draw_wallseg():
    im = Image.new('RGBA', (420, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(10, 200), (10, 110), (410, 70), (410, 160)], fill=_g(160), outline=_g(50))
    for k in range(10):
        x = 10 + k * 40; y = 110 - k * 4; d.rectangle((x, y - 22, x + 22, y), fill=_g(140), outline=_g(50), width=2)
    for k in range(1, 4): d.line((10, 110 + k * 22, 410, 70 + k * 22), fill=_g(120), width=2)
    d.rectangle((180, 20, 260, 95), fill=_g(130), outline=_g(50), width=3)
    return im
