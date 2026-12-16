#!/bin/bash
# stills every N s for a chapter -> chNN/sheet.jpg
C=$1; N=${2:-4}; cd "$(dirname "$0")/$C"; rm -f stills/*.jpg
F=$(python3 -c "import json; T=json.load(open('timeline.json'))['T']; print(','.join(str(int(x*30)) for x in [i*$N+1.5 for i in range(int(T/$N))]))")
~/cizgi/.venv/bin/python tools/render.py . stills $F > /dev/null 2>&1
~/cizgi/.venv/bin/python -c "
from PIL import Image; import glob
fs=sorted(glob.glob('stills/*.jpg')); ims=[Image.open(f).resize((480,270)) for f in fs]; c=5
sh=Image.new('RGB',(480*c,270*((len(ims)+c-1)//c)))
for i,im in enumerate(ims): sh.paste(im,((i%c)*480,(i//c)*270))
sh.save('sheet.jpg',quality=80); print(len(ims))"
