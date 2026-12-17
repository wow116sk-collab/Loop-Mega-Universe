"""Do things circle the Milky Way the same way as its disc? Count with real orbits.

Data: galpy's built-in catalogue (pip install galpy). Globular clusters: Vasiliev & Baumgardt 2021 / Baumgardt et al.;
satellite galaxies: Pace, Erkal & Li 2022 (Gaia EDR3), as bundled in galpy/orbit/named_objects.json.
Lz > 0 means the same turn as the disc. Central values only: no error propagation, so faint satellites are rough.
"""
import warnings
import numpy as np
warnings.filterwarnings("ignore")
from galpy.orbit import Orbit

RO, VO, ZO, SUN = 8.178, 232.8, 0.0208, [-11.1, 12.24, 7.25]


def table(name):
    o = Orbit.from_name(name, ro=RO, vo=VO, zo=ZO, solarmotion=SUN)
    L = np.asarray(o.L(quantity=False))
    r = np.asarray(o.r(quantity=False))
    ok = np.isfinite(L).all(axis=1)
    return np.array(o.name)[ok], L[ok], r[ok]


def line(tag, L):
    cosi = L[:, 2] / np.linalg.norm(L, axis=1)
    n, k = len(L), int((L[:, 2] > 0).sum())
    print(f"{tag:46s} n={n:3d}  same way {k:3d} = {100*k/n:3.0f}% (+-{100*np.sqrt(k/n*(1-k/n)/n):.0f})"
          f"   tilted > 45 deg from the disc: {100*np.mean(np.abs(cosi) < 0.7071):3.0f}%")


n, L, r = table("MWglobularclusters")
line("globular clusters, all", L)
line("globular clusters, within 5 kpc of the centre", L[r < 5])
line("globular clusters, 5-15 kpc", L[(r >= 5) & (r < 15)])
line("globular clusters, beyond 15 kpc", L[r >= 15])
s, LS, rs = table("MWsatellitegalaxies")
line("satellite galaxies, all", LS)
big = [i for i, x in enumerate(s) if x in ("LMC", "SMC", "Fornax", "Sculptor", "Sgr", "Sagittarius", "Draco", "UrsaMinor",
                                            "Carina", "Sextans", "LeoI", "LeoII")]
print("   bright ones:", [s[i] for i in big])
line("satellite galaxies, bright ones", LS[big])

# best common axis: which single direction gathers the most orbit poles of the bright satellites?
p = LS[big] / np.linalg.norm(LS[big], axis=1)[:, None]
rng = np.random.default_rng(1)
ax = rng.normal(size=(40000, 3)); ax /= np.linalg.norm(ax, axis=1)[:, None]
c = (ax @ p.T > np.cos(np.radians(37))).sum(axis=1)
b = ax[c == c.max()].mean(axis=0); b /= np.linalg.norm(b)
rand = []
for _ in range(400):
    q = rng.normal(size=p.shape); q /= np.linalg.norm(q, axis=1)[:, None]
    rand.append((ax[:8000] @ q.T > np.cos(np.radians(37))).sum(axis=1).max())
print(f"bright satellites sharing one axis and sense (within 37 deg): {c.max()} of {len(big)}; "
      f"axis is {np.degrees(np.arccos(b[2])):.0f} deg from the disc's; random skies reach that in {100*np.mean(np.array(rand) >= c.max()):.1f}% of tries")
