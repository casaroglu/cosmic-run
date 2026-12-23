"""blender -b -P anim.py -- outdir WxH spp frames(a-b,c) [step]. Shots A..G on the global 24 fps clock; B and F also write mNNNN.png (screen mask)."""
import os,sys,time,json
HW=os.path.expanduser('~/cizgi/paintroom-wet'); _A=open(HW+'/story.py').read(); exec(_A[:_A.rindex("if __name__=='__main__':")])
_P=open(os.path.expanduser('~/cizgi/paintroom-brush/anim.py')).read(); TL=json.load(open(HW+'/voice/timeline.json')); PEN=json.load(open(HW+'/rec/pen.json'))['pen']
FR=dict(A=(0,51),B=(51,96),C=(96,134),D=(134,207),E=(207,240),F=(240,312),G=(312,408)); CUR=[None]; glow.specular_factor=0; fill.data.specular_factor=0
exec(_P[_P.index('def eyefix'):_P.index("shot('D'); FL=")])
exec(open(HW+'/arms.py').read())
DP=[E_(f'DP{i}') for i in range(14)]; WS=[E_(f'WS{i}') for i in range(26)]
for i,e_ in enumerate(DP): drop_(0,0,0,(.13,.11,.12,.10)[i%4],e_)
[drop_(0,0,0,.10,e_) for e_ in WS]; ALL+=DP+WS
_r=np.random.default_rng(4); SPL=[((-1,1)[i%2]*_r.uniform(.3,3.8),_r.uniform(2.6,7.2),_r.uniform(-1.6,.0),_r.uniform(.45,1.15),_r.uniform(-.35,.35)) for i in range(26)]
def mixk(K,t):   # smooth keyed tuples
    if t<=K[0][0]: return np.array(K[0][1],float)
    for (a,x),(c,y) in zip(K,K[1:]):
        if a<=t<c: u=(t-a)/(c-a); u=u*u*(3-2*u); return np.array(x,float)*(1-u)+np.array(y,float)*u
    return np.array(K[-1][1],float)
