import numpy as np,math
def curve(P,m=40):
    P=np.array([P[0]]+list(P)+[P[-1]],float);o=[]
    for i in range(1,len(P)-2):
        for t in np.linspace(0,1,m,endpoint=False):
            a,b,c,d=P[i-1:i+3];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o.append(P[-2]);return np.array(o)
def beckx(z): return -600+62*math.sin(z/170)+32*math.sin(z/71+1)+((z-500)**2/1500 if z>500 else 0)
