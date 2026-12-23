"""Shared Paintroom ending (7 s): the ad's own picture big for 1.5 s, then it shrinks into a 2x3 wall with five detailed pages painted with the app's real watercolor tool.
card=make(main_image,[ids],line); card(u) -> PIL image, u = seconds since the card starts"""
import os; from PIL import Image,ImageDraw,ImageFont,ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__)); W,H=1080,1920; LEN=7.0; FT='/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf'; BG='#efe6d2'
def F(s,w=900): f=ImageFont.truetype(FT,s); f.set_variation_by_axes([w]); return f
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
T,GAP=400,24; X0=(W-2*T-GAP)//2; SLOT=[(X0+(T+GAP)*(i%2),76+(T+GAP)*(i//2)) for i in range(6)]
def pic(im,s):   # float-sized picture with soft shadow, RGBA with 40 px margin
    m=40; o=Image.new('RGBA',(s+2*m,s+2*m)); ImageDraw.Draw(o).rectangle((m+4,m+12,m+s-4,m+s+10),fill=(60,40,20,150)); o=o.filter(ImageFilter.GaussianBlur(14)); o.paste(im.resize((s,s),Image.LANCZOS),(m,m)); return o
def make(main,ids,line,size=62):
    main=main.convert('RGB'); P=[pic(Image.open(f'{HERE}/{i if "/" in i else "wc/"+i}.png').convert('RGB'),T) for i in ids]; big={}
    icon=Image.open('/Users/canberkasaroglu/boyama kitabı/icons/icon-512.png').convert('RGBA').resize((168,168),Image.LANCZOS); mk=Image.new('L',(168,168)); ImageDraw.Draw(mk).rounded_rectangle((0,0,167,167),38,fill=255)
    foot=Image.new('RGBA',(W,360)); foot.paste(icon,(W//2-330,0),mk); d=ImageDraw.Draw(foot); d.text((W//2-128,56),'Paintroom',font=F(96),fill='#1d3a3f',anchor='lm'); d.text((W//2-124,136),'on the App Store',font=F(44,700),fill='#0f7480',anchor='lm'); d.text((W/2,258),line,font=F(size),fill='#1d3a3f',anchor='mm')
    def card(u):
        im=Image.new('RGB',(W,H),BG); k=ss(1.5,2.15,u); s=900+12*min(1.5,max(0,u))/1.5; s=round(s+(T-s)*k); cx=W/2+(SLOT[0][0]+T/2-W/2)*k; cy=720+(SLOT[0][1]+T/2-720)*k
        for i,p in enumerate(P):
            a=ss(1.95+.17*i,2.35+.17*i,u)
            if a<=0: continue
            x,y=SLOT[i+1]; q=p
            if a<1: n=round(p.size[0]*(.86+.14*a)); q=p.resize((n,n),Image.BICUBIC); q.putalpha(q.getchannel('A').point(lambda v:int(v*a)))
            im.paste(q,(round(x+T/2-q.size[0]/2),round(y+T/2-q.size[1]/2)),q)
        if s not in big: big[s]=pic(main,s)
        q=big[s]; im.paste(q,(round(cx-q.size[0]/2),round(cy-q.size[1]/2)),q)
        im.paste(foot,(0,round(1250+122*k)),foot); z=1+.012*ss(2.6,7.4,u)*1.0
        if z>1: im=im.transform((W,H),Image.AFFINE,(1/z,0,(W-W/z)*.5,0,1/z,(H-H/z)*.42),Image.BICUBIC)
        return im
    return card
