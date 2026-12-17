#!/usr/bin/env python3
"""Thumbnail check: phone-size previews, UI safe zones, size/ratio limits.

Usage:
  python3 thumb_check.py cover.jpg [cover_b.jpg ...] [--vertical] [--out sheet.png]

Writes one sheet per run. It shows each cover at feed sizes (120 px wide,
168x94, 320x180; vertical covers at 90x160 and 180x320) and at full size with
the duration-badge zone (bottom-right ~22% x 18%) drawn in red. Several covers
go side by side so A/B variants can be compared. It also prints warnings for
wrong ratio, under 1280x720 and over 2 MB (YouTube's limit).

Rules come from the 2026-12-18 review of public thumbnail skills
(claude-youtube, youtube-thumbnail-studio); this is our own code, Pillow only.
"""
import argparse, os, sys
from PIL import Image, ImageDraw, ImageFont


def font(sz):
    for p in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/Helvetica.ttc"):
        if os.path.exists(p):
            return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


def check(path, vertical):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    warn = []
    want = 9 / 16 if vertical else 16 / 9
    if abs(w / h - want) > 0.02:
        warn.append(f"ratio {w}x{h} is not {'9:16' if vertical else '16:9'}")
    if (min(w, h), max(w, h)) < (720, 1280):
        warn.append(f"under 1280x720 ({w}x{h})")
    mb = os.path.getsize(path) / 1e6
    if mb > 2:
        warn.append(f"{mb:.1f} MB > 2 MB limit")
    return im, warn


def column(im, vertical, label):
    sizes = [(90, 160), (180, 320)] if vertical else [(120, 68), (168, 94), (320, 180)]
    big_w = 360 if vertical else 640
    big = im.resize((big_w, round(big_w * im.height / im.width)))
    d = ImageDraw.Draw(big)
    bw, bh = big.size
    if not vertical:  # duration badge
        d.rectangle([bw * 0.78, bh * 0.82, bw - 2, bh - 2], outline=(255, 40, 40), width=3)
    else:  # Shorts UI: right action rail + bottom caption area
        d.rectangle([bw * 0.84, bh * 0.45, bw - 2, bh * 0.92], outline=(255, 40, 40), width=3)
        d.rectangle([2, bh * 0.80, bw * 0.80, bh - 2], outline=(255, 40, 40), width=3)
    smalls = [im.resize(s, Image.LANCZOS) for s in sizes]
    col_w = max(bw, sum(s[0] for s in sizes) + 20 * len(sizes))
    col_h = 40 + bh + 20 + max(s[1] for s in sizes) + 20
    col = Image.new("RGB", (col_w, col_h), (24, 24, 24))
    ImageDraw.Draw(col).text((0, 6), label, fill=(240, 240, 240), font=font(22))
    col.paste(big, (0, 40))
    x = 0
    for s in smalls:
        col.paste(s, (x, 40 + bh + 20))
        x += s.width + 20
    return col


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("covers", nargs="+")
    ap.add_argument("--vertical", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    cols = []
    bad = False
    for p in a.covers:
        im, warn = check(p, a.vertical)
        print(f"{os.path.basename(p)}: " + ("OK" if not warn else "; ".join(warn)))
        bad |= bool(warn)
        cols.append(column(im, a.vertical, os.path.basename(p)))
    W = sum(c.width for c in cols) + 30 * (len(cols) - 1)
    H = max(c.height for c in cols)
    sheet = Image.new("RGB", (W, H), (24, 24, 24))
    x = 0
    for c in cols:
        sheet.paste(c, (x, 0))
        x += c.width + 30
    out = a.out or os.path.splitext(a.covers[0])[0] + "_check.png"
    sheet.save(out)
    print("sheet:", out)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
