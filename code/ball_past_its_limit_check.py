#!/usr/bin/env python3
"""Does the cold ball in the middle of a clump grow past its limit (topic 82)?  psi: boson of 5.03 GeV that pushes itself, V = lam |psi|^4/4 with |psi'|^2/2 (as in topic 80).
The same push that holds the ball up makes loose grains knock into one another; topic 81 had left the knocks out.
Part 1  how hard they knock, and how fast a clump then tightens.   Part 2  the middle when it is full, or when it turns opaque.   Part 3  the greatest ball and the heat that it gives off.   Part 4  a run of the whole clump: does the ball go on growing?
Sources: collapse time of clumps whose grains knock: Balberg, Shapiro & Inagaki 2002; Essig, McDermott, Yu & Zhong 2019 (150/C, C = 0.75). Balls: Colpi, Shapiro & Wasserman 1986. Heat flow set by the whole clump: Henon 1975. Same road for early small clumps: arXiv:2410.18948.
Rough by factors of a few. Not run here: heat flow through an opaque middle (part 4 is for the long free path); real balls are far smaller beside their clump than the three sizes tried.
"past the limit at once" in part 2 means that there is no resting ball: the push alone cannot hold that mass once it has cooled. Needs numpy; part 4 needs gcc. About a minute and a half."""
import numpy as np,ctypes,subprocess,tempfile,shutil
from concurrent.futures import ThreadPoolExecutor
CSRC=r"""
/* Clump of grains as shells of fixed mass. G = 1, Plummer clump with central density 1 and radius 1 at the start.
   pressure p = rho th + K rho^2 : th = speed^2 of the grains, K = push between grains (cold ball of radius Rb = pi sqrt(K/2pi), any mass)
   heat flows by knocks, long free path (Lynden-Bell & Eggleton 1980; Balberg, Shapiro & Inagaki 2002): flux = -(3/2) rho H^2/t_r d th/dr, t_r = 1/(rho sqrt(th)) in the unit of time used,
   H^2 = th/(4 pi rho), cut to r^2 where the ball rules. Each step: heat flow (implicit), then back into balance at fixed heat content. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define NM 1200
static int N;static double K,r[NM],dm[NM],M[NM],A[NM],rho[NM],th[NM];
static double vol(int i){return 4*M_PI/3*(r[i]-r[i-1])*(r[i]*r[i]+r[i]*r[i-1]+r[i-1]*r[i-1]);}
static int balance(void){ /* Newton on r_i */
  static double a[NM],b[NM],c[NM],f[NM],x[NM],p[NM],dp[NM];
  for(int it=0;it<60;it++){
    for(int i=1;i<=N;i++){rho[i]=dm[i]/vol(i);if(!(rho[i]>0))return 0;double q=A[i]*pow(rho[i],5./3);p[i]=q+K*rho[i]*rho[i];dp[i]=(5./3*q+2*K*rho[i]*rho[i])/vol(i)*4*M_PI;}
    for(int i=1;i<=N;i++){
      double mm=i<N?.5*(dm[i]+dm[i+1]):.5*dm[N],s=4*M_PI*pow(r[i],4)/mm,P=i<N?p[i+1]:0;
      double F=M[i]+s*(P-p[i]);                       /* zero in balance */
      double dPi=-dp[i]*r[i]*r[i],dPim=dp[i]*r[i-1]*r[i-1],dPp=i<N?dp[i+1]*r[i]*r[i]:0,dPpp=i<N?-dp[i+1]*r[i+1]*r[i+1]:0;
      a[i]=(-s*dPim)*r[i-1];b[i]=(4*s/r[i]*(P-p[i])+s*(dPp-dPi))*r[i];c[i]=i<N?(s*dPpp)*r[i+1]:0;f[i]=-F;
      double n=M[i];a[i]/=n;b[i]/=n;c[i]/=n;f[i]/=n;}
    for(int i=2;i<=N;i++){double w=a[i]/b[i-1];b[i]-=w*c[i-1];f[i]-=w*f[i-1];}
    x[N]=f[N]/b[N];for(int i=N-1;i>=1;i--)x[i]=(f[i]-c[i]*x[i+1])/b[i];
    double mx=0;for(int i=1;i<=N;i++)if(fabs(x[i])>mx)mx=fabs(x[i]);
    double lim=1;for(int i=1;i<=N;i++){double g=(r[i]-r[i-1]),d=r[i]*x[i]-r[i-1]*(i>1?x[i-1]:0);if(d<0&&-d>.5*g){double l=.5*g/-d;if(l<lim)lim=l;}}
    if(mx*lim>.2)lim=.2/mx;
    for(int i=1;i<=N;i++)r[i]*=1+lim*x[i];
    if(mx<1e-9){for(int i=1;i<=N;i++){rho[i]=dm[i]/vol(i);th[i]=A[i]*pow(rho[i],2./3);}return 1;}
  }return 0;}
static void heat(double dt,double*tn){
  static double g[NM],a[NM],b[NM],c[NM],f[NM];
  for(int i=1;i<N;i++){double R=.5*(rho[i]+rho[i+1]),R2=2*rho[i]*rho[i+1]/(rho[i]+rho[i+1]);R=sqrt(R*R2);double T=.5*(th[i]+th[i+1]),x=M[i]/(6*r[i]*T);
    double H2=1/(4*M_PI*R/T+x*x/(1+x*x)/(r[i]*r[i]));
    g[i]=4*M_PI*r[i]*r[i]*R*H2*R*sqrt(T)/(.5*(r[i+1]-r[i-1]));}
  g[0]=g[N]=0;
  for(int i=1;i<=N;i++){a[i]=-dt*g[i-1]/dm[i];c[i]=-dt*g[i]/dm[i];b[i]=1-a[i]-c[i];f[i]=th[i];}
  for(int i=2;i<=N;i++){double w=a[i]/b[i-1];b[i]-=w*c[i-1];f[i]-=w*f[i-1];}
  tn[N]=f[N]/b[N];for(int i=N-1;i>=1;i--)tn[i]=(f[i]-c[i]*tn[i+1])/b[i];}
/* out row: t, rho_c, th_c, K rho_c/th_c, mass in ball, r_half, E total, E of ball, steps, mean rho in half mass, th at half mass */
int run(int n,double Kin,double mmin,double tol,double fmax,long smax,double*out,int nout){
  N=n;K=Kin;double MT=4*M_PI/3,top=.99;r[0]=0;M[0]=0;
  for(int i=1;i<=N;i++){double q=mmin*pow(top/mmin,(i-1.)/(N-1));M[i]=MT*q;double u=pow(q,2./3);r[i]=sqrt(u/(1-u));dm[i]=M[i]-M[i-1];}
  for(int i=1;i<=N;i++){double rm=.5*(r[i]+r[i-1]);rho[i]=dm[i]/vol(i);th[i]=MT/6/sqrt(1+rm*rm);A[i]=th[i]/pow(rho[i],2./3);}
  if(!balance())return -1;
  double t=0,dt=1e-3,Rb=M_PI*sqrt(K/(2*M_PI)),tn[NM],s_r[NM],s_A[NM],lastM=0,lastr=rho[1];int k=0;long st;
  for(st=0;st<smax;st++){
    memcpy(s_r,r,sizeof r);memcpy(s_A,A,sizeof A);static double r0[NM],t0[NM];memcpy(r0,rho,sizeof rho);memcpy(t0,th,sizeof th);
    heat(dt,tn);double ch=0;for(int i=1;i<=N;i++){double d=fabs(log(tn[i]/th[i]));if(d>ch)ch=d;A[i]=tn[i]/pow(rho[i],2./3);}
    int ok=ch<4*tol&&balance();
    if(ok)for(int i=1;i<=N;i++){double d=fabs(log(rho[i]/r0[i]))/3;if(d>ch)ch=d;}
    if(!ok||ch>4*tol){memcpy(r,s_r,sizeof r);memcpy(A,s_A,sizeof A);memcpy(rho,r0,sizeof rho);memcpy(th,t0,sizeof th);dt*=.4;if(dt<1e-16)break;continue;}
    t+=dt;double q=tol/(ch+1e-12);dt*=q>1.3?1.3:(q<.5?.5:q);
    double Mb=0;if(K*rho[1]>th[1])for(int i=1;i<=N;i++)if(r[i]<=1.03*Rb)Mb=M[i];
    if(k<nout&&((Mb==0&&rho[1]>lastr*1.15)||(Mb>lastM*1.03)||k==0)){lastr=rho[1];if(Mb>0)lastM=Mb;
      double E=0,Eb=0,rh=0,Th=0,Rh=0;for(int i=1;i<=N;i++){double e=dm[i]*(1.5*th[i]+K*rho[i]),w=.5*(M[i]+M[i-1])*dm[i]/(.5*(r[i]+r[i-1]));/*shell potential*/
        double r3=.6*(pow(r[i],5)-pow(r[i-1],5))/(pow(r[i],3)-pow(r[i-1],3));/* <r^2> */
        double R2=.5*(r[i]*r[i]-r[i-1]*r[i-1]),r13=(pow(r[i],3)-pow(r[i-1],3))/3,r15=(pow(r[i],5)-pow(r[i-1],5))/5;(void)r3;
        w=4*M_PI*rho[i]*((M[i-1]-4*M_PI/3*rho[i]*pow(r[i-1],3))*R2+4*M_PI/3*rho[i]*r15);(void)r13;
        E+=e-w;if(M[i]<=Mb)Eb+=e-w;if(rh==0&&M[i]>=.5*M[N]){rh=r[i];Th=th[i];Rh=M[i]/(4*M_PI/3*rh*rh*rh);}}
      double*o=out+11*k;o[0]=t;o[1]=rho[1];o[2]=th[1];o[3]=K*rho[1]/th[1];o[4]=Mb/M[N];o[5]=rh;o[6]=E;o[7]=Eb;o[8]=st;o[9]=Rh;o[10]=Th;k++;}
    if(Mb>fmax*M[N])break;}
  return k;}
"""
G=6.674e-11;c=2.998e8;hb=1.0546e-34;Ms=1.989e30;pc=3.0857e16;yr=3.156e7;GeV=1.783e-27;hc=1.9733e-16
mg=5.03;m=mg*GeV;MPl=1.2209e19;a=2.21
sig=lambda l:l*l/(8*np.pi*mg**2)*hc**2/m                      # m2/kg; scattering length lam/(8 pi m), sigma = 8 pi a^2
Mmax=lambda l:.22*np.sqrt(l/4/np.pi)*MPl**3/mg**2*GeV         # kg
def clump(M,rho=.02*Ms/pc**3):                                # same clumps as topic 81: a tenth of the mass at the density .02 Suns/pc3
    Mc=.1*M*Ms;r=(3*Mc/4/np.pi/rho)**(1/3);return rho,Mc,r,np.sqrt(G*Mc/r/3)
