# -*- coding: utf-8 -*-
"""r7918+60 — the OLD bank's two unlensed right-derivative informations, printed as JSON.

⛭ A SEPARATE PROCESS BY NECESSITY, NOT BY CHOICE: `model3` resolves its bank at IMPORT time, so one
process cannot hold both banks.  `on_the_limits_bank.py` runs this and reads its JSON, which is why
the comparison it reports is between two banks measured by ONE code path rather than two.
"""
import glob
import json
import os
import sys

import numpy as np
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
os.environ['POL_DIR'] = os.path.join(BW, 'bank', 'pol_grid')
sys.path.insert(0, os.path.join(BW, 'r7842_60_polarisation_added_to_the_score_and_the_two_data_the'
                                    '_harness_does_not_have'))
import model3 as M3                                                         # noqa: E402

mod = M3.Model3('lcdm')
L = json.load(open(glob.glob(os.path.join(BW, 'r7888_60_*'))[0] + '/limit_on_runner_grid.json'))
N = L['calibrated']['x_at_node']
x4 = [float(v) for v in N[[k for k in N if float(k) == 0.0][0]]][:4]
ok = mod.ok
m = mod.binned(x4, 0.0)
F, d = mod.F, mod.d
Fm = F @ m
mFm = float(m @ Fm)
A = float((m @ F @ d) / mFm)


def P_of(v):
    Fv = F @ v
    return (A * A) * (float(v @ Fv) - float(v @ Fm) ** 2 / mFm)


OPS0 = M3.operators_at(0.0)
S = M3.available_sums()
rows = {s: np.asarray(M3._bin_through(OPS0, *M3._load('lcdm', M3._SUM_TAGS[float(s)])),
                      float)[ok] for s in S}
pos = [s for s in S if s >= 0.0]
I_both = P_of(np.asarray(CubicSpline(np.asarray(S, float),
                                     np.asarray([rows[s] for s in S]), axis=0)
                         .derivative()(0.0), float))
I_pos = P_of(np.asarray(CubicSpline(np.asarray(pos, float),
                                    np.asarray([rows[s] for s in pos]), axis=0)
                        .derivative()(0.0), float))
print(json.dumps(dict(bank='bank/pol_grid', nbins=int(mod.nb),
                      sums=[float(s) for s in S], positive_sums=[float(s) for s in pos],
                      I_two_sided=float(I_both), I_positive_nodes=float(I_pos),
                      amplitude=A)))
