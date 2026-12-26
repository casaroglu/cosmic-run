import subprocess,numpy as np,difflib,re
from timeline import S,WD
from faster_whisper import WhisperModel
r=subprocess.run('ffmpeg -v error -i mix.wav -ac 1 -ar 16000 -f f32le -'.split(),capture_output=True).stdout
g,_=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4).transcribe(np.frombuffer(r,np.float32),word_timestamps=True,beam_size=1)
n=lambda x:re.sub('[^a-z0-9]','',x.lower());h=[(n(w.word),w.start) for s in g for w in s.words]
c=[(n(q[0]),s['va']+q[1]) for s in S for q in WD[s['id']]]
d=[];hit=0
for a,b,k in difflib.SequenceMatcher(None,[x[0] for x in c],[x[0] for x in h],autojunk=False).get_matching_blocks():
    for i in range(k): d.append((h[b+i][1]-c[a+i][1],c[a+i]));hit+=1
v=np.array([x[0] for x in d]);print('caption words',len(c),'heard over music+fx',hit,'offset median',np.median(v).round(2),'p95 |offset|',np.percentile(abs(v),95).round(2));print([(round(a,2),w,round(t,1)) for a,(w,t) in d if abs(a)>.45])
