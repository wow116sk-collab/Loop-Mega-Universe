"""Is every molecular vibration already a record? (KEYWORD_LOG topic 42)
Compare: swings before a vibration is handed on, in liquid water and in a lone C60 in vacuum.
Inputs marked [M] are from memory, the others from the papers named."""
import math
c = 2.998e10                       # cm/s

# liquid water, O-H stretch
period_fs   = 10.0                 # arXiv:2201.01655, "of the order of 10 fs"
life_fs     = 190.0                # same paper
transfer_fs = 80.0                 # Kraemer 2008, PNAS (PMC2206554), room-temperature region
print(f"water: handed to a neighbour after {transfer_fs/period_fs:.0f} swings, gone from the bond after {life_fs/period_fs:.0f}")

# other liquids and solids: typical relaxation "a few picoseconds" (Woutersen & Bakker 1999, abstract)
for wn in (1000, 3400):                      # cm^-1, slower and faster bonds
    T = 1e15/(c*wn)                          # fs
    print(f"typical condensed matter, {wn} cm^-1: one swing {T:.0f} fs, 1-5 ps = {1000/T:.0f} to {5000/T:.0f} swings")

# lone C60 at 900 K, whole flight: oven to detection plane 2.4 m (Nairz, Arndt & Zeilinger 2003)
modes = 174
L = 2.4
for v in (100, 200):                         # m/s, from the group's page
    t = L/v
    lo, hi = 270*c*t*modes, 1570*c*t*modes   # lowest and highest C60 mode, cm^-1 [M]
    print(f"C60 at {v} m/s: flight {t*1e3:.0f} ms, swings {lo:.1e} to {hi:.1e}; per photon with 2 photons in the whole flight (quant-ph/0201026): {lo/2:.0e} to {hi/2:.0e}")

# how much one emitted photon tells about which of two neighbouring slits (100 nm apart)
dx = 100e-9
for lam in (7e-6, 10e-6, 19e-6):             # C60 infrared lines span ~7-19 um [M]
    k = 2*math.pi/lam
    # averaged over directions: contrast kept = sinc(k dx)
    keep = math.sin(k*dx)/(k*dx)
    print(f"photon of {lam*1e6:.0f} um: contrast kept {keep*100:.2f}%  -> tells {100*(1-keep):.2f}%")
# near-field C70 experiment: paths ~1 um apart (arXiv:1204.4325); hot molecules send short waves
for lam in (10e-6, 1e-6, 0.5e-6):
    k = 2*math.pi/lam; x = k*1e-6
    print(f"1 um apart, photon {lam*1e6:.1f} um: contrast kept {math.sin(x)/x*100:.0f}%")
