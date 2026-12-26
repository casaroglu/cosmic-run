#!/bin/bash
# prev.sh: stills at chosen (segment, fraction) points -> sheet0/1.jpg
PY=~/.cache/lineart/venv/bin/python; find stills -name '*.jpg' -delete
L=$($PY - <<'P'
import sys; sys.path.insert(0,'.')
import timeline as T
o={s['id']:s for s in T.S}
print(' '.join(str(round(o[i]['a']+(o[i]['b']-o[i]['a'])*k,2)) for i,k in [('h1',.6),('a1',.7),('b2',.5),('c1',.6),('c2',.6),('d2',.3),('b2',.3),('c9',.75),('c11',.7),('d1',.62),('d1',.35),('d1',.9),('d2',.95),('e1',.8),('e2',.8),('z1',.8)]))
P
)
$PY film_en.py still $L && $PY -c "
import cv2,glob,numpy as np
a=[cv2.resize(cv2.imread(x),(432,768),interpolation=cv2.INTER_AREA) for x in sorted(glob.glob('stills/*.jpg'))]
for k in(0,8): cv2.imwrite(f'sheet{k//8}.jpg',np.vstack([np.hstack(a[k:k+4]),np.hstack(a[k+4:k+8])]))"
