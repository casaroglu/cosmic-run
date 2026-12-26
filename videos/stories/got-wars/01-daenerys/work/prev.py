"""prev.py name seg:frac ... -> name.jpg contact sheet (same code path as the film)"""
import sys,cv2,numpy as np,film as X
o=[]
for q in sys.argv[2:]:
    i,f=q.split(':');s=X.BY[i];t=s['a']+(s['b']-s['a'])*float(f);X.frame(t);m=cv2.resize(X.fb[:1620,:,:3],(432,648),interpolation=cv2.INTER_AREA);cv2.putText(m,f'{q} {t:.1f}',(250,20),0,.5,(255,255,255),1);o.append(m)
while len(o)%5: o.append(np.zeros_like(o[0]))
cv2.imwrite(sys.argv[1]+'.jpg',np.vstack([np.hstack(o[i:i+5]) for i in range(0,len(o),5)]),[1,88])
