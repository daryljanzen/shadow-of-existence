# -*- coding: utf-8 -*-
"""r7984+60 — the worker for item ②: the helium fraction the instrument uses, and what it costs.

Reports the instrument's `_YP`, its `N_eff`, the BBN relation's own value at this point, and the
quantities ② asks about: `k_D`, and the four the epoch literal fixes (`r_s`, `z_*`, `eta_LS`,
`eta_rec`), which `Ⓨ⓹` says cannot move.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.getcwd())
import ACOUSTIC_two_arm as A                                               # noqa: E402

eg, ag = np.asarray(A.eg, float), np.asarray(A.ag, float)
out = {
    'asked_YHE': os.environ.get('YHE'),
    'YP_used': float(A._YP),
    'N_EFF': float(A.N_EFF),
    'NEFF_DEFAULT': float(A.NEFF_DEFAULT),
    'OMBH2': float(A.OMBH2),
    'bbn_here': float(A.Y_He_bbn(float(A.OMBH2), float(A.N_EFF) - float(A.NEFF_DEFAULT))),
    'R_S': float(A.R_S),
    'D_M': float(A.D_M),
    'L_A': float(A.L_A),
    'Z_REC': float(A.Z_REC),
    'eta_rec': float(A.eta_rec),
    'eta_0': float(A.eta_0),
    'ETA_LS': float(A.ETA_LS),
    'ETA_LS_W': float(A.ETA_LS_W),
    'z_computed': float(1.0 / float(np.interp(A.ETA_LS, eg, ag)) - 1.0),
    'rD': float(A._rD),
    'kD': 1.0 / float(A._rD),
    'vis_norm': float(np.max(np.asarray(A.vis_of(np.asarray(A._egrid, float)), float))),
}
print('@@' + json.dumps(out))
