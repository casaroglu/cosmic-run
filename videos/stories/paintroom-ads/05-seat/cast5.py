"""Extra passengers for 'Seat 14B', exec'd after the grandma/Tommy scene. PX[name]=(person,body); ARMX, FISTX, PHONE"""
import types,face as FC,cast as CS,hair as HR
_W=open(os.path.expanduser('~/cizgi/paintroom-dede/wedding.py')).read(); _K=open(os.path.expanduser('~/cizgi/paintroom-toy/kid.py')).read(); _H=open(LAB+'/hair.py').read(); N0=dict(globals())
def ns_(): d=dict(N0); exec("import face,cast,hair; from face import *; from hair import scalp,skullpush,undercoat,locks",d); return d
def hairns(rep):
    s=_H
    for a,c in rep.items(): s=s.replace(a,c)
    d={}; exec(s,d); return d
nw=ns_(); exec(_W[_W.index('def young():'):_W.index('import cast')],nw); PX={}; BODY={}
def add_p(n,kind,look,hr,nk,prof,cl,seed,uvs=(10,4)):
    p=Person(n,(nw['young'] if kind=='y' else nw['dede'])(),look); hr and hr(p); B=link(D.objects.new(n+'body',None)); r,z0,z1=nk; neck(p,B,r,z0,z1); garment(prof,cl,B,folds=.03,seed=seed,uvs=uvs); PX[n]=(p,B); return p,B
LW_={**CS.LOOK['grandma'],'spots':0,'lip':'#c4505a','browN':300,'browW':.055,'browMess':.4,'lash':'#1a0f0a','nlash':44,'lashL':.13,'teeth':'#f6eedd','lidtint':[.95,.70,.66],'ear':.66}
LM_={**CS.LOOK['tommy'],'freckles':0,'browN':420,'browW':.085,'gap':0,'lashL':.05,'ear':.86}
PW=[(.42,.42,-1.18,.24),(.60,.54,-1.42,.24),(1.20,.72,-1.72,.26),(1.55,.84,-2.1,.28),(1.6,.9,-2.8,.28),(1.6,1,-9,.28)]; PM=[(.47,.47,-1.22,.26),(.50,.50,-1.42,.26),(.90,.66,-1.60,.28),(1.60,.84,-1.86,.30),(1.85,.92,-2.4,.30),(1.88,.98,-3.2,.3),(1.88,1.0,-9,.3)]
yel=cloth('yelk','#e8b23a',KN,(.9,1),.10); org=cloth('attn','#1f4f7a',np.random.default_rng(3).random((256,256)),(5,5),.006,.2,.75); chk=cloth('chk','#b8453a',.5+.5*np.sign(np.sin(np.mgrid[0:256,0:256][0]/256*2*np.pi*3)*np.sin(np.mgrid[0:256,0:256][1]/256*2*np.pi*3)),(2,2),.004,.45,.8); wsh=cloth('wsh','#f4f1ea',np.random.default_rng(5).random((256,256)),(6,6),.003,.08,.7); navy=mat('navy','#1c2740',.55); badge=mat('badge','#e2b13c',.22,Metallic=1.)
# woman with auburn bun
add_p('W1','y',{**LW_,'skin':'#eab596','browCol':'#5a3018','iriscol':'#4a7a4a'},hairns({'#cfc8c0':'#8a4420','#a59d95':'#5a2c14','#aaa29a':'#6a3518'})['lite_grandma'],(.34,-.62,-1.55),PW,yel,3)
# flight attendant: dark skin, black bun, scarf
_,B_a=add_p('W2','y',{**LW_,'skin':'#9a6040','lip':'#a83a48','browCol':'#1a100c','iriscol':'#4a2c18'},hairns({'#cfc8c0':'#2a1c16','#a59d95':'#120c0a','#aaa29a':'#1a100c'})['lite_grandma'],(.34,-.62,-1.55),PW,org,4)
tube([(.55*np.cos(a),.22+.52*np.sin(a),-1.45+.05*np.sin(a)) for a in np.linspace(0,2*np.pi,50)],.12,mat('fsc','#e4572e',.5,Sheen_Weight=.4),B_a,14); mesh('knot',SV*np.array([.16,.12,.14])+np.array([.18,-.36,-1.52]),SF,D.materials['fsc'],B_a)
# man with ginger curls and a beard
pm,_=add_p('M1','m',{**LM_,'skin':'#eeb090','iriscol':'#3f6f9a','browCol':'#8a4a1e'},hairns({'#4a2612':'#b8622a','#2e180c':'#8a4418'})['lite_tommy'],(.40,-.60,-1.62),PM,chk,5)
# pilot
pp,B_p=add_p('PL','m',{**LM_,'skin':'#d99c74','iriscol':'#4a3018','browCol':'#3a2a20'},lambda p:HR.undercoat(p,'#4a4038',([-1,-.72,-.5,-.2,.05,.3,.6,1.3],[.86,.72,.42,.16,.10,-.35,-.55,-.7])),(.40,-.60,-1.62),PM,wsh,6)
tie=mesh('tie',[(-.10,-.50,-1.62),(.10,-.50,-1.62),(.17,-.78,-2.9),(0,-.80,-3.15),(-.17,-.78,-2.9)],[(0,1,2,3,4)],navy,B_p,smooth=False); q=tie.modifiers.new('t','SOLIDIFY'); q.thickness=.06
for sd in(-1,1): box((sd*1.05,.10,-1.62),(.75,.42,.09),navy,B_p,.03,rot=(0,sd*.36,0)); [box((sd*(1.02+.13*i),.10,-1.555-.05*i),(.06,.43,.09),badge,B_p,.01,rot=(0,sd*.36,0)) for i in range(3)]
CAP=link(D.objects.new('cap_',None),pp.root); CAP.location=(0,.02,.70); CAP.rotation_euler=(-.10,0,0)
lathe((0,.10,0),[(1.00,1.06,-.04),(1.03,1.09,.0),(1.03,1.09,.34),(1.00,1.06,.36)],navy,CAP,64); lathe((0,.06,0),[(1.02,1.08,.33),(1.30,1.34,.60),(1.36,1.40,.72),(1.20,1.24,.86),(.6,.6,.95),(.001,.001,.97)],mat('capwhite','#f6f3ec',.6),CAP,64)
vz=[(np.cos(a)*r*1.02,.06-np.sin(a)*(1.06+(r-1)*1.5),-.02-(r-1)*.55) for r in(1.0,1.22,1.36) for a in np.linspace(.15,np.pi-.15,30)]; o_=mesh('visor',vz,[(r*30+i,r*30+i+1,(r+1)*30+i+1,(r+1)*30+i) for r in range(2) for i in range(29)],mat('visor','#0d0f14',.12,Coat_Weight=1),CAP); q=o_.modifiers.new('t','SOLIDIFY'); q.thickness=.05
mesh('bd',SV*np.array([.20,.06,.15])+np.array([0,-1.06,.20]),SF,badge,CAP); [mesh('wg',SV*np.array([.20,.04,.06])+np.array([sd*.26,-1.03,.21]),SF,badge,CAP) for sd in(-1,1)]
tube([(1.05*np.cos(a),.10-1.10*np.sin(a),.05) for a in np.linspace(.1,np.pi-.1,40)],.028,badge,CAP,8)
# Mia (own pose method so the others keep theirs)
nk=ns_(); _old=Person.pose; exec(_K[_K.index("def full(d):"):_K.index('# ---------- toys')],nk); Person.pose=_old; mi=nk['m']; mi.pose=types.MethodType(nk['_soft'],mi); PX['MI']=(mi,nk['mb'])
q=D.materials['mia_tongue'].node_tree.nodes['Principled BSDF'].inputs; q['Coat Weight'].default_value=0; q['Subsurface Weight'].default_value=0; q['Roughness'].default_value=.7; q['Base Color'].default_value=(*srgb('#c9726e'),1)
for p,_ in PX.values():
    for o_ in p.tear: o_.visible_shadow=False
    r_=p.brow.data.attributes['radius'].data; R_=np.zeros(len(r_),np.float32); r_.foreach_get('value',R_); r_.foreach_set('value',R_*1.7)
