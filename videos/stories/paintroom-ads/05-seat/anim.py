"""blender -b -P anim.py -- outdir WxH spp frames(a-b,c) [step]. Ad 05 on the 24 fps clock; F frames also write mNNNN.png; fNNNN.json = phone positions (A)."""
import os,sys,time,json
HERE5=os.path.expanduser('~/cizgi/paintroom-plane'); _A5=open(HERE5+'/story.py').read(); exec(_A5[:_A5.rindex("if __name__=='__main__':")])
_T=open(os.path.expanduser('~/cizgi/opus56-lab/scene.py')).read(); TL=json.load(open(HERE5+'/voice/timeline.json')); PEN=json.load(open(HERE5+'/ui/pen.json')); FPS=24
_i=_T.index('def key_'); exec(_T[_i:_T.index('\ndef ',_i+5)]); _i=_T.index('def env('); exec(_T[_i:_T.index('\n',_T.index('nz=lambda'))])
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
back=lambda a,b,x:(lambda u:1+2.2*(u-1)**3+1.2*(u-1)**2)(min(1,max(0,(x-a)/(b-a))))
FR=dict(A=(0,60),B=(60,144),F1=(144,204),D=(204,240),F2=(240,288),E=(288,390)); CUR=[None]
# ---- fixes: matt cabin (no sparkle), shoes for Mia
for m_ in(wal,trim,carp,bin_):
    q=m_.node_tree.nodes['Principled BSDF'].inputs; q['Specular IOR Level'].default_value=.12; q['Coat Weight'].default_value=0; q['Roughness'].default_value=max(.8,q['Roughness'].default_value)
_bm=PX['MI'][1]
wal.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*srgb('#cdc5b7'),1)
for sd in(-1,1):
    x_=sd*.34-.25; mesh('shoe',SV*np.array([.40,.62,.40])+np.array([x_,-2.50,-7.05]),SF,mat('mshoe','#d8433f',.45,Coat_Weight=.4),_bm); mesh('sole',SV*np.array([.43,.66,.13])+np.array([x_,-2.52,-7.32]),SF,mat('msole','#f6f1e6',.6),_bm); tube([(x_+.37*np.cos(a),-2.25+.37*np.sin(a),-6.62) for a in np.linspace(0,2*np.pi,30)],.09,mat('msock','#fff8ec',.8),_bm,10)
for sd in(-1,1):
    x_=sd*.34-.25; tube([(x_,-2.27,z) for z in np.linspace(-5.75,-7.2,20)],.335,mat('msock2','#fff8ec',.85),_bm,28); tube([(x_+.31*np.cos(a),-2.27+.31*np.sin(a),-5.78) for a in np.linspace(0,2*np.pi,30)],.045,mat('mstripe','#d8433f',.8),_bm,10)
cb((0,1.0,-6.25),(12,.2,1.9),mat('under','#141c2c',.95),None,0)      # hides the back row's clothes under the seats
for o_ in CB:
    if o_.data.materials and o_.data.materials[0] in(bin_,trim,wal): o_.visible_shadow=False      # soft light on the walls without sparkle
WHO=dict(G=(g,gb,4),TO=(b,tb,9),**{n:(p,B,s_) for (n,(p,B)),s_ in zip(PX.items(),(13,17,21,26,31))}); ES={n:[tuple(e.scale) for e in w[0].eyes] for n,w in WHO.items()}; TALK=dict(G=('gran',),TO=('boy','crowd'),MI=('crowd',),W1=('crowd',),M1=('crowd',),W2=(),PL=())
def talk(e,sp,t,a=1): o=env(sp,t+.02,'open')*a; wd_=env(sp,t+.02,'wide'); e['jaw']+=o*.27; e['stretch']+=o*wd_*.35; e['pucker']+=o*(1-wd_)*.40; e['lipUp']+=o*.28; e['press']*=1-min(1,o*2); return e
def act(n,K,t,bl,loc,**kw):   # K keys: (time, dict of face values with yaw/pitch/roll)
    p,B,q=WHO[n]; e=key_([(a,full(d)) for a,d in K],t)
    for sp in TALK[n]: e=talk(e,sp,t,.75 if n=='MI' else 1)
    e['blink']=blink(t,bl); p.pose(e); k=1-.085*ss(0,.22,e['blink'])
    for eb,s_ in zip(p.eyes,ES[n]): eb.scale=tuple(k*v for v in s_)
    put(p,B,loc,e['yaw']+.014*nz(t,q),e['pitch']+.012*nz(t,q-2),e['roll']+.012*nz(t,q-1))
