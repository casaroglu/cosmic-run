"""Animated shots K1,K2,K6 on the global clock. blender -b -P anim.py -- outdir WxH spp frames(a-b) [step]"""
import os,sys,time,json; HERE=os.path.dirname(os.path.abspath(__file__)); exec(open(HERE+'/story.py').read().split("if __name__=='__main__':")[0])
FPS=24; TL=json.load(open(HERE+'/voice/timeline.json')); SG={s['k']:s for s in TL['segs']}
def key_(K,t):
    ks=sorted({k for _,d in K for k in d}); out={}
    for k in ks:
        p=[(a,d[k]) for a,d in K if k in d]
        if t<=p[0][0]: out[k]=p[0][1]; continue
        if t>=p[-1][0]: out[k]=p[-1][1]; continue
        for (a,x),(c,y) in zip(p,p[1:]):
            if a<=t<c: u=(t-a)/(c-a); u=u*u*(3-2*u); out[k]=x+(y-x)*u; break
    return out
def env(sp,t,k): A=TL['env'][sp][k]; f=max(0,t)*FPS; i=int(f); return float(A[min(i,len(A)-1)]*(1-f%1)+A[min(i+1,len(A)-1)]*(f%1))
blink=lambda t,T:max([0]+[float(np.exp(-((t-c)/.055)**2)) for c in T]); nz=lambda t,s:np.sin(t*2.1+s)*.5+np.sin(t*3.7+s*2.3)*.3+np.sin(t*7.9+s*1.7)*.2
SHOT=dict(K1=(0,2.95),K2=(2.95,6.25),K6=(13.0,17.05)); CUR=[None]
def talk(e,t): o=env('mia',t+.02,'open'); wd=env('mia',t+.02,'wide'); e['jaw']+=o*.34; e['stretch']+=o*wd*.20; e['pucker']+=o*(1-wd)*.22; e['press']*=1-min(1,o*2); return e
def me(K,t,bl,loc,**z):
    e=talk(key_(K,t),t); e['blink']=blink(t,bl); m.pose(e); k=1-.085*ss(.0,.22,e['blink'])
    for eb in m.eyes: eb.scale=(k,k,k)
    m.tongue.hide_render=e['jaw']<.60
    put(m,mb,loc,e['yaw']+.016*nz(t,4),e['pitch']+.014*nz(t,2),e['roll']+.014*nz(t,3))
def hop(o,p0,p1,yaw,t0,t1,t,h=1.3):   # one jump with stretch in the air and a squash on landing
    u=min(1,max(0,(t-t0)/(t1-t0))); o.location=(p0[0]+(p1[0]-p0[0])*u,p0[1]+(p1[1]-p0[1])*u,4*h*u*(1-u)); a=t-t1; q=.20*np.exp(-a*9)*np.cos(a*24) if a>0 else -.10*np.sin(np.pi*u); o.scale=(1+q*.6,1+q*.6,1-q); o.rotation_euler=(0,.18*np.sin(np.pi*u),yaw)
