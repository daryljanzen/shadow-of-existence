# -*- coding: utf-8 -*-
"""r7979 (cc66) ㊼ ① -- CAMB's THERMODYNAMICS AT 60's SHARED POINT, BANKED FOR 60.

60's `r7978` expresses its code difference as a shift in `ell` in `TE` between `500` and `800`, and
`r7977` found that difference looks like the damping scale.  To turn either into a physical
statement 60 needs the thermodynamic quantities CAMB actually builds at the shared cosmology, and
the derivative that converts a damping-ratio difference into an equivalent `N_eff` shift.

COMPUTES: at 60's shared ⒜ point, in the configuration `r7923`'s reference module builds -- `z*`,
`H(z*)`, `r_s(z*)`, `r_D(z*)`, `theta*`, `theta_D`, `theta_D/theta*`, the visibility function's peak
and full width at half maximum in BOTH redshift and conformal time, and `T_CMB`, `N_eff` and `Y_He`
as the parameter object actually carries them; then `d(theta_D/theta*)/dN_eff` there, two-sided and
one-sided.

⚠ The visibility as a function of `z` and as a function of conformal time are different functions
-- they differ by the Jacobian `dz/dtau` -- so their peaks are different numbers and are reported
as two measurements rather than one.  No limit, no crossing and no width of the sum is formed.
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
H_NEFF = 0.1                      #: the N_eff step, declared
_bad, _ran = [], []


def arm(label, ok, got=None):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + ('' if got is None else '  --  ' + got))
    if not ok:
        _bad.append(label)


def solve(nnu=None):
    """`ref555_deg._params`'s own configuration, optionally with `N_eff` moved."""
    om_m = OM * (H0 / 100.0) ** 2

    def mk(onu):
        p = camb.CAMBparams()
        kw = dict(H0=H0, ombh2=WB, omch2=max(om_m - WB - onu, 1e-4), mnu=SIG,
                  num_massive_neutrinos=3, tau=TAU)
        if nnu is not None:
            kw['nnu'] = nnu
        p.set_cosmology(**kw)
        p.InitPower.set_params(As=2.1e-9, ns=NS)
        p.set_for_lmax(RD.LMAX, lens_potential_accuracy=RD.ACC)
        return p

    p = mk(0.0)
    p = mk(p.omnuh2)
    return p, camb.get_results(p)


def ratio(nnu=None):
    p, r = solve(nnu)
    d = r.get_derived_params()
    return float(d['thetad']) / float(d['thetastar']), p, r, d


