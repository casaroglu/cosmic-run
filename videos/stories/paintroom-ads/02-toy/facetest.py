import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kid.py')).read())
box((0,5,0),(30,.2,20),mat('w','#8fc3cf',.9),None,0); area((-5,-7,5),(0,0,0),560,4,(1,.93,.84)); area((6,-6,1),(0,0,0),230,5,(.88,.93,1)); area((3,4,6),(0,0,0),380,2,(1,.88,.7))
finish(8,(640,640)); put(m,mb,(0,0,0))
E=[dict(smile=.55,browOut=.5,browIn=.25,lidU=.78,lidL=.58),dict(smile=.95,browOut=.65,browIn=.40,lidU=.80,lidL=.55,squint=.15,jaw=.34,lipUp=.0),dict(smile=.28,browIn=-.05,browOut=.35,furrow=.12,lidU=.68,lidL=.56,press=.1,gx=-.3,gy=-.18)]
look((.6,-13,.2),(0,0,-.02),165,2.0)
for i,e in enumerate(E[:3]): m.pose(full(e)); m.root.rotation_euler=(0,(-.08,.06,.10)[i],(.0,.0,-.2)[i]); shoot(f'f{i}.png')
