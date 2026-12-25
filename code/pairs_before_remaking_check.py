#!/usr/bin/env python3
"""Way 1 for the cold balls (topic 80): the light grains psi pair up BEFORE the pile is pressed to the point where the heavy quantum Phi comes back. Does Phi then start as one wave?
Idea: author's method of topic 74 (take a thing from nature, change the scale). Nature: cold atoms that pair and are swept into molecules (Greiner, Regal & Jin 2003; Zwierlein et al. 2005: pairs that were in one state went over completely, warm ones to 75%).
Theory: Bardeen, Cooper & Schrieffer 1957; pairs and molecules as one system: Timmermans et al. 1999, Barankov & Levitov 2004; the sweep with many particles: Altland, Gurarie, Kriecherbaum & Polkovnikov 2009; in a shrinking universe: Alexander & Biswas 2009.
Units m (mass of Phi) = 1 in parts 1 and 2.  gamma = Gamma/H at the remaking; k_F = m/2 there; space shrinks like light.
Part 1  how strong the pairing must be: every pair followed by itself, Phi as one wave.  Part 2  the crowd: Phi made in disorder eats the same sea.  Part 3  strength, cold, evenness, in numbers of the chain.
Needs gcc. About two minutes."""
import sys,os,io,contextlib,ctypes,subprocess,tempfile,numpy as np
from scipy.optimize import brentq
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
CSRC=r'''
#include <math.h>
#include <stdlib.h>
/* pairs (k,-k): i p' = 2 eps p + D (1-2n), n' = -2 Im(D* p), eps = k - 1/2 ; wave of Phi: i b' = y P ; D = y b - g P ; P = sum w p.  RK4 with the free turning taken out exactly */
int bloch(double y,double g0,double H1,double x0,double x1,int nk,const double*k,const double*w,double*pr,double*pi,double*n,double br,double bi,double h,int nout,double*out){
 double *K=malloc(8*nk*12),*qr=malloc(8*nk),*qi=malloc(8*nk);double x=x0,b[2]={br,bi},t=0,dxo=(x1-x0)/nout,xn=x0;int io=0;
 while(io<nout){
  double H=H1*exp(2*x),dt=h/(2*fabs(.5*exp(x)-.5)+.15);if(dt>.004/H)dt=.004/H;double db[4][2];
  for(int s=0;s<4;s++){
   double c=(s==0)?0:(s==3?1:.5),xs=-.5*log(exp(-2*x)-2*H1*c*dt),ex=exp(xs),ts=t+c*dt,A=(exp(-x0)-exp(-xs))/H1,Pr=0,Pi=0;
   double bb[2]={b[0]+(s?c*dt*db[s-1][0]:0),b[1]+(s?c*dt*db[s-1][1]:0)};
   #pragma omp simd reduction(+:Pr,Pi)
   for(int j=0;j<nk;j++){double a=2*k[j]*A-ts,cc=cos(a),ss=sin(a),r=pr[j]+(s?c*dt*K[(s-1)*3*nk+j]:0),i=pi[j]+(s?c*dt*K[(s-1)*3*nk+nk+j]:0);qr[j]=cc;qi[j]=ss;Pr+=w[j]*(r*cc+i*ss);Pi+=w[j]*(i*cc-r*ss);}
   double e=exp(1.5*xs),Dr=y*bb[0]*e-g0*ex*Pr,Di=y*bb[1]*e-g0*ex*Pi;db[s][0]=y*Pi*e;db[s][1]=-y*Pr*e;
   #pragma omp simd
   for(int j=0;j<nk;j++){double r=pr[j]+(s?c*dt*K[(s-1)*3*nk+j]:0),i=pi[j]+(s?c*dt*K[(s-1)*3*nk+nk+j]:0),nn=n[j]+(s?c*dt*K[(s-1)*3*nk+2*nk+j]:0),er=Dr*qr[j]-Di*qi[j],ei=Dr*qi[j]+Di*qr[j],u=1-2*nn;
    K[s*3*nk+j]=ei*u;K[s*3*nk+nk+j]=-er*u;K[s*3*nk+2*nk+j]=-2*(er*i-ei*r);}}
  #pragma omp simd
  for(int j=0;j<nk;j++){pr[j]+=dt/6*(K[j]+2*K[3*nk+j]+2*K[6*nk+j]+K[9*nk+j]);pi[j]+=dt/6*(K[nk+j]+2*K[4*nk+j]+2*K[7*nk+j]+K[10*nk+j]);n[j]+=dt/6*(K[2*nk+j]+2*K[5*nk+j]+2*K[8*nk+j]+K[11*nk+j]);}
  for(int q=0;q<2;q++)b[q]+=dt/6*(db[0][q]+2*db[1][q]+2*db[2][q]+db[3][q]);
  t+=dt;x=-.5*log(exp(-2*x)-2*H1*dt);
  if(x>=xn){double N=0;for(int j=0;j<nk;j++)N+=w[j]*n[j];out[4*io]=x;out[4*io+1]=b[0]*b[0]+b[1]*b[1];out[4*io+2]=atan2(b[1],b[0]);out[4*io+3]=N;io++;xn+=dxo;}}
 free(K);free(qr);free(qi);return 0;}'''
