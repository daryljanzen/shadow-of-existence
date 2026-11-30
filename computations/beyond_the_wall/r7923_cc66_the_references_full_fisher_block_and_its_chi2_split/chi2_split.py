# -*- coding: utf-8 -*-
"""r7923+cc66 item ㉕②: THE REFERENCE PROFILE'S χ² SPLIT BY TERM, AT Σ = 0, 0.06, 0.15, 0.30.

Order `r7923` (69) item ㉕②, registered at `498c7d3e2` before this file existed: **no term's χ²
FALLS** with Σ by more than `0.5`, the CMB term carries `> 50 %` of the rise, τ carries `< 5 %`, and
the total is monotone. The point of the registration is the comparison 69 will make: the
instrument's minimum sits at `0.06` eV, so on ITS side some term must fall. If none falls on mine,
the split names the puller.

** THE OTHER FIVE PARAMETERS ARE RE-PROFILED AT EVERY SUM **, which is what the order asks and what
makes the split meaningful: a split at fixed parameters would attribute to Σ what is really the
other parameters failing to move.  Free: `H0, Om, omega_b, n_s, tau`.  The amplitude is profiled in
closed form inside the scorer at every evaluation, as `r7853` does.

⛭ **TWO PASSES PER SUM, AND THE SECOND IS NOT COSMETIC.**  Each sum is warm-started from the
previous sum's minimum (as `r7853`'s own driver does, so the convergence is like-for-like) and then
RE-POLISHED from a fresh simplex at the point found.  The registered claim is that no term falls by
more than `0.5`, and an under-converged profile is precisely what would manufacture a fall of that
size: the polish is there so a fall, if one is reported, is the likelihood's and not the minimiser's.
Both passes' totals are recorded, so the reader can see how much the polish moved.

⚠ Σ = 0 IS A BOUNDARY of the physical region and the first rung sits on it; that is the order's own
choice of grid and the split is reported there as given.

    python3 chi2_split.py
"""
import io
import json
import os
import sys

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import ref555_deg as R                                                       # noqa: E402

SUMS = [0.0, 0.06, 0.15, 0.30]
#: the 555 likelihood's OWN Σ = 0 minimum, read out of r7903's banked record, never typed
BANKED555 = os.path.join(os.path.dirname(HERE), 'r7903_cc66_the_reference_on_the_instruments_own_'
                                                'mask_the_fisher_block_and_the_early_isw_share',
                         'mask_out', 'instr555_rd_camb_0.000.json')
TERMS = ('chi2_cmb', 'chi2_lens', 'chi2_tau', 'chi2_bao')
FALL_SLACK = 0.5                 #: the registered slack for re-profiling noise
OUT = os.path.join(HERE, 'chi2_split.json')

FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        FAILS.append(name)
    return ok


def profile_at(sum_ev, start):
    """Nelder-Mead over (H0, Om, wb, ns, tau), then a re-polish from a fresh simplex"""
    def f(x):
        if not all(lo <= v <= hi for v, (lo, hi) in zip(x, R.BOX)):
            return 1e9
        return R.score555(sum_ev, *x)[0]

    a = minimize(f, np.array(start, float), method='Nelder-Mead',
                 options=dict(xatol=1e-3, fatol=5e-3, maxfev=500))
    b = minimize(f, np.array(a.x, float), method='Nelder-Mead',
                 options=dict(xatol=1e-3, fatol=5e-3, maxfev=500))
    best = b if float(b.fun) <= float(a.fun) else a
    tot, det = R.score555(sum_ev, *best.x)
    det.update(nfev_pass1=int(a.nfev), nfev_pass2=int(b.nfev),
               total_pass1=float(a.fun), total_pass2=float(b.fun),
               polish_gain=float(a.fun) - float(best.fun),
               start=[float(v) for v in start])
    return det


def run_profiles(start):
    """the four degenerate re-profiles; banks incrementally so a kill keeps the work"""
    rows = {}
    for s in SUMS:
        det = profile_at(s, start)
        rows['%.2f' % s] = det
        start = (det['H0'], det['Om'], det['ombh2'], det['ns'], det['tau'])   # warm start
        print('  S=%.2f  total %11.4f  cmb %10.4f  lens %8.4f  tau %7.4f  bao %8.4f   '
              'A %.6f  (nfev %d+%d, polish %+.4f)  massive %d eig %d massless %.4f'
              % (s, det['total'], det['chi2_cmb'], det['chi2_lens'], det['chi2_tau'],
                 det['chi2_bao'], det['amplitude'], det['nfev_pass1'], det['nfev_pass2'],
                 det['polish_gain'], det['num_nu_massive'], det['nu_mass_eigenstates'],
                 det['num_nu_massless']))
        with io.open(OUT, 'w', encoding='utf-8') as fh:
            fh.write(json.dumps({'rows': rows}, indent=1, sort_keys=True))
    return rows


