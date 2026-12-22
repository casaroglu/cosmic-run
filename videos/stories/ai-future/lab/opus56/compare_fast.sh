#!/bin/bash
# slow (Cycles, hair strands) vs fast (EEVEE, sculpted hair), same moment side by side
cd ~/cizgi/opus56-lab
~/cizgi/.venv/bin/python - <<'P'
from PIL import Image,ImageDraw,ImageFont
def F(s): f=ImageFont.truetype('/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf',s); f.set_variation_by_axes([900]); return f
im=Image.new('RGB',(1920,640),'#14101a'); d=ImageDraw.Draw(im)
for x,t,c in((480,'YAVAŞ · saç telleri · 15 sn/kare','#ff8d7a'),(1440,'HIZLI · sade saç · 3,3 sn/kare','#7fe3a0')): d.text((x,50),t,font=F(40),fill=c,anchor='mm')
im.save('lab_split.png')
P
ffmpeg -v error -y -i new_2031_call.mp4 -i fast_2031_call.mp4 -loop 1 -i lab_split.png -filter_complex "[0:v]scale=958:-2:flags=lanczos,setsar=1[a];[1:v]scale=958:-2:flags=lanczos,setsar=1[b];[2:v]fps=24[c];[c][a]overlay=0:100:shortest=1[d];[d][b]overlay=962:100[v]" -map "[v]" -map 0:a -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a copy -movflags +faststart compare_yavas_hizli.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 compare_yavas_hizli.mp4
