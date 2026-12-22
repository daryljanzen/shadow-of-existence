# -*- coding: utf-8 -*-
"""r8005 (cc66) item ① second part -- the REFERENCE's own live profiler, STARTED FROM THE
EMULATOR's points, so the two optimisers are compared on one likelihood.

Order `r8005` (69) item **(60)** ①, last sentence.

** THE MACHINERY IS `r7999`'s, AND THE ONLY THING CHANGED IS THE START. **  `profile_likeforlike.
score` at `mode='rd_camb'`, Nelder-Mead over the same five free parameters with the same `xatol`,
`fatol` and `maxfev`, keeping the same three terms `r7999`'s CMB half keeps.  ⛔ *A different
minimiser or tolerance would not be the same profile and the comparison would say nothing.*

⛭ ** WHAT THE COMPARISON CAN SHOW, BOTH WAYS. **  If this lands at or below `r7999`'s own
warm-started total at a node, the emulator's point is inside the reference's basin and the
optimisers agree.  If it lands ABOVE, the emulator's point is in a different basin.  If it lands
BELOW, `r7999`'s warm path was stuck at that node and the reference's own profile is the looser of
the two.  Each is a finding and each is reported as one.

Resumable: one JSON per node under `_reprofile/`, an existing file skipped.

    python3 -I _reprofile.py 0.15 0.30        selected nodes
    python3 -I _reprofile.py                  every node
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
R02 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
R99 = glob.glob(os.path.join(BW, 'r7999_cc66_*'))[0]
os.environ.setdefault('POL_DIR', os.path.join(R02, '_legs', 'repaired', 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(R02, '_legs', 'repaired', 'pp_full'))
for p in (glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0],
          glob.glob(os.path.join(BW, 'r7846_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7842_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7749_70_*'))[0]):
    sys.path.insert(0, p)
import model3 as M3                                                          # noqa: E402
import profile_likeforlike as PL                                             # noqa: E402

OUT = os.path.join(HERE, '_reprofile')
KEYS5 = ['H0', 'Om', 'ombh2', 'ns', 'tau']
KEPT = ('chi2_cmb', 'chi2_tau', 'chi2_bao')             # `r7999`'s CMB half, unchanged
MAXFEV = 500
MODE = 'rd_camb'


def half_total(det):
    return float(sum(float(det[k]) for k in KEPT))


def run_one(s, start):
    calls = [0]

    def f(x):
        if not all(lo <= v <= hi for v, (lo, hi) in zip(x, PL.BOX)):
            return 1e9
        _tot, det = PL.score(s, *x, MODE)
        calls[0] += 1
        return 1e9 if not det else half_total(det)

    r = minimize(f, np.array(start, float), method='Nelder-Mead',
                 options=dict(xatol=1e-3, fatol=5e-3, maxfev=MAXFEV))
    tot_full, det = PL.score(s, *r.x, MODE)
    if not det:
        raise RuntimeError('the minimiser landed where CAMB will not solve: %.3f' % s)
    det.update(sum=float(s), kept=list(KEPT), half_total=half_total(det),
               total_full=float(tot_full), nfev=int(r.nfev),
               hit_maxfev=bool(r.nfev >= MAXFEV), start=[float(v) for v in start],
               free=KEYS5, mode=MODE, calls=int(calls[0]), started_from='emulator x_at_node')
    return det


def main():
    os.makedirs(OUT, exist_ok=True)
    H = json.load(io.open(os.path.join(R02, 'halves.json'), encoding='utf-8'))['halves']['cmb']
    m3 = M3.Model3('lcdm')
    pick = [float(a) for a in sys.argv[1:] if a.replace('.', '', 1).isdigit()]
    t0 = time.time()
    for s in H['sums']:
        if pick and float(s) not in pick:
            continue
        path = os.path.join(OUT, '%.3f.json' % float(s))
        if os.path.exists(path):
            print('  skip (already done): %s' % os.path.basename(path), flush=True)
            continue
        x = [float(v) for v in H['x_at_node'][str(s)]]
        ph = m3.phys(x[:4], float(s))
        start = [ph['H0'], ph['OM'], ph['WB'], ph['NS'], float(x[4])]
        det = run_one(float(s), start)
        json.dump(det, io.open(path, 'w', encoding='utf-8'), indent=1, sort_keys=True)
        print('  Sigma=%-5s half %12.6f  cmb %11.4f  bao %8.4f  tau %7.4f  nfev %d%s  [%.0f s]'
              % (s, det['half_total'], det['chi2_cmb'], det['chi2_bao'], det['chi2_tau'],
                 det['nfev'], ' MAXFEV' if det['hit_maxfev'] else '', time.time() - t0), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