def run_checks(rows, banked):
    print('\n@2 THE SPLIT, AS DIFFERENCES FROM Sigma = 0')
    z = rows['0.00']
    print('    %-6s %12s %12s %12s %12s %12s' % ('Sigma', 'Dtotal', 'Dcmb', 'Dlens', 'Dtau', 'Dbao'))
    deltas = {}
    for s in SUMS:
        k = '%.2f' % s
        d = {t: rows[k][t] - z[t] for t in TERMS}
        d['total'] = rows[k]['total'] - z['total']
        deltas[k] = d
        print('    %-6.2f %12.4f %12.4f %12.4f %12.4f %12.4f'
              % (s, d['total'], d['chi2_cmb'], d['chi2_lens'], d['chi2_tau'], d['chi2_bao']))

    tot = [rows['%.2f' % s]['total'] for s in SUMS]
    gate('A the total is MONOTONE non-decreasing in Sigma',
         all(tot[i + 1] >= tot[i] - 1e-09 for i in range(len(tot) - 1)),
         ' -> '.join('%.4f' % v for v in tot))

    worst_fall, worst_where = 0.0, None
    for s in SUMS[1:]:
        for t in TERMS:
            f = -deltas['%.2f' % s][t]
            if f > worst_fall:
                worst_fall, worst_where = f, (s, t)
    gate('B NO TERM FALLS by more than the registered %.1f' % FALL_SLACK,
         worst_fall <= FALL_SLACK,
         'worst fall %.4f%s' % (worst_fall, (' in %s at Sigma=%.2f' % (worst_where[1], worst_where[0]))
                                if worst_where else ' (nothing falls anywhere)'))

    share = {}
    for s in SUMS[1:]:
        d = deltas['%.2f' % s]
        if abs(d['total']) > 1e-09:
            share['%.2f' % s] = {t: d[t] / d['total'] for t in TERMS}
    gate('C the CMB term carries > 50 per cent of the rise at every nonzero sum',
         all(v['chi2_cmb'] > 0.50 for v in share.values()),
         '; '.join('S=%s cmb %.1f%%' % (k, 100 * v['chi2_cmb']) for k, v in sorted(share.items())))
    gate('D the tau term carries < 5 per cent of the rise at every nonzero sum',
         all(abs(v['chi2_tau']) < 0.05 for v in share.values()),
         '; '.join('S=%s tau %+.2f%%' % (k, 100 * v['chi2_tau']) for k, v in sorted(share.items())))
    gate('registered band on Dtotal(0.06): between 0.5 and 6',
         0.5 <= deltas['0.06']['total'] <= 6.0, '%.4f' % deltas['0.06']['total'])

    # -- refusing controls --------------------------------------------------------------------
    #: !! THE CONTROL AS FIRST REGISTERED WAS WRONG ABOUT ITS OWN SCOPE, AND THE RUN CAUGHT IT.
    #:   Ruling (1) says three DEGENERATE species. At Sigma = 0 there are no massive species to
    #:   make degenerate: CAMB builds 0 massive / 0 eigenstates / 3.0440 massless, and it does so
    #:   IDENTICALLY under `neutrino_hierarchy='normal'` and without it (omnuh2 = 0 both ways,
    #:   measured). So the ruling binds at every NONZERO sum, and the zero rung is convention-free
    #:   -- which is exactly why the zero anchor survived the (24) defect and why the two sides can
    #:   share it. Asserting 3/1/0 "at every sum" would have failed on a build that is not in
    #:   dispute. The scope is narrowed and the zero rung gets its own, stronger assertion.
    nz = [k for k in rows if float(k) > 0]
    gate('(1) at every NONZERO sum: three massive species in ONE degenerate eigenstate, none '
         'massless', all(rows[k]['num_nu_massive'] == 3 and rows[k]['nu_mass_eigenstates'] == 1
                         and rows[k]['num_nu_massless'] == 0.0 for k in nz),
         '; '.join('S=%s %d/%d/%.1f' % (k, rows[k]['num_nu_massive'],
                                        rows[k]['nu_mass_eigenstates'],
                                        rows[k]['num_nu_massless']) for k in sorted(nz)))
    z0 = rows['0.00']
    gate('(1) at Sigma = 0 the build is CONVENTION-FREE: no massive species exists to be made '
         'degenerate, so the ruling does not bind and the zero anchor is shared',
         z0['num_nu_massive'] == 0 and z0['omnuh2'] == 0.0 and abs(z0['num_nu_massless'] - 3.044) < 1e-03,
         'massive %d, eigenstates %d, massless %.4f, omnuh2 %.1e'
         % (z0['num_nu_massive'], z0['nu_mass_eigenstates'], z0['num_nu_massless'], z0['omnuh2']))

    #: !! WHAT THIS CONTROL TESTS, SAID EXACTLY. The registration words it "total omega_m held
    #:   as Sigma moves", and read loosely that would claim omega_m is CONSTANT across the four
    #:   sums. It is not, and it cannot be: Omega_m and H0 are free and re-profiled at every sum,
    #:   so omega_m = Omega_m h^2 moves with them. What is held -- and what the formula in the
    #:   registration actually states -- is the IDENTITY: the neutrino density is taken out of the
    #:   CDM component so the three pieces always sum to this row's own total. That is a check on
    #:   the convention being implemented, not on omega_m being pinned. The drift across sums is
    #:   REPORTED beside it rather than left to look like a violation.
    wm = max(abs(rows[k]['omch2'] + rows[k]['ombh2'] + rows[k]['omnuh2'] - rows[k]['om_m_total'])
             for k in rows)
    oms = [rows['%.2f' % s]['om_m_total'] for s in SUMS]
    gate('(2) the omega_m-preserving CONVENTION is implemented: w_c + w_b + w_nu equals this '
         'row\'s own w_m to < 1e-12 at every sum (NOT a claim that w_m is constant -- Omega_m and '
         'H0 are free, so it drifts, and the drift is reported)', wm < 1e-12,
         'worst identity residual %.3e; w_m itself runs %.6f -> %.6f across the four sums, a '
         'drift of %+.2e' % (wm, oms[0], oms[-1], oms[-1] - oms[0]))
    st = max(abs(sum(rows[k][t] for t in TERMS) - rows[k]['total']) for k in rows)
    gate('(6) the four terms SUM to the total at every sum, to < 1e-6', st < 1e-06,
         'worst %.3e' % st)

    #: a control STRONGER than the one registered, and it costs one solve: scoring the banked
    #: point itself must reproduce r7903's banked record, not merely come near it. If this is
    #: bit-exact then my masked scorer IS that record's object and a mask number compared across
    #: the two is comparing like with like.
    bt, bd = R.score555(0.0, banked['H0'], banked['Om'], banked['ombh2'], banked['ns'],
                        banked['tau'])
    gate('(7+) scoring r7903\'s OWN banked point reproduces its record BIT-FOR-BIT -- registered '
         'as "within the step the grid allows", measured far tighter',
         abs(bd['chi2_cmb'] - banked['chi2_cmb']) < 1e-09 and abs(bt - banked['total']) < 1e-09,
         'Dcmb %+.3e  Dtotal %+.3e  DA %+.3e'
         % (bd['chi2_cmb'] - banked['chi2_cmb'], bt - banked['total'],
            bd['amplitude'] - banked['amplitude']))
    gate('(7) the Sigma = 0 RE-PROFILE cannot be worse than the banked minimum it starts from',
         rows['0.00']['total'] <= banked['total'] + 1e-06,
         'mine %.6f vs banked %.6f, D %+.6f'
         % (rows['0.00']['total'], banked['total'], rows['0.00']['total'] - banked['total']))
    gate('each sum keeps the instrument\'s 555 bins at 185 per block',
         all(rows[k]['nb'] == 555 and rows[k]['per_block'] in ({'0': 185, '1': 185, '2': 185},
                                                               {0: 185, 1: 185, 2: 185})
             for k in rows), 'nb %s' % sorted(set(rows[k]['nb'] for k in rows)))

    with io.open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps({'rows': rows, 'deltas': deltas, 'share': share,
                             'banked_zero_total': float(banked['total']),
                             'worst_fall': float(worst_fall),
                             'checks_ran': len(RAN), 'failed': FAILS}, indent=1, sort_keys=True))
    print('\n  %d checks, %d failed -> %s' % (len(RAN), len(FAILS), OUT))
    return 1 if FAILS else 0


def main():
    print(__doc__)
    print('=' * 100)
    banked = json.load(io.open(BANKED555, encoding='utf-8'))
    gate('the Sigma = 0 start is the 555 likelihood\'s own banked minimum, read from r7903\'s '
         'record rather than typed',
         abs(banked['total'] - 563.641676) < 5e-04 and banked['dof_cmb'] == 555,
         'banked total %.6f on %d bins' % (banked['total'], banked['dof_cmb']))
    start = (banked['H0'], banked['Om'], banked['ombh2'], banked['ns'], banked['tau'])
    if '--checks-only' in sys.argv:
        rows = json.load(io.open(OUT, encoding='utf-8'))['rows']
        print('  --checks-only: re-running the gates on the BANKED rows %s, no re-profiling'
              % sorted(rows))
    else:
        rows = run_profiles(start)
    return run_checks(rows, banked)


if __name__ == '__main__':
    sys.exit(main())
