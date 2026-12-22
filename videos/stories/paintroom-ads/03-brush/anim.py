"""blender -b -P anim.py -- outdir WxH spp frames(a-b,c) [step]. A,B,C,D,F,E on the global clock; F also writes mNNNN.png (screen mask)."""
import os,sys,time,json
_A=open(os.path.expanduser('~/cizgi/paintroom-brush/story.py')).read(); exec(_A[:_A.rindex("if __name__=='__main__':")]); HB=os.path.expanduser('~/cizgi/paintroom-brush')
TL=json.load(open(HB+'/voice/timeline.json')); SG={s['k']:s for s in TL['segs']}; PEN=json.load(open(HB+'/rec/pen.json'))['pen']
SHOT=dict(A=(0,2.9),B=(2.9,5.9),C=(5.9,8.4),D=(8.4,10.9),F=(10.9,14.9),E=(14.9,17.4)); CUR=[None]
glow.specular_factor=0; fill.data.specular_factor=0
def eyefix(p,bl):
    k=1-.085*ss(.0,.22,bl)
    for eb in p.eyes: eb.scale=(k,k,k)
def talk(e,sp,t): o=env(sp,t+.02,'open'); wd_=env(sp,t+.02,'wide'); e['jaw']+=o*.27; e['stretch']+=o*wd_*.35; e['pucker']+=o*(1-wd_)*.40; e['lipUp']+=o*.28; e['press']*=1-min(1,o*2); return e
def me(p,B,sp,K,t,bl,loc,**kw):
    e=key_(K,t); e=talk(e,sp,t) if sp else e; e['blink']=blink(t,bl)+kw.get('shut',0); p.pose(e); eyefix(p,e['blink']); q=4 if p is g else 9; put(p,B,loc,e['yaw']+.014*nz(t,q),e['pitch']+.012*nz(t,q-2),e['roll']+.012*nz(t,q-1))
