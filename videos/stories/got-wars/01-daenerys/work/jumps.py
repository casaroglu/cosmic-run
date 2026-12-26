"""frame-to-frame change over the film: a spike means a jump or a flash"""
import subprocess,numpy as np
r=subprocess.run('ffmpeg -v error -i video.mp4 -vf scale=108:192,format=gray -f rawvideo -'.split(),capture_output=True).stdout
f=np.frombuffer(r,np.uint8).reshape(-1,192,108).astype(float)[:,16:110];d=np.abs(np.diff(f,axis=0)).mean((1,2));m=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))])
print('frames',len(f),'median',d.mean().round(2),'max',d.max().round(2),'at',round((d.argmax()+1)/30,2));print('spikes',[(round((i+1)/30,2),round(d[i],1),round(m[i],1)) for i in range(len(d)) if d[i]>3*m[i]+1.2])
