#!/usr/bin/env python3
"""Once the head lets go, whose dent is it? (author's picture, 2026-12-24: the mass goes on collapsing the spacefield by itself)
Standard library only. Om = 0.31, OD = 0.69, H0 = 67.4 km/s/Mpc.
1  reach of a mass: where its own pull equals the push, r = (G M / (OD H0^2))^(1/3)
2  grip of U1's core inside a region: an even pull is not felt inside (free fall); only the difference across the region is,
   2 G Mc r / D^3 = 2 Phi c^2 r / D^2, with depth Phi and distance D from u1_core_from_excess_check.py [Hypo: the core exists]"""
G, C, MSUN, LY = 6.6743e-11, 2.99792458e8, 1.989e30, 9.4607e15
H0, OM, OD = 67.4e3/3.0857e22, 0.31, 0.69
print("1) REACH")
for name, M in (("Milky Way 1.0e12", 1e12), ("our group 2.5e12", 2.5e12), ("rich cluster 1e15", 1e15), ("Shapley 1e17", 1e17)):
    print(f"   {name:20s} {(G*M*MSUN/(OD*H0**2))**(1/3)/LY/1e6:6.1f} million ly")
print("2) GRIP OF THE CORE, against the region's own pull at its edge")
for D, phi in ((3.6e12, 0.22), (8.2e12, 0.50)):
    tide = 2*phi*C**2/(D*LY)**2                      # per metre of r
    for name, own in (("our group at 3 million ly", G*2.5e12*MSUN/(3e6*LY)**3), ("matter of average density, any size", OM/2*H0**2)):
        print(f"   core {D/1e12:.1f} trillion ly, {name:36s}: {own/tide:.1e} times weaker than the own pull")
