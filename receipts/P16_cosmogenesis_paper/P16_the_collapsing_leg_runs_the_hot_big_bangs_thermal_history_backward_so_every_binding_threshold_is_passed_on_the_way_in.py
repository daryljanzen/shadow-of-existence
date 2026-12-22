#!/usr/bin/env python3
"""
RECEIPT -- P16 (sec:peak) and the P16 standalone (sec:peak): THE COLLAPSING LEG RUNS THE HOT BIG
BANG'S THERMAL HISTORY BACKWARD, SO EVERY BINDING THRESHOLD IS PASSED ON THE WAY IN, FOR EVERY MASS.

The infalling plasma is optically thick and its compression adiabatic, so its entropy per baryon is
fixed; the progenitor is an adiabatic overdensity in a universe like this one, so that entropy per
baryon is ours, s/n_b = 1.15e10.  A radiation-dominated plasma with fixed s/n_b has a temperature that
is a function of its baryon density alone, the same function the expanding universe follows; no mass
enters it.  The compression runs to the regulated peak, rho = 1/(6 pi G t^2), rho_Planck/6pi at one
Planck time before the branch point, also free of the mass.  So the collapsing leg passes every
temperature the hot big bang passes below the one it has at rho_Planck/6pi.

COMPUTES:
  PART 1  T(n_b) at fixed s/n_b with the Standard Model's g_*s(T), and the total density rho(T) with
          g_*(T) and all the matter, baryons and dark matter, at the Planck baryon fraction; the baryon density and the total density at which the bath reaches the deuterium
          bottleneck (0.07 MeV), helium-4's binding scale (28.3 MeV), the QCD crossover (155 MeV) and
          the electroweak crossover (160 GeV).
  PART 2  the regulated peak rho_Planck/6pi and the bath temperature there, radiation-dominated with
          g_* = 106.75 (the classical figure; the paper claims the density, and the temperature only
          as the radiation reading of it).
  PART 3  why the horizon-crossing density is not the peak: at M = 4.17e52 kg the mean density at
          horizon crossing, 3 c^6/(32 pi G^3 M^2), and the bath temperature it gives.
  PART 4  the bulk infall energy, m_N c^2/2 = 469 MeV per nucleon at the horizon.  Shared over one
          particle per baryon it would give 174 MeV, but the bath holds ~1e9 photons per baryon, so at
          174 MeV it is under 1e-9 of the bath's energy per baryon and does not set the temperature.
          Thermalised at T it adds (4/3)(469 MeV)/T k_B per baryon: at most 3.60 at T >= 174 MeV, and
          some ninety times today's s/n_b at the horizon-crossing temperature, so the measured eta
          requires that any thermalisation of it happen far above horizon crossing.

CHECKS THAT COULD HAVE FAILED:
  - the bath reaches each threshold at a total density below the regulated peak, by over 60 orders
    at the deuterium bottleneck and over 40 at the electroweak crossover;
  - T at rho_Planck/6pi exceeds the electroweak crossover;
  - the horizon-crossing bath temperature at M = 4.17e52 kg is below 1e-3 MeV (so a peak pinned at
    horizon crossing would leave the nuclei intact, and the compression past it is what dissociates);
  - the infall energy per nucleon is 469.45 MeV; at 174 MeV it is below 1e-9 of the bath energy per
    baryon; its entropy at T >= 174 MeV is at most 3.60 k_B; thermalised at horizon crossing it would
    add 93 times s/n_b; and the measured eta puts any thermalisation over 100 times hotter
    than horizon crossing.

rc=0 on success.  Run: python3 P16_the_collapsing_leg_runs_the_hot_big_bangs_thermal_history_backward_so_every_binding_threshold_is_passed_on_the_way_in.py   (numpy)
LEVEL: NO RATE -- no expansion rate enters; the temperature-density relation is thermodynamics at
  fixed entropy per baryon, and the regulated peak is the free-fall proper-time budget.
"""
import sys

import numpy as np

