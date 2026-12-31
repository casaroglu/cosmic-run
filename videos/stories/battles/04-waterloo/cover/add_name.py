"""adds the battle's name, level with the logo. usage: ~/cizgi/.venv/bin/python add_name.py cover_hs.jpg WATERLOO"""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
p,name=sys.argv[1:3];im=Image.open(p).convert("RGBA");f=lambda s:ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc",s,index=8);s=200;d=ImageDraw.Draw(im)
while d.textlength(name,font=f(s))>800: s-=2
b=d.textbbox((0,0),name,font=f(s));x,y=62-b[0],125-(b[1]+b[3])/2;sh=Image.new("RGBA",im.size);ImageDraw.Draw(sh).text((x,y+8),name,font=f(s),fill=(0,0,0,230))
im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(16)));ImageDraw.Draw(im).text((x,y),name,font=f(s),fill="#FFFFFF",stroke_width=6,stroke_fill="#0b0b0e");im.convert("RGB").save(p,quality=93);print(s)
