import librosa,numpy as np
y,sr=librosa.load('a.wav',sr=22050);print('len',len(y)/sr)
r=librosa.feature.rms(y=y,frame_length=sr*4,hop_length=sr*4)[0];print('rms per 4 s',np.round(20*np.log10(r+1e-6)).astype(int).tolist())
print('tempo',librosa.beat.beat_track(y=y,sr=sr)[0])
h=librosa.effects.harmonic(y,margin=3);C=np.abs(librosa.cqt(h,sr=sr,hop_length=512,fmin=librosa.note_to_hz('C4'),n_bins=36));C=librosa.decompose.nn_filter(C) if 0 else C
n=C.argmax(0);m=C.max(0)>.12*C.max();s=[];k=0
for a,b in zip(n,m):
    if not b: k=0;continue
    if s and s[-1][0]==a: s[-1][1]+=1
    else: s.append([a,1])
q=[a for a,c in s if c>=5];q=[a for i,a in enumerate(q) if not i or a!=q[i-1]];iv=[(b-a)%12 for a,b in zip(q,q[1:])]
print('notes',len(q),'show-theme figure (down 5th, up m3, up M2):',sum(iv[i:i+3]==[5,3,2] for i in range(len(iv)-2)))
t=0;Q=[];p=0
for a,b in zip(n,m):
    if b and (not Q or Q[-1][0]!=a or p==0): Q.append([a,t,1])
    elif b: Q[-1][2]+=1
    p=b;t+=1
Q=[x for x in Q if x[2]>=5];Q=[x for i,x in enumerate(Q) if not i or x[0]!=Q[i-1][0]]
N='C C# D D# E F F# G G# A A# B'.split()
for i in range(len(Q)-3):
    if [(Q[j+1][0]-Q[j][0])%12 for j in(i,i+1,i+2)]==[5,3,2]: print('at %.1fs'%(Q[i][1]*512/sr),[(N[x[0]%12],round(x[2]*512/sr,2)) for x in Q[max(0,i-2):i+8]])
print('melody 27-45 s',' '.join(N[x[0]%12] for x in Q if 27<x[1]*512/sr<45))
