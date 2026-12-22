"""frames dir -> captioned mp4. usage: post.py framesdir out.mp4 [step]"""
import sys,json,glob,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
src,out=sys.argv[1:3]; step=int(sys.argv[3]) if len(sys.argv)>3 else 1; W,H=1920,1080; FPS=24
TL=json.load(open('voice/timeline.json')); F=lambda s,w=900:(lambda f:(f.set_variation_by_axes([w]),f)[1])(ImageFont.truetype('/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf',s))
logo=Image.open('/Users/canberkasaroglu/cizgi/ai-future-long/logo.png').convert('RGBA').resize((104,104),Image.LANCZOS); f1,f2,f3,fb,fs=F(66),F(30,800),F(28,800),F(150),F(58)
NAME=dict(phone=('“TOMMY” · PHONE','#8fd3ff'),gran=('GRANDMA','#d9b3ff'),boy=('TOMMY','#7fe3cf'),claude=('CLAUDE','#ffb27a'))
fr=sorted(glob.glob(src+'/f*.png')); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS/step),'-i','-','-i','voice/mix.wav','-c:v','libx264','-crf','15','-preset','medium','-pix_fmt','yuv420p','-r',str(FPS),'-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
yy,xx=np.mgrid[0:H,0:W]; vig=1-.22*np.clip(np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))-.62,0,1)**1.5; vig=vig[...,None].astype(np.float32); G=np.random.default_rng(1).normal(size=(6,H,W,1)).astype(np.float32)*1.6
for n,fn in enumerate(fr):
    i=int(os.path.basename(fn)[1:5]); t=i/FPS; im=Image.open(fn).convert('RGB').resize((W,H),Image.LANCZOS); im=im.filter(ImageFilter.UnsharpMask(1.2,45,2)); im=Image.fromarray(np.clip(np.asarray(im,np.float32)*vig+G[n%6],0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    im.paste(logo,(36,30),logo); w=d.textlength('I ASKED CLAUDE · 2031',font=f2); ov=Image.new('RGBA',(W,H)); ImageDraw.Draw(ov).rounded_rectangle((158,58,158+w+36,106),14,fill=(20,16,22,170)); im.paste(ov,(0,0),ov); d.text((176,82),'I ASKED CLAUDE · 2031',font=f2,fill='white',anchor='lm')
    s=next((s for s in TL['segs'] if s['s']-.04<=t<s['e']+(.10 if s['k']!='c1' else .02)),None); ws=[]
    if s: ws=[x for x in TL['words'] if x['k']==s['k']]; toks=s['text'].replace('twenty thirty-one','2031').split(); 
    if t>=TL['end']+.08: s=dict(sp='phone',k='p1'); toks=['Grandma?']; ws=[dict(s=t,e=t)]
    if s:
        nm,c=NAME[s['sp']]; cur=sum(x['s']<=t+.02 for x in ws)-1; m=max(1,len(ws)); cur=int(np.clip(round(cur*(len(toks)-1)/max(1,m-1)),0,len(toks)-1)); sp=d.textlength(' ',font=f1); L=[d.textlength(q,font=f1) for q in toks]; x=(W-sum(L)-sp*(len(L)-1))/2; y=1003
        tw=d.textlength(nm,font=f3); ov=Image.new('RGBA',(W,H)); ImageDraw.Draw(ov).rounded_rectangle((W/2-tw/2-18,924,W/2+tw/2+18,964),12,fill=(20,16,22,190)); im.paste(ov,(0,0),ov); d.text((W/2,944),nm,font=f3,fill=c,anchor='mm')
        for k,(q,l) in enumerate(zip(toks,L)): d.text((x,y),q,font=f1,fill='#ffd23f' if k==cur else 'white',stroke_width=8,stroke_fill='#120d12',anchor='lm'); x+=l+sp
    p.stdin.write(im.tobytes())
    if len(sys.argv)>4 and i%int(sys.argv[4])==0: im.save(f'{os.path.dirname(out)}/post_{i:04d}.jpg',quality=90)
p.stdin.close(); p.wait(); print(out,len(fr))
