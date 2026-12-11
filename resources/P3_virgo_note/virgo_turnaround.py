#!/usr/bin/env python3
"""Virgo's turnaround radius against the maximum-turnaround bound for its baryonic and its dynamical mass.

Every input is a quoted literature value; every figure the note prints is computed and asserted here.
Run: python3 virgo_turnaround.py
"""
import math

G, c, Msun, Mpc = 6.674e-11, 2.998e8, 1.989e30, 3.0857e22


def lam(H0_kms, OmL):
    H0 = H0_kms * 1e3 / Mpc
    return 3 * OmL * H0 ** 2 / c ** 2


def r_max(M, L):
    """Pavlidou & Tomaras (2014): R_ta,max = (3 G M / Lambda c^2)^(1/3), in Mpc."""
    return (3 * G * M * Msun / (L * c ** 2)) ** (1 / 3) / Mpc


def M_needed(R, L):
    return L * c ** 2 * (R * Mpc) ** 3 / (3 * G) / Msun


L73 = lam(73.0, 0.7)            # the H0 the R0 determinations use
LPl = lam(67.4, 0.685)          # Planck 2018

# zero-velocity (turnaround) radii, Mpc
R0 = [('Kashibadze et al. 2018 (via 2020a)', 7.8, 0.3), ('Shaya et al. 2017', 7.3, 0.3),
      ('Karachentsev et al. 2014', 7.2, 0.7), ('Kashibadze et al. 2020b', 7.0, 0.3)]

# baryons, measured independently of R0
GAS = (1.41e14, 1.58e14)   # Planck XL Table 1, ellipsoidal SZ+X-ray fit, summed over regions, r < 2.5 / 5 Mpc
L_K = 1.0e13               # Kourkchi & Tully 2017: Virgo association (r ~ 7 Mpc) K_s luminosity, Lsun
ML = (0.6, 1.0)            # stellar M/L_K range
STARS = (L_K * ML[0], L_K * ML[1])
BARY = (GAS[0] + STARS[0], GAS[1] + STARS[1])

# dynamical masses that do not use R0
M_VIR = 6.3e14             # Kashibadze et al. 2020a, internal motions within 1.7 Mpc
M_NAM = 6.3e14             # Shaya et al. 2017, numerical action
M_SZ = (7.6e14, 8.7e14)    # Planck XL's own total: gas mass / their adopted f_b = 0.1834

rb = [r_max(m, L73) for m in BARY]
rd = r_max(M_VIR, L73)
rsz = [r_max(m, L73) for m in M_SZ]
print(f'baryonic mass       {BARY[0]:.2e} - {BARY[1]:.2e} Msun  -> bound {rb[0]:.2f} - {rb[1]:.2f} Mpc')
print(f'virial / NAM mass   {M_VIR:.2e} Msun               -> bound {rd:.2f} Mpc')
print(f'Planck SZ total     {M_SZ[0]:.2e} - {M_SZ[1]:.2e} Msun  -> bound {rsz[0]:.2f} - {rsz[1]:.2f} Mpc')
print()
print(f'{"R0 source":38s} {"R0":>9s} {"R0/bound(bary)":>16s} {"R0/bound(dyn)":>15s}')
over, inside = [], []
for name, R, dR in R0:
    ob, od = R / rb[1], R / rd
    over.append(ob)
    inside.append(od)
    print(f'{name:38s} {R:5.1f}±{dR:.1f} {ob:12.2f} {od:15.2f}')
need = [M_needed(R, L73) for _, R, _ in R0]
fac = [n / BARY[1] for n in need]
print()
print(f'baryons a baryon-only bound would need inside R0: {min(need):.2e} - {max(need):.2e} Msun')
print(f'  = {min(fac):.2f} - {max(fac):.2f} times the measured gas plus stars')
gas_growth = GAS[1] / GAS[0]
print(f'Planck fitted gas profile, 2.5 -> 5 Mpc: x{gas_growth:.2f}')
fb = 0.157
print(f'cosmic baryon fraction x virial mass: {fb * M_VIR:.2e} Msun')
print(f'Planck gas (1.41-1.58e14) / f_b = {fb}: {1.41e14/fb:.2e} - {1.58e14/fb:.2e} Msun')
print(f'Planck H0 and Omega_L move every bound by x{(L73 / LPl) ** (1 / 3):.3f}')

# the figures the note prints
assert all(o > 1 for o in over) and abs(min(over) - 1.21) < 0.005 and abs(max(over) - 1.35) < 0.005
assert all(i < 1 for i in inside) and abs(min(inside) - 0.78) < 0.005 and abs(max(inside) - 0.87) < 0.005
assert abs(rb[0] - 5.53) < 0.005 and abs(rb[1] - 5.79) < 0.005 and abs(rd - 8.99) < 0.005
assert abs(min(fac) - 1.77) < 0.005 and abs(max(fac) - 2.45) < 0.005
assert abs(gas_growth - 1.12) < 0.005
assert abs((L73 / LPl) ** (1 / 3) - 1.062) < 0.0005
print('\nall printed figures hold')
