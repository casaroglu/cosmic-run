import numpy as np; from PIL import Image,ImageDraw,ImageFilter
rng=np.random.default_rng(5); b=Image.open('ui/art_blank.png').convert('RGB'); a=np.asarray(b,float); Image.fromarray(np.clip(255-(255-a)*1.7,0,255).astype('uint8')).save('ui/canvas.png')
b=Image.open('ui/canvas.png'); W=1600; m=Image.new('L',(W,W)); d=ImageDraw.Draw(m)
# one enormous horizontal swipe with ragged bristle ends, splats and drips
nx=np.convolve(rng.normal(0,1,1700),np.ones(7)/7**.5,'same')*26; n2=np.convolve(rng.normal(0,1,1700),np.ones(60)/60**.5,'same')*30
for y in range(230,1230): d.line((150+nx[y]+n2[y]+60*np.sin(y/170),y+45,1450+nx[y+400]+n2[y+300]+50*np.sin(y/140),y-45),fill=255,width=4)
for i in range(130):
    q=rng.random()*2*np.pi; r=rng.uniform(560,860); s=rng.exponential(13)+4; x,y=800+r*np.cos(q),740+r*np.sin(q); d.ellipse((x-s,y-s*.9,x+s,y+s*.9),fill=255)
for x,l in((330,300),(560,180),(690,390),(930,240),(1100,340),(1290,160)): d.rounded_rectangle((x-13,1100,x+13,1150+l),13,fill=255); d.ellipse((x-19,1120+l,x+19,1165+l),fill=255)
m=m.filter(ImageFilter.GaussianBlur(3)); M=np.asarray(m,float)/255; yy,xx=np.mgrid[0:W,0:W]; st=np.interp((yy+.045*xx)%W,np.arange(W),np.convolve(rng.normal(0,1,W),np.ones(9)/9,'same')); c=np.array([246,164,28.])*(1+.22*st)[...,None]; A=np.asarray(b,float)
Image.fromarray(np.clip(A*(1-M[...,None])+c*M[...,None],0,255).astype('uint8')).save('ui/canvas_splat.png')
