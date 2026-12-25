#!/usr/bin/env python3
"""Way 2 for the cold balls (topic 80): the light grain psi is a boson, so a pile of it can swing as ONE wave, and one wave hands over to the other, psi psi -> Phi, with nothing started from zero.
Idea: author's method of topic 74. Nature: a cold cloud of caesium atoms in one state turned into molecules in one state (Zhang, Chen, Yao & Chin 2021; before that, atoms and molecules swinging together: Donley et al. 2002).
Theory: charge that no longer fits into the heat goes into one state (Haber & Weldon 1981); balls of a boson that repels itself (Colpi, Shapiro & Wasserman 1986); burst through a three-leg coupling (Dufaux et al. 2006); ceiling and flip as in cold_ball_and_flip.py (Ashtekar, Pawlowski & Singh 2006).
L = K(Phi) + |psi'|^2/2 - V0 tanh^2(|Phi|/sqrt6) - (kap m sqrt6/2) tanh(|Phi|/sqrt6) Re(e^{-i arg Phi} psi^2) - m_psi^2 |psi|^2/2 - lam |psi|^4/4.   Phi dies into two psi at Gamma = kap^2 m/(16 pi).
Units M_P = 1 inside. Needs gcc. About a minute."""
import sys,os,io,contextlib,ctypes,subprocess,tempfile,numpy as np
from scipy.optimize import brentq
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
CSRC=r'''
/* Two waves that swing as one each: psi (light, charge 1) and Phi (heavy, charge 2, T-model plateau). M_P = 1.
   L = phi'^2/2 + K(phi) th'^2 + |psi'|^2/2 - V,  K = 3/4 sinh^2(2 phi/sqrt6)
   V = 3 m^2 t^2 + C t Re(e^{-i th} psi^2) + mu^2|psi|^2/2 + lam |psi|^4/4,  t = tanh(phi/sqrt6), C = kap m sqrt6/2.
   H^2 = rho/3 (1 - rho/rc).  Phi is kept as w = phi e^{i th} in the plane, so passing through zero is harmless. */
#include <math.h>
#include <string.h>
#define S6 2.449489742783178
static double m,kap,lam,mu,rc,C,R0=0,T2=0;
typedef struct {double rho,kin,rphi,rpsi,H2;} en;
static void rhs(const double*y,double H,double*d,en*e){
  double wx=y[0],wy=y[1],ux=y[2],uy=y[3],px=y[4],py=y[5],qx=y[6],qy=y[7];
  double f=sqrt(wx*wx+wy*wy)+1e-300,cx=wx/f,cy=wy/f,fr=ux*cx+uy*cy,ft=(-ux*cy+uy*cx),om=ft/f;
  double b=2/S6,s,K,dK,A,t,se;
  double bf=b*f; if(bf<1e-3){K=.5*f*f*(1+bf*bf/3);dK=f*(1+2*bf*bf/3);A=-2*bf*bf/3;}
  else{s=sinh(bf);K=.75*s*s;dK=1.5*b*s*cosh(bf);A=2-2*bf/tanh(bf);}
  t=tanh(f/S6);se=1-t*t; if(f>8){double q=1/cosh(f/S6);se=q*q;}
  double X=px*px-py*py,Y=2*px*py,Re=cx*X+cy*Y,Im=cx*Y-cy*X,p2=px*px+py*py;
  double Vf=6*m*m*t*se/S6+C*se/S6*Re,Vt=C*t*Im;
  double ar=(dK-f)*om*om-3*H*fr-Vf,at=-3*H*ft+fr*om*A-f*Vt/(2*K);
  if(f<1e-290){ar=0;at=0;}
  d[0]=ux;d[1]=uy;d[2]=ar*cx-at*cy;d[3]=ar*cy+at*cx;
  double a2_=exp(-2*y[8]),mm=mu*mu+T2*a2_,rb=R0*a2_*a2_;double g=mm+lam*p2,zx=t*cx,zy=t*cy;
  d[4]=qx;d[5]=qy;
  d[6]=-3*H*qx-g*px-2*C*(zx*px+zy*py);
  d[7]=-3*H*qy-g*py-2*C*(zy*px-zx*py);
  d[8]=H;
  double kf=.5*fr*fr+K*om*om,kp=.5*(qx*qx+qy*qy);
  e->kin=kf+kp+2*rb/3;e->rphi=kf+3*m*m*t*t;e->rpsi=kp+.5*mm*p2+.25*lam*p2*p2;e->rho=e->rphi+e->rpsi+C*t*Re+rb;
}
/* stage 0: fall, to H = -m/12 ; stage 1: ceiling and flip ; stage 2: until Phi's plateau rules or gives up.  out: see python */
int run(const double*par,double*y,double*out,double h,double*track,int ntr){
  m=par[0];kap=par[1];lam=par[2];mu=par[3];rc=par[4];C=kap*m*S6/2;R0=par[5];T2=par[6];
  double k1[9],k2[9],k3[9],k4[9],z[9];en e,e0;double H;long it=0;int st=0;int flipped=0;double nb=0;int itr=0;double nxt=0;
  rhs(y,0,k1,&e);H=-sqrt(e.rho/3*(1-e.rho/rc));
  for(it=0;it<2000000000L;it++){
    rhs(y,H,k1,&e0);
    if(e0.rho<.02*rc&&e0.rho>0) H=(flipped?1:-1)*sqrt(e0.rho/3*(1-e0.rho/rc));
    double f=hypot(y[0],y[1]),p=hypot(y[4],y[5]);
    double om=m; double o2=sqrt(3*lam)*p+sqrt(kap*m*2.45*tanh(f/S6))+mu+sqrt(T2)*exp(-y[8]); if(o2>om)om=o2; if(3*fabs(H)>om)om=3*fabs(H);
    double vf=hypot(y[2],y[3]); if(vf>om)om=vf; if(f>0){double tt=fabs(y[3]*y[0]-y[2]*y[1])/(f*f)*(1+(f<200?f:200)); if(tt>om)om=tt;}
    if(fabs(H)<.3*sqrt(rc/3)&&e0.rho>.02*rc){double o3=sqrt(rc)*3;if(o3>om)om=o3;}
    double dt=h/om;
    /* H carried along inside the step */
    double hd0=-e0.kin*(1-2*e0.rho/rc);
    for(int i=0;i<9;i++)z[i]=y[i]+dt/2*k1[i]; double Ha=H+dt/2*hd0; rhs(z,Ha,k2,&e); double hd1=-e.kin*(1-2*e.rho/rc);
    for(int i=0;i<9;i++)z[i]=y[i]+dt/2*k2[i]; double Hb=H+dt/2*hd1; rhs(z,Hb,k3,&e); double hd2=-e.kin*(1-2*e.rho/rc);
    for(int i=0;i<9;i++)z[i]=y[i]+dt*k3[i]; double Hc=H+dt*hd2; rhs(z,Hc,k4,&e); double hd3=-e.kin*(1-2*e.rho/rc);
    for(int i=0;i<9;i++)y[i]+=dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]); double Hn=H+dt/6*(hd0+2*hd1+2*hd2+hd3);
    if(itr<ntr&&st==0&&-y[8]>=nxt){track[4*itr]=-y[8];track[4*itr+1]=e0.rphi/e0.rho;track[4*itr+2]=H;track[4*itr+3]=p;itr++;nxt+=.02;}
    if(st==0&&H<=-m/12){out[0]=e0.rphi/e0.rho;out[1]=y[8];out[2]=f;out[3]=p;st=1;}
    if(!flipped&&Hn>=0){flipped=1;out[4]=hypot(y[0],y[1]);out[5]=hypot(y[4],y[5]);out[6]=y[8];nb=y[8];st=2;out[12]=e0.rphi/e0.rho;}
    H=Hn;
    if(st==2){double N=y[8]-nb; rhs(y,H,k1,&e);
      double t=tanh(hypot(y[0],y[1])/S6),Vp=3*m*m*t*t;
      if(Vp>.98*e.rho&&e.kin<.01*e.rho){out[7]=N;out[8]=hypot(y[0],y[1]);out[9]=hypot(y[4],y[5]);out[10]=1;break;}
      if(e.rho<.3*m*m||N>5000){out[7]=N;out[8]=hypot(y[0],y[1]);out[9]=hypot(y[4],y[5]);out[10]=0;break;}}
  }
  out[11]=(double)it;return itr;
}
/* small ripples of wave number k on top of the two waves, first stage only (Phi small): growth of their energy x a^4, mean over 8 starts */
int ripples(const double*par,double*y,int nk,const double*k,double*G,double h,double x1,double*trk){
  m=par[0];kap=par[1];lam=par[2];mu=par[3];rc=par[4];C=kap*m*S6/2;R0=T2=0;
  static double R[64][8][8],D[4][64][8][8];en e,e0;double E0[64];double k1[9],k2[9],k3[9],k4[9],z[9];double x0=y[8];
  /* order: dPhi(2) dPhi'(2) dpsi(2) dpsi'(2) ; start 'a' : unit of size 1/sqrt(om) in place, sqrt(om) in speed */
  for(int j=0;j<nk;j++){double op=sqrt(k[j]*k[j]+m*m),oq=sqrt(k[j]*k[j]+lam*(y[4]*y[4]+y[5]*y[5])*2);for(int a=0;a<8;a++)for(int i=0;i<8;i++)R[j][a][i]=0;
    for(int a=0;a<8;a++){double o=(a<4)?op:oq;int g=(a%4);R[j][a][(a<4?0:4)+g]=(g<2)?1/sqrt(o):sqrt(o);}
    E0[j]=0;for(int a=0;a<8;a++){double*r=R[j][a];E0[j]+=.5*(r[2]*r[2]+r[3]*r[3]+op*op*(r[0]*r[0]+r[1]*r[1]))/op+.5*(r[6]*r[6]+r[7]*r[7]+oq*oq*(r[4]*r[4]+r[5]*r[5]))/oq;}}
  long it=0;
  while(-(y[8]-x0)<x1){
    double H;rhs(y,0,k1,&e0);H=-sqrt(e0.rho/3);double p=hypot(y[4],y[5]);double om=m;double o2=sqrt(3*lam)*p;if(o2>om)om=o2;double kk=k[nk-1]*exp(-(y[8]-x0));om=sqrt(om*om+kk*kk);double dt=h/om;
    double*ks[4]={k1,k2,k3,k4};
    for(int s=0;s<4;s++){
      double c=(s==0)?0:(s==3?1:.5);
      for(int i=0;i<9;i++)z[i]=y[i]+(s?c*dt*ks[s-1][i]:0);
      rhs(z,H,ks[s],&e);
      double a2=exp(-2*(z[8]-x0)),fx=z[0],fy=z[1],px=z[4],py=z[5],km=kap*m,p2=px*px+py*py,X=px*px-py*py,Y=2*px*py;
      for(int j=0;j<nk;j++){double q2=k[j]*k[j]*a2;for(int a=0;a<8;a++){double r[8];for(int i=0;i<8;i++)r[i]=R[j][a][i]+(s?c*dt*D[s-1][j][a][i]:0);double*d=D[s][j][a];
        d[0]=r[2];d[1]=r[3];d[4]=r[6];d[5]=r[7];
        d[2]=-3*H*r[2]-(q2+m*m)*r[0]-km*(px*r[4]-py*r[5]);
        d[3]=-3*H*r[3]-(q2+m*m)*r[1]-km*(px*r[5]+py*r[4]);
        d[6]=-3*H*r[6]-q2*r[4]-km*(fx*r[4]+fy*r[5]+px*r[0]+py*r[1])-lam*(2*p2*r[4]+X*r[4]+Y*r[5]);
        d[7]=-3*H*r[7]-q2*r[5]-km*(fy*r[4]-fx*r[5]+px*r[1]-py*r[0])-lam*(2*p2*r[5]+Y*r[4]-X*r[5]);
      }}}
    for(int i=0;i<9;i++)y[i]+=dt/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]);
    for(int j=0;j<nk;j++)for(int a=0;a<8;a++)for(int i=0;i<8;i++)R[j][a][i]+=dt/6*(D[0][j][a][i]+2*D[1][j][a][i]+2*D[2][j][a][i]+D[3][j][a][i]);
    it++;
  }
  double a3=exp(3*(y[8]-x0)),a2=exp(-2*(y[8]-x0)),p=hypot(y[4],y[5]);
  for(int j=0;j<nk;j++){double op=sqrt(k[j]*k[j]*a2+m*m),oq=sqrt(k[j]*k[j]*a2+lam*p*p*2);double E=0;
    for(int a=0;a<8;a++){double*r=R[j][a];E+=.5*(r[2]*r[2]+r[3]*r[3]+op*op*(r[0]*r[0]+r[1]*r[1]))/op+.5*(r[6]*r[6]+r[7]*r[7]+oq*oq*(r[4]*r[4]+r[5]*r[5]))/oq;}
    G[j]=E*a3/E0[j];}
  return (int)(it/1000);
}'''
d=tempfile.mkdtemp();open(d+'/a.c','w').write(CSRC);subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',d+'/a.so',d+'/a.c','-lm'],check=True)
lib=ctypes.CDLL(d+'/a.so');dp=ctypes.POINTER(ctypes.c_double);P=lambda a:a.ctypes.data_as(dp);c_=ctypes.c_double
MP=2.435e18;MPl=1.2209e19;md=5.03;GeVs=6.582e-25;hc=1.9733e-16;rc=.41*(8*np.pi)**2;s6=np.sqrt(6)
with contextlib.redirect_stdout(io.StringIO()): import lmu_chain as L; from cold_ball_and_flip import star,free,roll
m=L.Nstar(3e11)[2]                                                                    # mass of Phi in M_P; it hardly depends on the burst
G=lambda T:np.sqrt(np.pi**2*106.75/90)*(T/MP)**2;kap=lambda T:np.sqrt(16*np.pi*G(T)/m);Tof=lambda k:MP*np.sqrt(k*k*m/16/np.pi/np.sqrt(np.pi**2*106.75/90))
def start(k,l,mu0=.4,ph=0.,warm=None,flat=1.):
    """round swing of psi with pace mu0*m, Phi pushed along by it. warm = (sigma, g): entropy per grain and number of light kinds in the bath"""
    w=mu0*m;R0=T2=0.
    if warm:
        sg,g=warm;n=2*np.pi**2/45*g/sg;mt=np.sqrt(l/3)                                 # everything in units of T
        if n<=mt/3: return None                                                        # the heat holds all of the charge: no wave
        mh=brentq(lambda x:x/3+x*(x*x-mt*mt)/l-n,mt,1e3);T=w/mh;p0=T*np.sqrt((mh*mh-mt*mt)/l);R0=np.pi**2/30*g*T**4;T2=(mt*T)**2
    else: p0=w/np.sqrt(l)
    H=np.sqrt((R0+.5*w*w*p0*p0+.5*T2*p0*p0+.25*l*p0**4)/3);F=-(k*m/2)*p0*p0/(m*m-4*w*w);e=np.exp(1j*ph);ps=p0*e;dps=(-1j*w+H)*ps;Ph=F*e*e;dPh=(-2j*w+2*H)*Ph
    if flat<1: ps=p0+0j;dps=-1j*w*flat*p0+H*ps;Ph=F+0j;dPh=-2j*w*F*flat+2*H*F                              # an oval swing instead of a round one
    return np.array([Ph.real,Ph.imag,dPh.real,dPh.imag,ps.real,ps.imag,dps.real,dps.imag,0.]),R0,T2,H