D_=lambda a,**k:dict(a,**k)
def pen(t):   # stylus tip in css px + lift
    R,Bl,Wg=PEN['red'],PEN['blue'],PEN['wing']; K=[(6.0,(470,840,1)),(6.12,(455,860,1)),(6.44,(R[0],R[1],.25)),(6.50,(R[0],R[1],0)),(6.60,(R[0],R[1],0)),(6.80,(R[0]+18,R[1]-26,.7)),(7.15,(R[0]+24,R[1]-30,.8)),(7.40,(Bl[0],Bl[1],.2)),(7.46,(Bl[0],Bl[1],0)),(7.56,(Bl[0],Bl[1],0)),(8.10,(Wg[0]+40,Wg[1]+40,1)),(8.5,(Wg[0]+32,Wg[1]+34,.9)),(10.0,(Wg[0]+36,Wg[1]+36,.9)),(10.30,(Wg[0],Wg[1],.1)),(10.36,(Wg[0],Wg[1],0)),(10.46,(Wg[0],Wg[1],0)),(10.95,(Wg[0]+150,Wg[1]+215,1)),(12.0,(Wg[0]+165,Wg[1]+230,1))]
    for (a,x),(c,y) in zip(K,K[1:]):
        if a<=t<c: u=(t-a)/(c-a); u=u*u*(3-2*u); return [p*(1-u)+q*u for p,q in zip(x,y)]
    return list(K[-1][1])
