"""region map: eastern Mediterranean. x=(lon-29)*.766, z=lat-41 (degrees of latitude). Real coastline (Natural Earth 10m), relief sketched by hand."""
import json,os,sys,numpy as np,cv2
from worlds import *
S=30.;KX=.766
q=lambda lo,la:((lo-29.)*KX,la-41.)
R=os.path.expanduser('~/cosmic-run/videos/stories/')
RANGES=[([(6,45),(8,46.3),(11,46.8),(14,47)],1.,1.1),([(14,45.5),(16,44.2),(18.5,43),(20,41.8),(21,40),(21.8,38.8)],.7,.75),([(22.5,43.2),(24.5,42.75),(27,42.8)],.55,.45),([(23.4,41.8),(24.8,41.6)],.5,.5),
 ([(19,49.3),(22,49),(24.5,47.8),(26,46.3),(25.3,45.5),(23,45.4)],.7,.6),([(29,37),(31,37.3),(33,37),(35,37.7),(37,38.3),(40,38.6),(43,38)],.85,.7),([(31.5,40.7),(35,41),(38,40.6),(41,40.9)],.7,.5),([(38,44),(42,43.2),(46,42.3)],1.,.6),
 ([(43,38),(46,35.5),(49,33)],.9,.9),([(35.8,33.2),(36.2,34.5)],.5,.35),([(13,43.3),(14,42),(16,40.5)],.5,.45),([(33.8,28.5),(35,29)],.4,.5),([(9,42.4),(9.1,41.9)],.4,.3)]
def gj(p): return json.load(open(R+p))['features']
def main():
    n=4096;X,Z=grid(n,S);m=np.zeros((n,n),np.float32)
    for f in gj('headlines/_geo/ne_10m_land.geojson'):
        G=f['geometry']
        for p in (G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]):
            a=np.array(p[0])
            if a[:,0].max()<7 or a[:,0].min()>51 or a[:,1].max()<25 or a[:,1].min()>57: continue
            a=np.clip(a,[-15,5],[75,75]);poly(m,[q(*k) for k in a],S)
            for h in p[1:]: 
                if len(h)>12: poly(m,[q(*k) for k in h],S,0.)
    di=dist(m>.5,S);do=dist(m<=.5,S);land=np.clip(m,0,1)
    f=fbm(n,18,8,11);g=fbm(n,40,6,12);r=1-abs(2*fbm(n,34,7,7)-1);mt=np.zeros((n,n),np.float32)
    for L,a,w in RANGES:
        k=np.ones((n,n),np.uint8);cv2.polylines(k,[pts([tuple(p) for p in curve([q(*x) for x in L])],S,n)],False,0,2,cv2.LINE_8,4);d=cv2.distanceTransform(k,cv2.DIST_L2,5)*S/n;mt=np.maximum(mt,a*np.exp(-(d/w/.8)**2))
    h=(.02+.10*f*r+mt*(.05+.30*r*r*f*1.6))*ss(0,.5,di);lat=Z+41
    t=mix(col(134,148,84)[None,None],col(168,162,102),ss(.35,.65,g));t=mix(t,col(84,108,62),ss(.50,.60,f)*ss(38,43,lat)*.9)
    dry=ss(37.5,32.5,lat+(g-.5)*4+np.where(X>4,-.5,0));t=mix(t,col(206,184,130),dry);t=mix(t,col(150,136,104),np.clip(mt*1.1,0,1)*.65);t=mix(t,col(236,236,232),ss(1.02,1.35,mt*(.55+.8*r))*.8)
    nile=np.zeros((n,n),np.float32);line(nile,curve([q(*p) for p in((32.8,25),(32.7,26.2),(31.2,27.3),(30.8,28.8),(31.2,30.1),(30.4,31.4))]),S,.16);dl=np.zeros((n,n),np.float32);poly(dl,[q(31.2,30.05),q(29.9,31.2),q(32.2,31.3)],S);t=mix(t,col(112,140,72),np.clip(cv2.GaussianBlur(np.maximum(nile,dl),(0,0),6),0,1)*.85)
    t=mix(t,col(226,208,160),np.exp(-(di/.05)**2)*.6);t*=shade(h,S,3.2,.45)[...,None]
    sea=mix(col(58,128,142)[None,None],col(20,56,86),ss(0,1.0,do)*.65+ss(.6,3,do)*.35);sea*=(1+.08*(fbm(n,90,4,9)-.5))[...,None];sea+=(np.exp(-(do/.03)**2)*46+np.exp(-((do-.13)/.022)**2)*13)[...,None]
    rv=np.zeros((n,n),np.float32)
    for L in([(10,48.5),(16.4,48.2),(19,47.6),(19,45.6),(21,44.8),(22.6,44),(25.5,43.7),(28,44.3),(29.6,45.2)],[(38.8,38.8),(38.5,36.5),(41,34.6),(44.3,32.5),(47.5,30.9)],[(41,37.8),(43,36.4),(44.4,33.3),(46.5,32),(47.5,30.9)],[(32.8,25),(32.7,26.2),(31.2,27.3),(30.8,28.8),(31.2,30.1),(30.4,31.4)]): line(rv,curve([q(*p) for p in L]),S,.035)
    t=mix(t,col(62,120,142),np.clip(rv,0,1)*.9);save('reg',cv2.resize(h*land*.55,(2048,2048),interpolation=cv2.INTER_AREA),mix(sea,t,land))
    # territory masks, 2048 px, clipped to land
    T=json.load(open('territory.json'));N=2048;L2=cv2.resize(land,(N,N),interpolation=cv2.INTER_AREA);out={}
    for y in('1451','1530','1566','1683'):
        k=np.zeros((N,N),np.float32);[poly(k,[q(*p) for p in P_],S) for P_ in T[y]['polys']]
        out[y]=cv2.GaussianBlur(k*(L2>.45),(0,0),1.1)
    b=np.zeros((N,N),np.float32)
    for f in gj('_borders/world_1400.geojson'):   # the peninsula only, traced coast; other small holdings are left out
        pass
    [poly(b,[q(*p) for p in P_],S) for P_ in T['1451']['byzantine']];b*=(L2>.45);cv2.circle(b,tuple(map(int,pts([q(28.78,41.12)],S,N)[0])),int(.20/S*N*16),1.,-1,cv2.LINE_AA,4);b*=(L2>.45);out['byz']=cv2.GaussianBlur(b,(0,0),1.)
    out['1451']=np.clip(out['1451']-out['byz'],0,1)
    for k in('1530','1566','1683'): out[k]=np.maximum(out[k],np.maximum(out['1451'],out['byz']))
    np.savez('reg_masks.npz',**{k:(np.clip(v,0,1)*255).astype(np.uint8) for k,v in out.items()});cv2.imwrite('reg_look.jpg',np.hstack([cv2.resize(np.clip(mix(sea,t,land),0,255).astype(np.uint8)[::-1],(900,900),interpolation=cv2.INTER_AREA)]+[cv2.cvtColor(cv2.resize(((out[k]*.6+L2*.3)*255).astype(np.uint8)[::-1],(450,900)),cv2.COLOR_GRAY2BGR) for k in('1451','byz','1683')]))
main()
