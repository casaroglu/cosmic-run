import json,os; from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np; DD=os.path.expanduser('~/cizgi/paintroom-dede/'); src=open(DD+'comp.py').read(); exec(src[:src.index('Q=[(x*W')])
exec(src[src.index('def cap('):src.index('u2,u3,u4=')])
Q=[(x*W,(1-y)*H) for x,y in json.load(open('sb/F.json'))]; bl,br,tr,tl=Q; X0,Y0,X1,Y1=tl[0],tl[1],br[0],br[1]
base=Image.open('sb/F.png').convert('RGB'); m=np.asarray(Image.open('sb/F_mask.png').convert('RGB'),float); mask=Image.fromarray((np.clip((m[...,1]-m[...,0]-12)/18,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))
_o=np.asarray(mask.point(lambda v:255-v)).copy(); _o[:int(Y0)+6]=0; _o[int(Y1)-6:]=0; _o[:,:int(X0)+6]=0; _o[:,int(X1)-6:]=0   # soft contact shadow of the hand and stylus on the glass
_s=np.roll(np.roll(np.asarray(Image.fromarray(_o).filter(ImageFilter.GaussianBlur(16)),float),20,0),-12,1)/255; SHD=1-.42*_s[...,None]
def screen(ui): L=Image.new('RGB',(W,H)); L.paste(ui.resize((round(X1-X0)+4,round(Y1-Y0)+4),Image.LANCZOS),(round(X0)-2,round(Y0)-2)); return Image.composite(Image.fromarray((np.asarray(L,float)*SHD).astype('uint8')),base,mask)
I=lambda k:Image.open(f'sb/{k}.png').convert('RGB'); T='#7fe3cf'; Y_='#ffe08a'
def two(im,a,b,y,s=60):   # Tommy asks, Grandma answers
    d=ImageDraw.Draw(im); d.text((W/2,y-80),'TOMMY',font=F(34,800),fill=T,anchor='mm',stroke_width=6,stroke_fill='#1a1216'); d.text((W/2,y),a,font=F(s),fill='white',anchor='mm',stroke_width=9,stroke_fill='#1a1216'); d.text((W/2,y+s+36),b,font=F(s),fill=Y_,anchor='mm',stroke_width=9,stroke_fill='#1a1216'); return im
A=two(I('A'),'“Grandma?”','“I’m painting!”',1752,66)
B=cap(I('B'),['“...One brush?”'],'GRANDMA',y=1330)
Cc=I('C'); q=json.load(open('sb/C.json')); q=[(x*W,(1-y)*H) for x,y in q]; u,v=(38.4+.796*1523.2)/1600,(38.4+.330*1523.2)/1600; cx=q[3][0]+(q[2][0]-q[3][0])*u; cy=q[3][1]+(q[0][1]-q[3][1])*v; print('33 at',cx,cy); d=ImageDraw.Draw(Cc)
for w_,c in((20,'#1a1216'),(10,'#ff3d2e')): d.ellipse((cx-62-w_/2,cy-62-w_/2,cx+62+w_/2,cy+62+w_/2),outline=c,width=w_)
Cc=cap(Cc,['“Which one was','thirty-three?”'],'TOMMY',T,y=1500)
Dd=cap(I('D'),['“All of them. Now.”'],'GRANDMA',y=1790,s=74)
P=Image.open('ui/part.png').convert('RGB'); U=cap(screen(P),['“Tap. Tap.','Oh, I like this.”'],'GRANDMA',y=1690,s=70)
E=cap(I('E'),['“And it fits','in my bag.”'],'GRANDMA',y=1690)
end=Image.new('RGB',(W,H),'#efe6d2'); ui=Image.open('ui/done.png').convert('RGB').crop((25,280,1615,1868)).resize((860,860)); sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).rectangle((118,330,982,1196),fill=(60,40,20,150)); sh=sh.filter(ImageFilter.GaussianBlur(26)); end.paste(sh,(0,0),sh); end.paste(ui,(110,310)); d=ImageDraw.Draw(end)
ic=Image.open(os.path.expanduser('~/boyama kitabı/icons/icon-512.png')).convert('RGBA').resize((150,150)); mk=Image.new('L',(150,150)); ImageDraw.Draw(mk).rounded_rectangle((0,0,149,149),34,fill=255); end.paste(ic,(W//2-300,1290),mk); d.text((W//2-120,1340),'Paintroom',font=F(80),fill='#1d3a3f',anchor='lm'); d.text((W//2-118,1412),'on the App Store',font=F(38,700),fill='#0f7480',anchor='lm'); d.text((W/2,1530),'Paint by numbers. No mess.',font=F(58),fill='#1d3a3f',anchor='mm')
O=[A,B,Cc,Dd,U,E,end]; N=('0–3 sn','3–6 sn','6–8 sn','8–10 sn','10–14 sn','14–16,5 sn','16,5–19 sn')
w,h=540,960; S=Image.new('RGB',(4*w+5*16,2*h+3*16),'#17131a'); ds=ImageDraw.Draw(S)
for i,(o,t) in enumerate(zip(O,N)): o.save(f'sb/kare{i+1}.jpg',quality=93); x=16+(i%4)*(w+16); y=16+(i//4)*(h+16); S.paste(o.resize((w,h),Image.LANCZOS),(x,y)); ds.rounded_rectangle((x+14,y+14,x+196,y+62),12,fill='#17131a'); ds.text((x+105,y+38),t,font=F(28),fill='white',anchor='mm')
S.save('tek-firca-hikaye-kareleri.jpg',quality=92)
