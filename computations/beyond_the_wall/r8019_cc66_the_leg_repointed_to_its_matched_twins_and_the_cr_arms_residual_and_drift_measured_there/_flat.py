# -*- coding: utf-8 -*-
"""r8019 (cc66) (65) ② -- δ_cr's FLATNESS AT THE MATCHED N_eff, by r8011/_bars.py's own definition.

For each direction `k` the move of a quantity across that direction is `max_b |q(k+) - q(k-)| / σ_b`
over the 555 kept bins, and the FLATNESS FACTOR is the spectrum's move divided by δ's move.  The
same construction in `Σ` uses `S000` and `S030`.  This is `r8011/_bars.py`'s own definition, copied
so that `cr`'s factors sit beside `lcdm`'s 59.9 / 55.7 / 65.2 / 327.7 and 58.7 without a redefinition
in between.

    python3 _flat.py           writes `flatness_cr.json`
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R02 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
LEG = os.path.join(R02, '_legs', 'repaired')
os.environ.setdefault('POL_DIR', os.path.join(LEG, 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(LEG, 'pp_full'))
for p in (glob.glob(os.path.join(BW, 'r7846_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7842_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7749_70_*'))[0]):
    sys.path.insert(0, p)
import lensing_like as LL                                                    # noqa: E402
import model6 as M6                                                          # noqa: E402
import score_ttteee as SC                                                    # noqa: E402

KEYS4 = ('H0', 'OM', 'WB', 'NS')
#: `(62)`'s own measured factors, for the beside-comparison the order asks for
LCDM = dict(H0=59.9, OM=55.7, WB=65.2, NS=327.7, sum=58.7)
R11 = glob.glob(os.path.join(BW, 'r8011_cc66_*'))[0]


def main():
    print(__doc__)
    print('=' * 104)
    D = json.load(io.open(os.path.join(HERE, 'delta_cr.json'), encoding='utf-8'))
    P = D['points']
    mod = M6.Model6('cr')
    sig = np.sqrt(np.diag(SC.COV))[mod.cmb.ok]
    bp_sig = np.sqrt(np.diag(LL.COV))
    assert len(sig) == D['kept_bins'], (len(sig), D['kept_bins'])

    def dc(k):
        return np.asarray(P[k]['delta_cmb'], float)

    def inst(k):
        return P[k]['amp_inst'] * np.asarray(P[k]['m_inst'], float)

    def dl(k):
        return np.asarray(P[k]['delta_lens'], float)

    def bpi(k):
        return np.asarray(P[k]['bp_inst'], float)

    rows = {}
    for k in KEYS4:
        a, b = '%sp' % k, '%sm' % k
        dd = float(np.max(np.abs(dc(a) - dc(b)) / sig))
        cc = float(np.max(np.abs(inst(a) - inst(b)) / sig))
        pd = float(np.max(np.abs(dl(a) - dl(b)) / bp_sig))
        pc = float(np.max(np.abs(bpi(a) - bpi(b)) / bp_sig))
        rows[k] = dict(delta=dd, spectrum=cc, factor=(cc / dd) if dd else None,
                       lens_delta=pd, lens_spectrum=pc,
                       lens_factor=(pc / pd) if pd else None, lcdm_factor=LCDM[k])
        print('  %-3s  delta moves %9.4f sigma, the cr spectrum %10.4f  ->  factor %8.2f'
              '   (lcdm %6.1f)' % (k, dd, cc, rows[k]['factor'], LCDM[k]))

    dd = float(np.max(np.abs(dc('S030') - dc('S000')) / sig))
    cc = float(np.max(np.abs(inst('S030') - inst('S000')) / sig))
    srow = dict(delta=dd, spectrum=cc, factor=(cc / dd) if dd else None, lcdm_factor=LCDM['sum'])
    print('  %-3s  delta moves %9.4f sigma, the cr spectrum %10.4f  ->  factor %8.2f'
          '   (lcdm %6.1f)' % ('Σ', dd, cc, srow['factor'], LCDM['sum']))

    #: the size of δ_cr beside `lcdm`'s, at the centre and at the worst of each set
    c = P['S000']
    worst_s = max(P.values(), key=lambda r: r['max_sigma'])
    worst_c = max(P.values(), key=lambda r: r['chi2_delta'])
    worst_p = max(P.values(), key=lambda r: r['max_bp_sigma'])
    size = dict(centre=dict(max_sigma=c['max_sigma'], chi2=c['chi2_delta'],
                            bp_sigma=c['max_bp_sigma']),
                worst_sigma=dict(key=worst_s['key'], value=worst_s['max_sigma']),
                worst_chi2=dict(key=worst_c['key'], value=worst_c['chi2_delta']),
                worst_bp=dict(key=worst_p['key'], value=worst_p['max_bp_sigma']),
                min_sigma=float(min(r['max_sigma'] for r in P.values())),
                lcdm=dict(centre_max_sigma=0.1993, centre_chi2=1.912, centre_bp=0.5750,
                          worst_max_sigma=0.4585, worst_chi2=9.871, worst_bp=1.6517))
    print('\n  at the cr centre: %.4f sigma, %.3f of chi2, %.4f bandpower sigma'
          % (c['max_sigma'], c['chi2_delta'], c['max_bp_sigma']))
    print('  lcdm at its centre: 0.1993, 1.912, 0.5750  ->  cr is %.2fx and %.2fx'
          % (c['max_sigma'] / 0.1993, c['chi2_delta'] / 1.912))
    print('  worst of the %d: %.4f sigma (%s), %.3f chi2 (%s), %.4f bandpower sigma (%s)'
          % (len(P), worst_s['max_sigma'], worst_s['key'], worst_c['chi2_delta'], worst_c['key'],
             worst_p['max_bp_sigma'], worst_p['key']))
    print('  smallest point of the %d: %.4f sigma (lcdm\'s WORST of 22 was 0.4585)'
          % (len(P), size['min_sigma']))

    #: the order's ratio reading, as a band over the points
    rb = {}
    for k, r in sorted(P.items()):
        q = r['ratio_cmb']
        rb[k] = dict(lo=q['lo'], hi=q['hi'], median=q['median'], max_abs_dev=q['max_abs_dev'],
                     n_usable=q['n_usable'], n_near_zero=q['n_near_zero'])
    wd = max(rb.values(), key=lambda v: (v['max_abs_dev'] or 0.0))
    print('\n  the ratio reading: at the centre %.6f .. %.6f (median %.6f) over %d usable bins, '
          '%d within a sigma of zero' % (rb['S000']['lo'], rb['S000']['hi'], rb['S000']['median'],
                                         rb['S000']['n_usable'], rb['S000']['n_near_zero']))
    print('  worst departure from unity over the %d points: %.4f' % (len(P), wd['max_abs_dev']))

    out = dict(revision='r8019', arm='cr', directions=rows, sum=srow, size=size, ratio=rb,
               worst_ratio_dev=wd['max_abs_dev'], definition=(
                   'move(q, k) = max_b |q(k+) - q(k-)| / sigma_b over the 555 kept bins; '
                   'factor = move(spectrum) / move(delta); r8011/_bars.py verbatim'))
    with io.open(os.path.join(HERE, 'flatness_cr.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
