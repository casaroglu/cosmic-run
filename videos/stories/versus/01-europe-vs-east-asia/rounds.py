"""Europe VS East Asia: the single source of truth for every round (lines, on-screen text, winner, props).
render.py, the voice lines, FACTS/README/YOUTUBE all read from here, so the scoreboard can't drift from the script."""
# winner: 'EU' | 'EA' | 'DRAW'
ROUNDS = [
    dict(name='PAPER', win='EA', prop_eu='paper', prop_ea='paper',
         eu=('~1150', 'PAPER MILLS REACH SPAIN'), ea=('105 AD', 'CAI LUN (CREDITED)'), punch='1,000-year head start',
         q="Round one: paper. Easy one, who had it first?",
         a="China. Cai Lun is credited with paper in a hundred and five A.D. Paper mills only reached Spain around eleven fifty."),
    dict(name='EYEGLASSES', win='EU', prop_eu='glasses', prop_ea=None,
         eu=('~1290', 'ITALY'), ea=None, punch='Europe sees clearly',
         q="Round two: eyeglasses.",
         a="Invented in Italy, around twelve ninety, probably in Pisa. Point to Europe!"),
    dict(name='PRINTING', win='EA', prop_eu='press', prop_ea='type',
         eu=('~1450', 'GUTENBERG'), ea=('~1040', 'BI SHENG · JIKJI 1377'), punch='400 years early',
         q="Round three: printing. That's Gutenberg, right?",
         a="Gutenberg, around fourteen fifty. But Bi Sheng made movable type around ten forty, and Korea printed the Jikji with metal type in thirteen seventy-seven."),
    dict(name='STEAM ENGINE', win='EU', prop_eu='steam', prop_ea=None,
         eu=('1712', 'NEWCOMEN, ENGLAND'), ea=None, punch='Full steam ahead',
         q="Round four: the steam engine.",
         a="Thomas Newcomen, England, seventeen twelve. The first practical steam engine, pumping water out of coal mines."),
    dict(name='GUNPOWDER', win='EA', prop_eu='cannon', prop_ea='rocket',
         eu=('1326', 'FIRST CANNON PICTURE'), ea=('1044', 'FIRST WRITTEN FORMULA'), punch='Bang. Point.',
         q="Round five: gunpowder.",
         a="A Chinese military manual wrote down a gunpowder formula in ten forty-four. Europe's first picture of a cannon: thirteen twenty-six."),
    dict(name='TELESCOPE', win='EU', prop_eu='telescope', prop_ea=None,
         eu=('1608', 'DUTCH PATENT REQUEST'), ea=None, punch='Europe zooms in',
         q="Round six: the telescope.",
         a="A Dutch spectacle maker asked for a patent in sixteen oh-eight. Within a year, Galileo was pointing one at the sky."),
    dict(name='COMPASS', win='EA', prop_eu='compass', prop_ea='compass',
         eu=('1190', 'FIRST EUROPEAN MENTION'), ea=('~1117', 'USED AT SEA'), punch='Europe was lost for 70 years',
         q="Round seven: the compass.",
         a="Chinese ships used it at sea by about eleven seventeen. Europe's first mention: eleven ninety."),
    dict(name='RAILWAYS', win='EU', prop_eu='train', prop_ea='train',
         eu=('1825', 'FIRST PUBLIC STEAM RAILWAY'), ea=('1872', "JAPAN'S FIRST LINE"), punch='All aboard, Europe',
         q="Round eight: railways.",
         a="Britain opened the first public steam railway in eighteen twenty-five. Japan's first line opened in eighteen seventy-two."),
    dict(name='PAPER MONEY', win='EA', prop_eu='note', prop_ea='note',
         eu=('1661', 'SWEDEN'), ea=('1024', 'SONG CHINA'), punch='637 years late',
         q="Round nine: paper money.",
         a="Song China issued government paper money in ten twenty-four. Europe's first banknotes: Sweden, sixteen sixty-one."),
    dict(name='NOODLES VS PASTA', win='DRAW', prop_eu='pasta', prop_ea='noodles',
         eu=('BY 1154', 'PASTA IN SICILY'), ea=('~4,000 YRS', 'OLDEST NOODLES FOUND'), punch='Marco Polo: not guilty',
         q="Round ten: Marco Polo brought pasta from China, right?",
         a="A myth! Sicily was making pasta by eleven fifty-four. And the oldest noodles ever found are Chinese, about four thousand years old."),
    dict(name='PORCELAIN', win='EA', prop_eu='vase', prop_ea='vase',
         eu=('1708', 'MEISSEN CRACKS IT'), ea=('~700s', 'CHINA'), punch='Fine china, indeed',
         q="Round eleven: porcelain.",
         a="China made hard porcelain for about a thousand years. Europe only cracked the recipe at Meissen, in seventeen oh-eight."),
    dict(name='BIGGEST EMPIRE', win='DRAW', prop_eu='crown', prop_ea='crown',
         eu=('35.5M KM²', 'BRITISH · TOTAL AREA'), ea=('24M KM²', 'MONGOL · CONTIGUOUS'), punch='Split decision',
         q="Round twelve: the biggest empire ever.",
         a="The Mongols: the largest connected empire. The British: the largest in total area. Two records, one draw."),
    dict(name='WALLS', win='EA', prop_eu='wall', prop_ea='wall',
         eu=('~118 KM', "HADRIAN'S WALL"), ea=('21,196 KM', 'GREAT WALL (ALL SECTIONS)'), punch='Not even close',
         q="Final round: walls.",
         a="Hadrian's Wall: about a hundred and eighteen kilometres. The Great Wall, counting every section: over twenty-one thousand."),
]
OPEN = [["a", "Europe versus East Asia. Thirteen rounds. Who invented it first?"], ["q", "Let's go!"]]
OUTRO = [["a", "Final score: East Asia seven, Europe four, and two draws."],
         ["q", "So Europe lost?"],
         ["a", "Well, Europe's printing presses printed on paper, and its explorers steered by compass. Both from East Asia."],
         ["a", "Which side do you think won? Tell us in the comments, and follow History Sketches!"]]
PAUSE_AFTER_TITLE, PAUSE_PUNCH = 1.0, 3.2

def lines():
    """voice lines, with silent beats; returns (lines, index of each round's title pause)"""
    L = [list(x) for x in OPEN]; idx = []
    for r in ROUNDS:
        idx.append(len(L)); L.append(["pause", PAUSE_AFTER_TITLE]); L.append(["q", r['q']]); L.append(["a", r['a']]); L.append(["pause", PAUSE_PUNCH])
    out = len(L); L += [list(x) for x in OUTRO]
    return L, idx, out

def score():
    eu = sum(r['win'] == 'EU' for r in ROUNDS); ea = sum(r['win'] == 'EA' for r in ROUNDS); dr = sum(r['win'] == 'DRAW' for r in ROUNDS)
    return eu, ea, dr

if __name__ == '__main__':
    import json
    L, idx, out = lines(); json.dump(L, open('work/lines.json', 'w'), indent=1); json.dump({'rounds': idx, 'outro': out}, open('work/index.json', 'w'))
    print(len(L), 'lines', sum(len(t.split()) for s, t in L if s != 'pause'), 'words', 'score EU/EA/DRAW', score())
