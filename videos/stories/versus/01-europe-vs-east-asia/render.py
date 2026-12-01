#!/usr/bin/env python3
"""History Sketches VS #01 "Europe VS East Asia": 1920x1080, 30 fps, on twos, on the Chip Wars engine in landscape mode.
A split world map (Europe raised yellow, East Asia raised teal), 13 rounds from rounds.py, a running scoreboard strip,
final score, twist and CTA. Text appears silently; soft object slaps only; beat bed at -22 dB; no whoosh.
usage: ~/cizgi/.venv/bin/python render.py sheet [frames] | frame N | video | chapters"""
import json, math, os, sys
os.environ['CW_ORIENT'] = 'h'
HERE = os.path.dirname(os.path.abspath(__file__))
CW = os.path.join(HERE, '..', '..', 'chipwar')
sys.path.insert(0, os.path.join(CW, '_shorts')); sys.path.insert(0, HERE)
import engine as G
import stills as S
from engine import add, Image, ImageDraw, INK, BEIGE, YEL, FPS, CTRY, font, F_CASLON, f_type
from pieces import *          # noqa: F401,F403
from rounds import ROUNDS, score, lines as round_lines
G.init(HERE, '~/cosmic-run/videos/out/versus/01-europe-vs-east-asia', tail=2.0)
G.MUSIC_DB = -22
G.MARGIN = (48, 128, 1872, 1032)          # keep content below the scoreboard strip
SEG = json.load(open(os.path.join(HERE, 'work', 'segments.json')))
IDX = json.load(open(os.path.join(HERE, 'work', 'index.json')))
END = G.END
TEAL = (0x4F, 0x9D, 0xA6)

# ------------------------------------------------------------------ the two sides on the map
EUROPE = ['PRT', 'ESP', 'FRA', 'BEL', 'NLD', 'LUX', 'DEU', 'CHE', 'AUT', 'ITA', 'GBR', 'IRL', 'DNK', 'NOR', 'SWE', 'FIN', 'ISL', 'POL', 'CZE', 'SVK',
          'HUN', 'SVN', 'HRV', 'BIH', 'SRB', 'MNE', 'ALB', 'MKD', 'GRC', 'BGR', 'ROU', 'MDA', 'UKR', 'BLR', 'LTU', 'LVA', 'EST', 'KOS', 'CYP', 'MLT', 'AND', 'MCO', 'LIE', 'SMR']
EASTASIA = ['CHN', 'TWN', 'MNG', 'KOR', 'PRK', 'JPN']
def keep_in(iso, lon0, lon1, lat0, lat1):          # drop overseas rings (e.g. French Guiana) so only the European part is painted
    if iso in CTRY: CTRY[iso] = [r for r in CTRY[iso] if lon0 <= r[:, 0].mean() <= lon1 and lat0 <= r[:, 1].mean() <= lat1]
for iso in EUROPE: keep_in(iso, -32, 45, 33, 72)
for r in [r for r in CTRY['RUS'] if 32 < r[:, 0].min() < 33 and 44 < r[:, 1].min() < 45]:      # Crimea shown with Ukraine (as in Chip Wars 02)
    CTRY['RUS'] = [x for x in CTRY['RUS'] if x is not r]; CTRY['UKR'].append(r)
for iso in EASTASIA: S.PAINT_COLOR[iso] = TEAL
EUROPE = [i for i in EUROPE if i in CTRY and CTRY[i]]

def L(i, d=0): return int(round(SEG[i]['s'] * FPS)) + d
def LE(i, d=0): return int(round(SEG[i]['e'] * FPS)) + d

# ------------------------------------------------------------------ camera: split view with a slow drift (never static)
FOCUS = (62.0, 44.0, 10.6)
def drift(f):
    f -= f % 2
    return (FOCUS[0] + 2.2 * math.sin(f / 95.0), FOCUS[1] + 1.2 * math.sin(f / 130.0 + 1.0), FOCUS[2] * (1 + 0.025 * math.sin(f / 160.0)))
G.focus_at = drift
LABELS = [('Atlantic Ocean', -22.0, 36.0, 40, True, 0, 99), ('Indian Ocean', 75.0, 2.0, 40, True, 0, 99), ('Pacific Ocean', 150.0, 26.0, 40, True, 0, 99),
          ('AFRICA', 18.0, 10.0, 40, False, 0, 99), ('RUSSIA', 95.0, 62.0, 40, False, 0, 99), ('INDIA', 78.0, 22.0, 36, False, 0, 99)]
