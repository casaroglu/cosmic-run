"""blender -b -P anim.py -- outdir WxH spp frames(a-b,c) [step]. Ad 06 on the 24 fps clock; E frames also write mNNNN.png"""
import os,sys,time,json
H6=os.path.expanduser('~/cizgi/paintroom-wall'); _A=open(H6+'/story.py').read(); exec(_A[:_A.rindex("if __name__=='__main__':")])
_T=open(os.path.expanduser('~/cizgi/opus56-lab/scene.py')).read(); TL=json.load(open(H6+'/voice/timeline.json')); PEN=json.load(open(H6+'/ui/pen.json'))['pen']; FPS=24
_i=_T.index('def key_'); exec(_T[_i:_T.index('\ndef ',_i+5)]); _i=_T.index('def env('); exec(_T[_i:_T.index('\n',_T.index('nz=lambda'))])
_s=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a)))); back=lambda a,b,x:(lambda u:1+2.2*(u-1)**3+1.2*(u-1)**2)(min(1,max(0,(x-a)/(b-a))))
FR=dict(A=(0,56),B=(56,108),C=(108,158),D=(158,220),E=(220,288),F=(288,336),G=(336,408)); CUR=[None]
WHO=dict(MI=(m,mb,4,'mia'),MO=(mo,B_mo,13,'mom'),LE=(le,B_le,21,'leo')); ES={n:[tuple(e.scale) for e in w[0].eyes] for n,w in WHO.items()}; KID=('MI','LE')
def talk(e,n,t):
    o=env(WHO[n][3],t+.02,'open'); w_=env(WHO[n][3],t+.02,'wide')
    if n in KID: e['jaw']+=o*.30; e['stretch']+=o*w_*.20; e['pucker']+=o*(1-w_)*.22
    else: e['jaw']+=o*.24; e['stretch']+=o*w_*.30; e['pucker']+=o*(1-w_)*.32; e['lipUp']+=o*.25
    e['press']*=1-min(1,o*2); return e
def act(n,K,t,bl,loc,sp=True,**kw):
    p,B,q,_=WHO[n]; e=key_([(a,full(d)) for a,d in K],t); e=talk(e,n,t) if sp else e; e['blink']=blink(t,bl)
    for k_,v_ in kw.items(): e[k_]=e.get(k_,0)+v_
    p.pose(e); k=1-.085*_s(0,.22,e['blink'])
    for eb,s_ in zip(p.eyes,ES[n]): eb.scale=tuple(k*v for v in s_)
    put(p,B,tuple(float(v) for v in loc),e['yaw']+.014*nz(t,q),e['pitch']+.012*nz(t,q-2),e['roll']+.012*nz(t,q-1))
D_=lambda a,**k:dict(a,**k)
# ---------- pointing finger (tip at the origin, forearm to the lower right, viewer at -y)
def pfist(p):
    d=ell(p,(.30,-.36,-1.02),(.27,.20,.34)); d=smin(d,cap(p,(0,.0,-.02),(.06,-.16,-.36),.072,.092),.02); d=smin(d,cap(p,(.06,-.16,-.36),(.16,-.32,-.76),.092,.118),.05)
    for i,(x,z) in enumerate(((.34,-.62),(.48,-.70),(.58,-.82))): d=smin(d,cap(p,(x,-.44,z-.10),(x-.05,-.30,z+.05),.105,.098),.035); d=smin(d,cap(p,(x-.05,-.30,z+.05),(x-.07,-.14,z-.08),.098,.085),.03)
    d=smin(d,cap(p,(.10,-.30,-1.10),(.12,-.22,-.72),.110,.088),.05); return smin(d,cap(p,(.36,-.36,-1.15),(.56,-.42,-1.62),.19,.18),.12)
