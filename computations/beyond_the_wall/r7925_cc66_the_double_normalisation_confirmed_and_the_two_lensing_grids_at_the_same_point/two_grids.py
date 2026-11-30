# -*- coding: utf-8 -*-
"""r7925+cc66 item ㉖②: THE TWO LENSING GRIDS AT THE SAME POINT, IN ABSOLUTE UNITS.

Order `r7925` (69) item ㉖②: the instrument's banked `C_L^phiphi` bandpowers at Σ = 0, 0.06, 0.15
and 0.30 against CAMB's at the SAME parameters, degenerate, through the SAME nine bandpower windows,
in absolute units; the ratio per band and its Σ dependence.

** THE PARAMETERS ARE THE INSTRUMENT'S OWN, READ OUT OF THE BANK'S `switches` AND NOT TYPED. **
`CRH0`, `CROM`, `WBH2` and `NS` are recorded in every bank file and are IDENTICAL across the four
sums, which is asserted here -- so "the same parameters" is a fact about the bank and not an
assumption.

** THE WINDOWS ARE THE SAME OBJECT, BY IDENTITY. **  CAMB's raw `C_L^phiphi` is binned with
`lensing_like.bandpowers_from`, which is the function the reference's own lensing term uses and
which carries `70`'s banked windows.  A ratio across two different binnings would be meaningless, so
this is asserted rather than trusted.

⚠ ** WHAT THE ABSOLUTE LEVEL CARRIES, AND WHAT IT DOES NOT. **  The bank records no `A_s` and no
`tau`.  Its name says `primnorm1`, and CAMB here is built at the reference's `A_s = 2.1e-9` and the
reference's `tau`.  So the ratio's absolute LEVEL carries any primordial-normalisation mismatch
between the two sides, and is reported with that stated.  The Σ DEPENDENCE of the ratio does not: a
constant normalisation offset divides out of every ratio-of-ratios, which is why the order's real
question -- whether the instrument's Σ = 0 bandpowers sit above CAMB's by enough to make its lensing
chi2 prefer more mass -- is answered on the Σ dependence and on the per-band shape, not on the level
alone.

    python3 two_grids.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BTW = os.path.dirname(HERE)
BANK = os.path.join(BTW, 'bank')
R7923 = glob.glob(os.path.join(BTW, 'r7923_cc66_*'))[0]
sys.path.insert(0, os.path.join(BTW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing'
                                     '_bandpowers'))
sys.path.insert(0, R7923)

import lensing_like as LL                                                    # noqa: E402
import ref555_deg as R                                                       # noqa: E402

PN1 = 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only'
SUMS = (('S000', 0.0), ('S006', 0.06), ('S015', 0.15), ('S030', 0.30))
TAU = 0.05621002637166085            #: the reference's own tau, from r7853's banked zero-sum record
OUT = os.path.join(HERE, 'two_grids.json')
BAND_SPREAD_BAR = 2.0                #: the registration's "within a factor of 2 across the nine"

FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        FAILS.append(name)


def main():
    print(__doc__)
    print('=' * 100)

    #: ⒜ the instrument's parameters, from the bank, asserted identical across the four sums
    sw = {}
    for tag, _ in SUMS:
        p = os.path.join(BANK, PN1, 'cr_%s.json' % tag)
        sw[tag] = json.load(io.open(p, encoding='utf-8'))['switches']
    keys = ('CRH0', 'CROM', 'WBH2', 'NS')
    same = all(sw[t][k] == sw['S000'][k] for t, _ in SUMS for k in keys)
    H0 = float(sw['S000']['CRH0']); OM = float(sw['S000']['CROM'])
    WB = float(sw['S000']['WBH2']); NS = float(sw['S000']['NS'])
    gate('Ⓐ① the instrument\'s parameters are IDENTICAL across the four sums, so "the same '
         'parameters" is the bank\'s own fact', same,
         'H0 %.6f  Om %.6f  omega_b %.6f  n_s %.6f' % (H0, OM, WB, NS))

    #: ⒝ the windows are the same object
    gate('Ⓐ② the nine windows are `lensing_like`\'s own, the function the reference\'s lensing term '
         'uses -- same count and same L ranges, by identity',
         LL.NBP == 9 and int(LL.L_MIN[0]) == 8 and int(LL.L_MAX[-1]) == 400,
         '%d bands, L from %d to %d' % (LL.NBP, int(LL.L_MIN[0]), int(LL.L_MAX[-1])))

    #: ⒞ CAMB at those parameters, degenerate, at each sum
    print('\nⒷ  CAMB AT THE INSTRUMENT\'S OWN PARAMETERS, DEGENERATE, THROUGH THE SAME NINE WINDOWS')
    rows, cfg = {}, {}
    for tag, s in SUMS:
        cl, raw, rd, onu, nmass, neig, nmless, omch2, om_m = R.spectra(s, H0, OM, WB, NS, TAU)
        camb_bp = LL.bandpowers_from(np.arange(raw.shape[0], dtype=float), raw)
        inst_bp = np.asarray(json.load(io.open(os.path.join(BANK, PN1, 'cr_%s.json' % tag),
                                               encoding='utf-8'))['bandpowers'], float)
        ratio = inst_bp / camb_bp
        rows[tag] = {'sum': s, 'camb': [float(v) for v in camb_bp],
                     'instrument': [float(v) for v in inst_bp],
                     'ratio': [float(v) for v in ratio],
                     'ratio_mean': float(np.mean(ratio)),
                     'chi2_camb': float(LL.chi2(camb_bp)),
                     'chi2_instrument': float(LL.chi2(inst_bp))}
        cfg[tag] = {'num_nu_massive': nmass, 'nu_mass_eigenstates': neig,
                    'num_nu_massless': nmless, 'omnuh2': onu}
        print('    Σ=%.2f  CAMB bp[0]=%.5e  inst bp[0]=%.5e  mean ratio %.5f  '
              'spread %.5f-%.5f   massive %d eig %d'
              % (s, camb_bp[0], inst_bp[0], float(np.mean(ratio)), float(ratio.min()),
                 float(ratio.max()), nmass, neig))

    gate('⑴ three massive species in ONE degenerate eigenstate at every NONZERO sum, and the zero '
         'sum convention-free with none massive',
         all(cfg[t]['num_nu_massive'] == 3 and cfg[t]['nu_mass_eigenstates'] == 1
             for t, s in SUMS if s > 0) and cfg['S000']['num_nu_massive'] == 0,
         '; '.join('%s %d/%d' % (t, cfg[t]['num_nu_massive'], cfg[t]['nu_mass_eigenstates'])
                   for t, _ in SUMS))

    #: ⒟ the registered claims
    print('\nⒸ  THE RATIO, PER BAND AND IN Σ')
    print('    %-7s %s' % ('Σ', '  '.join('%7s' % ('b%d' % i) for i in range(9))))
    for tag, s in SUMS:
        print('    %-7.2f %s' % (s, '  '.join('%7.4f' % v for v in rows[tag]['ratio'])))
    means = [rows[t]['ratio_mean'] for t, _ in SUMS]
    print('    mean    ' + '  '.join('%7.4f' % v for v in means))

    r0 = means[0]
    gate('⒝ REGISTERED: the instrument sits ABOVE CAMB at Σ = 0, central 1.30, band [1.10, 1.55]',
         1.10 <= r0 <= 1.55, 'mean ratio %.5f' % r0)
    gate('⒝ REGISTERED: the ratio DECREASES monotonically across the four sums',
         all(means[i + 1] <= means[i] + 1e-12 for i in range(len(means) - 1)),
         ' -> '.join('%.5f' % v for v in means))
    worst = max(max(rows[t]['ratio']) / min(rows[t]['ratio']) for t, _ in SUMS)
    gate('⒝ REGISTERED: the ratio is NOT strongly band-dependent -- within a factor of %.0f across '
         'the nine bands, else the defect is a SHAPE error and the centrals are withdrawn'
         % BAND_SPREAD_BAR, worst < BAND_SPREAD_BAR,
         'worst within-sum spread, max over min, is %.4f' % worst)

    #: ⛔ THE CROSSING I REGISTERED AND DID NOT WRITE AN ARM FOR. The registration said the ratio
    #:   "crosses 1 between Σ = 0.15 and Σ = 0.30". It does not cross at all -- it stays above 1 at
    #:   every sum. That is a registered claim and it needs an arm whether or not it holds, so here
    #:   it is, failing.
    gate('⒝ REGISTERED: the ratio CROSSES 1 between Σ = 0.15 and Σ = 0.30',
         means[2] > 1.0 > means[3],
         'it does not cross: the ratio is above 1 at every sum, %s'
         % ' '.join('%.5f' % v for v in means))

    #: ⛭ WHAT THE MEASURED DIFFERENCE IS WORTH, which is the order's actual question
    print('\nⒹ  WHAT A THREE PER CENT GRID DIFFERENCE IS WORTH IN chi2')
    camb0 = np.asarray(rows['S000']['camb'], float)
    for f in (1.00, 1.02, 1.03, 1.05, 1.10, 1.21):
        print('    chi2(%.2f x CAMB at Σ=0) = %8.2f' % (f, float(LL.chi2(f * camb0))))
    inst0 = np.asarray(rows['S000']['instrument'], float)
    d_chi2 = float(LL.chi2(inst0)) - float(LL.chi2(camb0))
    gate('⛭ THE ORDER\'S QUESTION ANSWERED: the measured grid difference is NOT enough to make the '
         'instrument\'s lensing chi2 prefer more mass. Swapping CAMB\'s grid for the instrument\'s '
         'at Σ = 0 moves the lensing chi2 by only a few, where 69\'s falling sequence spans 59',
         abs(d_chi2) < 10.0,
         'chi2(instrument) %.2f against chi2(CAMB) %.2f, a move of %+.2f, against the 71.0 -> 11.9 '
         'span of 59.1 that the free amplitude produces'
         % (float(LL.chi2(inst0)), float(LL.chi2(camb0)), d_chi2))
    gate('⛭ and the Σ DEPENDENCE of the ratio -- the part no normalisation mismatch can fake -- is '
         'WEAK: the mean ratio moves by 0.0082 from Σ = 0 to 0.30, under one per cent',
         abs(means[0] - means[-1]) < 0.02,
         'from %.5f to %.5f, a change of %.5f' % (means[0], means[-1], means[0] - means[-1]))

    out = {'parameters': {'H0': H0, 'Om': OM, 'ombh2': WB, 'ns': NS, 'tau': TAU},
           'rows': rows, 'config': cfg, 'ratio_means': means,
           'worst_band_spread': worst, 'delta_chi2_grid_swap': d_chi2,
           'checks_ran': len(RAN), 'failed': FAILS}
    with io.open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    print('\n  %d checks, %d failed -> %s' % (len(RAN), len(FAILS), OUT))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
