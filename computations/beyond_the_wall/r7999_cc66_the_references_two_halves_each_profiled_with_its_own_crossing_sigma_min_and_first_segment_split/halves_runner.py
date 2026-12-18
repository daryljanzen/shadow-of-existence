#!/usr/bin/env python3
"""r7999 (cc66) item (57) ① -- THE RUNNER: the reference's two halves, profiled node by node.

Order `r7999` (69) item (57) ①.  CAMB's Sigma profile with the CMB half only (temperature and
polarisation, the lensing bandpowers switched off in the likelihood) and with the lensing half only,
on the same data and the same priors as the `33.980256` meV crossing.

** THE MACHINERY IS `r7939`'s OWN, COPIED AND NOT RE-TUNED: ** `profile_likeforlike.score` at
`mode='rd_camb'`, Nelder-Mead over the five free parameters with `xatol=1e-3`, `fatol=5e-3`,
`maxfev=500`, warm-started from the banked `Sigma = 0` node.  A different minimiser or tolerance
would not be a half of the same profile, and the comparison with `33.98` is the whole point.

⛭ **WHAT A HALF IS, AS REGISTERED:** `score` returns `chi2_cmb + chi2_lens + chi2_tau + chi2_bao`.
The CMB half drops `chi2_lens`; the lensing half drops `chi2_cmb`.  **The tau prior and BAO stay in
BOTH** -- they are the reference's priors and data, not a half -- so the two halves DOUBLE-COUNT
them and their `d chi2` do NOT add to the full profile's.  That is registered, not discovered here.

⛭ IDEMPOTENT BY DESIGN, because this container restarts unpredictably: one JSON per (half, node)
under `halves/`, and a node whose file exists is SKIPPED.  Re-run until the expected count exists.

⛔ A NODE THAT EXITS ON `maxfev` IS NOT A NODE: `nfev` and `hit_maxfev` are recorded per node and the
reads are given on the nodes that converged.

    python3 halves_runner.py            # all missing nodes, both halves
    python3 halves_runner.py cmb        # one half only
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R53 = glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0]
sys.path.insert(0, R53)
import profile_likeforlike as PL                                             # noqa: E402

OUT = os.path.join(HERE, 'halves')
MODE = 'rd_camb'
KEYS5 = ['H0', 'Om', 'ombh2', 'ns', 'tau']
MAXFEV = 500

#: the terms each half KEEPS.  `chi2_tau` and `chi2_bao` are in both, as registered.
HALVES = {'cmb':  ('chi2_cmb', 'chi2_tau', 'chi2_bao'),
          'lens': ('chi2_lens', 'chi2_tau', 'chi2_bao')}

#: the lensing half runs wider: lensing alone is the weaker constraint on Sigma.
NODES = {'cmb':  [0.0, 0.010, 0.030, 0.050, 0.10, 0.15, 0.20],
         'lens': [0.0, 0.010, 0.030, 0.050, 0.10, 0.20, 0.30, 0.45, 0.60]}

#: the banked Sigma = 0 node of the FULL profile -- the warm start, cited and not re-measured
_B0 = json.load(io.open(os.path.join(R53, 'out5', '%s_0.000.json' % MODE), encoding='utf-8'))
SEED = [float(_B0[k]) for k in KEYS5]

_CALLS = [0]


def half_total(det, half):
    """the half's own total out of `score`'s own per-term record"""
    return float(sum(float(det[k]) for k in HALVES[half]))


def run_one(half, s, start):
    def f(x):
        if not all(lo <= v <= hi for v, (lo, hi) in zip(x, PL.BOX)):
            return 1e9
        tot, det = PL.score(s, *x, MODE)
        _CALLS[0] += 1
        if not det:                       # a CAMB failure, as `score` reports it
            return 1e9
        return half_total(det, half)

    r = minimize(f, np.array(start, float), method='Nelder-Mead',
                 options=dict(xatol=1e-3, fatol=5e-3, maxfev=MAXFEV))
    tot_full, det = PL.score(s, *r.x, MODE)
    _CALLS[0] += 1
    if not det:
        raise RuntimeError('the minimiser landed on a point CAMB will not solve: %s %.3f' % (half, s))
    det.update(sum=float(s), half=half, kept=list(HALVES[half]),
               half_total=half_total(det, half), total_full=float(tot_full),
               nfev=int(r.nfev), hit_maxfev=bool(r.nfev >= MAXFEV),
               start=[float(v) for v in start], free=KEYS5, mode=MODE,
               fun_reported=float(r.fun))
    return det


def main():
    os.makedirs(OUT, exist_ok=True)
    want = [h for h in sys.argv[1:] if h in HALVES] or sorted(HALVES)
    t0, done, skipped = time.time(), 0, 0
    for half in want:
        warm = list(SEED)
        for s in NODES[half]:
            path = os.path.join(OUT, '%s_%.3f.json' % (half, s))
            if os.path.exists(path):
                d = json.load(io.open(path, encoding='utf-8'))
                warm = [float(d[k]) for k in KEYS5]
                skipped += 1
                print('  skip (already done): %s' % os.path.basename(path), flush=True)
                continue
            det = run_one(half, s, warm)
            json.dump(det, io.open(path, 'w', encoding='utf-8'), indent=1, sort_keys=True)
            warm = [float(det[k]) for k in KEYS5]
            done += 1
            print('  %-5s Sigma=%.3f  half %12.6f  full %12.6f  cmb %11.4f  lens %8.4f  '
                  'bao %8.4f  tau %7.4f  nfev %d%s  [%.0f s]'
                  % (half, s, det['half_total'], det['total_full'], det['chi2_cmb'],
                     det['chi2_lens'], det['chi2_bao'], det['chi2_tau'], det['nfev'],
                     ' MAXFEV' if det['hit_maxfev'] else '', time.time() - t0), flush=True)
    expect = sum(len(NODES[h]) for h in want)
    have = len([p for h in want for p in glob.glob(os.path.join(OUT, '%s_*.json' % h))])
    print('\n  wrote %d, skipped %d, have %d of %d expected, %d CAMB call(s), %.0f s'
          % (done, skipped, have, expect, _CALLS[0], time.time() - t0), flush=True)
    return 0 if have == expect else 1


if __name__ == '__main__':
    sys.exit(main())