def anim(f):
    t=f/24+1e-6; k=[k for k,(a,z) in FR.items() if a<=f<z][0]
    if CUR[0]!=k: shot(k[0]); CUR[0]=k
    j=np.array([nz(t*.5,1),0,nz(t*.5,5)])*.016; hb=.016*np.sin(t*2.2); bp=.012*np.sin(t*11)*(.5+.5*np.sin(t*1.3)); hv=lambda s_:.018*np.sin(t*2.1+s_)
    if k=='A':
        c=dict(smile=.45,browOut=.30,browIn=.2,lidU=.40,lidL=.46,gy=-.38,pitch=.14); act('G',[(0,D_(c,gx=-.10,yaw=-.02,roll=.02)),(.9,D_(c,gx=.10,yaw=.02,roll=.04)),(1.7,D_(c,gx=-.05,yaw=.0,roll=.03,smile=.55)),(2.5,D_(c,gx=.08,yaw=.02,roll=.04,smile=.55))],t,(1.05,),(0,0,-.10+hb)); gtab((.0,-1.9,-2.55+hb),-24,.03)
        c=dict(browIn=1.1,browOut=.8,sad=.5,lidU=1.0,lidL=.68,jaw=.10,stretch=.3); u=ss(1.05,1.35,t); act('TO',[(0,D_(c,gx=.14,gy=.50,yaw=-.02,pitch=-.18,roll=.08)),(.85,D_(c,gx=.18,gy=.50,yaw=.02,pitch=-.20,roll=.10)),(1.12,D_(c,gx=.0,gy=.05,yaw=-.10,pitch=.0,roll=.02,sad=.9,browIn=1.3)),(1.75,D_(c,gx=.0,gy=.0,yaw=-.10,pitch=.06,roll=-.04,sad=1.0,browIn=1.3,lidU=.86)),(2.25,D_(c,gx=-.50,gy=-.25,yaw=-.30,pitch=.04,roll=-.08,browIn=.4,browOut=1.1,sad=.1))],t,(1.10,1.95),(DX-.10,.1,.15+hv(1)))
        w=t*5.2; phone_up('TO',(DX+1.0+.16*np.sin(w)*(1-u),-.75,2.05+.10*np.sin(w*1.3)*(1-u)-.25*u+hv(1)),twist=.12*np.sin(w)*(1-u))
        c=dict(UP,sad=.35,pucker=.25); act('MI',[(0,D_(c,gx=-.15,yaw=.08,pitch=-.20,roll=-.05)),(.9,D_(c,gx=.0,yaw=.14,pitch=-.17,roll=-.02)),(1.6,D_(c,gx=-.20,yaw=.04,pitch=-.22,roll=-.08)),(2.5,D_(c,gx=-.1,yaw=.1,pitch=-.2,roll=-.05))],t,(.75,2.1),(-DX+.15,.1,-.55+hv(2))); w=t*4.4+1; phone_up('MI',(-DX-.95+.14*np.sin(w),-.6,1.25+.08*np.sin(w*1.4)),sd=-1,twist=.12*np.sin(w))
        c=dict(UP,jaw=.10,pucker=.3); act('W1',[(0,D_(c,gx=.2,yaw=.15,pitch=-.15,roll=.10)),(1.2,D_(c,gx=.35,yaw=.24,pitch=-.17,roll=.04)),(2.5,D_(c,gx=.2,yaw=.12,pitch=-.14,roll=.11))],t,(.5,1.8),(-2.6,5.1,3.1+hv(3))); w=t*4.8+2; phone_up('W1',(-1.15+.15*np.sin(w),4.4,5.0+.09*np.sin(w*1.2)),twist=.14*np.sin(w))
        c=dict(UP,furrow=.5,browIn=.2,jaw=.05); act('M1',[(0,D_(c,gx=-.1,yaw=-.05,pitch=-.15,roll=-.06)),(1.0,D_(c,gx=.25,yaw=.06,pitch=-.18,roll=.0)),(2.0,D_(c,gx=.0,yaw=-.06,pitch=-.13,roll=-.08))],t,(1.35,),(.9,5.4,3.35+hv(4))); w=t*5.0+4; phone_up('M1',(2.35+.15*np.sin(w),4.6,5.35+.09*np.sin(w*1.3)),twist=.14*np.sin(w))
        look(np.array((0,-21.9+1.5*ss(-.6,2.7,t),3.0+bp))+j,(0,0,1.35+bp),45,(.9,2.0))
    if k=='B':
        c=dict(browOut=.25,browIn=.2,lidU=.40,lidL=.46); act('G',[(2.5,D_(c,smile=.40,gx=-.05,gy=-.38,yaw=.03,pitch=.13,roll=.04)),(3.5,D_(c,smile=.42,gx=.08,gy=-.38,yaw=.05,pitch=.12,roll=.04)),(4.05,D_(c,smile=.42,gx=.05,gy=-.38,yaw=.05,pitch=.12,roll=.04)),(4.35,D_(c,smile=.40,browOut=.75,browIn=.35,lidU=.52,lidL=.50,gx=.52,gy=.02,yaw=.26,pitch=.03,roll=.04)),(5.45,D_(c,smile=.45,browOut=.80,browIn=.35,lidU=.52,lidL=.50,squint=.15,gx=.52,gy=.02,yaw=.30,pitch=.02,roll=.05)),(5.70,D_(c,smile=.7,browOut=.5,lidU=.42,squint=.2,gx=.05,gy=-.38,yaw=.08,pitch=.12,roll=.04))],t,(3.2,4.20,5.58),(0,0,-.10+hb)); gtab((.03,-1.9,-2.55+hb),-24,.03)
        c=dict(lidL=.64); K=[(2.5,D_(c,browIn=.35,browOut=1.05,furrow=.35,lidU=.90,pucker=.1,jaw=.05,gx=-.55,gy=-.20,yaw=-.44,pitch=.04,roll=-.10)),(3.2,D_(c,browIn=.35,browOut=1.15,furrow=.40,lidU=.95,gx=-.55,gy=-.10,yaw=-.54,pitch=.04,roll=-.17)),(3.9,D_(c,browIn=.45,browOut=1.2,furrow=.3,lidU=.98,gx=-.52,gy=-.10,yaw=-.54,pitch=.02,roll=-.16)),(5.15,D_(c,browIn=.5,browOut=1.2,furrow=.2,lidU=.98,gx=-.50,gy=-.10,yaw=-.52,pitch=.02,roll=-.14)),(5.42,D_(c,browIn=1.0,browOut=1.25,lidU=1.14,lidL=.70,jaw=.38,gx=-.50,gy=-.10,yaw=-.50,pitch=-.04,roll=-.08)),(5.72,D_(c,browIn=.9,browOut=1.2,lidU=1.0,lidL=.66,jaw=.30,gx=-.55,gy=-.42,yaw=-.50,pitch=.12,roll=-.14))]
        ln=ss(2.55,2.95,t); act('TO',K,t,(2.75,4.4),(DX+.10-.15*ln,-.15,.12+hv(1))); sh=.12*np.sin(max(0,t-2.6)*13)*(2.6<t<3.8)*np.exp(-((t-3.2)/.45)**2); phone_up('TO',(DX+1.15+sh*.5,-1.5,-2.35+sh-.12+.06*np.exp(-((t-3.1)/.4)**2)+hv(1)),(1,.1,-.7),twist=sh)
        look(np.array((1.5,-16.5+.9*ss(2.4,6.2,t),.7+bp))+j,(1.5,0,-.45+bp),53,(.9,-.2))
    if k in('F1','F2'):
        x,y,l=pen(t); ST.location=((x/820-.5)*TW,-.045-.18*l,(.5-y/1180)*TH); ST.rotation_euler=(.05*l,.02*np.sin(t*5),.02*np.sin(t*4))
    if k=='D':
        c=dict(smile=.5,browOut=.6,browIn=.35,lidU=.50,lidL=.50); act('G',[(8.5,D_(c,smile=.45,gx=.0,gy=-.25,yaw=.04,pitch=.08,roll=.02)),(8.78,D_(c,smile=.40,browOut=1.0,browIn=.5,lidU=.70,gx=.25,gy=.05,yaw=.10,pitch=.02,roll=.02)),(9.15,D_(c,browOut=1.0,browIn=.5,lidU=.72,gx=.45,gy=.10,yaw=.22,pitch=.02,roll=.04)),(9.5,D_(c,browOut=.95,browIn=.5,lidU=.66,gx=-.45,gy=.10,yaw=-.14,pitch=.03,roll=-.01)),(9.95,D_(c,smile=.6,lidU=.55,gx=-.40,gy=.05,yaw=-.12,pitch=.03,roll=-.01))],t,(9.32,),(0,0,-.35+hb)); gtab((.02,-1.95,-2.85+hb),-22,.02)
        def dn(x,**d): return dict(dict(browOut=.8,browIn=.55,lidU=.70,lidL=.52,smile=.7,gx=x,gy=-.50,jaw=.03),**d)
        hop=lambda s_:.16*np.exp(-((t-8.9-s_)/.10)**2); e1,e2,e3,e4=[1-back(8.5+a_,8.82+a_,t) for a_ in(-.10,-.06,.0,.04)]
        def K3(x,y,p_,r_,**d): return [(8.5,D_(dn(x,**d),yaw=y,pitch=p_,roll=r_)),(8.78,D_(dn(x,**d),yaw=y,pitch=p_,roll=r_)),(8.90,D_(dn(x,**D_(d,browOut=1.2,lidU=.95)),yaw=y,pitch=p_-.12,roll=r_)),(9.4,D_(dn(x,**d),yaw=y,pitch=p_,roll=r_)),(9.95,D_(dn(x*.7,**d),yaw=y*.9,pitch=p_+.03,roll=r_*1.1))]
        act('TO',K3(-.42,-.35,.22,-.26,smile=.6),t,(9.55,),(2.0+1.6*e1,.35,.20+hop(0)+hv(1))); act('MI',K3(.40,.30,.20,.22,smile=1.0,lidU=.80),t,(9.7,),(-1.80-1.6*e2,.75,-.15+hop(.02)+hv(2)))
        act('M1',K3(-.05,-.10,.36,-.10),t,(9.45,),(.95,2.95,2.65-2.6*e3+hop(.05)+hv(3))); act('W1',K3(.25,.14,.34,.12),t,(9.65,),(-1.30,2.95,2.5-2.6*e4+hop(.03)+hv(4)))
        look(np.array((0,-15.9+.8*ss(8.5,10,t),1.4+bp))+j,(.05,0,.40+bp),52,(.9,.6))
    if k=='E':
        T0=15.12; rt=ss(T0,T0+.22,t)-.78*ss(15.62,16.15,t); aw=ss(T0,T0+.15,t)-ss(15.58,15.80,t)
        c=dict(browIn=.05,browOut=.42,lidL=.46); act('G',[(12.0,D_(c,smile=.40,lidU=.42,gx=.0,gy=-.38,yaw=.0,pitch=.12,roll=.02)),(12.55,D_(c,smile=.38,lidU=.42,gx=.0,gy=-.38,yaw=.0,pitch=.11,roll=.02)),(12.80,D_(c,smile=-.10,press=.3,lidU=.44,gx=.0,gy=.03,yaw=.0,pitch=.03,roll=.02)),(15.15,D_(c,smile=-.12,press=.35,lidU=.40,gx=.0,gy=.03,yaw=.0,pitch=.04,roll=.03)),(15.40,D_(c,smile=.55,browOut=.55,lidU=.42,gx=.0,gy=-.38,yaw=.0,pitch=.12,roll=.02)),(16.3,D_(c,smile=.6,browOut=.55,lidU=.42,gx=.05,gy=-.38,yaw=.02,pitch=.12,roll=.02))],t,(12.68,14.35,15.28),(0,0,-.35+hb)); gtab((.02,-1.95,-2.85+hb),-22,.02)
        def dn(x,**d): return dict(dict(browOut=.8,browIn=.55,lidU=.70,lidL=.52,smile=.7,gx=x,gy=-.50,jaw=.05),**d)
        def K4(x,y,p_,r_,ax,**d):   # leaning in -> innocent look away -> creeping back
            a_=dn(x,**d); w_=dict(browOut=1.0,browIn=.7,lidU=.85,lidL=.55,pucker=.65,jaw=.02,gx=ax,gy=.42,yaw=ax*.5,pitch=-.10,roll=0); return [(12.0,D_(a_,yaw=y,pitch=p_,roll=r_)),(13.0,D_(a_,gx=x*.7,yaw=y*.92,pitch=p_+.03,roll=r_*1.05)),(14.2,D_(a_,yaw=y,pitch=p_,roll=r_)),(15.10,D_(a_,yaw=y,pitch=p_,roll=r_)),(15.28,w_),(15.60,w_),(15.90,D_(a_,yaw=y*.9,pitch=p_,roll=r_*.8)),(16.3,D_(a_,yaw=y,pitch=p_,roll=r_))]
        L=lambda b_,d_,s_:tuple(np.array(b_)+np.array(d_)*rt+np.array((0,0,hv(s_)))); u1,u2=[1-back(12.15+a_,12.55+a_,t) for a_ in(0,.18)]
        act('TO',K4(-.42,-.35,.22,-.26,.45,smile=.6),t,(12.9,14.6,15.95),L((2.0,.35,.20),(1.05,0,.12),1)); act('MI',K4(.40,.30,.20,.22,-.45,smile=1.0,lidU=.80),t,(13.4,14.9),L((-1.80,.75,-.15),(-1.05,0,.1),2))
        act('M1',K4(-.05,-.10,.36,-.10,.35),t,(12.7,14.1,15.9),L((.95,2.95,2.65),(.15,1.2,-1.9),3)); act('W1',K4(.25,.14,.34,.12,-.35),t,(13.7,15.0),L((-1.30,2.95,2.5),(-.15,1.2,-1.9),4))
        act('PL',K4(-.25,-.24,.28,-.14,.45,browOut=1.0,jaw=.10),t,(13.1,14.7),tuple(np.array(L((3.35,4.4,3.3),(.35,.6,.45),5))-np.array((0,0,3.6*u1)))); act('W2',K4(.12,.22,.28,.12,-.45),t,(13.9,15.0),tuple(np.array(L((-3.4,4.6,3.6),(-.30,.6,.40),6))-np.array((0,0,3.6*u2))))
        look(np.array((0,-20.9+1.3*ss(12.2,15.0,t),2.6+bp))+j,(0,0,1.05+bp),46,(.9,1.2))
    if k[0]!='F': vis(ST,False)      # the stylus hand is a child of the tablet and comes back with it
    bpy.context.view_layer.update(); return k
