#!/usr/bin/env python3
"""How much do cold balls throw off when two or three of them join (topic 84)?  One wave that feels its own pull and its own push, on a 3D grid:
i psi' = -1/2 lap psi + (Phi + g |psi|^2) psi,  lap Phi = 4 pi |psi|^2   (hbar = m = G = grid step = 1; split steps; outer shell soaks up what flies off).
All balls have the same radius R.  X = R over the wave's own width (healing length).  Real balls near their limit have X ~ 10^13 and up, so the trend with X is what counts.
Weak gravity only: nothing can fall in here, and gravitational waves are left out.   Same kind of run: Schwabe, Niemeyer & Engels 2016; with a push: Tena-Contreras et al. 2026.   
Usage: script [case ...]; all cases take about 20 minutes on two cores, 'check' a few seconds.  Needs numpy and scipy."""
import numpy as np,scipy.fft as sf,sys,time,os
def ball(M,R,g):                                                       # round ball at rest, by imaginary time
    n=1500;dr=4*R/n;r=(np.arange(n)+.5)*dr;u=r*np.exp(-(r/R)**2);from scipy.linalg import solve_banded
    dt=.4
    for it in range(6000):
        u*=np.sqrt(M/(4*np.pi*np.sum(u*u)*dr));d=(u/r)**2;me=np.cumsum(4*np.pi*u*u*dr);Ph=-me/r-(np.sum(4*np.pi*u*u/r*dr)-np.cumsum(4*np.pi*u*u/r*dr));V=Ph+g*d
        A=np.zeros((3,n));A[1]=1+dt*(1/dr**2+V-V[0]);A[0,1:]=A[2,:-1]=-dt*.5/dr**2;A[1,0]+=dt*.5/dr**2
        w=solve_banded((1,1),A,u);w*=np.sqrt(M/(4*np.pi*np.sum(w*w)*dr))
        if np.max(abs(w-u))<1e-9*np.max(w): u=w;break
        u=w
    return r,u/r
def run(name,n,R,X,bodies,T=80,soak=True,dt=.4):
    """bodies: (mass share, position in R, velocity in units of the speed that leaves one full ball)"""
    xi=R/X;M=R/(2*xi*xi);g=4*R*R/np.pi;ve=1/xi;td=R/ve
    x=(np.arange(n)-n/2+.5).astype(np.float32);k=(2*np.pi*sf.fftfreq(n)).astype(np.float32);kr=k[:n//2+1].copy();kr[-1]=abs(kr[-1])
    X3=np.meshgrid(x,x,x,indexing='ij',sparse=True);k2=k[:,None,None]**2+k[None,:,None]**2+k[None,None,:]**2
    psi=np.zeros((n,)*3,np.complex64);tot=0
    for s,p,v in bodies:
        rr,f=ball(s*M,R,g);d=np.sqrt(sum((X3[i]-p[i]*R)**2 for i in range(3)));ph=sum(v[i]*ve*X3[i] for i in range(3));psi+=(np.interp(d,rr,f,right=0)*np.exp(1j*ph)).astype(np.complex64)
    K=np.where(k2<2.7**2,np.exp(-.5j*k2*dt),0).astype(np.complex64)
    kk=k[:,None,None]**2+k[None,:,None]**2+kr[None,None,:]**2;kk[0,0,0]=1;Gk=(-4*np.pi/kk).astype(np.float32);Gk[0,0,0]=0
    r3=np.sqrt(sum(a*a for a in X3));edge=.38*n;S=np.exp(-dt*.3*np.clip((r3-edge)/(.1*n),0,1)**2).astype(np.float32) if soak else None
    pot=lambda rho:sf.irfftn(sf.rfftn(rho)*Gk,s=(n,)*3)
    def energy(psi):
        rho=abs(psi)**2;pk=sf.fftn(psi);return float(.5*np.sum(k2*abs(pk)**2)/n**3+np.sum(.5*g*rho*rho+.5*rho*pot(rho)))
    rho=abs(psi)**2;M0=float(rho.sum());E0=energy(psi);V=pot(rho)+g*rho;out=[];st=int(T*td/dt)
    for i in range(st+1):
        if i%max(1,int(td/dt))==0:
            w=rho*rho;cc=[float((w*X3[a]).sum()/w.sum()) for a in range(3)];d=np.sqrt(sum((X3[a]-cc[a])**2 for a in range(3)))
            out.append((i*dt/td,float(rho.sum())/M0,float(rho[d<1.2*R].sum())/M0,float(rho[d<2*R].sum())/M0,float(rho.max())/(np.pi*M/4/R**3)))
        psi*=np.exp(-.5j*dt*V).astype(np.complex64);psi=sf.ifftn(sf.fftn(psi,overwrite_x=True)*K,overwrite_x=True)
        rho=abs(psi)**2;V=pot(rho)+g*rho;psi*=np.exp(-.5j*dt*V).astype(np.complex64)
        if soak: psi*=S;rho*=S*S
    o=np.array(out);q=o[o[:,0]>.75*T]
    s=f'{name:34s} grid {n}, X {X}: in the joined ball (within 2 R) {q[:,3].mean():.3f} of all (+-{q[:,3].std():.3f}), within 1.2 R {q[:,2].mean():.3f}; flown off {1-o[-1,1]:.3f}; middle {q[:,4].mean():.2f} of one ball'
    if not soak: s+=f'; energy kept to {abs(energy(psi)/E0-1):.1e}, mass to {abs(o[-1,1]-1):.1e}'
    print(s,flush=True);return o
h=.5;s3=1/np.sqrt(3)
def orb(d): return .5*np.sqrt(2/d)/np.sqrt(2)                          # each ball's speed on a circle at distance d (in R), over the speed that leaves one ball
PAIR=lambda d,v=0:[(1,(d/2,0,0),(0,v,0)),(1,(-d/2,0,0),(0,-v,0))]
D=2.6
CASES={
 'check':lambda:run('two, no soaking (books)',64,7,4.7,PAIR(D),T=12,soak=False),
 'one':lambda:run('one ball alone',80,9,6,[(1,(0,0,0),(0,0,0))],T=30),
 'two':lambda:run('two, from rest',80,9,6,PAIR(D)),
 'orbit':lambda:run('two, circling in',80,9,6,PAIR(2.4,orb(2.4))),
 'three':lambda:run('three at once',80,9,6,[(1,(D*s3*np.cos(a),D*s3*np.sin(a),0),(0,0,0)) for a in (0,2*np.pi/3,4*np.pi/3)]),
 'uneven':lambda:run('one and a third of one, circling',80,9,6,[(1,(-.25*2.4,0,0),(0,-.25*np.sqrt(4/3/2.4)/np.sqrt(2),0)),(1/3,(.75*2.4,0,0),(0,.75*np.sqrt(4/3/2.4)/np.sqrt(2),0))]),
 'x4':lambda:run('two, from rest',80,9,4,PAIR(D)),
 'x9':lambda:run('two, from rest',120,13.5,9,PAIR(D),T=60),
}
if __name__=='__main__':
    for c in (sys.argv[1:] or CASES): 
        t=time.time();o=CASES[c]()
        if os.environ.get('KEEP'): np.save(os.environ['KEEP']+'/merge_'+c+'.npy',o)
        print(f'      [{c}: {time.time()-t:.0f} s]',flush=True)
