import os,sys; H=os.path.expanduser('~/cizgi/paintroom-wet'); s=open(H+'/story.py').read().split("if __name__=='__main__':")[0]; exec(s)
setup((1440,1440),16); sc.render.resolution_percentage=100; shot('A'); vis(TB,False); hold(False,False); go.hide_render=True; UL.data.energy=0; glow.energy=0
b.pose(full(dict(smile=1.0,browIn=.35,browOut=.60,lidU=.74,lidL=.56,jaw=.12,gx=0,gy=0))); put(b,tb,(0,0,0),.05,.0,.05); look((-.15,-12.5,.1),(0,0,-.02),66,(.4,-.5)); bpy.context.view_layer.update()
sc.render.filepath=os.path.expanduser('~/cizgi/paintroom-end/ph/tommy.png'); bpy.ops.render.render(write_still=True); print('OK tommy')