def tgrav(M):
    rho,Mc,r,v=clump(M);N=M*Ms/m;return 16*.14*N/np.log(.4*N)*np.sqrt(3*np.pi/32/G/rho)/yr
def tknock(M,l):
    rho,Mc,r,v=clump(M);return 150/.75/(sig(l)*rho*r)/np.sqrt(4*np.pi*G*rho)/yr
D0=lambda rho,v:rho/m*(np.sqrt(2*np.pi)*hb/m/v)**3
def middle(M,l):
    rho,Mc,r,v=clump(M);D=D0(rho,v);xq=D**(1/(a-1.5*(a-2)));xk=(rho*r*sig(l))**(1/(a-1))
    x=max(xq,xk);Dx=D*x**(-(a-1.5*(a-2)));return 'full' if xq>=xk else 'opaque',Mc*x**(3-a),v*x**(-(a-2)/2),2.5-np.log(Dx)
def tov():
    """ball of one wave with self-push, limit of strong push: rho = y+3y^2/4, p = y^2/4, n = y sqrt(1+y) (units m^4/lam, m^3/lam)"""
    best=(0,)
    for y0 in np.geomspace(.05,6,60):
        r=1e-4;y=y0;M=0.;N=0.;dr=2e-3
        def f(r,s):
            y,M,N=s;y=max(y,0);p=y*y/4;e=y+.75*y*y;q=1-2*M/r
            dp=-(e+p)*(M+4*np.pi*r**3*p)/(r*r*q) if r>0 else 0
            return np.array([dp/(y/2) if y>0 else 0,4*np.pi*r*r*e,4*np.pi*r*r*y*np.sqrt(1+y)/np.sqrt(q)])
        s=np.array([y0,0.,0.])
        while s[0]>1e-6*y0 and r<20:
            k1=f(r,s);k2=f(r+dr/2,s+dr/2*k1);k3=f(r+dr/2,s+dr/2*k2);k4=f(r+dr,s+dr*k3);n=s+dr/6*(k1+2*k2+2*k3+k4)
            if n[0]<=0: break
            s=n;r+=dr
        if s[1]>best[0]: best=(s[1],s[2],r,y0)
    return best
