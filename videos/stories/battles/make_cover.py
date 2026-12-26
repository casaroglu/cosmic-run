"""Game of Thrones series cover: clean Gemini art (no text) + hook + History Sketches logo top right.
usage: ~/cizgi/.venv/bin/python make_cover.py ART OUT "HER OWN DRAGON *MELTED* *IT*" LOGO x0 y0 zoom   (x0,y0 = left/top of the crop, 0-1)"""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
src,out,hook,logo=sys.argv[1:5];x0,y0,z=map(float,sys.argv[5:8]);W,H=1080,1920
im=Image.open(src).convert("RGB");w,h=im.width/z,im.width/z*16/9;x,y=x0*im.width,y0*im.height;assert x+w<=im.width+1 and y+h<=im.height+1
im=im.crop((round(x),round(y),round(x+w),round(y+h))).resize((W,H),Image.LANCZOS)
g=Image.new("L",(1,H));g.putdata([int(150*max(0,1-i/760)) for i in range(H)]);im.paste(Image.new("RGB",(W,H),"#070b12"),(0,0),g.resize((W,H)))
lines=[[(q.strip("*"),q.startswith("*")) for q in l.split()] for l in hook.upper().split("/")]
font=lambda s:ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc",s,index=8);d=ImageDraw.Draw(im);size=230
wide=lambda f:max(d.textlength(" ".join(q[0] for q in l),font=f) for l in lines)
while wide(font(size))>960: size-=2
f=font(size);sh=Image.new("RGBA",(W,H));ds=ImageDraw.Draw(sh);put=[];y=205
for l in lines:
    x=(W-d.textlength(" ".join(q[0] for q in l),font=f))/2
    for t,hot in l: put.append((x,y,t,"#F0B93A" if hot else "#FFFFFF"));x+=d.textlength(t+" ",font=f)
    y+=round(size*1.0)
for x,yy,t,c in put: ds.text((x,yy+8),t,font=f,fill=(0,0,0,230))
im=Image.alpha_composite(im.convert("RGBA"),sh.filter(ImageFilter.GaussianBlur(16)));d=ImageDraw.Draw(im)
for x,yy,t,c in put: d.text((x,yy),t,font=f,fill=c,stroke_width=6,stroke_fill="#0b0b0e")
lg=Image.open(logo).convert("RGBA").resize((128,128),Image.LANCZOS);im.alpha_composite(lg,(907,61));im.convert("RGB").save(out,quality=93);print(out,size,"text ends",y)
