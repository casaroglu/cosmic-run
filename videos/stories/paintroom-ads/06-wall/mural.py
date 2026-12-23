"""A six-year-old's wall painting, bristly brush strokes. ui/mural.png (transparent) 2400x2000 = 12 x 10 units"""
import numpy as np; from PIL import Image,ImageDraw,ImageFilter
W,H=2400,2000; rg=np.random.default_rng(6); im=Image.new('RGBA',(W,H),(0,0,0,0))
def stroke(P,c,w,drip=0,op=235):
    global im
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(8,int(d[-1]/5)); t=np.linspace(0,d[-1],n); x=np.interp(t,d,P[:,0]); y=np.interp(t,d,P[:,1])
    f=rg.random(4)*6; x+=7*np.sin(t/90+f[0])+3*np.sin(t/31+f[1]); y+=7*np.sin(t/80+f[2])+3*np.sin(t/27+f[3]); tx,ty=np.gradient(x),np.gradient(y); L=np.hypot(tx,ty)+1e-6; nx,ny=-ty/L,tx/L
    c=np.array([int(c[i:i+2],16) for i in(1,3,5)]); lay=Image.new('RGBA',(W,H),(*c,0)); D=ImageDraw.Draw(lay); m=int(w/5)+3
    for k in np.linspace(-.5,.5,m):
        a,b=int(n*.05*rg.random()),n-int(n*.09*rg.random()); col=tuple(np.clip(c*(1+.13*rg.normal()),0,255).astype(int)); ww=max(4,int(w/m*2.2)); q=[(x[i]+nx[i]*k*w,y[i]+ny[i]*k*w) for i in range(a,max(b,a+3))]
        D.line(q,fill=(*col,op),width=ww,joint='curve')
    for _ in range(drip):
        i=rg.integers(n//8,n-1); l=60+190*rg.random(); r=5+4*rg.random(); X,Y=x[i],y[i]+w*.3; D.rounded_rectangle((X-r,Y,X+r,Y+l),r,fill=(*c,op)); D.ellipse((X-r*1.6,Y+l-r*2,X+r*1.6,Y+l+r*1.4),fill=(*c,op))
    im=Image.alpha_composite(im,lay)
def fill(poly,c,w=60):   # scribbled fill, edges show through
    P=np.array(poly,float); y0,y1=P[:,1].min(),P[:,1].max(); S=[]; y=y0+w*.4; s=0
    while y<y1-w*.2:
        X=[]
        for a,b in zip(P,np.roll(P,-1,0)):
            if (a[1]-y)*(b[1]-y)<0: X.append(a[0]+(y-a[1])/(b[1]-a[1])*(b[0]-a[0]))
        if len(X)>=2: l,r=min(X)+w*.3,max(X)-w*.3; S+=[(l,y),(r,y+8)] if s else [(r,y),(l,y+8)]; s^=1
        y+=w*.62
    if len(S)>1: stroke(S,c,w)
circ=lambda x,y,r,a=0,b=6.6,n=40:[(x+r*np.cos(q),y+r*np.sin(q)) for q in np.linspace(a,b,n)]
# rainbow
for i,c in enumerate(('#e0423c','#f08a2c','#f6cb2e','#4fae57','#3f86d6','#8a55b8')): stroke(circ(1130,1120,900-88*i,3.22,6.20),c,84,drip=2 if i in(0,2,4) else 0)
# sun with a face
fill(circ(2060,330,190),'#f9c926',70); stroke(circ(2060,330,190),'#f2a51f',40)
for q in np.linspace(0,6.28,11,endpoint=False): stroke([(2060+240*np.cos(q),330+240*np.sin(q)),(2060+350*np.cos(q),330+350*np.sin(q))],'#f2a51f',40)
for s in(-1,1): stroke(circ(2060+s*66,290,8,n=8),'#3a2a22',30)
stroke(circ(2060,345,85,.35,2.8),'#3a2a22',22)
# clouds
for x,y in((330,300),(1180,210)): [stroke(circ(x+dx,y+dy,62,n=16),'#ffffff',90) for dx,dy in((-110,20),(0,-40),(110,15),(0,40))]
# grass
for i in range(3): stroke([(-20,1840+60*i),(2420,1830+62*i)],'#62b04a',96)
for x in np.arange(30,2400,95): stroke([(x,1860),(x+rg.normal()*18,1745-40*rg.random())],'#4f9a3c',26)
# house
fill([(180,1330),(760,1330),(760,1830),(180,1830)],'#ef8fa8',86); stroke([(180,1330),(760,1330),(760,1830),(180,1830),(180,1320)],'#c9486a',34)
fill([(110,1340),(470,960),(830,1340)],'#d8463a',80); stroke([(110,1340),(470,960),(830,1340),(110,1340)],'#a32f2a',34,drip=1)
fill([(400,1540),(560,1540),(560,1830),(400,1830)],'#5a7fd0',60); stroke(circ(530,1700,6,n=8),'#f6cb2e',24)
for x in(240,620): fill([(x,1420),(x+105,1420),(x+105,1520),(x,1520)],'#bfe6f5',50); stroke([(x,1420),(x+105,1420),(x+105,1520),(x,1520),(x,1415)],'#ffffff',20)
# family: Dad, Mom, Mia  (+ purple cat)
def man(x,y,s,c,hair,skirt=0,curls=0):
    stroke([(x-30*s,y+330*s),(x-45*s,y+520*s)],'#3a2a22',26); stroke([(x+30*s,y+330*s),(x+45*s,y+520*s)],'#3a2a22',26); stroke([(x-150*s,y+190*s),(x,y+140*s),(x+150*s,y+170*s)],'#3a2a22',24)
    fill([(x-55*s,y+100*s),(x+55*s,y+100*s),(x+(120 if skirt else 70)*s,y+350*s),(x-(120 if skirt else 70)*s,y+350*s)],c,int(58*s)); fill(circ(x,y,95*s),'#f6cfae',int(56*s)); stroke(circ(x,y,95*s),'#d99b72',18)
    if curls: [stroke(circ(x+100*s*np.cos(q),y+100*s*np.sin(q),18*s,n=12),hair,22) for q in np.linspace(3.3,6.1,8)]
    elif skirt==2: stroke(circ(x,y,100*s,3.4,6.0),hair,44); [stroke(circ(x+k*95*s,y-92*s,30*s,n=14),hair,34) for k in(-1,1)]
    else: stroke([(x-108*s,y+110*s),(x-112*s,y),(x-60*s,y-92*s),(x+60*s,y-92*s),(x+112*s,y),(x+108*s,y+110*s)],hair,44)
    for k in(-1,1): stroke(circ(x+k*34*s,y-8*s,4,n=6),'#3a2a22',20)
    stroke(circ(x,y+18*s,40*s,.3,2.85),'#c8323a',16)
man(1080,1270,1.05,'#3f8f74','#6b4226',curls=1); man(1400,1310,.98,'#e2684a','#d9a04a',1); man(1700,1470,.72,'#4f8fd8','#f3c14e',2)
stroke(circ(1985,1560,70,n=26),'#8a55b8',70); fill(circ(2110,1690,120),'#8a55b8',80); stroke([(2210,1700),(2300,1640),(2290,1500)],'#8a55b8',36); [stroke([(1985+k*50,1520),(1985+k*66,1440),(1985+k*15,1495)],'#8a55b8',30) for k in(-1,1)]; [stroke([(x,1770),(x,1850)],'#8a55b8',34) for x in(2030,2090,2150,2200)]; fill(circ(1985,1565,62,n=26),'#a676cf',50); [stroke(circ(1985+k*28,1550,4,n=6),'#2a1a30',22) for k in(-1,1)]; stroke(circ(1985,1572,26,.3,2.85),'#2a1a30',12)
# heart, flowers, hand prints
stroke([(1560,1130),(1500,1060),(1450,1110),(1560,1240),(1670,1110),(1620,1060),(1560,1130)],'#e23b52',48,drip=2)
for x,c in((900,'#f08a2c'),(1255,'#e55a93'),(1560,'#f6cb2e')): stroke([(x,1850),(x,1690)],'#3f8f3c',22); [stroke(circ(x+38*np.cos(q),1670+38*np.sin(q),16,n=10),c,34) for q in np.linspace(0,6.28,6,endpoint=False)]; stroke(circ(x,1670,6,n=8),'#7a4a22',30)
def hand(x,y,a,c,s=1.):
    R=lambda u,v:(x+s*(u*np.cos(a)-v*np.sin(a)),y+s*(u*np.sin(a)+v*np.cos(a))); stroke([R(-28,10),R(28,10),R(28,44),R(-28,44)],c,int(56*s),op=215)
    for u,l in((-44,62),(-15,86),(15,90),(44,70)): stroke([R(u,-22),R(u*1.35,-22-l)],c,int(27*s),op=215)
    stroke([R(50,34),R(102,-4)],c,int(27*s),op=215)
hand(140,640,-.3,'#3f86d6'); hand(1720,690,.25,'#e0423c'); hand(2290,900,.4,'#4fae57'); hand(110,860,.1,'#f08a2c')
for _ in range(70): x,y=rg.random(2)*(W,H); r=4+13*rg.random()**2; stroke(circ(x,y,r*.5,n=8),['#e0423c','#3f86d6','#f6cb2e','#8a55b8','#4fae57'][rg.integers(5)],r*1.2)
im=im.filter(ImageFilter.GaussianBlur(1.1)); im.save('ui/mural.png'); bg=Image.new('RGB',(W,H),'#efe6d3'); bg.paste(im,(0,0),im); bg.save('ui/mural_flat.png'); bg.resize((1200,1000)).save('ui/mural_view.jpg',quality=88)
