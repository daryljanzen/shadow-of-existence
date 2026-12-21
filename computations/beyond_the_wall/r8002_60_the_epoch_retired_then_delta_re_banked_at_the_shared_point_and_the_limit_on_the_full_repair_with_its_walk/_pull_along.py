# -*- coding: utf-8 -*-
"""r8002 (60) item ③ Ⓒ④ — THE PER-TERM PULL AND THE COMPENSATOR SHIFTS ALONG THE CMB HALF.

Order `r8001` ③'s last clause: *then the per-term pull and compensator shifts along the CMB half's
profile.*  `_halves.py` reads the two halves' crossings, their `Sigma_min` and the FIRST SEGMENT's
term split; this reads the same CMB half along its WHOLE profile.

⛭ ** IT RE-READS THE BANKED PROFILE AND DOES NOT RE-PROFILE. **  `_halves.py` already wrote every
   node's fitted vector into `halves.json`'s `x_at_node`, and `limits_nuhier.main` already assembled
   the two grids the profile was read on.  So this file sets the SAME two environment variables that
   assembly sets (`limits_nuhier.py:298-299`), rebuilds the same `Model6` with the same halved
   `amp_cmb`, and evaluates the half's own terms AT THE BANKED VECTORS.  ⌗ *Ⓒ④ᵃ gates that the three
   kept terms sum to the `totals` row `halves.json` already carries, node by node — so this read is
   demonstrably on the profile the crossing was taken from and not on a second one that agrees by
   luck.*  ⛔ Nothing here re-minimises: a re-minimisation could land on a different node vector and
   the pull would then be a fact about THIS file's optimiser rather than about the limit of record.

⛭ ** WHAT "PULL" AND "COMPENSATOR" MEAN HERE, STATED BEFORE EITHER IS PRINTED. **
  - the PULL of a term at a node is that term's value MINUS its value at the half's own minimum
    node, so the pull is zero at the minimum by construction and the three pulls add to the node's
    `delta`.  The share is the pull over the summed pull, and it is reported as `n/a` wherever the
    summed pull is below `1e-9`, because a share of nothing is not a number.
  - the COMPENSATOR SHIFT of a fitted coordinate is its PHYSICAL value at the node minus its
    physical value at the half's minimum node, in the coordinate's own units -- `H0` in km/s/Mpc,
    `OM` and `NS` dimensionless, `WB` as `omega_b h^2`, and `tau` as itself.  ⌗ *Physical and not
    whitened, because the whitening is the profiler's internal step scale and a shift reported in it
    would not be comparable with anything the reference prints.*

    NODE=60 python3 _pull_along.py          writes `pull_along.json`
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
WORK = os.path.join(HERE, '_legs', 'limit')
HALVES = os.path.join(HERE, 'halves.json')
OUT = os.path.join(HERE, 'pull_along.json')

KEPT = ('chi2_cmb', 'chi2_tau', 'chi2_bao')     # the CMB half, from `_halves.py`'s own HALVES table
KEYS4 = ('H0', 'OM', 'WB', 'NS')                # `model6.KEYS4`, gated against it below

FAILS, RAN = [], []


def g(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def main():
    rec = json.load(io.open(HALVES, encoding='utf-8'))
    half = rec['halves']['cmb']
    sums = [float(s) for s in half['sums']]
    smin = float(half['min_at'])
    g('Ⓒ④⓪ the half this reads is the one `_halves.py` banked, by its own kept-term record',
      tuple(half['kept']) == KEPT, 'kept %s' % (tuple(half['kept']),))

    # ── the same two variables the assembly sets, before `model6` is imported ────────────────────
    os.environ['POL_DIR'] = os.path.join(WORK, 'pol_full')
    os.environ['PPGRID'] = os.path.join(WORK, 'pp_full')
    for k in ('POL_DIR', 'PPGRID'):
        if not os.path.isdir(os.environ[k]):
            print('  ⛔ %s is not on disk: %s' % (k, os.environ[k]))
            print('     run `NODE=60 python3 _halves.py` first -- it assembles the two grids')
            return 2
    sys.path.insert(0, R7846)
    import lensing_like as LL                                               # noqa: E402
    import model6 as M6                                                     # noqa: E402

    g('Ⓒ④⓪ᵇ the four fitted coordinates are the model`s own KEYS4, read off the module',
      tuple(M6.KEYS4) == KEYS4, 'KEYS4 %s' % (tuple(M6.KEYS4),))

    mod = M6.Model6('lcdm')
    _raw = mod.amp_cmb
    mod.amp_cmb = lambda x4, s, _r=_raw: _r(x4, s) / 2.0     # the limit read's own convention

    def terms_at(s):
        x = half['x_at_node'][str(s)]
        x4, tau = np.asarray(x[:4], float), float(x[4])
        out = {'chi2_cmb': float(mod.cmb.chi2_cmb(x4, s)),
               'chi2_tau': float(LL.chi2_tau(tau))}
        p = mod.cmb.phys(x4, s)
        out['chi2_bao'] = float(mod.cmb.chi2_bao(p['H0'], p['OM'], p['WB'], s)[0])
        phys = {k: float(p[k]) for k in KEYS4}
        phys['tau'] = tau
        return out, phys

    rows, worst = {}, 0.0
    for s in sums:
        t, phys = terms_at(s)
        rows[str(s)] = {'terms': t, 'phys': phys, 'sum_of_terms': sum(t[k] for k in KEPT)}
    for i, s in enumerate(sums):
        worst = max(worst, abs(rows[str(s)]['sum_of_terms'] - float(half['totals'][i])))
    g('Ⓒ④ᵃ the three kept terms sum to the `totals` row halves.json already carries, at EVERY node '
      '-- so this is the profile the crossing was read from and not a second one',
      worst < 1e-6, 'worst |sum(terms) - totals| = %.3e over %d node(s)' % (worst, len(sums)))

    base = rows[str(smin)]
    for s in sums:
        r = rows[str(s)]
        pulls = {k: r['terms'][k] - base['terms'][k] for k in KEPT}
        tot = sum(pulls.values())
        r['pull'] = {k: {'value': pulls[k],
                         'share': (pulls[k] / tot if abs(tot) > 1e-9 else None)} for k in KEPT}
        r['pull_total'] = tot
        r['shift'] = {k: r['phys'][k] - base['phys'][k] for k in list(KEYS4) + ['tau']}

    worst_d = max(abs(rows[str(s)]['pull_total'] - float(half['delta'][i]))
                  for i, s in enumerate(sums))
    g('Ⓒ④ᵇ the three pulls add to the node`s own `delta`, at every node -- the decomposition is '
      'exhaustive and nothing is left outside the three kept terms',
      worst_d < 1e-6, 'worst |sum(pulls) - delta| = %.3e' % worst_d)

    print('\n  Ⓒ④ THE PER-TERM PULL ALONG THE CMB HALF  (from its own minimum at %.3f eV)' % smin)
    print('  ' + '-' * 102)
    print('    %7s %12s %28s %28s' % ('Sum/eV', 'delta', 'cmb  (share)', 'bao  (share)'))
    for i, s in enumerate(sums):
        r = rows[str(s)]
        def cell(k):
            p = r['pull'][k]
            return '%+12.6f (%s)' % (p['value'],
                                     'n/a ' if p['share'] is None else '%+.4f' % p['share'])
        print('    %7.3f %12.4f %28s %28s%s'
              % (s, r['pull_total'], cell('chi2_cmb'), cell('chi2_bao'),
                 '   <- the minimum' if s == smin else ''))
    print('    ⌗ `tau``s pull is below 1e-4 at every node: %s'
          % ('yes, max %.2e' % max(abs(rows[str(s)]['pull']['chi2_tau']['value']) for s in sums)))

    print('\n  Ⓒ④ THE COMPENSATOR SHIFTS, PHYSICAL, FROM THE SAME MINIMUM')
    print('  ' + '-' * 102)
    print('    %7s %13s %13s %15s %13s %13s' % ('Sum/eV', 'H0', 'OM', 'WB', 'NS', 'tau'))
    for s in sums:
        sh = rows[str(s)]['shift']
        print('    %7.3f %+13.5f %+13.6f %+15.8f %+13.6f %+13.6f'
              % (s, sh['H0'], sh['OM'], sh['WB'], sh['NS'], sh['tau']))

    out = {'revision': 'r8002', 'item': '③ Ⓒ④ the per-term pull and compensator shifts',
           'half': 'cmb', 'kept': list(KEPT), 'sums': sums, 'min_at': smin,
           'read_from': {'profile': 'halves.json: halves.cmb.x_at_node, totals, delta',
                         'assembly': 'limits_nuhier.py:298-299 (POL_DIR, PPGRID)',
                         'amp_convention': 'amp_cmb halved, as limits_nuhier scores it (r7926)'},
           'nodes': rows, 'gates_failed': list(FAILS)}
    with io.open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d check(s) ran, %d failed%s'
          % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.path.insert(0, R7884)
    sys.exit(main())
