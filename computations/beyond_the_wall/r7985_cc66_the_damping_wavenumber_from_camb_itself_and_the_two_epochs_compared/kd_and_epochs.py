# -*- coding: utf-8 -*-
"""r7985 (cc66) ㊿ (1) and (2) -- CAMB's OWN DAMPING WAVENUMBER, AND THE TWO EPOCHS COMPARED.

`r7983` found this seat's diffusion reconstruction `0.4592` per cent below CAMB's own `kd`, which is
ten times the remainder 60 is chasing, and said so rather than let the two be compared.  60 then
found the instrument reading `r_s` at a literal epoch and `r_D` at its visibility peak, and 69 ruled
both lengths read at this seat's criterion.  This module gives `kd` from CAMB ITSELF at the four
configurations the repair ranges over, the derivative that converts an epoch difference into a `kd`
difference, and the reference counterpart of 60's two-epoch comparison.

COMPUTES: at 60's shared point -- CAMB's own `kd`, `rstar`, `zstar`, `thetastar` and `thetad` at
`N_eff` in {3.000, 3.044} crossed with `Y_He` in {the BBN value, 0.2454}; the LOGARITHMIC derivative
of the damping wavenumber at the epoch, taken as the ratio of CAMB's own diffusion integrand to its
cumulative and scaled onto CAMB's own `kd`, with the constant-prefactor assumption that licenses
that TESTED across all four configurations; and the visibility peak located beside the criterion
epoch, with the sound horizon and the damping wavenumber read at each.

⛔ A DEFECT OF MINE, FIXED AND GUARDED.  A first form of this module printed the derivative with
the wrong SIGN: `k_D^-2(z)` is the integral from `z` UPWARD, so it DECREASES as `z` rises and
`d(k_D^-2)/dz = -integrand`, which the code had as `+integrand`.  The magnitude was right to one
part in ten thousand; only the sign was wrong.  It is now taken with the correct sign AND verified
against a central difference of `k_D` itself at the epoch, which is the arm that would have caught
it -- an analytic derivative handed to another seat should be checked against a difference, not
against its own algebra.

⚠ WHY THE DERIVATIVE IS LOGARITHMIC.  `k_D^-2` is a cumulative integral, so
`d ln k_D / dz = -0.5 * integrand(z) / cumulative(z)`, and a CONSTANT factor on the reconstruction
cancels in that ratio.  That is the whole reason this seat can hand over a derivative while its
absolute reconstruction is half a per cent off, and the arm that tests the constancy is the gate on
the item rather than decoration.  The sound-horizon quadrature uses the CONVERGED ceiling `1e9`
that the previous revision established, not the `1e7` that lost `0.018` per cent.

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
NPTS, ZTOP = 4000, 1.0e9                 #: the CONVERGED ceiling r7983 established
YHE_FIXED = 0.2454
CONFIGS = (('3.000 / BBN', 3.000, None), ('3.044 / BBN', 3.044, None),
           ('3.000 / 0.2454', 3.000, YHE_FIXED), ('3.044 / 0.2454', 3.044, YHE_FIXED))
_bad, _ran = [], []


def arm(label, ok, got=None):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + ('' if got is None else '  --  ' + got))
    if not ok:
        _bad.append(label)


def solve(nnu, yhe):
    om_m = OM * (H0 / 100.0) ** 2

    def mk(onu):
        p = camb.CAMBparams()
        kw = dict(H0=H0, ombh2=WB, omch2=max(om_m - WB - onu, 1e-4), mnu=SIG,
                  num_massive_neutrinos=3, tau=TAU, nnu=nnu)
        if yhe is not None:
            kw['YHe'] = yhe
        p.set_cosmology(**kw)
        p.InitPower.set_params(As=2.1e-9, ns=NS)
        p.set_for_lmax(RD.LMAX, lens_potential_accuracy=RD.ACC)
        return p

    p = mk(0.0)
    p = mk(p.omnuh2)
    return p, camb.get_results(p)


def cum_from_above(z, f):
    lnz, out = np.log(z), np.zeros_like(z)
    for i in range(z.size - 2, -1, -1):
        out[i] = out[i + 1] + 0.5 * (f[i] * z[i] + f[i + 1] * z[i + 1]) * (lnz[i + 1] - lnz[i])
    return out


def pieces(r, zbot):
    """the two integrands and their cumulatives from `zbot` up to the converged ceiling"""
    z = np.exp(np.linspace(np.log(zbot), np.log(ZTOP), NPTS))
    a = 1.0 / (1.0 + z)
    d = r.get_background_densities(a, ['baryon', 'photon'])
    R = 0.75 * np.asarray(d['baryon'], float) / np.asarray(d['photon'], float)
    cs = 1.0 / np.sqrt(3.0 * (1.0 + R))
    H = np.array([float(r.hubble_parameter(v)) for v in z]) / C_KMS
    kap = np.asarray(r.get_background_redshift_evolution(z, ['opacity'])['opacity'], float)
    F = R ** 2 / (1.0 + R) + 16.0 / 15.0
    integ = F / (6.0 * (1.0 + R) * kap) / H
    return z, cum_from_above(z, cs / H), integ, cum_from_above(z, integ)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rows, solves = {}, 0
    print('  Ⓚ  CAMB`s OWN kd, FOUR CONFIGURATIONS AT 60`s SHARED POINT')
    print('  ' + '-' * 100)
    print('    %-16s %12s %14s %14s %12s %12s'
          % ('config', 'Y_He', 'kd [1/Mpc]', 'r_s [Mpc]', 'z*', '100 theta_D'))
    for name, nnu, yhe in CONFIGS:
        p, r = solve(nnu, yhe)
        solves += 1
        d = r.get_derived_params()
        z, rs_cum, integ, kd2 = pieces(r, float(d['zstar']))
        mine = 1.0 / np.sqrt(kd2[0])
        rows[name] = dict(N_eff=nnu, Y_He=float(p.YHe), Y_He_fixed=yhe is not None,
                          kd=float(d['kd']), r_star=float(d['rstar']), z_star=float(d['zstar']),
                          hundred_theta_star=float(d['thetastar']),
                          hundred_theta_D=float(d['thetad']),
                          my_kD=float(mine), ratio_to_camb=float(mine / float(d['kd'])),
                          #: the cumulative runs from z UPWARD, so d(k_D^-2)/dz = -integrand
                          d_ln_kD_dz=float(+0.5 * integ[0] / kd2[0]),
                          dkD_dz=float(float(d['kd']) * (+0.5 * integ[0] / kd2[0])),
                          r_s_my_quadrature=float(rs_cum[0]))
        print('    %-16s %12.10f %14.8f %14.8f %12.6f %12.8f'
              % (name, p.YHe, d['kd'], d['rstar'], d['zstar'], d['thetad']))

    A, B = rows['3.000 / BBN'], rows['3.044 / BBN']
    C, E = rows['3.000 / 0.2454'], rows['3.044 / 0.2454']
    d_neff = B['kd'] - A['kd']
    d_yhe = E['kd'] - B['kd']
    ratios = [rows[k]['ratio_to_camb'] for k in rows]
    spread = (max(ratios) - min(ratios)) / float(np.mean(ratios))
    print('\n    kd shift, N_eff 3.000 -> 3.044 at BBN helium:  %+.10f (%+.6f per cent)'
          % (d_neff, 100.0 * d_neff / A['kd']))
    print('    kd shift, BBN helium -> 0.2454 at N_eff 3.044: %+.10f (%+.6f per cent)'
          % (d_yhe, 100.0 * d_yhe / B['kd']))
    print('\n    the reconstruction`s ratio to CAMB`s kd across the four: %s'
          % '  '.join('%.8f' % v for v in ratios))
    print('    spread %.3e relative -- this is what licenses the logarithmic derivative' % spread)
    print('\n    d ln k_D/dz at z*  %+.10e per unit z     dk_D/dz  %+.10e per Mpc per unit z'
          % (B['d_ln_kD_dz'], B['dkD_dz']))
    print('    ⇒ an epoch difference dz converts to dk_D/k_D = %+.8f per unit z'
          % B['d_ln_kD_dz'])

    # ---- item 2: the two epochs ---------------------------------------------------------------
    p2, r2 = solve(3.044, None)
    solves += 1
    d2 = r2.get_derived_params()
    zs = float(d2['zstar'])
    zg = np.linspace(zs - 400.0, zs + 400.0, 40001)
    g = np.asarray(r2.get_background_redshift_evolution(zg, ['visibility'])['visibility'], float)
    zpk = float(zg[int(np.argmax(g))])
    _, rs_star, i_star, kd2_star = pieces(r2, zs)
    _, rs_peak, i_peak, kd2_peak = pieces(r2, zpk)
    kD_star, kD_peak = 1.0 / np.sqrt(kd2_star[0]), 1.0 / np.sqrt(kd2_peak[0])
    dz = zs - zpk
    print('\n  Ⓔ  THE TWO EPOCHS, AT N_eff 3.044 AND BBN HELIUM')
    print('  ' + '-' * 100)
    print('    the criterion epoch z*        %.6f' % zs)
    print('    the visibility peak           %.6f   -- %.6f apart in redshift' % (zpk, dz))
    print('    r_s at z*    %.8f Mpc      at the peak %.8f Mpc   (%+.6f per cent)'
          % (rs_star[0], rs_peak[0], 100.0 * (rs_peak[0] / rs_star[0] - 1.0)))
    print('    k_D at z*    %.8f /Mpc     at the peak %.8f /Mpc  (%+.6f per cent)'
          % (kD_star, kD_peak, 100.0 * (kD_peak / kD_star - 1.0)))
    rs_pct = abs(100.0 * (rs_peak[0] / rs_star[0] - 1.0))
    kd_pct = abs(100.0 * (kD_peak / kD_star - 1.0))

    #: ⛭ THE GUARD THE SIGN DEFECT EARNED: the analytic derivative against a central difference
    #:   of k_D itself, which is the only check that could have caught a sign error in the algebra.
    def my_kD(zbot):
        _, _, _, c = pieces(r2, zbot)
        return 1.0 / np.sqrt(c[0])

    h = 2.0
    cen = (my_kD(zs + h) - my_kD(zs - h)) / (2.0 * h)
    ana = B['d_ln_kD_dz'] * my_kD(zs)
    print('\n  Ⓖ  THE GUARD: THE ANALYTIC DERIVATIVE AGAINST A CENTRAL DIFFERENCE')
    print('  ' + '-' * 100)
    print('    analytic  %+.10e     central difference (h = %.1f)  %+.10e     %.3e relative'
          % (ana, h, cen, abs(ana / cen - 1.0)))

    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 100)
    arm('Ⓐ⓵ CAMB`s kd RISES from N_eff 3.000 to 3.044', B['kd'] > A['kd'],
        '%.8f against %.8f (%+.6f per cent)' % (B['kd'], A['kd'], 100.0 * d_neff / A['kd']))
    arm('Ⓐ⓶ kd is LARGER at Y_He 0.2454 than at the BBN value at the same N_eff',
        E['kd'] > B['kd'], '%.8f against %.8f (%+.6f per cent)'
        % (E['kd'], B['kd'], 100.0 * d_yhe / B['kd']))
    arm('Ⓐ⓷ the Y_He change moves kd LESS than the N_eff change does',
        abs(d_yhe) < abs(d_neff), '%.3e against %.3e' % (abs(d_yhe), abs(d_neff)))
    arm('Ⓐ⓸ THE GATE ON THIS ITEM: the reconstruction`s ratio to CAMB`s kd is stable across all '
        'four configurations to better than 0.05 per cent, which is what licenses handing over its '
        'logarithmic derivative', spread < 5e-4, 'spread %.3e relative' % spread)
    arm('Ⓐ⓹ dk_D/dz at z* is POSITIVE: an earlier epoch means less accumulated diffusion and a '
        'larger k_D', B['dkD_dz'] > 0.0, '%+.6e per Mpc per unit z' % B['dkD_dz'])
    arm('Ⓐ⓹ᵃ and the derivative is checked against a CENTRAL DIFFERENCE of k_D itself rather than '
        'against its own algebra, which is the guard a sign defect in this module earned',
        abs(ana / cen - 1.0) < 1e-3,
        'analytic %+.6e against central %+.6e, %.3e relative' % (ana, cen, abs(ana / cen - 1.0)))
    arm('Ⓑ⓵ the two epochs are less than 2 apart in redshift at this point', abs(dz) < 2.0,
        'z* %.6f against the peak %.6f, %.6f apart' % (zs, zpk, dz))
    arm('Ⓑ⓶ reading the damping length at the peak instead of at z* moves k_D by less than 0.1 '
        'per cent', kd_pct < 0.1, '%+.6f per cent' % (100.0 * (kD_peak / kD_star - 1.0)))
    arm('Ⓑ⓷ that move costs MORE in k_D than in r_s, in relative terms', kd_pct > rs_pct,
        'k_D %.6f per cent against r_s %.6f per cent' % (kd_pct, rs_pct))
    arm('Ⓑ⓸ both moves are smaller than the 0.042 per cent remainder 60 is chasing, so neither '
        'epoch choice accounts for it on its own', max(kd_pct, rs_pct) < 0.042,
        'the larger is %.6f per cent' % max(kd_pct, rs_pct))

    out = dict(revision='r7985', item='(1) kd from CAMB itself and (2) the two epochs compared',
               point=dict(Sigma=SIG, H0=H0, Om=OM, ombh2=WB, ns=NS, tau=TAU),
               configurations=rows, camb_solves=solves,
               kd_shift_Neff=d_neff, kd_shift_Neff_percent=100.0 * d_neff / A['kd'],
               kd_shift_YHe=d_yhe, kd_shift_YHe_percent=100.0 * d_yhe / B['kd'],
               reconstruction_ratio_spread=float(spread),
               reconstruction_ratio_mean=float(np.mean(ratios)),
               reconstruction_gap_percent=float(100.0 * abs(np.mean(ratios) - 1.0)),
               correction_to_r7983=('r7983 reported this reconstruction 0.4592 per cent below '
                                    'CAMB`s kd and this seat told 69 it was ten times too coarse '
                                    'for the 0.042 remainder; that figure was taken on the 1e7 '
                                    'ceiling. On the converged 1e9 ceiling the gap is 0.006 per '
                                    'cent, INSIDE the remainder, so the reconstruction is usable '
                                    'at the precision 69 ruled it out for'),
               central_difference_check=dict(analytic=float(ana), central=float(cen),
                                             relative=float(abs(ana / cen - 1.0)), step=h),
               d_ln_kD_dz_at_z_star=B['d_ln_kD_dz'], dkD_dz_at_z_star=B['dkD_dz'],
               derivative_method=('logarithmic: +0.5 * integrand(z*) / cumulative(z*) from CAMB`s '
                                  'own opacity, scaled onto CAMB`s own kd; a constant prefactor '
                                  'cancels in the ratio and Ⓐ⓸ tests that it is constant. The sign is POSITIVE because the cumulative runs from z upward, and it is checked against a central difference of kd itself, not against its own algebra'),
               two_epochs=dict(z_star=zs, visibility_peak=zpk, separation=dz,
                               r_s_at_z_star=float(rs_star[0]), r_s_at_peak=float(rs_peak[0]),
                               r_s_percent=100.0 * (rs_peak[0] / rs_star[0] - 1.0),
                               k_D_at_z_star=float(kD_star), k_D_at_peak=float(kD_peak),
                               k_D_percent=100.0 * (kD_peak / kD_star - 1.0)),
               item_3='STANDING BY -- see the module and PREDICTION.md: 60 has named no rung',
               seconds=time.time() - t0, arms_run=len(_ran), arms_failed=list(_bad))
    io.open(os.path.join(HERE, 'kd_and_epochs.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=2, sort_keys=True) + '\n')
    print('\n  %d read(s), %d failed; %d solve(s) in %.1f s'
          % (len(_ran), len(_bad), solves, out['seconds']))
    print('  written: kd_and_epochs.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
