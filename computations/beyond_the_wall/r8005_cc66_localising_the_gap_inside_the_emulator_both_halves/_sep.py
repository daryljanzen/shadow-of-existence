# -*- coding: utf-8 -*-
"""r8005 (cc66) item ② second part -- SEPARATING the carried separable response from the `phi-phi`
sum-node interpolation.

Order `r8005` (69) item **(60)** ② asks for the lensing half "separating the separable response
from the `phi-phi` interpolation".  `pp_shape(x4, Sum)` is a banked `base(Sum)` splined across the
sum nodes, times a response `[1 + g.x + h.x^2/2]` whose `g` and `h` are measured at `Sum = 0` and
carried to every sum.  Comparing `pp_model` at the PROFILE's point against live CAMB moves both at
once, so it cannot say which one is wrong.

⛭ ** THE SEPARATION, WHICH IS ONE EXTRA SOLVE PER NODE. **  Evaluate the same halved `pp_model` at
`x4 = 0` -- the arm's own centre, where the response factor is exactly `1` by construction -- and
compare it with CAMB re-solved at the CENTRE's physical parameters for that same `Sum`.  What is
left is the sum-node interpolation ALONE.  The profile point's own departure minus this one is what
the carried response contributes.

⛭ ** AND A BANKED NODE IS MARKED AS ONE. **  The grid holds `Sum = 0.00, 0.06, 0.15, 0.30, 0.45,
0.60` (and a carried negative); `0.03, 0.10, 0.20, 0.25` fall BETWEEN them.  If the interpolation is
the fault, the departure is small at the banked sums and larger between them.  If it grows smoothly
THROUGH the banked sums, the spline is innocent and the base itself is what departs.

    python3 -I _sep.py

Resumable: one JSON per node under `_sepnodes/`.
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
os.environ.setdefault('POL_DIR', os.path.join(R02, '_legs', 'repaired', 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(R02, '_legs', 'repaired', 'pp_full'))
for p in (glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0],
          glob.glob(os.path.join(BW, 'r7846_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7842_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7749_70_*'))[0]):
    sys.path.insert(0, p)
import lensing_like as LL                                                    # noqa: E402
import model6 as M6                                                          # noqa: E402

sys.path.insert(0, HERE)
import _lens as LN                                                           # noqa: E402
import _live as LV                                                           # noqa: E402

OUT = os.path.join(HERE, '_sepnodes')
TAU0 = 0.054                                      # the CMB half pins tau here at every node
ZERO = [0.0, 0.0, 0.0, 0.0]


def banked_sums(m6):
    """the sums the grid actually holds, read off `Model6`'s own spline knots and not retyped"""
    return [float(v) for v in m6.pp_sums]


def main():
    os.makedirs(OUT, exist_ok=True)
    m_h = LN._mod()
    m_r = M6.Model6('lcdm')
    have = banked_sums(m_r)
    sums = json.load(io.open(os.path.join(R02, 'halves.json'),
                             encoding='utf-8'))['halves']['cmb']['sums']
    rows = []
    for s in sums:
        s = float(s)
        path = os.path.join(OUT, '%.3f.json' % s)
        if os.path.exists(path):
            rows.append(json.load(io.open(path, encoding='utf-8')))
            print('  skip (already done): %.3f' % s, flush=True)
            continue
        ph = m_r.cmb.phys(ZERO, s)
        mh = np.asarray(m_h.pp_model(ZERO, s, TAU0), float)
        _ls, _tt, _te, _ee, raw, _rd = LV.solve(ph['H0'], ph['OM'], ph['WB'], ph['NS'], TAU0, s)
        live = np.asarray(LL.bandpowers_from(np.arange(raw.shape[0], dtype=float), raw), float)
        r = mh / live
        rec = dict(sum=s, at='x4 = 0, the arm centre, where the response factor is exactly 1',
                   banked=bool(any(abs(s - b) < 1e-9 for b in have)),
                   phys={k: float(v) for k, v in ph.items()}, tau=TAU0,
                   halved=[float(v) for v in mh], live=[float(v) for v in live],
                   ratio=[float(v) for v in r], ratio_mean=float(np.mean(r)),
                   worst_abs_pct=float(100.0 * np.max(np.abs(r - 1.0))),
                   chi2_halved=float(LL.chi2(mh)), chi2_live=float(LL.chi2(live)))
        json.dump(rec, io.open(path, 'w', encoding='utf-8'), indent=1, sort_keys=True)
        rows.append(rec)
        print('  Sigma=%-5s %-9s interpolation-only ratio %7.4f  worst %5.2f%%  '
              'chi2 halved %8.4f  live %8.4f'
              % (s, '[BANKED]' if rec['banked'] else '[between]', rec['ratio_mean'],
                 rec['worst_abs_pct'], rec['chi2_halved'], rec['chi2_live']), flush=True)

    #: the profile point's own departure, from `②`'s own record, so the split is arithmetic on
    #: two measured ratios and not a second solve of either side
    prof = json.load(io.open(os.path.join(HERE, 'lens_half.json'), encoding='utf-8'))['cmb']
    out = dict(item='(60) ② -- the separation', revision='r8005', node='cc66',
               banked_sums=have, tau=TAU0, n_response_directions=int(m_r.n_dirs),
               spline_span=[float(m_r.s_lo), float(m_r.s_hi)],
               sums=[r['sum'] for r in rows],
               banked=[r['banked'] for r in rows],
               interpolation_only_ratio=[r['ratio_mean'] for r in rows],
               interpolation_only_worst_pct=[r['worst_abs_pct'] for r in rows],
               profile_point_ratio=prof['ratio_mean'],
               response_contribution=[float(a - b) for a, b in
                                      zip(prof['ratio_mean'],
                                          [r['ratio_mean'] for r in rows])],
               chi2_halved_at_centre=[r['chi2_halved'] for r in rows],
               chi2_live_at_centre=[r['chi2_live'] for r in rows])
    with io.open(os.path.join(HERE, 'lens_separation.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    print('\n  Sigma   interp-only   profile-point   response share')
    for s, a, b, c in zip(out['sums'], out['interpolation_only_ratio'],
                          out['profile_point_ratio'], out['response_contribution']):
        print('   %-6s %11.5f %15.5f %15.5f' % (s, a, b, c))
    print('\n  wrote lens_separation.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
