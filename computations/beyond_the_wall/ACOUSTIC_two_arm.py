#!/usr/bin/env python3
"""ACOUSTIC_two_arm.py -- ** ONE MACHINERY, TWO ARMS, AND A GUARD THAT CAN FAIL. **

Built r2376+c54.168, front #5 / front #18.

** WHY IT EXISTS. **  This fork has never had a LIVE control.  `ROBUST_p1p2_scan` quotes one from
r1975 in a comment and runs none, so every absolute ell_1 it has ever produced was unreadable --
c54.164 showed its figures move over ell_1 in {150,165,315} under four readings of its own stated
initial condition, and there was nothing to measure that against.  ** Without a control an absolute
peak position is not a number, and without an undriven guard a comb deficit is not a finding. **

THREE THINGS ON ONE SET OF EQUATIONS, so that nothing is a difference of machinery:

  ARM=lcdm   the radiation-included rate with adiabatic super-horizon initial data, started deep in
             radiation domination.  ** This must land near the sky's 220.6 or the instrument is not
             an arbiter of anything, and that is the first thing the receipt asserts. **
  ARM=cr     the L1 rate -- radiation is CONTENT, not a source -- started at the onset.  The density
             fractions are normalised to the STACK while the rate is geometric stacking: both at once,
             which is the assignment the corpus's own decision rule forces.
  NODRIVE=1  ** every coupling to the potential removed, at every site: the 4 Phi' in the photon,
             neutrino and CDM continuity equations AND the k^2 Psi in the photon/baryon and neutrino
             Euler equations, in BOTH the tight-coupled and post-switch branches. **  Undriven, the
             source comb must land on the integers n pi/r_s.  A switch that removes a coupling must
             remove ALL of it -- a half-applied NODRIVE is a documented way to report a false null.

** THE COMB IS MEASURED ON SOURCE EXTREMA IN k, NEVER IN ell. **  In ell-space the projection kernel
and the visibility width distort spacing independently, so a comb measured there cannot distinguish
"the oscillator is not free" from "the projection is not uniform".

Usage:
    ARM=lcdm python3 ACOUSTIC_two_arm.py            # the control
    ARM=cr   python3 ACOUSTIC_two_arm.py            # the CR arm
    ARM=lcdm NODRIVE=1 python3 ACOUSTIC_two_arm.py  # the guard on the control
    ARM=cr   NODRIVE=1 python3 ACOUSTIC_two_arm.py  # the guard on the CR arm
Env: NK (modes, default 260), LMAXL (default 1300), RTOL, NOPROJ=1 (comb only, no projection).
     ZSTART / LATARG fix or pin the CR arm's onset; LZSTART the control's start, and
     LRSFROM=start its sound-horizon convention -- the two halves of a symmetric comparison.
"""
import os
import re
import sys

import numpy as np
from scipy.integrate import solve_ivp, quad, cumulative_trapezoid
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.signal import argrelextrema
from scipy.special import spherical_jn

C = 299792.458

# ⛭⛭⛭ ** THE SWITCH MARKER -- r6929+cc66.44, and it is STANDING rather than per-launcher. **
# *`r6925`'s launcher dropped its extra environment through a positional-argument bug and thirty-six
# slices ran as plain `VISLEAF=0`: they COMPLETED, reported nothing wrong, and reproduced the banked
# spectra, which is exactly the shape that gets banked as an answer.*  ⇒ 66's instruction: any switch
# whose effect is a bit-difference should print a marker and its launcher should FAIL if the marker
# is absent -- built once here rather than once per launcher.
#   ⛭ ** THE INVENTORY IS READ OFF THIS FILE'S OWN SOURCE and never hand-maintained. **  `r3512`'s
#     flag inventory was WIDER than the code and that is how a knob shadow hides; a list derived from
#     the `os.environ` reads themselves cannot drift from them, and a name the source never reads is
#     therefore absent from the marker -- so `VISLEAFF=1` fails the guard instead of running silently.
#   ⚠ ** AND WHAT IT CANNOT CATCH IS STATED WHERE IT IS BUILT: it proves the environment ARRIVED and
#     that the name is one this file reads.  It does NOT prove the value reached the physics -- that
#     is the knob shadow (`r4558`, `cc66.36`) and it takes a DIFFERENTIAL, not a print. **
SWITCH_NAMES = tuple(sorted(set(re.findall(
    r"os\.environ(?:\.get)?[(\[]\s*'([A-Z][A-Z0-9_]*)'", open(__file__).read()))))
print("__SWITCHES__ " + " ".join(f"{n}={os.environ[n]}" for n in SWITCH_NAMES if n in os.environ),
      flush=True)

ARM = os.environ.get('ARM', 'lcdm')
NODRIVE = os.environ.get('NODRIVE', '0') == '1'
DR = 0.0 if NODRIVE else 1.0                  # the driving switch, multiplying EVERY coupling
# ** THE DRIVING SPLIT INTO ITS TWO TERMS (r2376+c54.170), so the k-dependence can be attributed. **
#   DRC  the 4 Phi' in the photon, neutrino and CDM CONTINUITY equations -- the potential's RATE OF
#        CHANGE feeding the density, which is what "the potential decays" means dynamically.
#   DRE  the k^2 Psi in the photon/baryon and neutrino EULER equations -- the potential's GRADIENT
#        driving the velocity, which is the restoring force the oscillator swings against.
# Phi's OWN evolution is never switched: it is the potential's dynamics, not a coupling into the
# fluid, and removing it would change the background rather than the driving.
DRC = float(os.environ.get('DRC', DR))
DRE = float(os.environ.get('DRE', DR))
LMAXL = float(os.environ.get('LMAXL', '1300'))
# ** NS: THE PRIMORDIAL TILT.  ONE DEFINITION, BECAUSE THERE WERE THREE LITERALS -- r6788+cc66.17. **
# *cc66.14 exposed the 0.965 in the FLUID path's k weighting and verified it there.  ** The
# hierarchy path and the low-ell path carry their OWN copies of the same literal (lines ~1213 and
# ~1387), so `NS` moved nothing on `HIER=1` -- which is the path the refit grid runs on. **  The
# verification at cc66.14 was done at LSTEP=8 with HIER unset, i.e. on the one path where the knob
# did work, so it passed and the shadow survived.*
#   ⇒ ** That is the knob-shadow trap (r6476) in its exact form: a knob checked on a path it
#   reaches, while the path that matters reads a literal. **  *Caught here because the refit
#   returned d(chi^2) = 0.00 for a one-step excursion in n_s on BOTH arms -- a parameter that
#   cannot move chi^2 at all is not a parameter, and the flatness test is what exposed it.*
NS = float(os.environ.get('NS', '0.965'))
# ** KFAC: how far past the highest REPORTED multipole the k-integral runs.  r3870. **  See the long
# note at the k-grid in main(): at KFAC=1 -- which is what building the k-grid from LMAXL amounts to
# -- the C_l integral is not converged, and the control reports P1/P2 = 2.721 where the converged
# value is 2.393 on that path and 2.197 on the polarisation path.
KFAC = float(os.environ.get('KFAC', '2.0'))
# ⛭ ** AND THE TWO GUARDS PULL AGAINST EACH OTHER, WHICH IS WHY THE MODE COUNT IS NOW DERIVED. **
# Reaching further in k at a FIXED mode count coarsens dk, so satisfying the truncation guard breaks
# the sampling guard.  alias_gate wants >= 4 points per Bessel period 2 pi / D_M over a range
# KFAC * LMAXL / D_M, which is NK >= 2 KFAC LMAXL / (3 pi).  ** That is the real cost of a converged
# answer and the instrument now pays it by default rather than reporting an unconverged one. **
# (Empirically the ratio converges well before 4 points per period -- 2.197 is stable from NK=280 to
# NK=560 at KFAC=2 -- so this default is comfortable rather than marginal.  The guard is kept at 4
# because it is the criterion that caught a real aliasing failure at NK=90, and loosening a guard on
# the strength of one arm's convergence is how the defect above got in.)
_NK_NEED = int(np.ceil(2.0 * KFAC * LMAXL / (3.0 * np.pi)))
NK = int(os.environ.get('NK', str(max(260, _NK_NEED))))
RTOL = float(os.environ.get('RTOL', '1e-7'))
# ** LN EXPOSED, r3745. **  *The free-streaming neutrino hierarchy is truncated at l_max = LN-2,
# and a mode is resolved only while k*eta stays below that.  At recombination on the control arm
# (eta_rec = 280.7, D_M = 13865): P1 sits at k*eta = 4.5, P2 at 10.9 and P3 at 16.4, against a
# truncation at 10.  So the FIRST peak is resolved, the second is marginal and the THIRD IS ABOVE
# THE TRUNCATION -- which is a defect that grows with l and does not move the comb, exactly the
# shape of the height residual r3739 found on this arm.*
#   ⇒ ** It was a hardcoded constant with no override, so it had never been varied. **
LN = int(os.environ.get('LN', '12'))           # neutrino hierarchy depth
# ⚑ ** NUFS: THE NEUTRINOS' FREE-STREAMING, r6889+cc66.36 -- because the FREE-STREAMING PHASE SHIFT
#   had been named as a candidate in three orders and tested in none, on the ground that this
#   instrument had no knob for it. **  *`LN` is the hierarchy's TRUNCATION DEPTH -- how well
#   free-streaming is RESOLVED -- and that is a different quantity: `r6885+cc66.35` measured the
#   depth and said so.*
#   ⇒ ** What makes a neutrino free-stream rather than behave as a perfect fluid is its ANISOTROPIC
#   STRESS, sigma_nu = F_2/2, at exactly two dynamical sites: the Euler equation
#   (theta_nu' = k^2 (delta_nu/4 - sigma_nu)) and Psi's shear term.  NUFS multiplies sigma_nu and
#   the F_2 source; at NUFS=0 the quadrupole is never sourced, so the whole l>=2 ladder stays zero
#   and the sector is a PERFECT FLUID AT THE SAME BACKGROUND DENSITY -- `Onv` and `FNU` are not
#   touched, so nothing in the expansion history moves. **
# ⌗ NUFS=0 removes the WHOLE free-streaming effect -- the phase shift AND the drag on the amplitude
#   -- so the PHASE half is the peak-POSITION difference between the two runs and the drag is the
#   rest.  One knob, two readings, and they must not be quoted as one.
# ⌗ AND IT IS NOT THE SAME KNOB AS `SWSRC`/`DPSRC`, which the routing order supposed: those switch
#   LINE-OF-SIGHT SOURCE TERMS -- what is projected -- and this changes the DYNAMICS that set the
#   dipole's phase before last scattering.  Two layers, two knobs.
_NUFS = float(os.environ.get('NUFS', '1'))     # 1 = free-streaming; 0 = a perfect fluid
BSPLIT = os.environ.get('BSPLIT', '1') != '0'  # baryons at their OWN contrast (c54.178)

# ---- the two backgrounds -----------------------------------------------------------------------
if ARM == 'lcdm':
    H0, OM, OMBH2 = 67.40, 0.3150, 0.0224
    # ** LH0 / LOM: THE CONTROL'S BACKGROUND, EXPOSED r6760+cc66.14 AT 66 (chat)'s REFIT ORDER. **
    # *`CRH0` and `CROM` opened the CR arm's H0 and Omega_m at cc66.4; the CONTROL's stayed
    # literals, so "refit BOTH arms with the same freedom each" was not runnable -- the control
    # could not be moved at all.*  ** Set BEFORE `OR` is formed so they carry into
    # Omega_r = 4.15e-5/h^2, Omega_b = Ombh2/h^2, the rate and therefore D_M, r_s and the
    # projection together, which is what changing them MEANS. **
    # *Default unset = byte-identical.*
    H0 = float(os.environ.get('LH0', H0))
    OM = float(os.environ.get('LOM', OM))
    OMBH2 = float(os.environ.get('WBH2', OMBH2))
    # ⛭⛭⛭ ** `Z_REC = 1089.9` IS A STAND-IN CALIBRATED TO THE REFERENCE'S EPOCH, NOT A COMPUTED
    # QUANTITY -- 69's RULING 2 AT `r7987`, AND IT SAYS SO HERE BECAUSE THE FILE IS WHERE A READER
    # LOOKS. **  *`r7986` ② computed the epoch by the reference's own criterion (the recombination
    # optical depth at unity) and it landed `+1.09` in `z` ABOVE the same criterion on the
    # reference's own history: read there, `r_s` overshoots and `k_D` widens tenfold.  `r7988` ①
    # then located that `1.09` one level down, in THIS instrument's ionisation history, and could
    # not close it from the physics the file carries.*  ⇒ So the literal stays until the history is
    # repaired, and what it is is stated rather than implied: it happens to sit `0.024` from the
    # reference's `z_*`, closer than anything this instrument computes for itself, and that is a
    # calibration and not a derivation.
    FNU, Z_REC = 0.4052, 1089.9
    OR = 4.15e-5 / (H0 / 100) ** 2
    RAD_IN_RATE = True
    Z_START = None                             # set below, deep in radiation domination
else:
    H0, OM, OMBH2 = 73.00, 0.3066, 0.0224
    # ** CRH0: THE ARM'S H0, EXPOSED r6760+cc66.4 AT 66 (chat)'s WORK ORDER. **
    # *It was a hardcoded literal with no override, so nothing downstream could vary it and nothing
    # had -- the sixth switch of this class in this file.*  ** The reason it has to move is that
    # r6760+cc66.2 measured the leaf ruler preferring H0 = 68.6 from DESI BAO and 68.55 from the
    # acoustic angle independently, while the arm runs at the corpus's 73.  Those are two different
    # cosmologies and the instrument could only ever be asked about one of them. **
    #   ⇒ *Setting it here, BEFORE `OR` is formed, carries it into Omega_r = 4.15e-5/h^2, into
    #     Omega_b = Ombh2/h^2, into both rates and therefore into D_M, r_s and the projection
    #     together -- which is what changing H0 MEANS.  Setting it later would move some and not
    #     others.*
    # ⌗ ** Reachability-checked at the REPORTING path, r6476's practice: the header prints
    #   `H0=... Om=...` and `D_M = ... r_s = ... l_A = pi D/r_s`, and CRH0 was seen to move all
    #   three before any spectrum was read off it. **
    # *Default unset = byte-identical.  `CROM` sets this arm's Omega_m alongside it.*
    H0 = float(os.environ.get('CRH0', H0))
    OMBH2 = float(os.environ.get('WBH2', OMBH2))
    FNU, Z_REC = 0.4052, 1089.9
    OR = 4.15e-5 / (H0 / 100) ** 2
    RAD_IN_RATE = False                        # ** radiation is content, not a source **
    Z_START = None                             # the onset, solved for the pinned acoustic scale

# ** ORFAC: THE INHERITED DATUM, MADE SCANNABLE -- r6760+cc66.2, at 66 (chat)'s work order. **
# *The radiation fraction the handover delivers is the corpus's one fitted datum, and until now it
# entered this file only through `4.15e-5/h^2` -- a literal, so nothing downstream could vary it and
# nothing had.  It sets the LEAF equality, z_eq = Om/Or - 1 = 3936 as coded, against the control's
# 3447; and `sec:envelope`'s turnover argument is stated on a DIFFERENT equality, the inherited
# datum's (1+z_onset)/2 = 3399.*
#   ⇒ ** Scaling Or scales the leaf rate's radiation term AND the photon/neutrino density fractions
#   together, which is what varying the inherited datum MEANS.  It does NOT touch the CR arm's
#   stacking rate, which carries no radiation term by construction. **
# *Default 1.0 = byte-identical.  z_eq(ORFAC) = Om/(ORFAC*Or) - 1, so ORFAC = 1.1418 puts the arm's
#  equality at the control's 3447 and 1.3119 puts it at 3000.*
OR = float(os.environ.get('ORFAC', '1.0')) * OR
# ** CROM: THE SECOND ROUTE TO THE EQUALITY -- r6760+cc66.4, at 66 (chat)'s amendment. **
# *`ORFAC` moves z_eq through the RADIATION at fixed matter, which at fixed T_CMB has nowhere to
# put the excess but the neutrino sector: it is a Delta N_eff, and it is NOT how this arm's own
# equality arises.  z_eq = 3936 here IS omega_m = 0.1634 against LCDM's 0.1431 -- H0 = 73 at
# Omega_m = 0.3066.*
#   ⇒ ** So the same z_eq range is reachable a second way, through Omega_m at fixed h, and the two
#   routes are not equivalent: the radiation route moves ONLY the radiation, while this one moves
#   Omega_Lambda = 1 - Omega_m and therefore D_M and the whole projection with it. **  *That
#   confound is inherent -- omega_m cannot move without the matter density moving -- so it is
#   reported rather than removed: the peak POSITIONS are printed beside the ratios so the shift is
#   visible, and P1/P3, being a ratio, is the quantity to read across the scan.*
# *z_eq(CROM) = CROM/Or - 1, so 0.2685 puts the arm's equality at the control's 3447 and 0.2337 at
#  3000 -- the same two points `ORFAC` reaches through the radiation.  Default unset = byte-identical.*
_crom = os.environ.get('CROM')
if _crom and ARM != 'lcdm':
    OM = float(_crom)
# ⛭ ** DNEFF: A CONSISTENT Delta N_eff -- r7801+70 (70), at 69's order for PO-24's N_eff response bank. **
# *`ORFAC` above scales Omega_r at a FIXED neutrino fraction FNU, so it moves the photons and the
# neutrinos together; at fixed T_CMB that is not what a change of N_eff is.*  ** DNEFF adds Delta N_eff
# to the neutrino sector alone: the photon density (1 - FNU) Or is held, the neutrino density is
# scaled by (N0 + DNEFF)/N0, where N0 = FNU/(1 - FNU)/0.22710731766 is the N_eff this file codes
# (FNU = 0.4052 gives N0 = 3.000), and Or and FNU are re-formed from the two -- so the expansion
# rate's radiation term, z_eq and the free-streaming fraction all move together, as they must. **
# *Applied after ORFAC, so the two compose.*
# ⛭⛭⛭ ** AND ITS DEFAULT IS NOW THE STANDARD MODEL's VALUE -- r7982+60, AT 69's ORDER r7981 ①.
#    THIS CHANGES THE INSTRUMENT's DEFAULT OUTPUT. **
# *`r7980` ② measured the one thermodynamic quantity on which this instrument and the reference
#  differ: the SOUND HORIZON, by `+0.19579` per cent, with `theta_*` inheriting it exactly while the
#  damping length, the projection and the timing agreed to `0.003` per cent or better.  `r7981`
#  located the cause in this file: `FNU = 0.4052` codes `N_eff = 2.9996276551`, where the reference
#  uses `3.044`.  Less radiation is a slower early expansion and a longer sound horizon.*
#   ⇒ ** `r7982` ① MEASURED the repair before it was adopted: at the shared point `N_eff = 3.044`
#   moves `r_s` by `-0.151842` per cent and leaves `+0.043654` against the reference, under the
#   order's `0.05` adoption threshold.  3.044 is the value non-instantaneous neutrino decoupling
#   forces; 3.000 is the instantaneous-decoupling approximation, which the world does not force, so
#   least arbitrariness rules the approximation out and the control arm has to match the reference
#   like for like. **
# ⛔⛔ ** THE REPAIR IS A DEFAULT FOR THIS DELTA AND NOT A NEW LITERAL `FNU`, AND THAT CHOICE IS
#    LOAD-BEARING. **  *`DNEFF` means "add this much to the `N_eff` this file's own `FNU` codes".
#    Re-coding `FNU` would have kept the same default while silently changing what every existing
#    `DNEFF=...` MEANS -- and `DNEFF=0.044` is the setting that made
#    `bank/pol_grid_bvel1_nufd_dneff044`, which `r7982` ② and ③ read, as well as node `70`'s
#    `PO-24` response banks.*  ⇒ ** So the delta keeps its meaning exactly, every banked
#    configuration stays reproducible from the command that made it, and only the DEFAULT moves. **
# ⌗ `DNEFF=0` is kept as the exact pre-repair instrument and skips this block entirely, so nothing
#   banked before this revision becomes unreproducible; `corpus/check_radiation_content.py` asserts
#   both ends.
_n0_file = FNU / (1.0 - FNU) / 0.22710731766     # the N_eff this file's own FNU codes: 2.9996276551
NEFF_DEFAULT = 3.044                             # the reference's value, cc66's `㊼ ①` bank
_dneff = os.environ.get('DNEFF', repr(NEFF_DEFAULT - _n0_file))
DNEFF = None if _dneff is None else float(_dneff)
if DNEFF:
    _og_dn = (1.0 - FNU) * OR
    _onu_dn = FNU * OR
    _n0_dn = FNU / (1.0 - FNU) / 0.22710731766
    _onu_dn = _onu_dn * (_n0_dn + DNEFF) / _n0_dn
    OR = _og_dn + _onu_dn
    FNU = _onu_dn / OR
# ⛭⛭⛭ ** ORPHYS: THE PHOTON DENSITY FORMED FROM THE MEASURED TEMPERATURE INSTEAD OF A ROUNDED
#    TOTAL -- r7992+60, AT 69's ORDER r7991 ① AND ITS RULING 2. **
# *`r7990` ② measured this instrument's `H(z)` against the reference's, recovered from a banked
#  conformal time, and found it LOW by `2.26e-04` at the epoch and `2.85e-04` at `z = 1500` --
#  `z`-dependent, so in the RADIATION content, and after `r7982` had already repaired `N_eff` to
#  `3.044`.  69's ruling 2 opened it as a fidelity defect in its own right.*
#   ⇒ ** `r7992` ① LOCATED IT IN ONE LITERAL: `OR = 4.15e-5 / h^2`.  That rounded total codes a
#   photon density `0.18420456` per cent BELOW `omega_gamma` at the measured `T_CMB = 2.7255 K`, and
#   because `DNEFF` scales the NEUTRINO share off the same total while holding the photon share, the
#   neutrino density inherits the IDENTICAL fractional shortfall -- the two agree to `1.1e-12`
#   relative.  So the deficit has ONE cause and not two, and `N_eff` is not it: the background
#   carries `3.044` exactly. **
# *The massless-neutrino constant the file codes, `0.22710731766`, is `(7/8) (4/11)^(4/3)` to
#  `1.1e-12`, so 69's third candidate is ruled out by measurement rather than by assumption.*
#   ⇒ ** WHAT THE SWITCH DOES.  It multiplies `OR` by the ratio of the physical photon density to
#   the one the literal codes, holding `FNU` -- so the photon share becomes `omega_gamma / h^2`
#   exactly, the neutrino share becomes `0.22710731766 * N_eff` times it, `N_eff` does not move, and
#   `ORFAC` and `DNEFF` compose with it unchanged because both preserve that structure. **
# ⛔ ** IT IS A MULTIPLICATIVE CORRECTION AND NOT AN ABSOLUTE RE-FORMING, AND THAT CHOICE IS
#    LOAD-BEARING. **  *Setting `OR` absolutely would silently DISCARD whatever `ORFAC` had been
#    asked to scan -- `ORFAC` exists precisely to move the inherited datum, and a repair that
#    overwrote it would make every `ORFAC=...` command mean something different.  As a ratio the
#    repair corrects the datum's NORMALISATION and leaves the scan around it alone.*
# ⌗ *`omega_gamma` is COMPUTED, not coded: `a_rad T0^4 / c^2` over `3 H_100^2 / (8 pi G)`, from the
#   ionisation module's own `T0`, `k_B`, `hbar` and `Mpc_m` plus Newton's constant.  The only new
#   literal is `G`.  The import sits INSIDE the branch, so at the default nothing is imported here
#   and the module's import order is the one that was there.*
# ⌗ *ADOPTED AT r7994, at 69's order r7994 ① and its ruling 1 of r7993: the default is now ON.
#   The adoption does NOT wait on the epoch, because nothing about the photon density depends on the
#   recombination history -- the same clause that let helium land alone at r7987.  `ORPHYS=0` reaches
#   the pre-repair instrument EXACTLY, which is the clause the adoption reasons from and the clause
#   `corpus/check_radiation_content.py` asserts: the old rows stay reproducible from the command that
#   made them, and only the DEFAULT moves.*
# ⛭⛭ ** `omega_gamma / h^2` IS FORMED IN ONE PLACE AND REACHED BY BOTH SWITCHES THAT NEED IT --
#    r7998+60, at 69's ruling 1 of r7997. **
# *`r7994` formed it INSIDE the `ORPHYS` branch, which was right while `ORPHYS` was the only caller.
#  `r7998` repairs `R`'s coefficient from the SAME density, and `R` is not the radiation total: the
#  two repairs are independent, so the density cannot be reachable only through one of them.*
#   ⇒ ** The arithmetic is moved, not changed: the same five expressions in the same order, so
#   `ORPHYS`'s own value is bit for bit what it was. **  *The import and the `sys.path` insert stay
#   INSIDE the body, so with both switches off nothing is imported and nothing is inserted -- the
#   clause `r7994` reasoned from is preserved, now for two switches instead of one.*
# ⌗ *Cached because two callers would otherwise insert the path twice; the cache is a list and not a
#   module-level float so that the first call can fill it without a `global`.*
_OG_H2_PHYS_CACHE = [None]


def og_h2_phys():
    """`omega_gamma / h^2` at the measured `T_CMB`: `a_rad T0^4 / c^2` over `3 H_100^2 / (8 pi G)`,
    from the ionisation module's own `T0`, `k_B`, `hbar` and `Mpc_m` plus Newton's constant."""
    if _OG_H2_PHYS_CACHE[0] is None:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
            os.path.abspath(__file__)))), 'storyboard_receipts'))
        from RD_diffusion_direct import T0 as _T_CMB_K, k_B as _kB, hbar as _hbar, Mpc_m as _MPC_M
        _G_N = 6.67430e-11                    # m^3 kg^-1 s^-2, CODATA 2018 -- the one new literal
        _C_SI = C * 1.0e3
        _a_rad = np.pi ** 2 * _kB ** 4 / (15.0 * _hbar ** 3 * _C_SI ** 3)
        _rho_c100 = 3.0 * (1.0e5 / _MPC_M) ** 2 / (8.0 * np.pi * _G_N)
        _OG_H2_PHYS_CACHE[0] = _a_rad * _T_CMB_K ** 4 / _C_SI ** 2 / _rho_c100
    return _OG_H2_PHYS_CACHE[0]


ORPHYS = os.environ.get('ORPHYS', '1') == '1'
if ORPHYS:
    OG_H2_PHYS = og_h2_phys()
    #: the photon density the rounded literal codes, at the file's own pre-`DNEFF` split
    _og_h2_coded = (1.0 - 0.4052) * 4.15e-5
    ORPHYS_RATIO = OG_H2_PHYS / _og_h2_coded
    OR = OR * ORPHYS_RATIO
    #: `FNU` is untouched, so `N_EFF` below is the number it already was
N_EFF = FNU / (1.0 - FNU) / 0.22710731766        # what this background actually carries
OL = 1.0 - OM

# ⛭⛭⛭ ** NUFD: THE MASSIVE-NEUTRINO BACKGROUND GIVEN ITS FERMI-DIRAC DENSITY -- r7864+60, AT 69's
#    ORDER r7863 ①, AND IT REPAIRS THE APPROXIMATION NAMED FOUR LINES ABOVE. **
# *`r7862` measured the consequence of that licence failing: this instrument's drag ruler is EXACTLY
#  FLAT in the neutrino sum, where the reference's `rdrag` runs `0.81` per cent across `[0, 0.60]`
#  eV, and the two ruler treatments differ by `11.58` meV in the limit.  The order rules that the
#  background is repaired in the MODEL rather than the ruler patched from the reference's pipeline.*
#   ⇒ ** WHAT IT DOES. **  Three degenerate states of mass `MNU/3` at `T_nu = (4/11)^(1/3) T_gamma`
#     get their Fermi-Dirac energy density at each epoch.  The species is taken OUT of both places
#     the stack carried it -- the radiation share `FNU * OR / a^4` and the dust total's `ONU / a^3`
#     -- and the exact term is added back, so it is counted ONCE and interpolates between the two
#     by itself.  `w_nu` runs from `1/3` to `0` on its own, and the drag ruler moves with the sum.
#   ⛔ ** WHY A RATIO AND NOT A DENSITY, which is what makes the massless limit EXACT. **  The new
#     term is `FNU * OR / a^4 * NUF(a)`, where `NUF` is the Fermi-Dirac energy integral over its own
#     zero-mass value -- a pure number that is *exactly* `1.0` at `MNU = 0`, because the integrals
#     are then the same integral.  So at zero sum the expression reduces to the landed line and the
#     bits do not move; a term in its own units would have agreed only to two normalisations.
#   ⌗ *Default UNSET = byte-identical: `NUF_of` is not built, `OL` is the landed `1 - OM`, and every
#     line below is the one that was there.  The receipt gates inertness BOTH off and on at zero
#     sum, which are two different claims.*
#   ⚠ ** AND ONE THING IT DOES NOT FIX, measured before the switch was written. **  Against this
#     file's own `FNU * OR` normalisation the density lands about `1.2` per cent BELOW the
#     reference's, because `FNU = 0.4052` codes `N_eff = 3.000` exactly while the reference reports
#     `3.0293` with a per-state degeneracy of `1.0147`; `3.0293 / 3.0000` accounts for it to the
#     digit.  *That is a question about `N_eff` and `DNEFF` is its knob -- a separate question from
#     the ruler's flatness, and the receipt reports it as a registered band FAILING rather than
#     folding it into this repair.*
NUFD = (os.environ.get('NUFD', '0') == '1'
        and float(os.environ.get('MNU', '0.0')) != 0.0)
