# -*- coding: utf-8 -*-
"""r7981 (cc66) ㊽ ① -- THE SOUND-HORIZON INTEGRAND AT 60's SHARED POINT, FOR ITS REMAINDER TEST.

60's `r7980` found the sound horizon is the ONE thermodynamic quantity that differs at the shared
point -- the instrument's longer by `0.196` per cent -- and 69's own `r_s` sketch puts `N_eff` alone
at `+0.151` of that.  This module hands 60 the integrand CAMB actually uses, at `N_eff = 3.044` and
at the instrument's `3.000`, so the sketch can be checked against the real integrator rather than
taken on trust.

COMPUTES: at 60's shared point, on 30 log-spaced redshifts from `z*` to `1e6` -- the photon-baryon
sound speed from `R = 3 rho_b / 4 rho_gamma` with BOTH densities taken from CAMB's own background
rather than from a formula of this seat's, the expansion rate, and the cumulative sound horizon
integrated from `z*` upward; then the same at `N_eff = 3.000` with everything else held, and the
`N_eff`-alone fraction that CAMB's own integrator gives.

It also ASSERTS, rather than claims, the projection 60 asked about: CAMB's `thetastar` is `rstar`
over `DAstar`, and `DAstar` is the COMOVING RADIAL DISTANCE to `z*` -- the `D_M`-like one.

⚠ The cumulative integral here is a trapezoid in `ln z` on 30 points, NOT the code's own integrator,
and the gap between the two is measured and reported rather than assumed small: that gap is what 60
needs to know before using this grid for a remainder test.  No limit, no crossing and no width is
formed, and nothing of 60's is recomputed.
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7923 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7976 = glob.glob(os.path.join(BW, 'r7976_60_*'))[0]
sys.path.insert(0, R7923)
import camb                                                                  # noqa: E402
import ref555_deg as RD                                                      # noqa: E402

_Z = np.load(os.path.join(R7976, 'camb_zero_mass.npz'), allow_pickle=True)
SIG, H0, OM, WB, NS, TAU = [float(v) for v in np.asarray(_Z['point'], float)]
C_KMS = 299792.458
NPTS, ZTOP = 30, 1.0e6
NEFF_REF, NEFF_INSTRUMENT = 3.044, 3.000
_bad, _ran = [], []


def arm(label, ok, got=None):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + ('' if got is None else '  --  ' + got))
    if not ok:
        _bad.append(label)


def solve(nnu):
    om_m = OM * (H0 / 100.0) ** 2

    def mk(onu):
        p = camb.CAMBparams()
        p.set_cosmology(H0=H0, ombh2=WB, omch2=max(om_m - WB - onu, 1e-4), mnu=SIG,
                        num_massive_neutrinos=3, tau=TAU, nnu=nnu)
        p.InitPower.set_params(As=2.1e-9, ns=NS)
        p.set_for_lmax(RD.LMAX, lens_potential_accuracy=RD.ACC)
        return p

    p = mk(0.0)
    p = mk(p.omnuh2)
    return p, camb.get_results(p)


def grid_for(r, zstar):
    """c_s, H and the cumulative r_s from z* upward, on NPTS log-spaced redshifts."""
    z = np.exp(np.linspace(np.log(zstar), np.log(ZTOP), NPTS))
    a = 1.0 / (1.0 + z)
    d = r.get_background_densities(a, ['baryon', 'photon'])
    R = 0.75 * np.asarray(d['baryon'], float) / np.asarray(d['photon'], float)
    cs = 1.0 / np.sqrt(3.0 * (1.0 + R))
    Hz = np.array([float(r.hubble_parameter(zz)) for zz in z])      #: km/s/Mpc
    H_mpc = Hz / C_KMS                                              #: 1/Mpc
    #: r_s(z) = int_z^inf c_s dz'/H(z'), trapezoid in ln z (dz = z d ln z)
    f = cs * z / H_mpc
    lnz = np.log(z)
    cum = np.zeros_like(z)
    for i in range(z.size - 2, -1, -1):
        cum[i] = cum[i + 1] + 0.5 * (f[i] + f[i + 1]) * (lnz[i + 1] - lnz[i])
    return z, cs, R, Hz, cum


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    print('  60`s shared point: Sigma %.4f  H0 %.7f  Om %.8f  wb %.10f  ns %.10f  tau %.10f'
          % (SIG, H0, OM, WB, NS, TAU))

    p, r = solve(NEFF_REF)
    d = r.get_derived_params()
    zstar, rstar, thstar = float(d['zstar']), float(d['rstar']), float(d['thetastar'])
    DAstar_mpc = float(d['DAstar']) * 1000.0
    chi_star = float(r.comoving_radial_distance(zstar))

    print('\n  Ⓟ  60`s PROJECTION QUESTION, ASSERTED RATHER THAN CLAIMED')
    print('  ' + '-' * 100)
    print('    100 theta* %.10f   against 100 r_s/DAstar %.10f   (%.3e relative)'
          % (thstar, 100.0 * rstar / DAstar_mpc, abs(thstar / (100.0 * rstar / DAstar_mpc) - 1.0)))
    print('    DAstar %.6f Mpc   against the comoving radial distance to z*, %.6f Mpc  (%.3e)'
          % (DAstar_mpc, chi_star, abs(DAstar_mpc / chi_star - 1.0)))
    arm('Ⓟ⓵ theta* IS r_s(z*) over DAstar, to 1e-9 relative',
        abs(thstar / (100.0 * rstar / DAstar_mpc) - 1.0) <= 1e-9,
        '%.3e' % abs(thstar / (100.0 * rstar / DAstar_mpc) - 1.0))
    arm('Ⓟ⓶ and DAstar IS the COMOVING RADIAL distance to z*, the D_M-like one, to 1e-9 relative',
        abs(DAstar_mpc / chi_star - 1.0) <= 1e-9, '%.3e' % abs(DAstar_mpc / chi_star - 1.0))

    z, cs, R, Hz, cum = grid_for(r, zstar)
    p0, r0 = solve(NEFF_INSTRUMENT)
    d0 = r0.get_derived_params()
    z0, cs0, R0, Hz0, cum0 = grid_for(r0, zstar)
    rstar0 = float(d0['rstar'])

    print('\n  Ⓘ  THE INTEGRAND, %d LOG-SPACED POINTS FROM z* TO %.0e' % (NPTS, ZTOP))
    print('  ' + '-' * 100)
    print('    %12s %12s %12s %16s %16s' % ('z', 'c_s', 'R', 'H [km/s/Mpc]', 'cum r_s [Mpc]'))
    for i in list(range(0, 6)) + [NPTS // 2, NPTS - 2, NPTS - 1]:
        print('    %12.4f %12.8f %12.8f %16.6e %16.8f' % (z[i], cs[i], R[i], Hz[i], cum[i]))

    print('\n    this trapezoid from z* to %.0e gives r_s = %.8f Mpc' % (ZTOP, cum[0]))
    print('    CAMB`s own integrator gives rstar       = %.8f Mpc   (%.4f per cent apart)'
          % (rstar, 100.0 * abs(cum[0] / rstar - 1.0)))
    print('\n    at N_eff = %.3f: rstar = %.8f Mpc, the trapezoid %.8f Mpc'
          % (NEFF_INSTRUMENT, rstar0, cum0[0]))
    camb_pct = 100.0 * (rstar0 / rstar - 1.0)
    trap_pct = 100.0 * (cum0[0] / cum[0] - 1.0)
    print('    so N_eff %.3f -> %.3f LENGTHENS r_s by %+.6f per cent on CAMB`s own integrator '
          '(%+.6f on this trapezoid)' % (NEFF_REF, NEFF_INSTRUMENT, camb_pct, trap_pct))
    print('    69`s sketch put N_eff alone at +0.151 per cent of 60`s +0.196: this is %.4f of it'
          % (camb_pct / 0.151))

    #: ⛭ THE REMAINDER 60 ASKED FOR, stated as a subtraction rather than left implicit.
    SIXTY_TOTAL = 0.196                 #: 60's own figure, cited from r7980 and never re-measured
    share = camb_pct / SIXTY_TOTAL
    remainder = SIXTY_TOTAL - camb_pct
    print('\n  Ⓡ  THE REMAINDER, against 60`s own %+.3f per cent (cited, not re-measured)'
          % SIXTY_TOTAL)
    print('  ' + '-' * 100)
    print('    N_eff alone accounts for %+.6f of it, which is %.4f of the whole, leaving '
          '%+.6f per cent unexplained by N_eff' % (camb_pct, share, remainder))
    print('    ⛔ that remainder is NOT measured here -- it is 60`s figure minus this one, so it '
          'carries whatever difference the two constructions have, and 60`s own test is what '
          'settles it')

    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 100)
    arm('Ⓐ⓵ the trapezoid on this grid reproduces CAMB`s own rstar to better than 1 per cent',
        abs(cum[0] / rstar - 1.0) < 0.01, '%.4f per cent apart' % (100.0 * abs(cum[0] / rstar - 1.0)))
    arm('Ⓐ⓶ c_s squared at z* lands between 0.15 and 0.25',
        0.15 < cs[0] ** 2 < 0.25, 'c_s %.8f, c_s^2 %.8f (R %.8f)' % (cs[0], cs[0] ** 2, R[0]))
    arm('Ⓐ⓷ at N_eff 3.000 the sound horizon is LONGER than at 3.044',
        rstar0 > rstar, '%.8f against %.8f Mpc (%+.6f per cent)' % (rstar0, rstar, camb_pct))
    arm('Ⓐ⓸ CAMB`s own integrator agrees with 69`s +0.151 per cent sketch to within 20 per cent '
        'relative',
        abs(camb_pct / 0.151 - 1.0) < 0.20, '%+.6f per cent, which is %.4f of the sketch'
        % (camb_pct, camb_pct / 0.151))

    out = dict(revision='r7981', item='(1) the sound-horizon integrand at 60`s shared point',
               point=dict(Sigma=SIG, H0=H0, Om=OM, ombh2=WB, ns=NS, tau=TAU),
               N_eff_reference=NEFF_REF, N_eff_instrument=NEFF_INSTRUMENT,
               z_star=zstar, r_star_camb=rstar, r_star_camb_at_3000=rstar0,
               hundred_theta_star=thstar, DAstar_Mpc=DAstar_mpc,
               comoving_radial_distance_to_z_star=chi_star,
               theta_star_identity_relative=abs(thstar / (100.0 * rstar / DAstar_mpc) - 1.0),
               DAstar_is_comoving_relative=abs(DAstar_mpc / chi_star - 1.0),
               grid=dict(n=NPTS, z_top=ZTOP,
                         z=[float(v) for v in z], c_s=[float(v) for v in cs],
                         R=[float(v) for v in R], H_km_s_Mpc=[float(v) for v in Hz],
                         cumulative_r_s_Mpc=[float(v) for v in cum]),
               grid_at_3000=dict(c_s=[float(v) for v in cs0], R=[float(v) for v in R0],
                                 H_km_s_Mpc=[float(v) for v in Hz0],
                                 cumulative_r_s_Mpc=[float(v) for v in cum0]),
               trapezoid_r_s=cum[0], trapezoid_r_s_at_3000=cum0[0],
               trapezoid_vs_camb_relative=abs(cum[0] / rstar - 1.0),
               N_eff_percent_on_camb=camb_pct, N_eff_percent_on_trapezoid=trap_pct,
               fraction_of_69_sketch=camb_pct / 0.151,
               sixty_total_percent_cited=SIXTY_TOTAL,
               N_eff_share_of_sixty_total=share,
               remainder_percent_not_measured_here=remainder,
               camb_solves=2, seconds=time.time() - t0,
               arms_run=len(_ran), arms_failed=list(_bad))
    io.open(os.path.join(HERE, 'integrand.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=2, sort_keys=True) + '\n')
    print('\n  %d read(s), %d failed; 2 solve(s) in %.1f s' % (len(_ran), len(_bad), out['seconds']))
    print('  written: integrand.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
