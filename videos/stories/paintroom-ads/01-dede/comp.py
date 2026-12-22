import json,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; FT='/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf'
def F(s,w=900): f=ImageFont.truetype(FT,s); f.set_variation_by_axes([w]); return f
Q=[(x*W,(1-y)*H) for x,y in json.load(open('sb/S1.json'))]; bl,br,tr,tl=Q; X0,Y0,X1,Y1=tl[0],tl[1],br[0],br[1]
base=Image.open('sb/S1.png').convert('RGB'); m=np.asarray(Image.open('sb/S1_mask.png').convert('RGB'),float); g=np.clip((m[...,1]-m[...,0]-12)/18,0,1); mask=Image.fromarray((g*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))
def screen(ui): L=Image.new('RGB',(W,H)); L.paste(ui.convert('RGB').resize((round(X1-X0)+4,round(Y1-Y0)+4),Image.LANCZOS),(round(X0)-2,round(Y0)-2)); return Image.composite(L,base,mask)
def cap(im,lines,who=None,col='#d9b3ff',y=1500,s=74):
    d=ImageDraw.Draw(im)
    if who: d.text((W/2,y-88),who,font=F(34,800),fill=col,anchor='mm',stroke_width=6,stroke_fill='#1a1216')
    for i,l in enumerate(lines): d.text((W/2,y+i*(s+14)),l,font=F(s),fill='white',anchor='mm',stroke_width=9,stroke_fill='#1a1216')
    return im
u2,u3,u4=[Image.open(f'ui{k}.png').convert('RGB') for k in(2,3,4)]
# one eye finished: left eye area taken from the finished capture
half=u3.copy(); bx=(850,760,1060,930); half.paste(u4.crop(bx),bx[:2])
# photo -> numbers wipe inside the page
sheet=(65,320,1573,1826); ph=Image.open('photo.jpg').resize((sheet[2]-sheet[0],sheet[3]-sheet[1])); wipe=u2.copy(); cut=(sheet[2]-sheet[0])//2; wipe.paste(ph.crop((0,0,cut,ph.height)),(sheet[0],sheet[1])); ImageDraw.Draw(wipe).rectangle((sheet[0]+cut-5,sheet[1],sheet[0]+cut+5,sheet[3]),fill='#0f7480')
T='#7fe3cf'
A=cap(screen(u3),['“Grandma...','you forgot his eyes.”'],'TOMMY',T,y=1660,s=70)
B=cap(Image.open('sb/S2.png').convert('RGB'),['“I saved them','for last.”'],'GRANDMA',y=1520)
Cc=cap(screen(wipe),['One old photo.','Paint by number.'],y=1660,s=70)
z=screen(half).crop((390,560,390+619,560+1100)).resize((W,H),Image.LANCZOS); Dd=z
E=cap(Image.open('sb/S5.png').convert('RGB'),['“There you are.”'],'GRANDMA',y=1570)
Fr=cap(Image.open('sb/S6.png').convert('RGB'),['“He looks like me.”'],'TOMMY',T,y=1390,s=62); d=ImageDraw.Draw(Fr); d.text((W/2,1500),'“No, dear. You look like him.”',font=F(62),fill='#ffe08a',anchor='mm',stroke_width=9,stroke_fill='#1a1216')
end=Image.new('RGB',(W,H),'#efe6d2'); ui=u4.crop((25,275,1613,1868)).resize((860,863)); sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).rectangle((118,330,982,1196),fill=(60,40,20,150)); end.paste(sh.filter(ImageFilter.GaussianBlur(26)),(0,0),sh.filter(ImageFilter.GaussianBlur(26))); end.paste(ui,(110,310)); d=ImageDraw.Draw(end)
ic=Image.open('/Users/canberkasaroglu/boyama kitabı/icons/icon-512.png').convert('RGBA').resize((150,150)); mk=Image.new('L',(150,150)); ImageDraw.Draw(mk).rounded_rectangle((0,0,149,149),34,fill=255); end.paste(ic,(W//2-300,1290),mk); d.text((W//2-120,1340),'Paintroom',font=F(80),fill='#1d3a3f',anchor='lm'); d.text((W//2-118,1412),'on the App Store',font=F(38,700),fill='#0f7480',anchor='lm'); d.text((W/2,1530),'Paint the people you miss.',font=F(58),fill='#1d3a3f',anchor='mm')
O=[A,B,Cc,Dd,E,Fr,end]
for i,o in enumerate(O): o.save(f'sb/kare{i+1}.jpg',quality=93)
w,h=540,960; S=Image.new('RGB',(4*w+5*16,2*h+3*16+0),'#17131a')
for i,o in enumerate(O): S.paste(o.resize((w,h),Image.LANCZOS),(16+(i%4)*(w+16),16+(i//4)*(h+16)))
d=ImageDraw.Draw(S)
for i,t in enumerate(('0–3 sn','3–5 sn','5–8 sn','8–11 sn','11–14 sn','14–18 sn','18–20 sn')): x=16+(i%4)*(w+16); y=16+(i//4)*(h+16); d.rounded_rectangle((x+14,y+14,x+176,y+62),12,fill='#17131a'); d.text((x+95,y+38),t,font=F(28),fill='white',anchor='mm')
S.save('dede-hikaye-kareleri.jpg',quality=92)
