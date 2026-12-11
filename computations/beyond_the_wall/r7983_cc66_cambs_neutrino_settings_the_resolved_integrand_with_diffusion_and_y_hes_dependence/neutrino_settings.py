# -*- coding: utf-8 -*-
"""r7983 (cc66) ㊾ ① and ③ -- CAMB's NEUTRINO SETTINGS ACROSS A SUM LADDER, AND Y_He's DEPENDENCE.

60 needs the PER-STATE degeneracy to rule its second repair, and the mass-splitting setting to see
which of its rungs matches this seat's.  Both are properties of the parameter object CAMB builds,
so neither costs a solve: this module runs the same two-pass construction `r7923`'s module uses and
reads the object back.

COMPUTES: at 60's shared point, across a sum ladder -- the mass-splitting setting, the number of
massive species, the eigenstate count, the per-eigenstate degeneracies and mass fractions, the
massless count, `N_eff` and `omnuh2`; and separately CAMB's BBN helium fraction at `N_eff = 3.000`
and `3.044` with its derivatives against the baryon density and the species number, two-sided and
one-sided at declared steps.

⚠ ZERO CAMB SOLVES.  Nothing here runs the Boltzmann code; every figure is read off the parameter
object or the BBN predictor, which is why the whole item is free.  No limit, no crossing and no
width is formed, and nothing of 60's is recomputed.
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
SIG0, H0, OM, WB, NS, TAU = [float(v) for v in np.asarray(_Z['point'], float)]
LADDER = (0.0, 0.03, 0.06, 0.1, 0.3)
H_WB, H_NNU = 2e-4, 0.1
_bad, _ran = [], []


def arm(label, ok, got=None):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + ('' if got is None else '  --  ' + got))
    if not ok:
        _bad.append(label)


def params(sigma, wb=None, nnu=None):
    """`ref555_deg._params`'s own two-pass construction -- no solve."""
    wb = WB if wb is None else wb
    om_m = OM * (H0 / 100.0) ** 2

    def mk(onu):
        p = camb.CAMBparams()
        kw = dict(H0=H0, ombh2=wb, omch2=max(om_m - wb - onu, 1e-4), mnu=sigma,
                  num_massive_neutrinos=3, tau=TAU)
        if nnu is not None:
            kw['nnu'] = nnu
        p.set_cosmology(**kw)
        p.InitPower.set_params(As=2.1e-9, ns=NS)
        p.set_for_lmax(RD.LMAX, lens_potential_accuracy=RD.ACC)
        return p

    p = mk(0.0)
    return mk(p.omnuh2)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    print('  60`s shared point: H0 %.7f  Om %.8f  wb %.10f  ns %.10f  tau %.10f'
          % (H0, OM, WB, NS, TAU))
    print('  the construction passes NO `neutrino_hierarchy` argument, which is `r7923` ruling (1)')

    rows = {}
    print('\n  Ⓝ  THE LADDER (zero CAMB solves)')
    print('  ' + '-' * 100)
    print('    %8s %9s %9s %9s %14s %14s %14s'
          % ('Sigma', 'eigen', 'massive', 'massless', 'degeneracies', 'fractions', 'omnuh2'))
    for s in LADDER:
        p = params(s)
        deg = [float(v) for v in np.asarray(p.nu_mass_degeneracies, float)
               [:int(p.nu_mass_eigenstates)]]
        fra = [float(v) for v in np.asarray(p.nu_mass_fractions, float)
               [:int(p.nu_mass_eigenstates)]]
        rows['%.3f' % s] = dict(
            sum_eV=s, nu_mass_eigenstates=int(p.nu_mass_eigenstates),
            num_nu_massive=int(p.num_nu_massive), num_nu_massless=float(p.num_nu_massless),
            nu_mass_degeneracies=deg, nu_mass_fractions=fra,
            N_eff=float(p.N_eff), omnuh2=float(p.omnuh2), YHe=float(p.YHe))
        print('    %8.3f %9d %9d %9.3f %14s %14s %14.10f'
              % (s, p.nu_mass_eigenstates, p.num_nu_massive, p.num_nu_massless,
                 '[' + ', '.join('%.4f' % v for v in deg) + ']',
                 '[' + ', '.join('%.3f' % v for v in fra) + ']', p.omnuh2))

    nz = [k for k in rows if rows[k]['sum_eV'] > 0]
    arm('Ⓐ⓵ at EVERY nonzero sum the setting is strictly DEGENERATE -- one eigenstate carrying the '
        'whole 3.044 as its degeneracy, mass fraction 1.0, and no massless species left',
        all(rows[k]['nu_mass_eigenstates'] == 1
            and abs(rows[k]['nu_mass_degeneracies'][0] - 3.044) < 5e-4
            and abs(rows[k]['nu_mass_fractions'][0] - 1.0) < 1e-12
            and abs(rows[k]['num_nu_massless']) < 1e-12 for k in nz),
        '%d nonzero rung(s), every one 1 eigenstate at degeneracy 3.0440' % len(nz))
    z0 = rows['0.000']
    arm('Ⓐ⓶ and at a sum of ZERO the whole 3.044 is MASSLESS with no massive eigenstate, so the '
        'split moves DISCONTINUOUSLY at zero -- a rung built there is not the limit of the others',
        abs(z0['num_nu_massless'] - 3.044) < 5e-4 and z0['omnuh2'] == 0.0
        and z0['num_nu_massive'] == 0,
        'massless %.4f, massive %d, omnuh2 %.3e'
        % (z0['num_nu_massless'], z0['num_nu_massive'], z0['omnuh2']))
    ratio = [rows[k]['omnuh2'] / rows[k]['sum_eV'] for k in sorted(nz, key=float)]
    spread = (max(ratio) - min(ratio)) / float(np.mean(ratio))
    arm('Ⓐ⓷ omnuh2 is LINEAR in the sum to better than 0.1 per cent across the nonzero rungs',
        spread < 1e-3, 'omnuh2/Sigma spread %.3e; the constant is %.6f per eV, so Sigma/%.4f eV'
        % (spread, float(np.mean(ratio)), 1.0 / float(np.mean(ratio))))

    # ---- item 3: Y_He ---------------------------------------------------------------------------
    y3000 = float(params(SIG0, nnu=3.000).YHe)
    y3044 = float(params(SIG0, nnu=3.044).YHe)
    ybase = float(params(SIG0).YHe)
    dy_dwb_two = (float(params(SIG0, wb=WB + H_WB).YHe)
                  - float(params(SIG0, wb=WB - H_WB).YHe)) / (2.0 * H_WB)
    dy_dwb_one = (float(params(SIG0, wb=WB + H_WB).YHe) - ybase) / H_WB
    dy_dn_two = (float(params(SIG0, nnu=3.044 + H_NNU).YHe)
                 - float(params(SIG0, nnu=3.044 - H_NNU).YHe)) / (2.0 * H_NNU)
    dy_dn_one = (float(params(SIG0, nnu=3.044 + H_NNU).YHe) - y3044) / H_NNU

    print('\n  Ⓨ  CAMB`s BBN HELIUM FRACTION AT THE SHARED POINT (zero solves)')
    print('  ' + '-' * 100)
    print('    Y_He at N_eff 3.000  %.12f' % y3000)
    print('    Y_He at N_eff 3.044  %.12f   (the default, and it matches the bank`s %.10f)'
          % (y3044, ybase))
    print('    the whole 3.000 -> 3.044 change: %+.12f' % (y3044 - y3000))
    print('    dY_He/d(omega_b)  two-sided %+.8f   one-sided %+.8f   (step %.1e)'
          % (dy_dwb_two, dy_dwb_one, H_WB))
    print('    dY_He/dN_eff      two-sided %+.8f   one-sided %+.8f   (step %.2f)'
          % (dy_dn_two, dy_dn_one, H_NNU))

    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 100)
    arm('Ⓒ⓵ Y_He RISES with N_eff', y3044 > y3000,
        '%.12f against %.12f' % (y3044, y3000))
    arm('Ⓒ⓶ dY_He/d(omega_b) is NEGATIVE', dy_dwb_two < 0.0, '%+.8f' % dy_dwb_two)
    arm('Ⓒ⓷ the whole 3.000 -> 3.044 change in Y_He is below 0.001 absolute',
        abs(y3044 - y3000) < 1e-3, '%+.12f' % (y3044 - y3000))
    arm('Ⓒ⓸ both derivatives agree two-sided against one-sided to better than 5 per cent, so what '
        '60 is handed are derivatives and not step artefacts',
        abs(dy_dwb_one / dy_dwb_two - 1.0) < 0.05
        and abs(dy_dn_one / dy_dn_two - 1.0) < 0.05,
        'omega_b %.4f per cent, N_eff %.4f per cent'
        % (100.0 * abs(dy_dwb_one / dy_dwb_two - 1.0),
           100.0 * abs(dy_dn_one / dy_dn_two - 1.0)))

    out = dict(revision='r7983', item='(1) the neutrino settings and (3) Y_He`s dependence',
               point=dict(H0=H0, Om=OM, ombh2=WB, ns=NS, tau=TAU),
               camb_solves=0, ladder=rows,
               omnuh2_per_eV=float(np.mean(ratio)), omnuh2_per_eV_spread=float(spread),
               eV_per_omnuh2=1.0 / float(np.mean(ratio)),
               Y_He=dict(at_3000=y3000, at_3044=y3044, default=ybase, change=y3044 - y3000,
                         d_d_ombh2=dict(two_sided=dy_dwb_two, one_sided=dy_dwb_one, step=H_WB),
                         d_d_Neff=dict(two_sided=dy_dn_two, one_sided=dy_dn_one, step=H_NNU)),
               seconds=time.time() - t0, arms_run=len(_ran), arms_failed=list(_bad))
    io.open(os.path.join(HERE, 'neutrino_settings.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=2, sort_keys=True) + '\n')
    print('\n  %d read(s), %d failed; 0 solve(s) in %.1f s' % (len(_ran), len(_bad), out['seconds']))
    print('  written: neutrino_settings.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
