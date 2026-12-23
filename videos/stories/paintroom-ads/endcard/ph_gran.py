import os,sys; H=os.path.expanduser('~/cizgi/paintroom-wet'); s=open(H+'/story.py').read().split("if __name__=='__main__':")[0]; exec(s)
setup((1440,1440),16); sc.render.resolution_percentage=100
def R(n): bpy.context.view_layer.update(); sc.render.filepath=os.path.expanduser(f'~/cizgi/paintroom-end/ph/{n}.png'); bpy.ops.render.render(write_still=True); print('OK',n,flush=True)
shot('A'); vis(TB,False); hold(False,False); go.hide_render=True; UL.data.energy=0; glow.energy=0; put(b,tb,(60,0,0))
g.pose(full(dict(smile=.80,browOut=.45,browIn=.35,lidU=.62,lidL=.50,squint=.15,gx=0,gy=0))); put(g,gb,(0,0,0),-.05,.0,-.04); look((-.15,-12.5,.35),(0,0,.12),64,(.4,-.5)); R('gran_p')
g.pose(full(dict(smile=.95,browOut=.55,browIn=.40,lidU=.60,lidL=.52,squint=.2,gx=.0,gy=0))); put(g,gb,(-.98,-.3,-.25),.10,.0,.12); b.pose(full(dict(smile=1.0,browIn=.35,browOut=.65,lidU=.74,lidL=.56,jaw=.10,gx=0,gy=0))); put(b,tb,(1.02,.1,.25),-.12,.0,-.13); look((0,-13.5,.3),(0.02,0,.05),62,(-.9,-.5)); R('gt_p')
