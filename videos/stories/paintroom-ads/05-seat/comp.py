import sys; W_=open('/Users/canberkasaroglu/cizgi/paintroom-wet/comp.py').read(); exec(W_[:W_.index("A=cap(I('A')")])
sys.path.insert(0,os.path.expanduser('~/cizgi/paintroom-end')); import endcard
def nowifi(im,k):   # little 'no signal' bubble over every phone
    im=im.convert('RGBA'); z=3
    for n,(x,y) in json.load(open(f'sb/{k}_ph.json')).items():
        cx=x*W; cy=(1-y)*H-52; r=54; cx=min(W-r-14,max(r+14,cx)); L=Image.new('RGBA',(2*r*z+30,2*r*z+90)); d=ImageDraw.Draw(L); c=r*z+15
        d.polygon([(c-34,c+r*z-26),(c+34,c+r*z-26),(c,c+r*z+48)],fill='white'); d.ellipse((c-r*z,c-r*z,c+r*z,c+r*z),fill='white')
        for q in(108,72,36): d.arc((c-q,c+52-q,c+q,c+52+q),222,318,fill='#33424f',width=20)
        d.ellipse((c-15,c+36,c+15,c+66),fill='#33424f'); d.line((c-88,c-72,c+88,c+92),fill='white',width=40); d.line((c-88,c-72,c+88,c+92),fill='#e0402f',width=24)
        L=L.resize((L.width//z,L.height//z),Image.LANCZOS); im.paste(L,(round(cx-L.width/2),round(cy-L.height/2)),L)
    return im.convert('RGB')
A=cap(nowifi(I('A'),'A'),['“No internet.','We’re doomed.”'],'TOMMY',T,y=1700,s=84)
B=cap(I('B'),['“How do YOU','have internet?”'],'TOMMY',T,y=1690,s=84)
Cc=cap(I('C'),['“I don’t.”'],'GRANDMA',y=1780,s=96)
F1=cap(screen('F','ui/part.png'),['“Red or blue?”'],'GRANDMA',y=1800,s=84)
Dd=cap(I('D'),['“BLUE!”'],'EVERYONE',T,y=1770,s=120)
F2=screen('F','ui/done.png')
E=cap(I('E'),['“Personal space,','please.”'],'GRANDMA',y=1700,s=84)
IM=Image.open('ui/art_done.png').convert('RGB'); end=endcard.make(IM,['wc/liman-kasabasi','num/sb-santorini','wc/sb-venedik','num/lavanta-tarlasi','wc/sb-papaganlar'],'Works without internet.',62)(6.0)
O=[A,B,Cc,F1,Dd,F2,E,end]; N=('0–3 sn','3–5 sn','5–6,5 sn','6,5–9 sn','9–10,5 sn','10,5–12,5 sn','12,5–15,5 sn','15,5–22,5 sn')
w,h=540,960; S=Image.new('RGB',(4*w+5*16,2*h+3*16),'#17131a'); ds=ImageDraw.Draw(S)
for i,(o,t) in enumerate(zip(O,N)): o.save(f'sb/kare{i+1}.jpg',quality=93); x=16+(i%4)*(w+16); y=16+(i//4)*(h+16); S.paste(o.resize((w,h),Image.LANCZOS),(x,y)); ds.rounded_rectangle((x+14,y+14,x+214,y+62),12,fill='#17131a'); ds.text((x+114,y+38),t,font=F(27),fill='white',anchor='mm')
S.save('koltuk-14b-hikaye-kareleri.jpg',quality=92)
