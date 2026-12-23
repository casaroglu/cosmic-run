import sys,glob; from PIL import Image,ImageDraw
F=sorted(glob.glob(sys.argv[1]+'/f*.png')); n=int(sys.argv[2]) if len(sys.argv)>2 else 7; w=280; h=498
S=Image.new('RGB',(n*w,((len(F)+n-1)//n)*h))
for i,f in enumerate(F): im=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(im).text((8,8),f[-8:-4],fill='yellow',font_size=22); S.paste(im,((i%n)*w,(i//n)*h))
S.save('chk.jpg',quality=92)