shot('D'); FL=[o for o in D.objects if o.name.startswith('fl')and o.name[2:3] in('','.')]
LEG={sd:[o for o in PL.children if o.type=='MESH' and o.name.split('.')[0] in('tube','shoe','pom') and np.sign(np.mean([v.co.x for v in o.data.vertices]))==sd] for sd in(-1,1)}
TOW=[o for o in PL.children if o.name.split('.')[0]=='jar']; TOW0=[(tuple(o.location),tuple(o.rotation_euler)) for o in TOW]
def anim(t):
    k=[k for k,(a,z) in SHOT.items() if a<=t<z][0]
    if CUR[0]!=k: shot(k); CUR[0]=k; 
    if k not in'DE' :
        for o in FL: o.hide_render=True
    elif k=='E':
        for o in FL: o.hide_render=False
    else:   # shot('D') just made a fresh set; keep only the first one
        for o in D.objects:
            if o.name.startswith('fl') and o.name[2:3] in('','.'): o.hide_render=o not in FL
    u=t-SHOT[k][0]; j=np.array([nz(t*.5,1),0,nz(t*.5,5)])*.014; hb=.016*np.sin(t*2.2)
    if k=='A':
        w=min(1,t/2.25); w=w*(1.25-.25*w); y=6.9+(2.6-6.9)*w; mv=1-ss(2.1,2.45,t); ph_=t*2*math.pi*1.75; wob=mv*np.sin(ph_); PL.location=(3.95+.05*wob,y,-6.9+.10*mv*abs(np.sin(ph_))); PL.rotation_euler=(.02*mv*np.sin(ph_*2),.035+.055*wob+.05*np.exp(-max(0,t-2.3)*5)*np.sin(max(0,t-2.3)*16),-.10)
        for sd in(-1,1):
            q=np.sin(ph_+(0 if sd>0 else math.pi)); lf=mv*max(0,q)*.42; st_=mv*np.cos(ph_+(0 if sd>0 else math.pi))*.35
            for o in LEG[sd]: o.location=(0,(.25*sd)*1.0-st_,lf-(.28 if sd==1 and not o.name.startswith('tube') else 0))
        put(g,gb,(4.10+.05*wob,y+1.4,-.42+.10*mv*abs(np.sin(ph_))))
        for i,o in enumerate(TOW):
            (x,yy_,z),r=TOW0[i]; o.location=(x+.05*i*np.sin(ph_*.5+i),yy_,z); o.rotation_euler=(0,r[1]+.07*np.sin(ph_*.5+i*.6)*(i+1)*.6,0)
            if i==2: 
                f=max(0,t-2.05); o.location=(x-1.1*f,yy_-2.2*f,z+1.5*f-6.5*f*f); o.rotation_euler=(3.5*f,r[1]-5*f,0)
        c=dict(browIn=.7,lidL=.62); K=[(0,full(dict(c,browOut=.7,lidU=.80,jaw=.05,gx=.30,gy=.10,yaw=.66,pitch=-.08,roll=.0))),(.35,full(dict(c,browOut=.8,lidU=.86,jaw=.05,gx=.33,gy=.10,yaw=.70,pitch=-.10,roll=-.02))),(1.25,full(dict(c,browOut=1.0,lidU=.96,jaw=.16,pucker=.15,gx=.34,gy=.08,yaw=.72,pitch=-.11,roll=-.05))),(2.1,full(dict(c,browOut=1.0,lidU=.98,jaw=.12,gx=.34,gy=.08,yaw=.72,pitch=-.10,roll=-.05))),(2.4,full(dict(c,browOut=1.2,lidU=1.08,jaw=.30,stretch=.2,gx=.30,gy=-.05,yaw=.66,pitch=-.04,roll=-.10)))]
        b_=ss(2.0,2.5,t); me(b,tb,'boy',K,t,(1.12,),(.98-.18*b_,-3.5,-4.0+hb)); look(np.array((2.7,-17.5+.55*u,-1.4))+j,(2.95,2.6,-2.75),51,(.9,3.2))
    if k=='B':
        w=ss(3.0,4.25,t); w=.55*w+.45*min(1,max(0,(t-3.0)/1.25)); dz=-5.3*(1-w); wb=.05*np.exp(-max(0,t-4.25)*5)*np.sin(max(0,t-4.25)*15); BR.location=(1.35,-.75,1.15+dz); BR.rotation_euler=(0,.05+wb,0); FG.location=(1.27,-.75,-1.55+dz)
        a_=SG['g2']['s']; K=[(2.9,full(dict(smile=.75,browOut=.6,browIn=.3,lidU=.60,squint=.35,gx=.34,gy=-.42,yaw=.24,pitch=.12,roll=.05))),(3.45,full(dict(smile=.60,browOut=.7,browIn=.3,lidU=.66,squint=.2,gx=.36,gy=-.05,yaw=.25,pitch=.04,roll=.05))),(4.05,full(dict(smile=.12,browIn=.3,browOut=1.05,lidU=.82,lidL=.54,gx=.38,gy=.34,yaw=.27,pitch=-.12,roll=.04))),(a_-.05,full(dict(smile=-.02,browIn=.25,browOut=1.0,lidU=.76,lidL=.52,press=.2,gx=.38,gy=.34,yaw=.26,pitch=-.11,roll=.05))),(5.3,full(dict(smile=-.05,browIn=.25,browOut=1.05,lidU=.74,lidL=.52,press=.25,gx=.38,gy=.32,yaw=.26,pitch=-.10,roll=.05))),(5.55,full(dict(smile=-.05,browIn=.05,browOut=.35,lidU=.50,lidL=.48,press=.3,gx=-.05,gy=.0,yaw=.03,pitch=.02,roll=.02)))]
        me(g,gb,'gran',K,t,(3.25,4.22,5.42),(-.62,0,-.30+hb)); look(np.array((.1,-15.5+.35*u,.3))+j,(.22,0,-.05),60,(.5,-.2))
    if k=='C':
        dn=ss(7.72,8.02,t); hv_=1-dn; sw=ss(8.02,8.4,t); BR.location=(2.66+.05*hv_*np.sin(t*3.1)+.02*hv_*np.sin(t*23)-.62*dn-2.2*sw,-.75+.05*dn,2.74+.10*hv_*np.sin(t*2.3)+.35*ss(7.5,7.72,t)*(1-dn)-1.15*dn-.6*sw); BR.rotation_euler=(.10,math.pi+.62-.25*sw,0)
    if k=='D':
        sh_=max(0,1-ss(8.78,8.98,t)); c=dict(browIn=.15,browOut=.35,lidU=.50,lidL=.48,press=.3); a_=SG['g3']['s']; K=[(8.4,full(dict(c,smile=-.05,squint=.6,roll=.04))),(9.0,full(dict(c,smile=.0,gx=.0,yaw=.04,pitch=.0,roll=.03))),(10.42,full(dict(c,smile=.02,gx=.0,yaw=.05,pitch=.02,roll=.04))),(10.8,full(dict(c,smile=.42,browOut=.6,gx=.0,yaw=.05,pitch=.03,roll=.06)))]
        me(g,gb,'gran',K,t,(10.55,),(-.98,0,.30+hb),shut=sh_); c=dict(browIn=1.0,lidL=.62,press=.1); K=[(8.4,full(dict(c,browOut=.4,stretch=.35,squint=.5,gx=.0,yaw=-.05,pitch=.03,roll=-.05))),(9.02,full(dict(c,browOut=.9,lidU=1.0,stretch=.3,gx=.0,gy=-.35,yaw=-.06,pitch=.10,roll=-.04))),(9.3,full(dict(c,browOut=.8,lidU=.98,stretch=.35,gx=-.45,yaw=-.30,pitch=.03,roll=-.05))),(10.4,full(dict(c,browOut=.8,lidU=.96,stretch=.35,gx=-.45,yaw=-.32,pitch=.03,roll=-.05))),(10.7,full(dict(c,browOut=.7,lidU=.90,stretch=.4,gx=.0,gy=.0,yaw=.0,pitch=.0,roll=-.08)))]
        me(b,tb,None,K,t,(9.65,),(1.28,.5,-.02+hb),shut=max(0,1-ss(8.88,9.05,t))); q=.06*np.exp(-u*6)*np.cos(u*24); CV.rotation_euler=(q,0,q*.4); BR.location=(-2.05,-.5,1.35+hb); look(np.array((0,-19+.4*u,.3))+j,(-.12,0,-.75),66,(.7,-.6))
    if k=='F':
        x,y,l=PEN[min(len(PEN)-1,int(round((t-10.9)*FPS)))]; ST.location=((x/820-.5)*TW,-.045-.16*l,(.5-y/1180)*TH); ST.rotation_euler=(.05*l,0,.05*np.sin(t*5)*.4)
    if k=='E':
        a_=SG['g6']['s']; dn=ss(15.55,16.5,t); TB.location=(-.35,-2.15,-2.42-.62*dn+hb+.05*np.sin(max(0,t-16.5)*20)*np.exp(-max(0,t-16.5)*8)*(t>16.5)); c=dict(lidL=.5); K=[(14.9,full(dict(c,smile=.6,browOut=.5,browIn=.4,lidU=.50,squint=.4,gx=.0,gy=-.32,yaw=.0,pitch=.13,roll=.02))),(a_,full(dict(c,smile=.55,browOut=.6,browIn=.4,lidU=.58,squint=.3,gx=.0,gy=.0,yaw=.05,pitch=.03,roll=.05))),(15.9,full(dict(c,smile=.55,browOut=.6,browIn=.4,lidU=.58,squint=.3,gx=.0,gy=-.05,yaw=.05,pitch=.04,roll=.06))),(16.95,full(dict(c,smile=.85,browOut=.65,browIn=.4,lidU=.56,squint=.5,gx=.0,gy=.0,yaw=.06,pitch=.02,roll=.08)))]
        me(g,gb,'gran',K,t,(15.05,16.4),(-.35,0,-.35+hb)); s_=np.sin((t-14.9)*2*math.pi*.85); X,Yy=4.35,5.4; dx=.38*s_; BR.location=(X-.92+dx*1.35,Yy-1.5,-4.75+.10*s_*s_); BR.rotation_euler=(.10,math.pi+.30+.05*s_,0); FT_.location=(X-.12+dx*.75,Yy-1.25,-2.15); FT2.location=(X+.24+dx*.45,Yy-1.13,-.98); FT_.rotation_euler=FT2.rotation_euler=(0,.30+.05*s_,0)
        K=[(14.9,full(dict(smile=-.3,sad=.5,browIn=.8,browOut=.1,lidU=.42,lidL=.5,gx=-.2,gy=-.45,jaw=.04,yaw=-.25,pitch=.22,roll=.10)))]; K+= [(16.7,K[0][1]),(17.0,full(dict(smile=-.25,sad=.4,browIn=.3,browOut=.5,furrow=.3,lidU=.56,gx=-.42,gy=-.05,yaw=-.34,pitch=.08,roll=.06)))]; me(b,tb,None,K,t,(15.6,16.75),(X+.22*dx,Yy,.35+hb)); b.root.rotation_euler[1]+=.05*s_
        look(np.array((.85,-15.5+.35*u,.4))+j,(1.16,0,-1.25),50,(1.1,.3))
    bpy.context.view_layer.update(); return k
B_=st.node_tree.nodes['Principled BSDF'].inputs
def green(on): B_['Emission Color'].default_value=(0,1,0,1) if on else (1,.93,.82,1); B_['Emission Strength'].default_value=6 if on else .9; glow.energy=0 if on else 26
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True); sp=int(a[2]); setup(tuple(int(x) for x in a[1].split('x')),sp); sc.render.resolution_percentage=100
    F_=[f for q in a[3].split(',') for f in (range(int(q.split('-')[0]),int(q.split('-')[1])+1,int(a[4]) if len(a)>4 else 1) if '-' in q else [int(q)])]
    for f in F_:
        fn=os.path.abspath(f'{out}/f{f:04d}.png'); mn=os.path.abspath(f'{out}/m{f:04d}.png')
        if os.path.exists(fn) and (os.path.exists(mn) or not 10.9<=f/FPS<14.9): continue
        t_=time.time(); k=anim(f/FPS+1e-6); sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
        if k=='F': green(True); sc.eevee.taa_render_samples=6; sc.render.filepath=mn; bpy.ops.render.render(write_still=True); green(False); sc.eevee.taa_render_samples=sp
        print('F',f,k,round(time.time()-t_,1),flush=True)
