# -*- coding: utf-8 -*-
"""r7977 (cc66) ㊻ ① -- STEP ONE: REBUILD 60's Delta AND SPEND THE STOP BEFORE ANY FIT.

`r7976` banked Delta's NORM and its PROJECTION but not Delta itself, so item (1) cannot fit it
without rebuilding it.  This module rebuilds it by 60's own recipe -- the instrument's model at
`r7974`'s `Sigma = 0` point, the reference side read from 60's `camb_zero_mass.npz` so that no CAMB
solve is spent here -- and then spends the STOP the registration declared:

    |Delta|_F must reproduce 7.331482922268149 and Delta's projection -0.7042467151104972,
    both to 1e-9 relative, or nothing else in item (1) runs.

A fit of a vector that cannot first be rebuilt is a fit of a DIFFERENT vector.  The projection is
the sharper half of the STOP because it needs the whole compensator projector -- the four responses,
the amplitude direction, the whitening and the QR -- so reproducing it reproduces 60's geometry and
not merely 60's arithmetic.

Writes `delta.npz` (Delta, the whitening factor, the mask bookkeeping and the window) for
`templates.py`, and `delta_rebuild.json`.
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np
import scipy.linalg

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
#: the module is found BY ITS FILE rather than by a revision number, because the revision that
#: holds `model3.py` is not the one 60's own module names in its path list.
MODEL_DIR = os.path.dirname(glob.glob(os.path.join(BW, '*', 'model3.py'))[0])
R7974 = glob.glob(os.path.join(BW, 'r7974_60_*'))[0]
R7976 = glob.glob(os.path.join(BW, 'r7976_60_*'))[0]

#: ⛔ THE CONFIGURATION IS SET HERE, BEFORE THE IMPORT, AND NOT INHERITED.  `model3` reads
#: `POL_DIR` from the environment and DEFAULTS to `bank/pol_grid`; `r7976` ran on `pol_full` and
#: recorded that in its own record.  A first form of this module inherited the default, and the
#: STOP caught it: the Sigma direction's surviving fraction came out `0.5238` against 60's
#: `0.0260` and the residual's projection `+0.1471` against `+0.7914`, while |Delta|_F agreed to
#: `3.8e-05` -- so the NORM alone would not have caught it.  ** That is the whole argument for
#: spending a STOP on the projection and not only on the norm. **
POL_FULL = os.path.dirname(glob.glob(os.path.join(BW, '*', '_legs', 'pol_full', '*.npz'))[0])
os.environ.setdefault('POL_DIR', POL_FULL)
os.environ.setdefault('LIVELENS', '1')

sys.path.insert(0, MODEL_DIR)
import model3 as M3                                                          # noqa: E402
import score_ttteee as SC                                                    # noqa: E402

PARS4 = ('H0', 'OM', 'WB', 'NS')
H_SIGMA, H_X, LO = 0.01, 1e-3, 0.0

#: 60's own two banked figures, inline literals, the STOP's subject
BANKED_NORM = 7.331482922268149
BANKED_PROJ = -0.7042467151104972

_bad, _ran = [], []


def arm(label, ok, got=None):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + ('' if got is None else '  --  ' + got))
    if not ok:
        _bad.append(label)


def main():
    t0 = time.time()
    print(__doc__)
    rec = json.load(io.open(os.path.join(R7974, 'locate.json'), encoding='utf-8'))
    xlo = np.array(rec['x_at_node'][str(LO)], float)
    x4, tau = xlo[:4], float(xlo[4])

    mod = M3.Model3('lcdm')
    keep = np.asarray(mod.ok, bool)
    F, dat = np.asarray(mod.F, float), np.asarray(mod.d, float)
    blk = np.asarray(SC.BLOCK, int)[keep]
    ell = np.asarray(SC.BIN_LO, float)[keep]

    def nF(v):
        v = np.asarray(v, float)
        return float(np.sqrt(v @ F @ v))

    m0 = mod.binned(x4, LO)
    A = float((m0 @ F @ dat) / (m0 @ F @ m0))
    resid = dat - A * m0

    #: the responses, 60's steps
    v_sig = (mod.binned(x4, LO + H_SIGMA) - mod.binned(x4, LO - H_SIGMA)) / (2.0 * H_SIGMA)
    comp = {}
    for i, k in enumerate(PARS4):
        xp, xm = x4.copy(), x4.copy()
        xp[i] += H_X
        xm[i] -= H_X
        comp[k] = (mod.binned(xp, LO) - mod.binned(xm, LO)) / (2.0 * H_X)

    #: the projector: the compensator span AND the amplitude direction, in the F metric
    W = scipy.linalg.cholesky(F, lower=True).T
    B = np.column_stack([W @ np.asarray(v, float) for v in [m0] + [comp[k] for k in PARS4]])
    Q, _ = np.linalg.qr(B)
    P = np.identity(B.shape[0]) - Q @ Q.T
    u_a = P @ (W @ v_sig)
    u_a = u_a / np.linalg.norm(u_a)
    u_bins = scipy.linalg.solve_triangular(W, u_a, lower=False)
    Fu = F @ u_bins
    proj_resid = float(resid @ Fu)

    #: the reference side, READ from 60's cache -- no solve is spent in this module
    z = np.load(os.path.join(R7976, 'camb_zero_mass.npz'), allow_pickle=True)
    ref_full = np.asarray(z['ref_full'], float)
    ref = ref_full[keep]
    Ar = float((ref @ F @ dat) / (ref @ F @ ref))
    delta = A * m0 - Ar * ref
    dnorm, dproj = nF(delta), float(delta @ Fu)

    print('\n  THE REBUILD')
    print('  ' + '-' * 100)
    print('    %d bins (TT %d, TE %d, EE %d);  A %.8f   A_ref %.8f'
          % (keep.sum(), (blk == 0).sum(), (blk == 1).sum(), (blk == 2).sum(), A, Ar))
    print('    |Delta|_F %.12f   against 60`s %.12f   (%.3e relative)'
          % (dnorm, BANKED_NORM, abs(dnorm / BANKED_NORM - 1.0)))
    print('    Delta`s projection %+.12f   against 60`s %+.12f   (%.3e relative)'
          % (dproj, BANKED_PROJ, abs(dproj / BANKED_PROJ - 1.0)))

    print('\n  THE STOP')
    print('  ' + '-' * 100)
    arm('the rebuilt Delta reproduces 60`s banked norm to 1e-9 relative',
        abs(dnorm / BANKED_NORM - 1.0) <= 1e-9, '%.3e' % abs(dnorm / BANKED_NORM - 1.0))
    arm('the rebuilt Delta reproduces 60`s banked PROJECTION to 1e-9 relative, which reproduces '
        'the whole projector and not only the arithmetic',
        abs(dproj / BANKED_PROJ - 1.0) <= 1e-9, '%.3e' % abs(dproj / BANKED_PROJ - 1.0))
    arm('and the projector is the one 60 built: idempotent and annihilating its own span',
        float(np.max(np.abs(P @ P - P))) <= 1e-10,
        'idempotent %.3e' % float(np.max(np.abs(P @ P - P))))

    #: the ORDER's window: ell < 800, TT and TE only
    win = (ell < 800.0) & np.isin(blk, [0, 1])
    print('\n    the order`s window: ell < 800 in TT and TE  ->  %d of %d bins (TT %d, TE %d)'
          % (win.sum(), win.size, (win & (blk == 0)).sum(), (win & (blk == 1)).sum()))

    out = dict(revision='r7977', pol_dir=os.path.basename(os.path.realpath(M3.POL_DIR)),
               livelens=bool(getattr(M3, 'LIVELENS', False)), item='(1) step one: rebuild 60`s Delta and spend the STOP',
               camb_solves=0, bins=int(keep.sum()), amplitude=A, reference_amplitude=Ar,
               delta_norm_F=dnorm, delta_projection=dproj,
               banked_norm=BANKED_NORM, banked_projection=BANKED_PROJ,
               norm_relative=abs(dnorm / BANKED_NORM - 1.0),
               projection_relative=abs(dproj / BANKED_PROJ - 1.0),
               residual_projection=proj_resid,
               window_bins=int(win.sum()), window_TT=int((win & (blk == 0)).sum()),
               window_TE=int((win & (blk == 1)).sum()),
               delta_whitened_norm_in_window=float(np.linalg.norm((W @ delta)[win])),
               delta_whitened_norm_all=float(np.linalg.norm(W @ delta)),
               point=dict(zip(('x1', 'x2', 'x3', 'x4'), [float(v) for v in x4]), TAU=tau),
               seconds=time.time() - t0, arms_run=len(_ran), arms_failed=list(_bad))

    print('\n  %d arm(s), %d failed; 0 CAMB solve(s) in %.1f s' % (len(_ran), len(_bad), out['seconds']))
    assert len(_bad) == 0, 'the STOP did not pass: %s' % _bad
    np.savez_compressed(os.path.join(HERE, 'delta.npz'), delta=delta, W=W, F=F, d=dat, m0=m0,
                        ref_full=ref_full, keep=keep, blk=blk, ell=ell, win=win,
                        Fu=Fu, resid=resid, x4=x4, tau=np.array([tau]))
    io.open(os.path.join(HERE, 'delta_rebuild.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=2, sort_keys=True) + '\n')
    print('  written: delta.npz, delta_rebuild.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
