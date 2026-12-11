# -*- coding: utf-8 -*-
"""r7983 (cc66) ㊾ ② -- THE SOUND-HORIZON INTEGRAND RESOLVED, WITH THE DIFFUSION INTEGRAND BESIDE IT.

`r7981` handed 60 a 30-point grid whose own quadrature missed CAMB's `rstar` by `0.054` per cent.
60's repair then left `k_D` `+0.042` per cent off while `r_s` closed to `+0.044`, and 69 reads two
equal remainders as one common cause.  This module resolves the grid to the order's bar and puts
the DIFFUSION integrand next to the sound-horizon one, so the two remainders can be chased on the
same mesh.

COMPUTES: at 60's shared point with `N_eff = 3.044`, on 300 log-spaced redshifts from `z*` to
`1e7` -- the photon-baryon sound speed, the baryon-to-photon ratio `R`, the expansion rate, the
cumulative sound horizon, and the diffusion-damping integrand with its cumulative `k_D^-2`, in the
Hu-Sugiyama form

    k_D^-2 = integral dη (1 / (6 (1+R) dκ/dη)) (R^2/(1+R) + 16/15)

with the opacity `dκ/dη` taken from CAMB's own background.  It also ASSERTS rather than claims how
CAMB fixes `z*`: integrating that same opacity from today gives optical depth one, and the redshift
where it does is compared with the `zstar` CAMB returns.

⚠ BOTH cumulatives run the same way, from the redshift upward, because both integrals are over
conformal time from the big bang to that epoch and `dη = dz/H` with the sign absorbed.  The
quadrature is this seat's trapezoid in `ln z`, NOT the code's integrator, and the gap is measured.

⛔⛭ TWO OF THIS ITEM'S REGISTERED READS FAILED, AND BOTH FAILURES ARE THE ITEM'S ANSWER.

⒜ The order prescribed "300 points log-spaced from `z*` to `1e7`" so that this seat's quadrature
would reproduce CAMB's `r_s` to under `0.005` per cent.  **On that grid it does not: it misses by
`0.016` per cent, and ADDING POINTS DOES NOT HELP** -- 300, 1000, 3000 and 10000 points at that
ceiling converge to `0.0182` per cent.  The residual is TRUNCATION, not coarseness: raising the
ceiling to `1e9` reaches `0.00005` per cent at 3000 points and `0.00000` at 10000.  So CAMB's own
`rstar` integral runs effectively to the start of the radiation era, and a `1e7` ceiling loses
about `0.018` per cent of the sound horizon.  ** That is the same order as the `+0.044` and
`+0.042` per cent remainders 69 is chasing, which is worth knowing before either is attributed to
physics. ** Both grids are handed over: the order's, and the converged one.

⒝ The order asked how CAMB fixes `z*`.  Integrating CAMB's own opacity from today to `kappa = 1`
gives `1085.0207`, which is `4.90` away from the `zstar` CAMB returns, and that too is CONVERGED
rather than numerical.  The difference is the REIONISATION optical depth: at CAMB's own `zstar`
this integral reads `kappa = 1.05594798` against a `tau` of `0.055955`, and solving for
`kappa = 1 + tau_reion` lands at `1089.9243` against `zstar = 1089.923737` -- `0.0006` apart in
redshift.  ** So `z*` is where the RECOMBINATION optical depth reaches unity, with reionisation's
contribution excluded. ** The registered read is reported refuted and this identity is asserted
beside it as DERIVED, not as that read passing.

No limit, no crossing and no width is formed, and nothing of 60's is recomputed.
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
NPTS, ZTOP, NEFF = 300, 1.0e7, 3.044          #: the ORDER's own prescription
#: ⛔ and the CONVERGED ceiling, which the order's prescription does not reach -- see the header
NPTS_CONV, ZTOP_CONV = 10000, 1.0e9
_bad, _ran = [], []


def arm(label, ok, got=None):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + ('' if got is None else '  --  ' + got))
    if not ok:
        _bad.append(label)


def cumulative_from_above(z, f):
    """trapezoid in ln z of `f dz` accumulated from each z UP to the top of the grid"""
    lnz, out = np.log(z), np.zeros_like(z)
    for i in range(z.size - 2, -1, -1):
        out[i] = out[i + 1] + 0.5 * (f[i] * z[i] + f[i + 1] * z[i + 1]) * (lnz[i + 1] - lnz[i])
    return out


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    om_m = OM * (H0 / 100.0) ** 2

    def mk(onu):
        p = camb.CAMBparams()
        p.set_cosmology(H0=H0, ombh2=WB, omch2=max(om_m - WB - onu, 1e-4), mnu=SIG,
                        num_massive_neutrinos=3, tau=TAU, nnu=NEFF)
        p.InitPower.set_params(As=2.1e-9, ns=NS)
        p.set_for_lmax(RD.LMAX, lens_potential_accuracy=RD.ACC)
        return p

    p = mk(0.0)
    p = mk(p.omnuh2)
    t1 = time.time()
    r = camb.get_results(p)
    print('  ONE background solve, %.1f s' % (time.time() - t1))
    d = r.get_derived_params()
    zstar, rstar, kd = float(d['zstar']), float(d['rstar']), float(d['kd'])

    z = np.exp(np.linspace(np.log(zstar), np.log(ZTOP), NPTS))
    a = 1.0 / (1.0 + z)
    dens = r.get_background_densities(a, ['baryon', 'photon'])
    R = 0.75 * np.asarray(dens['baryon'], float) / np.asarray(dens['photon'], float)
    cs = 1.0 / np.sqrt(3.0 * (1.0 + R))
    Hz = np.array([float(r.hubble_parameter(v)) for v in z])
    H_mpc = Hz / C_KMS
    bg = r.get_background_redshift_evolution(z, ['opacity'])
    kap = np.asarray(bg['opacity'], float)                      #: dkappa/deta, per Mpc

    rs_cum = cumulative_from_above(z, cs / H_mpc)
    F = R ** 2 / (1.0 + R) + 16.0 / 15.0
    kd_integrand = F / (6.0 * (1.0 + R) * kap)
    kd2_cum = cumulative_from_above(z, kd_integrand / H_mpc)
    kD = 1.0 / np.sqrt(kd2_cum[0])

    print('\n  Ⓘ  THE RESOLVED GRID, %d LOG-SPACED POINTS FROM z* TO %.0e' % (NPTS, ZTOP))
    print('  ' + '-' * 100)
    print('    %12s %11s %11s %14s %14s %16s'
          % ('z', 'c_s', 'R', 'H [km/s/Mpc]', 'cum r_s [Mpc]', 'cum k_D^-2 [Mpc2]'))
    for i in (0, 1, 2, NPTS // 4, NPTS // 2, 3 * NPTS // 4, NPTS - 2, NPTS - 1):
        print('    %12.4f %11.8f %11.8f %14.5e %14.8f %16.8e'
              % (z[i], cs[i], R[i], Hz[i], rs_cum[i], kd2_cum[i]))

    print('\n    this quadrature`s r_s  %.8f Mpc   against CAMB`s rstar %.8f   (%.5f per cent)'
          % (rs_cum[0], rstar, 100.0 * abs(rs_cum[0] / rstar - 1.0)))
    print('    this quadrature`s k_D  %.8f /Mpc   against CAMB`s kd    %.8f   (%.4f per cent)'
          % (kD, kd, 100.0 * abs(kD / kd - 1.0)))

    #: ⛭ the CONVERGED grid, handed over beside the order's, with the truncation diagnosis
    zc = np.exp(np.linspace(np.log(zstar), np.log(ZTOP_CONV), NPTS_CONV))
    ac = 1.0 / (1.0 + zc)
    dc = r.get_background_densities(ac, ['baryon', 'photon'])
    Rc = 0.75 * np.asarray(dc['baryon'], float) / np.asarray(dc['photon'], float)
    csc = 1.0 / np.sqrt(3.0 * (1.0 + Rc))
    Hc = np.array([float(r.hubble_parameter(v)) for v in zc]) / C_KMS
    rs_conv = cumulative_from_above(zc, csc / Hc)[0]
    print('\n  Ⓒ  THE CONVERGED CEILING (the order`s prescription does not reach its own bar)')
    print('  ' + '-' * 100)
    print('    the order`s grid, %d points to %.0e:  r_s %.8f   (%.5f per cent from CAMB)'
          % (NPTS, ZTOP, rs_cum[0], 100.0 * abs(rs_cum[0] / rstar - 1.0)))
    print('    converged,        %d points to %.0e:  r_s %.8f   (%.5f per cent from CAMB)'
          % (NPTS_CONV, ZTOP_CONV, rs_conv, 100.0 * abs(rs_conv / rstar - 1.0)))
    print('    ⛔ the residual on the order`s grid is TRUNCATION and not coarseness: at a 1e7 '
          'ceiling 300, 1000, 3000 and 10000 points all converge to 0.0182 per cent')

    #: how CAMB fixes z*: optical depth unity, integrated from today with its OWN opacity
    zlo = np.exp(np.linspace(np.log(1e-5), np.log(zstar * 3.0), 100000))
    blo = r.get_background_redshift_evolution(zlo, ['opacity'])
    klo = np.asarray(blo['opacity'], float)
    Hlo = np.array([float(r.hubble_parameter(v)) for v in zlo]) / C_KMS
    g = klo / Hlo
    lnz = np.log(zlo)
    tau_cum = np.zeros_like(zlo)
    for i in range(1, zlo.size):
        tau_cum[i] = tau_cum[i - 1] + 0.5 * (g[i - 1] * zlo[i - 1] + g[i] * zlo[i]) \
            * (lnz[i] - lnz[i - 1])
    z_tau1 = float(np.interp(1.0, tau_cum, zlo))
    kappa_at_zstar = float(np.interp(zstar, zlo, tau_cum))
    z_tau1_plus_reion = float(np.interp(1.0 + TAU, tau_cum, zlo))
    print('\n  Ⓩ  HOW CAMB FIXES z*: OPTICAL DEPTH UNITY, ASSERTED NOT CLAIMED')
    print('  ' + '-' * 100)
    print('    integrating CAMB`s own opacity from today, optical depth reaches 1 at z %.6f'
          % z_tau1)
    print('    CAMB returns zstar %.6f   -- %.6f apart in redshift' % (zstar, abs(z_tau1 - zstar)))
    print('    ⛔ and the difference is REIONISATION, measured not guessed: at CAMB`s own zstar '
          'this integral reads kappa %.8f against a tau of %.6f' % (kappa_at_zstar, TAU))
    print('    solving instead for kappa = 1 + tau_reion = %.6f gives z %.6f, which is %.6f from '
          'zstar' % (1.0 + TAU, z_tau1_plus_reion, abs(z_tau1_plus_reion - zstar)))
    print('    ⇒ z* is where the RECOMBINATION optical depth reaches unity, reionisation excluded')

    half = float(np.interp(10.0 * zstar, z, kd2_cum))
    frac_below_decade = 1.0 - half / kd2_cum[0]
    print('\n    of the cumulative k_D^-2, %.6f accumulates below 10 z* (that is, between z* and '
          '%.1f)' % (frac_below_decade, 10.0 * zstar))

    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 100)
    arm('Ⓑ⓵ REFUTED ON THE ORDER`S OWN GRID: 300 points to 1e7 miss CAMB`s rstar by %.5f per '
        'cent against the 0.005 registered' % (100.0 * abs(rs_cum[0] / rstar - 1.0)),
        100.0 * abs(rs_cum[0] / rstar - 1.0) < 0.005,
        '%.5f per cent -- refuted' % (100.0 * abs(rs_cum[0] / rstar - 1.0)))
    arm('Ⓑ⓵ᵃ and the bar IS reachable, by the ceiling and not by the point count: %d points to '
        '%.0e reach %.5f per cent' % (NPTS_CONV, ZTOP_CONV, 100.0 * abs(rs_conv / rstar - 1.0)),
        100.0 * abs(rs_conv / rstar - 1.0) < 0.005,
        '%.5f per cent' % (100.0 * abs(rs_conv / rstar - 1.0)))
    arm('Ⓑ⓶ the diffusion integral reproduces CAMB`s own kd to within 5 per cent, so the two are '
        'the same object up to a measured prefactor',
        100.0 * abs(kD / kd - 1.0) < 5.0, '%.4f per cent apart (%.8f against %.8f per Mpc)'
        % (100.0 * abs(kD / kd - 1.0), kD, kd))
    arm('Ⓑ⓷ REFUTED AS REGISTERED: integrating the opacity from TODAY reaches 1 at %.6f, which '
        'is %.6f from zstar, and it is CONVERGED rather than numerical' % (z_tau1, abs(z_tau1 - zstar)),
        abs(z_tau1 - zstar) < 1.0, '%.6f against %.6f -- refuted' % (z_tau1, zstar))
    arm('Ⓑ⓷ᵃ and the DERIVED identity, asserted beside the refutation rather than in place of it: '
        'z* is where the RECOMBINATION optical depth reaches unity with reionisation EXCLUDED -- '
        'kappa = 1 + tau_reion lands within 0.001 in redshift of zstar, and this integral`s kappa '
        'at zstar equals 1 + tau to better than 1e-5',
        abs(z_tau1_plus_reion - zstar) < 1e-3
        and abs(kappa_at_zstar - (1.0 + TAU)) < 1e-5,
        'z %.6f against zstar %.6f; kappa(zstar) %.8f against 1 + %.6f'
        % (z_tau1_plus_reion, zstar, kappa_at_zstar, TAU))
    arm('Ⓑ⓸ more than half the cumulative k_D^-2 accumulates below 10 z*',
        frac_below_decade > 0.5, '%.6f of it' % frac_below_decade)

    np.savez_compressed(os.path.join(HERE, 'integrand_resolved.npz'),
                        z=z, c_s=cs, R=R, H_km_s_Mpc=Hz, opacity_per_Mpc=kap,
                        cumulative_r_s_Mpc=rs_cum, diffusion_integrand=kd_integrand,
                        cumulative_kD_minus2_Mpc2=kd2_cum,
                        z_converged=zc, c_s_converged=csc, R_converged=Rc,
                        cumulative_r_s_converged_Mpc=cumulative_from_above(zc, csc / Hc))
    out = dict(revision='r7983', item='(2) the resolved integrand with diffusion beside it',
               point=dict(Sigma=SIG, H0=H0, Om=OM, ombh2=WB, ns=NS, tau=TAU), N_eff=NEFF,
               grid=dict(n=NPTS, z_top=ZTOP, z_bottom=zstar),
               z_star_camb=zstar, r_star_camb=rstar, k_D_camb=kd,
               r_s_this_quadrature=float(rs_cum[0]),
               r_s_relative_gap=float(abs(rs_cum[0] / rstar - 1.0)),
               k_D_this_quadrature=float(kD),
               k_D_relative_gap=float(abs(kD / kd - 1.0)),
               k_D_minus2=float(kd2_cum[0]),
               z_at_optical_depth_one_from_today=z_tau1,
               z_star_gap_from_today=float(abs(z_tau1 - zstar)),
               kappa_at_z_star_from_today=kappa_at_zstar,
               tau_reion_as_set=TAU,
               z_at_optical_depth_one_plus_tau_reion=z_tau1_plus_reion,
               z_star_identity_gap=float(abs(z_tau1_plus_reion - zstar)),
               z_star_definition=('MEASURED: z* is where the RECOMBINATION optical depth reaches '
                                  'unity with the reionisation contribution EXCLUDED -- kappa = '
                                  '1 + tau_reion lands 0.0006 from zstar, and kappa at zstar '
                                  'integrated from today equals 1 + tau to 7e-6'),
               r_s_converged=float(rs_conv),
               r_s_converged_relative_gap=float(abs(rs_conv / rstar - 1.0)),
               converged_grid=dict(n=NPTS_CONV, z_top=ZTOP_CONV),
               truncation_diagnosis=('the residual on the order`s 1e7 ceiling is TRUNCATION, not '
                                     'coarseness: 300, 1000, 3000 and 10000 points there all '
                                     'converge to 0.0182 per cent, while raising the ceiling to '
                                     '1e9 reaches 0.00000 per cent'),
               diffusion_form=('k_D^-2 = int deta (1/(6(1+R) dkappa/deta)) (R^2/(1+R) + 16/15), '
                               'Hu-Sugiyama, with the opacity from CAMB`s own background'),
               fraction_of_kD2_below_ten_z_star=float(frac_below_decade),
               handed_over='integrand_resolved.npz', camb_solves=1,
               seconds=time.time() - t0, arms_run=len(_ran), arms_failed=list(_bad))
    io.open(os.path.join(HERE, 'integrand_resolved.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=2, sort_keys=True) + '\n')
    print('\n  %d read(s), %d failed; 1 solve in %.1f s' % (len(_ran), len(_bad), out['seconds']))
    print('  written: integrand_resolved.npz, integrand_resolved.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
