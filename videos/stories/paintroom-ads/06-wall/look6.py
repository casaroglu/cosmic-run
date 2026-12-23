import os,sys; exec(open(os.path.expanduser('~/cizgi/paintroom-wall/cast6.py')).read())
box((0,5,0),(40,.2,24),mat('w','#e9dcc6',.9),None,0); area((-5,-7,5),(0,0,0),620,4,(1,.93,.84)); area((6,-6,1),(0,0,0),260,5,(.88,.93,1)); area((3,4,6),(0,0,0),420,2,(1,.88,.7))
finish(8,(760,760)); os.makedirs('look',exist_ok=True)
def solo(n,e,fn,yaw=0,pit=0):
    for q,(p,B) in PX.items(): put(p,B,(0,0,0) if q==n else (60,0,0))
    p,B=PX[n]; put(p,B,(0,0,0),yaw,pit); p.pose(full(e)); look((.6,-13,.2),(0,0,-.35),125,2.8); shoot(fn)
want=sys.argv[sys.argv.index('--')+1].split(',')
if 'mo' in want:
    solo('MO',dict(smile=.7,browOut=.4,browIn=.35,lidU=.66,lidL=.5),'look/mo0.png',.05)
    solo('MO',dict(browIn=1.0,browOut=1.2,lidU=1.0,lidL=.66,jaw=.34,stretch=.15),'look/mo1.png',-.3)
    solo('MO',dict(smile=.5,browOut=.6,lidU=.7,lidL=.5,jaw=.25),'look/mo2.png',0)
    solo('MO',dict(smile=.6,lidU=.6,lidL=.5),'look/mo3.png',1.2)
if 'le' in want:
    solo('LE',dict(smile=.8,browOut=.5,browIn=.35,lidU=.80,lidL=.58,jaw=.15),'look/le0.png',.05)
    solo('LE',dict(browIn=1.0,browOut=.85,lidU=.98,lidL=.60,stretch=.45,jaw=.06,gx=-.4),'look/le1.png',-.2)