def peak_and_fwhm(x, g):
    """the argmax and the full width at half maximum, by linear interpolation on each flank"""
    i = int(np.argmax(g))
    half = 0.5 * g[i]
    lo = hi = float('nan')
    for j in range(i, 0, -1):
        if g[j - 1] <= half <= g[j]:
            lo = x[j - 1] + (half - g[j - 1]) * (x[j] - x[j - 1]) / (g[j] - g[j - 1])
            break
    for j in range(i, g.size - 1):
        if g[j + 1] <= half <= g[j]:
            hi = x[j] + (half - g[j]) * (x[j + 1] - x[j]) / (g[j + 1] - g[j])
            break
    return float(x[i]), float(g[i]), lo, hi, abs(hi - lo)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    print('  the shared point: Sigma %.4f  H0 %.7f  Om %.8f  wb %.10f  ns %.10f  tau %.10f'
          % (SIG, H0, OM, WB, NS, TAU))

    rat, p, r, d = ratio()
    solves = 1
    zstar, rstar = float(d['zstar']), float(d['rstar'])
    thstar, thd, kd = float(d['thetastar']), float(d['thetad']), float(d['kd'])
    rD = float(np.pi / kd)
    Hstar = float(r.hubble_parameter(zstar))

    #: the visibility, in z and in conformal time -- two different functions
    zg = np.linspace(max(zstar - 900.0, 1.0), zstar + 900.0, 36001)
    gz = np.asarray(r.get_background_redshift_evolution(zg, ['visibility'])['visibility'], float)
    zpk, zamp, zlo, zhi, zw = peak_and_fwhm(zg, gz)
    tstar = float(r.conformal_time(zstar))
    tg = np.linspace(max(tstar - 160.0, 1.0), tstar + 160.0, 32001)
    gt = np.asarray(r.get_background_time_evolution(tg, ['visibility'])['visibility'], float)
    tpk, tamp, tlo, thi, tw = peak_and_fwhm(tg, gt)

    print('\n  Ⓣ  THE THERMODYNAMIC BANK')
    print('  ' + '-' * 100)
    print('    z*                      %.6f' % zstar)
    print('    H(z*)                   %.6f km/s/Mpc' % Hstar)
    print('    r_s(z*)                 %.6f Mpc' % rstar)
    print('    r_D(z*) = pi/k_D        %.6f Mpc   (k_D %.8f /Mpc)' % (rD, kd))
    print('    100 theta*              %.8f' % thstar)
    print('    100 theta_D             %.8f' % thd)
    print('    theta_D / theta*        %.8f' % rat)
    print('    visibility, in z:       peak %.6f   FWHM %.6f   (%.6f to %.6f)'
          % (zpk, zw, zlo, zhi))
    print('    visibility, in eta:     peak %.6f Mpc   FWHM %.6f Mpc   (%.6f to %.6f)'
          % (tpk, tw, tlo, thi))
    print('    eta(z*) %.6f Mpc    eta_maxvis %.6f Mpc    eta_0 %.6f Mpc'
          % (tstar, float(r.tau_maxvis), float(r.tau0)))
    print('    T_CMB %.6f K    N_eff %.6f    Y_He %.10f    (as the params object carries them)'
          % (float(p.TCMB), float(p.N_eff), float(p.YHe)))

    rp, _, _, _ = ratio(float(p.N_eff) + H_NEFF)
    rm, _, _, _ = ratio(float(p.N_eff) - H_NEFF)
    solves += 2
    two = (rp - rm) / (2.0 * H_NEFF)
    one = (rp - rat) / H_NEFF
    print('\n  Ⓝ  d(theta_D/theta*)/dN_eff  AT THAT POINT, step %.3f' % H_NEFF)
    print('  ' + '-' * 100)
    print('    two-sided %+.10f     one-sided %+.10f     they differ by %.4f per cent'
          % (two, one, 100.0 * abs(one / two - 1.0)))
    print('    so an equivalent N_eff shift is  dN_eff = d(theta_D/theta*) / %+.10f' % two)

    #: ⛭ DECLARED CROSS-CHECKS, not registered reads: three identities the bank must satisfy if the
    #:   quantities mean what they are labelled, each printed with its own residual.
    rat_from_lengths = rD / rstar
    print('\n  Ⓧ  CROSS-CHECKS (declared here, NOT registered reads)')
    print('  ' + '-' * 100)
    print('    theta_D/theta* from the two ANGLES %.10f  against r_D/r_s %.10f   (%.3e relative)'
          % (rat, rat_from_lengths, abs(rat / rat_from_lengths - 1.0)))
    print('    this module`s grid peak in eta %.6f against CAMB`s own tau_maxvis %.6f   '
          '(%.3e relative)'
          % (tpk, float(r.tau_maxvis), abs(tpk / float(r.tau_maxvis) - 1.0)))
    print('    H(z*) against the radiation-plus-matter estimate: %.6e against %.6e'
          % (Hstar, H0 * np.sqrt(OM * (1.0 + zstar) ** 3
                                 + (1.0 - OM) + 4.15e-5 / (H0 / 100.0) ** 2
                                 * (1.0 + zstar) ** 4)))

    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 100)
    arm('Ⓐ⓵ the visibility peak sits at a HIGHER redshift than CAMB`s z*', zpk > zstar,
        'peak %.6f against z* %.6f' % (zpk, zstar))
    arm('Ⓐ⓶ theta_D/theta* lands between 0.2 and 0.5', 0.2 < rat < 0.5, '%.8f' % rat)
    arm('Ⓐ⓷ d(theta_D/theta*)/dN_eff is POSITIVE: more relativistic species damp more',
        two > 0.0, '%+.10f' % two)
    arm('Ⓐ⓸ the two-sided and one-sided estimates agree to better than 5 per cent, so what 60 is '
        'handed is a derivative and not a step artefact',
        abs(one / two - 1.0) < 0.05, '%.4f per cent apart' % (100.0 * abs(one / two - 1.0)))
    arm('Ⓐ⓹ the visibility FWHM in z is between 50 and 150', 50.0 < zw < 150.0, '%.6f' % zw)

    out = dict(revision='r7979', item='(1) CAMB`s thermodynamics at 60`s shared point',
               point=dict(Sigma=SIG, H0=H0, Om=OM, ombh2=WB, ns=NS, tau=TAU),
               z_star=zstar, H_at_z_star=Hstar, r_s_at_z_star=rstar, r_D=rD, k_D=kd,
               hundred_theta_star=thstar, hundred_theta_D=thd, theta_D_over_theta_star=rat,
               z_drag=float(d['zdrag']), r_drag=float(d['rdrag']),
               visibility_in_z=dict(peak=zpk, amplitude=zamp, half_lo=zlo, half_hi=zhi, fwhm=zw),
               visibility_in_conformal_time=dict(peak=tpk, amplitude=tamp, half_lo=tlo,
                                                 half_hi=thi, fwhm=tw),
               eta_at_z_star=tstar, eta_maxvis=float(r.tau_maxvis), eta_0=float(r.tau0),
               T_CMB=float(p.TCMB), N_eff=float(p.N_eff), Y_He=float(p.YHe),
               d_ratio_d_Neff=dict(two_sided=two, one_sided=one, step=H_NEFF,
                                   relative_gap=abs(one / two - 1.0)),
               note=('the visibility in z and in conformal time are different functions, differing '
                     'by dz/deta, so their peaks are two measurements and not one'),
               cross_checks=dict(
                   ratio_from_angles=rat, ratio_from_lengths=rat_from_lengths,
                   ratio_relative_gap=abs(rat / rat_from_lengths - 1.0),
                   grid_peak_vs_camb_tau_maxvis=abs(tpk / float(r.tau_maxvis) - 1.0)),
               camb_solves=solves, seconds=time.time() - t0,
               arms_run=len(_ran), arms_failed=list(_bad))
    print('\n  %d read(s), %d failed; %d solve(s) in %.1f s'
          % (len(_ran), len(_bad), solves, out['seconds']))
    io.open(os.path.join(HERE, 'thermo.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=2, sort_keys=True) + '\n')
    print('  written: thermo.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