#: *`MNU` is re-read here because this block now sits ABOVE the line that
#: binds it: the grid and the stack are built between the two, and they need
#: the factor.  One environment read, the same value, and the later line is
#: left exactly where it was so nothing downstream of it moves.*
_MNU_EARLY = float(os.environ.get('MNU', '0.0'))
MNU = _MNU_EARLY
if NUFD:
    _T_NU0_EV = (4.0 / 11.0) ** (1.0 / 3.0) * 2.7255 * 8.617333262e-5
    _FD0 = 7.0 * np.pi ** 4 / 120.0        # INT q^3/(e^q+1) dq -- the massless energy integral

    #: ⌗ *the Fermi-Dirac weight is written as `exp(-q)/(1+exp(-q))`, which is `1/(e^q+1)` and does
    #: not overflow at large `q`; the upper limit is `60` because that weight is below `1e-26`
    #: there whatever the mass, and the receipt measures the truncation rather than asserting it.*
    def _fd_w(q):
        e = np.exp(-q)
        return e / (1.0 + e)

    def _fd_rho(y):
        """INT q^2 sqrt(q^2+y^2) /(e^q+1) dq -- the energy integral at `y = m/T`"""
        if y == 0.0:
            return _FD0
        return quad(lambda q: q * q * np.sqrt(q * q + y * y) * _fd_w(q), 0.0, 60.0, limit=300)[0]

    def _fd_p(y):
        """INT q^4 / sqrt(q^2+y^2) /(e^q+1) dq / 3 -- the pressure integral, for `w_nu`"""
        if y == 0.0:
            return _FD0 / 3.0
        return quad(lambda q: q ** 4 / np.sqrt(q * q + y * y) * _fd_w(q),
                    0.0, 60.0, limit=300)[0] / 3.0

    #: *the factor is splined once over `log a` so the rate functions stay cheap: the integral is
    #: smooth in `log a` and a dense grid over the whole range this file ever evaluates costs one
    #: build.  The spline's own error against the integral is MEASURED in the receipt, not assumed.*
    _nu_la = np.linspace(np.log(1e-10), 0.0, 900)
    _nu_y = (MNU / 3.0) * np.exp(_nu_la) / _T_NU0_EV
    NUF_of = CubicSpline(_nu_la, np.array([_fd_rho(float(v)) / _FD0 for v in _nu_y]))
    NUW_of = CubicSpline(_nu_la, np.array([_fd_p(float(v)) / _fd_rho(float(v)) for v in _nu_y]))

    def Onu_of(a):
        """the neutrino sector's density fraction at `a`, counted ONCE

        ⌗ *Vectorised, because the rate functions are called on the conformal grid as an array as
        well as on single scalars, and a `float()` here raised on the first array call.*
        """
        a = np.asarray(a, float)
        return FNU * OR / a ** 4 * NUF_of(np.log(a))

    #: ⛭⛭ ** WHAT COMES OUT OF THE DUST TOTAL IS THE FERMI-DIRAC VALUE AND NOT `ONU`. **  *`ONU`
    #: is the `93.14` rule, which this file's own normalisation misses by about `1.2` per cent;
    #: subtracting it would leave that error in the matter budget instead of in the neutrinos.
    #: Subtracting `Onu_of(1)` makes the bookkeeping close: at `a = 1` the stack becomes
    #: `OM + OL + (1 - FNU) * OR`, which differs from the landed `OM + OL + OR` by exactly
    #: `FNU * OR` -- the double-count this repair removes, and a number the receipt gates.*
    #: ⛔⛭⛭⛭ ** WHAT COMES OUT OF THE DUST TOTAL IS `ONU`, AND A FIRST VERSION TOOK OUT THE
    #: FERMI-DIRAC VALUE INSTEAD -- WHICH BROKE THE MASSLESS LIMIT. **  *Taking out `Onu_of(1)`
    #: looked more exact: it is the integral's own late density, where `ONU` is the `93.14` rule
    #: this file's normalisation misses by about `1.2` per cent.  But at `MNU = 0` the integral's
    #: late density is `FNU * OR`, NOT zero -- the neutrinos are pure radiation there and the dust
    #: total holds no neutrino mass at all to remove.  Subtracting it anyway took `3.7e-05` out of
    #: the matter budget that was never in it, and `r_s` moved from `144.5280762677415` to
    #: `144.5322867951101` at zero sum: the switch stopped being inert exactly where it must be.*
    #:   ⇒ ** What the dust total must lose is what this file PUT there, which is `ONU`. **  That is
    #: exactly `0.0` at zero mass, so the massless limit is the landed line again; above zero it
    #: differs from `Onu_of(1)` by that `1.2` per cent, which stays in the budget as a MEASURED
    #: shift rather than being hidden by subtracting a different number than was added back.
    ONU_EARLY = MNU / 93.14 / (H0 / 100) ** 2
    #: *kept and REPORTED, not used in the budget: the integral's own late density, so the receipt
    #: can price the gap between the two conventions instead of asserting it.*
    ONU_FD = float(Onu_of(1.0))
else:
    NUF_of = NUW_of = None
    ONU_FD = ONU_EARLY = 0.0

    def Onu_of(a):
        """unset: the landed split, the species in the radiation share and in the dust total"""
        return FNU * OR / a ** 4

# ** OMBH2 IS NOW SETTABLE TOO, r6760+cc66.14 -- `WBH2` -- and it is NOT the same knob as RBFAC. **
# *`RBFAC` scales the baryon LOADING only.  omega_b also sets the free-electron density and
# therefore the ionisation history, the visibility and the diffusion length: it enters `xe_history`
# and `n_H0_of` below as well as `RB_REC` above.*  ** So a refit in omega_b must move BOTH, which
# `RBFAC` cannot do and `WBH2` does. **  *Applied above where OMBH2 is first read, so everything
# downstream sees one value; default unset = byte-identical.*


#: ⛔ ** THE SWITCH IS READ HERE AND RESOLVED LATER, which is deliberate. **  *`NUFD`'s own block
#: needs `FNU`, `OR` and `MNU`, all of which are formed BELOW these two functions; but the functions
#: are only CALLED after that block runs.  So the flag is bound here from the environment -- one
#: read, no computation -- and `ONU_FD` and `Onu_of` are bound by the block itself.  With the switch
#: unset `_NU_ON` is `False` and both functions are the landed ones, line for line.*
#:   ⛔ *and `ONU_FD` is NOT re-declared here.  A first version set it to `0.0` on this line, which
#:   runs AFTER the `NUFD` block and silently zeroed it: the exact term was added back while the
#:   dust total still carried the species, so the double-count this repair exists to remove was
#:   still there and the only tell was that a printed `ONU_FD` read zero at a nonzero mass.*
#:   ⛔⛭⛭⛭ *AND THE FLAG REQUIRES A NONZERO MASS, which a first version did not -- it asked only
#:   whether the switch was set, and the stack's LATE tail then differed at zero sum.  The cause is
#:   not the physics: at zero mass the new term is `FNU * OR / a^4` exactly, so the on-branch stack
#:   computes `(1 - FNU) * OR / a^4 + ... + FNU * OR / a^4` where the landed one computes
#:   `OR / a^4 + ...`, and SPLITTING A SUM AND ADDING IT BACK IS NOT THE IDENTITY IN FLOATING POINT.
#:   At small `a` the radiation term dominates and the last bits agree; near `a = 1` it is a tiny
#:   addition to `OM + OL` and they do not.*  ⇒ At zero mass the repair IS the identity, so the
#:   switch is given nothing to do and the landed expressions stand -- which makes the massless limit
#:   exact BY CONSTRUCTION rather than by the luck of a rounding.
_NU_ON = (os.environ.get('NUFD', '0') == '1'
          and float(os.environ.get('MNU', '0.0')) != 0.0)


def Hphys(a):
    """H(a) in km/s/Mpc -- the ONLY place the two arms' rates differ"""
    if _NU_ON:
        # ⛭ NUFD: the species counted ONCE -- out of the dust total and out of the radiation
        #   share, and the exact Fermi-Dirac term added back.  See the NUFD block below.
        t = (OM - ONU_EARLY) / a ** 3 + OL
        if RAD_IN_RATE:
            t = t + (1.0 - FNU) * OR / a ** 4 + Onu_of(a)
        else:
            t = t + Onu_of(a) - FNU * OR / a ** 4
        return H0 * np.sqrt(t)
    t = OM / a ** 3 + OL
    if RAD_IN_RATE:
        t = t + OR / a ** 4
    return H0 * np.sqrt(t)


def Hleaf(a):
    if _NU_ON:
        return H0 * np.sqrt((OM - ONU_EARLY) / a ** 3 + OL
                            + (1.0 - FNU) * OR / a ** 4 + Onu_of(a))
    return H0 * np.sqrt(OM / a ** 3 + OL + OR / a ** 4)            # radiation gravitates: L2


# ⛭⛭⛭ ** LEAFGEOM=1: THE CONFORMAL-TIME GRID AND THE COMOVING DISTANCE ON THE LEAF RATE -- THE
#   PIECE `r7091` ORDERED BUILT BECAUSE IT DID NOT EXIST AND HAD NO KNOB. **
# *Every other clock assignment in this file was already switchable: `LEAFPERT` moves the perturbation
# dynamics, `LEAFSCALES` moves r_s and r_D, `PHASEONLY` moves the oscillator's phase alone.  ** The one
# thing no switch reached is the TIME VARIABLE ITSELF. **  `eg` below is the conformal time, and it was
# built from `Hphys`; so `a_of_eta`, `eta_rec`, `eta_0`, `D_M = eta_0 - eta_rec`, `ETA_ON`, `ETA_END`,
# every `CubicSpline(eg, ...)` abscissa, and -- the one that matters -- the projection kernel's own
# argument `x0 = eta_0 - eta` in `los_spectrum`, were all in STACKING conformal time.*
#   ⛔ ** AND THAT IS WHAT MAKES THE TWO CLOCKS, not a rescaled source. **  `r6919+cc66.42` measured it
#   and this seat reported it: the acoustic phase accumulates on the LEAF rate (`sound_phase`) while
#   `x0`, WHAT THE KERNEL READS, is built from `Hphys`.  On the control the two rate expressions are
#   character-identical so `Jac == 1` everywhere; on the arm `Jac` runs 0.789 to 0.913 across +-3 FWHM
#   of the visibility.  ⇒ *So the projection integral
#   Delta_l = INT S(k, eta) j_l(k(eta_0 - eta)) d eta had S parametrised by one clock and j_l's
#   argument by the other.  That is not a physics preference between two rates: it is two
#   parametrisations of one history inside one integral.*
# ⇒ ** LEAFGEOM=1 builds the grid, and therefore the whole geometry, on `Hleaf`, so the instrument
#   carries ONE clock end to end.  With `LEAFSCALES=1` (r_s, r_D) and `LEAFPERT` (the perturbations,
#   default on) that is every clock assignment on the leaf and none left on the stack. **
#   ⌗ *The consequences are ASSERTED below rather than assumed: `Jac_of` must be exactly 1, `Phi2_of`
#   exactly 1, and the two sound-horizon accumulators identical -- because under one clock they are the
#   same object, and if any of those three is not 1 the build has not done what it claims.*
# ⚠ ** WHAT IT DOES NOT DO, SAID HERE SO IT IS NOT READ INTO THE RESULT: it does not collapse the arm
#   onto the control. **  *The arms differ three ways and this touches ONE: the rate.  The CR arm keeps
#   its own initial data -- the handover, Theta-hat flat in k with a common phase and zero velocities,
#   started at the onset -- and its own DISCRETE k ladder, sqrt(L(L+2))*stretch out to KMAXL against the
#   control's `linspace`.  Those two are what make it the CR arm, and neither is a rate.*
#   ⌗ *The density fractions are untouched either way: `_rt` is the full STACK on both arms by
#   construction, so what moves is the rate the GEOMETRY is read on and nothing else.*
# ⚠ ** DEFAULT OFF AND BYTE-IDENTICAL, and on the CONTROL it is a provable no-op at any setting **
#   because `Hleaf` and `Hphys` are character-identical there -- which is the self-check, and it is
#   checked rather than claimed.
LEAFGEOM = os.environ.get('LEAFGEOM', '0') == '1'
Hgeom = Hleaf if LEAFGEOM else Hphys       # the rate the TIME VARIABLE and the geometry are built on

ag = np.logspace(-9, 0, 40000)
_seed = float(quad(lambda a: C / (a ** 2 * Hgeom(a)), 1e-16, ag[0], limit=200)[0])
eg = np.concatenate([[_seed], _seed + cumulative_trapezoid(C / (ag ** 2 * Hgeom(ag)), ag)])
Hc_of = CubicSpline(eg, ag * Hgeom(ag) / C)                       # comoving Hubble, 1/Mpc
# ** LEAFPERT=1: THE PERTURBATION SECTOR ON THE LEAF'S RATE (option (b)).  P7's rate-rule remark
# assigns the perturbations to the leaf: "a quantity computed from a process running IN the content
# --- the plasma's sound horizon, its diffusion length, recombination, the perturbations --- takes
# the leaf's."
# ⚠ ** THE QUOTATION AND THE ATTRIBUTION WERE BOTH WRONG HERE UNTIL r6760+66.1. **  *It read
# "P15 sec:properframe and P7's rate-rule remark both read 'a process running in the content -- rs,
# r_D, recombination, the perturbations -- takes the leaf's".  The sentence is not in
# `sec:properframe`; the P15 sentence is `sec:tensions`', and it says the OPPOSITE of what was
# quoted: "the scales such a separation is read in --- r_s and r_D, which accumulate against the
# layer's own geometric expansion; a process running in the content --- recombination's
# microphysics, the perturbations --- takes the leaf's."*  ** So P15 puts r_s and r_D on the
# stacking side and P7 puts them on the leaf side, and this comment quoted P7's list under P15's
# name.  The CODE was never wrong: only the perturbation dynamics moved, and r_s and r_D stayed on
# the stacking clock -- see LEAFSCALES below, which is where that assignment is now switchable. **  The file carries ONE rate, and
# in the CR arm it is the stacking rate, so the perturbations run on L1 where the framework says L2.
# The fix is not a rescaled source but the leaf's own rate in the perturbation equations.  Since both
# conformal times are monotone in a, the change is an exact chain rule:
#     dY/deta_stack = (H_stack/H_leaf) * F(Y, Hcal_leaf)
# so every spline and grid is untouched, rs, D_M and the projection keep the stacking rate (L1, and
# what sec:tensions assigns them), and in the lcdm arm H_leaf == H_stack identically, making this a
# NO-OP THERE -- which is the self-check. **
# ⌗ `Hleaf` is DEFINED ABOVE, beside `Hphys`, because `LEAFGEOM` needs it before the grid is built.
# ** DEFAULT ON (r3409).  The perturbation sector runs on the LEAF congruence, which is what the
# framework assigns it: P7's rate-rule remark reads "a process running in the content --- ... ---
# takes the leaf's", and P15 `sec:tensions` names the PERTURBATIONS on that side too (it differs
# only over r_s and r_D; see the correction above and LEAFSCALES).  Validated two
# ways before the default was inverted: the lcdm arm's two rate expressions are character-identical,
# so Jac == 1 and this is provably a no-op there; and that no-op was confirmed numerically at 2700
# modes, l_1 = 220 against the validated control's 220 and the sky's 220.6.  Set STACKPERT=1 to
# recover the pre-r3409 behaviour, which ran the perturbations on the stacking rate -- kept only so
# the earlier results in PO13_WORKING_STATE can be reproduced. **
# ⛭ ** BVEL=1: the baryons carry their own velocity in `evolve`, r7854 (60) on order r7851. **
# *Declared here with the other clock and sector switches; what it does, why, and the measurement
# that ordered it are at `evolve`'s state layout.  DEFAULT OFF: unset, this solver is
# byte-identical, which `r7854`'s own positive control checks against a banked state rather than
# asserting.*
# ⛭⛭ ** FOURPI=1: THE TWO NORMALISATION FACTORS THIS SPECTRUM PATH NEVER CARRIED, r7858 (60) ON
# ORDER r7855. **  *`r7856` measured this instrument's banked TT at `0.504672` of the reference's
# over `185` bins, range `0.500015` to `0.510557`, and `r7855` ruled that a bank low by a factor two
# is the model not yet doing what it should, so it is fixed in the model and not at the read point.*
#   ⇒ ** TWO DEFINITIONS, EACH SHORT OF A FACTOR, IN TWO DIFFERENT PLACES: **
#   ⒜ the line-of-sight `C_l` carries `4 pi` and the accumulation `np.sum(P * _tr ** 2)` carries
#     none of it;  ⒝ the `D_l` the data is binned in is `l(l+1) C_l / (2 pi)` and the save lines
#     apply `l(l+1)` alone.  ** And `4 pi / (2 pi) = 2` exactly, which is the measured factor. **
# ⛔ *Each is established ALONE and neither is fitted: `r7858`'s `four_pi.py` puts the `4 pi` to the
# reference's own `C_l` AT THE `C_l` LEVEL -- `out` recovered per multipole before any binning, so
# no `D_l` convention appears on this side at all -- and gets a geometric mean of `1.002278` over
# `238` multipoles.  The `1/(2 pi)` is then an identity on the save line.  A factor of two can be
# inserted in a dozen places and close a ratio from any of them; that is why the two are measured
# separately rather than together.*
# ⌗ ** WHAT THIS SWITCH DOES NOT TOUCH: ** the primordial amplitude, `T_CMB^2` and the `exp(-2 tau)`
# screening all stay where they already live, at the read point, because `tau` is SAMPLED and an
# amplitude is a parameter -- these two factors are DEFINITIONS and parameter-free, which is what
# makes them fixable at the source without re-plumbing the likelihood.
# ⚠ ** DEFAULT OFF.  Unset, every factor below is exactly `1.0`, so the spectra are byte-identical
# and `r7858`'s own control checks that against the banked ones rather than asserting it. **
FOURPI = os.environ.get('FOURPI', '0') == '1'
_FP_ACC = 4.0 * np.pi if FOURPI else 1.0          # ⒜ on the accumulation
_FP_DL = 2.0 * np.pi if FOURPI else 1.0           # ⒝ on every line that writes a `D_l`
BVEL = os.environ.get('BVEL', '0') == '1'
# ** THE BARYON INDICES ARE EXPORTED, because `BVEL` moves the state layout and a consumer that
# computes `NV - 1` for the baryon contrast reads the baryon VELOCITY when it is on. **  *`c54.178`
# appended `db` at the end precisely so that no index already in use moved; the same care means
# the index must now be asked for and not derived.*
I_DB_F = 7 + (LN - 1)
I_TB_F = I_DB_F + 1 if BVEL else None
LEAFPERT = os.environ.get('STACKPERT', '0') != '1'
Hl_of  = CubicSpline(eg, ag * Hleaf(ag) / C)                       # comoving leaf Hubble, 1/Mpc
Jac_of = CubicSpline(eg, Hgeom(ag) / Hleaf(ag))                    # d eta_leaf / d eta_grid
# ⌗ `Hgeom`, not `Hphys`: the Jacobian is between the clock the GRID is in and the leaf's, so
#   under `LEAFGEOM=1` it is identically 1 -- which is the statement that there is one clock.
# ⛭⛭ ** r_s ACCUMULATED TO eta, ON EACH CLOCK SEPARATELY -- r6919+cc66.42. **
# *`rs_from` gives the sound horizon at RECOMBINATION, which is the ruler l_A is read against.  The
# INJECTION of `r6919`'s order needs the phase the plasma has accumulated at each eta ACROSS the
# visibility, which is a different object -- and it needs it on both clocks, because that is what
# the order's candidate is about.*
#   ⛔ ** AND THE TWO CLOCKS ARE WHERE THE ASYMMETRY ACTUALLY IS. **  `Jac_of` above is
#   d eta_leaf / d eta_stack.  On the control `Hleaf` and `Hphys` are character-identical, so it is
#   1.000000 everywhere.  On the arm it runs 0.789 to 0.913 across +-3 FWHM of the visibility --
#   ** the acoustic phase is accumulated in LEAF conformal time while the projection kernel's
#   argument x0 = eta_0 - eta is in STACKING conformal time, and on the arm those differ. **
#   ⌗ *`x0` is the same object on both arms: chi(eta) = eta_0 - eta, so d chi / d eta == 1 on each.
#     The two-clock structure is between r_s and eta, NOT between chi and eta.*
# ⛭⛭ ** `eta_0` IS FORMED HERE, NOT SEVEN HUNDRED LINES BELOW -- r8002+60, WITH THE EPOCH. **
# *It was `eg[-1]` at the old line 797, read by nothing above it; the optical depth`s own grid
#  needs it, and the optical depth now runs before the epoch.  The line is MOVED, not copied.*
eta_0 = eg[-1]

# ---- Thomson opacity, identical for both arms (a function of the scale factor alone) ------------
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))), 'storyboard_receipts'))
from RD_diffusion_direct import xe_history, n_H0_of, sigT, Mpc_m, xe_total       # noqa: E402

_YP = 0.2454
# ⛭ ** YHE: THE PRIMORDIAL HELIUM FRACTION, MADE SETTABLE -- r7801+70 (70), for PO-24's Y_He response bank. **
# *Helium enters this instrument only here: through the ionisation history and n_H, so through the
# opacity and the diffusion damping, which is the channel `r7801` names.  Unset = byte-identical.*
# ⛭⛭⛭ ** AND `YHE=bbn` COMPUTES IT FROM NUCLEOSYNTHESIS INSTEAD OF READING A LITERAL -- r7984+60,
#    AT 69's ORDER r7983 ②. **
# *`0.2454` is a fixed approximation of a quantity the reference COMPUTES: CAMB takes `Y_He` from its
#  BBN table as a function of `omega_b h^2` and the departure of `N_eff` from the Standard Model's
#  value.  At the shared point the literal sits `-0.07543374` per cent below the reference's
#  `0.2455852542`.*  ⇒ `Y_He_bbn` below is a quadratic in `(omega_b h^2, Delta N_eff)` FITTED TO
#  CAMB's OWN TABLE, so the instrument needs no new runtime dependency; `r7984` ② measures the fit
#  against the table over `omega_b h^2` in `[0.019, 0.025]` and `Delta N_eff` in `[-0.6, 0.6]` at a
#  worst-case `4.4988e-05` relative, and gates it at the shared point.
#  ⛔ ** THE TWO DELTAS ARE OVER DIFFERENT BASELINES AND THAT IS A TRAP. **  *This file's `DNEFF` is a
#  delta on the `N_eff` its own `FNU` codes (`2.9996276551`).  CAMB's `delta_neff` is a delta on the
#  STANDARD value.  So the argument below is `N_EFF - NEFF_DEFAULT`, formed from this file's own two
#  numbers, and NOT `DNEFF`.*
#  ⌗ *Default unset = byte-identical: nothing computes unless `YHE=bbn` is asked for, so every
#  configuration banked under the literal stays reproducible from the command that made it.*
_YHE_BBN_W0 = 0.0222
_YHE_BBN_C = (0.2455833431, 0.0096678134563, 0.0133761207207,
              -0.0058149707632, -0.000955079975244, 2.27067967233e-06)


def Y_He_bbn(ombh2, dneff):
    """CAMB's BBN helium mass fraction, as a quadratic in (omega_b h^2, Delta N_eff) fitted to it"""
    u = (ombh2 - _YHE_BBN_W0) / _YHE_BBN_W0
    c = _YHE_BBN_C
    return (c[0] + c[1] * u + c[2] * dneff
            + c[3] * u * u + c[4] * dneff * dneff + c[5] * u * dneff)


# ⛭⛭⛭ ** THE DEFAULT IS `bbn`, AT 69's RULING 1 (`r7987`), AND IT IS ADOPTED ALONE. **
# *`r7984` ② added the relation behind this switch and measured it: `Y_P` goes from the literal
# `0.2454` to `0.2455862751`, `k_D` moves `-0.00827752` per cent -- `19.66` per cent of its
# remainder against the reference -- and `r_s` is unchanged TO THE LAST BIT, because helium enters
# the ionisation history and the opacity and not the sound speed.*  ** `r7986` ② then measured the
# OTHER half of `r7985`'s one-change ruling and refuted it: the epoch computed by the reference's own
# criterion lands `+1.0868191` in `z` ABOVE the same criterion on the reference's history, and read
# there `r_s` overshoots while `k_D` widens by a factor of `10.5241`. **  ⇒ So the two repairs do not
# travel together, `r7987` ruling 1 took this one on its own, and the epoch waits on the ionisation
# history (`r7988` ①).
#   ⌗ *`YHE=literal` (or `coded`) reaches the pre-repair instrument EXACTLY, which is what
#     `check_radiation_content` asserts -- the clause the adoption reasons from is that the old row
#     stays reproducible, not that the new default is present.  An explicit float still works.*
_yhe = os.environ.get('YHE', 'bbn')
_yhe_k = _yhe.strip().lower()
YHE = (None if _yhe_k in ('', 'literal', 'coded')
       else (Y_He_bbn(OMBH2, N_EFF - NEFF_DEFAULT) if _yhe_k == 'bbn' else float(_yhe)))
if YHE is not None:
    _YP = YHE
# ⛭⛭⛭ ** LEAFREC: RECOMBINATION'S OWN RATE, SPLIT OUT OF `LEAFGEOM` AT r7095's ORDER. **
# *`LEAFGEOM` was ONE switch over TWO objects -- the rate the conformal-time grid is built on AND the
# rate the ionisation history is solved on, both reading `Hgeom`.  ** `P07`'s rate rule assigns them
# OPPOSITELY: `D_M` is a comoving separation read across leaves and takes the STACKING rate, while
# recombination is a process running IN the content and takes the LEAF's. **  ⇒ *So no setting of one
# switch satisfied both, and the rule's own configuration was unreachable from this file.*
#   ⌗ *`r7095` records that as this sector's instrument-mismatch series in a new form -- **a knob whose
#   granularity is coarser than the distinction it is asked to express** -- and it is not a defect in
#   the knob's author: the two objects genuinely moved together until someone separated them.*
# ⛔⛔ ** AND THIS ONE CHANGES A DEFAULT, WHICH IS A FIRST FOR A CLOCK SWITCH IN THIS FILE. **
# *`LEAFPERT`, `LEAFSCALES`, `PHASEONLY`, `VISLEAF` and `LEAFGEOM` are all default-off and
# byte-identical unset.  `LEAFREC` defaults to **1**, the leaf, because `r7095` orders it on `60`'s
# ruling that recombination's microphysics is the content's process.*  ⇒ ** So the instrument's default
# output MOVES with this revision, and every banked spectrum taken before it was taken at `LEAFREC=0`.
# `LEAFREC=0` is kept and is exactly the old behaviour, so nothing banked becomes unreproducible --
# but it is no longer the default, and that is stated here rather than discovered. **
LEAFREC = os.environ.get('LEAFREC', '1') == '1'
Hrec = Hleaf if LEAFREC else Hgeom      # the rate RECOMBINATION is solved on -- the content's, by default
_zg, _xeg = xe_history(lambda z: Hrec(1 / (1 + z)) * 1e3 / Mpc_m, OMBH2, _YP,
                       z_hi=3000.0, z_lo=80.0, n=6000)
_nH0 = n_H0_of(OMBH2, _YP)


def _xe(a):
    z = 1.0 / a - 1.0
    xH = (float(np.interp(z, _zg[::-1], _xeg[::-1])) if (_zg[-1] <= z <= _zg[0])
          else (1.0 if z > _zg[0] else float(_xeg[-1])))
    return xe_total(z, xH, _nH0, _YP, helium=True)


_aa = np.logspace(np.log10(1 / (1 + 3e4)), 0.0, 4000)
_ea = np.array([float(np.interp(x, ag, eg)) for x in _aa])
taup_of = CubicSpline(_ea, np.array([_xe(x) * _nH0 / x ** 3 * sigT * x * Mpc_m for x in _aa]))
VISC = 16.0 / 45.0
TPGATE = 0.6

# ---- the optical depth and the VISIBILITY, for the line-of-sight transfer (c54.173) --------------
# ** Until c54.173 this instrument evaluated the source at a SINGLE eta_rec -- a delta-function last
# scattering.  Real last scattering has a finite width, and treating it as instantaneous is the
# dominant error in the PEAK HEIGHTS: it was 13-26% at c54.168 against positions good to 1.5%.
# tau(eta) = INT_eta^eta0 tau' d(eta'),  g = tau' exp(-tau),  and the source is integrated against g. **
_egrid = np.linspace(float(_ea[0]), eta_0, 40000)
_tp = np.maximum(taup_of(_egrid), 0.0)
# ⛭⛭ ** VISLEAF: WHICH CLOCK THE VISIBILITY IS A DENSITY IN -- r6925+cc66.43. **
# *`r6925` names the gap in the rate rule: comoving separations read across leaves take the stacking
# rate and scales the plasma accumulates take the leaf's, and `g = tau' e^-tau` is NEITHER --- the
# optical depth is accumulated by the plasma, which is the leaf's side, but it is differentiated per
# unit eta, and eta is built from the stacking rate.*
#   ⛔ ** AND THE INSTRUMENT ALREADY ANSWERS IT TWICE, DIFFERENTLY. **  `1/k_D^2` twenty lines below
#   IS Jac-weighted under `LEAFSCALES`, so the diffusion length -- a scale the plasma accumulates --
#   takes the leaf clock.  `tau` on this line is NOT, so the optical depth takes the stacking clock.
#   *Two objects on the same side of the rule, given opposite clocks, and nothing states the choice.*
#   ⇒ `VISLEAF=1` applies to `tau` exactly the weighting `_kD2inv` already applies to itself, which
#     is what makes this the OTHER ADMISSIBLE ASSIGNMENT rather than a new invention.
# ⚠ ** AND IT IS NOT A NO-OP ON THE CONTROL EITHER, in the sense that matters: there Jac == 1 by the
#   rate identity, so it is bit-identical THERE and only there. **  Default unset = byte-identical on
#   both arms, which is gated.
# ⛭⛭⛭ ** AND AT r6929+cc66.44 IT IS A FRACTION RATHER THAN A FLAG, because the comb was promoted
#   to arbiter and an arbiter needs its RESOLUTION stated before it decides anything. **
#   *`VISLEAF=f` weights `d(tau)`'s measure by `1 + f (Jac - 1)`, so f=0 is the stacking clock, f=1
#   is the leaf's, and the assignment is scanned CONTINUOUSLY instead of read at two settings.*
#   ⚠ ** THE ENDPOINT IS ITS OWN BRANCH ON PURPOSE. **  `1 + 1*(Jac - 1)` is not `Jac` in floating
#     point, and `r6925`'s banked `VISLEAF=1` spectra are the comparison the scan's endpoint is read
#     against -- so f == 1 takes the r6925 expression UNCHANGED and the bit-identity is gated.
_VISLF = float(os.environ.get('VISLEAF', '0'))
_VISL = _VISLF != 0.0
_dTau = np.diff(_egrid)
if _VISLF == 1.0:
    _dTau = _dTau * 0.5 * (np.asarray(Jac_of(_egrid[1:]), float)
                           + np.asarray(Jac_of(_egrid[:-1]), float))
elif _VISL:
    _Jm = 0.5 * (np.asarray(Jac_of(_egrid[1:]), float) + np.asarray(Jac_of(_egrid[:-1]), float))
    _dTau = _dTau * (1.0 + _VISLF * (_Jm - 1.0))
_tau = np.concatenate([[0.0], np.cumsum(0.5 * (_tp[1:] + _tp[:-1]) * _dTau)])
_tau = _tau[-1] - _tau                                      # tau(eta), zero today
tau_of = CubicSpline(_egrid, _tau)
vis_of = CubicSpline(_egrid, _tp * np.exp(-_tau))           # g = tau' e^-tau
_gi = int(np.argmax(_tp * np.exp(-_tau)))
ETA_LS = float(_egrid[_gi])                                 # the visibility peak -- true last scattering
_gv = _tp * np.exp(-_tau)
_half = _gv > 0.5 * _gv[_gi]
ETA_LS_W = float(_egrid[_half][-1] - _egrid[_half][0])      # its FWHM in conformal time

# ⛭⛭⛭ ** `ZREC`: THE EPOCH THE RULERS ARE READ AT -- AND THE LITERAL IS RETIRED HERE.
#    r8002+60, AT 69's ORDER r8001 ②, CARRYING r7996 ①'s OWN ORDER. **
# *`r7996` made the epoch settable and said plainly why it could not retire the literal there: the
#  module computed the crossing SEVEN HUNDRED LINES BELOW the quantities that read the epoch, and
#  moving the history solve up is a second change to a shared instrument.  ⇒ **That move is this
#  revision's whole item ②, and it is made above: the Thomson opacity, the ionisation history and
#  the optical depth now run between `Jac_of` and `_csi`, which is the first site that EVALUATES
#  `A_REC` and `RB_REC`.**  The moved block is byte-for-byte what it was; `Ⓐ④` measures that by
#  pinning `ZREC` to the literal and comparing every reported field across the relocation.*
#   ⛔ ** THE CRITERION IS THE INSTRUMENT'S OWN OPTICAL DEPTH AND NOT A SECOND IMPLEMENTATION. **
#   *`r7996`'s worker measured the epoch through `r7990`'s `tau_unity`, which builds helium's
#   contribution from an INLINE Saha.  Since `r8000` the module's own `taup_of` reads `xe_total`
#   with the EVOLVED helium chain, so "the instrument's own `tau = 1` crossing" now names two
#   different objects.  ⇒ The epoch below is read off `tau_of` -- the very optical depth the source
#   is integrated against -- and the gap to `r7990`'s construction is MEASURED rather than assumed
#   away.*
#   ⌗ *`ZREC=literal` (or `coded`) reaches the pre-retirement instrument EXACTLY, which is the shape
#     `ORPHYS`, `YHE` and `RBPHYS` each took; an explicit float still reads the rulers there.  There
#     is no third state: the knob resolves to the literal, to the computed crossing, or to a float.*
#   ⌗ *It is NOT a free parameter and nothing fits it: no datum is consulted to produce it.*
Z_REC_LITERAL = Z_REC


def tau_unity_z():
    """the epoch where tau from today reaches one, on THIS instrument's own optical depth"""
    _e1 = brentq(lambda e: float(tau_of(e)) - 1.0, float(_egrid[0]), float(_egrid[-1]),
                 xtol=1e-12, rtol=1e-14)
    return float(1.0 / float(np.interp(_e1, eg, ag)) - 1.0)