PT=E_('point',TB); sdfmesh(pfist,(-.2,-.75,-1.75),(.85,.15,.12),.016,m.skin,PT,lambda V:np.tile(m.base*np.array([.98,.84,.80]),(len(V),1))); mesh('n',SV*np.array([.045,.018,.055])+np.array([.004,-.078,-.055]),SF,nail,PT)
tube(spline([(.50,-.40,-1.42),(.62,-.45,-1.85),(1.0,-.55,-2.9),(1.5,-.6,-4.2)],40),np.linspace(.27,.42,40),tee,PT,24); tube([(.51+.25*np.cos(a),-.41+.24*np.sin(a),-1.46+.05*np.cos(a)) for a in np.linspace(0,2*np.pi,40)],.06,tee,PT,12)
# Leo's yellow scribble on the wall behind the brush
zz=[(2.35+.62*(i%2),YW-.14,.35+.24*i) for i in range(7)]; YS=tube(spline(zz,140),.085,D.materials['brpLE'],None,10); _v=np.zeros(len(YS.data.vertices)*3,np.float32); YS.data.vertices.foreach_get('co',_v); _v=_v.reshape(-1,3); _v[:,1]=YW-.125+(_v[:,1]-_v[:,1].mean())*.12; setv(YS,_v)
def anim(f):
    t=f/24+1e-6; k=[k for k,(a,z) in FR.items() if a<=f<z][0]
    if CUR[0]!=k: shot(k); CUR[0]=k
    YS.hide_render=k!='G'; vis(PT,k=='E')
    j=np.array([nz(t*.5,1),0,nz(t*.5,5)])*.016; bp=.012*np.sin(t*11)*(.5+.5*np.sin(t*1.3)); hv=lambda s_:.018*np.sin(t*2.1+s_); L=lambda *a:np.array(a,float)
    if k=='A':
        c=dict(browIn=-.10,browOut=.70,furrow=.40,lidL=.60,press=.2,smile=-.25); lx=1-back(-.12,.42,t)
        act('MO',[(0,D_(c,browIn=.3,furrow=.1,lidU=.70,squint=.1,pucker=.1,gx=-.50,gy=.05,yaw=-.10,pitch=.0,roll=-.10)),(.75,D_(c,browIn=.2,furrow=.2,lidU=.68,squint=.15,pucker=.1,gx=-.45,gy=.05,yaw=-.08,pitch=.0,roll=-.10)),(1.15,D_(c,lidU=.50,squint=.45,pucker=.25,gx=.55,gy=.02,yaw=.26,pitch=.03,roll=-.06)),(1.75,D_(c,lidU=.42,squint=.55,pucker=.20,gx=.62,gy=.02,yaw=.34,pitch=.06,roll=-.10)),(2.35,D_(c,browOut=.95,lidU=.46,squint=.5,pucker=.30,gx=.62,gy=.02,yaw=.36,pitch=.05,roll=-.12))],t,(.95,),(40.05+1.3*lx,.6-.25*_s(1.2,2.2,t),0+hv(0))); rest('MO',-1); rest('MO',1)
        look(L(40.0,-15.5+.9*_s(0,2.4,t),.25+bp)+j,(40.0,0,-.10+bp),72,1.4)
    if k=='B':
        u=back(2.33,2.78,t); c=dict(browOut=.65,browIn=.5,lidU=.86,lidL=.56); z=-.55-3.0*(1-u)+hv(1)+.05*np.sin(max(0,t-2.8)*9)*np.exp(-max(0,t-2.8)*1.5)
        act('MI',[(2.33,D_(c,smile=.95,jaw=.05,yaw=-.05,pitch=-.05,roll=.02,gx=.0,gy=.0)),(2.75,D_(c,smile=1.05,jaw=.10,yaw=-.10,pitch=-.06,roll=.10)),(3.15,D_(c,smile=1.05,jaw=.08,yaw=.04,pitch=-.08,roll=-.04)),(3.6,D_(c,smile=1.15,jaw=.34,yaw=-.06,pitch=-.05,roll=.08)),(4.5,D_(c,smile=1.1,jaw=.24,browOut=.75,yaw=-.10,pitch=-.04,roll=.12))],t,(3.55,),(.75,1.7,z)); w=np.sin((t-2.6)*8.5)*_s(2.7,2.95,t)
        limb('MI',-1,(-1.35-.10*w,.6,-.75+.10*np.cos((t-2.6)*8.5)+(z+.55)*.9),(1,-.1,-.6),twist=.16*w); limb('MI',1,(2.55,.9,-2.35+(z+.55)*.9+.25*_s(3.0,3.3,t)),(1,.2,-.4)); look(L(.1,-19.3+1.0*_s(2.3,4.5,t),1.6+bp)+j,(0,0,.55+bp),54,1.8,19.8)
    if k=='C':
        c=dict(browIn=1.15,browOut=.85,lidL=.62,gx=.05); br=.10*_s(4.55,4.92,t)*(1-_s(5.0,5.9,t)); tw=.35*sum(np.exp(-((t-q)/.035)**2) for q in(4.62,4.74,6.22,6.33))
        act('MO',[(4.5,D_(c,browOut=1.2,smile=-.05,stretch=.25,lidU=1.08,jaw=.24,yaw=-.02,pitch=-.05,roll=.0)),(4.72,D_(c,browOut=1.2,smile=.0,stretch=.35,lidU=1.08,jaw=.18,yaw=-.02,pitch=-.05,roll=.0)),(4.96,D_(c,smile=.45,stretch=.60,lidU=1.0,jaw=.05,yaw=.02,pitch=-.03,roll=.03)),(5.3,D_(c,smile=.55,stretch=.55,lidU=1.0,jaw=.04,yaw=.03,pitch=-.02,roll=.05)),(6.1,D_(c,smile=.66,stretch=.72,lidU=1.0,jaw=.06,yaw=.04,pitch=-.03,roll=.07)),(6.6,D_(c,smile=.70,stretch=.80,lidU=1.06,jaw=.09,yaw=.04,pitch=-.03,roll=.08))],t,(5.05,),(40.0,.3,-.10+br+hv(0)),blinkL=tw); rest('MO',-1); rest('MO',1); look(L(40.0,-15.4+.9*_s(4.5,6.6,t),.1+bp)+j,(40.0,0,-.34+bp),104,1.4)
    if k=='D':
        u=back(6.62,7.12,t); c=dict(browOut=.7,browIn=.6,lidU=.62,lidL=.5); nod=.05*np.exp(-((t-8.45)/.12)**2)
        act('MO',[(6.58,D_(c,smile=.6,gx=.35,gy=-.25,yaw=.50,pitch=.10,roll=.02)),(7.1,D_(c,smile=.7,gx=.35,gy=-.28,yaw=.62,pitch=.14,roll=.04)),(7.75,D_(c,smile=.6,browOut=.95,gx=.35,gy=-.25,yaw=.60,pitch=.12,roll=.08)),(8.5,D_(c,smile=.75,gx=.30,gy=-.40,yaw=.56,pitch=.18,roll=.04)),(9.2,D_(c,smile=.95,lidU=.56,gx=.35,gy=-.25,yaw=.62,pitch=.15,roll=.07))],t,(7.45,),(-1.35,1.3,1.55+hv(0)),pitch=nod)
        c=dict(browOut=.8,browIn=.65,lidU=.88,lidL=.58); act('MI',[(6.58,D_(c,smile=.7,gx=-.35,gy=.25,yaw=-.45,pitch=-.10,roll=-.04)),(6.95,D_(c,smile=.6,gx=-.30,gy=.0,yaw=-.45,pitch=-.02,roll=-.06)),(7.2,D_(c,smile=.55,browOut=1.0,lidU=.95,jaw=.16,gx=-.30,gy=-.45,yaw=-.42,pitch=.10,roll=-.04)),(8.3,D_(c,smile=.65,browOut=1.0,lidU=.95,jaw=.20,gx=-.26,gy=-.45,yaw=-.40,pitch=.12,roll=-.02)),(8.65,D_(c,smile=1.1,browOut=.75,lidU=.88,jaw=.30,gx=-.38,gy=.25,yaw=-.46,pitch=-.08,roll=-.06)),(9.2,D_(c,smile=1.1,browOut=.75,lidU=.86,jaw=.24,gx=-.36,gy=.22,yaw=-.44,pitch=-.07,roll=-.09))],t,(8.45,),(1.50,1.0,-.75+hv(1)+.06*abs(np.sin(max(0,t-8.6)*9))*np.exp(-max(0,t-8.6)*2.5)))
        TB.location=(.12-1.1*(1-u),-.75,-2.62-2.2*(1-u)+hv(0)+.05*np.exp(-((t-8.45)/.12)**2)); TB.rotation_euler=(math.radians(-38),math.radians(4+10*(1-u)),math.radians(158)); tabarm('MO',-1,1,(1,.1,-1)); rest('MO',1); rest('MI',-1); rest('MI',1); look(L(.1,-17.9+.7*_s(6.6,9.2,t),1.7+bp)+j,(.10,0,.42+bp),76,1.4,17)
    if k=='E':
        x,y,l=PEN[f-220]; PT.location=((x/820-.5)*TW,-.052-.16*l,(.5-y/1180)*TH); PT.rotation_euler=(.10*l+.03*nz(t*2,3),-.30+.10*(x-410)/410+.02*nz(t*2,2),0)
    if k=='F':
        dn=_s(12.12,12.58,t); c=dict(browOut=.5,browIn=.6,lidL=.48)
        act('MO',[(12.0,D_(c,smile=.2,pucker=.25,lidU=.12,gx=.05,gy=-.2,yaw=.12,pitch=-.03,roll=.04)),(12.2,D_(c,smile=.3,pucker=.15,lidU=.10,gx=.05,gy=-.2,yaw=.12,pitch=-.04,roll=.04)),(12.6,D_(c,smile=.6,browIn=.8,lidU=.10,gx=.1,gy=-.2,yaw=.14,pitch=-.06,roll=.08)),(13.0,D_(c,smile=.65,browIn=.7,lidU=.14,gx=.1,gy=-.2,yaw=.16,pitch=.0,roll=.11)),(13.45,D_(c,smile=.70,lidU=.36,gx=.25,gy=-.35,yaw=.20,pitch=.08,roll=.13)),(14.05,D_(c,smile=.78,lidU=.36,gx=.25,gy=-.35,yaw=.22,pitch=.11,roll=.14))],t,(),(-1.45,3.2,2.0+hv(0)-.05*_s(12.6,13.1,t)))
        gz=.10*np.sin(t*3.2); c=dict(browOut=.45,browIn=.3,lidU=.52,lidL=.50,gy=-.48,press=.1); act('MI',[(12.0,D_(c,smile=.45,gx=-.08,yaw=-.03,pitch=.20,roll=.05)),(12.9,D_(c,smile=.65,gx=.08,yaw=.03,pitch=.21,roll=.02)),(14.05,D_(c,smile=.75,gx=-.04,yaw=.0,pitch=.19,roll=.06))],t,(12.75,13.75),(.35,-.2,-.60+hv(1)),gx=gz); TB.location=(.35,-2.0,-2.55+hv(1)); tabarm('MI',-1,1,(1,.1,-1)); tabarm('MI',1,-1,(1,.1,-1))
        W0,W1=L(-1.86,1.42,1.02),L(-2.18,1.60,-.30); limb('MO',-1,W0*(1-dn)+W1*dn+L(0,0,hv(0)),(1,-.35,-1.2)); q_=FST['MO',-1].matrix_basis@Vector((.02,-.05,0)); MUG.location=(q_.x+.52,q_.y-.10,q_.z+.05); MUG.rotation_euler=(0,-.06+.32*(1-_s(12.08,12.35,t)),.25); rest('MO',1); look(L(0,-18.3+.6*_s(12,14,t),1.8+bp)+j,(-.25,0,.42+bp),75,1.4,17.5)
    if k=='G':
        fz_=_s(14.98,15.06,t); ph=min(t,15.0); a_=1-fz_*.0; wx,wz=.16*np.sin(ph*13),.20*np.sin(ph*3.1+.6); e_=back(14.55,14.98,t); jmp=.12*np.exp(-((t-15.07)/.06)**2)
        c=dict(lidL=.60); act('LE',[(14.0,D_(c,smile=.95,browOut=.6,browIn=.35,lidU=.84,gx=.50,gy=.45,yaw=.20,pitch=-.12,roll=-.10)),(14.5,D_(c,smile=1.0,browOut=.6,browIn=.35,lidU=.84,jaw=.08,gx=.50,gy=.42,yaw=.18,pitch=-.12,roll=.02)),(14.96,D_(c,smile=1.0,browOut=.6,browIn=.35,lidU=.84,jaw=.08,gx=.50,gy=.45,yaw=.20,pitch=-.12,roll=-.08)),(15.08,D_(c,smile=.0,browOut=1.0,browIn=.8,lidU=1.02,stretch=.30,jaw=.04,gx=.35,gy=.35,yaw=.12,pitch=-.10,roll=.0)),(15.30,D_(c,browOut=.85,browIn=1.0,lidU=.98,stretch=.45,jaw=.05,gx=-.55,gy=.30,yaw=-.10,pitch=-.08,roll=.04)),(16.4,D_(c,browOut=.85,browIn=1.0,lidU=.98,stretch=.40,jaw=.05,gx=-.55,gy=.30,yaw=-.18,pitch=-.10,roll=.08)),(16.62,D_(c,smile=1.0,browOut=.7,browIn=.9,lidU=.90,stretch=.35,jaw=.10,gx=-.50,gy=.30,yaw=-.16,pitch=-.08,roll=.12)),(17.0,D_(c,smile=1.1,browOut=.7,browIn=.9,lidU=.90,stretch=.35,jaw=.12,gx=-.50,gy=.30,yaw=-.16,pitch=-.08,roll=.14))],t,(14.35,15.2,16.5),(.72,2.3,-.55+hv(1)+jmp)); limb('LE',1,(2.26+wx*(1-fz_),2.1,.14+wz*(1-fz_)+jmp),(1,-.3,-.6),twist=.25*np.sin(ph*13+.6)*(1-fz_)); rest('LE',-1)
        c=dict(browIn=-.3,furrow=.5,lidL=.52,press=.4,gx=.3,gy=-.35); act('MO',[(14.5,D_(c,browOut=.6,lidU=.60,yaw=.80,pitch=.06,roll=.0)),(15.0,D_(c,browOut=.7,lidU=.55,yaw=.98,pitch=.12,roll=.0)),(16.45,D_(c,browOut=.75,lidU=.52,yaw=.98,pitch=.14,roll=.0)),(16.7,D_(c,browOut=1.25,browIn=.0,lidU=.50,yaw=.96,pitch=.16,roll=.07)),(17.0,D_(c,browOut=1.25,browIn=.0,lidU=.50,yaw=.96,pitch=.16,roll=.08))],t,(15.55,),(-1.90-2.9*(1-e_),-.2,1.35+hv(0))); rest('MO',1); look(L(.10,-18.4+.7*_s(14.9,17,t),1.9+bp)+j,(.10,0,.95+bp),79,1.6,20)
    bpy.context.view_layer.update(); return k
