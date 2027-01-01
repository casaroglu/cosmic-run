#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <dispatch/dispatch.h>
typedef float F; typedef struct{F x,y,z;}V;
static V v(F a,F b,F c){V r={a,b,c};return r;}
static V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static V mul(V a,F k){return v(a.x*k,a.y*k,a.z*k);}
static F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static V nrm(V a){return mul(a,1/sqrtf(dot(a,a)));}
#define W 1080
#define H 1920
static F *hm; static int hn; static void mkmax(); static F S,L,hmax; static uint8_t *mip[13]; static int mn[13],nm;
static uint8_t *det; static F detm,deta;
static F zb[W*H]; uint8_t *fb; /*BGRA*/
static V C,Rt,Up,Fw; static F foc,cx=540,cy=850; static F fogd; static F fogc[3];
static F stone=0,sX0,sZ0,sZ1,ambR=1,ambG=1,ambB=1;
void setstone(F k,F z0,F z1){stone=k;sZ0=z0;sZ1=z1;}
static F cl(F x,F a,F b){return x<a?a:x>b?b:x;}
static F ss(F a,F b,F x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static uint32_t rs=12345; static F rnd(){rs^=rs<<13;rs^=rs>>17;rs^=rs<<5;return (rs>>8)/16777216.f;}
F hgt(F x,F z){F u=(x/S+.5f)*(hn-1),w=(z/S+.5f)*(hn-1);u=cl(u,0,hn-1.01f);w=cl(w,0,hn-1.01f);int i=u,j=w;F a=u-i,b=w-j;F*p=hm+j*hn+i;
 return (p[0]*(1-a)+p[1]*a)*(1-b)+(p[hn]*(1-a)+p[hn+1]*a)*b;}
/* smooth copy of the ground for the camera target, so crossing a wall or a breach never jolts the frame */
#define SG 128
static F sg_[SG*SG];
static void mksm(){int k=hn/SG;static F t[SG*SG];for(int j=0;j<SG;j++)for(int i=0;i<SG;i++){F q=0;for(int b=0;b<k;b++)for(int a=0;a<k;a++)q+=hm[(j*k+b)*hn+i*k+a];sg_[j*SG+i]=q/(k*k);}
 for(int p=0;p<6;p++){for(int j=0;j<SG;j++)for(int i=0;i<SG;i++){F q=0;int n=0;for(int d=-4;d<=4;d++){int x=p&1?i:i+d,y=p&1?j+d:j;if(x<0||y<0||x>=SG||y>=SG)continue;q+=sg_[y*SG+x];n++;}t[j*SG+i]=q/n;}memcpy(sg_,t,sizeof t);}}
static F hsm(F x,F z){F u=(x/S+.5f)*SG-.5f,w=(z/S+.5f)*SG-.5f;u=cl(u,0,SG-1.01f);w=cl(w,0,SG-1.01f);int i=u,j=w;F a=u-i,b=w-j;F*p=sg_+j*SG+i;return (p[0]*(1-a)+p[1]*a)*(1-b)+(p[SG]*(1-a)+p[SG+1]*a)*b;}
void world(F*h,int n,F size,F slope,uint8_t*tex,int tn,uint8_t*d,F dm,F da,F fd,F fr,F fg,F fbb){hm=h;hn=n;S=size;L=slope;hmax=0;for(int i=0;i<n*n;i++)if(h[i]>hmax)hmax=h[i];mkmax();mksm();
 det=d;detm=dm;deta=da;fogd=fd;fogc[0]=fbb;fogc[1]=fg;fogc[2]=fr;
 for(int i=1;i<nm;i++)free(mip[i]);mip[0]=tex;mn[0]=tn;nm=1;while(mn[nm-1]>8){int m=mn[nm-1]/2;uint8_t*s=mip[nm-1],*o=malloc(m*m*3);for(int j=0;j<m;j++)for(int i=0;i<m;i++)for(int c=0;c<3;c++)
  o[(j*m+i)*3+c]=(s[(2*j*2*m+2*i)*3+c]+s[(2*j*2*m+2*i+1)*3+c]+s[((2*j+1)*2*m+2*i)*3+c]+s[((2*j+1)*2*m+2*i+1)*3+c]+2)/4;mip[nm]=o;mn[nm]=m;nm++;}}
void cam(F tx,F tz,F dist,F yaw,F pitch,F fovv){V t=v(tx,hsm(tx,tz),tz);Fw=v(sinf(yaw)*cosf(pitch),-sinf(pitch),cosf(yaw)*cosf(pitch));C=add(t,mul(Fw,-dist));
 Rt=nrm(cross(v(0,1,0),Fw));Up=cross(Fw,Rt);foc=H/2/tanf(fovv/2);}
int proj(F x,F y,F z,F*o){V d=add(v(x,y,z),mul(C,-1));F w=dot(d,Fw);if(w<=1e-3)return 0;o[0]=cx+dot(d,Rt)/w*foc;o[1]=cy-dot(d,Up)/w*foc;o[2]=w;return 1;}
static void samp(int l,F u,F w,F*o){int n=mn[l];uint8_t*t=mip[l];u=u*n-.5f;w=w*n-.5f;u=cl(u,0,n-1.01f);w=cl(w,0,n-1.01f);int i=u,j=w;F a=u-i,b=w-j;uint8_t*p=t+(j*n+i)*3,*q=p+n*3;
 for(int c=0;c<3;c++)o[c]=(p[c]*(1-a)+p[c+3]*a)*(1-b)+(q[c]*(1-a)+q[c+3]*a)*b;}
/* coarse max-height grid: lets a ray jump over cells it cannot touch */
#define CB 16
static F mxg[512*512];static int mg;
static void mkmax(){mg=(hn+CB-1)/CB;dispatch_apply(mg,dispatch_get_global_queue(QOS_CLASS_USER_INITIATED,0),^(size_t J){for(int i=0;i<mg;i++){F m=-1e9;int j0=J*CB,j1=j0+CB+1,i0=i*CB,i1=i0+CB+1;if(j1>hn)j1=hn;if(i1>hn)i1=hn;for(int j=j0;j<j1;j++)for(int k=i0;k<i1;k++){F q=hm[j*hn+k];if(q>m)m=q;}mxg[J*mg+i]=m;}});}
static void trow(int y);
void terrain(){dispatch_apply(H,dispatch_get_global_queue(QOS_CLASS_USER_INITIATED,0),^(size_t y){trow((int)y);});}
static void trow(int y){
 for(int x=0;x<W;x++){V d=add(Fw,add(mul(Rt,(x+.5f-cx)/foc),mul(Up,(cy-y-.5f)/foc)));F hl=sqrtf(d.x*d.x+d.z*d.z);
  uint8_t*o=fb+(y*W+x)*4;F t=0;if(d.y>=-.01f){for(int c=0;c<3;c++)o[c]=fogc[c];zb[y*W+x]=1e9;continue;}
  t=(C.y-hmax)/-d.y;if(t<0)t=0;F k=1/(-d.y+L*hl);
  F gs=(hn-1)/S;
  F eps=.0004f,tp=t;for(int i=0;i<600;i++){
   F U=((C.x+d.x*t)/S+.5f)*(hn-1),Q=((C.z+d.z*t)/S+.5f)*(hn-1);
   if(U>0&&Q>0&&U<hn-1&&Q<hn-1){int ci=(int)U/CB,cj=(int)Q/CB;F du=d.x*gs,dq=d.z*gs;F tu=du>0?((ci+1)*CB-U)/du:du<0?(ci*CB-U)/du:1e9f,tq=dq>0?((cj+1)*CB-Q)/dq:dq<0?(cj*CB-Q)/dq:1e9f;F te=(tu<tq?tu:tq);
    if(C.y+d.y*(t+te)>mxg[cj*mg+ci]){tp=t;t+=te+t*1e-6f+.02f/(gs*(hl+1e-3f));continue;}}
   F yy=C.y+d.y*t,g=yy-hgt(C.x+d.x*t,C.z+d.z*t);if(g<0){F lo=tp,hi=t;for(int j=0;j<12;j++){F m=(lo+hi)*.5f;if(C.y+d.y*m-hgt(C.x+d.x*m,C.z+d.z*m)<0)hi=m;else lo=m;}t=hi;break;}if(g<eps*t*.02f)break;tp=t;F st=g*k;if(st<t*.0002f)st=t*.0002f;t+=st;}
  zb[y*W+x]=t;F X=C.x+d.x*t,Z=C.z+d.z*t;F px=t/foc*1.25f/(S/mn[0]);F l=px>1?log2f(px):0;if(l>nm-1.01f)l=nm-1.01f;int li=l;F lf=l-li;F a[3],b[3];
  samp(li,X/S+.5f,Z/S+.5f,a);if(lf>.02f){samp(li+1,X/S+.5f,Z/S+.5f,b);for(int c=0;c<3;c++)a[c]+=(b[c]-a[c])*lf;}
  F dk=1;F dp=t/foc/detm;if(dp<2){int i=(int)floorf(X/detm)&511,j=(int)floorf(Z/detm)&511;F fx=X/detm-floorf(X/detm),fz=Z/detm-floorf(Z/detm);int i2=(i+1)&511,j2=(j+1)&511;
   F q=(det[j*512+i]*(1-fx)+det[j*512+i2]*fx)*(1-fz)+(det[j2*512+i]*(1-fx)+det[j2*512+i2]*fx)*fz;dk=1+(q-128)/128*deta*(1-dp/2);}
  if(stone>0&&Z>sZ0&&Z<sZ1){F e=S/(hn-1)*.8f;F gx=(hgt(X+e,Z)-hgt(X-e,Z))/(2*e),gz=(hgt(X,Z+e)-hgt(X,Z-e))/(2*e);F sl=sqrtf(gx*gx+gz*gz);F q=ss(.9f,2.2f,sl);if(q>0){
    F Y=C.y+d.y*t;F nx=-gx/sl,nz=-gz/sl;F li=.60f+.42f*cl(-.62f*nx-.60f*nz,-.6f,1);F u=fabsf(nx)>fabsf(nz)?Z:X;
    F by=Y/3.1f;F br=by-floorf(by);F brick=ss(.0f,.05f,br)*(1-ss(.20f,.25f,br));F row=Y/.62f;int ri=floorf(row);F fr=row-ri;F cu=u/1.25f+(ri&1)*.5f;F fu=cu-floorf(cu);
    F fade=cl(1.6f-t/foc*3.2f,0,1);F mort=(1-ss(.0f,.12f,fr)+1-ss(.0f,.08f,fu));mort=cl(mort,0,1)*(1-brick)*fade;unsigned hs=(unsigned)(ri*73856093)^(unsigned)((int)floorf(cu)*19349663);hs=(hs>>7)&255;F rv=.90f+.18f*hs/255.f*fade+.05f*(1-fade);
    F st[3]={150,182,204},bk[3]={92,112,176};for(int c=0;c<3;c++){F v0=(st[c]+(bk[c]-st[c])*brick*.85f)*rv*(1-.28f*mort)*li;a[c]+=(v0-a[c])*q;}}}
  F f=1-expf(-(t/fogd)*(t/fogd));for(int c=0;c<3;c++)o[c]=cl((a[c]*dk)*(1-f)+fogc[c]*f,0,255);o[3]=255;}}
static void cap(F x0,F y0,F x1,F y1,F r,const F*c,F al,F depth){
 int a=floorf(fminf(x0,x1)-r-1),b=ceilf(fmaxf(x0,x1)+r+1),e=floorf(fminf(y0,y1)-r-1),g=ceilf(fmaxf(y0,y1)+r+1);if(a<0)a=0;if(e<0)e=0;if(b>W-1)b=W-1;if(g>H-1)g=H-1;
 F dx=x1-x0,dy=y1-y0,q=dx*dx+dy*dy+1e-6f;if(r<.5f){al*=r/.5f;r=.5f;}
 for(int y=e;y<=g;y++)for(int x=a;x<=b;x++){F u=cl(((x-x0)*dx+(y-y0)*dy)/q,0,1);F ex=x-x0-dx*u,ey=y-y0-dy*u;F k=r+.5f-sqrtf(ex*ex+ey*ey);if(k<=0)continue;if(k>1)k=1;k*=al;
  if(depth>0&&zb[y*W+x]<depth*.985f)continue;uint8_t*o=fb+(y*W+x)*4;for(int i=0;i<3;i++)o[i]+=(c[i]-o[i])*k;}}
/* soft puff */
void puff(F x,F y,F z,F R,F al,F r_,F g_,F b_){F p[3];if(!proj(x,y,z,p))return;F r=R*foc/p[2];F c[3]={b_,g_,r_};int a=cl(p[0]-r,0,W-1),b=cl(p[0]+r,0,W-1),e=cl(p[1]-r,0,H-1),g=cl(p[1]+r,0,H-1);
 for(int yy=e;yy<=g;yy++)for(int xx=a;xx<=b;xx++){F d=((xx-p[0])*(xx-p[0])+(yy-p[1])*(yy-p[1]))/(r*r);if(d>=1)continue;F k=al*(1-d)*(1-d);uint8_t*o=fb+(yy*W+xx)*4;for(int i=0;i<3;i++)o[i]+=(c[i]-o[i])*k;}}
/* agents: side 0 York 1 Lancaster 2 Norfolk */
typedef struct{F x,z,vx,vz,hx,hz,ph,tr,q;uint8_t side,st,kind;}A; /* st 0 live 1 dead 2 routing 3 crossed 4 gone*/
#define MA 14000
static A ag[MA];static int na;static F PH;
static const F liv[3][3]={{88,124,122},{88,124,122},{92,112,112}}; /*BGR: one neutral olive for everybody: the scene is true of both armies*/
int addag(F x,F z,int side,int kind){if(na>=MA)return -1;A*a=ag+na;memset(a,0,sizeof*a);a->x=a->hx=x;a->z=a->hz=z;a->side=side;a->kind=kind;a->ph=rnd()*6.28f;a->q=rnd();return na++;}
void clearag(){na=0;} void setph(F p){PH=p;} void seed(int s){rs=s*7919+17;}
void movag(int i,F x,F z){ag[i].x=x;ag[i].z=z;}
F beck(F z){return -600+62*sinf(z/170)+32*sinf(z/71+1)+(z>500?(z-500)*(z-500)/1500:0);}
static int cmpi(const void*a,const void*b){F d=*(F*)b-*(F*)a;return d>0?1:d<0?-1:0;}
typedef struct{F d;int i;}K; static K ks[MA];
static void man(A*a,F T,F fade){F p[3],q[3],y=hgt(a->x,a->z);if(!proj(a->x,y,a->z,p))return;if(p[0]<-20||p[0]>W+20||p[1]<-20||p[1]>H+20)return;F s=PH*foc/p[2];const F dk[3]={34,28,26};
 F sh[3]={70,58,50};
 if(a->st==1){F an=a->ph;cap(p[0]-cosf(an)*s*.4f,p[1]-sinf(an)*s*.16f,p[0]+cosf(an)*s*.4f,p[1]+sinf(an)*s*.16f,s*.17f,dk,.8f*fade,p[2]);F c[3];for(int i=0;i<3;i++)c[i]=liv[a->side][i]*.55f;cap(p[0],p[1],p[0]+cosf(an)*s*.15f,p[1],s*.13f,c,.8f*fade,p[2]);return;}
 F sp=sqrtf(a->vx*a->vx+a->vz*a->vz);F bob=sp>4?fabsf(sinf(T*11+a->ph))*s*.12f:0;F up=s*.62f*(.75f+.25f*(-Fw.y<.9f)); F ly=a->vx*Rt.x+a->vz*Rt.z;F lean=cl(ly*.004f,-.2f,.2f)*s;
 cap(p[0],p[1],p[0]+s*.5f,p[1]+s*.10f,s*.17f,sh,.35f*fade,p[2]);
 if(a->kind==3){ /* rider: horse body along the heading, then the man sits higher */
  F hv=sp>1e-6f?1/sp:0,ux=a->vx*hv,uz=a->vz*hv;if(sp<=1e-6f){ux=a->hx;uz=a->hz;}F e[3],g_[3];F l=PH*.62f;if(!proj(a->x+ux*l,y+PH*.52f,a->z+uz*l,e)||!proj(a->x-ux*l,y+PH*.52f,a->z-uz*l,g_))return;
  F hb=(sp>0?fabsf(sinf(T*9+a->ph)):0)*s*.12f;F br=.7f+.6f*a->q;F ho[3]={38*br,54*br,84*br},hd[3]={24*br,36*br,58*br};
  for(int i=0;i<4;i++){F u=i<2?.8f:-.8f,sw=(sp>0?sinf(T*9+a->ph+i*1.7f):0)*.35f;F lx=p[0]+(e[0]-g_[0])*.5f*u,ly2=p[1]+(e[1]-g_[1])*.5f*u;cap(lx,ly2-hb-s*.40f,lx+(e[0]-g_[0])*.5f*sw+(i&1?s*.10f:-s*.10f),ly2,s*.055f,hd,fade,p[2]);}
  cap(g_[0],g_[1]-hb,e[0],e[1]-hb,s*.20f,ho,fade,p[2]);cap(e[0],e[1]-hb,e[0]+(e[0]-g_[0])*.22f,e[1]-hb-s*.42f,s*.11f,ho,fade,p[2]);cap(e[0]+(e[0]-g_[0])*.22f,e[1]-hb-s*.42f,e[0]+(e[0]-g_[0])*.42f,e[1]-hb-s*.34f,s*.085f,hd,fade,p[2]);
  p[1]-=hb+s*.55f;}
 cap(p[0],p[1]-bob-s*.12f,p[0]+lean,p[1]-bob-up*.72f,s*.2f,dk,fade,p[2]);
 F c[3],m=.8f+.35f*a->q;for(int i=0;i<3;i++)c[i]=cl(liv[a->side][i]*m,0,255);
 cap(p[0]+lean*.5f,p[1]-bob-up*.38f,p[0]+lean,p[1]-bob-up*.68f,s*.17f,c,fade,p[2]);
 F he[3]={150,178,214},sk[3]={34,30,30};cap(p[0]+lean*1.2f,p[1]-bob-up*.98f,p[0]+lean*1.2f,p[1]-bob-up*.99f,s*.10f,he,fade,p[2]);F hm_[3]={70,98,96};if(a->kind==5){hm_[0]=34+30*a->q;hm_[1]=44+44*a->q;hm_[2]=58+60*a->q;}cap(p[0]+lean*1.2f-s*.03f,p[1]-bob-up*1.13f,p[0]+lean*1.2f+s*.03f,p[1]-bob-up*1.13f,s*(a->kind==5?.10f:.135f),hm_,fade,p[2]);(void)sk;if(a->kind!=5){F pk[3]={48,62,64};cap(p[0]+lean*.4f-s*.10f,p[1]-bob-up*.45f,p[0]+lean*.8f-s*.10f,p[1]-bob-up*.68f,s*.13f,pk,fade,p[2]);}
 if(a->kind==1&&a->st==0&&s>5){F sw=0;F wo[3]={190,196,200};cap(p[0]+s*.2f,p[1]-bob-s*.1f,p[0]+s*(.24f+sw),p[1]-bob-s*1.35f,s*.035f,wo,.9f*fade,p[2]);}
 if(a->kind==2){F wo[3]={40,48,60};F tx=p[0],ty=p[1]-bob-s*3.1f;cap(p[0],p[1]-bob,tx,ty,s*.07f,wo,fade,p[2]);
  for(int i=0;i<9;i++){F u=i/8.f,u2=(i+1)/8.f;F fx=1.7f*s*u,wv=sinf(T*9-u*5+a->ph)*s*.16f*u;F hh=s*.42f*(1-.45f*u);F cc[3];F l=.85f+.3f*sinf(T*9-u*5+a->ph);for(int j=0;j<3;j++)cc[j]=cl(liv[a->side][j]*l,0,255);
   (void)u2;cap(tx+fx*.8f,ty+hh*.1f+wv-s*.1f*u,tx+fx*.8f,ty+hh*1.6f+wv-s*.1f*u,s*.14f,cc,fade,p[2]);}
  F wh[3]={236,240,242};cap(tx+s*.42f,ty+s*.34f,tx+s*.42f,ty+s*.35f,s*.15f,a->side==1?wh:wh,fade,p[2]);}}
void agents(F T,F fade){int n=0;for(int i=0;i<na;i++){if(ag[i].st==4)continue;F d=(ag[i].x-C.x)*Fw.x+(ag[i].z-C.z)*Fw.z;ks[n].d=d+(ag[i].st==1?1e5:0);ks[n++].i=i;}
 qsort(ks,n,sizeof(K),cmpi);for(int i=0;i<n;i++)man(ag+ks[i].i,T,fade);}
/* arrows */
typedef struct{F x0,z0,x1,z1,t0,fl,ap;uint8_t side,st;}R;
#define MR 9000
static R ar[MR];static int nr;
static F Tn=0;void settn(F t){Tn=t;}void simreset(){na=0;nr=0;}
void agst(int i,int st,F vx,F vz){ag[i].st=st;ag[i].vx=vx;ag[i].vz=vz;}
void addarrow(F x0,F z0,F x1,F z1,F t0,F fl,F ap,int side){if(nr>=MR)return;R*r=ar+nr++;r->x0=x0;r->z0=z0;r->x1=x1;r->z1=z1;r->t0=t0;r->fl=fl;r->ap=ap;r->side=side;r->st=1;}
void cleararrows(){nr=0;}
void patch(F*src){memcpy(hm,src,sizeof(F)*hn*hn);mkmax();}
void grade(F r,F g,F b,F lift){for(int i=0;i<W*H;i++){uint8_t*o=fb+i*4;o[2]=cl(o[2]*r+lift*.5f,0,255);o[1]=cl(o[1]*g+lift*.6f,0,255);o[0]=cl(o[0]*b+lift,0,255);}}
void arrows(){F c0[3]={30,26,24};for(int i=0;i<nr;i++){R*r=ar+i;if(!r->st)continue;F p[3],q[3];
 if(r->st==1){F u=(Tn-r->t0)/r->fl,u2=u-.055f;if(u2<0)u2=0;for(int k=0;k<1;k++){F X=r->x0+(r->x1-r->x0)*u,Z=r->z0+(r->z1-r->z0)*u,Y=hgt(X,Z)+4*r->ap*u*(1-u)+4;F X2=r->x0+(r->x1-r->x0)*u2,Z2=r->z0+(r->z1-r->z0)*u2,Y2=hgt(X2,Z2)+4*r->ap*u2*(1-u2)+4;
   if(proj(X,Y,Z,p)&&proj(X2,Y2,Z2,q)){F w=.9f*PH/7*foc/p[2]*.62f;cap(q[0],q[1],p[0],p[1],fmaxf(w,.8f),c0,.92f,0);} F g=hgt(X,Z);if(proj(X,g,Z,p)){F s[3]={90,76,66};cap(p[0],p[1],p[0]+2,p[1]+1,1.2f,s,.3f,p[2]);}}}
 else{F y=hgt(r->x1,r->z1);if(proj(r->x1,y,r->z1,p)){F s=PH*foc/p[2];cap(p[0],p[1],p[0]-s*.12f,p[1]-s*.6f,s*.06f,c0,.85f,p[2]);F w[3]={225,228,232};cap(p[0]-s*.1f,p[1]-s*.5f,p[0]-s*.12f,p[1]-s*.62f,s*.09f,w,.9f,p[2]);}}}}
/* wind-driven snow in a camera box; wind toward +z */
void snow(F T,int n,F wind,F al,F sz,F dcen){uint32_t sv=rs;rs=99;F B=dcen*.75f;F c[3]={255,252,248};for(int i=0;i<n;i++){F a=rnd(),b=rnd(),d=rnd(),e=rnd();F X=(a-.5f)*B*.75f+sinf(T*1.3f+e*40)*B*.006f;F Z=fmodf(b*B+T*wind*(.7f+.6f*e),B)-B*.5f;F Y=fmodf(d*B+1000*B-T*wind*.33f*(.7f+.6f*e),B);
  X+=C.x+Fw.x*dcen*.62f;Z+=C.z+Fw.z*dcen*.62f;Y+=C.y+Fw.y*dcen*.62f-B*.5f;F p[3],q[3];if(!proj(X,Y,Z,p)||p[2]<dcen*.12f)continue;if(p[0]<-30||p[0]>W+30||p[1]<-30||p[1]>H+30)continue;
  if(p[2]>zb[(int)cl(p[1],0,H-1)*W+(int)cl(p[0],0,W-1)])continue;if(!proj(X,Y+wind*.33f*.02f,Z-wind*.02f,q))continue;F r=sz*dcen/p[2]*(.5f+e);if(r>4.5f)r=4.5f;F fa=al*cl((p[2]/dcen-.12f)*5,0,1);cap(p[0],p[1],q[0],q[1],r,c,fa*(r>2.5f?.45f:.85f),0);}rs=sv;}
void setfb(uint8_t*p){fb=p;}
void white(F k,F r,F g,F b){F c[3]={b,g,r};int K=k*256;int ic[3]={c[0],c[1],c[2]};for(int i=0;i<W*H;i++)for(int j=0;j<3;j++)fb[i*4+j]+=((ic[j]-fb[i*4+j])*K)>>8;}
void counts(int*o){memset(o,0,40);for(int i=0;i<na;i++)o[ag[i].side*3+(ag[i].st==1?1:ag[i].st>=2?2:0)]++;}

F camh(F x,F z){return hsm(x,z);}