def fall(k,l,h=.04,**kw):
    """share of the energy in Phi at H = -m/12, fields at the flip, e-folds on the plateau after it"""
    a=start(k,l,**kw)
    if a is None: return None
    y,R0,T2,H=a;o=np.zeros(16);lib.run(P(np.array([m,k,l,md/MP,rc,R0,T2])),P(y),P(o),c_(h),P(np.zeros(4)),0)
    return dict(share=o[0],phi=o[4],psi=o[5],N=(roll(min(o[8],60)) if o[10] and o[8]>1 else 0.),H0=H,ares=-o[1],aflip=o[1]-o[6],apl=o[7],pl=o[8])
def ripples(k,l,ks,x1=1.2):
    y=start(k,l)[0];ks=np.ascontiguousarray(np.array(ks)*m);g=np.zeros(len(ks));lib.ripples(P(np.array([m,k,l,0.,rc,0.,0.])),P(y),len(ks),P(ks),P(g),c_(.05),c_(x1),P(np.zeros(4)));return g
def least(l,**kw):
    """weakest coupling, given as a burst in GeV, with more than 81 e-folds after the flip"""
    hi=min(Tof(np.sqrt(2*l))*.7,3e15);ok=lambda T:(lambda r:r is not None and r['N']>81)(fall(kap(T),l,**kw))
    if not ok(hi): return None
    lo=1e8
    for _ in range(12):
        x=np.sqrt(lo*hi)
        if ok(x): hi=x
        else: lo=x
    return hi