EM=(tuple(SB['Emission Color'].default_value),SB['Emission Strength'].default_value)
def green(on): SB['Emission Color'].default_value=(0,1,0,1) if on else EM[0]; SB['Emission Strength'].default_value=6 if on else EM[1]
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True); sp=int(a[2]); sc.render.resolution_x,sc.render.resolution_y=[int(x) for x in a[1].split('x')]; sc.eevee.taa_render_samples=sp; print('ready',round(time.time()-T0,1),flush=True)
    F_=[f for q in a[3].split(',') for f in (range(int(q.split('-')[0]),int(q.split('-')[1])+1,int(a[4]) if len(a)>4 else 1) if '-' in q else [int(q)])]
    for f in F_:
        fn=os.path.abspath(f'{out}/f{f:04d}.png'); mn=os.path.abspath(f'{out}/m{f:04d}.png'); bf=220<=f<288
        if os.path.exists(fn) and (os.path.exists(mn) or not bf): continue
        t_=time.time(); k=anim(f)
        if bf: json.dump([tuple(world_to_camera_view(sc,cam,TB.matrix_world@Vector(p)))[:2] for p in SCQ],open(f'{out}/F.json','w'))
        ta=time.time()-t_; sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
        if bf: green(True); sc.eevee.taa_render_samples=6; sc.render.filepath=mn; bpy.ops.render.render(write_still=True); green(False); sc.eevee.taa_render_samples=sp
        print('F',f,k,'anim',round(ta,1),'all',round(time.time()-t_,1),flush=True)
