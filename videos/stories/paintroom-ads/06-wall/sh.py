from PIL import Image; import sys
L=sys.argv[2:]; I=[Image.open(f).convert('RGB') for f in L]; w,h=I[0].size; n=min(4,len(L)) if w<h else 2; S=Image.new('RGB',(n*w,-(-len(L)//n)*h))
for i,q in enumerate(I): S.paste(q,(i%n*w,i//n*h))
S.thumbnail((1700,1700)); S.save(sys.argv[1],quality=90)
