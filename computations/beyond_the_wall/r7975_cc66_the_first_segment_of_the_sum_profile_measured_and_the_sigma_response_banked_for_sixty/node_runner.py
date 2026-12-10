#!/usr/bin/env python3
"""r7975 (cc66) item 1 -- TWO NEW FREE NODES ON THE SUM PROFILE, AT 0.010 AND 0.015 eV.

Order `r7975` ㊺ ①, which is `60`'s request: *a free node at 0.010 eV (and 0.015 if the cost allows)
on your profile.  It turns the gradient that holds your minimum at zero from a 0.03-wide average into
a measurement, per term, and says whether your `d chi2` leaves zero linearly or with curvature.*

** THE MACHINERY IS `r7939`'s OWN, COPIED AND NOT RE-TUNED: ** `profile_likeforlike.score` at
`mode='rd_camb'`, Nelder-Mead over the five parameters with `xatol=1e-3`, `fatol=5e-3`,
`maxfev=500`, the FREE configuration (nothing held), warm-started from the banked `Sigma = 0` node.
A different minimiser or tolerance would not be a node on the same profile, and the whole point of
the request is that these nodes join the four that are already there.

⛭ IDEMPOTENT BY DESIGN, because this container restarts unpredictably: one JSON per node under
`nodes/`, and a node whose file exists is SKIPPED rather than recomputed.  Re-running the script
after a restart finishes whatever is missing.

⛔ AND A NODE THAT EXITS ON `maxfev` IS NOT A NODE: the record carries `nfev` and `hit_maxfev` for
each, and the reading in the receipt is given on the nodes that converged on their tolerances.

    python3 node_runner.py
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
OUT = os.path.join(HERE, 'nodes')
R39 = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
R53 = glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0]

sys.path.insert(0, R53)
import profile_likeforlike as PL                                               # noqa: E402

MODE = 'rd_camb'
KEYS5 = ['H0', 'Om', 'ombh2', 'ns', 'tau']
SUMS_NEW = [0.010, 0.015]
MAXFEV = 500


def main():
    os.makedirs(OUT, exist_ok=True)
    print(__doc__)
    print('=' * 104, flush=True)
    seed_pt = json.load(io.open(os.path.join(R39, 'channel_test.json'),
                                encoding='utf-8'))['rows']['free']['points']['0.000']
    seed = [float(seed_pt[k]) for k in KEYS5]
    print('  warm start, the banked Sigma = 0 free node: %s'
          % ', '.join('%s %.9f' % (k, v) for k, v in zip(KEYS5, seed)), flush=True)

    start = list(seed)
    for s in SUMS_NEW:
        path = os.path.join(OUT, 'free_%.3f.json' % s)
        if os.path.exists(path):
            d = json.load(io.open(path, encoding='utf-8'))
            start = [float(d[k]) for k in KEYS5]
            print('  Sigma %.3f already done (total %.6f, nfev %d) -- skipped'
                  % (s, d['total'], d['nfev']), flush=True)
            continue
        t0 = time.time()

        def f(x):
            if not all(lo <= a <= hi for a, (lo, hi) in zip(x, PL.BOX)):
                return 1e9
            return PL.score(s, *x, MODE)[0]

        r = minimize(f, np.array(start, float), method='Nelder-Mead',
                     options=dict(xatol=1e-3, fatol=5e-3, maxfev=MAXFEV))
        tot, det = PL.score(s, *r.x, MODE)
        det.update(sum=float(s), total=float(tot), nfev=int(r.nfev), mode=MODE, config='free',
                   free=list(KEYS5), held={}, start=[float(v) for v in start],
                   hit_maxfev=bool(r.nfev >= MAXFEV), maxfev=MAXFEV,
                   converged=bool(r.success and r.nfev < MAXFEV),
                   seconds=round(time.time() - t0, 1), scipy_message=str(r.message))
        with open(path, 'w') as fh:
            json.dump(det, fh, indent=1, sort_keys=True)
        start = [float(det[k]) for k in KEYS5]
        print('  Sigma %.3f: total %.6f  cmb %.6f  lens %.6f  bao %.6f  tau %.6f  nfev %d  %s  '
              '%.1f s' % (s, tot, det['chi2_cmb'], det['chi2_lens'], det['chi2_bao'],
                          det['chi2_tau'], det['nfev'],
                          'CONVERGED' if det['converged'] else 'HIT MAXFEV', det['seconds']),
              flush=True)
    print('\n  nodes present: %s' % sorted(os.path.basename(p) for p in
                                           glob.glob(os.path.join(OUT, '*.json'))), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
