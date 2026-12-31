"""Ukraine 2026. km east / north of (34.6E, 48.4N). The front is OUR OWN sketch from public reporting (late Dec 2026), checked below.
Not drawn: narrow Russian-held strips along the Sumy and Kharkiv border (no usable source for their shape)."""
import json,os,numpy as np,cv2
LO,LA=34.6,48.4;KX=111.32*np.cos(np.radians(LA));KZ=111.2
def g(lo,la): return ((lo-LO)*KX,(la-LA)*KZ)
PL=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/places.json'));PL={k.split(',')[0]:v for k,v in PL.items() if v}
pl=lambda n:g(*PL[n])
# north (state border) -> south -> lower Dnipro -> Kinburn
FRONT=[(37.80,50.12),(37.72,49.95),(37.70,49.84),(37.74,49.72),(37.83,49.60),(37.87,49.48),(37.90,49.34),(37.90,49.20),(37.95,49.07),(37.96,48.97),(37.99,48.88),(37.92,48.76),(37.81,48.66),(37.77,48.58),(37.717,48.533),(37.62,48.47),(37.48,48.42),(37.34,48.40),(37.24,48.43),(37.14,48.42),(37.03,48.36),(36.96,48.26),(36.93,48.14),(36.88,48.03),(36.80,47.92),(36.70,47.82),(36.55,47.75),(36.36,47.74),(36.18,47.71),(36.08,47.62),(35.97,47.52),(35.86,47.50),(35.72,47.53),(35.55,47.58),(35.40,47.64),(35.27,47.665)]
RIVER=[(35.16,47.59),(34.95,47.53),(34.66,47.535),(34.38,47.54),(34.12,47.44),(33.95,47.28),(33.65,46.98),(33.36,46.775),(33.02,46.71),(32.64,46.61),(32.36,46.51),(31.95,46.535),(31.45,46.565)]
CLOSE=[(31.0,46.2),(31.5,43.9),(37,43.5),(42,46),(41.5,50.8),(38.2,50.8)]
OLD=[(39.75,48.95),(39.50,48.69),(39.22,48.70),(38.85,48.70),(38.55,48.55),(38.35,48.40),(38.02,48.38),(37.90,48.22),(37.70,48.05),(37.55,47.90),(37.62,47.65),(37.75,47.40),(37.80,47.10),(37.9,46.7),(39.5,46.7),(41,48),(41,49)]
CRIM=[(33.4,46.25),(33.9,46.12),(34.6,46.02),(35.1,45.75),(35.4,45.2),(36.7,45.8),(37,44),(32,44),(32,45.6)]
B=os.path.expanduser('~/cosmic-run/videos/stories/headlines/_geo/')
def polys():
    """{country: [rings in lon/lat]}; Natural Earth files Crimea under Russia, moved back to Ukraine (UN-recognised border)"""
    o={}
    for f in json.load(open(B+'ne_50m_admin_0_countries.geojson'))['features']:
        G=f['geometry'];o[f['properties'].get('ADMIN') or f['properties'].get('NAME')]=[np.array(p[0])[:,:2] for p in (G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']])]
    k=[i for i,a in enumerate(o['Russia']) if a[:,0].min()>32 and a[:,0].max()<37 and a[:,1].min()>44 and a[:,1].max()<46.5];assert len(k)==1
    o['Ukraine'].append(o['Russia'].pop(k[0]));return o
def masks(n,S,cx=0,cz=0,sm=1):
    """uint8 masks on an n-px square of S km around (cx,cz): ukraine, held, old (held before Feb 2022)"""
    q=lambda P:np.array([[((x-cx)/S+.5)*n*16,((z-cz)/S+.5)*n*16] for x,z in (g(*p) for p in P)],np.int32);C=polys();u=np.zeros((n,n),np.uint8)
    for a in C['Ukraine']: cv2.fillPoly(u,[q(a)],255,cv2.LINE_AA,4)
    k=max(1,int(3/S*n));u=cv2.morphologyEx(u,cv2.MORPH_CLOSE,np.ones((2*k+1,)*2,np.uint8));h=np.zeros((n,n),np.uint8);o=h.copy();cv2.fillPoly(h,[q(FRONT+RIVER+CLOSE)],255,cv2.LINE_AA,4)
    for P in(OLD,CRIM): cv2.fillPoly(o,[q(P)],255,cv2.LINE_AA,4)
    h=np.minimum(h,u);return u,h,np.minimum(o,h)
def check():
    n,S=4096,2000.;u,h,o=masks(n,S,-200,0);a=lambda m:(m>127).sum()*(S/n)**2;at=lambda m,p:m[int(((p[1])/S+.5)*n),int(((p[0]+200)/S+.5)*n)]>127
    U=a(u);print(f'Ukraine {U:.0f} km2 (official 603,500)  held {a(h):.0f} = {a(h)/U*100:.1f}%  before 2022 {a(o):.0f} = {a(o)/U*100:.1f}%')
    F=np.array([g(*p) for p in FRONT]);d=lambda p:min(np.hypot(*(np.array(p)-(A+(B_-A)*t))) for A,B_ in zip(F,F[1:]) for t in np.linspace(0,1,40))
    for t in('Kupiansk','Lyman','Dobropillia','Orikhiv','Zaporizhzhia','Mala Tokmachka','Komar','Druzhkivka','Kramatorsk','Borova','Kherson','Nikopol'): assert at(u,pl(t)) and not at(h,pl(t)),t
    for t in('Pokrovsk','Myrnohrad','Huliaipole','Bilytske','Siversk','Chasiv Yar','Toretsk','Robotyne','Enerhodar','Nova Kakhovka','Bakhmut','Avdiivka','Mariupol','Donetsk','Luhansk','Simferopol'): assert at(h,pl(t)),t
    for t in('Mariupol','Bakhmut','Avdiivka','Popasna','Melitopol'): assert not at(o,pl(t)),t
    for t in('Donetsk','Luhansk','Simferopol','Horlivka','Debaltseve'): assert at(o,pl(t)),t
    z=d(pl('Zaporizhzhia'));k=d(pl('Kostiantynivka'));L=np.hypot(*np.diff(np.array([g(*p) for p in FRONT+RIVER]),axis=0).T).sum();print(f'front to Zaporizhzhia {z:.1f} km, to Kostiantynivka {k:.1f} km, drawn length {L:.0f} km');assert 18<=z<=26 and k<3
    assert abs(a(h)/U-.19)<.012 and abs(a(o)/U-.07)<.008,'area shares';print('CHECK OK')
if __name__=='__main__': check()
