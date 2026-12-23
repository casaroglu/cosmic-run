s=open('cast6.py').read()
def r(a,b,n=1):
    global s; assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
# hair: no scalp strands at the front hairline, uneven tapered ends that curl in, stronger waves, finer locks
r("P,N=scalp(S,1500,rg,line); n=len(P);","P,N=scalp(S,2600,rg,line); q_=~((P[:,1]<-.30)&(P[:,2]<1.12)&(np.abs(P[:,0])<.75)); P,N=P[q_],N[q_]; n=len(P);")
r("z1=-.78-.22*rg.random(n)","z1=-.62-.46*rg.random(n)**1.4")
r(".055*np.sin(t[None]*13+ph[:,None])",".085*np.sin(t[None]*12+ph[:,None])"); r("(ss(.8,1,t)[None]*.14)","(ss(.72,1,t)[None]*(.16+.22*h[:,None]))")
r("locks('bob',C,.034+.018*rg.random(n)","locks('bob',C,.026+.020*rg.random(n)"); r("var=.20,seed=seed,root=.04","var=.26,seed=seed,root=.16")
r("((1,90),(-1,150))","((1,150),(-1,250))"); r(",-.45-.40*rg.random(nn)]",",-.30-.62*rg.random(nn)]"); r(".045*np.sin(t[None]*12+u[:,None]*2)",".075*np.sin(t[None]*12+u[:,None]*2)")
r("locks('sweep',C,.026+.014*rg.random(nn)","locks('sweep',C,.021+.015*rg.random(nn)"); r("var=.20,seed=20+s_,root=.04","var=.26,seed=20+s_,root=.16")
# lash line instead of comb lashes
r("'nlash':44,'lashL':.11","'nlash':34,'lashL':.055,'lashr':.0065"); r("'gap':0,'lashL':.05","'gap':0,'nlash':0,'lashL':.03")
r("smin(ell(q,(0,-.60,-1.00),(.34,.22,.22)),ell(q,(.42,-.20,-.76),(.22,.30,.24)),.2)","ell(q,(0,-.60,-.99),(.32,.22,.20))")
r("coral=cloth('coral','#d9694f',KN,(.9,1),.10)","coral=cloth('coral','#d9694f',np.random.default_rng(3).random((256,256)),(6,6),.010,.14,.85)")
s+="""
for p_,c_ in((mo,'#2a1810'),(da,'#5a3a24')):
    for sd,q,o,c in p_.lids:
        if q=='u': _a=o.data.color_attributes['Col'].data; _z=np.zeros(len(o.data.vertices)*4,np.float32); _a.foreach_get('color',_z); _z=_z.reshape(32,64,4); _z[-6 if p_ is mo else -4:-1,:,:3]=srgb(c_); _a.foreach_set('color',_z.ravel())
D.materials['thair'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.55
"""
open('cast6.py','w').write(s)
t=open('look6.py').read().replace("jaw=.7,pucker=.2","jaw=.34,stretch=.15"); open('look6.py','w').write(t)
