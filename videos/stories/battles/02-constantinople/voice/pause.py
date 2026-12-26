"""adds .5 s of air in e2 before 'So is the second' (run once after align.py)"""
import json,numpy as np,soundfile as sf
x,sr=sf.read('line/e2.wav');W=json.load(open('words.json'));D=json.load(open('dur.json'));w=W['e2']
i=[a[0] for a in w].index('So');assert w[i][1]-w[i-1][2]<.6,'already done'
a,b=int((w[i-1][2]+.02)*sr),int((w[i][1]-.02)*sr);e=np.convolve(x[a:b]**2,np.ones(480)/480,'valid');m=a+int(e.argmin())+240
g=np.zeros(int(.5*sr));l,r=x[:m].copy(),x[m:].copy();n=200;l[-n:]*=np.linspace(1,0,n);r[:n]*=np.linspace(0,1,n)
sf.write('line/e2.wav',np.concatenate([l,g,r]),sr);D['e2']=round(D['e2']+.5,3)
for q in w[i:]: q[1]=round(q[1]+.5,3);q[2]=round(q[2]+.5,3)
json.dump(D,open('dur.json','w'));json.dump(W,open('words.json','w'));print(D['e2'],w[-5:])
