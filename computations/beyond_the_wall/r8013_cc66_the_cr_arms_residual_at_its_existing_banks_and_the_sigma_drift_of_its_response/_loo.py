# -*- coding: utf-8 -*-
"""r8013 (cc66) -- AN UNREGISTERED DIAGNOSTIC FOR ③: δ_cr's Σ INTERPOLATION, VALIDATED OUT OF SAMPLE.

⛭ ** NO BAR OF `PREDICTION.md` RESTS ON THIS FILE, and it is not ②. **  ② needs 60's `cr` directions
at `Σ = 0.30` and stays NOT MEASURED until `r8014` lands.  What CAN be validated today, with no new
solve and NO CIRCULARITY, is the other half of the construction: the `Σ` interpolation.  Six `cr` sum
nodes are banked, so each can be held out, the spline rebuilt from the remaining five, and δ_cr
predicted at the held-out node and compared with δ_cr measured there.  The held-out node is not in
the fitting set, which is exactly the property `(62)`'s ② could not have.

Read against `⓪ᵇ`'s own thresholds (0.10 data sigmas and 1.0 of chi2 to accept, 0.30 / 9.0 to
reject), so the number means the same thing it meant on `lcdm` -- but recorded as a DIAGNOSTIC of
the `Σ` axis alone, because the directions are what sank `(62)`.

    python3 _loo.py            writes `loo_cr.json`
"""
import glob
import io
import json
import os
import sys

import numpy as np
from scipy.interpolate import CubicSpline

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

NODES = (('S000', 0.00), ('S006', 0.06), ('S015', 0.15),
         ('S030', 0.30), ('S045', 0.45), ('S060', 0.60))


def main():
    print(__doc__)
    print('=' * 104)
    D = json.load(io.open(os.path.join(HERE, 'delta_cr.json'), encoding='utf-8'))
    P = D['points']
    mod = M6.Model6('cr')
    F = mod.cmb.F
    sig = np.sqrt(np.diag(SC.COV))[mod.cmb.ok]
    bp_sig = np.sqrt(np.diag(LL.COV))

    s = np.array([v for _, v in NODES], float)
    dcmb = np.array([P[k]['delta_cmb'] for k, _ in NODES], float)
    dlen = np.array([P[k]['delta_lens'] for k, _ in NODES], float)
    #: the SPECTRUM's own Σ interpolation on the same nodes, for the beside-comparison
    spec = np.array([np.asarray(P[k]['m_inst'], float) * P[k]['amp_inst'] for k, _ in NODES], float)

    rows = []
    for i, (tag, sv) in enumerate(NODES):
        keep = [j for j in range(len(NODES)) if j != i]
        if len(keep) < 4:
            continue
        pr_d = CubicSpline(s[keep], dcmb[keep], axis=0)(sv)
        pr_l = CubicSpline(s[keep], dlen[keep], axis=0)(sv)
        pr_s = CubicSpline(s[keep], spec[keep], axis=0)(sv)
        e_d = pr_d - dcmb[i]
        e_l = pr_l - dlen[i]
        e_s = pr_s - spec[i]
        r = dict(node=tag, sum=sv, held_out=True,
                 delta_max_sigma=float(np.max(np.abs(e_d) / sig)),
                 delta_chi2=float(e_d @ F @ e_d),
                 delta_bp_sigma=float(np.max(np.abs(e_l) / bp_sig)),
                 spectrum_max_sigma=float(np.max(np.abs(e_s) / sig)),
                 spectrum_chi2=float(e_s @ F @ e_s))
        r['factor_sigma'] = (r['spectrum_max_sigma'] / r['delta_max_sigma']
                             if r['delta_max_sigma'] else None)
        r['factor_chi2'] = (r['spectrum_chi2'] / r['delta_chi2']) if r['delta_chi2'] else None
        #: ⛭ HOLDING OUT AN ENDPOINT IS EXTRAPOLATION, NOT INTERPOLATION, and the two are not the
        #: same test.  Said here rather than averaged together.
        r['kind'] = 'extrapolation' if i in (0, len(NODES) - 1) else 'interpolation'
        rows.append(r)
        print('  hold out %-5s (Σ = %.2f, %-13s): δ misses %8.4f sigma / %10.3f chi2 / %7.4f bp '
              'sigma   the spectrum misses %8.4f / %10.3f  ->  %7.2fx and %8.2fx'
              % (tag, sv, r['kind'], r['delta_max_sigma'], r['delta_chi2'], r['delta_bp_sigma'],
                 r['spectrum_max_sigma'], r['spectrum_chi2'], r['factor_sigma'], r['factor_chi2']))

    def verdict_of(rs):
        if all(r['delta_max_sigma'] <= 0.10 and r['delta_chi2'] <= 1.0
               and r['delta_bp_sigma'] <= 0.10 for r in rs):
            return 'ACCEPT'
        if any(r['delta_max_sigma'] > 0.30 or r['delta_chi2'] > 9.0 for r in rs):
            return 'REJECT'
        return 'NEITHER'

    inner = [r for r in rows if r['kind'] == 'interpolation']
    w_s = max(rows, key=lambda r: r['delta_max_sigma'])
    w_c = max(rows, key=lambda r: r['delta_chi2'])
    w_p = max(rows, key=lambda r: r['delta_bp_sigma'])
    f_s = min(r['factor_sigma'] for r in rows)
    f_c = min(r['factor_chi2'] for r in rows)
    verdict = verdict_of(rows)
    v_inner = verdict_of(inner)
    wi_s = max(inner, key=lambda r: r['delta_max_sigma'])
    wi_c = max(inner, key=lambda r: r['delta_chi2'])
    print('\n  worst held-out node: %.4f sigma (%s), %.3f chi2 (%s), %.4f bandpower sigma (%s)'
          % (w_s['delta_max_sigma'], w_s['node'], w_c['delta_chi2'], w_c['node'],
             w_p['delta_bp_sigma'], w_p['node']))
    print('  smallest advantage over the full cr spectrum: %.2fx in the max norm, %.2fx in chi2'
          % (f_s, f_c))
    print('  of the four INTERIOR nodes -- the only genuine interpolations -- the worst is '
          '%.4f sigma (%s) and %.3f chi2 (%s)'
          % (wi_s['delta_max_sigma'], wi_s['node'], wi_c['delta_chi2'], wi_c['node']))
    print('  read against ⓪ᵇ\'s thresholds, the Σ AXIS ALONE would be: %s over all six, %s over '
          'the four interior' % (verdict, v_inner))
    print('  ⛭ this is NOT ②. The directions are what sank (62), and they need 60\'s r8014 bank.')

    out = dict(revision='r8013', arm='cr', diagnostic=True, registered_bar=False,
               what='leave-one-out over the six banked cr sum nodes: the Σ interpolation only',
               nodes=rows, verdict_sum_axis_only=verdict, verdict_interior_only=v_inner,
               worst_interior=dict(max_sigma=wi_s['delta_max_sigma'], at_sigma=wi_s['node'],
                                   chi2=wi_c['delta_chi2'], at_chi2=wi_c['node']),
               worst=dict(max_sigma=w_s['delta_max_sigma'], at_sigma=w_s['node'],
                          chi2=w_c['delta_chi2'], at_chi2=w_c['node'],
                          bp_sigma=w_p['delta_bp_sigma'], at_bp=w_p['node']),
               min_factor=dict(sigma=f_s, chi2=f_c),
               thresholds=dict(accept_sigma=0.10, accept_chi2=1.0, accept_bp=0.10,
                               reject_sigma=0.30, reject_chi2=9.0))
    with io.open(os.path.join(HERE, 'loo_cr.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
