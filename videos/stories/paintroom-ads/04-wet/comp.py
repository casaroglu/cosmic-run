import json,os; from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np; DD=os.path.expanduser('~/cizgi/paintroom-dede/'); src=open(DD+'comp.py').read(); exec(src[:src.index('Q=[(x*W')])
exec(src[src.index('def cap('):src.index('u2,u3,u4=')])
def screen(k,ui):
    Q=[(x*W,(1-y)*H) for x,y in json.load(open(f'sb/{k}.json'))]; bl,br,tr,tl=Q; X0,Y0,X1,Y1=tl[0],tl[1],br[0],br[1]; base=Image.open(f'sb/{k}.png').convert('RGB'); m=np.asarray(Image.open(f'sb/{k}_mask.png').convert('RGB'),float); qm=np.zeros((H,W)); qm[max(0,int(Y0)-2):int(Y1)+3,max(0,int(X0)-2):int(X1)+3]=1; mask=Image.fromarray((np.clip((m[...,1]-np.maximum(m[...,0],m[...,2])-12)/18,0,1)*qm*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))
    o=np.asarray(mask.point(lambda v:255-v)).copy(); o[:int(Y0)+6]=0; o[int(Y1)-6:]=0; o[:,:int(X0)+6]=0; o[:,int(X1)-6:]=0; s=np.roll(np.roll(np.asarray(Image.fromarray(o).filter(ImageFilter.GaussianBlur(16)),float),20,0),-12,1)/255
    L=Image.new('RGB',(W,H)); L.paste(Image.open(ui).convert('RGB').resize((round(X1-X0)+4,round(Y1-Y0)+4),Image.LANCZOS),(round(X0)-2,round(Y0)-2)); return Image.composite(Image.fromarray((np.asarray(L,float)*(1-.42*s[...,None])).astype('uint8')),base,mask)
I=lambda k:Image.open(f'sb/{k}.png').convert('RGB'); T='#7fe3cf'; Y_='#ffe08a'
A=cap(I('A'),['“Grandma!','It’s LEAKING!”'],'TOMMY',T,y=1660,s=84)
B=screen('B','ui/leak.png')
Cc=cap(I('C'),['“It’s... dry?”'],'TOMMY',T,y=1780,s=84)
Dd=cap(I('D'),['“It’s watercolor, dear.”'],'GRANDMA',y=1790,s=70)
E=cap(I('E'),['“Whoa.”'],'TOMMY',T,y=1790,s=84)
Fz=screen('F','ui/done.png')
G_=cap(I('G'),['“Now THAT','is wet.”'],'GRANDMA',y=1690,s=84)
end=Image.new('RGB',(W,H),'#efe6d2'); ui=Image.open('ui/done.png').convert('RGB').crop((25,280,1615,1868)).resize((860,860)); sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).rectangle((118,330,982,1196),fill=(60,40,20,150)); sh=sh.filter(ImageFilter.GaussianBlur(26)); end.paste(sh,(0,0),sh); end.paste(ui,(110,310)); d=ImageDraw.Draw(end)
ic=Image.open(os.path.expanduser('~/boyama kitabı/icons/icon-512.png')).convert('RGBA').resize((150,150)); mk=Image.new('L',(150,150)); ImageDraw.Draw(mk).rounded_rectangle((0,0,149,149),34,fill=255); end.paste(ic,(W//2-300,1290),mk); d.text((W//2-120,1340),'Paintroom',font=F(80),fill='#1d3a3f',anchor='lm'); d.text((W//2-118,1412),'on the App Store',font=F(38,700),fill='#0f7480',anchor='lm'); d.text((W/2,1530),'Watercolor. Nothing to mop up.',font=F(56),fill='#1d3a3f',anchor='mm')
O=[A,B,Cc,Dd,E,Fz,G_,end]; N=('0–2 sn','2–4 sn','4–5,5 sn','5,5–8,5 sn','8,5–10 sn','10–13 sn','13–16,5 sn','16,5–19 sn')
w,h=540,960; S=Image.new('RGB',(4*w+5*16,2*h+3*16),'#17131a'); ds=ImageDraw.Draw(S)
for i,(o,t) in enumerate(zip(O,N)): o.save(f'sb/kare{i+1}.jpg',quality=93); x=16+(i%4)*(w+16); y=16+(i//4)*(h+16); S.paste(o.resize((w,h),Image.LANCZOS),(x,y)); ds.rounded_rectangle((x+14,y+14,x+196,y+62),12,fill='#17131a'); ds.text((x+105,y+38),t,font=F(28),fill='white',anchor='mm')
S.save('ekran-siziyor-hikaye-kareleri.jpg',quality=92)
