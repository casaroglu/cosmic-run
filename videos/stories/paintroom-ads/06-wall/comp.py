import sys; W_=open('/Users/canberkasaroglu/cizgi/paintroom-wet/comp.py').read(); exec(W_[:W_.index("A=cap(I('A')")]); sys.path.insert(0,os.path.expanduser('~/cizgi/paintroom-end')); import endcard
C_='#ffb59c'; G_='#8fe0b8'
A=cap(I('A'),['“It’s quiet.','TOO quiet.”'],'MOM',C_,y=1690,s=92)
B=cap(I('B'),['“I made it PRETTY!”'],'MIA',Y_,y=1770,s=88)
Cc=cap(I('C'),['“It’s... beautiful.”'],'MOM',C_,y=1770,s=88)
Dd=cap(I('D'),['“Next time,','paint THIS one.”'],'MOM',C_,y=1700,s=84)
E1=screen('E','ui/s1.png'); E2=screen('E','ui/s3.png')
Ff=cap(I('F'),['“Ahh. Quiet.”'],'MOM',C_,y=1780,s=92)
Gg=cap(I('G'),['“...She started it.”'],'LEO',G_,y=1770,s=88)
end=endcard.make(Image.open('ui/art_done.png').convert('RGB'),['num/ck-unicorn','num/ck-agac-ev','num/ck-dinozor','num/ck-kediler','num/ck-balon'],'Kids mode. Your walls say thanks.',56)(6.0)
O=[A,B,Cc,Dd,E1,Ff,Gg,end]; N=('0–2 sn','2–4 sn','4–6 sn','6–8,5 sn','8,5–11,5 sn','11,5–13,5 sn','13,5–16,5 sn','16,5–23,5 sn')
w,h=540,960; S=Image.new('RGB',(4*w+5*16,2*h+3*16),'#17131a'); ds=ImageDraw.Draw(S)
for i,(o,t) in enumerate(zip(O,N)): o.save(f'sb/kare{i+1}.jpg',quality=93); x=16+(i%4)*(w+16); y=16+(i//4)*(h+16); S.paste(o.resize((w,h),Image.LANCZOS),(x,y)); ds.rounded_rectangle((x+14,y+14,x+214,y+62),12,fill='#17131a'); ds.text((x+114,y+38),t,font=F(27),fill='white',anchor='mm')
S.save('duvar-hikaye-kareleri.jpg',quality=92)
