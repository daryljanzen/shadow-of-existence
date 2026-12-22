#!/usr/bin/env python3
"""
RECEIPT -- P16 (sec:peak, what crosses) and the P16 standalone (sec:crosses): THE MEASURED
BARYON-TO-PHOTON RATIO BOUNDS WHAT OF THE PROGENITOR'S HORIZON ENTROPY CAN HAVE BECOME HEAT.

The standing objection to a universe made from a previous collapse (Tolman; Zel'dovich-Novikov;
Silk; Penrose) is the entropy per baryon: a crunch carries a black-hole entropy that, turned into
radiation at the bang, would make s/n_b enormous (1e44 in Durrer-Laukenmann, CQG 13 (1996) 1069).

COMPUTES:
  PART 1  the progenitor's Bekenstein-Hawking entropy, 4 pi G M^2/(hbar c) k_B, at the paper's
          M = 4.17e52 kg, per nucleon (M/m_p) and per baryon (times Omega_m/Omega_b).
  PART 2  the measured specific entropy: s/n_gamma = pi^4 g_*s/(45 zeta(3)) = 7.04, so
          s/n_b = 7.04/eta = 1.15e10 at the Planck eta10 = 6.13 +- 0.04.
  PART 3  bound (a), with no premise about the progenitor's own eta: any entropy the passage turned
          into heat is part of today's s/n_b, so the converted fraction of the horizon entropy is at
          most s/n_b over the horizon entropy per baryon.
  PART 4  bound (b), on the premise that the progenitor shares the ambient universe's eta and that
          universe is like this one: the added entropy is at most the eta error times s/n_b.
  PART 5  what the light elements would show: an added entropy Delta s lowers eta by s/(s+Delta s),
          and D/H moves as eta^-1.60 (the network's validated sensitivity, P16_validate_bbn).
          Doubling s/n_b triples D/H.
  PART 6  what the passage itself adds: 3.60 k_B (thermalising the infall) + 2.77 k_B (erasing the
          composition) per baryon, against 1.15e10, which is the 5.5e-10 the paper prints.

CHECKS THAT COULD HAVE FAILED:
  - the horizon entropy per nucleon lies between 1e41 and 1e43 (the paper's ~1e42);
  - s/n_gamma = 7.04 to 0.01 from g_*s = 3.909;
  - bound (a) on the converted fraction is below 1e-33 (the standalone's abstract says one part in 1e33);
  - bound (b) is below 1e-35;
  - doubling s/n_b moves D/H by a factor between 2.9 and 3.1, and that shift exceeds the measured
    D/H's combined error (1.2% observational, Cooke et al. 2018; 1.1% theory) by over 100 sigma;
  - the passage's own addition is 5.5e-10 of s/n_b to 3%.

rc=0 on success.  Run: python3 P16_the_measured_eta_bounds_what_of_the_progenitors_horizon_entropy_can_have_become_heat.py   (numpy)
LEVEL: NO RATE -- no expansion rate enters; the D/H sensitivity is the network's, certified in
  P16_validate_bbn.py, and is quoted rather than recomputed here.
"""
import sys

import numpy as np

print(__doc__.split("COMPUTES:")[0])
G, hbar, c = 6.67430e-11, 1.054571817e-34, 2.99792458e8
m_p = 1.67262192e-27
M = 4.17e52                       # the paper's progenitor mass, kg
Obh2, Och2 = 0.02237, 0.1200      # Planck 2018
f_b = Obh2 / (Obh2 + Och2)
eta10, s_eta10 = 6.13, 0.04       # Planck eta, as the paper uses
zeta3, gs = 1.2020569, 3.909
dlnD_dlneta = -1.60               # P16_validate_bbn
sD_obs, sD_th = 0.012, 0.011      # Cooke et al. 2018; P16_theory_error_and_likelihood
fails = []

def check(ok, msg):
    print(f"  [{'PASS' if ok else 'FAIL'}] {msg}")
    if not ok:
        fails.append(msg)

print("=" * 78)
print("PART 1 -- THE PROGENITOR'S HORIZON ENTROPY")
print("=" * 78)
S = 4 * np.pi * G * M**2 / (hbar * c)
N_nuc = M / m_p
S_nuc = S / N_nuc
S_bar = S_nuc / f_b
print(f"  S_BH/k_B = 4 pi G M^2/(hbar c) = {S:.3e}  at M = {M:.3e} kg")
print(f"  per nucleon (M/m_p = {N_nuc:.3e}): {S_nuc:.3e}")
print(f"  per baryon (Omega_b/Omega_m = {f_b:.4f}):  {S_bar:.3e}")
check(1e41 < S_nuc < 1e43, "horizon entropy per nucleon between 1e41 and 1e43")

