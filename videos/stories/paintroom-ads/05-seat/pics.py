from PIL import Image,ImageDraw,ImageFont
FT='/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf'
def F(s): f=ImageFont.truetype(FT,s); f.set_variation_by_axes([900]); return f
im=Image.new('RGB',(400,770),'#f3f6fb'); d=ImageDraw.Draw(im); c='#e23b2e'
for r in(150,100,50): d.arc((200-r,330-r,200+r,330+r),225,315,fill='#3a4a5c',width=26)
d.ellipse((182,312,218,348),fill='#3a4a5c'); d.line((95,170,305,380),fill=c,width=30); d.text((200,470),'No',font=F(78),fill='#26323f',anchor='mm'); d.text((200,555),'internet',font=F(78),fill='#26323f',anchor='mm'); im.save('ui/phone.png')
for s in 'ABC': im=Image.new('RGB',(200,100),'#f4efe4'); d=ImageDraw.Draw(im); d.rounded_rectangle((4,4,195,95),22,fill='#1c2740'); d.text((100,50),'14'+s,font=F(66),fill='#ffd76a',anchor='mm'); im.save(f'ui/14{s}.png')