print(__doc__.split("COMPUTES:")[0])
# constants (SI and MeV)
G, hbar, c, kB = 6.67430e-11, 1.054571817e-34, 2.99792458e8, 1.380649e-23
MeV = 1.602176634e-13
m_p = 1.67262192e-27
m_N_MeV = 938.9
zeta3 = 1.2020569
s_nb = 1.148e10          # P16_the_measured_eta_bounds_..., at the Planck eta
fails = []

def check(ok, msg):
    print(f"  [{'PASS' if ok else 'FAIL'}] {msg}")
    if not ok:
        fails.append(msg)

def gstar(T):
    """Standard Model relativistic degrees of freedom (energy), step approximation, T in MeV."""
    if T > 1.6e5:  return 106.75
    if T > 155.0:  return 61.75
    if T > 100.0:  return 17.25
    if T > 0.5:    return 10.75
    return 3.36

def gstar_s(T):
    return 3.91 if T <= 0.5 else gstar(T)

# natural-unit conversions: T in MeV -> number density in m^-3 and energy density in kg/m^3
hbarc_MeV_m = 197.3269804e-15          # MeV m
def n_per_m3(T):  # (T/hbar c)^3
    return (T / hbarc_MeV_m) ** 3
def s_density(T):  # entropy density / k_B, m^-3
    return (2 * np.pi**2 / 45) * gstar_s(T) * n_per_m3(T)
def rho_rad(T):    # kg/m^3
    return (np.pi**2 / 30) * gstar(T) * T * n_per_m3(T) * MeV / c**2

def nb_of_T(T):
    return s_density(T) / s_nb
f_b = 0.02237 / (0.02237 + 0.1200)    # Planck 2018 baryon fraction of the matter
def rho_tot(T):                         # radiation + all matter (baryons and dark matter), kg/m^3
    return rho_rad(T) + nb_of_T(T) * m_p / f_b

print("=" * 78)
print("PART 1 -- THE THRESHOLDS ON THE COLLAPSING LEG")
print("=" * 78)
rho_pl = c**5 / (hbar * G**2)
rho_pk = rho_pl / (6 * np.pi)
thr = [("deuterium bottleneck", 0.07), ("helium-4 binding", 28.3),
       ("QCD crossover", 155.0), ("electroweak crossover", 1.6e5)]
print(f"  s/n_b = {s_nb:.3e}; regulated peak rho_Planck/6pi = {rho_pk:.3e} kg/m^3")
ORD = {}
for name, T in thr:
    nb = nb_of_T(T); r = rho_tot(T); orders = np.log10(rho_pk / r); ORD[name] = orders
    print(f"  {name:24s} T = {T:9.3g} MeV   n_b = {nb:.3e} m^-3   rho = {r:.3e} kg/m^3   "
          f"{orders:.1f} orders below the peak")
    if name == "deuterium bottleneck":
        check(orders > 60, "deuterium bottleneck passed over 60 orders below the regulated peak")
    if name == "electroweak crossover":
        check(orders > 40, "electroweak crossover passed over 40 orders below the regulated peak")
    check(r < rho_pk, f"{name} reached below the regulated peak")
print("  No progenitor mass enters: T is a function of n_b at fixed s/n_b, and the peak is mass-free.")

print()
print("=" * 78)
print("PART 2 -- THE TEMPERATURE AT THE REGULATED PEAK (RADIATION READING)")
print("=" * 78)
g = 106.75
# rho c^2 = (pi^2/30) g T^4/(hbar c)^3  ->  T
T_pk = (rho_pk * c**2 * 30 / (np.pi**2 * g) * hbarc_MeV_m**3 / MeV) ** 0.25
print(f"  T(rho_Planck/6pi) = {T_pk:.3e} MeV = {T_pk/1e3:.3e} GeV  (g_* = {g})")
check(T_pk > 1.6e5, "the regulated peak's radiation temperature exceeds the electroweak crossover")

print()
print("=" * 78)
print("PART 3 -- THE HORIZON-CROSSING DENSITY IS NOT THE PEAK")
print("=" * 78)
M = 4.17e52
rho_hor = 3 * c**6 / (32 * np.pi * G**3 * M**2)
# bath temperature at that total density: solve rho_tot(T) = rho_hor (matter-dominated there)
lo, hi = 1e-12, 1e3
for _ in range(200):
    mid = np.sqrt(lo * hi)
    if rho_tot(mid) > rho_hor:
        hi = mid
    else:
        lo = mid
