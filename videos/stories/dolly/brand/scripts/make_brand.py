# Builds avatar options (8 crops from 2 Gemini grids), 2 banners with title text, and an option sheet.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = sys.argv[1]
FONT = "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf"
def font(s): return ImageFont.truetype(FONT, s)

# --- avatars: each grid is 2x2 of ~1004px cells; crop a face-centred square
avatars = []
for g in "ab":
    im = Image.open(f"{B}/avatar_grid_{g}.jpg").convert("RGB")
    W = im.width; c = W // 2
    for i, (cx, cy) in enumerate([(0, 0), (1, 0), (0, 1), (1, 1)]):
        x0, y0 = cx * (c + 10), cy * (c + 10)
        cell = im.crop((x0, y0, x0 + c - 10, y0 + c - 10))
        s = int(cell.width * 0.92)              # tighter: face fills the circle
        fx, fy = cell.width // 2, int(cell.height * 0.52)
        sq = cell.crop((fx - s // 2, fy - s // 2, fx + s // 2, fy + s // 2)).resize((800, 800), Image.LANCZOS)
        name = f"avatar_{g.upper()}{i+1}"
        sq.save(f"{B}/{name}.png"); avatars.append((name, sq))

# --- banners: 2048x1152, safe area centre 1235x338 (x 406-1641, y 407-745)
def banner(raw, shift, title_col, tag_col, out):
    im = Image.open(f"{B}/{raw}").convert("RGB").resize((2048, 1152), Image.LANCZOS)
    if shift:  # move picture down, fill top with the top-row colour
        top = im.crop((0, 0, 2048, 4)).resize((2048, shift))
        canvas = Image.new("RGB", (2048, 1152)); canvas.paste(top, (0, 0)); canvas.paste(im.crop((0, 0, 2048, 1152 - shift)), (0, shift))
        im = canvas.filter(ImageFilter.SMOOTH) if False else canvas
    d = ImageDraw.Draw(im)
    f1, f2 = font(86), font(38)
    x, y = 440, 445
    d.text((x, y), "Dolly", font=f1, fill=title_col)
    d.text((x, y + 92), "Unbothered", font=f1, fill=title_col)
    d.text((x + 4, y + 205), "new episode every day", font=f2, fill=tag_col)
    im.save(f"{B}/{out}.jpg", quality=92)
    return im
bA = banner("banner_raw_a.jpg", 0, (92, 40, 74), (150, 90, 120), "banner_A")
bB = banner("banner_raw_b.jpg", 150, (70, 40, 100), (120, 90, 150), "banner_B")

# --- option sheet
sheet = Image.new("RGB", (2200, 2050), (250, 246, 248)); d = ImageDraw.Draw(sheet)
d.text((60, 30), "Avatar options (shown as YouTube/TikTok circles)", font=font(52), fill=(40, 40, 40))
mask = Image.new("L", (440, 440), 0); ImageDraw.Draw(mask).ellipse((0, 0, 439, 439), fill=255)
for i, (n, sq) in enumerate(avatars):
    x, y = 70 + (i % 4) * 520, 120 + (i // 4) * 560
    sheet.paste(sq.resize((440, 440), Image.LANCZOS), (x, y), mask)
    sm = sq.resize((88, 88), Image.LANCZOS); m2 = mask.resize((88, 88))
    sheet.paste(sm, (x + 352, y + 360), m2)          # tiny size preview
    d.text((x + 150, y + 455), n.replace("avatar_", ""), font=font(48), fill=(60, 60, 60))
d.text((60, 1250), "Banner options (white box = what desktop shows)", font=font(52), fill=(40, 40, 40))
for i, b in enumerate([bA, bB]):
    t = b.resize((1024, 576), Image.LANCZOS); x, y = 60 + i * 1060, 1330
    sheet.paste(t, (x, y))
    d.rectangle((x + 203, y + 203, x + 820, y + 372), outline=(255, 255, 255), width=4)
    d.text((x + 470, y + 600), "AB"[i], font=font(56), fill=(60, 60, 60))
sheet.save(f"{B}/brand_options.jpg", quality=88)
print("ok")
