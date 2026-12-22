#!/bin/bash
# sheet.sh out.jpg cols width files...
o=$1; c=$2; w=$3; shift 3; i=(); for f in "$@"; do i+=(-i "$f"); done; n=$#
~/cizgi/.venv/bin/python -c "
import sys;from PIL import Image
c,w=int(sys.argv[2]),int(sys.argv[3]);I=[Image.open(f).convert('RGB') for f in sys.argv[4:]];h=int(w*I[0].height/I[0].width);S=Image.new('RGB',(c*w,-(-len(I)//c)*h))
for k,m in enumerate(I): S.paste(m.resize((w,h)),((k%c)*w,k//c*h))
S.save(sys.argv[1],quality=92)" $o $c $w "$@"