T_hor = np.sqrt(lo * hi)
print(f"  rho_hor = 3 c^6/(32 pi G^3 M^2) = {rho_hor:.3e} kg/m^3 at M = {M:.2e} kg")
print(f"  bath temperature there: {T_hor:.3e} MeV = {T_hor*MeV/kB:.2f} K")
check(T_hor < 1e-3, "the horizon-crossing bath is far below any binding threshold")

print()
print("=" * 78)
print("PART 4 -- THE BULK INFALL ENERGY")
print("=" * 78)
eps = 0.5 * m_N_MeV
T_pp = eps / 2.70
bath_174 = rho_rad(T_pp) * c**2 / MeV / nb_of_T(T_pp)
share_174 = eps / bath_174
ds_174 = (4.0 / 3.0) * eps / T_pp
ds_hor = (4.0 / 3.0) * eps / T_hor
ds_b = 0.04 / 6.13 * s_nb              # bound (b) of P16_the_measured_eta_bounds_...
T_min_b = (4.0 / 3.0) * eps / ds_b
T_min_a = (4.0 / 3.0) * eps / s_nb
print(f"  infall energy at the horizon: m_N c^2/2 = {eps:.2f} MeV per nucleon")
print(f"  shared over ONE particle per baryon (E/N = 2.70 T) it would give T = {T_pp:.2f} MeV;")
print(f"  but the bath holds ~1e9 photons per baryon, so at that T its")
print(f"  energy per baryon is {bath_174:.3e} MeV and the infall's share is {share_174:.2e}: the infall")
print(f"  energy does not set the bath temperature, the compression does (PART 1).")
print(f"  thermalised at T it adds (4/3) eps/T k_B per baryon:")
print(f"     at T >= {T_pp:.0f} MeV:            at most {ds_174:.2f}")
print(f"     at horizon crossing ({T_hor:.2e} MeV): {ds_hor:.2e} = {ds_hor/s_nb:.0f} times today's s/n_b")
print(f"  the measured eta therefore requires any thermalisation of it to happen above")
print(f"     {T_min_a:.2e} MeV (bound (a)),  {T_min_b:.2e} MeV = {T_min_b*MeV/kB:.2e} K (bound (b))")
check(abs(eps - 469.45) < 0.01, "infall energy 469.45 MeV per nucleon")
check(share_174 < 1e-9, "at T = 174 MeV the infall energy is under 1e-9 of the bath energy per baryon")
check(abs(ds_174 - 3.60) < 0.01, "its entropy at T >= 174 MeV is at most 3.60 k_B per baryon")
check(abs(ds_hor / s_nb - 93) < 0.5, "thermalised at horizon crossing it would add 93 times s/n_b")
check(T_min_b > 100 * T_hor, "the measured eta puts any thermalisation over 100 times hotter than horizon crossing")

print("=" * 78)
print("PINS -- the figures this receipt computes, held to their printed digits")
print("=" * 78)
B_He4 = 2 * 938.2721 + 2 * 939.5654 - 3727.3794      # MeV, from the nuclear masses
check(abs(B_He4 - 28.3) < 0.05, f"helium-4 binding {B_He4:.3f} MeV is 28.3")
check(abs(ORD["deuterium bottleneck"] - 91.6) < 0.05, "91.6 orders at the deuterium bottleneck")
check(abs(ORD["helium-4 binding"] - 80.7) < 0.05, "80.7 orders at helium-4's binding")
check(abs(ORD["QCD crossover"] - 77.6) < 0.05, "77.6 orders at the QCD crossover")
check(abs(ORD["electroweak crossover"] - 64.9) < 0.05, "64.9 orders at the electroweak crossover")
check(abs(T_hor * MeV / kB - 6.8) < 0.05, "the horizon-crossing bath at 6.8 K")
check(abs(ds_174 - 3.60) < 0.005, "3.60 k_B per baryon above 174 MeV")

print()
if fails:
    print(f"FAILED: {len(fails)}")
    sys.exit(1)
print("ALL CHECKS PASS")