PAINT = {iso: (6, 10 ** 6) for iso in EUROPE}
PAINT.update({iso: (18, 10 ** 6) for iso in EASTASIA})

# ------------------------------------------------------------------ pieces
PROPS = {'paper': draw_paperstack, 'glasses': draw_glasses, 'press': draw_press, 'type': draw_type, 'steam': draw_beamengine,
         'cannon': draw_cannon, 'rocket': draw_rocket, 'telescope': draw_telescope, 'compass': draw_compassrose, 'train': draw_loco,
         'note': draw_banknote, 'pasta': draw_pastaplate, 'noodles': draw_noodlebowl, 'vase': draw_vase, 'crown': draw_crown, 'wall': draw_wallseg}
FLAT = {'note', 'crown', 'rocket'}            # paper-coloured pieces: no halftone
def draw_strip(eu, ea, dr):
    im = Image.new('RGBA', (980, 92), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 979, 91), 16, fill=BEIGE + (255,), outline=INK + (255,), width=4)
    d.rounded_rectangle((10, 10, 380, 81), 12, fill=YEL + (255,)); d.rounded_rectangle((600, 10, 969, 81), 12, fill=TEAL + (255,))
    fb = font(F_CASLON, 46); fn = font(F_CASLON, 64)
    d.text((40, 46), 'EUROPE', font=fb, fill=INK, anchor='lm'); d.text((360, 46), str(eu), font=fn, fill=INK, anchor='rm')
    d.text((620, 46), str(ea), font=fn, fill=INK, anchor='lm'); d.text((940, 46), 'EAST ASIA', font=fb, fill=INK, anchor='rm')
    d.text((490, 46), f'DRAWS {dr}', font=f_type(30), fill=INK, anchor='mm')
    return im
def draw_final(eu, ea, dr):
    im = Image.new('RGBA', (1000, 430), BEIGE + (255,)); d = ImageDraw.Draw(im)
    d.rectangle((8, 8, 991, 421), outline=INK + (255,), width=6)
    d.text((500, 70), 'FINAL SCORE', font=font(F_CASLON, 70), fill=INK, anchor='mm'); d.line((80, 125, 920, 125), fill=INK, width=4)
    d.rounded_rectangle((60, 160, 470, 330), 18, fill=YEL + (255,)); d.rounded_rectangle((530, 160, 940, 330), 18, fill=TEAL + (255,))
    for x, name, n in ((265, 'EUROPE', eu), (735, 'EAST ASIA', ea)):
        d.text((x, 205), name, font=font(F_CASLON, 48), fill=INK, anchor='mm'); d.text((x, 285), str(n), font=font(F_CASLON, 96), fill=INK, anchor='mm')
    d.text((500, 380), f'+ {dr} DRAWS', font=f_type(40), fill=INK, anchor='mm')
    return im

# ------------------------------------------------------------------ cold open (3-4 s)
OPEN_END = L(IDX['rounds'][0])
add('ransom', 4, OPEN_END, text='EUROPE', xy=(470, 420), size=130, seed=2)
add('ransom', 10, OPEN_END, text='VS', xy=(960, 560), size=150, seed=5)
add('ransom', 16, OPEN_END, text='EAST ASIA', xy=(1450, 700), size=120, seed=3)
add('note', L(1, 2), OPEN_END, text='who invented it first?', xy=(960, 940), size=96, rot=-2)
add('piece', 24, END, key=('strip', 0, 0, 0), fn=lambda: draw_strip(0, 0, 0), xy=(960, 60), screen=False, quiet=True, top_strip=True)

# ------------------------------------------------------------------ rounds
XL, XR = 470, 1450
FIRST = {'PAPER': 'EA', 'PRINTING': 'EU', 'GUNPOWDER': 'EA', 'COMPASS': 'EA', 'RAILWAYS': 'EU', 'PAPER MONEY': 'EA', 'NOODLES VS PASTA': 'EU',
         'PORCELAIN': 'EA', 'BIGGEST EMPIRE': 'EA', 'WALLS': 'EU'}
