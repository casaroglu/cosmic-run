# Shared Paintroom ending
`endcard.make(main_image, [five page ids], line, size)` returns `card(u)`: the ad's own picture for 1.5 s, then a 2x3 wall with five more finished paintings (7 s in all).
`wc.py PORT id,id` paints whole app pages with the app's real watercolor tool, region by region (`LINES_=false` = the app's "Show lines" switch off). The script moves the brush; numbered pages use their own palette.
Working copy with the full-size PNGs: `~/cizgi/paintroom-end/`. `wc/` here holds JPG copies.
