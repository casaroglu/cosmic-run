"""2.5D parallax from one still: Depth-Anything-V2 depth + depth-weighted backward warp (cv2.remap).
usage: parallax.py IMG OUT.mp4 --sec 6 --dx 0.03 --zoom 0.08 [--w 1920 --h 1080]"""
import argparse, subprocess, numpy as np, cv2, torch
from PIL import Image
from transformers import pipeline
ap=argparse.ArgumentParser(); ap.add_argument("img"); ap.add_argument("out")
ap.add_argument("--sec",type=float,default=6); ap.add_argument("--fps",type=int,default=30)
ap.add_argument("--dx",type=float,default=0.03); ap.add_argument("--dy",type=float,default=0.0)
ap.add_argument("--zoom",type=float,default=0.08); ap.add_argument("--fx",type=float,default=0.5); ap.add_argument("--fy",type=float,default=0.5); ap.add_argument("--z0",type=float,default=0.0); ap.add_argument("--w",type=int,default=1920); ap.add_argument("--h",type=int,default=1080)
a=ap.parse_args()
src=Image.open(a.img).convert("RGB")
# cover-crop to output aspect with 12% margin
W,H=a.w,a.h; m=1.12; sw,sh=src.size; s=max(W*m/sw,H*m/sh)
src=src.resize((int(sw*s),int(sh*s)),Image.LANCZOS); sw,sh=src.size
x0,y0=(sw-int(W*m))//2,(sh-int(H*m))//2; src=src.crop((x0,y0,x0+int(W*m),y0+int(H*m)))
dev="mps" if torch.backends.mps.is_available() else "cpu"
pipe=pipeline("depth-estimation",model="depth-anything/Depth-Anything-V2-Small-hf",device=dev)
d=np.array(pipe(src)["depth"].resize(src.size,Image.BILINEAR)).astype(np.float32)
d=(d-d.min())/(d.max()-d.min()+1e-6); d=cv2.GaussianBlur(d,(0,0),3)  # 1 = near
img=np.array(src); h,w=d.shape; cx,cy=w*a.fx,h*a.fy
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(a.fps),"-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","18",a.out],stdin=subprocess.PIPE)
n=int(a.sec*a.fps)
for i in range(n):
    t=i/(n-1); e=t*t*(3-2*t)
    z=1+a.z0+a.zoom*e*(0.35+0.65*d)          # near layers grow faster
    ox=a.dx*w*(e-0.5)*(d-0.3); oy=a.dy*h*(e-0.5)*(d-0.3)
    mx=(xx-cx)/z+cx-ox; my=(yy-cy)/z+cy-oy
    fr=cv2.remap(img,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    ox0,oy0=(w-W)//2,(h-H)//2
    p.stdin.write(fr[oy0:oy0+H,ox0:ox0+W].tobytes())
p.stdin.close(); p.wait(); print("ok",a.out)