B_=st.node_tree.nodes['Principled BSDF'].inputs; EM=(tuple(B_['Emission Color'].default_value),B_['Emission Strength'].default_value)
def green(on): B_['Emission Color'].default_value=(0,1,0,1) if on else EM[0]; B_['Emission Strength'].default_value=6 if on else EM[1]; glow.energy=0 if on else 26
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True); sp=int(a[2]); setup(tuple(int(x) for x in a[1].split('x')),sp); sc.render.resolution_percentage=100; sc.eevee.shadow_ray_count=3; sc.eevee.shadow_pool_size='1024'; sc.eevee.shadow_step_count=8; print('ready',round(time.time()-T0,1) if isinstance(T0,float) else '',flush=True)
    F_=[f for q in a[3].split(',') for f in (range(int(q.split('-')[0]),int(q.split('-')[1])+1,int(a[4]) if len(a)>4 else 1) if '-' in q else [int(q)])]
    for f in F_:
        fn=os.path.abspath(f'{out}/f{f:04d}.png'); mn=os.path.abspath(f'{out}/m{f:04d}.png'); bf=144<=f<204 or 240<=f<288
        if os.path.exists(fn) and (os.path.exists(mn) or not bf): continue
        t_=time.time(); k=anim(f)
        if k=='A': json.dump({n:tuple(world_to_camera_view(sc,cam,D.objects['ph'+n].matrix_world@Vector((0,0,1.05))))[:2] for n in('TO','MI','W1','M1')},open(f'{out}/f{f:04d}.json','w'))
        if bf: json.dump([tuple(world_to_camera_view(sc,cam,TB.matrix_world@Vector(p)))[:2] for p in SC],open(f'{out}/F.json','w'))
        ta=time.time()-t_; sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
        if bf: green(True); sc.eevee.taa_render_samples=6; sc.render.filepath=mn; bpy.ops.render.render(write_still=True); green(False); sc.eevee.taa_render_samples=sp
        print('F',f,k,'anim',round(ta,1),'all',round(time.time()-t_,1),flush=True)