d=tempfile.mkdtemp();open(d+'/a.c','w').write(CSRC);subprocess.run(['gcc','-O3','-march=native','-ffast-math','-fopenmp-simd','-shared','-fPIC','-o',d+'/a.so',d+'/a.c','-lm'],check=True)
lib=ctypes.CDLL(d+'/a.so');dp=ctypes.POINTER(ctypes.c_double);P_=lambda a:a.ctypes.data_as(dp);c_=ctypes.c_double;npairs=.125/(6*np.pi**2)
def pairs(gam,dl,R,x0=-.1,x1=1.2,phase=0.,seed=0.,h=.12,nout=60,over=1.6):
    """dl = gap over k_F; R = m/H at the remaking. Gives the share of all pairs that sits in the one wave of Phi, its phase, the books, and the pure number lam of the attraction"""
    y=np.sqrt(8*np.pi*gam/R);nk=int(.75*2*(np.exp(-x0)-np.exp(-x1))*R/(2*np.pi)*over)+200;k=(np.arange(nk)+.5)*.75/nk;w=k*k*(.75/nk)/(2*np.pi**2);e=np.exp(x0);g0=lam=0.
    if dl:
        D0=dl*.5*e;E=lambda mu:np.sqrt((k*e-mu)**2+D0**2);nn=lambda mu:.5*(1-(k*e-mu)/E(mu));mu=brentq(lambda mu:(w*nn(mu)).sum()-npairs,.3*e,.7*e);n=nn(mu);p=-D0/(2*E(mu));g0=-D0/((w*p).sum()*e);lam=g0*.25/(2*np.pi**2)
    else: n=(k<.5)*1.;p=np.zeros(nk)
    a=[np.ascontiguousarray(v) for v in (p*np.cos(phase),p*np.sin(phase),n)];o=np.zeros((nout,4));lib.bloch(c_(y),c_(g0),c_(1/R),c_(x0),c_(x1),nk,P_(k),P_(w),*[P_(v) for v in a],c_(seed*np.sqrt(npairs)),c_(0),c_(h),nout,P_(o))
    return o[-1,1]/npairs,o[-1,2],(o[-1,1]+o[-1,3])/(o[0,1]+o[0,3]),lam
def shells(gam,s,x1=1.6,dx=1e-3):
    """the wave alone, in short form: each shell of the sea crosses the place where it weighs as Phi and goes over with chance 1-exp(-2 pi (y phi)^2/(m H)) (Landau 1932; Zener 1932)"""
    F=s;x=0.
    f=lambda x,F:(.5*np.exp(-x))**3/(2*np.pi**2)/npairs*(-np.expm1(-16*np.pi**2*gam*F*npairs*np.exp(x)))
    while x<x1: a=f(x,F);F+=dx*f(x+dx/2,F+dx/2*a);x+=dx
    return F
