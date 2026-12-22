"""Potato scene with several grandma voices, numbered -> ../buyukanne-sesleri.mp4"""
import sys,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,os.path.expanduser("~/cosmic-run/.claude/skills/story-video/scripts")); import build_audio as B
from PIL import Image,ImageDraw,ImageFont
SR=B.SR; T0,T1=2.95,6.25; n=int((T1-T0)*SR); dlg,_=sf.read('dialogue.wav',dtype='float32'); m2=dlg[int(5.38*SR):int(6.25*SR)]
def ff(x,af): sf.write('_a.wav',x,SR); subprocess.run(['ffmpeg','-v','error','-y','-i','_a.wav','-af',af,'-ar',str(SR),'-ac','1','_b.wav'],check=True); return sf.read('_b.wav',dtype='float32')[0]
P=lambda p,vib=0,hi=0:f"asetrate=24000*{p},aresample=24000,atempo={1/p:.3f}"+(f",vibrato=f=5.2:d={vib}" if vib else "")+(f",treble=g={hi}" if hi else "")
O=[('0  ŞİMDİKİ',None,0,None),('1','bf_isabella',.86,P(.94,0,-1)),('2','bf_lily',.84,P(.90,.05,-2)),('3','bf_alice',.84,P(.93,.05,-2)),('4','af_kore',.82,P(.90,0,-2)),('5','af_sarah',.80,P(.86,.06,-3))]
F=ImageFont.truetype('/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf',84); F.set_variation_by_axes([900]); A=[]
for k,(lab,v,s,af) in enumerate(O):
    a=np.zeros(n,np.float32)
    if v is None: x=dlg[int(3.55*SR):int(5.2*SR)]
    else: x=ff(B.tts("Is that... a potato?",v,s),af); i=np.nonzero(np.abs(x)>.02*np.abs(x).max())[0]; x=x[i[0]:i[-1]+int(.05*SR)]; L=1.72*SR
    if v and len(x)>L: x=ff(x,f"atempo={len(x)/L:.3f}")
    x=x/np.abs(x).max()*.8; j=int(.60*SR); a[j:j+len(x)]+=x; j=int((5.38-T0)*SR); a[j:j+len(m2)]+=m2[:n-j]; A.append(a); print(lab,v,round(len(x)/SR,2))
    im=Image.new('RGBA',(1080,1920)); d=ImageDraw.Draw(im); w=d.textlength(lab,font=F); d.rounded_rectangle((540-w/2-44,60,540+w/2+44,190),36,fill='#17131a'); d.text((540,125),lab,font=F,fill='#ffd23f',anchor='mm'); im.save(f'_l{k}.png')
sf.write('_all.wav',np.concatenate(A),SR); N=len(O)
cmd=['ffmpeg','-v','error','-y','-i','../Paintroom_ad02_next.mp4']+sum([['-i',f'_l{k}.png'] for k in range(N)],[])+['-i','_all.wav']
fc=f"[0:v]trim={T0}:{T1},setpts=PTS-STARTPTS,split={N}"+''.join(f'[v{k}]' for k in range(N))+';'+';'.join(f'[v{k}][{k+1}:v]overlay,scale=720:-2[o{k}]' for k in range(N))+';'+''.join(f'[o{k}]' for k in range(N))+f'concat=n={N}:v=1:a=0[v];[{N+1}:a]loudnorm=I=-15:TP=-1.5[a]'
subprocess.run(cmd+['-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart','../buyukanne-sesleri.mp4'],check=True)
for f in os.listdir('.'):
    if f.startswith('_l'): os.remove(f)
