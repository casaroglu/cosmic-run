# frame-to-frame check: freezes, black frames, one-frame jumps
import subprocess,numpy as np,sys,cv2
p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','scale=108:192','-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE);F=np.frombuffer(p.stdout.read(),np.uint8).reshape(-1,192,108).astype(float)
d=np.abs(np.diff(F,axis=0)).mean((1,2));m=F.mean((1,2));print('frames',len(F),'dark',[(round(i/30,2)) for i in np.nonzero(m<9)[0]][:20])
run=0;fr=[]
for i,x in enumerate(d):
    run=run+1 if x<.03 else 0
    if run==12: fr.append(round(i/30,2))
print('freeze',fr)
j=[(round(float(d[i]),1),round((i+1)/30,2)) for i in range(2,len(d)-2) if d[i]>6 and d[i]>2.5*max(d[i-2],d[i-1],d[i+1],d[i+2])];print('spikes',sorted(j,reverse=True)[:20])