def crowd(gam,s,x1=1.6,nk=300,nq=240,M=24,dx=2e-3):
    """wave as in shells() plus Phi of every motion, psi psi <-> Phi(q) with the blocking and crowding factors of quantum statistics"""
    dk=.5/nk;kc=(np.arange(nk)+.5)*dk;W=kc**2*dk/np.pi**2;f=np.ones(nk);np0=W.sum()/2;qc=(np.arange(nq)+.5)/nq;V=qc**2/nq/(2*np.pi**2);F=np.zeros(nq);N=s*np0;x=0.;last=nk;u=(np.arange(M)+.5)/M
    while x<x1:
        e=np.exp(x+dx/2);q=qc*e;E=np.sqrt(1+q*q);k1=((E-q)/2)[:,None]+q[:,None]*u;fe=np.concatenate([[f[0]],f,[0,0]]);v=[]
        for k in (k1,E[:,None]-k1): j=k/e/dk-.5;i=np.floor(j).astype(int);t=j-i;v.append((np.clip(i,0,nk+1),np.clip(i+1,0,nk+1),t,(1-t)*fe[np.clip(i+1,0,nk+1)]+t*fe[np.clip(i+2,0,nk+1)]))
        A,B=v[0][3],v[1][3];R=gam*np.exp(-2*(x+dx/2))*dx/E[:,None]*(A*B*(1+F[:,None])-F[:,None]*(1-A)*(1-B))/M;Rp=V[:,None]*R;dN=np.zeros(nk+2)
        for i0,i1,t,_ in v: np.add.at(dN,i0,-(1-t)*Rp);np.add.at(dN,i1,-t*Rp)
        f=np.clip(f+dN[:nk]/W,0,1);F=np.maximum(F+R.sum(1),0);x+=dx
        while last>0 and kc[last-1]*np.exp(x)>=.5: last-=1;P=-np.expm1(-16*np.pi**2*gam*N*np.exp(x));z=P*(2*f[last]-1);f[last]-=z;N=max(N+z*W[last]/2,0)
    return N/np0,(V*F).sum()/np0,((W*f).sum()/2+N+(V*F).sum())/np0
