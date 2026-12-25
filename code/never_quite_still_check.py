#!/usr/bin/env python3
"""A field that swings along one line only is an ideal; a real one at the least trembles, like an atom that is nearly but never quite still.   (author, 2026-12-25)
What does that tremble (zero-point motion; Heisenberg 1927) give the plateau field of LMU, whose cold balls need a charge, i.e. a motion that goes round?
Part 1  the tremble in things that have been measured.   Part 2  how much charge it leaves in a ball.   Part 3  does the T-model make it grow? Small waves on a field that swings along a line,
in the same direction (parallel) and across it (across = charge). Exact field space of the T-model: L = 3|Z'|^2/(1-|Z|^2)^2 - V0|Z|^2, Z = tanh(phi/sqrt6) e^(i theta). Units M_P = 1, m = 1, V0 = 3."""
import sys,os,io,contextlib,numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): import lmu_chain as L
hb,kB=L.hb,L.kB;s6=np.sqrt(6)
print('1. NEVER QUITE STILL')
mRb=1.443e-25;w=2*np.pi*100;print(f'   a rubidium atom in a trap of 100 swings a second, cooled as far as nature allows: still {np.sqrt(hb/(2*mRb*w))*1e6:.2f} micrometres wide, moving at {np.sqrt(hb*w/(2*mRb))*1e3:.2f} mm/s')
print('2. CHARGE LEFT BY THE TREMBLE ALONE')
N=L.Mc/L.mk;print(f'   a ball at its limit holds {N:.1e} quanta. Swinging along a line it has as many of one sign as of the other; chance leaves sqrt(N) = {np.sqrt(N):.1e} over, 1 in {np.sqrt(N):.1e}, either sign')
print(f'   the rest meet and vanish into ripples of gravity in ~1e-24 s (link C3 of V3.35). What stays weighs {np.sqrt(N)*L.mk*1e3:.1e} g, not {L.Mc*1e3:.1f} g')
print('3. DOES IT GROW?')
def freq(y,k2):
    """X along the swing; x = small wave along it, y = small wave across it, k2 = (k/a)^2"""
    X,P,x,p,y_,q=y;D=1-X*X;aX=-2*X*P*P/D-X*D*D                                                        # X'' from the action (no friction yet)
    dax=-(2*P*P*(1+X*X)/D**2+D*D-4*X*X*D)*x-4*X*P/D*p-k2*x                                             # derivative of X'' by X and by X'
    ay=(-4*X*P/D)*q+(2*P*P/D-D*D)*y_-k2*y_                                                              # across: from L_y = 3y'^2/D^2 - 3k2 y^2/D^2 + 6 P^2 y^2/D^3 - 3 y^2
    return aX,dax,ay
def rhs(t,y,k2): a,b,c=freq(y,k2);return [y[1],a,y[3],b,y[5],c]
def grow(p0,k):
    X0=np.tanh(p0/s6);ev=lambda t,y,k2:y[1];ev.direction=-1
    T=solve_ivp(rhs,(0,400),[X0,0,0,0,0,0],args=(k*k,),events=ev,rtol=1e-10,atol=1e-13);T=[t for t in T.t_events[0] if t>.1][0]
    M=[solve_ivp(rhs,(0,T),[X0,0,*v],args=(k*k,),rtol=1e-10,atol=1e-13).y[:,-1] for v in ((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1))]
    A=np.array([[M[0][2],M[1][2]],[M[0][3],M[1][3]]]);B=np.array([[M[2][4],M[3][4]],[M[2][5],M[3][5]]])
    return [max(0,np.log(max(abs(np.linalg.eigvals(q))))/T) for q in (A,B)]
print('   a) no widening of space: fastest growth per swing-time 1/m, over all wavelengths')
ks=np.concatenate([np.linspace(.01,.7,36)])
for p0 in (.1,.34,.7,1.,2.,3.):
    g=np.array([grow(p0,k) for k in ks]);i,j=g.argmax(0);print(f'      swing {p0:.2f} M_P: along {g[i,0]:.4f} (k = {ks[i]:.2f} m), across {g[j,1]:.4f} (k = {ks[j]:.2f} m)',flush=True)
print('   b) with space widening, from the end of the plateau on (H from the field itself); growth of a wave against one on a free field that swings in the same space')
def run(k,n_end=6.,free=False):
    pe=s6/2*np.arcsinh(2/np.sqrt(3));X0=np.tanh(pe/s6);P0=0.
    def H(X,P): D=1-X*X;return np.sqrt((3*P*P/D**2+3*X*X)/3)
    # start on the slow roll a little before the end
    pb=pe+1.;X0=np.tanh(pb/s6);h=X0;P0=-X0*(1-X0*X0)**2/(3*h)
    def f(n,y):
        X,P,x,p,y_,q=y;h=H(X,P);k2=(k*np.exp(-n))**2;a,b,c=freq(y,k2)
        D=1-X*X
        if free: b=-(1+k2)*x;c=-(1+k2)*y_
        return [P/h,(a-3*h*P)/h,p/h,(b-3*h*p)/h,q/h,(c-3*h*q)/h]
    out=[]
    for v in ((1,0),(0,k)):
        r=solve_ivp(f,(0,n_end),[X0,P0,v[0],v[1],v[0],v[1]],rtol=1e-9,atol=1e-14,method='DOP853',max_step=.02);n=r.t;y=r.y;k2=(k*np.exp(-n))**2
        # energy of the canonical wave, scaled so that a free quantum keeps it: a^3 (u'^2 + (1+k2) u^2)/sqrt(1+k2)
        def E(u,du): return np.exp(3*n)*(du*du+(1+k2)*u*u)/np.sqrt(1+k2)
        D=1-y[0]**2;w=1/D**2 if not free else 1.
        out.append([(E(y[2],y[3])*w)[n>n_end-.7].mean(),(E(y[4],y[5])*w)[n>n_end-.7].mean(),(E(y[2],y[3])*w)[0]])
    o=np.array(out).sum(0);return o[0]/o[2],o[1]/o[2]
best=[0,0]
for k in (.1,.3,.6,1.,1.5,2.,3.,4.):
    a=run(k);b=run(k,free=True);r=[a[0]/b[0],a[1]/b[1]];best=[max(best[0],r[0]),max(best[1],r[1])];print(f'      k = {k:5.1f} m at the start: quanta along x {r[0]:.2f}, across x {r[1]:.2f}',flush=True)
need=N;print(f'      to turn a tremble of one quantum into a ball full of charge it would have to grow x {need:.0e}; best found across: x {best[1]:.1f}')
print('   c) reading it: cut to 4th order, V gives -phi^4/18 and the curved field space phi^4 theta\'^2/9 more. Per n^2 (n = quanta): all of one sign -1/6, half and half -1/12:')
print('      like quanta attract, unlike ones do not feel each other. So charge does gather by itself, as fast as lumps do, if space stands still. It is the widening that stops it')
for q in (.34,.1,.01): print(f'      swing {q} M_P: gathering of charge {.081*q*q:.1e} m, fall by gravity {q/2:.1e} m, i.e. {q/2/(.081*q*q):.0f} times faster and blind to the sign; wave that gathers best {2*np.pi/(.38*q):.0f}/m, ball of that depth {8.5*np.sqrt(.34/q):.0f}/m: the ball is too small to split')
print('   d) in print: the field of the T-model breaks up by itself only for alpha below ~1e-4 (Kim & McDonald 2017); link C3 needs alpha above 0.80')