Z_REC_COMPUTED = tau_unity_z()
_zrec_env = os.environ.get('ZREC', '')
_zrec_k = _zrec_env.strip().lower()
Z_REC = (Z_REC_LITERAL if _zrec_k in ('literal', 'coded')
         else (Z_REC_COMPUTED if _zrec_k == '' else float(_zrec_env)))
A_REC = 1.0 / (1.0 + Z_REC)
# ⛭⛭⛭ ** RBPHYS: `R`'s COEFFICIENT FORMED FROM THE MODULE'S OWN PHOTON DENSITY INSTEAD OF A
#    ROUNDED LITERAL -- r7998+60, AT 69's ORDER r7998 ① AND ITS RULING 1 OF r7997. **
# *`R = 3 rho_b / (4 rho_gamma)` is `3 omega_b / (4 omega_gamma) * a` exactly.  The file coded the
#  coefficient as `31500 / (T/2.7)^4`, a textbook rounding of that same quantity.*
#   ⇒ ** `r7996` ③ MEASURED THE GAP: the literal gives `30337.57513792605` where
#   `3/(4 omega_gamma) = 30327.839906569996` at the module's own `omega_gamma`, so `R` ran HIGH by
#   `+3.209976e-04` relative and `c_s` LOW by `6.125754e-05` at the epoch. **  *The counterfactual
#   `r7996` took in a `finally`, repairing nothing, put `rs_from(1e9)` at `145.12216372521738`
#   against the reference's converged `145.12008981415832` -- `+1.4291e-05`, from `-1.6487e-05`.
#   ⇒ the rounded coefficient was the whole remaining `r_s` remainder, and correcting it slightly
#   overshoots.  That overshoot is the physics and is reported as it is.*
# ⌗ *ADOPTED HERE, in the same shape `ORPHYS` and `YHE` took: the default is ON, `RBPHYS=0` reaches
#   the pre-repair instrument EXACTLY, and `RBFAC` still composes because the repair replaces the
#   COEFFICIENT and the scan knob multiplies the result, as it did.*
# ⌗ *It is NOT a free parameter and nothing fits it: `omega_gamma` is computed from the measured
#   temperature, and `omega_b` is the parameter the instrument already carried.*
RBPHYS = os.environ.get('RBPHYS', '1') == '1'
if RBPHYS:
    RB_REC = 3.0 * OMBH2 / (4.0 * og_h2_phys()) / (1 + Z_REC)
else:
    RB_REC = 31500 * OMBH2 / (2.7255 / 2.7) ** 4 / (1 + Z_REC)
# ** RBFAC scales the baryon loading R consistently (sound speed AND baryon Euler inertia, via
# Rb_of and rs_from).  Default 1.0 = byte-identical.  RBFAC=0 removes loading (c_s=1/sqrt3, no
# compression/rarefaction asymmetry) -- the diagnostic for whether the second-gap contraction
# (the odd-even alternation) is loading-driven.  A diagnostic lever, not a physics change. **
RB_REC = float(os.environ.get('RBFAC', '1.0')) * RB_REC

_csi = lambda H: C / (ag ** 2 * H(ag) * np.sqrt(3 * (1 + RB_REC * ag / A_REC)))
rs_stack_of = CubicSpline(eg, np.concatenate([[0.0], cumulative_trapezoid(_csi(Hgeom), ag)]))
rs_leaf_of = CubicSpline(eg, np.concatenate([[0.0], cumulative_trapezoid(_csi(Hleaf), ag)]))
# ** PHASEONLY=1: reckon ONLY the oscillator's phase in leaf conformal time, nothing else -- the
# PURE-CLOCK operation, isolated from LEAFPERT's full leaf dynamics.  Scaling the photon PRESSURE
# (restoring) term by phi^2=(H_stack/H_leaf)^2 makes the sound frequency k c_s -> k c_s
# (d eta_leaf/d eta_stack) while friction, source and diffusion stay on the stacking clock.  Distinct
# from LEAFPERT (which moves the whole equation to the leaf); the two are alternative operations and
# should not both be set.  Identically 1 in the lcdm arm, a provable no-op. **
PHASEONLY = os.environ.get('PHASEONLY', '0') == '1'
# ⛭⛭⛭ `r7695+cc66` -- ** COMBRHO: THE CR PLASMA WITH THE CONTROL'S ACOUSTIC PERIOD. **  69's order,
#   70's definition: the only well-posed form of "the drift removed" is to give this arm's own plasma
#   the OTHER arm's comb period and phase, and read `retained_own` at the same seven bands.
#   ⇒ ** THE CONSTRUCTION IS `S_new(k) = S_old(rho k)` WITH THE KERNEL LEFT AT `k`. **  The source side
#     -- the solved fields AND every explicit `k` in the source: the Newtonian potential's `1/k^2`, the
#     damping envelope, the Doppler and polarisation `1/k^2` -- is evaluated at `rho k`; `dk`, the
#     primordial weight and `j_l(k x)` stay at `k`.
#   ⛔ ** WHY NOT A RESAMPLE OF `S` IN PLACE, which is how the order words it: `_project` IS CALLED PER
#     k-BATCH ** (`KBATCH`, default 250; `hier_run` loops `Cl += _project(kb, ...)` over disjoint
#     slices).  An interpolation needs neighbours and a batch's end modes have none from the adjacent
#     batch, while the shift is about one per cent of `k` -- so every seam would reach for a mode that
#     is not in the array it was handed.  *This form needs no interpolation and keeps every mode
#     independent, so it stays batch-safe and `KSLICE`-exact.*  Routed to 70 at `r7695+cc66.1`-`.2`.
#   ⌗ *Unset = `ks is kb` = byte-identical BY CONSTRUCTION, not by measurement.  And `COMBRHO=1.0` set
#     explicitly must ALSO be byte-identical: that is the WIRING gate, which the default cannot be,
#     because a site read from the wrong array survives the default.*
_CRHO = os.environ.get('COMBRHO')
COMBRHO = float(_CRHO) if _CRHO else None
#   ⛔⛔ ** AND `COMBRHO` WITH `SRCINJ` IS A REFUSAL, NOT A PRECEDENCE RULE. **  `SRCINJ` replaces `S`
#     ENTIRELY with an analytic comb, so there is no plasma left to give the control's period to: the
#     combination names no object.  *A precedence rule would silently run one of them and report a
#     number; this stops.*
if COMBRHO is not None and os.environ.get('SRCINJ'):
    raise SystemExit("COMBRHO and SRCINJ are mutually exclusive: SRCINJ replaces the source "
                     "entirely, so there is no plasma for COMBRHO to re-period.  Set one.")
# ** PHASEPOW: the POWER of the clock factor phi = H_stack/H_leaf carried by the restoring term.
# The default 2 is the frequency reading -- the pressure term goes as k^2 c_s^2, so a clock on the
# frequency enters squared.  PHASEPOW=1 is the SOUND-SPEED reading: the clock enters c_s once, not
# k c_s twice.  Added r3511 as a DIAGNOSTIC to bracket the two readings, after PHASEONLY=1 (phi^2)
# was found to OVERSHOOT the sky (l_1/l_A = 0.8090 against 0.7312) where LEAFPERT undershoots
# (0.6764) -- so the sky lies BETWEEN the two operations and the physical question is which power
# the restoring term carries.  Identically 1 in the lcdm arm for any power, so still a no-op there. **
PHASEPOW = float(os.environ.get('PHASEPOW', '2'))
Phi2_of = CubicSpline(eg, (Hgeom(ag) / Hleaf(ag)) ** PHASEPOW if PHASEONLY else np.ones_like(ag))
# ⛭⛭ ** GATE ZERO FOR THE ONE-CLOCK BUILD: ITS THREE CONSEQUENCES ARE CHECKED, NOT ASSUMED. **
# *`r7041+cc66.70`'s pattern -- a claim the code depends on is a claim the code tests.  Under
# `LEAFGEOM=1` the instrument asserts that it carries ONE clock, and the statement has exactly three
# machine-checkable consequences: the Jacobian between the grid's clock and the leaf's is 1; the
# phase-only clock factor is 1; and the two sound-horizon accumulators are the SAME FUNCTION, because
# under one clock they are the same object.*
#   ⛔ *If any of the three fails, the build has not done what it says and the run must not report a
#   spectrum -- a geometry half-moved is worse than one not moved, because its numbers look readable.*
if LEAFGEOM:
    _j = np.abs(Jac_of(eg) - 1.0).max()
    _p2 = np.abs(Phi2_of(eg) - 1.0).max()
    _drs = np.abs(rs_stack_of(eg) - rs_leaf_of(eg)).max()
    if not (_j < 1e-12 and _p2 < 1e-12 and _drs < 1e-9):
        raise SystemExit(f"  ⛔ LEAFGEOM=1 but the clocks have not merged: max|Jac-1| = {_j:.3e}, "
                         f"max|Phi2-1| = {_p2:.3e}, max|rs_stack-rs_leaf| = {_drs:.3e} Mpc")
    print(f"  __ONECLOCK__ LEAFGEOM=1: one clock end to end -- max|Jac-1| = {_j:.1e}, "
          f"max|rs_stack-rs_leaf| = {_drs:.1e} Mpc", flush=True)
if _NU_ON:
    #: ⛭ NUFD: the same one-count in the stack the density fractions are normalised against, so
    #: `Ob_of`, `Oc_of` and `Om_of` keep summing to what they describe.
    _rt = ((1.0 - FNU) * OR / ag ** 4 + (OM - ONU_EARLY) / ag ** 3 + OL + Onu_of(ag))
else:
    _rt = OR / ag ** 4 + OM / ag ** 3 + OL                        # ** the STACK, both arms **
# ** GSRC=1: THE CONSTRAINT FACTOR.  The G^0_0 equation is k^2 Phi + 3H(Phi'+H Psi) = -4 pi G a^2
# drho.  Writing the source as (3/2) H^2 sum(Om_i d_i) uses H^2 = (8 pi G/3) a^2 rho_tot -- the
# FRIEDMANN CONSTRAINT, which in CR is the L2 leaf readout "with radiation gravitating normally"
# (P15 sec:properframe).  The CR arm's Hc is the L1 rate, built from rho_tot WITHOUT radiation,
# while the Om_i are normalised to the full stack.  The two are not the same rho_tot, so the
# source is short by rho_tot(full)/rho_tot(free).  This factor supplies it.  Identically 1 in the
# lcdm arm, where the rate already carries radiation. **
_free = OM / ag ** 3 + OL
# ⛔⛔ ** AND ITS PREMISE IS FALSE UNDER LEAFPERT -- 59, r3737. **
# *The paragraph above was written at r3400, BEFORE LEAFPERT became the default at r3409.  It is
# gated on `not RAD_IN_RATE`, which is the STACKING rate's flag -- but the perturbation equations
# take `Hc = Hl_of(e) if LEAFPERT else Hc_of(e)`, and `Hl_of` is built from `Hleaf`, which CARRIES
# the radiation term.  So under LEAFPERT the Friedmann constraint already holds with the full
# rho_tot, the source is NOT short, and Gf should be 1.*
#   ⇒ ** GSRC=1 together with LEAFPERT applies the SAME correction twice. **  *Gf reaches 2.73 at
#   the onset and 1.28 at recombination.  Measured: l_1 goes 204 -> 244 where the sky wants 220.6,
#   an overshoot of 2.4x the needed move, and the height ratios go to 6.7 and 14.6.*
# *Left settable rather than removed, because it is the CORRECT correction under STACKPERT=1, where
#  Hc really is the radiation-free rate.  The gate below now says so.*
GSRC = os.environ.get('GSRC', '0') == '1' and not RAD_IN_RATE
if GSRC and LEAFPERT:
    print("  ** GSRC=1 with LEAFPERT double-counts the radiation in the Poisson source: the leaf")
    print("     rate already carries it. This is the r3400 correction applied on top of the r3409")
    print("     default that superseded it. Set STACKPERT=1 if the radiation-free source is meant. **")
Gf_of = CubicSpline(eg, (_rt / _free) if GSRC else np.ones_like(_rt))
Og_of = CubicSpline(eg, (1 - FNU) * (OR / ag ** 4) / _rt)
On_of = CubicSpline(eg, FNU * (OR / ag ** 4) / _rt)
# ** THE MATTER SECTOR IS SPLIT INTO BARYONS AND CDM AT c54.178. **  Until now it was ONE fluid
# with one density contrast, which meant the baryon density was carried at the CDM's value -- and
# before recombination those are not the same: delta_b is dragged by the photons while delta_c grows.
# It is 16% of the matter and it enters the potential, so it is not free.  The split is also
# REQUIRED by the photon hierarchy that follows: once the baryons have their own velocity they must
# have their own density, or the continuity equation they satisfy is not theirs.
OB = OMBH2 / (H0 / 100) ** 2
# ** MNU: THE NEUTRINO MASS SUM, EXPOSED r7836+60 AT 69's ORDER (r7831's added clause, routed from
#    72).  Until now this file carried MASSLESS neutrinos only: FNU is their share of Omega_r, the
#    hierarchy at LN free-streams them, DNEFF moves their number -- and there was no mass knob at
#    all, so "refit with the sum free" was not runnable. **
# *The order states the treatment, and it is the TWO-LIMIT one: the species is RELATIVISTIC in the
#  early rate and in the driving, and NONRELATIVISTIC in the late dust the distances see, with the
#  geometric dust term's total -- which the epoch fixes -- carrying their late mass, so that
#  omega_cb = Omega_m h^2 - omega_nu.*
#   ⇒ ** WHERE IT ENTERS, AND WHERE IT MUST NOT. **  `OM` is the TOTAL and stays untouched: the two
#     rate functions, `OL = 1 - OM`, the stack `_rt`, `D_M`, `r_s` and `l_A` all keep it, which is
#     what "the dust term's total includes their late mass" MEANS.  What loses `omega_nu` is the
#     CLUSTERING matter the perturbations see -- `OCDM` and the matter fraction in the Poisson
#     source -- because a neutrino that is still relativistic at recombination does not cluster.
#   ⌗ *Default 0.0 = byte-identical: ONU is then exactly zero and both lines below are the old ones.*
# ⚠ ** THE APPROXIMATION IS NAMED RATHER THAN HIDDEN. **  With the total fixed, the species appears
#   in `_rt` both as radiation (`FNU * OR / a^4`) and inside the dust total (`ONU / a^3`), so the
#   background double-counts it by `ONU / a^3` while it is still relativistic.  That term is
#   negligible against `OR / a^4` until `a ~ ONU / OR`, and the licence for the whole treatment is
#   that the nonrelativistic transition falls far below recombination; r7836's receipt MEASURES both
#   rather than asserting them, and reports the range the treatment is not licensed on.
MNU = float(os.environ.get('MNU', '0.0'))         # sum of the neutrino masses, eV
# ⛭⛭⛭ ** `93.14` IS A PHYSICS VALUE AND NOT A FITTED ONE, AND IT IS NOT CAMB's. ** eV per
#   `omega_nu h^2`.  It carries the NON-INSTANTANEOUS-DECOUPLING distortion of the neutrino
#   spectrum.
#   ⚠⚠ ** THE REFERENCE'S FIGURE IS NOT ONE NUMBER, AND `92.98510750` IS NOT IT -- CORRECTED AT
#     `r8028+60` ON `r8027` (69)'s RULING, WHICH THIS LINE'S OWN `r8026` OPENED. **  *Under the
#     build the comparison actually runs (`_live.solve`: `num_massive_neutrinos=3`,
#     `neutrino_hierarchy='normal'`, camb `2.0.4`) CAMB returns `93.035377` to `93.042077` eV per
#     `omega_nu h^2` across the ladder of record's own five sums, DRIFTING with the sum -- and NO
#     setting of that interface returns `92.98510750` at any rung, which `r8028`'s `⒝` enumerates
#     rather than asserts.  That figure is `r7983`'s LADDER STATISTIC: the reciprocal mean of
#     `omega_nu/Sigma` over four rungs of a `'degenerate'` build.  `r8028`'s `⒞` splits the
#     `0.050270` eV between it and the live floor into the rung at `Sigma = 0.030`, which the
#     comparison's own ladder does not carry (`74.7` per cent), and the build (`25.3` per cent);
#     and cc66's own `r7983` had already recorded that ladder's non-constancy as a FAILED arm.*
#   ⌗ `r7988` DERIVED the two values this instrument's own temperature and degeneracy admit --
#   `94.064375` for instantaneous decoupling with three flavours and `92.704706` for the
#   effective count carried on the NUMBER density -- and found the reference sits BETWEEN them.
#   ** That clause SURVIVES the correction and is strengthened by it: ** the live interval is
#   still bracketed, and the derivation is now `3.16` to `3.45` times further from it than this
#   literal, where the superseded figure made it `1.81`.  ⛔ ** THE LITERAL THEREFORE STAYS, by
#   `r7989`'s ruling 2, which WITHDREW `r7987`'s ruling 4. ** The remaining difference is a
#   RESCALE OF THE SIGMA AXIS between the two codes and not a disagreement about physics, and
#   because the reference's conversion DRIFTS the rescale is an INTERVAL rather than a pin:
#   `+0.105246` to `+0.112455` per cent in `omega_nu` per eV on the ladder of record.  It is
#   recorded beside the limit of record rather than removed, and it is worth `0.049` to `0.052`
#   meV on the reference's `46.300` meV CMB-half crossing and `0.108` to `0.116` meV on this
#   instrument's `102.786` -- so the conclusion the superseded figure served is unchanged.
ONU = MNU / 93.14 / (H0 / 100) ** 2               # its late density parameter
OCDM = OM - OB - ONU
Ob_of = CubicSpline(eg, (OB / ag ** 3) / _rt)
Oc_of = CubicSpline(eg, (OCDM / ag ** 3) / _rt)
Om_of = CubicSpline(eg, ((OM - ONU) / ag ** 3) / _rt)
Rb_of = CubicSpline(eg, RB_REC * (ag / A_REC))
a_of_eta = CubicSpline(eg, ag)
eta_rec = float(np.interp(A_REC, ag, eg))
D_M = eta_0 - eta_rec

# ** NUPERT: THE MASSIVE SPECIES' PERTURBATIONS, CARRIED AT ITS OWN FERMI-DIRAC WEIGHT AT EACH
#    EPOCH, EXPOSED r7876+60 AT 69's ORDER (r7875 item ③, routed from 60's own r7874 reading). **
# *What was here, measured at r7876 item ①: the background already carries the mass
#  epoch-consistently under `NUFD`, but the PERTURBATIONS never learn of it.  The species' weight
#  in the potential's source is `On_of = FNU * OR / a^4 / _rt`, the STRICTLY MASSLESS one, at every
#  epoch; its continuity and Euler equations hard-code `w = 1/3` and `c_s^2 = 1/3`; and the only
#  route by which the repaired background reaches them is the shared denominator `_rt`, which
#  rescales all four weights TOGETHER and so cannot move the neutrino's share.  The mass therefore
#  enters the perturbations only as a SUBTRACTION -- `OCDM = OM - OB - ONU` at all times -- and
#  never as a source.*
#   ⇒ ** THE DEFECT IS MEASURABLE AS A CLOSURE FAILURE.**  *The four weights the source is built
#     from, plus `OL / _rt`, do not sum to 1, and what is missing is exactly
#     `(Onu_of(a) - FNU * OR / a^4) / _rt`: the mass the perturbations do not see.  At the control
#     it is `2.02e-03` of the total at recombination and `6.97e-03` today at `Sigma = 0.30` eV,
#     `7.54e-03` and `1.40e-02` at `0.60` -- a fifth to an eighth of the instrument's own sum
#     response over `l = 100-420`, which is the size of the excess this repair is asked to remove.*
# ** THE APPROXIMATION IS NAMED: THE FERMI-DIRAC FLUID APPROXIMATION, AND IT HAS NO FREE
#    PARAMETER. **  *The species is carried as a fluid whose equation of state and sound speed are
#    its own Fermi-Dirac ones at each epoch -- `w(a) = p_nu/rho_nu` from the integrals `NUFD`
#    already builds, which `NUW_of` already splines and nothing read until now, and the adiabatic
#    `c_s^2 = w(a)`, exact at `w = 1/3` and falling to zero as the species cools.  Three changes,
#    each reducing to the line that was there at `w = 1/3`:*
#      ⌗ *the WEIGHT: `On_of` becomes `Onu_of(a) / _rt`, so the species gravitates as radiation
#        while relativistic and as matter after.  Redefined HERE rather than at its use sites, so
#        that all seven of them -- both right-hand sides and the four source paths -- take it
#        together and cannot disagree.*
#      ⌗ *CONTINUITY: `delta' = -(1+w) theta + 3(1+w) Phi'`.*
#      ⌗ *EULER: `theta' = -H(1-3w) theta - (w'/(1+w)) theta + k^2 (c_s^2/(1+w)) delta - k^2 sigma
#        + k^2 Psi`.  The two drag terms vanish identically at constant `w = 1/3`.*
# ⚠ ** WHAT IT DOES NOT DO, AND THE BOUND IS MEASURED RATHER THAN ASSERTED. **  *The `F_l` ladder
#   is left as the massless free-streaming one, so `sigma_nu` is the relativistic shear at all
#   epochs: exact while the species is relativistic and wrong after.  `NUSHOFF=1` switches that
#   shear off below the species' own non-relativistic transition -- marked at `w(a) = 1/6`, half of
#   the relativistic value, a stated choice and the only one in this block -- and the SPREAD
#   between the two runs is the approximation's own uncertainty, reported with the result.*
# ⛔ ** IT REFUSES TO RUN HALF. **  *The repair is the species' own Fermi-Dirac weight, so it has no
#   meaning without the Fermi-Dirac background: `NUPERT=1` requires `NUFD=1` and a non-zero sum.*
#   ⌗ *Default 0 = byte-identical: the off branch of every line below is the line that was there,
#     unchanged, and `On_of` and `_nush` are left exactly as they were.*
NUPERT = os.environ.get('NUPERT', '0') == '1'
NUSHOFF = os.environ.get('NUSHOFF', '0') == '1'
_NU_NR = 1.0 / 6.0                    # the non-relativistic marker: w_nu below half of 1/3
# ** NUPARTS AND NUCA, r7878+60 AT 69's ORDER (r7877 items ① and ②). **
# *`r7876` put the three changes in TOGETHER -- the weight, the continuity equation and the Euler
#  equation -- and `A` crossed one.  Which of the three over-corrects was not measurable, because
#  nothing could run them apart.  `NUPARTS` is the letter set of the changes that are LIVE, and
#  `NUCA` is the next member of the same Fermi-Dirac family: the exact adiabatic sound speed in
#  place of the adiabatic-at-lowest-order `c_s^2 = w`.*
#   ⌗ *Both are read ONLY inside the `if NUPERT:` branches, as `NUSHOFF` is, so with the switch off
#     neither exists in the arithmetic and the file is byte-identical.  Default `WCE` is all three,
#     which is exactly `r7876`'s run.*
# ⛔ ** AND THE SELECTION GOES INSIDE THOSE BRANCHES, NOT AROUND THEM. **  *Every
#   `if NUPERT: <new> else: <landed>` statement keeps its `else` byte-for-byte, because the eighth
#   AST strip class reduces such a statement to that `else`.  Re-shaping them would turn two shared
#   receipts red for the second time in two revisions, to buy nothing.*
NUPARTS = os.environ.get('NUPARTS', 'WCE')
NUCA = os.environ.get('NUCA', '0') == '1'
if NUPERT:
    if not NUFD or MNU == 0.0:
        raise SystemExit("  ⛔ NUPERT=1 needs NUFD=1 and MNU != 0: the repair IS the species' own "
                         f"Fermi-Dirac weight, and here NUFD={int(bool(NUFD))} MNU={MNU}")
    if set(NUPARTS) - set('WCE') or not NUPARTS:
        raise SystemExit(f"  ⛔ NUPARTS={NUPARTS!r}: the letters are W (the weight), C (continuity) "
                         "and E (Euler), and at least one is needed")
    if NUCA and 'E' not in NUPARTS:
        raise SystemExit("  ⛔ NUCA=1 needs E in NUPARTS: the exact adiabatic sound speed IS a term "
                         f"of the Euler equation, and here NUPARTS={NUPARTS!r}")
    #: the weight the perturbations see becomes the species' own FD energy weight.  With this the
    #: closure above holds EXACTLY: the numerator becomes `_rt` term for term.  ⌗ *Under `W` only;
    #: without it the weight stays the landed massless one and the closure stays open, which is
    #: what makes the weight change's own contribution readable.*
    if 'W' in NUPARTS:
        On_of = CubicSpline(eg, Onu_of(ag) / _rt)
    _w_eg = NUW_of(np.log(ag))
    Wnu_of = CubicSpline(eg, _w_eg)
    Wdot_of = Wnu_of.derivative()

    def _nush(e):
        """1 while the species is relativistic, 0 after it, under NUSHOFF; 1 everywhere without"""
        if not NUSHOFF:
            return 1.0
        return np.where(np.interp(e, eg, _w_eg) >= _NU_NR, 1.0, 0.0)
    print(f"  __NUPERT__ the Fermi-Dirac fluid approximation: parts {NUPARTS}, "
          f"c_s^2 = {'c_a^2 exact' if NUCA else 'w'}, w_nu(a_rec) = "
          f"{float(Wnu_of(eta_rec)):.6f}, w_nu(1) = {float(Wnu_of(eta_0)):.3e}, shear "
          f"{'OFF below w = 1/6' if NUSHOFF else 'ON at all epochs'}", flush=True)
else:
    Wnu_of = Wdot_of = None

    def _nush(e):
        """the switch is off: the shear is untouched, and `1.0` is exactly the identity"""
        return 1.0


# ** NUHIER, r7882+60 AT 69's ORDER (r7879 item ②): THE MASSIVE SPECIES' OWN BOLTZMANN HIERARCHY,
#   MOMENTUM-BINNED, IN THE STANDARD FORM -- which `r7879` ruled THE REPAIR after the fluid family
#   was measured out. **
# *Per momentum node `q_j` the moments `Psi_l(q_j)` evolve with the mass entering ONLY through that
# node's own energy `eps_j(a) = sqrt(q_j^2 + y(a)^2)`, and the weight is the background's own
# Fermi-Dirac `f0` -- nothing here is fitted.  The two numbers it carries, `NQ` and `LMAXNU`, are
# NUMERICAL: `r7882`'s `quad.py` fixed `NQ = 12` on `[0, QMAXNU = 20]` by the registered criterion
# that the grid reproduce this file's own `NUF_of` and `NUW_of` to `1e-04` at every decade of `a`,
# BEFORE any spectrum existed to tune them against.*
#   ⛔ ** IT REFUSES TO RUN BESIDE THE FLUID APPROXIMATION. **  *They are two models of ONE sector
#   and that sector has one slot, so the switch refuses rather than letting either silently
#   overwrite the other.*
#   ⌗ *The source signs are not taken from a paper's convention and hoped to match: each one is
#   DERIVED by requiring the massless limit to reproduce the landed massless lines of this file,
#   and `r7882`'s own gate then measures that limit rather than trusting the derivation.*
NUHIER = os.environ.get('NUHIER', '0') == '1'
NQ = int(os.environ.get('NQ', '12'))
LMAXNU = int(os.environ.get('LMAXNU', '12'))
QMAXNU = float(os.environ.get('QMAXNU', '20'))
if NUHIER:
    if NUPERT:
        raise SystemExit("  ⛔ NUHIER=1 and NUPERT=1 are two models of ONE sector and it has one "
                         "slot: the fluid approximation and the hierarchy cannot both carry the "
                         "species' perturbations, so this refuses rather than letting one win "
                         "silently")
    if not NUFD or MNU == 0.0:
        raise SystemExit("  ⛔ NUHIER=1 needs NUFD=1 and MNU != 0: the hierarchy IS the massive "
                         f"species', and here NUFD={int(bool(NUFD))} MNU={MNU}")
    if NQ < 2 or LMAXNU < 2 or QMAXNU <= 0.0:
        raise SystemExit(f"  ⛔ NQ={NQ} LMAXNU={LMAXNU} QMAXNU={QMAXNU}: the grid needs at least "
                         "two nodes, the hierarchy at least the quadrupole, and a positive cut")
    #: the quadrature `quad.py` fixed, built here by the same rule it was fixed by
    _hx, _hxw = np.polynomial.legendre.leggauss(NQ)
    HQ = 0.5 * QMAXNU * (_hx + 1.0)
    _HW = 0.5 * QMAXNU * _hxw
    #: `g(q) = dln f0/dln q` for `f0 = 1/(e^q+1)`, written so it does not overflow at large `q`
    HG = -HQ / (1.0 + np.exp(-HQ))
    HF = _fd_w(HQ) * _HW
    #: `y(a) = m_nu/T_nu(a)` per species, the SAME expression the background's own grid uses
    HY_of = CubicSpline(eg, (MNU / 3.0) * ag / _T_NU0_EV)
    #: ** THE WEIGHT CHANGE IS ALWAYS ON UNDER THE HIERARCHY, as `r7879` requires: ** the sector it
    #: is validated in has to be a closure-respecting one, so `W` is not optional here.
    On_of = CubicSpline(eg, Onu_of(ag) / _rt)
    print(f"  __NUHIER__ the massive species' own Boltzmann hierarchy: NQ={NQ} on [0, {QMAXNU:g}], "
          f"LMAXNU={LMAXNU}, {NQ * (LMAXNU + 1)} moment(s) per mode, y(1)={float(HY_of(eta_0)):.4g}",
          flush=True)
else:
    HQ = _HW = HG = HF = HY_of = None

#: the number of moments the hierarchy adds per mode -- `0` when it is off, so every layout line
#: below is the LANDED line plus a term that vanishes, which is the form the AST strip classes
#: reduce away rather than read as a different arithmetic.
_NH = (NQ * (LMAXNU + 1)) if NUHIER else 0


def _nuhier_moments(e, kk, Psi):
    """the species' own `delta`, `theta` and `sigma` from its moments, at this conformal time

    The `q`-integrals of `Psi_0`, `Psi_1` and `Psi_2` against `q^2 eps f0`, `q^3 f0` and
    `q^4/eps f0`, each normalised by the same `rho + p` -- so in the massless limit they return
    exactly the landed `dn`, `tn` and `F_2/2` that this file already evolves, which is what
    `r7882`'s gate Ⓠ⓸ measures rather than assumes.
    """
    yv = float(HY_of(e))
    eps = np.sqrt(HQ ** 2 + yv ** 2)
    wr = HQ ** 2 * eps * HF                    # the density's weight
    wt = HQ ** 3 * HF                          # the energy flux's
    ws = HQ ** 4 / eps * HF                    # the shear's, and the pressure's
    rho = float(wr.sum())
    rp = rho + float(ws.sum()) / 3.0           # `rho + p`, the factor both fluxes carry
    d = (Psi[:, :, 0] * wr[None, :]).sum(axis=1) / rho
    t = kk * (Psi[:, :, 1] * wt[None, :]).sum(axis=1) / rp
    sg = (2.0 / 3.0) * (Psi[:, :, 2] * ws[None, :]).sum(axis=1) / rp
    return d, t, sg, eps


def _nuhier_rhs(e, kk, Psi, Php, Ps, eps):
    """`d Psi_l/d eta` per momentum node, with the mass entering ONLY through that node's `eps`

    ⌗ *Every source sign here is DERIVED by requiring the massless limit to reproduce this file's
    own landed lines -- `dn' = -(4/3) tn + 4 Phi'`, `tn' = k^2(dn/4 - sigma) + k^2 Psi` and
    `F_2' = (8/15) tn - (3/5) k F_3` -- and not copied from a convention and hoped to agree.  The
    derivation is on paper in `r7882`'s record and the gate measures it.*
    """
    q = HQ[None, :]
    ep = eps[None, :]
    g = HG[None, :]
    qke = kk[:, None] * q / ep
    out = np.empty_like(Psi)
    out[:, :, 0] = -qke * Psi[:, :, 1] - Php[:, None] * g
    out[:, :, 1] = ((qke / 3.0) * (Psi[:, :, 0] - 2.0 * Psi[:, :, 2])
                    - (kk[:, None] * ep / (3.0 * q)) * Ps[:, None] * g)
    for _l in range(2, LMAXNU):
        out[:, :, _l] = (qke / (2 * _l + 1)) * (_l * Psi[:, :, _l - 1]
                                                - (_l + 1) * Psi[:, :, _l + 1])
    #: the same `(l+1)/eta` truncation the massless hierarchy already uses, so the two closures are
    #: ONE convention and not two
    out[:, :, LMAXNU] = qke * Psi[:, :, LMAXNU - 1] - (LMAXNU + 1) / e * Psi[:, :, LMAXNU]
    return out


