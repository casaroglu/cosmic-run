"""camera only: how the ground at the look point moves on screen from frame to frame; a jerk = sudden change of speed"""
import film as X,numpy as np
o=[]
for i in range(1,int(X.TOTAL*30)):
    X.world('gap' if X.w('s16','break')+.1<=i/30<X.OVER else 'got');x,z=X.CF((i-.5)/30)[:2];X.cam((i-1)/30);a=X.P(x,z,0);y=X.E_.hgt(x,z);X.cam(i/30);b=X.P(x,z,0);o.append((b[0]-a[0],b[1]-a[1]))
o=np.array(o);j=np.hypot(*np.diff(o,axis=0).T);k=np.argsort(-j)[:6];print('max speed',np.hypot(*o.T).max().round(),'worst jerks (s, px)',[(round((q+2)/30,2),j[q].round(1)) for q in k])