if __name__=='__main__':
    with contextlib.redirect_stdout(io.StringIO()): import lmu_chain as L
    MP,MPl=2.435e18,1.2209e19;GeVs=6.582e-25;hc=1.9733e-16;md=5.03
    _,V0,m_,H_,_,_=L.Nstar(3e12);m=m_*MP;Hpl=H_*MP;H1=(m/2)**2/np.sqrt(12)/np.pi/MP;R0=m/H1;G=lambda T:np.sqrt(np.pi**2*106.75/90)*T*T/MP
    xe=.5*np.log(m/12/H1);Fn=1e-4/(4/3*np.exp(-xe));print(f'0. from the chain: Phi {m:.2e} GeV; at the remaking m/H = {R0:.1e}. The flip needs 1e-4 of the energy in the wave at H = m/12 (topic 75), {xe:.1f} e-folds later: {Fn:.3f} of all pairs')
    print('1. EVERY PAIR FOLLOWED: share of pairs that ends in one wave of Phi')
    a=pairs(6.8,.01,2000);b=pairs(6.8,.01,2000,phase=.7);c=pairs(6.8,.01,2000,h=.06);print(f'   checks: books kept to {abs(a[2]-1):.0e}; half the step changes it by {abs(c[0]/a[0]-1):.0e}; turn the phase of the pairs by 0.7 and Phi turns by {b[1]-a[1]:.4f}: the phase goes over')
    for Tb,room in ((1.8e12,'most of the sea turns over once'),(3.3e12,'the most that the plateau bears')):
        gam=G(Tb)/H1;print(f'   burst of {Tb:.1e} GeV (gamma = {gam:.1f}; {room})')
        for R in (2000,6000):
            row=[]
            for dl in (.05,.02,.01,.005,.002,.001):
                F,_,_,lam=pairs(gam,dl,R);s=10**brentq(lambda z:shells(gam,10**z)-min(F,.9),-6,.0) if F<.9 else .3;row.append(f'{dl}: {F:.3f} -> {min(F,crowd(gam,s)[0]):.3f}')
            print(f'      m/H = {R}: gap/k_F: wave alone -> with the crowd   '+' | '.join(row))
    print('   the real m/H is larger; the shares rise a little with it (run once at 20000, wave alone: .01 at the first burst 0.08, .002 at the second 0.29), so these err on the safe side')
    print('2. FROM NOTHING THE CROWD WINS (corrects "42 steps, burst of 1.2e13 GeV" of topic 75)')
    for Tb in (1.8e12,3.3e12,8.5e12,1.2e13): gam=G(Tb)/H1;w,cr,bk=crowd(gam,1e-18);print(f'   burst {Tb:.1e} GeV, gamma {gam:.1f}: one wave from one quantum grows {w/1e-18:.0f} times; without the crowd it would be {shells(gam,1e-18)/1e-18:.0e}, and ~{1e18*Fn:.0e} are needed; {cr:.2f} of the pairs go into the crowd (books {bk:.3f})')
    print('3. WHAT THAT ASKS FOR')
    for dl in (.01,.002):
        lam=pairs(2.,dl,2000)[3];g2=8*np.pi**2*lam;b0=10/(16*np.pi**2)*np.log(m/2/md);lo=1/(1/g2+b0)
        print(f'   gap {dl} k_F: attraction lam = {lam:.2f}. From a light scalar (lam = g^2/8pi^2; Pisarski & Rischke 1999 for this kind of pairing): g = {np.sqrt(g2):.1f} at {m/2:.0e} GeV. Such a pull grows with energy, so at {md:.0f} GeV it is g = {np.sqrt(lo):.2f}, and 1/g^2 has to be set to {1/g2/(1/lo)*100:.0f}%')
        print(f'      cold enough: T below .57 of the gap (BCS 1957), entropy per grain below {np.pi**2*.567*dl:.3f}; a star of psi has to cool to {.567*dl*md*1e3:.0f} MeV')
    g=.58;print(f'   a pull like the strong force fades instead (g ~ {g} there): gap ~ {512*np.pi**4*g**-5*np.exp(-3*np.pi**2/np.sqrt(2)/g)*np.exp(-(np.pi**2+4)/8):.0e} k_F (Son 1999; Schaefer & Wilczek 1999): fails')
    print('   strongest pull possible, measured in cold atoms: pairs in one state below 0.73 +- 0.13 of entropy per grain (Ku et al. 2012). Loose dark matter near the Sun, as such grains: ~82')
    MS=MPl**3/md**2*1.783e-24/1.98847e33;sg=lambda M:4.7+2*np.log(M/MS);print(f'   a pile that falls in by gathering alone keeps sigma = 4.7 + 2 ln(M/{MS:.3f} Suns): {sg(.384*MS):.1f} at the least pile, {sg(1e3):.0f} at 1000 Suns, {sg(1e6):.0f} at a million. So it has to lose heat first, and no size but close to the least one is cold')
    x=(m/2)/md;kF0=md;H0=kF0**2/np.sqrt(12)/np.pi/MP;print(f'   time to pair: at the least pile gap/H = {.002*kF0/H0:.0e}, at the remaking {.002*m/2/H1:.0e}: early enough by far')
    lp=3/Hpl*np.exp(xe)*4.1e3/113*H1;n1=(m/2)**3/(3*np.pi**2);print(f'   even region: the flip needs a patch of {lp:.3f} of the widening radius at the remaking = {lp/H1*hc:.0e} m, {n1*(lp/H1)**3:.0e} grains; the star is then ~{330/x*1:.0e} m wide. Allowed unevenness inside the patch {2*lp/np.sqrt(R0):.0e}; pure chance gives at most {1/np.sqrt(n1*(lp/H1)**3):.0e}')
    for f in (100.,1.): d_=np.sqrt(6.626e-34/(2*2*md*1.783e-27*2*np.pi*f));print(f'   a star turning {f:.0f} times a second has whirl lines {d_:.0e} m apart, {d_/x/(lp/H1*hc):.0e} patches at the remaking: no harm')