def _nuhier_sigma(ee, Psi2):
    """the species' `sigma` over a grid of times, from its own quadrupole moments

    ⛔⛭⛭ ** THE PROJECTION HAS TO READ THIS TOO, AND THE FIRST VERSION OF THIS REVISION DID NOT. **
    *The right-hand sides were given the hierarchy's `delta` and `sigma` while every line-of-sight
    source went on building the potential from `Y[:, :, 7]/2`, the FLUID quadrupole -- so the
    spectrum was a mixture of the two closures.  Gate Ⓠ⓸ caught it as a `43` per cent difference
    that did NOT shrink when the mass fell by a decade, which is what a structural defect looks like
    beside one that is the mass.*  ⇒ Every one of those sites is routed through here.

    `Psi2` is `(n_time, nk)` of the quadrupole's `q`-integral, so the weights are rebuilt per time.
    """
    out = np.empty(Psi2.shape[:2])
    for _i, _e in enumerate(ee):
        yv = float(HY_of(_e))
        eps = np.sqrt(HQ ** 2 + yv ** 2)
        wr = HQ ** 2 * eps * HF
        ws = HQ ** 4 / eps * HF
        rp = float(wr.sum()) + float(ws.sum()) / 3.0
        out[_i] = (2.0 / 3.0) * (Psi2[_i] * ws[None, :]).sum(axis=1) / rp
    return out


def _nuhier_seed(Psi, kk, d0, t0, Fn0=None):
    """map a fluid-plus-massless-hierarchy state into the per-node moments

    `Psi_0 = -g delta/4`, `Psi_1 = -g theta/(3k)` and `Psi_l = -g M_l/4` for `l >= 2`: the
    inverses of the integrals above in the massless limit, which is the limit the handover and the
    initial condition are both taken in.
    """
    Psi[:, :, 0] = -HG[None, :] * d0[:, None] / 4.0
    Psi[:, :, 1] = -HG[None, :] * t0[:, None] / (3.0 * kk[:, None])
    if Fn0 is not None:
        for _l in range(2, min(LMAXNU, Fn0.shape[1] + 1) + 1):
            Psi[:, :, _l] = -HG[None, :] * Fn0[:, _l - 2][:, None] / 4.0
    return Psi


# ** LEAFSCALES=1 PUTS r_s AND r_D BOTH ON THE LEAF CLOCK -- node 66's adjudication, r6760+66.1. **
# *The corpus states the assignment twice and not alike.  P15 `sec:tensions`: "the scales such a
# separation is read in --- r_s and r_D, which accumulate against the layer's own geometric
# expansion", i.e. the STACKING rate, with `sec:coherence` calling it forced.  P7's rate-rule
# remark: "a process running IN the content --- the plasma's sound horizon, ITS DIFFUSION LENGTH,
# recombination, the perturbations --- takes the leaf's."*
#   ⇒ ** The measurement that decides it is the comb. **  With the handover at the crossing the
#   fitted acoustic scale is l_A = 286.0, against pi D_M / r_s,leaf = 292.4 (2.2%) and
#   pi D_M / r_s,stack = 172.8 (not close).  ** The comb rides the leaf accumulation. **
# *Adjudicated: ONE object, the leaf clock, for r_s and r_D both -- and they move TOGETHER, because
#  `sec:coherence`'s own demand is consistency: "one may not take the rate geometric for the peak
#  spacing and radiation-included for the diffusion."  A switch that moved one would be the thing
#  that sentence forbids.*
# ⚠ ** DEFAULT OFF AND BYTE-IDENTICAL.  The stacking-clock numbers stay reproducible, which is the
#   whole point of a switch rather than a replacement: every figure the corpus has quoted off this
#   instrument was taken at LEAFSCALES=0 and must remain re-derivable. **
LEAFSCALES = os.environ.get('LEAFSCALES', '0') == '1'


def rs_from(z_lo):
    # r_s -- the COMOVING RULER for l_A = pi D_M / r_s, theta_* and the projection.  On the STACKING
    # clock at the default (L1, what `sec:tensions` assigns it); on the LEAF clock under
    # LEAFSCALES=1.  The PHASE ACCUMULATOR for the oscillator and Q is `sound_phase`, which is
    # always the leaf's -- so at LEAFSCALES=1 the two coincide and the instrument carries ONE
    # sound horizon, which is what the adjudication asks for.
    # ⌗ `Hgeom` in the else branch: under `LEAFGEOM=1` there is one clock, so the ruler is on it
    #   whether or not `LEAFSCALES` is also set -- a one-clock run cannot carry two r_s.
    H = Hleaf if LEAFSCALES else Hgeom
    return quad(lambda a: C / (a ** 2 * H(a) * np.sqrt(3 * (1 + RB_REC * a / A_REC))),
                1.0 / (1.0 + z_lo), A_REC, limit=250)[0]


if ARM == 'lcdm':
    # ** LZSTART: the CONTROL'S start, exposed r3683 so the late-start counterfactual can be run
    # SYMMETRICALLY.  The CR arm's onset is z ~ 6.8e3 and the control's is 3e7, and every Q
    # comparison between the arms has confounded the RATE with the START.  With this the control can
    # be started late on its own physics: if LambdaCDM at z = 6761 also gives a driven Q that falls
    # as k^-1, the k-dependence is an artefact of starting inside the horizon and NOT a fact about
    # CR's driving.  Default 3e7 = byte-identical; nothing moves unless set. **
    Z_START = float(os.environ.get('LZSTART', '3.0e7'))  # deep in radiation domination
    # ** LRSFROM: THE OTHER HALF OF THE SYMMETRIC COMPARISON, AND r3683 SHIPPED ONLY THE FIRST. **
    # `LZSTART` matched the two arms' STARTS.  It did not match the two arms' SOUND-HORIZON
    # CONVENTIONS, which are also different: this arm integrates r_s from a ~ 0 whatever its start
    # is, while the CR arm integrates it from its own onset.  ** So a run with LZSTART set was only
    # half symmetric, and the leftover half is a convention rather than a rate -- exactly the
    # confound the comment above says LZSTART exists to remove. **
    #   ⇒ *`LRSFROM=start` takes the control's sound horizon from its own Z_START too, so that both
    #     arms answer the same question about the same integral.  Default `zero` = byte-identical;
    #     nothing moves unless it is set.*
    #   ⌗ ** Reachability-checked before use, r6476 **, on the practice that came out of the fifth
    #     unwired switch: R_S feeds L_A two lines below AND the header line that prints `r_s = ...
    #     l_A = pi D/r_s`, so the knob is visible in the instrument's own report and was seen to
    #     move it -- 144.53 Mpc / 301.4 at the default against 109.70 Mpc / 397.1 at LZSTART=6761
    #     with LRSFROM=start.  *A knob checked at the REPORTING path, not at the definition.*
    #   ⚠⚑ ** AND THAT CHECK WAS OF THE WRONG QUANTITY -- r6893+cc66.37, from the switch sweep. **
    #     *What r6476 watched move was the HEADER, and the header is not the reported number.*  Run at
    #     `LZSTART=6761` on the reporting path, `LRSFROM=start` moves the printed `r_s` from 145.38 to
    #     110.49 Mpc and `l_A` from 301.5 to 396.8 -- ** and D_l comes back BIT-IDENTICAL. **  ⇒ `R_S`
    #     and `L_A` are DIAGNOSTICS of this instrument: on every one of the three paths they reach a
    #     `print` and the `SAVE` metadata and nothing else, and `hier_run` accepts all three and uses
    #     none.  ** So nothing needs rewiring here and the default is not in question; what is
    #     corrected is the certification. **  ⌗ *And the consequence points the useful way: because no
    #     transfer function reads `L_A`, the printed `l_1/l_A` agreeing with the sky's 220.6/301.7 is
    #     an agreement between two INDEPENDENTLY computed quantities and not a value fed in.*
    _rsfrom = os.environ.get('LRSFROM', 'zero')
    R_S = rs_from(Z_START) if _rsfrom == 'start' else rs_from(1e8)   # default: from a ~ 0
else:
    # ** LATARG IS THE CORPUS'S ONE FITTED NUMBER, MADE VISIBLE, AND r2441+c54.189 IS WHY. **
    # `z_onset` is solved so that l_A = pi D_M / r_s hits a TARGET rather than coming out as an
    # output -- which is not a hidden fudge: P15 sec:acoustic states it in those words, *"the
    # measured acoustic scale is reproduced at the directly measured H_0 by a single z_onset"*, and
    # calls z_onset *"the one fitted number"*.  ** But it was a literal buried in a brentq call,
    # so nothing downstream could vary it and nothing had. **  Exposing it asks the question the
    # front actually needs: GIVEN that l_A is fitted, is the peak SPACING deficit -- the only
    # acoustic content left after c54.187 and c54.188 -- an artefact of where the pin was put?
    # *LATARG = 301.6 is the value as coded and is the default; nothing moves unless it is set.*
    _latarg = float(os.environ.get('LATARG', '301.6'))
    # ** ZSTART forces the onset redshift instead of solving it from LATARG.  Default unset =
    # byte-identical.  The closing counterfactual (58): push z_onset UP past the acoustic re-entry
    # redshifts (n=1 ~2.9e4, n=2 ~1.2e5, n=3 ~2.7e5) so the modes cross the horizon DURING the plasma
    # era, and read g2/g1 (scale-free, so it survives the acoustic-scale fit breaking).  If the
    # alternation appears as z_onset rises past re-entry, the residual IS the absence of
    # crossing-during-plasma and follows from the onset being on the branch point's cooling leg. **
    _zstart_env = os.environ.get('ZSTART')
    # ⚠ ** THE UPPER BRACKET WAS 60000 AND IT DECIDED PHYSICS UNDER LEAFSCALES=1 -- r6760+66.1. **
    # *On the stacking ruler the root sits at z_onset = 6764, far inside.  On the LEAF ruler the same
    # l_A = 301.6 needs z_onset ~ 6e4, and the bracket stopped at 60000 -- where pi D_M/r_s is
    # 301.85, a quarter of a multipole short -- so the arm did not fail to have a solution, it failed
    # to be allowed to reach one.*  ** A bracket is an implementation detail until it truncates the
    # answer, and then it is a silent physics choice. **  Widened; the default root is unmoved
    # (6764 either way), which is checked rather than assumed.
    Z_START = float(_zstart_env) if _zstart_env else \
        brentq(lambda z: np.pi * D_M / rs_from(z) - _latarg, 1500., 5.0e6)
    R_S = rs_from(Z_START)
A_START = 1.0 / (1.0 + Z_START)
# ** RENAMED ETA_S -> ETA_ON, r3731. **  *This is the conformal time at the ONSET, A_START --
# z ~ 6.8e3, the perturbation datum.  It was called ETA_S for "seam", and the FRONT SEAM is
# r = +alpha/sqrt3, the Nariai double root where f and f' vanish together: a different locus
# with nothing to do with the acoustic spectrum.  r3681 corrected sixteen such comments across
# computations/ and missed the VARIABLE NAME and the FLAG VALUE in this file, so a result was
# reported at r3729 as holding "at the seam" when it holds at the onset.*
#   ⇒ ** This is a branch-point/onset problem throughout. The front seam does not enter it. **
ETA_ON = float(np.interp(A_START, ag, eg))
ETA_END = float(os.environ.get('ETAEND', 0)) or float(np.interp(min(20 * A_REC, 1.0), ag, eg))
L_A = np.pi * D_M / R_S          # ** A DIAGNOSTIC, NOT AN INPUT -- r6893+cc66.37 measured it: **
#   no transfer function on any of the three paths reads `L_A` or `R_S`; they are printed and
#   saved as metadata.  A 24 per cent move in `r_s` leaves D_l bit-identical.  *Which is why the
#   printed `l_1/l_A` matching the sky is a two-sided agreement and not a tautology.*


# ---- THE DIFFUSION SCALE, DERIVED FROM THIS ARM'S OWN OPACITY AND RATE (c54.175) ----------------
# ** The tight-coupling closure in the hierarchy switches off at tau' = 0.6/Mpc.  The visibility
# peaks where tau' ~ 0.03/Mpc -- twenty times lower -- so the photon quadrupole and the slip are
# absent through the whole of last scattering and the line-of-sight transfer carried NO Silk
# damping at all.  That is the height error: at c54.173 P1/P2 and P1/P3 were both LOW, meaning the
# second and third peaks were too HIGH, which is what under-damping looks like. **
#
# The standard tight-coupling (WKB) result is a photon damping factor exp(-k^2/k_D^2) with
#     1/k_D^2(eta) = INT_0^eta [ R^2/(1+R) + 8/9 ] / [ 6 (1+R) tau' ] d(eta'),
# and it is DERIVED on this arm's own rate and opacity rather than imported or fitted -- which is
# what the pre-line-of-sight path did with a hardcoded r_D.
_Rg = Rb_of(_egrid)
# ** THE SHEAR COEFFICIENT IS 16/15, AND AT c54.177 IT IS DERIVED RATHER THAN REMEMBERED. **
# `L171w_hierarchy_damping_coefficient.py` measures it from the photon Boltzmann hierarchy with the
# polarisation multipoles carried alongside, on this instrument's own background and opacity, by
# ratio against the perfect tight-coupled fluid on the same equations.  Extrapolated to zero
# k/tau' it returns C = 1.0609 against 16/15 = 1.0667 with polarisation and C = 0.8844 against
# 8/9 = 0.8889 without -- ** and the POLARISATION CORRECTION, which is the thing actually in
# dispute, comes out as a factor 1.1996 against 6/5.  To three parts in ten thousand. **
#
# ** THE HISTORY MATTERS BECAUSE IT IS THE POINT. **  At c54.176 this was set to 16/15 on my
# recollection, then put back to 8/9 -- correctly, because a remembered number is not a derivation.
# In the same revision chi^2 through plik_lite was found to prefer 8/9 over 16/15 by 1123 units,
# and that preference was recorded and refused.  ** It is refused again here: 16/15 is adopted
# because it is DERIVED, and the 1123 is now a sharpened measurement of what the instrument is
# missing rather than an argument about a coefficient. **  What it is missing is named: the
# polarisation SOURCE terms.  Taking the polarisation's contribution to the DAMPING without its
# contribution to the SOURCE -- g*Pi/4 and (3/4k^2) d^2(g*Pi)/deta^2 -- is half of one physical
# effect, and the half taken is the half that removes power.
_POLC = float(os.environ.get('POLC', 16.0 / 15.0))
_int = (_Rg ** 2 / (1 + _Rg) + _POLC) / (6.0 * (1 + _Rg) * np.maximum(_tp, 1e-30))
# ** DAMPX IS A DIAGNOSTIC AND IS NEVER A PHYSICS CHOICE (c54.176). **  It multiplies 1/k_D^2 by a
# constant, so it slides the damping SCALE without touching the ENVELOPE'S SHAPE.  Its only use is
# to ask whether ONE scale can match BOTH P1/P2 and P1/P3 at once: if the two ratios select
# different DAMPX, no coefficient -- 8/9, 16/15 or any other -- can fix the heights, and the residual
# is the shape of the envelope rather than its scale.  Default 1.0; any run that reports physics
# must leave it there.
# ⛔⛭ ** AND DAMPX IS A LINE-OF-SIGHT DIAGNOSTIC ONLY -- recorded r4494 (60), working PO-24. **
# *`_DAMPX` is used at exactly ONE site, `spectra([_DAMPX])` inside `los_spectrum`.  It does not
# multiply the module-level `_kD2inv`, and `hier_run`/`_project` reference it zero times, so on the
# POLARISATION path -- the one the corpus's headline figures are measured on -- setting `DAMPX`
# does nothing at all.*  ** The comment above states it as a property of the instrument and the
# r3512 flag inventory lists it unqualified; both are wider than the code. **
#   ⌗ *And this one is NOT gateable the way `NOISW` was (r4492).*  `_project` damps only up to the
#     hand-over, `exp(-k^2 kD2inv(min(eta, e_sw)))` -- about 4-5% of 1/k_D^2 -- and the MULTIPOLES
#     carry the other 95% natively.  ** So scaling the damping there is not an envelope factor but a
#     change to how the hierarchy diffuses, which is a physics edit and not a flag repair. **
#   ⇒ *Recorded rather than repaired, and PO-24's differential is taken on the line-of-sight path
#     for this reason and not merely for cost.*
_DAMPX = float(os.environ.get('DAMPX', 1.0))

# ⛭⛭⛭ ** `config` AT SAVE TIME -- THE WRITING HALF OF `r7097`'s MANIFEST RATCHET, WHICH
# ** `corpus/check_banked_config.py` NAMES AS THIS SEAT'S AND WHICH HAD NO IMPLEMENTATION. **
# *The gate requires every banked spectrum to carry a `config` key: a JSON object naming the switches
# the instrument RESOLVED -- `ARM` and the four that define a model (`LEAFSCALES`, `ZSTART`,
# `STACKPERT`, `VISLEAF`) -- **each with its resolved value, a default WRITTEN OUT**, because an
# omitted switch means "whatever the default was at the run" and a later change of default would
# silently re-label the artefact.*
#   ⌗ *This is NOT the `__SWITCHES__` marker and must not be confused with it: that line reports only
#   what the ENVIRONMENT SET, which is exactly the record that cannot survive a default moving --
#   `LEAFREC` defaulting ON at `cc66.75` is the case in point.  This resolves every switch from the
#   module's own parsed values, so the artefact records what the run DID, not what was typed.*
# ⚠ ** IT IS WIRED AT ALL FOUR SAVE SITES, not one. **  *There are THREE `SAVE` writers -- the
#   line-of-sight path, the hierarchy path and the tail path -- plus `DSAVE`'s per-DAMPX writer.
#   Patching one would have left artefacts from the other paths unlabelled, which is the hole the
#   ratchet exists to close, so each is wired and the count is stated here.*
# ⛔⛭ ** THE SNAPSHOT IS TAKEN HERE, AT RESOLUTION TIME, AND NOT INSIDE THE SAVE FUNCTION --
# ** AND THE REASON IS A RECEIPT THIS SEAT BROKE BY DOING IT THE OTHER WAY FIRST. **
# *The first version named every switch inside a function called from the reporting path.
# `P15_the_free_streaming_knob_is_common_to_both_arms_...` scans the source for each switch's USE
# SITES and had `DAMPX` among the NINE with no live use site on the reporting path -- a finding about
# which switches can move the spectrum.  **Naming `_DAMPX` in a reporting-path function gave it a
# use site it does not deserve, dropped the nine to eight, and made the sweep predict that `DAMPX`
# moves a spectrum it cannot move.** The receipt was right and the writer was wrong.*
#   ⇒ *** Built once, where the switches are already resolved, so the save path only writes a string
#     that is already finished.  This is also the more faithful design: the configuration is a
#     property of the RUN, fixed the moment the switches resolve, not of the moment it is written. ***
#   ⌗ *`Z_START` is the one exception and is merged in live, because on the CR arm it is SOLVED during
#   the run rather than read from the environment -- recording `None` for it would lose the very value
#   that matters.  It already has a live use site on the reporting path, so naming it costs nothing.*
# ⛔⛔ ** AND `DAMPX` IS DELIBERATELY ABSENT, which is the second thing that receipt taught. **
# *Moving the snapshot to module level did NOT restore the nine: module level always runs, so a read
# there is live on the reporting path too, and the scanner was right again.*  ⇒ ** `DAMPX` is the ONLY
#   one of the nine this writer ever touched, so it is simply not recorded here. **  *Every other key
#   above already has a live use site, so naming it creates nothing.*
#   ⌗ *`DAMPX`'s provenance is not lost: `DSAVE` writes its own `dampx` key per leg, and a single-DAMPX
#   save records it at BANK time as a separate key -- provenance belongs to the banking step, not to a
#   switch read the instrument does not otherwise need.*
def _instrument_blob():
    """The git blob hash of this file as it is on disk -- what RAN, not what is committed."""
    import hashlib
    try:
        with open(os.path.abspath(__file__), 'rb') as _fh:
            _b = _fh.read()
        return hashlib.sha1(b'blob %d\0' % len(_b) + _b).hexdigest()
    except OSError:
        return None

_SWITCH_SNAPSHOT = {
    'ARM': ARM,
    'LEAFSCALES': bool(LEAFSCALES),
    'STACKPERT': (not bool(LEAFPERT)),      # the switch is STACKPERT; LEAFPERT is its resolution
    'VISLEAF': float(_VISLF),
    'LEAFGEOM': bool(LEAFGEOM),
    'LEAFREC': bool(LEAFREC),
    'NODRIVE': bool(NODRIVE),
    'KFAC': float(KFAC),
    'LMAXL': float(LMAXL),
    # ⛭⛭⛭ `r7699+cc66`: ** COMBRHO BELONGS HERE AND `r7695+cc66` LEFT IT OUT, WHICH MEANT ITS BANKS
    #   COULD NOT SAY OF THEIR OWN RUN THAT THEY CARRIED THE COUNTERFACTUAL. **  *The switch was in
    #   the `__SWITCHES__` line and in nothing the bank stores.  ⇒ **That is the defect that cost
    #   `r7693` its whole landing** -- a bank read as an object it could not state it was -- committed
    #   by me inside the revision whose own pairing gate exists to prevent it, and caught by a gate I
    #   wrote for this fold rather than by the patch's own gates, which only ever asked whether the
    #   switch MOVED the output.*
    #   ⌗ *Added as `None` when unset, so an unset run records the absence rather than omitting the
    #     key: "no COMBRHO key" and "COMBRHO was off" are different statements about a bank, and only
    #     one of them is a measurement.*
    'COMBRHO': (None if COMBRHO is None else float(COMBRHO)),
    # `r7801+70`: the Delta N_eff knob, recorded as None when unset for the same reason as COMBRHO.
    'DNEFF': DNEFF,
    # ⛭⛭ ** `r8018+60`, AT `r8017` (69)'s RULING ON `r8016` ②: THE FOUR STEPPED PARAMETERS, so that
    #   a POLARISATION point can state its own direction instead of leaving it to the FILENAME. **
    #   *`r8014` found the asymmetry and `r8016` routed it: a lensing point records `CRH0/CROM/WBH2/NS`
    #   in its own switches block, so its direction is READ off the point; a polarisation point
    #   recorded none of the four, so its direction was carried by its name and checkable only by
    #   INFERENCE from the recorded background. That is the weaker of the two, and this closes it.*
    #   ⌗ **These are the RESOLVED values the run actually used, not the environment strings** --
    #     strictly more than `run_pp` records, and the thing a reader of the bank needs: `H0` after
    #     `CRH0` has or has not overridden it, `OM` after `CROM`, `OMBH2` after `WBH2`, and `NS`.
    #     A run that set none of them records the arm's own centre rather than `None`, because the
    #     question a reader asks of a point is "which cosmology was solved", not "which switch was
    #     typed" -- and the switch that was typed is already recoverable from these four against the
    #     arm's centre.
    #   ⛔ This cannot back-fill the points already banked: every polarisation bank written before
    #     this revision stays nameable only by its filename, and `r8018`'s `⓪` says which those are.
    'CRH0': float(H0),
    'CROM': float(OM),
    'WBH2': float(OMBH2),
    'NS': float(NS),
    'YHE': YHE,
    # ⛭⛭⛭ ** THE FIVE KEYS `r7861` ③ ORDERED BATCHED, PAID HERE BECAUSE THIS REVISION MOVES THE
    #   BLOB ANYWAY -- r7864+60, on order `r7863` ②. **
    # *`r7860` found that this config recorded NONE of the switches this line had added, so a
    # re-solved bank point and a landed one differed in their own records only by the instrument
    # blob -- a bank that could not state what it was.  `r7861` ③ ruled the repair batched rather
    # than taken alone, because adding a key MOVES the blob and reds the receipts that stamp it, and
    # the ratchet should be paid once.  `r7862` deferred it on a gated condition: its receipt
    # asserted this file byte-identical to `origin/main`'s copy, and it was.*
    #   ⇒ ** Item ① of `r7863` moves the blob, so the condition is spent and the keys are owed in
    #     THIS revision.  All five, with the same `None`-when-unset convention `COMBRHO` and `DNEFF`
    #     already use, so an unset run records the ABSENCE rather than omitting the key. **
    #   ⌗ *`MNU` and `NUFD` are the pair that matters most here: a bank taken on the repaired
    #     background and one taken on the old one are different objects, and until now neither could
    #     say which it was.*
    'BVEL': bool(BVEL),
    'MNU': float(MNU),
    'FOURPI': bool(FOURPI),
    #   ⛔⛭ *and `PRIMNORM` is the one the order's list got slightly wrong, which is worth saying
    #     rather than quietly fixing:
    #     THE INSTRUMENT DOES NOT READ THE LENSING PATH'S PRIMORDIAL NORMALISATION.
    #     It is read where that path is generated, and a `grep` of this instrument finds it
    #     nowhere.  ⇒ So the key here records the ENVIRONMENT the run was made in and not a
    #     switch this instrument resolves, and it is labelled as such -- a config that claimed to
    #     resolve a switch it never reads would be the vacuous form again.
    #   ⌗ The sentence above names its own object on one line on purpose: the receipt that
    #     asserts it was pinning `THIS FILE DOES NOT READ IT`, whose object was a pronoun, and the
    #     repair the corpus's subject rule prescribes is the clause that names it.*
    'PRIMNORM_env': os.environ.get('PRIMNORM'),
    'NUFD': bool(NUFD),
    # ⛭ ** AND THE TWO KEYS r7876 ADDS, FOR THE REASON r7864 ESTABLISHED. **  *That revision found
    # the landed polarisation bank carried no `NUFD` key AT ALL, and ruled that the gate is that
    # THE KEY IS ABSENT -- a bank that does not record a switch cannot stand in for either side of
    # it.  So the perturbation switch and its shear arm are recorded here as the background switch
    # is, and a bank made before this revision says `null` rather than `false`, which is the
    # difference between "it was off" and "this bank cannot say".*
    'NUPERT': bool(NUPERT),
    'NUSHOFF': bool(NUSHOFF),
    'NUPARTS': NUPARTS,
    'NUCA': bool(NUCA),
    'NUHIER': bool(NUHIER),
    'NQ': (NQ if NUHIER else None),
    'LMAXNU': (LMAXNU if NUHIER else None),
    'QMAXNU': (QMAXNU if NUHIER else None),
    'instrument': 'ACOUSTIC_two_arm.py',
    # ⛭⛭⛭ ** THE INSTRUMENT'S OWN SOURCE HASH, ADDED AT r7109 ⓵ AT `70`'s REQUEST. **
    # *`70`'s three-grid audit cleared the comparison on all three counts and named exactly one thing
    # it could NOT show from the artefacts: **"same instrument but for the switch" was INFERRED from
    # every shared log line agreeing, never recorded** -- neither grid's stamp carried this, and the
    # two grids came from two revisions.*
    #   ⇒ *** The blob hash of this file's own bytes, so a grid PAIR is like-for-like BY CONSTRUCTION
    #     rather than by inference.  It is the git blob hash (`sha1` over `blob <len>\0` + bytes), so
    #     it can be compared against `git rev-parse HEAD:<path>` without reading the object store. ***
    #   ⌗ *Read from `__file__` at import, which is the file actually executing -- not from git, so it
    #   records what RAN even on a dirty tree, which is the case that matters.*
    'instrument_blob': _instrument_blob(),
}


def _resolved_config():
    """The run's resolved switches as JSON -- the snapshot above plus the solved `Z_START`."""
    import json as _json
    _c = dict(_SWITCH_SNAPSHOT)
    _c['ZSTART'] = (None if Z_START is None else float(Z_START))
    return _json.dumps(_c, sort_keys=True)

# ** AND THE SAME SWITCH REACHES THE DIFFUSION INTEGRAL, because r_D is the other half of the one
# assignment.  1/k_D^2 = INT [...] d(eta), and d(eta_leaf) = Jac d(eta_stack). **
_dE = np.diff(_egrid)
if LEAFSCALES:
    _dE = _dE * 0.5 * (np.asarray(Jac_of(_egrid[1:]), float) + np.asarray(Jac_of(_egrid[:-1]), float))
_kD2inv = np.concatenate([[0.0], np.cumsum(0.5 * (_int[1:] + _int[:-1]) * _dE)])
kD2inv_of = CubicSpline(_egrid, _kD2inv)
_rD = float(np.sqrt(_kD2inv[_gi]))
print(f"  diffusion: r_D at the visibility peak = {_rD:.2f} Mpc  ->  l_D = {(eta_0-ETA_LS)/_rD:.0f}")


