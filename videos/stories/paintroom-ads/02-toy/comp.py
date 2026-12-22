import json,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; FT='/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf'
def F(s,w=900): f=ImageFont.truetype(FT,s); f.set_variation_by_axes([w]); return f
Q=json.load(open('sb/K3.json')); X0,X1=Q[3][0]*W,Q[1][0]*W; Y0,Y1=(1-Q[3][1])*H,(1-Q[1][1])*H; base=Image.open('sb/K3.png').convert('RGB'); m=np.asarray(Image.open('sb/K3_mask.png').convert('RGB'),float); mask=Image.fromarray((np.clip((m[...,1]-m[...,0]-12)/18,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))
def tablet(f,z=1,cx=.5,cy=.45):
    L=Image.new('RGB',(W,H)); L.paste(Image.open(f).convert('RGB').resize((round(X1-X0)+4,round(Y1-Y0)+4),Image.LANCZOS),(round(X0)-2,round(Y0)-2)); im=Image.composite(L,base,mask); w,h=W/z,H/z; x=min(max(cx*W-w/2,0),W-w); y=min(max(cy*H-h/2,0),H-h); return im.crop((x,y,x+w,y+h)).resize((W,H),Image.LANCZOS)
def tx(im,y,rows):   # (text,size,color)
    d=ImageDraw.Draw(im)
    for q,s,c in rows: d.text((W/2,y),q,font=F(s),fill=c,anchor='mm',stroke_width=9 if s>50 else 6,stroke_fill='#1a1216'); y+=s*.62+52
    return im
M,G,Y='#ffb37a','#d9b3ff','#ffd23f'; o=lambda k:Image.open(f'sb/{k}.png').convert('RGB')
A=tx(o('K1'),150,[('MIA',40,M),('“Don’t. Move.”',110,'white')]); B=tx(o('K2'),1500,[('GRANDMA',38,G),('“Is that... a potato?”',80,'white'),('MIA',38,M),('“It’s BUNNY!”',92,Y)])
C1=tx(tablet('rec/faded.jpg'),170,[('Fade the photo.',100,'white')]); C2=tx(tablet('rec/o2.jpg'),170,[('Trace it.',110,Y)]); D_=tablet('rec/done.jpg',1.35,.5,.42)
E=tx(o('K6'),130,[('MIA',40,M),('“Next!”',130,Y)])
end=Image.new('RGB',(W,H),'#efe6d2'); sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).rectangle((98,300,982,1190),fill=(60,40,20,150)); sh=sh.filter(ImageFilter.GaussianBlur(26)); end.paste(sh,(0,0),sh); end.paste(Image.open('rec/art_sq.png').resize((900,900),Image.LANCZOS),(90,270)); d=ImageDraw.Draw(end); ic=Image.open('/Users/canberkasaroglu/boyama kitabı/icons/icon-512.png').convert('RGBA').resize((168,168),Image.LANCZOS); mk=Image.new('L',(168,168)); ImageDraw.Draw(mk).rounded_rectangle((0,0,167,167),38,fill=255); end.paste(ic,(W//2-330,1250),mk); d.text((W//2-128,1306),'Paintroom',font=F(96),fill='#1d3a3f',anchor='lm'); d.text((W//2-124,1386),'on the App Store',font=F(44,700),fill='#0f7480',anchor='lm'); d.text((W/2,1520),'Trace the things you love.',font=F(70),fill='#1d3a3f',anchor='mm')
O=[A,B,C1,C2,D_,E,end]; T=('0–3 sn','3–6 sn','6–8 sn','8–11 sn','11–13 sn','13–17 sn','17–19 sn'); w,h=540,960; S=Image.new('RGB',(4*w+80,2*h+48),'#17131a'); d=ImageDraw.Draw(S)
for i,(q,t) in enumerate(zip(O,T)): x,y=16+(i%4)*(w+16),16+(i//4)*(h+16); S.paste(q.resize((w,h),Image.LANCZOS),(x,y)); d.rounded_rectangle((x+14,y+h-62,x+176,y+h-14),12,fill='#17131a'); d.text((x+95,y+h-38),t,font=F(28),fill='white',anchor='mm')
S.save('oyuncak-hikaye-kareleri.jpg',quality=92)