def clump_runs(jobs):
    """each job: radius of the ball, shells, smallest mass, step.  Row: t, rho_c, th_c, K rho_c/th_c, ball/clump, r_half, E, E of ball, steps, .., .."""
    d=tempfile.mkdtemp();open(d+'/s.c','w').write(CSRC);subprocess.run(['gcc','-O3','-march=native','-shared','-fPIC','-o',d+'/s.so',d+'/s.c','-lm'],check=True)
    def go(j):
        f=tempfile.mktemp(suffix='.so',dir=d);shutil.copy(d+'/s.so',f);L=ctypes.CDLL(f);L.run.argtypes=[ctypes.c_int]+[ctypes.c_double]*4+[ctypes.c_long,ctypes.c_void_p,ctypes.c_int]
        o=np.zeros((3000,11));k=L.run(j[1],2*j[0]**2/np.pi,j[2],j[3],.5,250000,o.ctypes.data,3000);return o[:max(k,0)]
    with ThreadPoolExecutor(2) as ex: return list(ex.map(go,jobs))
if __name__=='__main__':
    L=(3e-9,1e-6,1e-4,1e-3,1e-2);C=(1e6,1e9,1e12)
    print('1. KNOCKS');print('   sigma/m in cm2/g: '+' | '.join(f'lam {l:.0e}: {sig(l)*10:.0e}' for l in L)+'   (clusters of galaxies allow ~0.2 to 1)')
    print('   tightening by gravity alone, years: '+' | '.join(f'{M:.0e} Suns: {tgrav(M):.0e}' for M in C))
    for l in L: print(f'   with knocks, lam {l:.0e}: '+' | '.join(f'{M:.0e}: {tknock(M,l):.0e}' for M in C))
    lc=[np.sqrt(tknock(M,1.)/tgrav(M)) for M in C];print('   knocks beat gravity for lam above '+' | '.join(f'{x:.0e}' for x in lc))
    print('2. THE MIDDLE: what comes first, its mass, speed of the grains, entropy per grain; greatest ball beside it')
    for l in L: print(f'   lam {l:.0e}, greatest ball {Mmax(l):.0e} kg: '+' | '.join('%.0e: %s %.0e kg, %.0f km/s, s %.1f, %s'%((M,)+(lambda q:(q[0],q[1],q[2]/1e3,q[3],'past the limit at once' if q[1]>Mmax(l) else 'has to grow %.0f times'%(Mmax(l)/q[1])))(middle(M,l))) for M in C))
    Mx,Nx,Rx,y0=tov();b=b_=Nx/Mx-1
    k=Mx*np.sqrt(4*np.pi);print(f'3. HEAT.  check: greatest mass {k:.3f} sqrt(Lam) M_Pl^2/m (Colpi et al.: 0.22), radius {Rx/Mx:.1f} GM/c2;  binding there: {b:.3f} of its mass')
    for l in L:
        Q=b*Mmax(l)*c*c;Mt=[M for M in np.geomspace(1,1e12,2401) if 1.5*M*Ms*clump(M)[3]**2>Q][0]
        print(f'   lam {l:.0e}: gives off {Q:.0e} J on the way to the limit; share of what the clump can take up: '+' | '.join(f'{M:.0e}: {Q/(1.5*M*Ms*clump(M)[3]**2):.0e}' for M in C)+f';  smallest clump that can take all of it: {Mt:.0e} Suns')
    tm=6.582e-25/mg/yr;print('   psi has to outlive the gathering. If gravity breaks its count: '+' | '.join(f'order {n}: {tm*(MPl/mg)**(2*n):.0e} years' for n in (1,2,3)))
    print('   smallest lam for which order 2 is long enough: '+' | '.join(f'{M:.0e}: {np.sqrt(tknock(M,1.)/(tm*(MPl/mg)**4)):.0e}' for M in C))
    print('4. THE WHOLE CLUMP RUN (heat flow by knocks; cold ball of fixed radius in the middle; the clump\'s own store of energy = 1)')
    J=[(.02,300,1e-8,.02),(.007,340,1e-9,.02),(.0025,380,1e-10,.02),(.007,340,1e-9,.01),(.007,600,1e-9,.02)];curve=[]
    for j,o in zip(J,clump_runs(J)):
        E0=abs(o[0,6]);b=o[o[:,4]>0];tf=b[0,0];q=-b[:,7]/E0;w=(b[:,0]-tf)/tf;curve.append((q,w))
        print(f'   ball {j[0]} of the core radius, {j[1]} shells, step {j[3]}: energy kept to {100*abs(o[:,6]/o[0,6]-1).max():.0f}%; ball grows {b[-1,4]/b[0,4]:.1f} times and was still growing, ever slower, when the run ended at {q[-1]:.2f} given off; extra time, in gathering times, until it has given off .1 | .2 | .4 | .7: '+' | '.join(f'{np.interp(x,q,w):.2g}' for x in (.1,.2,.4,.7)))
    q,w=curve[2]
    print('   so, for real clumps: years until the ball is past its limit (gathering and growth; "no" = gives off more than the clump can take up, all heat kept inside)')
    for l in L:
        row=[]
        for M in (1e5,)+C:
            sh=b_*Mmax(l)*c*c/(.9*M*Ms*clump(M)[3]**2);row.append(f'{M:.0e}: '+('no' if sh>.9 else f'{min(tgrav(M),tknock(M,l))*(1+(0 if middle(M,l)[1]>Mmax(l) else np.interp(sh,q,w))):.0e}'))
        print(f'   lam {l:.0e}: '+' | '.join(row))
