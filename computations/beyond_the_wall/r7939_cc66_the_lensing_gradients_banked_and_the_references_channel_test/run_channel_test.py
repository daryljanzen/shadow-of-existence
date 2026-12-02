# -*- coding: utf-8 -*-
"""r7939+cc66 — ㉛②'s RUNNER: the reference's channel test, idempotent.

Order `r7939` item ㉛②.  My calibrated crossing (`30.56` meV) re-profiled with `n_s` held at my
fixed point, with `omega_b` held, and with both held -- mirroring 60's `r7940` ②.

⛭ **THE MACHINERY IS `profile_likeforlike`, WHICH IS WHAT PRODUCED THE 30.56.**  That profile
carries `dof_cmb = 613`; the 555-bin `ref555_deg` is a DIFFERENT object and would have answered a
different question with a plausible-looking number.

⛭ **IDEMPOTENT BY DESIGN:** one file per (configuration, sum), finished files skipped, so a
container restart resumes instead of starting over.  Re-run until the expected count exists.

    NODE=cc66 python3 run_channel_test.py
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
R7853 = glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0]
R7927 = glob.glob(os.path.join(BW, 'r7927_cc66_*'))[0]
sys.path.insert(0, R7853)

import profile_likeforlike as PL                                             # noqa: E402

OUT = os.path.join(HERE, 'channel_out')
MODE = 'rd_camb'                     #: the CALIBRATED ruler -- the one 30.56 is read on
SUMS = [0.0, 0.03, 0.05, 0.10]       #: a node AT the crossing, not an interpolation across 0.05
KEYS5 = ['H0', 'Om', 'ombh2', 'ns', 'tau']

#: the held values are MY FIXED POINT's, from r7927's calibrated point
_PT = json.load(io.open(os.path.join(R7927, 'response7.json'),
                        encoding='utf-8'))['point_physical']
NS_HELD = float(_PT['ns'])
WB_HELD = float(_PT['ombh2'])

CONFIGS = {'free':      {},
           'ns_held':   {'ns': NS_HELD},
           'wb_held':   {'ombh2': WB_HELD},
           'both_held': {'ns': NS_HELD, 'ombh2': WB_HELD}}

#: the banked Sigma = 0 calibrated point, used as the first warm start
_B0 = json.load(io.open(os.path.join(R7853, 'out5', '%s_0.000.json' % MODE), encoding='utf-8'))
SEED = [float(_B0[k]) for k in KEYS5]


def run_one(cfg, held, s, start):
    free = [k for k in KEYS5 if k not in held]

    def f(x):
        p = dict(held)
        p.update(dict(zip(free, x)))
        v = [p[k] for k in KEYS5]
        if not all(lo <= a <= hi for a, (lo, hi) in zip(v, PL.BOX)):
            return 1e9
        return PL.score(s, *v, MODE)[0]

    x0 = np.array([start[KEYS5.index(k)] for k in free], float)
    r = minimize(f, x0, method='Nelder-Mead',
                 options=dict(xatol=1e-3, fatol=5e-3, maxfev=500))
    p = dict(held)
    p.update(dict(zip(free, r.x)))
    vals = [p[k] for k in KEYS5]
    tot, det = PL.score(s, *vals, MODE)
    det.update(sum=float(s), total=float(tot), nfev=int(r.nfev), mode=MODE, config=cfg,
               free=free, held={k: float(v) for k, v in held.items()},
               start=[float(v) for v in start])
    return det, vals


def main():
    os.makedirs(OUT, exist_ok=True)
    expected = len(CONFIGS) * len(SUMS)
    done = len(glob.glob(os.path.join(OUT, '*.json')))
    print('  r7939+cc66 ㉛② runner — %d of %d already done' % (done, expected), flush=True)
    print('  held: ns %.9f   ombh2 %.9f   (my fixed point)' % (NS_HELD, WB_HELD), flush=True)
    for cfg, held in CONFIGS.items():
        start = list(SEED)
        for s in SUMS:
            path = os.path.join(OUT, '%s_%.3f.json' % (cfg, s))
            if os.path.exists(path):
                start = [float(json.load(io.open(path, encoding='utf-8'))[k]) for k in KEYS5]
                print('  skip %-10s Sigma=%.3f (done)' % (cfg, s), flush=True)
                continue
            t0 = time.time()
            det, vals = run_one(cfg, held, s, start)
            json.dump(det, io.open(path, 'w', encoding='utf-8'), indent=1, sort_keys=True)
            start = vals
            print('  %-10s Sigma=%.3f  total %11.4f  nfev %3d  %5.1f min'
                  % (cfg, s, det['total'], det['nfev'], (time.time() - t0) / 60.0), flush=True)
    done = len(glob.glob(os.path.join(OUT, '*.json')))
    print('  DONE %d of %d' % (done, expected), flush=True)
    return 0 if done == expected else 1


if __name__ == '__main__':
    sys.exit(main())
