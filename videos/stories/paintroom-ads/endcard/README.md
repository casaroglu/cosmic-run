# Shared Paintroom ending
`endcard.make(main_image, [five page ids], line, size)` returns `card(u)`: the ad's own picture for 1.5 s, then a 2x3 wall with five more finished paintings (7 s in all).
`wc.py PORT id,id` paints whole app pages with the app's real watercolor tool, region by region (`LINES_=false` = the app's "Show lines" switch off). The script moves the brush; numbered pages use their own palette.
Working copy with the full-size PNGs: `~/cizgi/paintroom-end/`. `wc/` here holds JPG copies.

## Pictures must match the topic of the ad
- 01 photo to numbers: `album/` (our own 3D characters as family photos: `ph_*.py`, then `phnum.py` = Photo > By numbers > filled).
- 02 trace: `trace/` (`ph_toy.py`, `ph_all.py` photos + part masks, `tracer.py` strokes, `trdraw.py` = Photo > Trace > drawn with marker and pastel).
- 03 paint by numbers: `num/` (`numfill.py`, fill tool, lines and numbers kept).
- 04 watercolor: `wc/` (`wc.py`).
