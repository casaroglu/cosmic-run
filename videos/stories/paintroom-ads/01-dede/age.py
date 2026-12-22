import sys; from PIL import Image; import numpy as np
a=np.asarray(Image.open(sys.argv[1]).convert('RGB'),float)/255; a=a**.92; a=(a-.5)*1.10+.52; a=a*np.array([1.05,.985,.88])+np.array([.015,.008,.0]); g=np.random.default_rng(0).normal(size=a.shape[:2])[...,None]*.010
Image.fromarray((np.clip(a+g,0,1)*255).astype('uint8')).save(sys.argv[2],quality=95)