# raised phones
SLV=dict(W1=yel,W2=org,M1=chk,PL=wsh,MI=D.materials['tee'],TO=hood); FISTX={}; ARMX={}; PCOL=dict(TO='#2b2f38',W1='#e9b7c6',M1='#f3f0ea',MI='#7fc4b8',W2='#333333',PL='#333333')
for n,s_ in SLV.items():
    p=b if n=='TO' else PX[n][0]; F_=mkfist('fx'+n,p.skin,p.base*np.array([1,.86,.82]),s_,False); nosleeve(F_); FISTX[n]=F_
    ph_=E_('ph'+n,F_); ph_.location=(-.12,.0,.62); ph_.rotation_euler=(0,.06,0); pc=mat('pb'+n,PCOL[n],.25,Coat_Weight=.6); box((0,0,0),(.86,.085,1.62),pc,ph_,.04,seg=4); box((-.22,-.055,.55),(.34,.05,.36),black,ph_,.05,seg=4); [mesh('lnz',SV*np.array([.065,.03,.065])+np.array([-.30+.16*i_,-.085,.63-.16*i_]),SF,mat('lz','#33405a',.08,Coat_Weight=1),ph_) for i_ in(0,1)]; tex('phs'+n,'ui/phone.png',ph_,quad(.80,1.54,.047),.4,1.5); ARMX[n]=arm_new('arm_x'+n,s_,2,3); BODY[ARMX[n].name]=tb if n=='TO' else PX[n][1]

for o_ in D.materials:
    if o_.name.startswith('ghair.') and o_.use_nodes: o_.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=0