def anim(f):
    t=f/24+1e-6; k=[k for k,(a,z) in FR.items() if a<=f<z][0]
    if CUR[0]!=k: shot(k); CUR[0]=k
    for o in ARM.values(): o.hide_render=True
    u=t-FR[k][0]/24; j=np.array([nz(t*.5,1),0,nz(t*.5,5)])*.014; hb=.016*np.sin(t*2.2)
    if k=='A':
        UL.data.energy=9
        sh=1-.45*ss(1.3,1.7,t); q=np.array([np.sin(t*47),0,np.sin(t*53+1)])*.018*sh; TB.location=(.06+q[0]*1.6,-1.75,-2.50+q[2]*1.6+hb); TB.rotation_euler=(math.radians(-20),.05+.012*np.sin(t*44)*sh,math.pi)
        c=dict(browIn=1.0,browOut=1.15,lidU=1.12,lidL=.74,sad=.2,lipUp=.3); K=[(0,full(dict(c,jaw=.34,stretch=.3,gx=.0,gy=-.35,yaw=.04,pitch=.12,roll=.05))),(.14,full(dict(c,jaw=.22,stretch=.35,gx=.0,gy=-.05,yaw=.05,pitch=-.04,roll=.09))),(.62,full(dict(c,jaw=.18,stretch=.35,gx=.10,gy=-.05,yaw=.08,pitch=-.05,roll=.08))),(.85,full(dict(c,jaw=.20,stretch=.4,gx=.0,gy=-.15,yaw=.02,pitch=.03,roll=.03))),(1.35,full(dict(c,jaw=.20,stretch=.45,gx=.0,gy=-.10,yaw=.0,pitch=.03,roll=.0))),(1.6,full(dict(c,jaw=.12,stretch=.7,gx=.0,gy=-.55,yaw=-.02,pitch=.12,roll=-.03)))]
        me(b,tb,'boy',K,t,(1.52,),(q[0],0,q[2]*.5+hb)); 
        for n,sd in(('bL',1),('bR',-1)): tab_arm(ARM[n],sd,shoulder(tb,-sd),(-sd*.8,.1,-1))
        look(np.array((-.25,-11.9+.9*ss(0,2.1,t),-.1))+j,(0,0,-.42),66,(.45,-.6))
    if k=='B':
        L=mixk([(2.12,(1.5,-.55,-1.5)),(2.42,(.32,-.05,-.20)),(2.58,(.30,-.05,-.24)),(2.72,(.20,-.30,-.30)),(2.86,(.12,-.05,-.42)),(3.0,(.14,-.05,-.46)),(3.13,(.30,-.32,-.40)),(3.27,(.46,-.05,-.34)),(3.38,(.44,-.05,-.40)),(3.5,(.34,-.28,-.30)),(3.62,(.28,-.05,-.22)),(4.0,(.26,-.05,-.40))],t); L[0]+=.05*np.sin((t-3.6)*30)*(t>3.62); S2.location=tuple(L)
    if k=='C':
        r_=ss(3.98,4.30,t); FT3.location=(1.28+.03*np.sin(t*3),-1.0,-1.15-3.6*(1-r_)+.12*np.sin(math.pi*r_)+hb); FT3.rotation_euler=(0,.12+.10*np.sin((t-4.3)*2.6)*r_,-.35*ss(4.3,5.4,t)); TB.location=(-.75,-1.75,-3.0+hb)
        c=dict(browOut=1.0,lidL=.60); K=[(4.0,full(dict(c,browIn=.9,lidU=1.0,gx=.30,gy=-.45,yaw=.15,pitch=.10,roll=-.03))),(4.34,full(dict(c,browIn=.35,furrow=.5,lidU=.72,squint=.25,pucker=.2,gx=.52,gy=-.10,yaw=.26,pitch=.04,roll=-.10))),(5.12,full(dict(c,browIn=.35,furrow=.55,lidU=.64,squint=.3,pucker=.2,gx=.52,gy=-.08,yaw=.29,pitch=.03,roll=-.12))),(5.36,full(dict(c,browIn=.8,browOut=.9,lidU=.92,pucker=.25,gx=.0,gy=-.02,yaw=.10,pitch=.02,roll=-.05)))]
        me(b,tb,'boy',K,t,(5.22,),(-.35,0,hb)); W=np.array(FT3.location)+np.array((.36,.42,-.72)); hand_arm(ARM['bR'],FT3,shoulder(tb,1),W,(.55,-.35,-1),twist=.25*np.sin((t-4.3)*2.6)*r_); tab_arm(ARM['bL'],1,shoulder(tb,-1),(-.8,.1,-1))
        look(np.array((.1,-12.8+.5*ss(4,5.6,t),.0))+j,(.18,0,-.62),64,(.5,-.4))
    if k=='D':
        X,Yy=3.35,2.6; am=1-ss(6.85,7.15,t); w_=t*2*math.pi*3.2; s_=np.sin(w_)*am; TB.location=(-1.30+.05*np.cos(w_)*am,-3.75,-3.42+.13*s_-.03*(1-am)+hb*(1-am)); TB.rotation_euler=(math.radians(-12),.40+.09*np.sin(w_+.8)*am-.05*(1-am),math.pi); BK_.location=(-.30,-4.25,-6.9); BK_.scale=(.86,.86,.74); PUD.scale=(.78,.8,1)
        c=dict(lidL=.72); K=[(5.58,full(dict(c,browIn=1.0,browOut=.7,furrow=.3,lidU=1.08,jaw=.22,stretch=.9,lipUp=.3,gx=.0,gy=-.50,yaw=.10,pitch=.26,roll=.16))),(6.85,full(dict(c,browIn=1.0,browOut=.7,furrow=.3,lidU=1.08,jaw=.18,stretch=.9,lipUp=.3,gx=.0,gy=-.50,yaw=.08,pitch=.26,roll=.12))),(7.2,full(dict(c,browIn=1.0,browOut=.9,lidU=1.0,jaw=.10,stretch=.2,gx=.45,gy=.18,yaw=.52,pitch=.02,roll=.02))),(8.15,full(dict(c,browIn=.95,browOut=1.0,lidU=.95,jaw=.10,gx=.45,gy=.18,yaw=.54,pitch=.0,roll=.03))),(8.45,full(dict(c,browIn=.8,browOut=1.0,lidU=.90,jaw=.12,pucker=.2,gx=.0,gy=-.50,yaw=.10,pitch=.24,roll=.10)))]
        me(b,tb,None,K,t,(7.05,8.3),(-1.72+.03*np.cos(w_)*am,-1.7,-1.25+.07*s_+hb))
        for n,sd in(('bL',1),('bR',-1)): tab_arm(ARM[n],sd,shoulder(tb,-sd),(-sd*.55,.2,-1),L1=1.55,L2=1.35)
        sp_=1-ss(5.95,6.35,t); cu=np.array([.10*sp_,.0,.62*sp_+hb]); CUP.location=(X-.75+.42*sp_,Yy-1.75,-2.05+1.0*cu[2]); CUP.rotation_euler=(0,.22*sp_,0); FG.location=(X-.18+.42*sp_,Yy-1.70,-2.0+cu[2])
        c=dict(lidL=.48,browIn=.10); K=[(5.58,full(dict(c,smile=.1,browOut=.45,lidU=.40,gx=-.42,gy=-.35,yaw=-.36,pitch=.02,roll=.03))),(6.5,full(dict(c,smile=.15,browOut=.75,lidU=.46,gx=-.42,gy=-.28,yaw=-.42,pitch=.08,roll=.05))),(8.0,full(dict(c,smile=.22,browOut=.8,lidU=.48,gx=-.42,gy=-.25,yaw=-.42,pitch=.10,roll=.09))),(8.4,full(dict(c,smile=.5,browOut=.7,squint=.3,lidU=.46,gx=-.42,gy=-.25,yaw=-.42,pitch=.08,roll=.09)))]
        me(g,gb,'gran',K,t,(6.45,8.52),(X,Yy,.15+hb)); hc=np.array(FG.location); hand_arm(ARM['gR'],FG,shoulder(gb,1),hc+np.array((.36,.40,-.70)),(.7,.1,-1),L1=1.6,L2=1.45); bpy.context.view_layer.update(); FG.location=hc; hand_arm(ARM['gR'],FG,shoulder(gb,1),hc+np.array(FG.rotation_euler.to_matrix()@WL),(.7,.1,-1),L1=1.6,L2=1.45)
        q=1+.02*np.sin(t*2); vis(DP[0],True); vis(DP[1],True)
        for i,(x0,t0) in enumerate(((.62,5.9),(1.75,7.3))):   # the sponge drips over the seat edge
            a_=max(0,t-t0); DP[i].location=(x0,-1.02,-4.28-.10*min(1,a_/.35)-7*max(0,a_-.35)**2); s=.75*min(1,a_/.35); DP[i].scale=(s+1e-3,)*3
        look(np.array((.5,-19+.5*ss(5.6,8.6,t),1.3))+j,(.62,0,-2.95),46,(1.6,-1.0))
    if k=='E':
        UL.data.energy=5
        w=ss(8.62,9.1,t); K=[(8.62,full(dict(smile=.45,browOut=.5,browIn=.4,lidU=.50,squint=.25,gx=.22,gy=-.45,yaw=.24,pitch=.12,roll=.06))),(9.5,full(dict(smile=.55,browOut=.55,browIn=.4,lidU=.50,squint=.3,gx=.22,gy=-.45,yaw=.24,pitch=.16,roll=.10))),(9.75,full(dict(smile=.85,browOut=.6,browIn=.4,lidU=.50,squint=.55,gx=.30,gy=-.30,yaw=.30,pitch=.14,roll=.11)))]
        me(g,gb,'gran',K,t,(9.0,),(-1.25,1.3-.25*w,1.05+hb)); GL_.location=(-1.25,1.3-.25*w,-5.85)
        c=dict(lidL=.6); K=[(8.62,full(dict(c,browIn=.8,browOut=.7,furrow=.2,lidU=.72,jaw=.05,gx=.0,gy=-.50,yaw=-.08,pitch=.12,roll=.0))),(9.02,full(dict(c,browIn=.9,browOut=1.1,lidU=.98,jaw=.12,gx=.0,gy=-.50,yaw=-.10,pitch=.12,roll=-.05))),(9.7,full(dict(c,smile=.55,browIn=.8,browOut=1.1,lidU=.92,jaw=.20,lipUp=.2,gx=.0,gy=-.50,yaw=-.10,pitch=.14,roll=-.07)))]
        me(b,tb,'boy',K,t,(8.8,),(.80,-.2,-.75+hb)); TB.location=(.62,-2.0,-3.35+.12*ss(9.0,9.3,t)+hb)
        for n,sd in(('bL',1),('bR',-1)): tab_arm(ARM[n],sd,shoulder(tb,-sd),(-sd*.7,.2,-1))
        hand_arm(ARM['gL'],FG,shoulder(gb,-1),(-2.72,.55,-4.75+hb),(-1,.4,0),mir=True)
        look(np.array((.1,-15.7+.5*ss(8.6,10,t),.45))+j,(-.12,0,-.45),58,(.9,.0))
    if k=='F':
        x,y,l=PEN[min(len(PEN)-1,f-240)]; S2.location=((x/820-.5)*TW,-.045-.18*l,(.5-y/1180)*TH); S2.rotation_euler=(.04*l,.03*np.sin(t*5)*.5,.02*np.sin(t*4))
    if k=='G':
        T=13.25; X,Yy=3.95,4.6; w=min(1,(t-12.98)/(T-12.98)); a_=max(0,t-T); dz=1.35*(1-w*w)-.34*np.exp(-a_*5)*np.cos(a_*13)*(t>=T); sq=.05*np.exp(-a_*6)*np.cos(a_*13)*(t>=T)
        LAP.location=(-.35,-.85,-5.68+max(dz,.35*dz)); LAP.scale=(.86*(1+sq),1+sq,1-sq); c=dict(lidL=.48)
        K=[(13.0,full(dict(c,smile=.55,browOut=.4,browIn=.2,lidU=.46,squint=.3,gx=-.1,gy=.0,yaw=-.05,pitch=.05,roll=-.03))),(13.28,full(dict(c,smile=.55,browOut=.4,browIn=.2,lidU=.44,squint=.3,gx=-.1,gy=.0,yaw=-.05,pitch=.08,roll=-.02))),(13.42,full(dict(c,browIn=.6,browOut=1.35,lidU=1.0,lidL=.62,smile=-.35,pucker=.75,jaw=.10,gx=.0,gy=.0,yaw=.0,pitch=-.05,roll=.0))),(13.98,full(dict(c,browIn=.5,browOut=1.25,lidU=.94,lidL=.6,smile=-.35,pucker=.7,jaw=.05,gx=.0,gy=.0,yaw=.0,pitch=-.03,roll=.0))),(14.15,full(dict(c,browIn=.2,browOut=.8,lidU=.62,press=.4,gx=.45,gy=-.45,yaw=.16,pitch=.10,roll=.03))),(14.50,full(dict(c,smile=-.1,browIn=.05,browOut=.6,lidU=.50,press=.3,gx=.48,gy=-.10,yaw=.20,pitch=.02,roll=.04))),(14.80,full(dict(c,smile=-.1,browIn=.05,browOut=.55,lidU=.42,lidL=.46,press=.2,gx=.0,gy=.02,chin=.1,yaw=.03,pitch=.02,roll=.03))),(16.55,full(dict(c,smile=-.1,browIn=.05,browOut=.55,lidU=.40,lidL=.46,press=.3,gx=.0,gy=.02,chin=.1,yaw=.03,pitch=.03,roll=.05))),(16.75,full(dict(c,smile=-.1,browIn=.05,browOut=.75,lidU=.44,lidL=.46,press=.35,gx=.45,gy=.05,chin=.1,yaw=.14,pitch=.02,roll=.03)))]
        me(g,gb,'gran',K,t,(13.80,14.66),(-.45,0,-.35+dz+hb))
        LS=mixk([(13.95,(1.95,-1.55,-4.05)),(14.12,(1.95,-1.45,-4.75)),(14.20,(1.95,-1.45,-4.80)),(14.40,(2.05,-1.9,-3.95)),(14.60,(1.80,-1.45,-2.72)),(14.72,(1.78,-1.42,-2.80))],t); up=ss(14.20,14.56,t); W=LS+np.array((0,0,hb+dz*(1-up)))
        pole=np.array((.9,.25,.5))*(1-up)+np.array((.55,-.05,-1))*up; R3,E3=hand_arm(ARM['gR'],FG,shoulder(gb,1),W,pole,L1=1.65+.2*up,L2=1.45)
        hand_arm(ARM['gL'],FG2,shoulder(gb,-1),(-2.75,-1.25,-4.35+dz+hb),(-1,.4,-.2),mir=True,L1=1.65,L2=1.45)
        wb=.10*np.exp(-max(0,t-14.6)*5)*np.sin(max(0,t-14.6)*22)*(t>14.6); g2=.05*np.exp(-((t-15.55)/.12)**2); vis(SP,t>14.17); op=ss(14.17,14.42,t); SP.location=Vector(FG.location)+R3@Vector((-.08,-.05,.83*(.55+.45*op))); q_=R3.to_euler(); SP.rotation_euler=(.25*up,q_.y*(1-up)-.10,.10); SP.scale=(1+wb*.6-g2,1,(1-wb+g2*.5)*(.35+.65*op)); vis(DR,False)
        for i,(vx,vz,vy,s0,ox) in enumerate(SPL):   # a fan of water when she lands
            e_=t-T-.012*(i%4); vis(WS[i],0<=e_<.9); e_=max(0,e_); WS[i].location=((-1.45 if vx<0 else 1.55)+ox+vx*e_,-1.7+vy*e_,-4.25+vz*e_-7.5*e_*e_); WS[i].scale=(s0*min(1,.3+e_*8),)*3; WS[i].rotation_euler=(0,math.atan2(-vx,-(vz-15*e_)),0)
        x_s=SP.location.x-1.12; z_s=SP.location.z+1.52
        for i,(x0,t0,pr) in enumerate(((.62,14.75,.80),(1.05,14.85,.95),(1.62,14.72,.72),(1.38,15.2,.88))):
            o=DP[10+i]; q=(t-t0)%pr if t>t0 else -1; vis(o,q>=0)
            if q>=0: s=min(1,q/.30); fl=max(0,q-.30); o.location=(x0+x_s,-2.05,-1.94+z_s-.12*s-8*fl*fl); o.scale=(1.1*s+1e-3,1.1*s+1e-3,(1.1+.5*min(1,fl*6))*s+1e-3)
        c=dict(lidL=.6); K=[(13.0,full(dict(c,browIn=1.0,browOut=1.0,lidU=1.05,jaw=.20,stretch=.3,gx=-.45,gy=-.05,yaw=-.30,pitch=.03,roll=.06))),(13.27,full(dict(c,browIn=1.1,browOut=1.1,lidU=1.12,jaw=.30,stretch=.5,gx=-.45,gy=-.25,yaw=-.32,pitch=.06,roll=.05))),(13.42,full(dict(c,browIn=1.2,browOut=.3,squint=.6,lidU=.62,stretch=1.0,gx=-.45,gy=-.25,yaw=-.20,pitch=.10,roll=.14))),(14.1,full(dict(c,browIn=1.2,browOut=.6,lidU=.90,stretch=.8,sad=.2,gx=-.45,gy=-.15,yaw=-.28,pitch=.05,roll=.10))),(14.9,full(dict(c,browIn=1.2,browOut=.6,lidU=.92,stretch=.75,sad=.2,gx=-.45,gy=-.12,jaw=.05,yaw=-.28,pitch=.05,roll=.10))),(16.0,full(dict(c,browIn=1.2,browOut=.6,lidU=.88,stretch=.85,sad=.2,gx=.0,gy=.0,yaw=-.05,pitch=.03,roll=.06))),(16.8,full(dict(c,browIn=1.2,browOut=.6,lidU=.88,stretch=1.0,sad=.1,gx=.48,gy=.12,yaw=.12,pitch=.0,roll=.08)))]
        me(b,tb,None,K,t,(13.40,15.4),(X,Yy,.35-.10*ss(13.3,13.45,t)+hb))
        rb=.05*np.sin(t*9)*ss(13.6,14.2,t)
        hand_arm(ARM['bL'],FT_,shoulder(tb,-1),(X-.52+rb,Yy-1.45,-3.35+hb),(-1,.3,-.6),mir=True); hand_arm(ARM['bR'],FT2,shoulder(tb,1),(X+.52+rb,Yy-1.50,-3.30+hb),(1,.3,-.6))
        sk=.05*np.exp(-a_*9)*np.cos(a_*40)*(t>=T); look(np.array((.85,-15.5+.45*ss(14.2,16.9,t),.4+sk))+j,(1.05,0,-1.25+sk),50,(1.0,-.3))
    bpy.context.view_layer.update(); return k
