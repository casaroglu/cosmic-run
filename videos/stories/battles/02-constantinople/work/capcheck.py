"""Whisper on the finished file: spoken words vs caption times; and does the music contain voices?"""
import sys,re,json,difflib,numpy as np
sys.path.insert(0,'../voice')
S=json.load(open('S.json'))
from faster_whisper import WhisperModel
import subprocess
ld=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
W=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=6)
src=open('../voice/align.py').read();ns={};exec('import re\n'+src[src.index('NUM={'):src.index('def load')],ns);nm=ns['nm']
wd=json.load(open('../voice/words.json'));ex=[(n,s['va']+w[1],s['id']) for s in S for w in wd[s['id']] for n in nm(w[0])[:1] or []]
ex=[];[ex.append((n,s['va']+w[1],s['id'],i)) for s in S for w in wd[s['id']] for i,n in enumerate(nm(w[0]))]
g,_=W.transcribe(ld('../Constantinople_1453_EN.mp4'),language='en',beam_size=5,word_timestamps=True)
h=[(n,w.start,i) for q in g for w in q.words for i,n in enumerate(nm(w.word))]
m=difflib.SequenceMatcher(None,[e[0] for e in ex],[x[0] for x in h]);d=[];hit=set()
for a,b,n in m.get_matching_blocks():
    for k in range(n):
        hit.add(a+k)
        if ex[a+k][3]==0 and h[b+k][2]==0: d.append(h[b+k][1]-ex[a+k][1])
d=np.abs(d);print('words',len(ex),'heard',len(hit),'missed',[(e[0],e[2]) for i,e in enumerate(ex) if i not in hit]);print('offset median',round(float(np.median(d)),2),'p95',round(float(np.percentile(d,95)),2),'max',round(float(d.max()),2))
g,_=W.transcribe(ld('../music/mehter_1453.wav'),language='en',vad_filter=True);print('music text:',[(q.text,round(q.no_speech_prob,2)) for q in g][:6])