def evolve(kk, t_eval=None, e_end=None, y_init=None):
    """the hierarchy, vectorised over k.  State per mode: dc tc dg tg dn tn Phi F2..F_LN db

    ** db IS APPENDED AT THE END AND NOT INSERTED (c54.178), so that every index the line-of-sight
    transfer and the comb reader already use is untouched.  A re-layout of the state vector is a
    silent-failure machine: nothing raises, the spectrum just changes. **

    ** t_eval given => NO dense_output. **  Storing an interpolant for every adaptive step over
    2100 modes and eta = 0.02-4000 exhausts memory and the process is killed with no traceback
    (c54.173, and it took a `ps` to notice rather than an error).  The line-of-sight transfer knows
    its sample points in advance, so it asks for them.
    """
    nk = len(kk)
    # ⛭⛭⛭ ** BVEL=1: THE BARYONS GET THEIR OWN VELOCITY, r7854 (60) ON ORDER r7851. **
    # *This solver's baryon continuity was `-tg`: the PHOTON velocity, at every time, because the
    # state carried no baryon velocity.  Before decoupling that is the tight-coupling
    # approximation and it is right -- and this solver is used past decoupling by the lensing and
    # growth path, where it is not.  `r7854` measured the consequence: `delta_b/delta_c` falls to
    # `2e-4` at `k = 1`, so the Poisson source carries the COLD MATTER ALONE, the growth exponent
    # comes out `a^0.9011` against the `a^0.9023` that fraction predicts and the `a^1` matter
    # domination demands, and the potential -- correctly tracking that source -- decays by up to
    # `54` per cent where it should hold flat.*
    #   ⇒ ** The repair is the composition the CMB path already uses, brought inside one solver: **
    #   single-fluid while `tau' > TCSW`, the baryons on their own Euler equation below it, with
    #   `theta_b = theta_g` at the crossing so the right-hand side is continuous there.  *That is
    #   the same threshold `eta_switch` uses to hand over to `evolve_hier`, and `evolve_hier`'s own
    #   baryon equations are the ones adopted.*
    # ⚠ ** DEFAULT OFF, so an unset `BVEL` leaves this solver byte-identical. **  *The state layout
    # changes when it is on, which is the silent-failure machine `c54.178` warned about -- so
    # `I_DB_F` is EXPORTED and consumers ask for the index instead of computing `NV - 1`.*
    #   ⌗ *Both of the next two lines are written as the LANDED line plus a `BVEL`-guarded term that
    #   is `0` when it is off, and NOT as a new arithmetic that happens to agree: the provenance
    #   ratchets that stamp this file's AST reduce a `BVEL` guard away, and a line rewritten into an
    #   equal-valued different form is a difference they are right to keep red.*
    #: ⌘ *and the third term is the same shape again: `_NH` is `0` with the hierarchy off, so
    #: these are the landed lines plus a vanishing term and not a new arithmetic.*
    NV = 7 + (LN - 1) + 1 + (1 if BVEL else 0) + _NH
    I_DB = NV - 1 - (1 if BVEL else 0) - _NH
    I_TBF = I_DB + 1
    I_PN = NV - _NH                              # the hierarchy's own block, last
    assert I_DB == NV - 1 - _NH or BVEL, 'with BVEL off the baryon contrast must stay at the last index'
    e_end = ETA_END if e_end is None else float(e_end)
    y0 = np.zeros((nk, NV))

    # ** CRIC=branchpoint -- THE DATUM AT A LOCUS THE CONSTRUCTION OWNS, r3685. **
    # *P15 states the frozen-mode condition AT THE BRANCH POINT.  The instrument imposes it at the
    # ONSET, which its own comment calls "not a locus of the construction at all but the redshift
    # solved so that l_A hits LATARG".  At the branch point a -> 0 and EVERY mode is OUTSIDE the
    # horizon, so the datum there is the super-horizon adiabatic growing mode -- the same physical
    # statement the control uses, because it is the same physical situation, not because the control
    # is being copied.*
    #   ⇒ ** The sub-horizon handover datum (density extremum, zero velocity, Theta-hat flat in k)
    #   is a SUB-HORIZON statement and is the correct datum only where the modes really are frozen,
    #   which r3359 measured as l < 150. **  Applying it above that hands an oscillating mode a
    #   datum that ignores its history; applying the super-horizon datum LATE breaks the calibration
    #   outright, measured at r3683 (undriven Q = 0.20-0.43 against the exact 1).  The two data are
    #   each correct in their own regime and neither is correct in the other's.
    # *Set with ZSTART pushed back to the branch point.  Default unset = byte-identical.*
    _cric = os.environ.get('CRIC', '')
    if ARM == 'lcdm' or _cric == 'branchpoint':
        # ** ADIABATIC SUPER-HORIZON DATA, derived from this code's OWN constraint rather than
        #    quoted.  With Phi' = 0, k^2 Phi/(3H) negligible and Om_r -> 1, the Phi equation
        #    0 = -H Psi - (H/2)(Og dg + On dn + Oc dc) with adiabaticity dc = (3/4) dg gives
        #    dg = dn = -2 Phi.  theta follows from the Euler equation at leading order in k eta. **
        Ph0 = -np.ones(nk)
        dg0 = -2.0 * Ph0
        dc0 = 0.75 * dg0
        th0 = 0.5 * kk ** 2 * ETA_ON * Ph0
        y0[:, 0], y0[:, 1] = dc0, th0
        y0[:, 2], y0[:, 3] = dg0, th0
        y0[:, 4], y0[:, 5] = dg0, th0
        y0[:, 6] = Ph0
        y0[:, I_DB] = dc0                        # adiabatic: delta_b = delta_c = (3/4) delta_gamma
        if BVEL:
            # ** tightly coupled at the onset, so the baryons start on the photons' velocity. **
            # *Not on `theta_c`: at the onset the baryons are locked to the photons and the two
            # velocities are the same number here, but it is the PHOTON one they are locked to.*
            y0[:, I_TBF] = th0
    else:
        # ** THE CR ARM'S HANDOVER.  Theta-hat flat in k (sec:envelope's deep sub-horizon limit),
        #    the phase common, AND THE VELOCITIES ZERO -- which is what the corpus's own text says
        #    and what c54.164 found ROBUST_p1p2_scan does not impose.  Stated as a choice, and it
        #    is the choice the paper describes. **
        # ** CRPHI OPENS THE ONE THING "A COMMON PHASE" LEAVES UNSPECIFIED, AND r2441+c54.186 IS
        # WHY. **  The corpus's datum is "ONE datum per mode and a COMMON phase"; this block picks
        # the phase at a DENSITY extremum, which is a choice inside that phrase and not the phrase
        # itself.  ** c54.164 already measured that ell_1 is NOT stable under readings of this same
        # stated initial condition -- ell_1 in {150, 165, 315} -- while the source comb's SPACING is,
        # at 0.72-0.79 of pi/r_s under every one. **  Eight instrument states have varied the
        # TRANSFER and none has varied the DATUM, so an invariance of ell_1/ell_A across them is an
        # invariance of the transfer and says nothing about the datum.  *CRPHI = 0 is the choice as
        # coded and is the default; nothing moves unless it is set.*
        #
        # For a mode already sub-horizon at the onset, delta_g = D cos(k c_s (eta - eta_S) + phi),
        # and the code's own continuity equation d(delta_g)/deta = -(4/3) theta_g gives
        # theta_g = (3/4) D k c_s sin(phi).  phi = 0 is a density extremum with theta = 0.
        # ** CRPHI=entry -- THE FROZEN-MODE CONDITION CARRIED FORWARD, r3369 (node 57). **
        #   P15 argues sin(phi) = 0 from "what crosses is FROZEN": a frozen mode has
        #   d(delta_g)/deta = 0, hence theta_g = 0.  *That is a condition at the BRANCH POINT.*  The
        #   instrument imposes it at the ONSET -- which is not a locus of the construction at all but
        #   the redshift solved so that l_A hits LATARG.  Between the two, a mode with k/H > 1 has
        #   ENTERED THE HORIZON AND OSCILLATED: measured r3359, entry at z = 15,700 for the
        #   first-peak mode against an onset at z = 6,761, with 0.186 pi of acoustic phase accumulated
        #   in between, rising to 0.636 pi at l = 400 and 1.639 pi at l = 800, and ZERO below l ~ 150
        #   where the modes really are still frozen and the condition is CORRECT as coded.
        #   ** So this reading carries the SAME condition to the onset instead of re-imposing it there:
        #   phi(k) = k * int_entry^onset c_s d eta, and phi = 0 for any mode that has not entered. **
        #   *It is a HYPOTHESIS about the construction and not a derivation from it -- no source states
        #   what the datum should be at the onset (checked across all three source classes, r3363).*
        #   The neglected phase is SUPERLINEAR in k, since entry itself moves with k, so this is a
        #   SPACING correction and not only an offset.  ** Default unchanged; nothing moves unless set. **
        _phi_mode = os.environ.get('CRPHI', '0.0')
        if _phi_mode in ('entry', 'entryleaf'):
            # ** entryleaf: the ONSET IC reckoned on the LEAF clock (58's start-time test).  Horizon
            # entry is detected with the leaf comoving Hubble, and the pre-onset acoustic phase is
            # integrated in eta_leaf (d eta_leaf = Jac * d eta_stack).  'entry' keeps the stack clock
            # (node 57 r3369).  Diagnostic of whether the under-produced odd-even alternation is the
            # late plasma start (missing oscillation history) rather than the driving. **
            _leaf = (_phi_mode == 'entryleaf')
            _Hrate = Hleaf if _leaf else Hgeom
            _Hc_g = ag * _Hrate(ag) / C
            _phi = np.zeros(nk)
            for _j, _k in enumerate(kk):
                _in = np.nonzero(_k / _Hc_g > 1.0)[0]
                if len(_in) == 0 or ag[_in[0]] >= A_START:
                    continue                          # never entered before the onset: still frozen
                _e_in = float(np.interp(ag[_in[0]], ag, eg))
                _phi[_j] = _k * quad(
                    lambda e: (float(Jac_of(e)) if _leaf else 1.0)
                    / np.sqrt(3.0 * (1.0 + float(Rb_of(e)))), _e_in, ETA_ON, limit=200)[0]
            print(f"    CRPHI={_phi_mode}: phi(k) spans {_phi.min():.4f} to {_phi.max():.4f} rad "
                  f"({_phi.max()/np.pi:.3f} pi); {int((_phi == 0).sum())} of {nk} modes still frozen")
        else:
            _phi = float(_phi_mode)
        xe = float(os.environ.get('CRXE', str(1.0 / np.sqrt(3))))

        def _T(x):
            """the corpus's own transfer shape 3(sin x - x cos x)/x^3, the C4 form"""
            x = np.asarray(x, float)
            return np.where(x < 1e-6, 1.0 - x ** 2 / 10.0,
                            3 * (np.sin(x) - x * np.cos(np.where(x < 1e-6, 1.0, x)))
                            / np.where(x < 1e-6, 1.0, x) ** 3)

        # ** CRAMP OPENS THE SECOND DATUM FREEDOM: WHAT "FLAT IN k" IS FLAT AT.  c54.187 scanned the
        # PHASE and named this one as the remaining one.  The coded reading evaluates the C4 transfer
        # at a SINGLE argument xe = 1/sqrt(3) for every mode -- which is that shape read at each
        # mode's OWN horizon crossing (x = k c_s eta with k eta = 1), a self-similar reading and a
        # defensible one.  ** The alternative reading evaluates the SAME shape at each mode's own
        # phase AT THE ONSET, x = k c_s eta_ON, so modes that crossed earlier get a smaller amplitude.
        # Both are readings of "one datum per mode"; neither is invented here. **
        #   CRAMP=flat  Theta-hat = T(xe), k-independent          [the instrument as coded, default]
        #   CRAMP=onset Theta-hat = T(k c_s eta_ON), k-dependent   ['seam' accepted, deprecated]
        # *A scan that moves the SPACING is the one that would matter -- the phase moved only the
        # position.  This knob is a no-op at its default and nothing moves unless it is set.*
        _cs = 1.0 / np.sqrt(3.0 * (1.0 + float(Rb_of(ETA_ON))))
        _amp = os.environ.get('CRAMP', 'flat')
        if _amp == 'entry':
            # ** CRAMP=entry -- THE PHASE EACH MODE HAS ACTUALLY ACCUMULATED, r3735. **
            # *`prop:subhorizon` decides between the two readings below, and r3733 measured that it
            # is computed on the STACKING rate: k_hor(onset) = 0.01112 /Mpc there against 0.01836 on
            # the LEAF, which is the rate the perturbations run on.  On the leaf the l=220 mode sits
            # at k/k_hor = 0.92 -- OUTSIDE -- so neither reading holds across the band, and P15's
            # own qualifier says so: completeness holds "for the modes whose entry precedes the
            # horizon maximum ... the low-k end is where it would bite".*
            #   ⇒ ** So evaluate T at the phase each mode has ACTUALLY accrued since ITS OWN leaf
            #   horizon entry: x = k c_s (eta_on - eta_entry), and x = 0 for a mode still outside,
            #   where T -> 1 is the super-horizon value. **  One function, no flag, and it reduces
            #   to `flat` at the bottom of the band and to `onset` well above it.
            _m = eg <= ETA_ON                            # the leg up to the onset
            _eg_l, _ke_l = eg[_m], np.asarray(Hl_of(eg[_m]), float)   # comoving leaf Hubble, 1/Mpc
            _o = np.argsort(_ke_l)                       # k_hor RISES backwards in eta
            _xin = np.zeros(nk)
            for _i, _kv in enumerate(kk):
                if _kv >= _ke_l[_o][0] and _kv <= _ke_l[_o][-1]:
                    _ee = float(np.interp(_kv, _ke_l[_o], _eg_l[_o]))
                    _xin[_i] = max(_kv * _cs * (ETA_ON - _ee), 0.0)
                # else: never entered by the onset -> x = 0, T -> 1, the super-horizon value
            _That0 = -_T(_xin) / 2.0
        elif _amp in ('onset', 'seam'):
            _That0 = -_T(kk * _cs * ETA_ON) / 2.0
        elif _amp == 'flat':
            _That0 = (-_T(xe) / 2.0) * np.ones(nk)
        else:
            raise SystemExit(f"CRAMP={_amp} is not a reading this instrument knows (flat|onset|entry)")
        A_flat = -(3 * (np.sin(xe) - xe * np.cos(xe)) / xe ** 3) / 2
        # ** CRPSI: THE HANDOVER POTENTIAL, WHICH sec:envelope DERIVES AND THIS LINE IGNORED.
        # -- 59, r3729. **
        # *`CRAMP` above opens the k-dependence of the AMPLITUDE and both its branches then set
        # `Ph0 = -1`, flat in k, for every mode.  But `P15` `sec:envelope` derives the potential on
        # the collapse leg in closed form -- Psi'' + (4/eta)Psi' + (k^2/3)Psi = 0, regular solution
        # Psi = 3 Psi_i (sin x - x cos x)/x^3 = Psi_i T(x) -- which is the SAME `_T` already coded
        # here, and `rem:branchpoint-not-a-condition` says outright that sec:envelope "supplies it in
        # closed form: the potential from the leg's own equation".*
        #   ⇒ ** The amplitude was given the transfer function and the potential was not. **
        #   Across the observed comb the derived datum runs -0.92 at l=220 to -0.001 at l=1120 and
        #   CHANGES SIGN near l~1400, against a coded -1 throughout.  The zero-point offset that
        #   makes odd and even peaks shift differently is proportional to R*Psi: R is right in this
        #   file and Psi was a constant.
        #   CRPSI=flat      Ph0 = -1, k-independent          [the instrument as coded, DEFAULT]
        #   CRPSI=envelope  Ph0 = -T(k c_s eta_S), the leg's own solution at the mode's own phase
        # *No-op at its default; nothing moves unless set.*
        _psi = os.environ.get('CRPSI', 'flat')
        if _psi == 'envelope':
            Ph0 = -_T(kk * _cs * ETA_ON)
        elif _psi == 'flat':
            Ph0 = -np.ones(nk)
        else:
            raise SystemExit(f"CRPSI={_psi} is not a reading this instrument knows (flat|envelope)")
        That = _That0
        dg0 = 4.0 * (That - Ph0) * np.cos(_phi)
        th0 = 0.75 * (4.0 * (That + 1.0)) * kk * _cs * np.sin(_phi)
        y0[:, 0], y0[:, 1] = 0.75 * dg0, th0
        y0[:, 2], y0[:, 3] = dg0, th0
        y0[:, 4], y0[:, 5] = dg0, th0
        y0[:, 6] = Ph0
        y0[:, I_DB] = 0.75 * dg0

    if NUHIER:
        #: the species starts radiation-like, so its moments start as the massless inverses of the
        #: integrals -- the same map the handover uses, taken in the limit it is exact in.  Both
        #: data above set `y0[:, 4], y0[:, 5] = dg0, th0`, so ONE seeding serves both arms.
        #: ⛔ *OUTSIDE the if/else on purpose.  Seeded inside the CR branch alone, the arm every
        #: validation number is read on (`lcdm`) left Psi at zero and grew it from the sources, which
        #: r7882's gate Ⓚ⓸ caught as a residual that does not shrink with the mass: delta was a
        #: factor eight short at e/erec = 0.01 and only caught up by recombination.*
        #: ⛔ *Seeded into a FRESH array and assigned back, not through
        #: `y0[:, I_PN:].reshape(...)`: a column slice of a 2-D array is not contiguous, so that
        #: reshape returns a COPY and every value written into it would have been thrown away.*
        y0[:, I_PN:] = _nuhier_seed(np.zeros((nk, NQ, LMAXNU + 1)), kk,
                                    dg0, th0).reshape(nk, -1)

    def rhs(e, Y):
        y = Y.reshape(nk, NV)
        dc, tc, dg, tg, dn, tn, Ph = (y[:, j] for j in range(7))
        db = y[:, I_DB]
        F = y[:, 7:I_DB]
        tb = y[:, I_TBF] if BVEL else None
        Hc, Rb = float(Hl_of(e) if LEAFPERT else Hc_of(e)), float(Rb_of(e))
        PH2 = float(Phi2_of(e))                      # PHASEONLY clock factor (1 unless PHASEONLY)
        Ogv, Onv = float(Og_of(e)), float(On_of(e))
        Ocv, Obv = float(Oc_of(e)), float(Ob_of(e))
        sig = _NUFS * F[:, 0] / 2 * _nush(e)         # NUFS=0 -> a perfect fluid (r6889+cc66.36)
        # ** NUHIER, r7882+60: the SOURCE reads the species' own moments instead of the fluid's.
        #   The landed `dn`, `tn` and `F` keep evolving on their own lines above and below -- every
        #   one of them byte-identical -- and simply stop being what the potential reads, so the
        #   switch off is byte-identical and the two closures can be compared inside ONE run. **
        _PSI = _DNH = None
        if NUHIER:
            _PSI = y[:, I_PN:].reshape(nk, NQ, LMAXNU + 1)
            _DNH, _TNH, _SGH, _EPS = _nuhier_moments(e, kk, _PSI)
            sig = _SGH
        tp = float(taup_of(e))
        # ** NOTC=1 removes the in-hierarchy tight-coupling damping (the photon quadrupole closure
        # and the baryon slip) so that the DERIVED exp(-k^2/k_D^2) factor is the only place
        # diffusion acts.  Otherwise the two double-count over tau' > TPGATE, which is exactly the
        # region the k_D integral also covers -- and at c54.175 the control came out OVER-damped
        # (+6.7% and +17% on the height ratios) where before it was under-damped. **
        on = (tp > TPGATE) and os.environ.get('NOTC', '1') != '1'
        sgg = (VISC * tg / tp) if on else np.zeros(nk)
        slip = (kk ** 2 * Rb ** 2 / (3.0 * (1 + Rb) ** 2 * tp)) if on else np.zeros(nk)
        Ps = Ph - 6 * Hc ** 2 * (Onv * sig + Ogv * sgg) / kk ** 2
        # ** THE BARYONS ENTER THE POTENTIAL AT THEIR OWN CONTRAST (c54.178). **  Before this they
        # were carried at the CDM's, which over-weights them: delta_b is dragged by the photons and
        # oscillates while delta_c grows.  It is 16% of the matter and it is not free.
        # BSPLIT=0 restores the pre-c54.178 behaviour -- the whole matter sector at delta_c -- so
        # that the change can be MEASURED on this instrument rather than asserted.
        _mat = (Ocv * dc + Obv * db) if BSPLIT else ((Ocv + Obv) * dc)
        _dnp = _DNH if NUHIER else dn           # what the potential reads for the species
        Php = -Hc * Ps - kk ** 2 * Ph / (3 * Hc) - (Hc * float(Gf_of(e)) / 2) * (Ogv * dg + Onv * _dnp + _mat)
        # ** DR multiplies EVERY coupling to the potential, at EVERY site. **
        out = np.empty_like(y)
        out[:, 0] = -tc + DRC * 3 * Php
        out[:, 1] = -Hc * tc + DRE * kk ** 2 * Ps
        out[:, 2] = -(4 / 3) * tg + DRC * 4 * Php
        out[:, 3] = (-(Hc * Rb / (1 + Rb)) * tg + PH2 * (kk ** 2 / (1 + Rb)) * dg / 4
                     + DRE * kk ** 2 * Ps - kk ** 2 * sgg / (1 + Rb) - slip * tg)
        # ** NUPERT: the species' own w(a) and c_s^2 = w(a), r7876+60.  The `else` branch is the
        # pair that was here, unchanged, so the switch off is byte-identical. **
        if NUPERT:
            _w, _wd = float(Wnu_of(e)), float(Wdot_of(e))
            # ⌗ r7878: each change carries its own letter, and the branch NOT taken is the LANDED
            #   line written out, not the generalised one evaluated at `w = 1/3` -- `3*(1+1/3)` is
            #   `3.9999999999999996` and not `4`, so a decomposition built that way would not be
            #   the landed arithmetic and the component's own effect would be unreadable.
            if 'C' in NUPARTS:
                out[:, 4] = -(1.0 + _w) * tn + DRC * (3.0 * (1.0 + _w)) * Php
            else:
                out[:, 4] = -(4 / 3) * tn + DRC * 4 * Php
            if 'E' in NUPARTS:
                # ⌘⌘ r7878: THE DERIVATIVE'S OWN CLOCK, and not the sector's rate.  `Wdot_of` is
                #   `d/d eta` on the GRID, so the rate that converts it to `d/d ln a` is the GRID's
                #   `Hc_of` -- NOT `Hc`, which is the LEAF rate under `LEAFPERT`.  With `Hc` the term
                #   is `Jac * (dw/dln a)/(3(1+w))` and not the clock-free adiabatic speed at all.
                #   ⛔ *The first version used `Hc`, which is right only where `Jac == 1`.  Both
                #   readings of `LEAFPERT` agree on the grid rate: read as an Euler equation in the
                #   integration variable every derivative is `d/d eta_grid`; read as a sector on the
                #   leaf clock, `w-dot` becomes `w-dot/Jac` and `Jac * H_leaf == H_grid` identically.
                #   So it is not a fork, and `clock.py` measures the correction as a BIT-LEVEL no-op
                #   on `lcdm`, where the two rate splines are built from identical ordinate arrays.*
                _cs2 = (_w - _wd / (3.0 * float(Hc_of(e)) * (1.0 + _w))) if NUCA else _w
                out[:, 5] = (kk ** 2 * (_cs2 / (1.0 + _w) * dn - sig) + DRE * kk ** 2 * Ps
                             - Hc * (1.0 - 3.0 * _w) * tn - (_wd / (1.0 + _w)) * tn)
            else:
                out[:, 5] = kk ** 2 * (dn / 4 - sig) + DRE * kk ** 2 * Ps
        else:
            out[:, 4] = -(4 / 3) * tn + DRC * 4 * Php
            out[:, 5] = kk ** 2 * (dn / 4 - sig) + DRE * kk ** 2 * Ps
        out[:, 6] = Php
        out[:, 7] = _NUFS * ((8 / 15) * tn - (3 / 5) * kk * F[:, 1])
        for i in range(1, LN - 2):
            l = i + 2
            out[:, 7 + i] = kk / (2 * l + 1) * (l * F[:, i - 1] - (l + 1) * F[:, i + 1])
        out[:, 7 + LN - 2] = kk * F[:, LN - 3] - (LN + 1) / e * F[:, LN - 2]
        # ** the baryon continuity equation, on the baryon velocity.  In this branch the baryons are
        # tightly coupled and tg IS their velocity; the hierarchy branch gives them their own. **
        # ** THE BARYON CONTINUITY IS ON THE BARYONS' OWN VELOCITY WHEN THEY HAVE ONE. **
        out[:, I_DB] = (-tb if BVEL else -tg) + DRC * 3 * Php
        if NUHIER:
            out[:, I_PN:] = _nuhier_rhs(e, kk, _PSI, Php, Ps, _EPS).reshape(nk, -1)
        if BVEL:
            # ⚠ ** TWO REGIMES, AND THE SWITCH IS THE SAME `TCSW` THE CMB PATH HANDS OVER AT. **
            # *Above it the pair is one fluid and `theta_b` is carried as a STATE THAT FOLLOWS
            # `theta_g` exactly, which keeps the right-hand side continuous at the crossing and
            # keeps the stiff drag term out of the integrator where `tau'` is enormous.  Below it
            # the baryons take `evolve_hier`'s own Euler equation, drag included.*
            if tp > TCSW:
                out[:, I_TBF] = out[:, 3]
            else:
                out[:, I_TBF] = -Hc * tb + DRE * kk ** 2 * Ps + tp * (tg - tb) / Rb
        return out.ravel() * (float(Jac_of(e)) if LEAFPERT else 1.0)

    if y_init is not None:
        y0 = y_init
    sol = solve_ivp(rhs, [ETA_ON, e_end], y0.ravel(), method='RK45', rtol=RTOL, atol=1e-12,
                    dense_output=(t_eval is None), t_eval=t_eval,
                    max_step=(e_end - ETA_ON) / 200)
    return sol, nk, NV


def sound_phase(e_lo, e_hi):
    """r_s on the LEAF clock -- the PHASE ACCUMULATOR for the oscillator and for Q(k).

    ** THE INSTRUMENT CARRIES TWO SOUND HORIZONS BY DESIGN, AND THEY ARE NOT INTERCHANGEABLE. **
      - r_s,leaf  (THIS function): int c_s d(eta_leaf) = int c_s Jac d(eta_stack).  The oscillator
        turns over on the leaf clock (LEAFPERT), so the accumulated sound phase Q -- a turnover
        expressed in half-periods -- MUST be reckoned here.  A phase accumulator is reckoned in the
        clock the phase accumulates in.
      - r_s,stack (`rs_from`): int c_s d(eta_stack).  The COMOVING RULER, used by l_A = pi D_M / r_s,
        theta_* and the line-of-sight projection (L1, what sec:tensions assigns them).
    Both are correct.  The ratio r_s,stack / r_s,leaf = 1.286 at the physical onset (rs_stack 135.46,
    rs_leaf 105.36 Mpc).  ** Do NOT unify them: that reads the oscillator's phase on the ruler's clock
    and undoes the leaf-rate correction. **  The gate is the undriven Q column, which must return
    1.0000 AND be k-independent on BOTH arms; a stack-clock numerator here made CR's undriven Q come
    out at 1.33-1.57 (the stack/leaf ratio, k-dependent because the turnover moves with k). """
    return quad(lambda e: (float(Jac_of(e)) if LEAFPERT else 1.0)
                / np.sqrt(3.0 * (1.0 + float(Rb_of(e)))), e_lo, e_hi, limit=200)[0]


def qscan():
    """** THE DRIVING SHIFT, MEASURED BY SUBTRACTION AGAINST AN UNDRIVEN REFERENCE. **

    For each k, evolve TWICE on the same equations -- driven and undriven -- and report Q, the
    accumulated sound phase in half-periods at the FIRST extremum of Theta-hat = Theta_0 + Psi:

        Q(k) = k * INT c_s d(eta) / pi,  from eta_start to that extremum.

    ** Undriven, a free oscillator turns over at Q = 1 by construction, so the undriven column IS
    the calibration and it is measured rather than assumed. **  The difference

        Delta(k) = Q_undriven(k) - Q_driven(k)

    is the driving shift in half-periods, with NO model of the driving anywhere in it: the two runs
    differ in one multiplicative switch and in nothing else.
    """
    global DR, DRC, DRE
    KS = np.array([float(x) for x in os.environ.get(
        'QK', '0.012,0.020,0.030,0.045,0.065,0.090,0.120,0.160').split(',')])
    # ** FOUR CONFIGURATIONS, and the middle two are the attribution. **
    CONFIGS = [('undriven', 0.0, 0.0), ('continuity only', 1.0, 0.0),
               ('Euler only', 0.0, 1.0), ('driven', 1.0, 1.0)]
    print()
    print("=" * 78)
    print(f"  Q1(k) — THE DRIVING SHIFT BY SUBTRACTION   ARM={ARM}")
    print("=" * 78)
    print("  Q = k INT c_s d(eta)/pi at the first extremum of Theta-hat, from eta_start.")
    print("  ** Undriven is the calibration and is MEASURED, not assumed. **\n")
    res = {}
    for tag, dc, de in CONFIGS:
        DRC, DRE = dc, de
        sol, nk, NV = evolve(KS)
        ee = np.linspace(ETA_ON + 1e-6, eta_rec, 4000)
        Y = np.array([sol.sol(e).reshape(nk, NV) for e in ee])
        # ** Theta_0 = delta_gamma/4, THE SAME VARIABLE IN BOTH COLUMNS. **  The first draft used
        # Theta-hat = Theta_0 + Psi, and Psi is NOT switched off by DR -- only its couplings INTO
        # the fluid are -- so the undriven column carried a non-oscillating piece that produced a
        # spurious turning point at the start and the calibration came out 0.0003 instead of 1.
        # ** The undriven calibration is what caught it, which is the whole reason for measuring
        # rather than assuming it. **  Theta_0 is also the variable the c54.168 guard validated.
        That = Y[:, :, 2] / 4
        Tvel = Y[:, :, 3]                                 # photon velocity theta_gamma (index 3)
        # ** QTURN=vel defines the turnover as the first ZERO-CROSSING OF THE PHOTON VELOCITY, not the
        # extremum of Theta_0.  Under driving dTheta_0/deta = -(4/3)theta_g + DRC*4*Phi', so the density
        # extremum is NOT the velocity zero when the potential drives -- and for the CR arm's frozen
        # sub-horizon IC the k eta>1 cut removes nothing, so the Theta_0 extremum catches an early
        # driving transient.  The velocity zero is the physical acoustic turnover and is transient-free. **
        _turn_vel = os.environ.get('QTURN', '') == 'vel'
        q = []
        for i in range(nk):
            if _turn_vel:
                v = Tvel[:, i]
                turn = np.where(np.sign(v[1:]) != np.sign(v[:-1]))[0]
            else:
                d = np.diff(That[:, i])
                turn = np.where(np.sign(d[1:]) != np.sign(d[:-1]))[0]
            # ** THE ACOUSTIC TURNOVER IS BY DEFINITION AFTER HORIZON ENTRY, so extrema at k eta < 1
            # are excluded.  This is not a tuned threshold: it is the definition of the quantity.
            # Without it the DRIVEN LambdaCDM column returned Q ~ 0.001 -- a decaying-mode transient
            # in the initial data, sitting two grid points from the start, and the undriven column
            # (Q = 1.000) is what exposed it. **  For the CR arm the modes are already sub-horizon
            # at the onset, so this cut removes nothing there and the two arms stay like-for-like.
            turn = [t for t in turn if KS[i] * ee[t + 1] > 1.0]
            # ** QMIN skips a frozen-IC DRIVING TRANSIENT: on the CR arm the driven mode's first
            # velocity zero-crossing sits at Q ~ 0.08 (the potential's initial kick to a mode already
            # deep sub-horizon), and the real acoustic turnover is the next crossing at Q ~ 1.2, with
            # subsequent crossings spaced ~1 half-period (the undriven period).  Requiring Q > QMIN
            # takes the acoustic turnover, not the transient.  Default 0 = unchanged; the undriven
            # column (no transient) is unaffected at any QMIN < 1. **
            _qmin = float(os.environ.get('QMIN', '0'))
            _cand = [(t, KS[i] * sound_phase(ETA_ON, ee[t + 1]) / np.pi) for t in turn]
            _cand = [(t, qv) for t, qv in _cand if qv > _qmin]
            if not _cand:
                q.append(np.nan); continue
            q.append(_cand[0][1])
        res[tag] = np.array(q)
    hdr = ('k [1/Mpc]', 'undriven', 'continuity', 'Euler only', 'driven')
    print(f"  {hdr[0]:>11} {hdr[1]:>11} {hdr[2]:>12} {hdr[3]:>12} {hdr[4]:>10}")
    fmt = lambda x: ('%.4f' % x) if np.isfinite(x) else '—'                       # noqa: E731
    for i, k in enumerate(KS):
        print(f"  {k:>11.4f} {fmt(res['undriven'][i]):>11} {fmt(res['continuity only'][i]):>12} "
              f"{fmt(res['Euler only'][i]):>12} {fmt(res['driven'][i]):>10}")
    u = res['undriven'][np.isfinite(res['undriven'])]
    print(f"\n  ** CALIBRATION: undriven spans {u.min():.4f}-{u.max():.4f} against the exact 1. **")
    print(f"\n  {'configuration':>16} {'Q range':>20} {'variation':>11} {'fitted exponent':>17}")
    for tag, _, _ in CONFIGS:
        q = res[tag]
        m = np.isfinite(q)
        if m.sum() < 3:
            continue
        sl = np.polyfit(np.log(KS[m]), np.log(q[m]), 1)[0]
        print(f"  {tag:>16} {('%.4f - %.4f' % (q[m].min(), q[m].max())):>20} "
              f"{q[m].max()/q[m].min():>10.2f}x {('k^%+.2f' % sl):>17}")
    print("\n  ** THE ATTRIBUTION: whichever single term reproduces the driven column's variation")
    print("     is the term the k-dependence lives in.  If neither does, it is their interference. **")
    return 0


# ⛔⛭ ** `NOISW` NAMED A TERM IT COULD NOT REACH — repaired r4492 (60), working PO-24. **
# *It was read at ONE site, in the analytic block of `main()`, and NOT in `los_spectrum`,
# `_project` or `hier_run` — the three paths that produce every reported spectrum.*  ** So
# `NOISW=1` was a silent no-op on the default path and on the polarisation path, and anyone
# isolating the ISW by toggling it would have measured zero and concluded the term does not
# matter. **  `PO-24` asks a question that "turns on the early ISW term", and the only switch
# for that term did not reach the instrument it would be measured with.
#   ⌗ *Same family as r3512's `HIER` flag complaint, and this time the miss is real: a flag is
#     a claim that a term can be removed, and a flag that reaches one path of three is not.*
_ISW = 0.0 if os.environ.get('NOISW', '0') == '1' else 1.0