print()
print("=" * 78)
print("PART 2 -- THE MEASURED SPECIFIC ENTROPY")
print("=" * 78)
s_over_ng = np.pi**4 * gs / (45 * zeta3)
s_nb = s_over_ng / (eta10 * 1e-10)
print(f"  s/n_gamma = pi^4 g_*s/(45 zeta(3)) = {s_over_ng:.4f}   (g_*s = {gs})")
print(f"  s/n_b = {s_nb:.4e} k_B per baryon at eta10 = {eta10}")
check(abs(s_over_ng - 7.04) < 0.01, "s/n_gamma = 7.04 to 0.01")

print()
print("=" * 78)
print("PART 3 -- BOUND (a): NO PREMISE ABOUT THE PROGENITOR'S ETA")
print("=" * 78)
frac_a = s_nb / S_bar
print(f"  any entropy turned into heat is part of today's s/n_b = {s_nb:.3e}")
print(f"  converted fraction of the horizon entropy <= {s_nb:.3e}/{S_bar:.3e} = {frac_a:.2e}")
check(frac_a < 1e-33, "bound (a) below 1e-33, the standalone's one part in 1e33")

print()
print("=" * 78)
print("PART 4 -- BOUND (b): THE PROGENITOR SHARES AN AMBIENT ETA LIKE OURS")
print("=" * 78)
ds_b = (s_eta10 / eta10) * s_nb
frac_b = ds_b / S_bar
print(f"  added entropy <= (sigma_eta/eta) s/n_b = {s_eta10/eta10:.4f} x {s_nb:.3e} = {ds_b:.2e} k_B per baryon")
print(f"  converted fraction <= {frac_b:.2e}")
check(frac_b < 1e-35, "bound (b) below 1e-35")

print()
print("=" * 78)
print("PART 5 -- WHAT THE LIGHT ELEMENTS WOULD SHOW")
print("=" * 78)
fac = 2.0 ** (-dlnD_dlneta)
sig = np.hypot(sD_obs, sD_th)
nsig = (fac - 1.0) / sig
print(f"  an added Delta s = s lowers eta by a factor 2; D/H rises by 2^{-dlnD_dlneta:.2f} = {fac:.3f}")
print(f"  against a combined D/H error of {sig*100:.1f}%: {nsig:.0f} sigma")
check(2.9 < fac < 3.1, "doubling s/n_b moves D/H by a factor between 2.9 and 3.1")
check(nsig > 100, "that shift exceeds the D/H error by over 100 sigma")
print(f"  full conversion would put s/n_b near {S_bar:.1e} and eta near {s_over_ng/S_bar:.1e}:")
print("  a baryon-to-photon ratio no measured abundance admits.")

print()
print("=" * 78)
print("PART 6 -- WHAT THE PASSAGE ITSELF ADDS")
print("=" * 78)
add = 3.60 + 2.77
rel = add / s_nb
print(f"  3.60 (infall thermalised) + 2.77 (composition erased) = {add:.2f} k_B per baryon")
print(f"  relative to s/n_b: {rel:.2e}")
check(abs(rel / 5.5e-10 - 1) < 0.03, "the entropy added across the passage is 5.5e-10 of s/n_b to 3%")

print("=" * 78)
print("PINS -- the figures this receipt computes, held to their printed digits")
print("=" * 78)
s_th = (4.0 / 3.0) * (0.5 * 938.9) / ((0.5 * 938.9) / 2.70)
s_er = 4.0 * np.log(2.0)
check(abs(-dlnD_dlneta - 1.60) < 0.005, "the D/H sensitivity is 1.60")
check(abs(s_er - 2.77) < 0.005, f"four bits, 4 ln 2 = {s_er:.4f}, is 2.77")
check(abs(s_th - 3.60) < 0.005, f"(4/3) E/T at T = E/2.70 is {s_th:.4f}, is 3.60")
check(abs(s_th + s_er - 6.37) < 0.005, "the entropy added across the passage is 6.37 k_B per baryon")
check(abs(fac - 3.03) < 0.005, "doubling s/n_b multiplies D/H by 3.03")
check(abs(s_over_ng - 7.04) < 0.005, "s/n_gamma is 7.04")

print()
if fails:
    print(f"FAILED: {len(fails)}")
    sys.exit(1)
print("ALL CHECKS PASS")
