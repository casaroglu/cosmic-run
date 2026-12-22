from PIL import Image,ImageDraw,ImageFont; import subprocess
def F(s,w=900): f=ImageFont.truetype('/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf',s); f.set_variation_by_axes([w]); return f
B=Image.new('RGB',(2400,1180),'#14161d'); d=ImageDraw.Draw(B); d.text((40,28),'Aynı an: 2031, büyükanneye sahte telefon',font=F(52),fill='white')
def cell(im,box,x,y,lab,col):
    im=im.crop(box).resize((560,440),Image.LANCZOS); B.paste(im,(x,y)); d.rounded_rectangle((x+14,y+380,x+34+d.textlength(lab,font=F(32)),y+426),12,fill='#14161d'); d.text((x+24,y+403),lab,font=F(32),fill=col,anchor='lm')
for i,(t,l) in enumerate(((40.4,'mutlu'),(43.4,'mutlu'),(45.0,'mutlu'),(46.1,'şaşkın'))):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i','/Users/canberkasaroglu/cizgi/ai-future-long/out/IAskedClaude_LONG_AI_5_10_20_50.mp4','-frames:v','1','/tmp/_b.png'],check=True); im=Image.open('/tmp/_b.png').convert('RGB'); cell(im,(110,200,110+760,200+597),40+i*585,160,l,'#ff8d84')
for i,(f,l,b) in enumerate(((20,'sevinç',(300,20,1293,800)),(56,'korku',(300,20,1293,800)),(114,'keder, gözyaşı',(150,0,1295,900)),(176,'şok',(290,0,1435,900)))):
    cell(Image.open(f'final/f{f:04d}.png').convert('RGB'),b,40+i*585,660,l,'#8ff0b0')
d.text((40,108),'ÖNCE',font=F(34),fill='#ff8d84'); d.text((40,612),'SONRA',font=F(34),fill='#8ff0b0'); d.text((40,1118),'Yüz, saç, örgü, oda, ışık ve oyunculuk kodla üretildi; hazır model ya da video üreten yapay zekâ yok.',font=F(30,700),fill='#c9ccd6'); B.save('board.jpg',quality=93)