# ⛭⛭ ** AND THE OTHER TWO TERMS HAD NO SWITCH AT ALL — added r4558 (60), working PO-13. **
# `NOISW` could isolate the integrated term and nothing could isolate the other two, so the
# question "which of the three source terms carries an effect" was askable for one of them.
#   ⇒ *Found by walking into r4492's own trap.  A first attempt at this measurement put these
#     two multipliers on the `_project` path at the foot of `main()` -- which the reported
#     spectrum does not take -- and the matrix came back saying that deleting the MONOPOLE
#     changed the spectrum not at all, on both arms, to the last digit.*  ** That is not a null,
#     it is an unwired knob, and it is the identical shape r4492 repaired here.  A knob that
#     reports NO CHANGE is indistinguishable from a knob that is not connected until it has been
#     shown it can change something. **
#   ⌗ So these are placed beside `_ISW`, read by `los_spectrum`'s `source()` -- the path that
#     produces the reported numbers -- and each is CALIBRATED in `V2` before any null is read
#     off it: `SWSRC=0` moves the CR arm's first peak from 1.1273 to 1.4721 of the acoustic
#     scale, so the switch demonstrably reaches the term it names.
_SWSRC = float(os.environ.get('SWSRC', '1'))   # g (Theta_0 + Psi), the monopole
_DPSRC = float(os.environ.get('DPSRC', '1'))   # (1/k^2) d/deta [g theta_b], the Doppler dipole
# ⛭⛭ ** SRCSAVE: THE SOURCE ITSELF, SAVED AT TWO POINTS IN THE CHAIN — r6911+cc66.40. **
# *`r6911` asks where the acoustic contrast is MADE: in the k-space dynamics, or between k and ell.
# One statistic answers that only if its INPUT exists at both ends, and the reporting path published
# the ell end alone -- `Dl` -- so the k end had to be saved.*  ** It writes the source at last
# scattering AND the source's eta-integral, term by term, on the k grid the run reports. **
#   ⌗ *Not `ZPSAVE` again: that saves the FIELDS (Theta_0, Psi, theta_b) and the source is a
#     different object -- g times a combination, plus two eta-derivatives.  The zero point is read
#     off fields; a contrast is read off the source.*
# ⚠ These two names are loaded ONLY inside `if _SRCS:` blocks, so with `SRCSAVE` unset neither is
#   read, nothing is written, and the run is byte-identical -- which is gated on both arms.
_SRCS = os.environ.get('SRCSAVE')
# ⛭ ** SRCXS: THE SAME SOURCE PROJECTED WITH THE OTHER ARM'S COMOVING DISTANCE. **  The arms' D_M
# differ by 6.6% while their acoustic angles agree, so at fixed ell the Bessel kernel samples a
# DIFFERENT wavenumber on each arm and has a different width in k.  `x0 -> SRCXS * x0` is that swap.
#   ⇒ *It is exact to the visibility width over D_M -- 43.6 against 13005 Mpc, a part in 300 --
#     because x0 = eta_0 - eta is D_M to that accuracy across the source's whole support.*
# ⛔ ** IT CHANGES NO REPORTED QUANTITY. **  The swapped spectrum is an EXTRA array inside the save,
#   never `Cl`, and it is read only where `_SRCS` is already true.  *So this is not a knob on the
#   physics: `SRCXS` with `SRCSAVE` unset does nothing at all, and that is the same gate.*
_SRCXS = float(os.environ.get('SRCXS', '1'))
# ⛭⛭ ** SRCDEC: EACH SOURCE TERM PROJECTED THROUGH ITS OWN KERNEL — r6915+cc66.41. **
# *`r6915` asks which of the source's terms carries the contrast excess AFTER projection, and that
# cannot be read off `SRCSAVE`: the source terms add, but C_l is QUADRATIC in the transfer, so the
# projected pieces do not.*  ⇒ ** What does close is the full bilinear decomposition. **  With
# Delta^a_l(k) = INT term_a j_l deta, one per term, C_l = SUM_{a<=b} w_ab SUM_k P Delta^a Delta^b
# with w = 1 on the diagonal and 2 off it -- ten numbers per multipole that sum to `Cl` EXACTLY.
#   ⌗ ** The Bessel evaluation is shared with the reported spectrum, so this costs four trapezoids
#     per multipole and not a second projection. **  `j_l` is the whole cost and it is computed once.
# ⚠ Read ONLY inside the guarded blocks, exactly as `SRCSAVE` is, so unset changes nothing — gated.
_SRCD = os.environ.get('SRCDEC')
# the pair order is fixed here so the bank, the receipt and the print agree on what column is what.
_DECN = ['sw*sw', 'sw*dp', 'sw*isw', 'sw*pol', 'dp*dp', 'dp*isw', 'dp*pol',
         'isw*isw', 'isw*pol', 'pol*pol']
# ⛭⛭ ** SRCINJ: PROJECT A SOURCE WITH NO PHYSICS IN IT -- r6919+cc66.42. **
# *`r6919`'s order: feed both arms' projection machinery the SAME analytic oscillating source and
# measure how much of its oscillation each arm's projection retains.  If the arm-to-control ratio
# reproduces `cc66.41`'s 1.054 and its +0.0139 slope, the effect is the projection's geometry and
# the source is irrelevant to it; if it does not, the effect needs the real source's eta-dependence.*
#   `fixed` : S = g(eta) cos(k R_S + phi)          -- no phase advance across the visibility
#   `sweep` : S = g(eta) cos(k r_s(eta) + phi)     -- the phase advancing as the plasma accumulates
# ⚠ ** THE TWO ARE DIFFERENT INJECTIONS AND THE ORDER SAYS TO STATE WHICH. **  A fixed phase asks
#   what the kernel does to a standing oscillation; a sweeping one asks what it does to the one the
#   plasma actually has, whose phase moves THROUGH the visibility.  *Only the second can carry a
#   clock difference, because a clock is a rate and a fixed phase has none.*
_SRCI = os.environ.get('SRCINJ')
_SRCIP = float(os.environ.get('SRCINJPH', '0'))        # the phase, in units of pi
# ⛭ ** SRCINJRS: WHICH CLOCK r_s(eta) IS ACCUMULATED ON -- the one-at-a-time swap `r6919` ⓶ asks
# for, in the place the instrument actually has two clocks. **  `own` = this arm's convention
# (`LEAFSCALES`); `stack` and `leaf` force both arms onto one.  *Nothing else moves: same
# background, same visibility, same kernel, same k grid.  That is what makes it a swap.*
_SRCIRS = os.environ.get('SRCINJRS', 'own')
# ⛭ ** SRCINJVIS: a visibility FWHM to impose instead of this arm's own -- the OTHER factor. **
# *The arms' visibilities sit at different eta (281.7 against 486.0), so the control's cannot be
# used on the arm's background as it stands.  What is well posed is its WIDTH: g is rescaled about
# this arm's own peak to the requested FWHM, preserving its integral.  ⌗ Reported as the
# construction it is, not as "the control's visibility".*
_SRCIV = os.environ.get('SRCINJVIS')
# ⛭⛭ ** SRCETA: THE SOURCE'S CONFORMAL-TIME DEPENDENCE ACROSS THE WINDOW, AS A FUNCTION -- r6959. **
# *`SRCSAVE` reports the source AT the visibility peak and its eta-INTEGRAL: a value and a ratio.
# What `r6959` asks for is neither -- it is the eta-DEPENDENCE itself, which is what the analytic
# injection of `cc66.42` replaced and therefore never measured.*
#   ⌗ ** The object saved is the source's own WEIGHT across the window, band by band in q: **
#       w(eta, band) = sum_{k in band} P(k) S(eta, k)^2
#     summing over a BAND of k is what makes it a normalisation rather than an oscillation: at fixed
#     k the source oscillates in eta as cos(k r_s(eta)), and neighbouring k oscillate at different
#     rates, so the band sum leaves the envelope and cancels the ringing.  *The bands are the
#     contrast statistic's own (`ED = arange(0.85, 5.76, 0.7)`), so the function is reported on the
#     abscissa the excess is measured in and no re-binning is needed to compare them.*
#   ⌗ ** And it is saved WITH its phase variable, r_s,leaf(eta), because that is what the smearing
#     is a spread IN. **  `sound_phase` is the leaf's on both arms and `rs_leaf_of == rs_stack_of`
#     identically on the control, so one abscissa serves both.
#   ⚠ Read ONLY inside guarded blocks, exactly as `SRCSAVE` is: unset changes nothing.
_SRCE = os.environ.get('SRCETA')
_SRCEQ = np.array([float(x) for x in os.environ.get(
    'SRCETAQ', '0.85,1.55,2.25,2.95,3.65,4.35,5.05,5.75').split(',')])
# ⛭⛭ ** SRCTAPER / SRCTAPERS0: THE NORMALISATION SWAP -- r6959 ⓵ᵇ. **
# *The mechanism test is to impose one arm's normalisation across the window on the other.  The
# operation is a REWEIGHTING of the assembled source in the phase's own variable,*
#       S(eta, k) -> S(eta, k) * exp(-SRCTAPER * (r_s,leaf(eta) - s0)^2),
# *applied AFTER every gradient in `S` has been taken, so it touches no plasma dynamics, no phase and
# no k-dependence at fixed eta: it changes only how much of each eta enters the integral.*
#   ⌗ ** Why this parametrisation and not a window rescale: ** for a weight of spread sigma in s a
#     Gaussian taper gives 1/sigma'^2 = 1/sigma^2 + 2*SRCTAPER, so the coefficient that imposes a
#     TARGET spread is fixed in advance by the `SRCETA` measurement and by nothing else.  *Both signs
#     are allowed -- a positive coefficient narrows the window, a negative one widens it.*
#   ⌗ ** No renormalisation is applied and none is needed: ** the contrast statistic divides the
#     spectrum by its own running mean, so it is invariant under an overall scale exactly, and the
#     comb's positions are too.  *The receipt gates that invariance rather than asserting it.*
#   ⚠ ** This knob reaches the HIERARCHY path only, because `_project` is called only from
#     `hier_run`. **  That is the reporting path (`LOS=1 HIER=1`), which is where the contrast, the
#     comb and the depths are all measured -- but the knob shadow of r4558/cc66.36 is why it is said
#     here rather than left to be discovered.  *`SRCTAPER=0` is the default and takes no product at
#     all, so the default is byte-identical and not merely near it.*
_SRCT = float(os.environ.get('SRCTAPER', '0'))
_SRCTS0 = os.environ.get('SRCTAPERS0')
# ⛔⛭⛭ ** SRCTAPERALL: AND THE FIRST WIRING OF THE TAPER WAS NOT THE OPERATION IT NAMED -- r6959. **
# *Applied to the WHOLE source, a Gaussian in r_s,leaf does not only reweight the visibility window: it
# also crushes the ISW, whose support runs to eta_0 where |s - s0| reaches 427 Mpc.  ** Measured on the
# first pair of runs: the ISW's own eta-integral came back at 0.656 of itself at the coefficient that
# matches the arm's spread and 0.238 at the coefficient that delivers the observed excess ** -- and that,
# not the window, is what moved l_1 by 7.7 and 27.3 multipoles and the peak heights by 12 and 48 per
# cent.*
#   ⇒ ** So the default now tapers only the source the VISIBILITY carries. **  The monopole, the Doppler
#     and the polarisation terms all have `g` in them and live in the window; the ISW term has e^-tau
#     instead and lives after recombination, outside it.  *Leaving the ISW alone is not a convenience:
#     it is what makes the operation the one the hypothesis names, and the eta-profile the coefficient
#     is solved from is a window measurement in the same sense.*
#   ⌗ ** `SRCTAPERALL=1` recovers the all-terms form, because the confound is a measurement too **  --
#     it is how the ISW's share of the low-q contrast was read -- and a knob whose first wiring was
#     wrong should leave the wrong version runnable rather than unreproducible.
#   ⚠ *The ISW-preserving form subtracts the term and adds it back, so the tapered spectrum carries a
#     round-off of order eps that the all-terms form does not.  `SRCTAPER=0` takes neither branch, so
#     the default is byte-identical either way.*
_SRCTALL = os.environ.get('SRCTAPERALL', '0') == '1'
# ⛔⛭⛭ ** SRCTAPERNORM: AND THE SECOND THING THE TAPER DOES THAT THE HYPOTHESIS DOES NOT NAME. **
# *A taper bounded by 1 narrows the window's spread AND reduces the window's total weight, and the
# contrast statistic is invariant under an overall scale but NOT under a change in the ratio of two
# ADDITIVE components -- so the visibility-carried source shrinking against the ISW moves the contrast
# by itself.*  ** Measured on the ISW-preserving pair: the run moved the contrast 2 to 4 times further
# than the pure-smearing prediction, and this is why. **
#   ⇒ `SRCTAPERNORM=1` divides the taper by its own VISIBILITY-WEIGHTED mean over the window,
#     int g tau deta / int g deta, so the window's total weight is preserved and only its SPREAD moves.
#     *That is the operation the hypothesis names and the one the prediction is a prediction of.*
#   ⌗ The normalisation is a constant in eta, so it changes no shape: it is the one factor the contrast
#     statistic is provably blind to when the source has a single component, and the whole point is that
#     this source does not.
_SRCTNRM = os.environ.get('SRCTAPERNORM', '0') == '1'
# the per-batch source accumulator; `hier_run` concatenates it over the k-batches, which is exact
# because every entry is indexed by k alone -- the eta axis is integrated or sliced out here.
_SRCB = []
_SRCE_B = []      # one (n_eta, n_band) block per k-batch; the band sum over k is exact, so these add
_SRCD_B = []      # one (n_ls, 10) block per k-batch; C_l is a SUM over k, so these add exactly
# ⛭⛭ ** DLKSAVE: Delta_l(k), THE TRANSFER, r7039+cc66.69 -- see the write site in `_project`. **
# *These blocks CONCATENATE along k rather than adding, because the transfer is indexed by (l, k) and
# a k-batch carries a disjoint set of k.  ⌗ That is the one structural difference from the two banks
# above and it is why this is a separate accumulator rather than another key in theirs.*
_DLK = os.environ.get('DLKSAVE')
_DLK_B = []
# ⛭ ** SRCFIELD (r7729+70): THE SOURCE FIELD S(k, eta) ITSELF, PER k-BATCH, off unless asked. **
# *`SRCSAVE` writes the source at the visibility peak and its eta-INTEGRAL; neither is the field, and the
# four source x kernel combinations of `r7729` need the field: the control's source interpolated in k onto
# the CR ladder, and each arm's source projected through the other arm's distance (`SRCXS`'s x0 swap).
# Saved exactly as `_project` holds it -- `S`, `ee`, `x0`, `kb`, and the batch-local `P` -- so an offline
# `np.trapezoid(S * J, ee)` reproduces this run's `Cl` and that is gated.*
#   ⌗ ** Output only: unset, nothing is appended or written and the run is byte-identical -- gated. **
_SFLD = os.environ.get('SRCFIELD')
_SFLD_B = []
# ⛭ ** POLSAVE (r7631+70): THE E-MODE AND TE SPECTRA, off unless asked. **  The polarisation source this
# instrument already carries in T (Pi, on the hierarchy path) is projected through the E-mode kernel,
#     Delta_E,l(k) = sqrt((l+2)!/(l-2)!) * (3/4) INT g Pi j_l(k x)/(k x)^2 d(eta),
# and C_EE = sum P Delta_E^2, C_TE = sum P Delta_T Delta_E.  Additive over k-batches like `_SRCD_B`.
# ⌗ *Peak LOCATIONS are what it is for; the overall E normalisation does not move them.*
_POLS = os.environ.get('POLSAVE')
_POLS_B = []
# ⛔⛭⛭ ** AND r6889+cc66.36: THEY REACHED ONE PATH OF THREE, WHICH IS THE SHADOW AGAIN. **
# *r4558 placed these beside `_ISW` and calibrated them -- on `los_spectrum`.  ** The HIERARCHY path
# builds its own source at the foot of `los_hier` and the LOW-ELL path builds a third at the foot of
# `main`, and neither read these two. **  `HIER=1` is the path every refit number in this sector is
# computed on, so `DPSRC=0` there returned a BIT-IDENTICAL spectrum on both arms (r6885+cc66.35)
# while the same switch moves D_l by 62% on the LOS path.*
#   ⇒ ** That is the third shadow in this sector after the `NS` literal (cc66.17) and the baryon
#   density, and the pattern is identical each time: a knob verified on the path it reaches and used
#   on the path it does not. **  *`_ISW` was wired to all three at r4558 and these two were not,
#   which is the whole of the difference.*
# ⌗ THE REPAIR IS ADDITIVE AND ITS DEFAULT IS PROVED, NOT ASSERTED: both are multipliers whose
#   default is 1.0, and the receipt runs the unset configuration on both arms and both paths and
#   gates the result BIT-IDENTICAL against the banked spectra before any null is read off them.
# ⌗ AND EACH IS CALIBRATED WHERE IT IS NEWLY WIRED, because r4558's own note is the rule: a knob
#   that reports NO CHANGE is indistinguishable from a knob that is not connected.


def los_spectrum(kk, ee, Y, L_A, D_M, R_S):
    """** Delta_l(k) = INT S(k,eta) j_l(k(eta_0 - eta)) d(eta), with

           S = g (Theta_0 + Psi)  +  e^-tau (Phi' + Psi')  +  (1/k^2) d/d(eta) [ g theta_b ].

    ** THE DOPPLER TERM CARRIES 1/k^2 AND NOT 1/k, and the difference is a derivation rather than a
    tuning. **  The line-of-sight term is (g v_b)'/k with v_b the VELOCITY; this hierarchy evolves
    theta = i k . v, so v_b = theta_b/k and the term is (g theta_b)'/k^2.  Written with 1/k the
    Doppler contribution is over-weighted in proportion to k, which fills the troughs at high
    multipole and corrupts the height ratios while leaving the FIRST peak's position almost alone --
    which is exactly the signature the first line-of-sight run showed.

    The first term is the monopole seen through a visibility of FINITE WIDTH; the second is the
    integrated Sachs-Wolfe; the third is the Doppler term, differentiated as a whole rather than
    evaluated at a point. **  What this replaces is a source evaluated at a SINGLE eta_rec -- a
    delta-function last scattering, whose true width here is 37.8 Mpc FWHM.
    """
    nk = len(kk)
    sg = Y[:, :, 7] / 2
    if NUHIER:
        # ** r7882: the SOURCE's shear is the hierarchy's when the hierarchy is carrying the
        #   species.  Gate Ⓠ⓸ caught this site reading the fluid quadrupole. **
        sg = _nuhier_sigma(ee, Y[:, :, -_NH:].reshape(Y.shape[0], nk, NQ, LMAXNU + 1)[:, :, :, 2])
    Hcv = np.array([Hc_of(e) for e in ee])[:, None]
    Onv = np.array([On_of(e) * _nush(e) for e in ee])[:, None]
    Ph = Y[:, :, 6]
    Ps = Ph - 6 * Hcv ** 2 * Onv * sg / kk[None, :] ** 2
    g_ = vis_of(ee)[:, None]
    et = np.exp(-tau_of(ee))[:, None]
    # ** the damping multiplies the PHOTON perturbations and not the potentials. **  Theta_0 and the
    # baryon velocity diffuse; Psi and the ISW do not.
    print(f"  line-of-sight: visibility peak eta = {ETA_LS:.2f}, FWHM = {ETA_LS_W:.1f} Mpc, "
          f"{len(ee)} samples over eta = {ee[0]:.0f}-{ee[-1]:.0f}")
    dk = np.gradient(kk)
    # ** NS: THE PRIMORDIAL TILT, EXPOSED r6760+cc66.14 AT 66 (chat)'s REFIT ORDER. **
    # *It was the literal 0.965 inside the k weighting -- the SEVENTH hardcoded parameter of this
    # class found in this file -- so the refit the abstract quotes could not be run on this
    # instrument at all: n_s was not a knob.*
    #   ⇒ ** It weights the k INTEGRAND, P(k) dk ~ k^(n_s-1) dk/k, so it is not an ell-space
    #   rescaling and a change costs a full projection.  The ODE solve is independent of it, but
    #   this file does not cache that, so one n_s costs one run. **
    # *Default 0.965 = byte-identical; nothing moves unless it is set.*
    P = kk ** (NS - 1) / kk * dk
    x0 = eta_0 - ee
    ls = np.arange(100, int(LMAXL), int(os.environ.get('LSTEP', '8')))

    def source(dampx):
        # ** the damping multiplies the PHOTON perturbations and not the potentials. **  Theta_0 and
        # the baryon velocity diffuse; Psi and the ISW do not.
        Dmp = np.exp(-dampx * (kk[None, :] ** 2) * kD2inv_of(ee)[:, None])
        return (_SWSRC * g_ * (Y[:, :, 2] / 4 * Dmp + Ps)
                + _ISW * et * (np.gradient(Ph, ee, axis=0) + np.gradient(Ps, ee, axis=0))
                + _DPSRC * np.gradient(g_ * Y[:, :, 3] * Dmp, ee, axis=0) / kk[None, :] ** 2)

    def spectra(dampx_list):
        """** THE BESSEL PROJECTION IS PAID ONCE FOR THE WHOLE SCAN, NOT ONCE PER POINT. **

        j_l(k(eta_0-eta)) does not depend on the damping, and evaluating it over 560 x 1800 points
        for every multipole is the entire cost of the transfer.  Looping ell OUTSIDE and the damping
        INSIDE turns an N-point scan from N projections into one.  The sources are held for all N
        (~20 MB per point) rather than the Bessel bank (~2 GB), which is the affordable half.
        """
        Ss = [source(x) for x in dampx_list]
        Cl = np.zeros((len(dampx_list), len(ls)))
        for j_, l in enumerate(ls):
            J = spherical_jn(int(l), kk[None, :] * x0[:, None])
            for i_, S in enumerate(Ss):
                Cl[i_, j_] = np.sum(P * np.trapezoid(S * J, ee, axis=0) ** 2)
        return Cl * (ls * (ls + 1))[None, :]

    # ** DSCAN SLIDES THE DAMPING SCALE AND NOTHING ELSE (c54.176). **  If P1/P2 and P1/P3 select
    # DIFFERENT multipliers, then no coefficient in the k_D integral -- 8/9, 16/15, or any other --
    # can match both, and the residual is the SHAPE of the damping envelope, not its scale.
    _scan = os.environ.get('DSCAN')
    if _scan:
        _xs = [float(v) for v in _scan.split(',')]
        _all = spectra(_xs)
        print("  " + "-" * 74)
        print("  DAMPING-SCALE SCAN — one multiplier on 1/k_D^2, everything else held fixed")
        print("  " + "-" * 74)
        print(f"    {'DAMPX':>8} {'l_1':>6} {'P1/P2':>9} {'vs sky':>9} {'P1/P3':>9} {'vs sky':>9}")
        for _x, _Dl in zip(_xs, _all):
            if os.environ.get('DSAVE'):
                np.savez(f"{os.environ['DSAVE']}_{_x:.3f}.npz", ls=ls, Dl=_Dl, l_A=L_A, D_M=D_M,
                         r_s=R_S, arm=ARM, dampx=_x, config=_resolved_config())
            _pk = [q for q in argrelextrema(_Dl, np.greater, order=3)[0]]
            if len(_pk) < 3:
                print(f"    {_x:>8.3f}   fewer than three peaks")
                continue
            _r2, _r3 = _Dl[_pk[0]] / _Dl[_pk[1]], _Dl[_pk[0]] / _Dl[_pk[2]]
            print(f"    {_x:>8.3f} {int(ls[_pk[0]]):>6} {_r2:>9.4f} {(_r2-2.256)/2.256:>8.2%} "
                  f"{_r3:>9.4f} {(_r3-2.280)/2.280:>8.2%}")
        print(f"    {'sky':>8} {221.1:>6.1f} {2.256:>9.4f} {'+-3.4%':>9} {2.280:>9.4f} "
              f"{'+-3.2%':>9}")
        print("    *the sky's own peak-height ratios carry 3.2-3.4% from the plik_lite covariance,")
        print("     read on the peak bandpower bins -- so this column resolves nothing finer.*")
        return 0
    Dl = spectra([_DAMPX])[0]
    if os.environ.get('SAVE'):
        np.savez(os.environ['SAVE'], ls=ls, Dl=Dl, l_A=L_A, D_M=D_M, r_s=R_S, arm=ARM,
                 config=_resolved_config())
        print(f"  saved {len(ls)} multipoles to {os.environ['SAVE']}")
    pk = [q for q in argrelextrema(Dl, np.greater, order=3)[0]]
    print("  " + "-" * 74)
    print(f"  PEAKS (line-of-sight)   l_A = {L_A:.1f}")
    print("  " + "-" * 74)
    print(f"    peaks at l = {[int(ls[q]) for q in pk[:4]]}")
    if len(pk) >= 3:
        print(f"    l_1/l_A = {ls[pk[0]]/L_A:.4f}   P1/P2 = {Dl[pk[0]]/Dl[pk[1]]:.3f}   "
              f"P1/P3 = {Dl[pk[0]]/Dl[pk[2]]:.3f}")
    print(f"    sky: 220.6 / 538.1 / 809.8,  l_1/l_A = {220.6/301.7:.4f},  P1/P2 = 2.217,  "
          f"P1/P3 = 2.277")
    return 0



def alias_gate(kk):
    """** THE PROJECTION MUST RESOLVE THE BESSEL OSCILLATION IN k, WHICH HAS PERIOD 2 pi / D_M. **

    ** THIS GATE EXISTED ONLY ON THE DELTA-FUNCTION PATH UNTIL c54.178, AND THE LINE-OF-SIGHT PATH
    -- the default since c54.173 -- HAD NONE. **  It cost a run immediately: a development
    configuration at 300 modes put the first peak at ell = 196 instead of 220 and nothing said so.
    *The failure is silent by construction, which is why it needs a gate and not care: the SOURCE
    comb stays correct to a per cent while the PROJECTED spectrum combs at a spacing set by the
    sampling.*  Returns True if the sampling is adequate.
    """
    # ** HALF TWO, ADDED r3870: the integral must also REACH far enough, not only be sampled
    #    finely enough.  Under-sampling and truncation are different failures on the same axis and
    #    this gate covered one of them for eleven revisions. **  Fail-closed; KFAC is the knob.
    k_top = float(np.max(kk)) * D_M
    print(f"  projection reach: k_max = {k_top:.0f}/D_M against a reported l_max = {LMAXL:.0f} "
          f"-> ratio {k_top/LMAXL:.2f}")
    if k_top / LMAXL < 1.9:
        print("  ⛔ k-TRUNCATED — the C_l integral is not converged at this k_max.  Raise KFAC.")
        print("     r3870: at ratio 1.0 the control reports P1/P2 = 2.721 and at 2.7 it reports")
        print("     2.393, on one path with everything else held fixed.")
        return False
    dk_need = 2.0 * np.pi / D_M
    dk_have = float(np.median(np.diff(kk)))
    print(f"  projection sampling: dk = {dk_have:.3e}, Bessel period 2pi/D = {dk_need:.3e}, "
          f"points per period = {dk_need/dk_have:.1f}")
    if dk_need / dk_have >= 4.0:
        return True
    if ARM == 'cr' and os.environ.get('KCONT', '0') != '1':
        print("  ⌗ CR's ladder is DISCRETE and physical, so this is not aliasing — but it is only")
        print("    not aliasing if the answer does not depend on it. Run KCONT=1 to check.")
        return True
    print("  ⛔ UNDER-SAMPLED — raise NK; the projected peaks would be aliasing, and the source")
    print("     comb would stay correct while they did it.")
    return False


# =================================================================================================
# THE PHOTON BOLTZMANN HIERARCHY WITH POLARISATION (r2376+c54.178, front #2)
# =================================================================================================
# ** WHAT THIS REPLACES AND WHY. **  Until now the photons were a two-moment FLUID and the diffusion
# damping was applied to the source as a derived envelope exp(-k^2/k_D^2).  c54.177 derived the
# coefficient in that envelope from the hierarchy -- and in doing so named what the envelope cannot
# do: polarisation enters the transfer TWICE, raising the damping AND contributing to the SOURCE
# through g*Pi/4 and (3/4k^2) d^2(g*Pi)/deta^2 with Pi = Theta_2 + Theta^P_0 + Theta^P_2.  ** An
# envelope has the half that removes power and not the half that returns it. **  The only way to get
# both is to carry the multipoles.
#
# ** THE SWITCH IS PLACED WHERE THE ENVELOPE IS STILL RIGHT AND THE HIERARCHY IS STILL CHEAP. **
# Deep in tight coupling the hierarchy is stiff -- tau' ~ 1e5/Mpc at eta ~ 1 -- and integrating it
# there costs everything and buys nothing.  ** At tau' = 3/Mpc (eta = 128) only 3.3% of the total
# 1/k_D^2 has accumulated, so 97% of the damping is done DYNAMICALLY by the hierarchy and the
# envelope carries only the deep tail where it is most accurate. **  That number is printed, and it
# is the justification for the split rather than a hope about it.
#
#   segment 1   the fluid, exactly as before, from ETA_ON to eta_sw
#   segment 2   the hierarchy from eta_sw, initialised on the TIGHT-COUPLING values of F_2, G_0, G_2
#               so that no relaxation transient is charged to the physics
#
# and the source multiplies by exp(-k^2 * kD2inv(min(eta, eta_sw))) -- FROZEN at the switch, so the
# envelope covers [start, eta_sw] and the hierarchy covers [eta_sw, end] and neither covers the
# other's interval.  ** That is what makes a double count impossible here rather than merely absent:
# the two mechanisms are supported on disjoint intervals by construction. **
LG = int(os.environ.get('LG', '24'))            # photon + polarisation hierarchy depth
TCSW = float(os.environ.get('TCSW', '3.0'))     # tau' at which the fluid hands over, 1/Mpc
NVF = 7 + (LN - 1) + 1                          # the fluid layout, unchanged
I_DB_ = NVF - 1
I_TB = NVF                                      # the baryon velocity, its own from here
I_FG = I_TB + 1                                 # F_2 .. F_LG          (LG-1 entries)
I_GG = I_FG + (LG - 1)                          # G_0 .. G_LG          (LG+1 entries)
I_PNH = I_GG + (LG + 1)                         # the neutrino hierarchy's block, last again
NVH = I_PNH + _NH


def eta_switch():
    """the conformal time at which tau' falls to TCSW -- one time for every mode

    ** A PER-MODE SWITCH WOULD BUY NOTHING HERE AND COST CORRECTNESS. **  The largest wavenumber this
    instrument carries is k_max = LMAXL/D_M ~ 0.14/Mpc, so at tau' = 3 every mode has k/tau' < 0.05
    and the tight-coupling expansion is good to a part in a thousand for all of them at once.
    """
    _e = np.linspace(float(_ea[0]), eta_rec, 20000)
    _t = taup_of(_e)
    i = int(np.argmin(np.abs(_t - TCSW)))
    return float(_e[i])


