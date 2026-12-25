#!/usr/bin/env python3
"""What cold balls of psi do when two or three of them meet (topic 83), beside black holes.  psi: boson of 5.03 GeV with a push lam of its own, as in topics 80 and 82.
Part 1  size of a ball, speed needed to break it, speed of loose clumps.  Part 2  small clumps that are stuck (topic 82): how many stuck balls make one that is past the limit.
Part 3  three equal balls: a pair and a third that comes by, run as points; how near they come tells who touches.  Part 4  what that means in metres and years.  Part 5  a light ball beside a heavy one: does it get eaten slowly?
Sources: balls: Colpi, Shapiro & Wasserman 1986; loss by gravitational waves: Peters 1964; close passes: Quinlan & Shapiro 1989; slingshot: Saslaw, Valtonen & Aarseth 1974; hard pairs: Heggie 1975;
time-transformed leapfrog: Mikkola & Tanikawa 1999, Preto & Tremaine 1999; Roche lobe: Eggleton 1983. Rough by factors of a few. Needs numpy and gcc."""
import numpy as np,ctypes,subprocess,tempfile,sys
from concurrent.futures import ThreadPoolExecutor
CSRC=r"""
#include <math.h>
#include <stdlib.h>
/* three equal points, G=m=1. pair on a circle of radius a=1; the third falls in from 40 a at a tenth of the pair's speed. */
static double rnd(unsigned long*s){*s^=*s<<13;*s^=*s>>7;*s^=*s<<17;return (*s>>11)*(1.0/9007199254740992.0);}
static double pot(double x[3][3]){double U=0;for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){double d=0;for(int k=0;k<3;k++)d+=(x[i][k]-x[j][k])*(x[i][k]-x[j][k]);U+=1/sqrt(d);}return U;}
static double kin(double v[3][3]){double T=0;for(int i=0;i<3;i++)for(int k=0;k<3;k++)T+=.5*v[i][k]*v[i][k];return T;}
static void drift(double x[3][3],double v[3][3],double h,double B,double*t){double dt=h/(kin(v)+B);for(int i=0;i<3;i++)for(int k=0;k<3;k++)x[i][k]+=dt*v[i][k];*t+=dt;}
static void kick(double x[3][3],double v[3][3],double h){double U=pot(x),dt=h/U;for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){double d=0,e[3];for(int k=0;k<3;k++){e[k]=x[j][k]-x[i][k];d+=e[k]*e[k];}d=1/(d*sqrt(d));for(int k=0;k<3;k++){v[i][k]+=dt*d*e[k];v[j][k]-=dt*d*e[k];}}}
/* out: result 1 one thrown out, 0 undecided; nearest pass; energy of the pair left; energy error; time; share of thrown one */
void run(int n,unsigned long seed,double h0,long smax,double rpmax,double*out){unsigned long s=seed;for(int i=0;i<50;i++)rnd(&s);
 double w1=1/(2-pow(2,1./3)),w0=1-2*w1;double W[3]={w1,w0,w1};
 for(int q=0;q<n;q++){double*o=out+6*q;double x[3][3]={{0}},v[3][3]={{0}};
  double c=2*rnd(&s)-1,f=2*M_PI*rnd(&s),p=2*M_PI*rnd(&s),sn=sqrt(1-c*c);
  double e1[3]={cos(f),sin(f),0},n3[3]={-sin(f)*c,cos(f)*c,sn};  /* two unit vectors of the pair's plane, any tilt */
  for(int k=0;k<3;k++){double X=cos(p)*e1[k]+sin(p)*n3[k],V=-sin(p)*e1[k]+cos(p)*n3[k];x[0][k]=.5*X;x[1][k]=-.5*X;v[0][k]=.5*sqrt(2)*V;v[1][k]=-.5*sqrt(2)*V;}
  double vi=.1*sqrt(2),bm2=rpmax*rpmax+2*3*rpmax/(vi*vi),b=sqrt(bm2*rnd(&s)),D=40;
  /* third: total mass 3; put at distance D on its incoming orbit (energy and angular momentum of the orbit) */
  double L=b*vi,v2=vi*vi+6/D,vt=L/D,vr=-sqrt(v2-vt*vt);x[2][0]=D;v[2][0]=vr;v[2][1]=vt;
  for(int k=0;k<3;k++){double xc=(x[0][k]+x[1][k]+x[2][k])/3,vc=(v[0][k]+v[1][k]+v[2][k])/3;for(int i=0;i<3;i++){x[i][k]-=xc;v[i][k]-=vc;}}
  double E0=kin(v)-pot(x),B=-E0,t=0,rm=1e9;int res=0;double Eb=0;
  for(long st=0;st<smax;st++){
   for(int m=0;m<3;m++){drift(x,v,.5*W[m]*h0,B,&t);kick(x,v,W[m]*h0);drift(x,v,.5*W[m]*h0,B,&t);}
   int A=0,Bb=1,C=2;double best=1e99,dd[3];int P[3][3]={{0,1,2},{0,2,1},{1,2,0}};
   for(int m=0;m<3;m++){double d=0;for(int k=0;k<3;k++)d+=pow(x[P[m][0]][k]-x[P[m][1]][k],2);dd[m]=sqrt(d);if(dd[m]<best){best=dd[m];A=P[m][0];Bb=P[m][1];C=P[m][2];}}
   double R3=0,V3=0,RV=0,r2=0,u2=0,ru=0;for(int k=0;k<3;k++){double X=x[C][k]-.5*(x[A][k]+x[Bb][k]),U=v[C][k]-.5*(v[A][k]+v[Bb][k]);R3+=X*X;V3+=U*U;RV+=X*U;double y=x[A][k]-x[Bb][k],z=v[A][k]-v[Bb][k];r2+=y*y;u2+=z*z;ru+=y*z;}
   R3=sqrt(R3);double r=sqrt(r2),e=.5*u2-2/r,L2=r2*u2-ru*ru;
   if(r<rm)rm=r;if(r<.1*R3&&st>0){double ec=sqrt(fmax(0,1+2*e*L2/4)),rp=L2/2/(1+ec);if(rp<rm)rm=rp;}
   if(st%20==0&&R3>50*r&&R3>41&&RV>0&&.5*V3-3/R3>0){res=1;Eb=-e*.5;o[5]=C;break;}
  }
  o[0]=res;o[1]=rm;o[2]=Eb;o[3]=fabs((kin(v)-pot(x)-E0)/E0);o[4]=t;}}
"""
G=6.674e-11;c=2.998e8;Ms=1.989e30;pc=3.0857e16;yr=3.156e7;GeV=1.783e-27;hc=1.9733e-16;mg=5.03;m=mg*GeV;MPl=1.2209e19
Mmax=lambda l:.22*np.sqrt(l/4/np.pi)*MPl**3/mg**2*GeV                    # kg, as in topic 82
Rw=lambda l:np.pi*np.sqrt(l/(8*np.pi))*MPl/mg**2*hc                      # m, light ball: R = pi sqrt(K/2 pi G), p = K rho^2, K = lam/(4 m^4)
def clump(M,rho=.02*Ms/pc**3):
    Mc=.1*M*Ms;r=(3*Mc/4/np.pi/rho)**(1/3);return np.sqrt(G*Mc/r/3)      # speed in one direction
