"""r7994 (60) Ⓐ — THE FULL-PRECISION IDENTITY PANEL, ONE ARM PER RUN.

Prints one `@@`-prefixed JSON line carrying every background and ruler figure this line reads off
the two-arm module, at FULL precision (`repr`, not a format), plus sums of squares over the four
grids the module builds.  The panel is what Ⓐ① and Ⓐ② compare across the default flip: a figure
that moves by one bit moves its `repr`.

⌗ *Run as `ARM=<arm> ORPHYS=<setting> python3 _panel.py` from the revision's own directory.  The
  setting is passed through the environment and NOT typed into the module, so the same file reads
  the instrument before and after the flip.*
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
#: ⛭ `BTWDIR` names the directory the module is imported FROM, so the same file can read the
#:   PRE-FLIP instrument out of a detached worktree at `origin/main` without a copy of it being
#:   made anywhere.  Unset, it is this revision's own parent and the live tree is read.
BTW = os.environ.get('BTWDIR') or os.path.dirname(HERE)
sys.path.insert(0, BTW)

import ACOUSTIC_two_arm as A                                      # noqa: E402

h = float(A.H0) / 100.0


def _sq(name):
    """sum of squares over a module grid, at full precision, or None when the grid is absent"""
    g = getattr(A, name, None)
    if g is None:
        return None
    a = np.asarray(g, float)
    return repr(float(np.dot(a.ravel(), a.ravel())))


def _r(name):
    v = getattr(A, name, None)
    return None if v is None else repr(float(v))


out = {
    'arm': A.ARM,
    'orphys_env': os.environ.get('ORPHYS', '<unset>'),
    'orphys_in_module': bool(getattr(A, 'ORPHYS', False)),
    'orphys_ratio': _r('ORPHYS_RATIO'),
    'omega_gamma_phys': _r('OG_H2_PHYS'),
    'background': {k: _r(k) for k in (
        'H0', 'OM', 'OL', 'OR', 'FNU', 'N_EFF', 'OMBH2', 'ONU', 'MNU', 'RB_REC', '_YP', '_nH0')},
    'derived': {'omega_r': repr(float(A.OR) * h ** 2),
                'omega_gamma': repr((1.0 - float(A.FNU)) * float(A.OR) * h ** 2),
                'omega_nu': repr(float(A.FNU) * float(A.OR) * h ** 2)},
    'rulers': {k: _r(k) for k in ('R_S', 'L_A', 'D_M', 'eta_rec', 'eta_0', 'ETA_LS')},
    'grids': {k: _sq(k) for k in ('ag', 'eg', '_xeg', '_kD2inv')},
}
print('@@' + json.dumps(out, sort_keys=True))