B_=st.node_tree.nodes['Principled BSDF'].inputs; EM=(tuple(B_['Emission Color'].default_value),B_['Emission Strength'].default_value)
def green(on): B_['Emission Color'].default_value=(0,1,0,1) if on else EM[0]; B_['Emission Strength'].default_value=6 if on else EM[1]; glow.energy=0 if on else 26
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True); sp=int(a[2]); setup(tuple(int(x) for x in a[1].split('x')),sp); sc.render.resolution_percentage=100
    F_=[f for q in a[3].split(',') for f in (range(int(q.split('-')[0]),int(q.split('-')[1])+1,int(a[4]) if len(a)>4 else 1) if '-' in q else [int(q)])]
    for f in F_:
        fn=os.path.abspath(f'{out}/f{f:04d}.png'); mn=os.path.abspath(f'{out}/m{f:04d}.png'); bf=51<=f<96 or 240<=f<312
        if os.path.exists(fn) and (os.path.exists(mn) or not bf): continue
        t_=time.time(); k=anim(f); sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
        if bf: green(True); sc.eevee.taa_render_samples=6; sc.render.filepath=mn; bpy.ops.render.render(write_still=True); green(False); sc.eevee.taa_render_samples=sp
        print('F',f,k,round(time.time()-t_,1),flush=True)