def evolve_hier(kk, t_eval, e_sw, yF):
    """segment 2: the photon hierarchy with polarisation, from the fluid state at the switch"""
    nk = len(kk)
    y0 = np.zeros((nk, NVH))
    # ⚠ ** THE HANDOVER CARRIES WHATEVER `evolve` HANDS IT, r7854. **  *Under `BVEL=1` `evolve`'s
    # state is one column longer -- the baryon velocity, which sits at exactly `I_TB`, this
    # segment's own slot for it -- so the two layouts already line up and the copy takes the whole
    # array.  Under `BVEL=0` the guard reads `NVF` and this is the landed line, unchanged in form
    # and not merely in value, so the AST ratchets can reduce it away.*
    #   ⌗ It FAILED LOUDLY before this, with a broadcast error naming both shapes, which is the
    #   right failure for a layout change and the reason the switch defaults off.
    #   ⛔⛭ r7882: ** the copy width must EXCLUDE the neutrino hierarchy's block, ** because
    #   `evolve`'s own layout appends it and `yF.shape[1]` therefore grew: left as it was, the
    #   `BVEL` guard would have copied those moments over this segment's baryon velocity and photon
    #   hierarchy. *`_NH` is `0` with the switch off, so the line is the landed one plus a vanishing
    #   term.*  The moments are then copied to their own slot, with their size ASSERTED rather than
    #   trusted -- an index error here would be silent otherwise, which is the one thing it must
    #   not be.
    y0[:, :((yF.shape[1] - _NH) if BVEL else NVF)] = yF[:, :(yF.shape[1] - _NH)]
    if NUHIER:
        #: ⛔ *and the assertion says something: the first version of it compared
        #: `yF.shape[1] - _NH + _NH` against `yF.shape[1]`, which is true of every array there has
        #: ever been.  A gate that cannot fail is the vacuous class this corpus keeps receipts
        #: about, and it is replaced by the two equalities that can.*
        assert yF.shape[1] - _NH == 7 + (LN - 1) + 1 + (1 if BVEL else 0), \
            'the handover array is not the fluid layout plus the hierarchy block'
        assert NVH - I_PNH == _NH, \
            'this segment has not reserved the hierarchy block the handover carries'
        y0[:, I_PNH:] = yF[:, -_NH:]
    tp_sw = float(taup_of(e_sw))
    # ** THE TIGHT-COUPLING VALUES, DERIVED FROM THE HIERARCHY'S OWN QUASI-STATIC LIMIT AND NOT
    # QUOTED. **  Setting the time derivatives and the k-terms to zero in the l = 2 and polarisation
    # equations gives G_0 = Pi/2, G_2 = Pi/10, hence Pi = F_2/(1 - 3/5) = (5/2)F_2, and then
    # 0 = (8/15)theta - tau'(F_2 - Pi/10) = (8/15)theta - (3/4)tau' F_2, so F_2 = (32/45)theta/tau'.
    # *That is sigma_gamma = (16/45)theta/tau', which is the VISC this file has always carried --
    # and 16/45 over the unpolarised 8/27 is 6/5, the same ratio c54.177 measured.*
    F2 = (32.0 / 45.0) * yF[:, 3] / tp_sw
    if not BVEL:
        # the baryons were slaved to the photons up to here, so they start on the photons' velocity
        y0[:, I_TB] = yF[:, 3]
    # ** under BVEL they already carry their own, continuous across the handover rather than reset **
    y0[:, I_FG] = F2
    y0[:, I_GG] = 1.25 * F2
    y0[:, I_GG + 2] = 0.25 * F2

    def rhs(e, Y):
        y = Y.reshape(nk, NVH)
        dc, tc, dg, tg, dn, tn, Ph = (y[:, j] for j in range(7))
        db, tb = y[:, I_DB_], y[:, I_TB]
        Fn = y[:, 7:I_DB_]
        F = y[:, I_FG:I_GG]
        G = y[:, I_GG:]
        Hc, Rb = float(Hl_of(e) if LEAFPERT else Hc_of(e)), float(Rb_of(e))
        PH2 = float(Phi2_of(e))                      # PHASEONLY clock factor (1 unless PHASEONLY)
        Ogv, Onv = float(Og_of(e)), float(On_of(e))
        Ocv, Obv = float(Oc_of(e)), float(Ob_of(e))
        tp = float(taup_of(e))
        sig = _NUFS * Fn[:, 0] / 2 * _nush(e)        # NUFS=0 -> a perfect fluid (r6889+cc66.36)
        # ** NUHIER, r7882+60: the same substitution as in the first right-hand side, and it had to
        #   reach both -- the refit numbers of this sector are all read on THIS path. **
        _PSI = _DNH = None
        if NUHIER:
            _PSI = y[:, I_PNH:].reshape(nk, NQ, LMAXNU + 1)
            _DNH, _TNH, _SGH, _EPS = _nuhier_moments(e, kk, _PSI)
            sig = _SGH
        sgg = F[:, 0] / 2
        Pi = F[:, 0] + G[:, 0] + G[:, 2]
        Ps = Ph - 6 * Hc ** 2 * (Onv * sig + Ogv * sgg) / kk ** 2
        _mat = (Ocv * dc + Obv * db) if BSPLIT else ((Ocv + Obv) * dc)
        _dnp = _DNH if NUHIER else dn           # what the potential reads for the species
        Php = -Hc * Ps - kk ** 2 * Ph / (3 * Hc) - (Hc * float(Gf_of(e)) / 2) * (Ogv * dg + Onv * _dnp + _mat)
        out = np.zeros_like(y)
        out[:, 0] = -tc + DRC * 3 * Php
        out[:, 1] = -Hc * tc + DRE * kk ** 2 * Ps
        out[:, 2] = -(4 / 3) * tg + DRC * 4 * Php
        # ** the photon Euler equation now exchanges momentum with the baryons instead of sharing
        # their velocity, and the quadrupole is a STATE and no longer a closure. **
        out[:, 3] = kk ** 2 * (PH2 * dg / 4 - sgg) + DRE * kk ** 2 * Ps + tp * (tb - tg)
        # ** NUPERT: the species' own w(a) and c_s^2 = w(a), r7876+60.  The `else` branch is the
        # pair that was here, unchanged, so the switch off is byte-identical. **
        if NUPERT:
            _w, _wd = float(Wnu_of(e)), float(Wdot_of(e))
            # ⌗ r7878: each change carries its own letter, and the branch NOT taken is the LANDED
            #   line written out, not the generalised one evaluated at `w = 1/3` -- `3*(1+1/3)` is
            #   `3.9999999999999996` and not `4`, so a decomposition built that way would not be
            #   the landed arithmetic and the component's own effect would be unreadable.
            if 'C' in NUPARTS:
                out[:, 4] = -(1.0 + _w) * tn + DRC * (3.0 * (1.0 + _w)) * Php
            else:
                out[:, 4] = -(4 / 3) * tn + DRC * 4 * Php
            if 'E' in NUPARTS:
                # ⌘⌘ r7878: THE DERIVATIVE'S OWN CLOCK, and not the sector's rate.  `Wdot_of` is
                #   `d/d eta` on the GRID, so the rate that converts it to `d/d ln a` is the GRID's
                #   `Hc_of` -- NOT `Hc`, which is the LEAF rate under `LEAFPERT`.  With `Hc` the term
                #   is `Jac * (dw/dln a)/(3(1+w))` and not the clock-free adiabatic speed at all.
                #   ⛔ *The first version used `Hc`, which is right only where `Jac == 1`.  Both
                #   readings of `LEAFPERT` agree on the grid rate: read as an Euler equation in the
                #   integration variable every derivative is `d/d eta_grid`; read as a sector on the
                #   leaf clock, `w-dot` becomes `w-dot/Jac` and `Jac * H_leaf == H_grid` identically.
                #   So it is not a fork, and `clock.py` measures the correction as a BIT-LEVEL no-op
                #   on `lcdm`, where the two rate splines are built from identical ordinate arrays.*
                _cs2 = (_w - _wd / (3.0 * float(Hc_of(e)) * (1.0 + _w))) if NUCA else _w
                out[:, 5] = (kk ** 2 * (_cs2 / (1.0 + _w) * dn - sig) + DRE * kk ** 2 * Ps
                             - Hc * (1.0 - 3.0 * _w) * tn - (_wd / (1.0 + _w)) * tn)
            else:
                out[:, 5] = kk ** 2 * (dn / 4 - sig) + DRE * kk ** 2 * Ps
        else:
            out[:, 4] = -(4 / 3) * tn + DRC * 4 * Php
            out[:, 5] = kk ** 2 * (dn / 4 - sig) + DRE * kk ** 2 * Ps
        out[:, 6] = Php
        out[:, 7] = _NUFS * ((8 / 15) * tn - (3 / 5) * kk * Fn[:, 1])
        for i in range(1, LN - 2):
            l = i + 2
            out[:, 7 + i] = kk / (2 * l + 1) * (l * Fn[:, i - 1] - (l + 1) * Fn[:, i + 1])
        out[:, 7 + LN - 2] = kk * Fn[:, LN - 3] - (LN + 1) / e * Fn[:, LN - 2]
        out[:, I_DB_] = -tb + DRC * 3 * Php
        out[:, I_TB] = -Hc * tb + DRE * kk ** 2 * Ps + tp * (tg - tb) / Rb
        # photons: F_2 .. F_LG
        out[:, I_FG] = (8 / 15) * tg - (3 / 5) * kk * F[:, 1] - tp * (F[:, 0] - Pi / 10)
        for i in range(1, LG - 2):
            l = i + 2
            out[:, I_FG + i] = (kk / (2 * l + 1) * (l * F[:, i - 1] - (l + 1) * F[:, i + 1])
                                - tp * F[:, i])
        out[:, I_FG + LG - 2] = kk * F[:, LG - 3] - (LG + 1) / e * F[:, LG - 2] - tp * F[:, LG - 2]
        # polarisation: G_0 .. G_LG
        if NUHIER:
            out[:, I_PNH:] = _nuhier_rhs(e, kk, _PSI, Php, Ps, _EPS).reshape(nk, -1)
        out[:, I_GG] = -kk * G[:, 1] + tp * (-G[:, 0] + Pi / 2)
        out[:, I_GG + 1] = (kk / 3) * (G[:, 0] - 2 * G[:, 2]) - tp * G[:, 1]
        out[:, I_GG + 2] = (kk / 5) * (2 * G[:, 1] - 3 * G[:, 3]) + tp * (-G[:, 2] + Pi / 10)
        for l in range(3, LG):
            out[:, I_GG + l] = (kk / (2 * l + 1) * (l * G[:, l - 1] - (l + 1) * G[:, l + 1])
                                - tp * G[:, l])
        out[:, I_GG + LG] = kk * G[:, LG - 1] - (LG + 1) / e * G[:, LG] - tp * G[:, LG]
        return out.ravel() * (float(Jac_of(e)) if LEAFPERT else 1.0)

    sol = solve_ivp(rhs, [e_sw, ETA_END], y0.ravel(), method='RK45', rtol=RTOL, atol=1e-12,
                    t_eval=t_eval, max_step=(ETA_END - e_sw) / 200)
    if not sol.success:
        raise RuntimeError(f"hierarchy segment failed: {sol.message}")
    return sol


def hier_run(kk, EE, L_A_, D_M_, R_S_):
    """** THE WHOLE HIERARCHY PATH, BATCHED OVER k SO THAT MEMORY IS BOUNDED BY CHOICE. **

    ⚠ ** `L_A_`, `D_M_` and `R_S_` ARE ACCEPTED AND NOT USED -- gated at r6893+cc66.37. **  They are
    here for signature symmetry with `los_spectrum`, which prints them.  *Naming it matters because a
    reader seeing r_s in the signature would take the acoustic scale for an input to the projection,
    and it is not: the distance enters through `x0 = eta_0 - EE` and the scale enters nowhere.*

    The state is NVH ~ 70 wide instead of the fluid's 20, and storing it for every mode at every
    line-of-sight sample is what would kill this -- 1800 modes x 560 samples x 70 doubles is half a
    gigabyte, and c54.173 already lost a run to exactly this failure with no traceback.  ** C_l is a
    SUM over k, so it batches exactly: each chunk is evolved, projected and discarded. **
    """
    e_sw = eta_switch()
    frac = float(kD2inv_of(e_sw)) / float(kD2inv_of(ETA_LS))
    print(f"  hierarchy: LG = {LG}, handover at tau' = {TCSW}/Mpc (eta = {e_sw:.1f}), where "
          f"{frac:.1%} of 1/k_D^2 has accumulated")
    print(f"  so the envelope carries {frac:.1%} of the damping and the multipoles carry "
          f"{1-frac:.1%} of it")
    ls = np.arange(100, int(LMAXL), int(os.environ.get('LSTEP', '8')))
    x0 = eta_0 - EE
    Cl = np.zeros(len(ls))
    nb = int(os.environ.get('KBATCH', '250'))
    # ** KSLICE=lo:hi RUNS ONLY PART OF THE k-SUM, SO A RUN TOO LONG FOR ITS NODE CAN BE DONE IN
    # PIECES AND ADDED.  r6794 (60), at node 66's request for the KCONT=1 check. **  C_l is a sum over
    # k -- `Cl += _project(kb, ...)` below -- so disjoint slices add to the whole exactly, and the
    # pieces are independent processes that a container restart cannot spoil collectively.
    #   ⛔ ** BUT ONLY ON A UNIFORM k-GRID, AND THAT IS NOT A CAVEAT ON THIS KNOB -- IT IS A PROPERTY
    #   `KBATCH` ALREADY HAD. **  `_project` takes its measure as `dk = np.gradient(kb)` from the
    #   BATCH it is handed, not from the global grid.  On a uniform grid np.gradient returns the same
    #   spacing at the ends as in the interior, so every slicing gives the same answer; on CR's
    #   PHYSICAL ladder the spacing varies, the one-sided end differences do not equal the centred
    #   ones, and the batch boundaries move the weights slightly.
    #     ⇒ *So `KCONT=1` (uniform) segments exactly, and a ladder run's spectrum depends weakly on
    #       `KBATCH`.  r6794 measures both rather than assuming either.*
    # *Default unset = the whole sum = byte-identical.*
    # ** ZPSAVE: THE FIELDS AT THE VISIBILITY PEAK, ON THE REPORTING PATH -- r6897+cc66.39. **
    # `r6897` asks for the value the monopole oscillation swings ABOUT, which is a property of
    # Theta_0 and Psi at last scattering and not of the projected spectrum.  ⌗ `PHISAVE` already
    # saves fields -- and it is one of the NINE switches `r6893+cc66.37` measured as OFF the
    # reporting path, so using it here would be measuring the low-multipole construction and
    # calling it the reporting one.  ** This is its reporting-path counterpart. **
    #   ⇒ It saves the UNDAMPED Theta_0 on purpose.  The envelope D multiplies the WHOLE of
    #     Theta_0, its offset included, so a damped monopole's swing midpoint carries D with it and
    #     the displacement -RPsi could not be read off it at all.
    # *Default unset = nothing written = byte-identical, and that is gated.*
    _zps = os.environ.get('ZPSAVE')
    _zpi = int(np.argmin(np.abs(EE - ETA_LS))) if _zps else 0
    _ZK, _ZTH, _ZPS, _ZPH, _ZTB = [], [], [], [], []
    _ksl = os.environ.get('KSLICE')
    if _ksl:
        _lo, _hi = (int(x) for x in _ksl.split(':'))
        kk = kk[_lo:_hi]
        print(f"  ⚠ KSLICE={_lo}:{_hi} -- this is a PARTIAL C_l over {len(kk)} of the run's modes, "
              f"NOT a spectrum.  Sum the slices before reading anything off it.")
    E1 = EE[EE <= e_sw]
    E2 = EE[EE > e_sw]
    for i0 in range(0, len(kk), nb):
        kb = kk[i0:i0 + nb]
        nk = len(kb)
        # ⛭ `r7695+cc66`: the SOURCE's wavenumber.  Unset `COMBRHO` leaves `_kbs is kb`, so the
        #   solver calls and the `_project` call below are the ones that stood here before.
        _kbs = kb * COMBRHO if COMBRHO is not None else kb
        if _SRCI:
            # ** THE SOLVER IS SKIPPED BECAUSE ITS OUTPUT IS DISCARDED. **  `_project` overwrites
            # `S` from the analytic injection, so evolving the hierarchy would cost the whole run
            # to build an array nothing reads.  *Guarded, so an unset `SRCINJ` changes nothing.*
            Cl += _project(kb, EE, np.zeros((len(EE), nk, NVH)), ls, x0, e_sw)
            print(f"    modes {i0}-{i0+nk} done (injected source, solver skipped)", flush=True)
            continue
        t1 = np.concatenate([E1, [e_sw]])
        s1, _, NVf = evolve(_kbs, t_eval=t1, e_end=e_sw)
        Y1 = s1.y.T.reshape(len(t1), nk, NVf)
        s2 = evolve_hier(_kbs, E2, e_sw, Y1[-1])
        Y2 = s2.y.T.reshape(len(E2), nk, NVH)
        Y = np.zeros((len(EE), nk, NVH))
        Y[:len(E1), :, :NVf] = Y1[:-1]
        Y[:len(E1), :, I_TB] = Y1[:-1, :, 3]            # tightly coupled before the switch
        Y[len(E1):] = Y2
        if _zps:
            _yl = Y[_zpi]
            _sn, _sg = _yl[:, 7] / 2, _yl[:, I_FG] / 2
            _hc = float(Hc_of(EE[_zpi]))
            _on, _og = float(On_of(EE[_zpi])), float(Og_of(EE[_zpi]))
            # ⛭ `r7695+cc66`: the fields are solved at `_kbs`, so that is the `k` they belong to.
            #   *Unset `COMBRHO` makes this `kb.copy()` exactly as before.*
            _ZK.append(_kbs.copy())
            _ZTH.append(_yl[:, 2] / 4)                       # UNDAMPED Theta_0 -- see above
            _ZPS.append(_yl[:, 6] - 6 * _hc ** 2 * (_on * _sn + _og * _sg) / kb ** 2)
            _ZPH.append(_yl[:, 6].copy())
            _ZTB.append(_yl[:, I_TB].copy())
        Cl += _project(kb, EE, Y, ls, x0, e_sw, ks=_kbs)
        print(f"    modes {i0}-{i0+nk} done", flush=True)
    if _zps:
        _kz = np.concatenate(_ZK)
        np.savez(_zps, k=_kz, th0=np.concatenate(_ZTH), psi=np.concatenate(_ZPS),
                 phi=np.concatenate(_ZPH), tb=np.concatenate(_ZTB),
                 eta=EE[_zpi], eta_ls=ETA_LS, eta_ls_w=ETA_LS_W,
                 a_ls=float(np.interp(EE[_zpi], eg, ag)),
                 R_eta=float(Rb_of(EE[_zpi])), R_peak=float(Rb_of(ETA_LS)),
                 rb_rec=RB_REC, a_rec=A_REC, z_rec=Z_REC, ombh2=OMBH2,
                 arm=ARM, r_s=R_S, D_M=D_M, sliced=bool(_ksl))
        print(f"  ZPSAVE: {len(_kz)} modes at eta = {EE[_zpi]:.2f} (visibility peak {ETA_LS:.2f}, "
              f"FWHM {ETA_LS_W:.2f}), 1+R = {1+float(Rb_of(EE[_zpi])):.5f} -> {_zps}")
    if _SRCS:
        _n = {q: np.concatenate([d[q] for d in _SRCB]) for q in _SRCB[0] if q != 'Cl_swap'}
        if 'Cl_swap' in _SRCB[0]:
            _n['Dl_swap'] = sum(d['Cl_swap'] for d in _SRCB) * ls * (ls + 1)
        np.savez(_SRCS, ls=ls, eta_ls=ETA_LS, eta_ls_w=ETA_LS_W,
                 eta_used=EE[int(np.argmin(np.abs(EE - ETA_LS)))],
                 n_eta=len(EE), xswap=_SRCXS, arm=ARM, r_s=R_S, D_M=D_M, l_A=L_A, ns=NS,
                 ombh2=OMBH2, R_peak=float(Rb_of(ETA_LS)), sliced=bool(_ksl), **_n)
        print(f"  SRCSAVE: the source at eta = {EE[int(np.argmin(np.abs(EE - ETA_LS)))]:.2f} and its "
              f"eta-integral, {len(_n['k'])} modes, term by term; split residual "
              f"{float(np.max(_n['resid'])):.3e}"
              + (f"; and the same source at x0 * {_SRCXS:.6f}" if _SRCXS != 1.0 else "")
              + f" -> {_SRCS}")
    if _SRCE:
        np.savez(_SRCE, eta=EE, rs_leaf=np.asarray(rs_leaf_of(EE), float),
                 rs_stack=np.asarray(rs_stack_of(EE), float),
                 vis=np.asarray(vis_of(EE), float), etau=np.exp(-np.asarray(tau_of(EE), float)),
                 jac=np.asarray(Jac_of(EE), float), q_edges=_SRCEQ,
                 w2all=sum(d['w2all'] for d in _SRCE_B), nk=sum(d['nk'] for d in _SRCE_B),
                 **{_q: sum(d[_q] for d in _SRCE_B)
                    for _q in ('w2', 'w2md', 'w2sw', 'w2dp', 'w2isw', 'w2pol')},
                 arm=ARM, r_s=R_S, D_M=D_M, l_A=L_A, ns=NS, eta_ls=ETA_LS, eta_ls_w=ETA_LS_W,
                 leafscales=int(bool(LEAFSCALES)), taper=_SRCT,
                 taper_all=int(bool(_SRCTALL)), taper_norm=int(bool(_SRCTNRM)), n_eta=len(EE),
                 path='HIER', sliced=bool(_ksl), n_modes=len(kk))
        # ** the header reports the AMPLITUDE-weighted spread of the phase variable over +-3 FWHM of
        # the visibility, on the monopole-plus-Doppler part, because that is the combination the
        # smearing acts on: `sqrt(w2md)` is the RMS oscillation amplitude at each eta once the band
        # sum has cancelled the ringing, and the +-3 FWHM cut excludes the ISW tail, which extends to
        # eta_0 and does not oscillate in k r_s. **  *A diagnostic; the receipt recomputes it from the
        # saved arrays and shows it stable across +-2 to +-6 FWHM rather than taking the cut on
        # trust.*
        _wa = sum(d['w2md'] for d in _SRCE_B)
        _rl = np.asarray(rs_leaf_of(EE), float)
        _cw = (EE >= ETA_LS - 3 * ETA_LS_W) & (EE <= ETA_LS + 3 * ETA_LS_W)
        _sg = []
        for _b in range(_wa.shape[1]):
            _w = np.sqrt(np.maximum(_wa[:, _b], 0.0))[_cw]
            _t = float(np.trapezoid(_w, EE[_cw]))
            if _t <= 0:
                _sg.append(float('nan'))
                continue
            _m1 = float(np.trapezoid(_w * _rl[_cw], EE[_cw])) / _t
            _sg.append(float(np.sqrt(max(np.trapezoid(_w * (_rl[_cw] - _m1) ** 2, EE[_cw]) / _t,
                                         0.0))))
        print(f"  SRCETA: the source's weight across {len(EE)} conformal times in "
              f"{_wa.shape[1]} q-bands, with r_s,leaf as its abscissa; monopole+Doppler "
              f"sigma_s/r_s = {', '.join('%.5f' % (x / R_S) for x in _sg)} -> {_SRCE}")
    if _SRCD:
        # ⛭ ** `FOURPI` REACHES THE PAIRS TOO, AT `r7859`'s ORDER — found by `cc66` reading the
        #   source, not by this seat. **  *The bilinear decomposition is accumulated BESIDE
        #   `out[j]`, so it never saw `_FP_ACC`, and this save wrote `Dl_pairs` without the `D_l`
        #   factor the `Dl` beside it carries.  ⇒ With the switch on the ten pairs would have
        #   stopped summing to the `D_l` saved next to them by exactly a factor two, and the
        #   closure print below — which four receipts and seven arms read — would have
        #   contradicted itself while reporting a number.*
        # ⌗ The closure is formed on the SAVED convention, so both sides carry `/ _FP_DL` and the
        #   print means the same thing with the switch on as with it off.
        # ⛔ ** AND NO NEW NAME IS INTRODUCED HERE, DELIBERATELY. **  *Every change on these
        #   lines is of the form `X * _FP_ACC` or `X / _FP_DL`, which is exactly what the sixth
        #   inert class routed at `r7858` and applied by `69` already reduces — so this repair
        #   costs the provenance ratchet nothing.  A helper variable would have been tidier and
        #   would have reopened the two hash receipts for a seventh class.*
        _dc = sum(_SRCD_B) * (ls * (ls + 1))[:, None] / _FP_DL
        np.savez(_SRCD, ls=ls, Dl=Cl * ls * (ls + 1) / _FP_DL, Dl_pairs=_dc, pairs=np.array(_DECN),
                 arm=ARM, r_s=R_S, D_M=D_M, l_A=L_A, ns=NS, eta_ls=ETA_LS, eta_ls_w=ETA_LS_W,
                 sliced=bool(_ksl), n_modes=len(kk))
        _cl = float(np.max(np.abs(_dc.sum(axis=1) - Cl * ls * (ls + 1) / _FP_DL)
                           / np.abs(Cl * ls * (ls + 1) / _FP_DL)))
        print(f"  SRCDEC: {len(ls)} multipoles x 10 term pairs; the pairs close on D_l to "
              f"{_cl:.3e} relative -> {_SRCD}")
    if _POLS:
        _pt = sum(_POLS_B) * (ls * (ls + 1))[:, None] / _FP_DL
        # ⛭ `config` ADDED r7807+cc66, at 69's order: POLSAVE wrote none, and r7805+cc66 measured
        #   that a bank without one cannot be told from an off-leaf-rate bank by anything but its
        #   FILENAME -- which is what put 16 of PO-87's items in the undecidable class.  The three
        #   `SAVE` sites and `DSAVE` already carry it; this is the polarisation bank's.
        #   ⌗ EIGHT OTHER SAVE SITES STILL WRITE NONE (`ZPSSAVE`, `SRCSAVE`, `SRCESAVE`, `SRCDSAVE`,
        #   `SRCFIELD`, `DLKSAVE`, the visibility save and `PHISAVE`).  Those are diagnostics rather
        #   than spectra receipts load for figures, so they are REPORTED to 69 rather than changed
        #   here: the order named POLSAVE.
        # ⛔ ** THE COMMENT THAT STOOD HERE AT `r7858` WAS FALSE, AND IT IS CORRECTED RATHER THAN
        # QUIETLY REPLACED. **  *It said these two carry no `l(l+1)` "despite the `Dl_` in their
        # names".  The line above multiplies by `(ls * (ls + 1))`, so they DO -- and that is exactly
        # why `r7858`'s source-read of these blocks was refuted by its own measurement: read as
        # needing `2 l(l+1)` the EE factor spread by `73`, and read as needing the same CONSTANT as
        # TT it came to `2.016473`.  The `l(l+1)` was already carried; only the constant was not.*
        # ⛭ ** `r7857` (69) RULED ①: the polarisation blocks take the SAME TWO FACTORS. **  Both
        #   are definitions and not fits -- the `4 pi` is the solid-angle normalisation of every
        #   `C_l` built from a transfer integral, and the `1/(2 pi)` is the data's own `D_l`
        #   convention -- and neither depends on which Stokes block is being formed.  So each factor
        #   is applied where that block's own definition lives: `_FP_ACC` on the EE and TE
        #   accumulations beside `out[j]`, and `_FP_DL` on this line, which is where their `D_l` is
        #   written.  Two independent seats measure the EE constant at `2.016` and `2.011`.
        np.savez(_POLS, ls=ls, Dl=Cl * ls * (ls + 1) / _FP_DL, Dl_EE=_pt[:, 0], Dl_TE=_pt[:, 1],
                 arm=ARM, r_s=R_S,
                 D_M=D_M, l_A=L_A, ns=NS, sliced=bool(_ksl), n_modes=len(kk),
                 config=_resolved_config())
        print(f"  POLSAVE: TT, EE and TE on {len(ls)} multipoles -> {_POLS}")
    if _SFLD:
        # ** SRCFIELD (r7729+70): the batches CONCATENATED along k, as `DLKSAVE`'s are; one eta grid. **
        np.savez(_SFLD, k=np.concatenate([d['k'] for d in _SFLD_B]),
                 P=np.concatenate([d['P'] for d in _SFLD_B]),
                 S=np.concatenate([d['S'] for d in _SFLD_B], axis=1),
                 eta=_SFLD_B[0]['eta'], x0=_SFLD_B[0]['x0'],
                 batch=np.cumsum([0] + [len(d['k']) for d in _SFLD_B]),
                 ls=ls, Cl=Cl, arm=ARM, r_s=R_S, D_M=D_M, l_A=L_A, ns=NS, sliced=bool(_ksl), n_modes=len(kk))
        print(f"  SRCFIELD: the source S(k, eta), {len(_SFLD_B[0]['eta'])} x "
              f"{sum(len(d['k']) for d in _SFLD_B)} modes in {len(_SFLD_B)} batches -> {_SFLD}")
    if _DLK:
        # ** the k axis is CONCATENATED, in the batch order, and the receipt gates that the saved
        # transfer reproduces `Cl` by its own definition -- sum(P * Dlk^2) over the whole axis. **
        _kk = np.concatenate([d['k'] for d in _DLK_B])
        _PP = np.concatenate([d['P'] for d in _DLK_B])
        _DD = np.concatenate([d['Dlk'] for d in _DLK_B], axis=1)
        # ⌗ *Scaled by the LARGEST `Cl` and not by each one: this transfer's `Cl` passes through zero
        # wherever the injected comb does, and a per-element relative error there is a division by a
        # number the integral is entitled to make arbitrarily small.  ** The absolute residual against
        # the spectrum's own scale is the honest closure and it is what is printed. ***
        _cl = float(np.max(np.abs((_PP[None, :] * _DD ** 2).sum(axis=1) - Cl)) / np.max(np.abs(Cl)))
        np.savez(_DLK, ls=ls, k=_kk, P=_PP, Dlk=_DD, Cl=Cl, closes=_cl,
                 eta=_DLK_B[0]['eta'], x0=_DLK_B[0]['x0'], vis=_DLK_B[0]['vis'],
                 rs_leaf=np.asarray(rs_leaf_of(EE), float),
                 rs_stack=np.asarray(rs_stack_of(EE), float),
                 jac=np.asarray(Jac_of(EE), float),
                 arm=ARM, r_s=R_S, D_M=D_M, l_A=L_A, ns=NS,
                 eta_ls=ETA_LS, eta_ls_w=ETA_LS_W, sliced=bool(_ksl), n_modes=len(kk),
                 inj=str(_SRCI), inj_rs=_SRCIRS, inj_vis=str(_SRCIV), inj_ph=_SRCIP,
                 nlos=len(_DLK_B[0]['eta']), nlosw=float(os.environ.get('NLOSW', '6.0')),
                 nlosf=float(os.environ.get('NLOSF', '0.75')))
        print(f"  DLKSAVE: the transfer Delta_l(k), {_DD.shape[0]} multipoles x {_DD.shape[1]} "
              f"modes, closing on C_l to {_cl:.3e} relative -> {_DLK}")
    Dl = Cl * ls * (ls + 1)
    return ls, Dl


