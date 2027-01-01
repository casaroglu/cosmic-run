"""python film.py demo SCENE:t ... | still videosecond ... | A B out.mp4"""
from scenes import *
import scenes
UA=('ua',3600.,8.,2.,.05,9000.);EA=('east',900.,3.,.4,.08,1500.);ZO=('zone',700.,3.,.35,.14,420.)
SC={'H':(UA,scene_H,0,None),'M':(UA,scene_M,0,None),'N':(UA,scene_N,0,None),'K':(EA,scene_K,EASTC,None),'Z':(ZO,scene_Z,0,initZ),'B':(ZO,scene_B,0,initB),'C':(UA,scene_C,0,None),'S':(EA,scene_S,EASTC,None),'D':(UA,scene_D,0,None),'W':(ZO,scene_W,0,initW),'T':(UA,scene_T,0,None),'X':(UA,scene_X,0,None)}
def swap(n):
    if use.n!=n: load(n,*UA[1:],HAZE);use.n=n
scenes.swap=swap
def use(k):
    w,_,o,ini=SC[k];OFF[:]=o or (0.,0.)
    if use.n!=w[0]: load(*w,HAZE);use.n=w[0]
    E_.setstone(0,0,0);E_.clearag();ini and ini()
use.n=None
def frame(vt):
    r,t=TL.at(vt);sg=next((s for s in TL.S if s['a']<=vt<s['b']),TL.S[-1]);VT[:]=[vt,sg]
    if frame.r is not r: use(r['sc']);frame.r=r
    SC[r['sc']][1](t);k=0
    if r is not TL.RUNS[0]: k=1-ss(r['a'],r['a']+.24,vt)
    if r is not TL.RUNS[-1]: k=max(k,ss(r['b']-.16,r['b'],vt))
    if k>0: sf.flush();E_.white(k*.9,11,16,24);sf.mark_dirty()
    sf.flush();assert c.status()==0,('cairo stopped drawing',t,c.status())
frame.r=None
def real():
    global TL
    import timeline as TL
    lib.SG[:]=TL.S;lib.WD.update(json.load(open('../voice/words.json')))
def sheet(o,n=6): o+=[o[0]*0]*(-len(o)%n);cv2.imwrite(os.environ.get('OUT','sheet.jpg'),np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]),[1,88])
if __name__=='__main__':
    small=lambda:cv2.resize(fb[:,:,:3],(432,768),interpolation=cv2.INTER_AREA)
    if sys.argv[1]=='demo':
        from script import SEG
        def still(sg,vt,y,size,step,al='l',mx=2): font('Alegreya Sans Bold',size);[text(l,64,y+i*step,PA) for i,l in enumerate(wrap(sg['say'],930)[:mx])]
        lib.subs=still;o=[];last=None
        for a in sys.argv[2:]:
            k,t=a.split(':');t=float(t);last==k or use(k);last=k;sg=[s for s in SEG if s['sc']==k and s['t'][0]<=t<=s['t'][1]][-1];sg=dict(sg,a=-9,b=99,va=0);VT[:]=[t,sg];SC[k][1](t);assert c.status()==0,(a,c.status());sf.flush();o.append(small())
        sheet(o)
    elif sys.argv[1]=='still':
        real();o=[]
        for a in sorted(float(x) for x in sys.argv[2:]): frame(a);o.append(small())
        sheet(o)
    else:
        real();a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -threads 2 {out}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b): frame(i/FPS);p.stdin.write(fb.tobytes())
        p.stdin.close();assert p.wait()==0
