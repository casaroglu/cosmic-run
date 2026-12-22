#!/bin/bash
# old cut (39.70-47.90 s of the published episode), then the new one, with labels
cd ~/cizgi/opus56-lab; OLD=~/cizgi/ai-future-long/out/IAskedClaude_LONG_AI_5_10_20_50.mp4
~/cizgi/.venv/bin/python - <<'P'
from PIL import Image,ImageDraw,ImageFont
def F(s): f=ImageFont.truetype('/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf',s); f.set_variation_by_axes([900]); return f
for n,t,c in(('old','ÖNCE · yayındaki bölüm','#e2453c'),('new','SONRA · Opus 5.6, kodla','#2f9e5b')):
    im=Image.new('RGBA',(1920,1080)); d=ImageDraw.Draw(im); w=d.textlength(t,font=F(38)); d.rounded_rectangle((1880-w-44,34,1880,98),18,fill=c); d.text((1880-w/2-22,66),t,font=F(38),fill='white',anchor='mm'); im.save(f'lab_{n}.png')
P
ffmpeg -v error -y -ss 39.70 -t 8.2 -i $OLD -i new_2031_call.mp4 -loop 1 -i lab_old.png -loop 1 -i lab_new.png -filter_complex "[0:v]fps=30,setpts=PTS-STARTPTS,setsar=1[a];[a][2:v]overlay=shortest=1[a1];[1:v]fps=30,setpts=PTS-STARTPTS,setsar=1[b];[b][3:v]overlay=shortest=1[b1];[0:a]aresample=48000,asetpts=PTS-STARTPTS[x];[1:a]aresample=48000,asetpts=PTS-STARTPTS[y];[a1][x][b1][y]concat=n=2:v=1:a=1[v][o]" -map "[v]" -map "[o]" -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart compare_once_sonra.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 compare_once_sonra.mp4
