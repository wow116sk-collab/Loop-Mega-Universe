#!/usr/bin/env python3
"""magnet_powder_check.py  --  the author's picture of 26 December 2026, held against gravity.

The picture (author): a clump of magnetic powder is shot out. The big lump pulls hardest. The powder at the end
of the tail pulls on itself too. While it is in reach of the big one it is still pulled toward the head, but it
cannot keep up. One day the powder at the end sticks together, collides, slows down, and comes off.

Part 1  a small model: a head (mass 1) and a tail of grains (mass 0.15 in all) thrown out together, G = 1.
        Grains near the head fly almost with it, grains at the end fall behind faster. Five runs for each seed:
          A  grains feel the head only
          B  grains also pull on each other
          C  as B, and they lose speed when they hit each other (momentum is kept, as in any collision)
          D  as C, and all of it ploughs through thin stuff that stands still; small things are braked, the big
             one hardly (Newton's drag goes as area over mass)
          E  as D, with the brake cut to what a grain feels in the shelter of a clump of 300 (300^(-1/3) = 0.15),
             for all grains and from the start: the least that the stuff in the way can do
        Counted: how much of the tail leaves for good, falls back, or stays in tow, and how much of it is in clumps.
Part 2  our own group as the powder and Virgo as the head, from published numbers.

Owners of the physics: Newton (pull, drag, momentum); Roche; Barnes & Hernquist 1992 (clumps in tails);
Asphaug & Benz 1994, 1996 and Hahn & Rettig 1998 (a string of clumps out of loose rubble: Shoemaker-Levy 9);
Bournaud & Duc 2006 (which clumps in a tail last); Karachentsev & Nasonova 2010, Kashibadze et al. 2018, 2020 (Virgo).
Run:  python3 magnet_powder_check.py [outdir]      needs gcc and numpy; about six minutes on two cores.
"""
import subprocess, sys, os, tempfile, math, json
from concurrent.futures import ThreadPoolExecutor
import numpy as np

C = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NM 4096
static double x[3][NM],v[3][NM],a[3][NM]; static int alive[NM],ord[NM];
static double G_(unsigned long long*s){*s^=*s<<13;*s^=*s>>7;*s^=*s<<17;return ((*s)>>11)*(1.0/9007199254740992.0);}
static double nrm(unsigned long long*s){double u=G_(s)+1e-300;return sqrt(-2*log(u))*cos(6.283185307179586*G_(s));}
int main(int c,char**g){
 int N=atoi(g[1]),self=atoi(g[2]),coll=atoi(g[3]);double kg=atof(g[4]);unsigned long long sd=88172645463325252ULL+7919ULL*atoi(g[5]);
 double T=atof(g[6]),beta=atof(g[7]),ms=atof(g[8]),V0=atof(g[9]);const char*out=g[10];
 double dt=0.002,ra=0.008,eps2=ra*ra,m=ms/N,e=0.2,rh=0.06; for(int i=0;i<50;i++)G_(&sd);
 double H[3]={0,0,0},U[3]={V0,0,0},MH=1.0,A[3]; double kh=kg*pow(m/1.0,1.0/3.0); /* same stuff: drag ~ m^(-1/3) */
 for(int i=0;i<N;i++){double r=0.4+1.2*G_(&sd);x[0][i]=-r;x[1][i]=0.05*nrm(&sd);x[2][i]=0.05*nrm(&sd);v[0][i]=V0-beta*r+0.05*nrm(&sd);v[1][i]=0.05*nrm(&sd);v[2][i]=0.05*nrm(&sd);alive[i]=1;ord[i]=i;}
 double e0=0;int nh=0; for(int i=0;i<N;i++){double s=0,d=0;for(int k=0;k<3;k++){s+=pow(v[k][i]-U[k],2);d+=pow(x[k][i]-H[k],2);}if(s/2-1/sqrt(d)>0)nh++;}
 printf("start_free %.5f\n",(double)nh/N);
 double px0=MH*U[0];for(int i=0;i<N;i++)px0+=m*v[0][i];
 long st=lrint(T/dt),snap=lrint(T/40);FILE*f=fopen(out,"wb");long hits=0;
 #define FORCE() { memset(a,0,sizeof a);A[0]=A[1]=A[2]=0; \
  for(int i=0;i<N;i++){ if(!alive[i])continue; double dx=H[0]-x[0][i],dy=H[1]-x[1][i],dz=H[2]-x[2][i],q=dx*dx+dy*dy+dz*dz+eps2,w=1/(q*sqrt(q)); \
   double ax=MH*w*dx,ay=MH*w*dy,az=MH*w*dz; A[0]-=m*w*dx;A[1]-=m*w*dy;A[2]-=m*w*dz; \
   if(self){double sx=0,sy=0,sz=0,X=x[0][i],Y=x[1][i],Z=x[2][i]; \
    _Pragma("GCC ivdep") for(int j=0;j<N;j++){double ex=x[0][j]-X,ey=x[1][j]-Y,ez=x[2][j]-Z,r2=ex*ex+ey*ey+ez*ez+eps2,z=alive[j]/(r2*sqrt(r2));sx+=ex*z;sy+=ey*z;sz+=ez*z;} ax+=m*sx;ay+=m*sy;az+=m*sz;} \
   if(kg>0){double s=sqrt(v[0][i]*v[0][i]+v[1][i]*v[1][i]+v[2][i]*v[2][i]);ax-=kg*s*v[0][i];ay-=kg*s*v[1][i];az-=kg*s*v[2][i];} \
   a[0][i]=ax;a[1][i]=ay;a[2][i]=az;} \
  if(kg>0){double s=sqrt(U[0]*U[0]+U[1]*U[1]+U[2]*U[2]);for(int k=0;k<3;k++)A[k]-=kh*s*U[k];} }
 FORCE();
 for(long n=0;n<=st;n++){
  if(n%(st/40)==0){double h[5]={n*dt,H[0],H[1],H[2],MH};fwrite(h,8,5,f);for(int i=0;i<N;i++){double p[4]={x[0][i],x[1][i],x[2][i],(double)alive[i]};fwrite(p,8,4,f);}}
  if(n==st)break;
  for(int k=0;k<3;k++){U[k]+=.5*dt*A[k];H[k]+=dt*U[k];for(int i=0;i<N;i++)if(alive[i]){v[k][i]+=.5*dt*a[k][i];x[k][i]+=dt*v[k][i];}}
  for(int i=0;i<N;i++)if(alive[i]){double d=0;for(int k=0;k<3;k++)d+=pow(x[k][i]-H[k],2);if(d<rh*rh){for(int k=0;k<3;k++){U[k]=(MH*U[k]+m*v[k][i])/(MH+m);H[k]=(MH*H[k]+m*x[k][i])/(MH+m);}MH+=m;alive[i]=0;}}
  if(coll){ /* sort along x, then inelastic hits between neighbours that approach */
   for(int i=1;i<N;i++){int o=ord[i],j=i-1;while(j>=0&&x[0][ord[j]]>x[0][o]){ord[j+1]=ord[j];j--;}ord[j+1]=o;}
   for(int p=0;p<N;p++){int i=ord[p];if(!alive[i])continue;for(int q=p+1;q<N;q++){int j=ord[q];double dx=x[0][j]-x[0][i];if(dx>2*ra)break;if(!alive[j])continue;double dy=x[1][j]-x[1][i],dz=x[2][j]-x[2][i],r2=dx*dx+dy*dy+dz*dz;if(r2>4*ra*ra||r2<1e-16)continue;double r=sqrt(r2),vn=((v[0][j]-v[0][i])*dx+(v[1][j]-v[1][i])*dy+(v[2][j]-v[2][i])*dz)/r;if(vn<0){double J=.5*(1+e)*vn/r;v[0][i]+=J*dx;v[1][i]+=J*dy;v[2][i]+=J*dz;v[0][j]-=J*dx;v[1][j]-=J*dy;v[2][j]-=J*dz;hits++;}}}}
  FORCE();
  for(int k=0;k<3;k++){U[k]+=.5*dt*A[k];for(int i=0;i<N;i++)if(alive[i])v[k][i]+=.5*dt*a[k][i];}
 }
 fclose(f);
 double px=MH*U[0];for(int i=0;i<N;i++)if(alive[i])px+=m*v[0][i];
 printf("mom %.8f %.8f\nhits %ld\nhead %.8f %.8f %.8f %.8f %.8f %.8f %.8f\n",px0,px,hits,MH,H[0],H[1],H[2],U[0],U[1],U[2]);
 for(int i=0;i<N;i++)printf("g %d %.7g %.7g %.7g %.7g %.7g %.7g\n",alive[i],x[0][i],x[1][i],x[2][i],v[0][i],v[1][i],v[2][i]);
}
"""
N, T, BETA, MS, V0 = 1200, 24.0, 1.3, 0.15, 3.0
RUNS = {"A": (0, 0, 0.0), "B": (1, 0, 0.0), "C": (1, 1, 0.0), "D": (1, 1, 0.03), "E": (1, 1, 0.03 * 300**(-1 / 3))}
SEEDS = range(1, 7)


def groups(X, link):
    """friends of friends"""
    n = len(X); lab = -np.ones(n, int); k = 0
    for i in range(n):
        if lab[i] >= 0: continue
        lab[i] = k; st = [i]
        while st:
            j = st.pop(); near = np.where((lab < 0) & (((X - X[j])**2).sum(1) < link**2))[0]
            lab[near] = k; st.extend(near.tolist())
        k += 1
    return lab


def one(exe, out, name, seed):
    s, c, k = RUNS[name]; snap = os.path.join(out, f"snap_{name}_{seed}.bin")
    t = subprocess.run([exe, str(N), str(s), str(c), str(k), str(seed), str(T), str(BETA), str(MS), str(V0), snap],
                       capture_output=True, text=True, check=True).stdout.split("\n")
    r = {"run": name, "seed": seed}; G = []
    for l in t:
        w = l.split()
        if not w: continue
        if w[0] == "start_free": r["start_free"] = float(w[1])
        elif w[0] == "mom": r["mom"] = (float(w[1]), float(w[2]))
        elif w[0] == "hits": r["hits"] = int(w[1])
        elif w[0] == "head": h = np.array(list(map(float, w[1:])))
        elif w[0] == "g": G.append(list(map(float, w[1:])))
    G = np.array(G); al = G[:, 0] > 0; X, V = G[al, 1:4], G[al, 4:7]; m = MS / N
    r["back"] = 1 - al.mean()
    lab = groups(X, 0.05) if len(X) else np.array([], int)
    free = tow = clump = cfree = 0; nc = 0; ncf = 0
    for g in np.unique(lab):
        q = lab == g; cnt = q.sum(); x, v = X[q].mean(0), V[q].mean(0)      # a clump moves as one: its middle decides
        E = ((v - h[4:7])**2).sum() / 2 - (h[0] + cnt * m) / np.linalg.norm(x - h[1:4])
        if E > 0: free += cnt
        else: tow += cnt
        if cnt >= 12:
            nc += 1; clump += cnt
            if E > 0: ncf += 1; cfree += cnt
    r.update(free=free / N, tow=tow / N, clump=clump / N, nclump=nc, nclump_free=ncf, head_v=h[4])
    return r


def part1(out):
    d = tempfile.mkdtemp(); src = os.path.join(d, "p.c"); exe = os.path.join(d, "p"); open(src, "w").write(C)
    subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-o", exe, src, "-lm"], check=True)
    jobs = [(n, s) for s in SEEDS for n in RUNS]
    with ThreadPoolExecutor(2) as ex: R = list(ex.map(lambda j: one(exe, out, *j), jobs))
    print(f"PART 1  head 1, tail {MS} in {N} grains, thrown out together; end at t = {T:g} (flight time across the tail ~ 1)")
    print(f"        can leave at the start, by speed alone: {100*np.mean([r['start_free'] for r in R]):.1f}% of the tail")
    txt = {"A": "head's pull only", "B": "+ own pull", "C": "+ hits inside the tail", "D": "+ thin stuff in the way", "E": "  the same, sheltered"}
    S = {}
    for n in RUNS:
        q = [r for r in R if r["run"] == n]; f = lambda k: (100 * np.mean([r[k] for r in q]), 100 * np.std([r[k] for r in q], ddof=1))
        S[n] = {k: f(k) for k in ("free", "back", "tow", "clump")}
        S[n]["nclump"] = float(np.mean([r["nclump"] for r in q])); S[n]["nclump_free"] = float(np.mean([r["nclump_free"] for r in q]))
        S[n]["head_v"] = float(np.mean([r["head_v"] for r in q])); S[n]["hits"] = float(np.mean([r["hits"] for r in q]))
        S[n]["mom_err"] = max(abs(r["mom"][1] / r["mom"][0] - 1) for r in q)
        print(f"  {n} {txt[n]:24s} leaves {S[n]['free'][0]:5.1f} +- {S[n]['free'][1]:4.1f}%  back {S[n]['back'][0]:5.1f}%  in tow {S[n]['tow'][0]:5.1f}%  "
              f"in clumps {S[n]['clump'][0]:5.1f}% ({S[n]['nclump']:.1f} clumps, {S[n]['nclump_free']:.1f} of them leave)  hits/grain {S[n]['hits']/N:.0f}  "
              f"head at {S[n]['head_v']/V0:.2f} of its speed" + ("" if n in "DE" else f"  momentum kept to better than {max(S[n]['mom_err'],1e-8):.0e}"))
    bc = np.array([[r["free"] for r in R if r["run"] == n] for n in "BC"]) * 100; dd = bc[1] - bc[0]
    cl = np.array([[r["clump"] for r in R if r["run"] == n] for n in "BC"]) * 100; d3 = cl[1] - cl[0]
    ce = np.array([[r["free"] for r in R if r["run"] == n] for n in "CE"]) * 100; d4 = ce[1] - ce[0]
    cd = np.array([[r["free"] for r in R if r["run"] == n] for n in "CD"]) * 100; d2 = cd[1] - cd[0]
    print(f"  hits inside the tail change what leaves by {dd.mean():+.1f} +- {dd.std(ddof=1)/math.sqrt(len(dd)):.1f} points; stuff in the way by {d2.mean():+.1f} +- {d2.std(ddof=1)/math.sqrt(len(d2)):.1f} (sheltered {d4.mean():+.1f} +- {d4.std(ddof=1)/math.sqrt(len(d4)):.1f})")
    print(f"  hits inside the tail change what is in clumps by {d3.mean():+.1f} +- {d3.std(ddof=1)/math.sqrt(len(d3)):.1f} points, seed by seed: {np.round(d3).astype(int).tolist()}")
    print("  why: two grains with speeds u1, u2 (seen from the head) that stick go on at (u1+u2)/2, and ((u1+u2)/2)^2 <= (u1^2+u2^2)/2 for any u1, u2")
    json.dump({"runs": R, "sum": S}, open(os.path.join(out, "magnet_powder.json"), "w"), default=float)
    return S


def part2():
    G = 4.30091e-9; ly = 3.26156                       # Mpc (km/s)^2 / Msun ; million light-years in a Mpc
    D, Hub, fall, dfall = 17.0, 72.0, 220.0, 70.0       # Karachentsev & Nasonova 2010
    MV = 7.4e14; R0 = (7.0, 7.8)                       # Kashibadze et al. 2018, 2020 (mass; edge of the infall region)
    MG = 1.9e12; Rg = 0.96                             # our group: mass and edge (Karachentsev et al. 2009; edge 0.91 in Kashibadze & Karachentsev 2018)
    grow = Hub * D; net = grow - fall
    print("\nPART 2  our group as the powder, Virgo as the head")
    print(f"  reach of Virgo (inside it things fall in): {R0[0]*ly:.0f} to {R0[1]*ly:.0f} million light-years; we stand at {D*ly:.0f}, {D/R0[1]:.1f} to {D/R0[0]:.1f} times as far")
    print(f"  pulled toward it at {fall:.0f} +- {dfall:.0f} km/s, while the space between grows at {grow:.0f}: we fall behind by {net:.0f} km/s")
    rho_m = 0.315 * 2.775e11 * 0.674**2; Mb = 4 / 3 * math.pi * D**3 * rho_m
    for n, M in (("Virgo alone", MV), ("Virgo and all matter as near to it as we are", MV + Mb)):
        ve = math.sqrt(2 * G * M / D); print(f"  speed needed to get away from {n} ({M:.1e} Suns): {ve:.0f} km/s; ours {net:.0f} ({net-dfall:.0f} to {net+dfall:.0f})")
    rt = D * (MG / (3 * MV))**(1 / 3)
    print(f"  Virgo could pull our group apart only outside {rt*ly:.1f} million light-years from our middle; the group ends at {Rg*ly:.1f}: it holds itself")
    print(f"  pull of the big one beats the small one's own only beyond that line; for equal density it does not matter how big the big one is (Roche)")


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp(); os.makedirs(out, exist_ok=True)
    S = part1(out); part2()
    ok = all(S[n]["mom_err"] < 1e-6 for n in "ABC"); print("\nmomentum kept in A, B, C:", ok); sys.exit(0 if ok else 1)