eu = ea = dr = 0; STRIPS = []; CHAPTERS = [('Europe VS East Asia · Round 1: Paper', 0.0)]
for k, (r, i0) in enumerate(zip(ROUNDS, IDX['rounds']), 1):
    t0, tq, ta, tp = L(i0), L(i0 + 1), L(i0 + 2), L(i0 + 3)
    nxt = L(IDX['rounds'][k]) if k < len(ROUNDS) else L(IDX['outro'])
    t1 = nxt - 2; mid = (ta + LE(i0 + 2)) // 2
    if k > 1: CHAPTERS.append((f"Round {k}: {r['name'].title()}", t0 / FPS))
    title = f"ROUND {k}: {r['name']}" if len(r['name']) < 12 else r['name']
    add('ransom', t0, t1, text=title, xy=(960, 205), size=92 if len(title) < 16 else 78, seed=k)
    if len(r['name']) >= 12: add('tag', t0 + 6, t1, text=f'ROUND {k}', xy=(960, 300), size=46, rot=-1)
    first = FIRST.get(r['name'], 'EU')
    for side, x, key in (('EU', XL, 'prop_eu'), ('EA', XR, 'prop_ea')):
        fact = r['eu' if side == 'EU' else 'ea']
        if not fact: continue
        f0 = ta if side == first else mid
        pk = r[key]
        if pk: add('piece', f0 - 4, t1, key=pk, fn=PROPS[pk], xy=(x, 480), rot=(-4 if side == 'EU' else 4), scale=0.85, screen=pk not in FLAT)
        add('ransom', f0, t1, text=fact[0], xy=(x, 720), size=104, seed=k * 3 + (side == 'EA'))
        add('tag', f0 + 6, t1, text=fact[1], xy=(x, 830), size=46, rot=(-1.5 if side == 'EU' else 1.5))
    w = r['win']
    if w == 'EU': eu += 1
    elif w == 'EA': ea += 1
    else: dr += 1
    if w == 'DRAW':
        add('ransom', tp, t1, text='DRAW', xy=(960, 470), size=130, seed=k + 7)
    else:
        x = XL if w == 'EU' else XR
        add('circle', tp, t1, xy=(x, 600), rx=330, ry=330, dur=12, top=True)
        add('ransom', tp, t1, text='+1', xy=(x + (270 if w == 'EU' else -270), 400), size=140, seed=k + 5)
    add('note', tp + 4, t1, text=r['punch'], xy=(960, 975), size=100, rot=-2)
    STRIPS.append((tp, (eu, ea, dr)))
# the strip changes on each point (one cached key per score state)
for j, (f, (a, b, c)) in enumerate(STRIPS):
    f1 = STRIPS[j + 1][0] if j + 1 < len(STRIPS) else END
    add('piece', f, f1, key=('strip', a, b, c), fn=(lambda a=a, b=b, c=c: draw_strip(a, b, c)), xy=(960, 60), screen=False, top_strip=True)
for e in G.E:
    if e.get('top_strip') and e['key'] == ('strip', 0, 0, 0): e['f1'] = STRIPS[0][0]

# ------------------------------------------------------------------ final score, twist, CTA
o = IDX['outro']; CHAPTERS.append(('Final score', L(o) / FPS))
EU_, EA_, DR_ = score()
add('piece', L(o, -2), L(o + 2, -2), key='final', fn=lambda: draw_final(EU_, EA_, DR_), xy=(960, 560), screen=False)
add('note', L(o + 1, 2), L(o + 2, -2), text='so Europe lost?', xy=(960, 975), size=100, rot=-2)
add('piece', L(o + 2, -2), L(o + 3, -2), key='paper', fn=draw_paperstack, xy=(XL, 520), rot=-4, scale=0.85)
add('piece', L(o + 2, 10), L(o + 3, -2), key='compass', fn=draw_compassrose, xy=(XR, 520), rot=4, scale=0.85)
add('ransom', L(o + 2, -2), L(o + 3, -2), text='MADE IN EAST ASIA', xy=(960, 820), size=90, seed=4)
add('sheet', L(o + 3, 2), END, xy=(960, 900), text='Which side won? Comments!')
add('ransom', L(o + 3, 2), END, text='YOU DECIDE', xy=(960, 470), size=130, seed=6)

G.finish(FOCUS, [], LABELS, PAINT)
for e in G.E:          # the strip is outside the content margin by design: skip the clamp for it
    if e.get('top_strip'): e['noclamp'] = True

def chapters(): return CHAPTERS
if __name__ == '__main__':
    if sys.argv[1] == 'chapters':
        for n, t in CHAPTERS: print(f'{int(t // 60)}:{int(t % 60):02d} {n}')
        print('total', round(G.NFR / FPS, 1))
    else:
        G.main()