def anim(t):
    k=[k for k,(a,z) in SHOT.items() if a<=t<z][0]
    if CUR[0]!=k: shot(k); CUR[0]=k
    u=t-SHOT[k][0]; j=np.array([nz(t*.5,1),0,nz(t*.5,5)])*.014; hb=.016*np.sin(t*2.2)
    if k=='K1':
        c=dict(browOut=.45,lidL=.54); K=[(0,full(dict(c,smile=.40,browIn=.40,lidU=.80,press=.15,gx=-.27,gy=-.12,yaw=-.22,pitch=.16,roll=.12))),(1.55,full(dict(c,smile=.45,browIn=.40,lidU=.84,press=.15,gx=-.27,gy=-.12,yaw=-.20,pitch=.12,roll=.10))),
            (2.0,full(dict(c,smile=.40,browIn=.42,lidU=.86,press=.15,gx=-.27,gy=-.12,yaw=-.21,pitch=.13,roll=.10))),(2.3,full(dict(c,smile=.12,browIn=.70,browOut=.8,lidU=1.0,gx=-.30,gy=-.10,yaw=-.25,pitch=.16,roll=.16))),(2.9,full(dict(c,smile=.15,browIn=.75,browOut=.8,lidU=.98,gx=-.32,gy=-.14,yaw=-.25,pitch=.17,roll=.19)))]
        me(K,t,(.95,),(1.02,1.9,3.35+hb)); f=ss(1.75,2.55,t); BU.location=(-.62-.16*f,-.9,.04*f); BU.rotation_euler=(0,.115*f+.022*np.sin((t-2.5)*16)*np.exp(-max(0,t-2.5)*7)*(t>2.5),.10); look(np.array((.1,-17+.5*u,3.2))+j,(.16,0,2.62),84,1.1,16.6-.5*u)
    if k=='K2':
        P_=dict(lidU=.80,lidL=.58,browOut=.55,browIn=.45); g_=SG['g1']['s']; a_=SG['m2']['s']
        K=[(2.95,full(dict(P_,smile=.98,jaw=.24,gx=-.04,yaw=-.02,pitch=.0,roll=-.06))),(g_+.35,full(dict(P_,smile=1.0,jaw=.27,gx=-.04,yaw=-.02,pitch=-.03,roll=-.10))),(g_+1.05,full(dict(P_,smile=.95,jaw=.20,gx=-.04,yaw=-.02,pitch=-.02,roll=-.10))),
            (g_+1.42,full(dict(P_,smile=.05,jaw=.06,lidU=1.0,browOut=.9,browIn=.6,gx=-.02,yaw=.0,pitch=-.04,roll=-.03))),(a_-.12,full(dict(P_,smile=.0,jaw=.0,lidU=.90,browOut=.5,browIn=.25,press=.2,gx=.0,yaw=.02,pitch=.0,roll=.0))),(a_+.12,full(dict(P_,smile=.10,jaw=.02,browIn=-.05,browOut=.5,furrow=.25,lidU=.88,yaw=.02,pitch=.09,roll=.04))),(6.0,full(dict(P_,smile=.10,browIn=.0,browOut=.5,furrow=.22,lidU=.84,press=.2,yaw=.03,pitch=.06,roll=.05)))]
        me(K,t,(3.45,5.02),(.42,1.6,4.05+hb)); r_=1-np.exp(-u*9)*np.cos(u*11); n_=ss(a_,a_+.14,t)*(1-ss(a_+.4,a_+.7,t)); TB.location=(.50,-.10-.35*n_,1.30+.36*r_+hb+.05*n_); TB.rotation_euler=(math.radians(-4),math.radians(5+1.2*nz(t,6)),0); look(np.array((0,-17+.35*u,2.9))+j,(.06,0,2.92),76,.9,16.4-.35*u)
    if k=='K6':
        n_=SG['m6']['s']; c=dict(browOut=.60,browIn=.45,lidL=.56); K=[(13.0,full(dict(c,smile=1.0,jaw=.24,lidU=.82,gx=-.12,gy=-.10,yaw=-.14,pitch=.10,roll=.08))),(13.6,full(dict(c,smile=1.0,jaw=.24,lidU=.82,gx=-.10,gy=-.10,yaw=-.12,pitch=.10,roll=.08))),(13.85,full(dict(c,smile=.55,jaw=.12,lidU=.98,browOut=.95,gx=.10,gy=-.14,yaw=.04,pitch=.11,roll=.02))),
            (14.5,full(dict(c,smile=.95,jaw=.26,lidU=.92,browOut=.8,gx=.10,gy=-.16,yaw=.06,pitch=.13,roll=-.02))),(15.3,full(dict(c,smile=1.05,jaw=.30,lidU=.86,gx=.16,gy=-.16,yaw=.10,pitch=.12,roll=-.04))),(n_-.02,full(dict(c,smile=.85,jaw=.10,lidU=.88,gx=-.05,gy=-.10,yaw=-.06,pitch=.02,roll=.05))),(n_+.35,full(dict(c,smile=1.08,jaw=.32,lidU=.86,gx=-.08,gy=-.10,yaw=-.10,pitch=.06,roll=.10))),(17.0,full(dict(c,smile=1.10,jaw=.34,lidU=.84,gx=-.08,gy=-.10,yaw=-.12,pitch=.10,roll=.11)))]
        me(K,t,(13.72,15.45,16.75),(1.05,2.4,3.35+hb)); BU.location=(-1.95,.35,0); BU.rotation_euler=(0,0,.40)
        for o,(x,y,r),l in((BE,(-.80,-1.25,.12),14.02),(RO,(.62,-.45,-.12),14.42),(DU,(1.72,-.60,-.35),14.82),(DI,(2.62,-.05,-.45),15.22)): hop(o,(5.6,y),(x,y),r,l-.42,l,t,.75)
        for i,o in enumerate((BU,BE,RO,DU,DI)):   # everyone wants to be next: a small wave of hops
            q=t-(n_+.45+.09*i)
            for d in(0,.42):
                w_=(q-d)/.30
                if 0<w_<1: o.location.z+=.26*4*w_*(1-w_)
        z=ss(13.0,14.3,t); look(np.array((.2-.1*(1-z),-20,4.2+.35*(1-z)))+j,(.25-.35*(1-z),0,3.72+.85*(1-z)),64+18*(1-z)+1.2*ss(14.3,17,t),1.5,20.0)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True); sc.render.resolution_x,sc.render.resolution_y=[int(x) for x in a[1].split('x')]; sc.eevee.taa_render_samples=int(a[2])
    F_=[f for q in a[3].split(',') for f in (range(int(q.split('-')[0]),int(q.split('-')[1])+1,int(a[4]) if len(a)>4 else 1) if '-' in q else [int(q)])]
    for f in F_:
        if not any(a_<=f/FPS<z_ for a_,z_ in SHOT.values()): continue
        fn=os.path.abspath(f'{out}/f{f:04d}.png')
        if os.path.exists(fn): continue
        t_=time.time(); anim(f/FPS); sc.render.filepath=fn; bpy.ops.render.render(write_still=True); print('F',f,round(time.time()-t_,1),flush=True)
