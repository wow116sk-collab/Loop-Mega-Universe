"""Where does the Sun get its outward push, if the pull of the Galaxy never changes?

Usage: python3 pull_throw_check.py      Needs numpy, scipy, galpy.
Model: McMillan 2017 Milky Way, steady (no arms, bar or clouds), 8.21 kpc, 233.1 km/s, Schoenrich 2010 solar motion.
Sideways speed times distance (L) stays constant, so the outward throw is L^2/r^3 and fades faster with distance than the pull.
"""
import warnings

import astropy.units as u
import numpy as np
from galpy.orbit import Orbit
from galpy.potential import evaluateRforces
from galpy.potential.mwpotentials import McMillan17
from scipy.optimize import brentq

warnings.filterwarnings("ignore")
RO, VO, LY = 8.21, 233.1, 3261.56
val = lambda q: np.asarray(getattr(q, "value", q), float)
ts = np.linspace(0, 2.0, 8001) * u.Gyr


def pull(r):                                          # (km/s)^2 per kpc, toward the centre, in the disc
    return float(-evaluateRforces(McMillan17, r / RO, 0.0, use_physical=False) * VO ** 2 / RO)


if __name__ == "__main__":
    o = Orbit(ro=RO, vo=VO, zo=0.0208, solarmotion="schoenrich")
    o.integrate(ts, McMillan17)
    r, z, vr, vt, vz = (val(q(ts)) for q in (o.R, o.z, o.vR, o.vT, o.vz))
    big_l = (r * vt).mean()
    even = brentq(lambda x: np.sqrt(x * pull(x)) * x - big_l, 7, 11)
    for x in (r.min(), even, r.max()):
        print(f"{x * LY:.0f} ly: sideways {big_l / x:.0f} km/s, a circle needs {np.sqrt(x * pull(x)):.0f}; "
              f"pull {100 * pull(x) / pull(even):.0f}, throw {100 * big_l ** 2 / x ** 3 / pull(even):.0f} (balance = 100)")
    size, kick = (r.max() - r.min()) / 2 / np.abs(z).max(), np.abs(vr).max() / np.abs(vz).max()
    print(f"fastest in-out {np.abs(vr).max():.1f} km/s, up-down {np.abs(vz).max():.1f} km/s; swing ratio {size:.1f} = kick {kick:.1f} x softness {size / kick:.1f}")
    print(f"the central black hole gives {100 * 4.30091e-6 * 4.3e6 / RO ** 2 / pull(RO):.3f}% of the pull here")
    for k in (-20, 0, 20):
        s = Orbit([1.0, k / VO, 235 / VO, 0.0, 0.0, 0.0], ro=RO, vo=VO)
        s.integrate(ts, McMillan17)
        print(f"same place, same pull, kick {k:+d} km/s: after 100 Myr moving {val(s.vR(ts))[400]:+.0f} km/s outward")
