#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef float F; typedef struct{F x,y,z;}V;
static V v(F a,F b,F c){V r={a,b,c};return r;}
static V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static V mul(V a,F k){return v(a.x*k,a.y*k,a.z*k);}
static F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static V nrm(V a){return mul(a,1/sqrtf(dot(a,a)));}
#define W 1080
#define H 1920
static F *hm; static int hn; static F S,L,hmax; static uint8_t *mip[13]; static int mn[13],nm;
static uint8_t *det; static F detm,deta;
static F zb[W*H]; uint8_t *fb; /*BGRA*/
static V C,Rt,Up,Fw; static F foc,cx=540,cy=850; static F fogd; static F fogc[3];
static F cl(F x,F a,F b){return x<a?a:x>b?b:x;}
static F ss(F a,F b,F x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static uint32_t rs=12345; static F rnd(){rs^=rs<<13;rs^=rs>>17;rs^=rs<<5;return (rs>>8)/16777216.f;}
F hgt(F x,F z){F u=(x/S+.5f)*(hn-1),w=(z/S+.5f)*(hn-1);u=cl(u,0,hn-1.01f);w=cl(w,0,hn-1.01f);int i=u,j=w;F a=u-i,b=w-j;F*p=hm+j*hn+i;
 return (p[0]*(1-a)+p[1]*a)*(1-b)+(p[hn]*(1-a)+p[hn+1]*a)*b;}
void world(F*h,int n,F size,F slope,uint8_t*tex,int tn,uint8_t*d,F dm,F da,F fd,F fr,F fg,F fbb){hm=h;hn=n;S=size;L=slope;hmax=0;for(int i=0;i<n*n;i++)if(h[i]>hmax)hmax=h[i];
 det=d;detm=dm;deta=da;fogd=fd;fogc[0]=fbb;fogc[1]=fg;fogc[2]=fr;
 mip[0]=tex;mn[0]=tn;nm=1;while(mn[nm-1]>8){int m=mn[nm-1]/2;uint8_t*s=mip[nm-1],*o=malloc(m*m*3);for(int j=0;j<m;j++)for(int i=0;i<m;i++)for(int c=0;c<3;c++)
  o[(j*m+i)*3+c]=(s[(2*j*2*m+2*i)*3+c]+s[(2*j*2*m+2*i+1)*3+c]+s[((2*j+1)*2*m+2*i)*3+c]+s[((2*j+1)*2*m+2*i+1)*3+c]+2)/4;mip[nm]=o;mn[nm]=m;nm++;}}
void cam(F tx,F tz,F dist,F yaw,F pitch,F fovv){V t=v(tx,hgt(tx,tz),tz);Fw=v(sinf(yaw)*cosf(pitch),-sinf(pitch),cosf(yaw)*cosf(pitch));C=add(t,mul(Fw,-dist));
 Rt=nrm(cross(v(0,1,0),Fw));Up=cross(Fw,Rt);foc=H/2/tanf(fovv/2);}
int proj(F x,F y,F z,F*o){V d=add(v(x,y,z),mul(C,-1));F w=dot(d,Fw);if(w<=1e-3)return 0;o[0]=cx+dot(d,Rt)/w*foc;o[1]=cy-dot(d,Up)/w*foc;o[2]=w;return 1;}
static void samp(int l,F u,F w,F*o){int n=mn[l];uint8_t*t=mip[l];u=u*n-.5f;w=w*n-.5f;u=cl(u,0,n-1.01f);w=cl(w,0,n-1.01f);int i=u,j=w;F a=u-i,b=w-j;uint8_t*p=t+(j*n+i)*3,*q=p+n*3;
 for(int c=0;c<3;c++)o[c]=(p[c]*(1-a)+p[c+3]*a)*(1-b)+(q[c]*(1-a)+q[c+3]*a)*b;}
void terrain(){
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V d=add(Fw,add(mul(Rt,(x+.5f-cx)/foc),mul(Up,(cy-y-.5f)/foc)));F hl=sqrtf(d.x*d.x+d.z*d.z);
  uint8_t*o=fb+(y*W+x)*4;F t=0;if(d.y>=-.01f){for(int c=0;c<3;c++)o[c]=fogc[c];zb[y*W+x]=1e9;continue;}
  t=(C.y-hmax)/-d.y;if(t<0)t=0;F k=1/(-d.y+L*hl);
  if(x>0){F pz=zb[y*W+x-1]*.0f;if(pz>t)t=pz;}
  F eps=.0006f;for(int i=0;i<90;i++){F yy=C.y+d.y*t,g=yy-hgt(C.x+d.x*t,C.z+d.z*t);if(g<eps*t)break;t+=g*k*1.15f;}
  zb[y*W+x]=t;F X=C.x+d.x*t,Z=C.z+d.z*t;F px=t/foc*1.25f/(S/mn[0]);F l=px>1?log2f(px):0;if(l>nm-1.01f)l=nm-1.01f;int li=l;F lf=l-li;F a[3],b[3];
  samp(li,X/S+.5f,Z/S+.5f,a);if(lf>.02f){samp(li+1,X/S+.5f,Z/S+.5f,b);for(int c=0;c<3;c++)a[c]+=(b[c]-a[c])*lf;}
  F dk=1;F dp=t/foc/detm;if(dp<2){int i=(int)floorf(X/detm)&511,j=(int)floorf(Z/detm)&511;F fx=X/detm-floorf(X/detm),fz=Z/detm-floorf(Z/detm);int i2=(i+1)&511,j2=(j+1)&511;
   F q=(det[j*512+i]*(1-fx)+det[j*512+i2]*fx)*(1-fz)+(det[j2*512+i]*(1-fx)+det[j2*512+i2]*fx)*fz;dk=1+(q-128)/128*deta*(1-dp/2);}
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
static const F liv[3][3]={{214,150,58},{44,38,176},{206,190,96}}; /*BGR*/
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
 cap(p[0],p[1]-bob-s*.12f,p[0]+lean,p[1]-bob-up*.72f,s*.2f,dk,fade,p[2]);
 F c[3],m=.8f+.35f*a->q;for(int i=0;i<3;i++)c[i]=cl(liv[a->side][i]*m,0,255);
 cap(p[0]+lean*.5f,p[1]-bob-up*.38f,p[0]+lean,p[1]-bob-up*.68f,s*.17f,c,fade,p[2]);
 F he[3]={176,170,160};cap(p[0]+lean*1.2f,p[1]-bob-up*1.02f,p[0]+lean*1.2f,p[1]-bob-up*1.03f,s*.12f,he,fade,p[2]);
 if(a->kind==1&&a->st==0&&s>5){F sw=sinf(T*7+a->ph)*.25f*(sp<4?0:1);F wo[3]={60,70,84};cap(p[0]+s*.2f,p[1]-bob-s*.1f,p[0]+s*(.24f+sw),p[1]-bob-s*1.35f,s*.035f,wo,.9f*fade,p[2]);}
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
static F frontz(F x,F t){ /* contact line */F b=ss(33,37.5,t);F f=-20-ss(29.5,33,t)*30-b*75*(1-.55f*fabsf(x)/330);return f;}
static void shoot(F t0,F t1,F t,F dt,int side,F rate,F zmin,F zmax){if(t<t0||t>t1)return;F w=fmaxf(0,sinf((t-t0)*3.9f));int n=rate*dt*w*w*w*2.6f+rnd();for(int k=0;k<n&&nr<MR;k++){for(int g=0;g<30;g++){A*a=ag+(int)(rnd()*na);
  if(a->st||a->side!=side||a->kind!=0)continue;R*r=ar+nr++;r->x0=a->x;r->z0=a->z;r->x1=a->x+(rnd()-.5f)*50;r->z1=zmin+(zmax-zmin)*rnd();r->t0=t;r->fl=side?1.25f:1.5f;r->ap=side?70:95;r->side=side;r->st=1;break;}}}
static F Tn=0;
void simreset(){na=0;nr=0;Tn=0;rs=4242;
 for(int s=0;s<2;s++){int n=s?6000:4600;for(int i=0;i<n;i++){F w=s?345:320,d=s?150:140;F x=(rnd()*2-1)*w;/*three battles*/F gap=fabsf(fabsf(x)-w/3);if(gap<9){i--;continue;}F dz=rnd()*d;int k=dz<45?0:1;F z=s?105+dz:-105-dz;z+=8*sinf(x/60);addag(x,z,s,k);}
  for(int i=0;i<9;i++)addag(-270+i*67.5f,(s?1:-1)*(125+(i%3)*42),s,2);}
 for(int i=0;i<1100;i++){F u=rnd();addag(560+(rnd()-.5f)*46+60*u,-620-u*420,2,rnd()<.3f?0:1);}for(int i=0;i<4;i++)addag(565+i*12,-630-i*95,2,2);
}
void simto(F t1){F dt=1/120.f;while(Tn<t1-1e-4){Tn+=dt;F t=Tn;
 shoot(13.2,17.6,t,dt,0,520,110,235);shoot(17.8,21.6,t,dt,1,480,-88,-28);shoot(23.2,26,t,dt,0,520,100,240);
 for(int i=0;i<nr;i++){R*r=ar+i;if(r->st==1&&t>r->t0+r->fl){r->st=2;if(r->side==0&&rnd()<.55f){int b=-1;F bd=150;for(int g=0;g<260;g++){int k=rnd()*na;A*a=ag+k;if(a->side!=1||a->st)continue;F d=(a->x-r->x1)*(a->x-r->x1)+(a->z-r->z1)*(a->z-r->z1);if(d<bd){bd=d;b=k;}}if(b>=0&&ag[b].kind!=2){ag[b].st=1;r->st=0;}}}
  if(r->st==2&&r->side==1&&t>21.6f+(r->z1+88)/-60*0+((i*37)%100)/100.f*2.2f)r->st=0; if(r->st==2&&t>32)r->st=0;}
 F nf=ss(38,42.5,t);
 for(int i=0;i<na;i++){A*a=ag+i;if(a->st==1||a->st==4)continue;F tx=a->hx,tz=a->hz,ms=26;F jit=0;
  if(a->side==0){F r=-a->hz-105;F adv=ss(21.4,23,t)*45;tz=a->hz+adv;
   if(t>27.6){F f=frontz(a->hx,t);tz=f-4-r*.72f;ms=60;if(r<14)jit=5;}
   if(t>43.5+a->q*1.6f){ /*pursue*/F f=ss(43.5,51,t);F bz=120+a->q*560;tx=a->hx+(beck(bz)+36+r*.9f-a->hx)*f;tz=-60+(bz+60)*f+(a->hx)*.1f*(1-f);ms=95;}
  }else if(a->side==1){F r=a->hz-105;
   if(a->st==0){if(t>26.6f+a->q*.7f){F f=frontz(a->hx,t);tz=f+4+r*.72f;ms=95;if(r<14)jit=5;}
    F tr=42.6f+(345-a->hx)/690*2.6f+a->q*.9f;if(t>tr){a->st=2;a->tr=60+a->q*460+a->hx*.12f;}}
   if(a->st==2){F bz=a->tr;tx=beck(bz)-14;tz=bz;ms=150;F dB=a->x-beck(a->z);if(dB<34){ms=24;tx=a->x-60;tz=a->z+6;if(rnd()<dt*.10f){a->st=1;continue;}}if(dB<-20){a->st=3;}}
   if(a->st==3){tx=a->x-300;tz=a->z+330;ms=45;}
  }else{ /*Norfolk*/F u=(-620-a->hz)/420;if(t<37.6){tz=a->hz+ss(0,37.6,t)*60;}else{F m=(t-37.6f)*175-u*160;F pz=a->hz+60+m;F lx=a->hx;if(pz>-110+u*300-60){}tz=fminf(pz,-130+(1-a->q)*280);tx=lx;ms=200;
    if(tz>-240){F k=ss(39.3,41.6,t);tx=lx+(330+u*110-ss(41,44,t)*110-lx)*k;}
    if(t>44.5){F f=ss(44.5,52,t);F bz=260+a->q*480;tx=200+(beck(bz)+60+u*90-200)*f;tz=0+(bz)*f+(a->q-.5f)*240*(1-f);ms=95;}}}
  if(jit>0){tx+=sinf(t*5+a->ph)*jit;tz+=cosf(t*6.3f+a->ph*2)*jit;}
  F dx=tx-a->x,dz=tz-a->z,d=sqrtf(dx*dx+dz*dz)+1e-4f;F sp=fminf(ms*(.8f+.4f*a->q),d*4);F k=1-expf(-dt*7);a->vx+=(dx/d*sp-a->vx)*k;a->vz+=(dz/d*sp-a->vz)*k;a->x+=a->vx*dt;a->z+=a->vz*dt;
  if(t>29.5&&t<45&&a->kind!=2&&a->st==0){F r=fabsf(a->hz)-105;F p=0;if(a->side<2&&r<26)p=a->side?.05f:.045f;if(a->side==1&&t>41&&a->x>170)p=.13f;if(p>0&&rnd()<p*dt){a->st=1;a->x+=(rnd()-.5f)*14;a->z+=(rnd()-.5f)*22;}
   }
  if(a->side==1&&a->st==2&&rnd()<dt*.018f)a->st=1;
 }}}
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

/* radial colour wash on land: everything within r of (x,z), soft edge e */
void tint(F x,F z,F r,F e,F al,F r_,F g_,F b_,F sea){F c[3]={b_,g_,r_};
 for(int yy=0;yy<H;yy++)for(int xx=0;xx<W;xx++){F t=zb[yy*W+xx];if(t>1e8)continue;V d=add(Fw,add(mul(Rt,(xx+.5f-cx)/foc),mul(Up,(cy-yy-.5f)/foc)));F X=C.x+d.x*t,Z=C.z+d.z*t;
  if(hgt(X,Z)<sea)continue;{F lo=X/66.9f-1.5f,la=Z/111.2f+53;/* England and Wales only */if(lo<-5.8f||la<49.9f+(lo+5.2f)*.11f||(lo>1.45f&&la<51.1f)||la>54.98f+(lo+3.05f)*.775f)continue;}F q=sqrtf((X-x)*(X-x)+(Z-z)*(Z-z));F k=al*(1-ss(r-e,r,q));if(k<=0)continue;F rim=al*.8f*(1-fminf(1,fabsf(q-r+e*.5f)/(e*.5f)));k=cl(k+rim,0,.85f);
  uint8_t*o=fb+(yy*W+xx)*4;F l=(o[0]+o[1]+o[2])/3.f/90.f;for(int i=0;i<3;i++)o[i]=cl(o[i]+(c[i]*l-o[i])*k,0,255);}}
