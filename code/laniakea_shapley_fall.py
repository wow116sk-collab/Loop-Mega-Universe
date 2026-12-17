"""Is the blue hole (Laniakea) to Shapley what Mars is to the Sun?

Uses the Cosmicflows-4 map and the basin tracing of flow_hole_width.py (same folder).
Usage: python3 laniakea_shapley_fall.py <path to a clone of github.com/manlius/laniakea>
The flow map holds motion with the expansion of space already taken out, so the expansion is put back here:
recession = 100 km/s for every Mpc/h.
Shapley mass: 5e16 Msun/h within ~30 Mpc/h (as quoted in Araya-Melo et al. 2009), and 1e17 Msun as a generous case.
Farthest distance at which a mass M can still hold anything against dark energy: where G M / r^2 equals OmL H0^2 r,
so r = (G M / (OmL H0^2))^(1/3).
"""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import flow_hole_width as w  # noqa: E402

G, OML, H, YR = 4.30091e-9, 0.685, 0.70, 3.15576e7          # Mpc (km/s)^2 / Msun
MPC_KM = 3.0857e19

if __name__ == "__main__":
    repo = pathlib.Path(sys.argv[1])
    m = 128
    a = np.arange(m) * (w.L / m) + w.DX / 2 - w.L / 2
    g = np.stack(np.meshgrid(a, a, a, indexing="ij"))
    gr = np.sqrt((g ** 2).sum(0))
    home = np.unravel_index(gr.argmin(), gr.shape)
    raw = np.load(repo / "2_CF4_streamlines" / "CF4_new_64-z008_velocity.npy").astype(float) * w.F
    b = w.holes(w.potential(raw, 0))
    blue = b == b[home]
    cen = g[:, blue].mean(1)
    for k in ("CF4", "CF4gp"):
        v = np.load(repo / "2_CF4_streamlines" / f"{k}_new_64-z008_velocity.npy").astype(float) * w.F
        fine = np.stack([np.repeat(np.repeat(np.repeat(c, 2, 0), 2, 1), 2, 2) for c in v])
        sink = w.our_hole(v, 15)[0]
        d = sink - cen
        dist = np.linalg.norm(d)
        u = d / dist
        near = np.sqrt(((g - sink[:, None, None, None]) ** 2).sum(0)) < 20
        ub, us = fine[:, blue].mean(1), fine[:, near].mean(1)
        rel = ub - us
        inward, side = rel @ u, np.linalg.norm(rel - (rel @ u) * u)
        rec = 100 * dist
        years = dist / H * MPC_KM / inward / YR / 1e9 if inward > 0 else np.inf
        print(f"{k}: middle of the blue hole to the Shapley bottom {dist:.0f} Mpc/h = {dist*w.MLY:.0f} Mly")
        print(f"   blue hole as a whole: toward Shapley {ub @ u:.0f} km/s (against Shapley itself {inward:.0f}), sideways {side:.0f}")
        print(f"   space between them stretches at {rec:.0f} km/s, {rec/max(inward, 1e-9):.0f} times the pull-in speed")
        print(f"   time to arrive if space did not stretch: {years:.0f} billion years")
    for mass in (5e16 / H, 1e17):
        r = (G * mass / (OML * (100 * H) ** 2)) ** (1 / 3)
        print(f"Shapley of {mass:.0e} Msun can hold things out to {r:.0f} Mpc = {r*3.26156:.0f} Mly")
    mars = 4.5e9 / 1.8808
    print(f"Mars: {mars/1e9:.1f} billion laps so far; its orbit grows by the Sun's mass loss only, {227.9e6*1e5*6.13e-14:.1f} cm a year")
