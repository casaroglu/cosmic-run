"""16:9 long-video cover: clean Gemini art + hook (2 lines, *word* yellow) + round History Sketches logo top-right.
usage: python make_cover_169.py clean.jpg out.jpg "LINE ONE|LINE *TWO*" [x0 x1 y0 size]"""
import sys
from PIL import Image, ImageDraw, ImageFont
src, out, hook = sys.argv[1:4]
x0, x1, y0, size = (int(v) for v in sys.argv[4:8]) if len(sys.argv) > 7 else (700, 1700, 28, 130)
W, H = 1920, 1080
im = Image.open(src).convert('RGB'); s = max(W / im.width, H / im.height)
im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
d = ImageDraw.Draw(im); IMPACT = '/System/Library/Fonts/Supplemental/Impact.ttf'
lines = [[(w.strip('*'), w.startswith('*')) for w in l.upper().split()] for l in hook.split('|')]
txt = lambda l: ' '.join(w for w, _ in l)
while True:
    f = ImageFont.truetype(IMPACT, size)
    if max(d.textlength(txt(l), font=f) for l in lines) <= x1 - x0: break
    size -= 4
y = y0
for l in lines:
    x = (x0 + x1 - d.textlength(txt(l), font=f)) / 2
    for w, yel in l:
        d.text((x, y), w, font=f, fill='#FFD23F' if yel else 'white', stroke_width=max(8, size // 14), stroke_fill='black')
        x += d.textlength(w + ' ', font=f)
    y += int(size * 1.0)
lg = Image.open('/Users/canberkasaroglu/cosmic-run/brand/history-sketches/option_c.png').convert('RGBA').resize((150, 150), Image.LANCZOS)
m = Image.new('L', (150, 150), 0); ImageDraw.Draw(m).ellipse((0, 0, 149, 149), fill=255)
ring = Image.new('RGBA', (162, 162)); ImageDraw.Draw(ring).ellipse((0, 0, 161, 161), fill=(20, 20, 20, 255))
im.paste(ring, (W - 186, 24), ring); im.paste(lg, (W - 180, 30), m)
im.save(out, quality=90); print(out, size)