L=(3e-9,1e-6,1e-4,1e-3,1e-2);b=.070
def stall(M,l): return np.sqrt(min(1,1.5*M*Ms*clump(M)**2/(b*Mmax(l)*c*c)))   # mass of the stuck ball over the greatest one (heat ~ mass^2)
if __name__=='__main__':
    print('1. ONE BALL. weak-field radius, radius over GM/c2 at the limit (full gravity gives 6.3), speed to leave the surface at the limit, at a tenth, at a hundredth of it')
    for l in L:
        M,R=Mmax(l),Rw(l);print(f'   lam {l:.0e}: limit {M:.0e} kg, R {R:.2g} m, {R*c*c/G/M:.1f}; '+' | '.join(f'{np.sqrt(2*G*M*x/R)/1e3:.0f} km/s' for x in (1,.1,.01)))
    print('   loose clumps, speed of the grains (one direction): '+' | '.join(f'{M:.0e} Suns {clump(M)/1e3:.2g} km/s' for M in (1e3,1e4,1e5,1e6,1e9)))
    print('2. STUCK BALLS: mass over the limit, and how many of them make one past the limit')
    for l in L: print(f'   lam {l:.0e}: '+' | '.join(f'{M:.0e}: '+(f'{stall(M,l):.2f}, {int(np.floor(1/stall(M,l)))+1}' if stall(M,l)<1 else 'not stuck') for M in (1e3,1e4,3e4,1e5,3e5,1e6)))
    print('3. THREE EQUAL BALLS (run as points; pair on a circle, third passes within one pair width)')
    d=tempfile.mkdtemp();open(d+'/t.c','w').write(CSRC);subprocess.run(['gcc','-O3','-march=native','-shared','-fPIC','-o',d+'/t.so',d+'/t.c','-lm'],check=True)
    lib=ctypes.CDLL(d+'/t.so');lib.run.argtypes=[ctypes.c_int,ctypes.c_ulong,ctypes.c_double,ctypes.c_long,ctypes.c_double,ctypes.c_void_p]
    def go(a):
        o=np.zeros((a[0],6));lib.run(a[0],a[1],a[2],a[3],1.,o.ctypes.data);return o
    N=int(sys.argv[1]) if len(sys.argv)>1 else 2000
    res=[]
    for h in (.02,.01):
        with ThreadPoolExecutor(2) as ex: o=np.vstack(list(ex.map(go,[(N,11+7*k,h,int(4000/h),0) for k in range(2)])))
        ok=o[o[:,0]>0];S=(.3,.1,.03,.01,.003,.001);P=[(ok[:,1]<s).mean() for s in S];dE=ok[:,2]/.5-1;vv=np.sqrt(np.maximum(0,2*(2/3)*(ok[:,2]-.5)));res.append((S,P,np.median(vv)))
        print(f'   step {h}: {len(o)} meetings, one thrown out in {100*len(ok)/len(o):.1f}% (rest not finished); energy error median {np.median(o[:,3]):.0e}, 99% {np.quantile(o[:,3],.99):.0e}')
        print('      share in which two come nearer than s x pair width: '+' | '.join(f's {s}: {p:.3f}' for s,p in zip(S,P)))
        print(f'      thrown one is the newcomer in {100*(ok[:,5]==2).mean():.0f}%; pair left is tighter by {100*np.median(dE):.0f}% (median), {100*dE.mean():.0f}% (mean); speed of the thrown one {np.median(vv)/np.sqrt(2):.2f} of the pair\'s own speed (median)')
    S,P,vm=res[-1];g=P[-1]/S[-1];print(f'   share per s at the smallest s: {g:.0f}; below it the share is taken to fall in step with s (rough)')
    print('4. IN METRES AND YEARS (clump, lam: ball; pair is firm below a_h; third is thrown out of the clump below a_out; pair joins by itself within the gathering time below a_gw; share that joins during the meeting at a_out)')
    for Mc,l in ((1e5,1e-6),(1e5,1e-4),(1e5,1e-3),(1e6,1e-2),(1e6,1e-4)):
        x=stall(Mc,l)*.999;M=x*Mmax(l);R=Rw(l);v=clump(Mc);rg=G*M/c**2
        sig=l*l/(8*np.pi*mg**2)*hc**2/m;rho=.02*Ms/pc**3;r=(3*.1*Mc*Ms/4/np.pi/rho)**(1/3);tk=150/.75/(sig*rho*r)/np.sqrt(4*np.pi*G*rho)
        ah=G*M/(4*v*v);aout=G*M*vm**2/(12*v*v);agw=(tk*256/5*G**3*2*M**3/c**5)**.25
        cap=lambda a:max(2*R,rg*(85*np.pi/(12*np.sqrt(2))*np.sqrt(2)*2*a/rg)**(2/7))
        s=cap(aout)/aout;print(f'   {Mc:.0e} Suns, lam {l:.0e}: ball {M:.0e} kg ({x:.2f} of limit), clump {v/1e3:.2g} km/s, time {tk/yr:.0e} yr; a_h {ah:.0e} m, a_out {aout:.0e} m, a_gw {agw:.0e} m, a pair at a_h joins in {tk/yr*(ah/agw)**4:.0e} yr; near pass that joins {cap(aout):.0e} m (touch {2*R:.1g} m), share at a_out {min(1,g*s):.0e}; share at 100 ball widths {min(1,float(np.interp(np.log(cap(200*R)/(200*R)),np.log(S[::-1]),P[::-1]))):.2f}')
    print('   heat of two equal balls that join, in G m^2/R (ball: E = -G M^2/2R): given off in all 1.00, of it 0.25 as gravitational waves before they touch (orbit at a distance of 2R)')
    print('5. LIGHT BESIDE HEAVY (radius does not depend on mass): the light one is eaten slowly, and not at one go, if light/heavy is below')
    rl=lambda q:.49*q**(2/3)/(.6*q**(2/3)+np.log(1+q**(1/3)))
    q=np.linspace(.05,1.5,20000);w=q/(1+q);J=(1/(w*(1-w)))**2*rl(q);z=np.gradient(np.log(J),np.log(w));print(f'   {q[np.argmin(abs(z))]:.2f} (nothing lost, spin of the balls left out)')