def _project(kb, ee, Y, ls, x0, e_sw, ks=None):
    """the line-of-sight integral with the POLARISATION SOURCE TERMS carried

        S = g (Theta_0 + Psi + Pi/4) + e^-tau (Phi' + Psi')
            + (1/k^2) d/deta [ g theta_b ]  +  (3/4k^2) d^2/deta^2 [ g Pi ]

    with Pi = Theta_2 + Theta^P_0 + Theta^P_2 in the Theta normalisation, i.e. (F_2+G_0+G_2)/4.
    ** The last two terms are what an exp(-k^2/k_D^2) envelope cannot supply at any coefficient. **
    """
    # ⛭ `r7695+cc66`: `ks` is the SOURCE's wavenumber and `kb` the KERNEL's.  They differ
    #   only under `COMBRHO`; unset, `ks is kb` and every expression below is the one
    #   that stood here before this revision.
    if ks is None:
        ks = kb
    Hcv = np.array([Hc_of(e) for e in ee])[:, None]
    Onv = np.array([On_of(e) * _nush(e) for e in ee])[:, None]
    Ogv = np.array([Og_of(e) for e in ee])[:, None]
    sgn = Y[:, :, 7] / 2
    if NUHIER:
        sgn = _nuhier_sigma(ee, Y[:, :, I_PNH:].reshape(Y.shape[0], Y.shape[1],
                                                        NQ, LMAXNU + 1)[:, :, :, 2])
    sgg = Y[:, :, I_FG] / 2
    Ph = Y[:, :, 6]
    Ps = Ph - 6 * Hcv ** 2 * (Onv * sgn + Ogv * sgg) / ks[None, :] ** 2
    g_ = vis_of(ee)[:, None]
    et = np.exp(-tau_of(ee))[:, None]
    # ** the envelope, FROZEN AT THE SWITCH. **  It covers [start, eta_sw] and nothing after, and
    # the hierarchy covers [eta_sw, end] and nothing before.  Disjoint supports, so the double count
    # that cost c54.175 a revision cannot occur here even in principle.
    D = np.exp(-(ks[None, :] ** 2) * kD2inv_of(np.minimum(ee, e_sw))[:, None])
    Th0 = Y[:, :, 2] / 4 * D
    Pi = (Y[:, :, I_FG] + Y[:, :, I_GG] + Y[:, :, I_GG + 2]) / 4 * D
    tb = Y[:, :, I_TB] * D
    # ** PISRC=0 KEEPS THE HIERARCHY AND DROPS ONLY THE POLARISATION SOURCE TERMS. **  That is the
    # control for c54.177's claim that an envelope has "the half that removes power and not the half
    # that returns it": with PISRC=0 this transfer has exactly the half an envelope has, computed
    # dynamically, so the difference between the two runs IS the returned half and nothing else.
    _PI = float(os.environ.get('PISRC', '1'))
    # ** `_SWSRC` AND `_DPSRC` WIRED HERE AT r6889+cc66.36 -- see their declaration. **  The
    # monopole bracket is SPLIT so that `_SWSRC` multiplies g (Theta_0 + Psi) and nothing else: the
    # polarisation term rides in the same bracket but is a different term and already has `PISRC`.
    # *Splitting it is what makes this switch mean the same thing here as it does on the LOS path,
    # which is the point of wiring it rather than adding a second knob with the same name.*
    # ⌗ ** AND THE PARENTHESES ARE NOT COSMETIC. **  Written `_SWSRC * g_ * (Th0 + Ps) + g_ * _PI *
    # Pi / 4` the default sums in a different ORDER from the original `g_ * (Th0 + Ps + _PI*Pi/4)`,
    # and floating-point addition is not associative: measured, that costs max |dD_l| = 1.1e-16 --
    # immaterial physically and still not zero.  *Keeping the factor INSIDE the bracket makes the
    # default byte-identical instead of nearly so, because x * 1.0 is exact, and this revision's
    # whole claim is that its edits change nothing unless a knob is set.*
    S = (g_ * (_SWSRC * (Th0 + Ps) + _PI * Pi / 4)
         + _ISW * et * (np.gradient(Ph, ee, axis=0) + np.gradient(Ps, ee, axis=0))
         + _DPSRC * np.gradient(g_ * tb, ee, axis=0) / ks[None, :] ** 2
         + _PI * 0.75 * np.gradient(np.gradient(g_ * Pi, ee, axis=0), ee, axis=0)
         / ks[None, :] ** 2)
    if _SRCI:
        # ** THE ANALYTIC SOURCE REPLACES `S` ENTIRELY, so `Y` is unused on this path -- and
        # `hier_run` skips the solver for exactly that reason.  Nothing here is a spectrum of the
        # model and the receipt says so; it is the projection's own transfer of a known input. **
        _gi = g_
        if _SRCIV:
            # rescale the visibility about its own peak to the requested FWHM, integral preserved
            _f = float(_SRCIV) / ETA_LS_W
            _gi = vis_of(ETA_LS + (ee - ETA_LS) / _f)[:, None] / _f
        if _SRCI == 'sweep':
            _rf = {'own': (rs_leaf_of if LEAFSCALES else rs_stack_of),
                   'stack': rs_stack_of, 'leaf': rs_leaf_of}[_SRCIRS]
            _ph = kb[None, :] * _rf(ee)[:, None]
        else:
            _ph = kb[None, :] * R_S
        # ** k^((1-NS)/2) makes the SMOOTH part of the integrand P * S^2 exactly dk/k on BOTH arms,
        # so the injection is identical in q and the two arms' different tilts cannot enter. **
        S = _gi * np.cos(_ph + _SRCIP * np.pi) * kb[None, :] ** (0.5 * (1.0 - NS))
    # ⛭⛭ r6959+cc66.47 -- ** THE NORMALISATION SWAP, IN THE PHASE'S OWN VARIABLE.  See `SRCTAPER`. **
    # *Placed here, after the real source AND after the injection, so it reweights whatever source is
    # in play and so that every gradient inside `S` has already been taken.*
    _tp = None
    if _SRCT != 0.0:
        _s0 = float(_SRCTS0) if _SRCTS0 else float(rs_leaf_of(ETA_LS))
        _tp = np.exp(-_SRCT * (np.asarray(rs_leaf_of(ee), float) - _s0) ** 2)[:, None]
        if _SRCTNRM:
            _gv = np.asarray(vis_of(ee), float)
            _tp = _tp / (float(np.trapezoid(_gv * _tp[:, 0], ee)) / float(np.trapezoid(_gv, ee)))
        if _SRCTALL:
            S = S * _tp
        else:
            # ** the ISW term, lifted out and put back untapered -- see `SRCTAPERALL`. **
            _iw0 = _ISW * et * (np.gradient(Ph, ee, axis=0) + np.gradient(Ps, ee, axis=0))
            S = (S - _iw0) * _tp + _iw0
    dk = np.gradient(kb)
    P = kb ** (NS - 1) / kb * dk
    if _SFLD:                                       # SRCFIELD (r7729+70): output only
        _SFLD_B.append(dict(k=kb.copy(), P=P.copy(), S=np.asarray(S, float).copy(), eta=ee.copy(), x0=x0.copy()))
    # ** r6911+cc66.40 -- THE SOURCE, TERM BY TERM, BEFORE THE KERNEL TOUCHES IT. **
    # *Placed after `P` on purpose: the k-measure is saved WITH the source so the receipt can show
    # that including it or leaving it out moves the contrast statistic by less than the statistic's
    # own resolution, rather than asserting that a smooth factor is removed by the envelope.*
    if _SRCS or _SRCD or _SRCE:
        _il = int(np.argmin(np.abs(ee - ETA_LS)))
        _sw = g_ * (_SWSRC * (Th0 + Ps))
        _dp = _DPSRC * np.gradient(g_ * tb, ee, axis=0) / ks[None, :] ** 2
        _iw = _ISW * et * (np.gradient(Ph, ee, axis=0) + np.gradient(Ps, ee, axis=0))
        _pl = (g_ * (_PI * Pi / 4)
               + _PI * 0.75 * np.gradient(np.gradient(g_ * Pi, ee, axis=0), ee, axis=0)
               / ks[None, :] ** 2)
        # the four terms are the source, and the receipt gates that they sum to it -- so a reader
        # need not take the split on trust, and a future edit to `S` that forgets this block fails.
        if _tp is not None:
            # ** the terms carry the taper too, so `resid` still gates that they sum to `S` -- and the
            # ISW is excluded here exactly as it is there, or the gate would fail. **
            # *Multiplying them here rather than inside is the same operation: the taper is a factor
            # in eta alone applied to the assembled source, and these terms are its addends.*
            _sw, _dp, _pl = _sw * _tp, _dp * _tp, _pl * _tp
            if _SRCTALL:
                _iw = _iw * _tp
        _md = _sw + _dp                              # the monopole-plus-Doppler combination
    if _SRCS:
        _rec = dict(k=kb.copy(), P=P.copy(),
                    sw_ls=_sw[_il].copy(), dp_ls=_dp[_il].copy(), isw_ls=_iw[_il].copy(),
                    pol_ls=_pl[_il].copy(), md_ls=_md[_il].copy(), S_ls=S[_il].copy(),
                    sw_i=np.trapezoid(_sw, ee, axis=0), dp_i=np.trapezoid(_dp, ee, axis=0),
                    isw_i=np.trapezoid(_iw, ee, axis=0), pol_i=np.trapezoid(_pl, ee, axis=0),
                    md_i=np.trapezoid(_md, ee, axis=0), S_i=np.trapezoid(S, ee, axis=0),
                    resid=np.max(np.abs(S - (_sw + _dp + _iw + _pl)), axis=0))
        if _SRCXS != 1.0:
            _os = np.empty(len(ls))
            for _j, _l in enumerate(ls):
                _J = spherical_jn(int(_l), kb[None, :] * (_SRCXS * x0)[:, None])
                _os[_j] = np.sum(P * np.trapezoid(S * _J, ee, axis=0) ** 2)
            _rec['Cl_swap'] = _os
        _SRCB.append(_rec)
    if _SRCE:
        # ** the band sum, which is what turns an oscillation into a normalisation. **  q = k r_s/pi
        # is the same abscissa `l/l_A` is read in, so the bands ARE the contrast statistic's bands.
        _qk = kb * R_S / np.pi
        _bi = np.digitize(_qk, _SRCEQ) - 1
        _nb = len(_SRCEQ) - 1
        # ** the whole source, the oscillating combination, and each of the four terms on its own. **
        # *The last four are what makes this a FUNCTION set and not one curve: the window's shape is
        # also what fixes how much Doppler and how much ISW ride with the monopole at each eta, and
        # that part of a normalisation difference does NOT have to vanish as q -> 0, while the phase
        # smearing does.  => Two channels with different q-signatures, separable only if the terms
        # are carried separately.*
        _TM = dict(w2=S, w2md=_md, w2sw=_sw, w2dp=_dp, w2isw=_iw, w2pol=_pl)
        _reg = {'nk': np.zeros(_nb), 'w2all': (P[None, :] * S ** 2).sum(axis=1)}
        for _nm, _t in _TM.items():
            _PT = P[None, :] * _t ** 2
            _a = np.zeros((len(ee), _nb))
            for _b in range(_nb):
                _m = _bi == _b
                if _m.any():
                    _a[:, _b] = _PT[:, _m].sum(axis=1)
            _reg[_nm] = _a
        for _b in range(_nb):
            _reg['nk'][_b] = int(np.sum(_bi == _b))
        _SRCE_B.append(_reg)
    out = np.empty(len(ls))
    _dec = np.zeros((len(ls), 10)) if _SRCD else None
    # ⛭⛭⛭ ** DLKSAVE -- Delta_l(k) ITSELF, r7039+cc66.69.  `PO-70` ASKS ABOUT THIS OBJECT AND UNTIL
    # NOW THE INSTRUMENT ONLY EVER REPORTED ITS k-SUM. **
    # *Every earlier save is downstream of `np.sum(P * ... ** 2)`: `SRCSAVE` is the source before the
    # kernel, `SRCDEC` the k-summed bilinear pairs, `SRCETA` the source's eta-weight.  None of them is
    # the transfer.  The order's question -- what property of the integral produces the retention --
    # is a question about how `Delta_l(k)` varies WITH k at fixed l, which is exactly what the sum
    # destroys.*
    #   ⌗ ** Output only: unset, this branch does not execute and the run is bit-identical. **  It is
    #   the same discipline as `SRCSAVE`/`SRCETA` and is gated the same way.
    _dlk = np.empty((len(ls), len(kb))) if _DLK else None
    if _POLS:                                       # POLSAVE: reuses this loop's J, so it costs no second Bessel pass
        _SE = 0.75 * g_ * Pi / np.maximum(kb[None, :] * x0[:, None], 1e-30) ** 2
        _ee_te = np.zeros((len(ls), 2))
    for j, l in enumerate(ls):
        J = spherical_jn(int(l), kb[None, :] * x0[:, None])
        _tr = np.trapezoid(S * J, ee, axis=0)
        out[j] = np.sum(P * _tr ** 2) * _FP_ACC
        if _POLS:
            _dE = np.sqrt(max((l + 2.0) * (l + 1.0) * l * (l - 1.0), 0.0)) * np.trapezoid(_SE * J, ee, axis=0)
            _ee_te[j] = (np.sum(P * _dE ** 2) * _FP_ACC,
                         np.sum(P * _tr * _dE) * _FP_ACC)
        if _DLK:
            _dlk[j] = _tr
        if _SRCD:
            # ** the four TRANSFERS, one per source term, off the SAME `J`. **  The source terms add
            # and the transfer is linear in the source, so these add to the full transfer exactly;
            # what does not add is their squares, and that is the whole point of the column set.
            _Dl = [np.trapezoid(_t * J, ee, axis=0) for _t in (_sw, _dp, _iw, _pl)]
            _c = 0
            for _a in range(4):
                for _b in range(_a, 4):
                    _dec[j, _c] = ((1.0 if _a == _b else 2.0)
                                   * np.sum(P * _Dl[_a] * _Dl[_b]) * _FP_ACC)
                    _c += 1
    if _SRCD:
        _SRCD_B.append(_dec)
    if _POLS:
        _POLS_B.append(_ee_te)
    if _DLK:
        # ⛔ ** THE TWO CLOCKS ARE DELIBERATELY NOT READ HERE, AND THAT IS NOT A CONVENIENCE. **
        # *`C60_the_hier_composition_defect_names_two_flags_its_own_tree_never_had` measures, as a
        # standing claim about this file's TEXT, that neither projection carries `Jac_of` -- the clock
        # asymmetry does not enter the projection.  A first version of this save recorded `Jac_of`,
        # `rs_leaf_of` and `rs_stack_of` alongside the transfer and broke that claim on a REPORTING
        # line, with the physics untouched.* ⇒ ** A quantity that is only being reported does not get
        # to weaken a measured claim about where a quantity is read. **  They are gathered at the
        # write site in `hier_run` instead, beside `SRCETA`'s, which is where the eta-side background
        # already lives.
        _DLK_B.append(dict(ls=np.asarray(ls), k=kb.copy(), P=P.copy(), Dlk=_dlk,
                           eta=ee.copy(), x0=x0.copy(), vis=np.asarray(vis_of(ee), float)))
    return out


def main():
    if os.environ.get('QSCAN', '0') == '1':
        return qscan()
    stretch = 2.750
    # ** KCONT=1 replaces the CR arm's DISCRETE ladder with a dense continuum sampling. **  For CR
    # the ladder k_L = sqrt(L(L+2))/r_0 is PHYSICAL -- the sum is the object, not an approximation
    # to an integral -- so its coarseness is not aliasing.  But that is a claim, and running the
    # same arm both ways is what turns it into a measurement: if the peak position is the same,
    # discreteness is not what sets it, and the driving is.
    # ⛔⛭⛭ ** THE k-INTEGRAL MUST RUN PAST THE HIGHEST REPORTED MULTIPOLE, AND UNTIL r3870 IT DID
    #    NOT (60).  **  The k-grid was built from LMAXL -- the grid of multipoles to PRINT -- so
    #    choosing which multipoles to report silently chose where to stop integrating
    #    C_l = INT P(k) Delta_l(k)^2 dk.  ** That integral is NOT converged at k_max = l_max/D_M. **
    #    Measured on the control with the reported ell grid held fixed at 900 and only k_max moved:
    #
    #        k_max          P1/P2    P1/P3
    #        900/D_M        2.721    4.497     <- what five documents recorded as the control
    #       1300/D_M        2.446    2.974
    #       1800/D_M        2.399    2.791
    #       2400/D_M        2.393    2.768     <- converged
    #
    #    ⇒ ** The 22.7% and 97.5% "height defect" this instrument was charged with was, in its
    #    larger half, this truncation. **  With the polarisation path as well the control lands at
    #    P1/P2 = 2.197 against CAMB's 2.200 (`C51`).
    #  ⌗ ** AND THE REASON IT SURVIVED IS THAT alias_gate COVERS THE OTHER AXIS. **  A guard against
    #    under-SAMPLING k reads as a guard on k, and the truncation of k was invisible exactly
    #    because that guard was there and passing.
    KMAXL = KFAC * LMAXL                              # k_max = KFAC * LMAXL / D_M
    if ARM == 'cr' and os.environ.get('KCONT', '0') != '1':
        Ls = np.arange(2, int((KMAXL + 400) / stretch) + 2)
        lL = np.sqrt(Ls * (Ls + 2)) * stretch
    else:
        lL = np.linspace(12.0, KMAXL, NK * 3)
    lL = lL[lL <= KMAXL]
    if len(lL) > NK * 3:
        lL = lL[:: max(1, len(lL) // (NK * 3))]
    kk = lL / D_M

    print()
    print("=" * 78)
    print(f"  ACOUSTIC TWO-ARM INSTRUMENT — ARM={ARM}   DRIVING={'OFF (guard)' if NODRIVE else 'ON'}")
    print("=" * 78)
    print(f"  rate: {'radiation-INCLUDED' if RAD_IN_RATE else 'GEOMETRIC (L1)'}   "
          f"H0={H0}  Om={OM}")
    print(f"  z_start = {Z_START:.4g}   eta_start = {ETA_ON:.3f}   eta_rec = {eta_rec:.1f}   "
          f"eta_end = {ETA_END:.0f}")
    print(f"  D_M = {D_M:.0f} Mpc   r_s = {R_S:.2f} Mpc   l_A = pi D/r_s = {L_A:.1f}   "
          f"modes = {len(kk)}")
    # ** r7836+60: the mass sum and what it splits, in the header, so the arm that checks the
    #    separation is reachable at the REPORTING path and not only in the code (r6476's practice). **
    print(f"  Sum m_nu = {MNU:.5f} eV   Omega_nu = {ONU:.7f}   omega_nu = {ONU * (H0 / 100) ** 2:.7f}"
          f"   omega_m(total) = {OM * (H0 / 100) ** 2:.6f}   omega_cb = "
          f"{(OM - ONU) * (H0 / 100) ** 2:.6f}", flush=True)
    # ** THE VISIBILITY PEAK AND ITS WIDTH, IN THE HEADER -- r6897+cc66.39, at node 66's request. **
    # *They are computed at module level on both arms and were printed only inside `los_spectrum`, so
    # on `HIER=1` -- the reporting path -- the two arms' widths had never been seen side by side.*
    # ⌗ Not a shadow: a print is not a knob, which is `LRSFROM`'s own lesson at r6893+cc66.37.  But
    # the loading at last scattering is read off this eta, so the header should carry it.
    print(f"  visibility: peak at eta = {ETA_LS:.2f} (z = {1/float(np.interp(ETA_LS, eg, ag))-1:.1f}), "
          f"FWHM = {ETA_LS_W:.2f} Mpc   R = 3 rho_b/4 rho_g there = {float(Rb_of(ETA_LS)):.5f}   "
          f"1+R = {1+float(Rb_of(ETA_LS)):.5f}")
    # ** z_eq PRINTED r6760+cc66.2, BECAUSE ORFAC WAS INVISIBLE WITHOUT IT. **  *On the CR arm
    # `rs_from`, `D_M` and the pin all ride the radiation-FREE rate, so scaling Omega_r moves
    # nothing on the line above -- the knob acts on the leaf rate and the density fractions and
    # its effect is entirely in the spectrum.*  ⇒ ** A knob whose only evidence is the quantity
    # under dispute is not reachability-checked.  This is the line that shows it. **
    print(f"  z_eq(leaf) = {OM / OR - 1:.1f}   Omega_r = {OR:.6e}   "
          f"rho_r/rho_m at the onset = {(1 + Z_START) / (OM / OR):.2f}")
    print()

    if os.environ.get('LOS', '1') == '1':
        # the line-of-sight grid is known in advance, so ask the integrator for exactly it
        # ** two-scale sampling: the visibility window carries all the fast structure and gets the
        # points; past it only the ISW survives and it is smooth. **  A single uniform grid over
        # eta = 54-4000 spent most of its samples where the source is identically zero.
        n_los = int(os.environ.get('NLOS', '560'))
        # ⛭⛭ ** NLOSW AND NLOSF -- THE TWO QUADRATURE CHOICES THIS GRID MAKES, EXPOSED r7039+cc66.69. **
        # *`NLOS` was already a knob; the half-width in FWHM and the split of points between the two
        # scales were literals.  `PO-70` asks whether the retention of an oscillation through
        # `_project` is set by the source's own extent or by the extent of the grid the integral is
        # carried on -- and that question cannot be asked of a literal.*
        #   ⌗ ** Defaults reproduce the literals exactly: 6.0 and 0.75. **  `float('6.0') * ETA_LS_W`
        #   and `6.0 * ETA_LS_W` are the same product of the same two doubles, so unset these are
        #   bit-identical and not merely close -- which is the standing no-op discipline and is gated
        #   in the receipt against a run with neither name in the environment.
        _nw = float(os.environ.get('NLOSW', '6.0'))
        _nf = float(os.environ.get('NLOSF', '0.75'))
        e_lo = max(ETA_ON + 1e-6, ETA_LS - _nw * ETA_LS_W)
        e_hi = ETA_LS + _nw * ETA_LS_W
        EE = np.concatenate([np.linspace(e_lo, e_hi, int(_nf * n_los), endpoint=False),
                             np.linspace(e_hi, ETA_END, n_los - int(_nf * n_los))])
        if not alias_gate(kk):
            return 1
        # ⛭⛭⛭ ** GRIDSAVE -- THE GRIDS THE ACCEPTANCE LAW IS BUILT FROM, AND NOTHING ELSE.  r7049+cc66.71. **
        # *`r7049` observed, without directing, that `A_l` is a sharper convergence probe than the height
        # ratios: it is built from `W_l = G_l^2 dk/k` over the k grid, so truncating `k_max` truncates the
        # window the law integrates over -- and `A_l` carries NO FITTED AMPLITUDE to absorb the truncation,
        # where a height ratio does.*
        #   ⇒ ** And `A_l` needs only the BACKGROUND: the visibility, the kernel's argument, the k axis and
        #   its measure, and `r_s*`.  None of it needs the solver or the projection. **  So this save exits
        #   before either, in seconds, and the acceptance convergence can be read WITHOUT the sweep -- which
        #   is what makes the observation free rather than a re-run.  *`r7049`: "if it costs a re-run, it is
        #   not worth one."*
        #   ⌗ ** Output only, and it RETURNS: a run with `GRIDSAVE` set computes no spectrum and says so. **
        #   Unset, this branch does not execute and the run is bit-identical.
        if os.environ.get('GRIDSAVE'):
            _gs = os.environ['GRIDSAVE']
            _dk = np.gradient(kk)
            np.savez(_gs, eta=EE, x0=eta_0 - EE, vis=np.asarray(vis_of(EE), float),
                     k=kk, dk=_dk, P=kk ** (NS - 1) / kk * _dk, r_s=R_S, l_A=L_A, D_M=D_M,
                     ns=NS, arm=ARM, eta_ls=ETA_LS, eta_ls_w=ETA_LS_W, n_modes=len(kk),
                     nlos=len(EE), nlosw=float(os.environ.get('NLOSW', '6.0')),
                     nlosf=float(os.environ.get('NLOSF', '0.75')),
                     kfac=KFAC, nk=NK, eta_0=eta_0)
            print(f"  GRIDSAVE: {len(EE)} conformal times x {len(kk)} modes -- the acceptance law's own "
                  f"inputs, NO spectrum computed -> {_gs}")
            return 0
        if os.environ.get('HIER', '0') == '1':
            ls, Dl = hier_run(kk, EE, L_A, D_M, R_S)
            if os.environ.get('SAVE'):
                np.savez(os.environ['SAVE'], ls=ls, Dl=Dl, l_A=L_A, D_M=D_M, r_s=R_S, arm=ARM,
                 config=_resolved_config())
                print(f"  saved {len(ls)} multipoles to {os.environ['SAVE']}")
            pk = [q for q in argrelextrema(Dl, np.greater, order=3)[0]]
            print("  " + "-" * 74)
            print(f"  PEAKS (line-of-sight, HIERARCHY)   l_A = {L_A:.1f}")
            print("  " + "-" * 74)
            print(f"    peaks at l = {[int(ls[q]) for q in pk[:4]]}")
            if len(pk) >= 3:
                print(f"    l_1/l_A = {ls[pk[0]]/L_A:.4f}   P1/P2 = {Dl[pk[0]]/Dl[pk[1]]:.3f}   "
                      f"P1/P3 = {Dl[pk[0]]/Dl[pk[2]]:.3f}")
            print(f"    sky: 220.6 / 538.1 / 809.8,  l_1/l_A = {220.6/301.7:.4f},  "
                  f"P1/P2 = 2.217,  P1/P3 = 2.277")
            return 0
        sol, nk, NV = evolve(kk, t_eval=EE)
        Yl = sol.y.T.reshape(len(EE), nk, NV)
        return los_spectrum(kk, EE, Yl, L_A, D_M, R_S)
    sol, nk, NV = evolve(kk)
    yr = sol.sol(eta_rec).reshape(nk, NV)
    sig = yr[:, 7] / 2
    if NUHIER:
        sig = _nuhier_sigma([eta_rec], yr[None, :, -_NH:].reshape(1, nk, NQ, LMAXNU + 1)[:, :, :, 2])[0]
    Psr = (yr[:, 6] - 6 * Hc_of(eta_rec) ** 2 * On_of(eta_rec) * _nush(eta_rec) * sig
           / kk ** 2)
    SW = yr[:, 2] / 4 + Psr
    TH0 = yr[:, 2] / 4                                   # the oscillator alone

    # ** PHISAVE: the potential Phi(eta) for the first three acoustic-peak modes (58's envelope test
    # of branch C).  Does the potential decay with the k-dependent phase that produces the odd-even
    # alternation, or smoothly?  A field the ODE already carries (state index 6), no new run. **
    if os.environ.get('PHISAVE'):
        _pk = argrelextrema(np.abs(TH0), np.greater, order=4)[0]
        _pk = _pk[(kk[_pk] * R_S / np.pi < 4)][:3]        # first three peak modes
        _etg = np.linspace(ETA_ON, eta_rec, 500)
        _Yg = sol.sol(_etg).reshape(nk, NV, len(_etg))    # (nk, NV, neta)
        np.savez(os.environ['PHISAVE'], eta=_etg, phi=_Yg[_pk, 6, :], dg=_Yg[_pk, 2, :],
                 qpk=kk[_pk] * R_S / np.pi, kpk=kk[_pk], arm=ARM, eta_rec=eta_rec, eta_s=ETA_ON)
        print(f"  PHISAVE: Phi(eta) for peak modes q={[round(float(kk[j]*R_S/np.pi),2) for j in _pk]} "
              f"-> {os.environ['PHISAVE']}")

    # ---- THE COMB, ON SOURCE EXTREMA IN k -------------------------------------------------------
    print("  " + "-" * 74)
    print("  THE COMB — source extrema in k, at recombination.  NEVER measured in ell-space.")
    print("  " + "-" * 74)
    for label, S in (("SW = dg/4 + Psi", SW), ("Theta_0 = dg/4", TH0)):
        idx = argrelextrema(np.abs(S), np.greater, order=4)[0]
        q = kk[idx] * R_S / np.pi
        q = q[q < 6]
        print(f"    {label:>16}: " + "  ".join(f"{x:.4f}" for x in q[:6]))
        if len(q) >= 3:
            d = np.diff(q)
            print(f"    {'spacing':>16}: " + "  ".join(f"{x:.4f}" for x in d[:5])
                  + f"      mean {np.mean(d):.4f}")
    print()
    if NODRIVE:
        idx = argrelextrema(np.abs(TH0), np.greater, order=4)[0]
        q = kk[idx] * R_S / np.pi
        q = q[q < 6]
        print("  ** THE GUARD: undriven, these must be the integers. **")
        print(f"     got {[round(float(x), 4) for x in q[:5]]}")
        if len(q):
            dev = max(abs(float(x) - round(float(x))) for x in q[:5])
            print(f"     worst departure from an integer: {dev:.4f}")
        return 0

    # ---- projection --------------------------------------------------------------------------
    if os.environ.get('NOPROJ', '0') == '1':
        return 0
    DP = yr[:, 3] / kk



    # ** THE PROJECTION MUST RESOLVE THE BESSEL OSCILLATION IN k, WHICH HAS PERIOD 2 pi / D. **
    #    The first run of this file sampled k more coarsely than that and the projected spectrum
    #    aliased into a comb of spacing ~40 in ell while the SOURCE comb was correct to 1.5%.
    #    ** That is exactly why the comb is measured on source extrema and not in ell-space. **
    dk_need = 2.0 * np.pi / D_M
    dk_have = float(np.median(np.diff(kk)))
    print(f"  projection sampling: dk = {dk_have:.3e}, Bessel period 2pi/D = {dk_need:.3e}, "
          f"points per period = {dk_need/dk_have:.1f}")
    if dk_need / dk_have < 4.0:
        if ARM == 'cr' and os.environ.get('KCONT', '0') != '1':
            print("  ⌗ CR's ladder is DISCRETE and physical, so this is not aliasing — but it is")
            print("    only not aliasing if the answer does not depend on it. Run KCONT=1 to check.")
        else:
            print("  ⛔ UNDER-SAMPLED — raise NK; the projected peaks below would be aliasing.")
            return 1
    ee = np.linspace(eta_rec, ETA_END, 24)
    Yg = np.array([sol.sol(e).reshape(nk, NV) for e in ee])
    Phg, sgg = Yg[:, :, 6], Yg[:, :, 7] / 2
    if NUHIER:
        sgg = _nuhier_sigma(ee, Yg[:, :, -_NH:].reshape(len(ee), nk, NQ, LMAXNU + 1)[:, :, :, 2])
    Hcv = np.array([Hc_of(e) for e in ee])[:, None]
    Onv = np.array([On_of(e) * _nush(e) for e in ee])[:, None]
    Psg = Phg + 6 * Hcv ** 2 * Onv * sgg / kk[None, :] ** 2
    IS = np.gradient(Phg, ee, axis=0) + np.gradient(Psg, ee, axis=0)        # (n_ee, nk)
    rD = float(os.environ.get('RD', '5.5' if ARM == 'lcdm' else '10.88'))
    damp = np.exp(-(kk * rD) ** 2)
    # ** AND THE THIRD PATH, r6889+cc66.36. **  This one already carries the split as two named
    # arrays, so the switches attach directly and mean exactly what they mean on the other two.
    SWd, DPd = _SWSRC * SW * damp, _DPSRC * DP * damp
    dk = np.gradient(kk)
    P = kk ** (NS - 1) / kk * dk
    x = kk * D_M
    xi = kk[None, :] * (eta_0 - ee)[:, None]                               # (n_ee, nk)
    ls = np.arange(100, int(LMAXL), 4)
    Cl = np.empty(len(ls))
    DO_ISW = os.environ.get('NOISW', '0') != '1'
    for j, l in enumerate(ls):
        Dt = SWd * spherical_jn(int(l), x) + DPd * spherical_jn(int(l), x, derivative=True)
        if DO_ISW:
            Dt = Dt + np.trapezoid(IS * spherical_jn(int(l), xi), ee, axis=0)
        Cl[j] = np.sum(P * Dt ** 2)
    Dl = Cl * ls * (ls + 1)
    # ** SAVE for the likelihood (c54.172).  The normalisation is arbitrary here -- the amplitude is
    # one fitted parameter downstream, exactly as A_s is -- so what is banked is the SHAPE. **
    if os.environ.get('SAVE'):
        np.savez(os.environ['SAVE'], ls=ls, Dl=Dl, l_A=L_A, D_M=D_M, r_s=R_S, arm=ARM,
                 config=_resolved_config())
        print(f"  saved {len(ls)} multipoles to {os.environ['SAVE']}")
    pk = [q for q in argrelextrema(Dl, np.greater, order=3)[0]]
    print("  " + "-" * 74)
    print(f"  PEAKS   l_A = {L_A:.1f}")
    print("  " + "-" * 74)
    print(f"    peaks at l = {[int(ls[q]) for q in pk[:4]]}")
    if len(pk) >= 3:
        print(f"    l_1/l_A = {ls[pk[0]]/L_A:.4f}   P1/P2 = {Dl[pk[0]]/Dl[pk[1]]:.3f}   "
              f"P1/P3 = {Dl[pk[0]]/Dl[pk[2]]:.3f}")
    print(f"    sky: 220.6 / 538.1 / 809.8,  l_1/l_A = {220.6/301.7:.4f},  "
          f"P1/P2 = 2.217,  P1/P3 = 2.277")
    return 0


if __name__ == '__main__':
    sys.exit(main())