if __name__=='__main__':
    print(f'0. from the chain: Phi {m*MP:.2e} GeV, psi {md} GeV, ceiling {rc:.0f} M_P^4')
    print('1. ONE WAVE INTO THE OTHER: the fall, the ceiling, the flip, the plateau, both fields followed')
    a=fall(kap(1e11),1e-2);b=fall(kap(1e11),1e-2,h=.02);c=fall(kap(1e11),1e-2,ph=.7);z=fall(0.,1e-2)
    print(f"   checks: half the step moves Phi at the flip from {a['phi']:.3f} to {b['phi']:.3f}; another starting phase: {c['phi']:.3f}; no coupling: {z['share']:.0e} of the energy in Phi and {z['N']:.0f} e-folds")
    print('   oval swings of psi (sideways speed as a share of the round one), burst 1e11, lam 1e-3: '+' | '.join(f"{q}: share {r['share']:.2f}, e-folds {r['N']:.0e}" for q in (.8,.5,.2) for r in (fall(kap(1e11),1e-3,flat=q),)))
    for l in (1e-4,1e-3,1e-2):
        row=[]
        for T in (1e10,3.5e10,1e11,4e11,2e12): k=kap(T);r=fall(k,l);row.append(f"{T:.1e}: {r['share']:.1e}, {r['N']:.0e}")
        print(f"   lam = {l:.0e}: burst in GeV: share in Phi at H = m/12, e-folds after   "+' | '.join(row)+f' | least burst that works {least(l):.1e}')
    print('2. WHAT THE COUPLING MAY BE')
    print('   the potential has a floor only if kap^2 < 2 lam; Phi between two psi pulls, lam pushes. Burst below:',' | '.join(f'lam {l:.0e}: {Tof(np.sqrt(2*l)):.1e} GeV' for l in (1e-6,1e-4,1e-2)))
    for T in (1e11,1e13): k=kap(T);print(f'   on the plateau psi sinks into a valley that lowers it by kap^2/2lam with the same shape (n_s and r unchanged); own quantum correction ~ 6 kap^2/(3 x 64 pi^2) x 2 of the height = {12*k*k/(192*np.pi**2):.0e} at a burst of {T:.0e} GeV (a fermion psi was cut off at 3.3e12)')
    for T in (3.5e10,1e11,1e13,Tof(np.sqrt(2e-2)),None): N=L.Nstar(T)[0];n,r=L.tilt(N);print(f"      burst {'at once' if T is None else '%.1e GeV'%T}: n_s = {n:.4f} ({(n-.9682)/.0032:+.1f} sigma), r = {r:.4f}")
    print('3. DOES THE WAVE STAY EVEN?  energy of ripples of wave number k (start, in m) after 1.2 e-folds, with the coupling / without it')
    ks=(.001,.003,.01,.03,.1,.3,.8)
    for l,T in ((1e-4,1e11),(1e-3,4e11),(1e-3,2e12)): g=ripples(kap(T),l,ks);g0=ripples(0.,l,ks);print(f'   lam {l:.0e}, burst {T:.0e}: '+' | '.join(f'{q}: {u:.1f} / {v:.1f}' for q,u,v in zip(ks,g,g0))+f'; quantum ripples then hold at most {max(l*q*q/np.pi**2*u for q,u in zip(ks,g)):.0e} of the wave')
    r=fall(kap(1e11),1e-2);lp=3/(L.Nstar(1e11)[3])*np.exp(r['ares']+r['aflip']-r['apl']);print(f"   patch that the flip needs, taken back to the start of this run (psi at 0.4 m): {lp*r['H0']:.3f} of the widening radius there, {lp/MP*hc:.0e} m")
    print('4. DO THE GRAINS GET INTO ONE STATE?')
    lam_=np.sqrt(2*np.pi)*hc*1e2/(md*1e-3)*1.0;n=.4/md;print(f'   loose in a galaxy: {n*lam_**3:.0e} grains per state. No, and never by itself')
    print('   pressed: heat can hold a charge of only m_T T^2/3 (m_T^2 = lam T^2/3); the rest must go into one state. So sigma has to be below 2.28 g/sqrt(lam):',' | '.join(f'g {g}, lam {l:.0e}: {2.28*g/np.sqrt(l):.0f}' for g in (4,10) for l in (1e-4,1e-2)))
    MS=MPl**3/md**2*1.783e-24/1.98847e33;Mof=lambda s:MS*np.exp((s-4.7)/2)
    print('   least burst (GeV) that gives more than 81 e-folds, for a pile with entropy sigma per grain, 10 light kinds in the bath:')
    for l in (1e-6,1e-5,1e-4,1e-3,1e-2):
        q=[(s,least(l,warm=(s,10.))) for s in (1.,5.,10.,20.,30.,50.,82.)];print(f'      lam {l:.0e} (floor asks for a burst below {Tof(np.sqrt(2*l)):.0e}): '+' | '.join(f"sigma {s:.0f}: {'fails' if t is None else '%.0e'%t}" for s,t in q))
    print('   a pile that falls in by gathering alone has sigma = 4.7 + 2 ln(M/%.3f Suns): '%MS+', '.join(f'{M:.0e} Suns: {4.7+2*np.log(M/MS):.0f}' for M in (1,1e3,1e6))+f'; sigma 10, 20, 30 at {Mof(10):.1f}, {Mof(20):.0f}, {Mof(30):.0e} Suns')
    T=.4*m*MP;mu=md;Hc=np.sqrt(np.pi**2/90*10)*(82*md)**2/MP*.25;print(f'   time: once warm grains are relativistic the wave has ~ lam^2 T/H = {1e-8*1e2/(.33*np.sqrt(10)*1e4/MP):.0e} meetings to grow in (T = 100 GeV, lam = 1e-4); ~60 are needed')
    print('5. THE LEAST PILE')
    class q(free): V=staticmethod(lambda p:p*p/2+50*p**4/4);dV=staticmethod(lambda p:p+50*p**3)
    M=max(star(q,p)[0] for p in np.linspace(.10,.18,5))/(8*np.pi);print(f'   check of the program with self-repulsion Lam = 100: {M:.2f} M_Pl^2/m; Colpi, Shapiro & Wasserman 1986: .22 sqrt(Lam) = 2.20')
    for l in (kap(3.5e10)**2/2,1e-4,1e-2): M=.22*np.sqrt(l/4/np.pi)*MPl**3/md**2*1.783e-24;print(f'   lam = {l:.0e}: {M*1e-3:.0e} kg = {M/1.98847e33:.0e} Suns = {M/5.972e27:.0e} Earths')
    print(f'   the 3e10 kg of the handoff is for lam = 0, and that is not allowed: the floor of the potential asks for lam > kap^2/2 = {kap(3.5e10)**2/2:.0e} at the lowest burst')
    Rs=1.45*np.sqrt(1e-2/4/np.pi)*MPl/md**2*hc;print(f'   such a ball (lam = 1e-2) is {Rs:.1f} m in radius; pressed to the point of the handover it is still {Rs*md/(.4*m*MP):.0e} m, against {lp/MP*hc:.0e} m for the patch that the flip needs')
    print('6. PRICE')
    print(f'   old neutron stars rule out light bosons of this weight that touch atoms, unless lam is above ~1e-16 (McDermott, Yu & Zurek 2012; Bell, Melatos & Petraki 2013; Zurek 2014). Here lam > {kap(3.5e10)**2/2:.0e}: passes')
    k=kap(1e11);print(f'   weight of psi: its own correction from Phi is ~kap m/4pi = {k*m*MP/4/np.pi:.0e} GeV against {md:.0f}: something has to cancel to 1 part in {(k*m*MP/4/np.pi/md)**2:.0e}. A fermion psi does not have this')
    print(f'   if gravity breaks the count of a single boson at first order, life ~ M_Pl^2/m^3 = {MPl**2/md**3*GeVs/3.156e7:.0e} years, too short (fermion: 1e41); the count must belong to a force of its own (Mambrini, Profumo & Queiroz 2016)')
    print(f'   gathering: lam alone gives {1e-4/(8*np.pi*md**2)*(hc*1e2)**2/(md*1.783e-24):.0e} cm2/g at lam = 1e-2, nothing; a longer force is needed for the 1e12 years of topic 75, as before')
    print('7. THE FORCE THAT GATHERS: a condition that topic 75 did not look at')
    q=np.sqrt(md*1.783e-24/(4*np.pi))/(hc*1e2);gv=q*4*np.pi/md;l=1e-2;M_=m*MP
    print(f'   a push between grains that gives 1 cm2/g has g^2/M_V^2 = {gv:.0f} /GeV2. If its carrier keeps its weight and holds on to the count, the pile also stores g^2 n^2/2M_V^2, which grows as density squared')
    print(f'   at the handover that is {gv*M_**2/(6*l):.0e} times the rest for a boson psi, {gv*(M_/2)**2*2/(9*np.pi**2):.0e} times for the fermion psi of topic 75: the fall is {np.sqrt(gv*M_**2/(6*l)):.0e} and {np.sqrt(gv*(M_/2)**2*2/(9*np.pi**2)):.0e} times faster and nothing is remade')
    print('   two ways out: the carrier has its weight from a field that gives way (then this energy only goes as n^(4/3), about as much again if that field pushes itself no harder than psi does), or no such force: gravity alone gathers in ~3e68 years (topic 75), and the count is kept by a rule that gravity cannot break (Krauss & Wilczek 1989)')
