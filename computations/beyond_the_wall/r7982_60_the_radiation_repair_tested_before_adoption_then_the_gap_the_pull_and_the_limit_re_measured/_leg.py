#!/usr/bin/env python3
"""r7982 (60) — ONE LEG of item ②: the instrument read on ONE polarisation bank.

Run by `carried.py`, twice, with `POL_DIR`/`PPGRID` pointing at a PURE bank each time, so that the
only difference between the two legs is the neutrino number the bank was solved at.  Everything this
dumps is read by the driver; nothing is concluded here.

    POL_DIR=... PPGRID=... LEG=<name> OUT=<npz> python3 _leg.py
"""
import glob
import io
import json
import os
import sys

import numpy as np
import scipy.linalg

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R7940 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7974 = glob.glob(os.path.join(BW, 'r7974_60_*'))[0]
R7976 = glob.glob(os.path.join(BW, 'r7976_60_*'))[0]
LO, H_SIGMA, H_X = 0.0, 0.06, 0.25
PARS4 = ('H0', 'OM', 'WB', 'NS')
SPECS = ((0, 'TT'), (1, 'TE'), (2, 'EE'))
RANGES = (('ell 2-30', 2.0, 30.0), ('ell 30-200', 30.0, 200.0), ('ell 200-500', 200.0, 500.0),
          ('ell 500-800', 500.0, 800.0), ('ell 800+', 800.0, 1e9))
FIT_RANGE = 'ell 500-800'

#: ⛔ `envelope_closed` SETS `POL_DIR` and `PPGRID` from `RUNG` at ITS OWN import, which is why
#: `r7976` assigns them AFTER that import and not before.  The two this leg was asked for are held
#: here and re-asserted below, and a gate in the driver checks the bank that actually got used.
_WANT_POL, _WANT_PP = os.environ['POL_DIR'], os.environ['PPGRID']
os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R7870)
sys.path.insert(0, R7940)
import envelope_closed as EC                                                   # noqa: E402,F401
os.environ['POL_DIR'], os.environ['PPGRID'] = _WANT_POL, _WANT_PP
sys.path.insert(0, R7846)
import model3 as M3                                                            # noqa: E402
import distances as DI                                                         # noqa: E402,F401
import score_ttteee as SC                                                      # noqa: E402


def whiten(F):
    return scipy.linalg.cholesky(np.asarray(F, float), lower=True).T


def main():
    rec = json.load(io.open(os.path.join(R7974, 'locate.json'), encoding='utf-8'))
    x4 = np.array(rec['x_at_node'][str(LO)], float)[:4]
    tau = float(np.array(rec['x_at_node'][str(LO)], float)[4])
    mod = M3.Model3('lcdm')
    keep = np.asarray(mod.ok, bool)
    F, dat = np.asarray(mod.F, float), np.asarray(mod.d, float)
    idx = np.flatnonzero(keep)
    blk = np.asarray(SC.BLOCK, int)[keep]
    lo = np.asarray(SC.BIN_LO, float)[keep]
    hi = np.asarray(SC.BIN_HI, float)[keep]
    mid = 0.5 * (lo + hi)

    m0 = mod.binned(x4, LO)
    A = float((m0 @ F @ dat) / (m0 @ F @ m0))
    resid = dat - A * m0
    v_sig = (mod.binned(x4, LO + H_SIGMA) - mod.binned(x4, LO - H_SIGMA)) / (2.0 * H_SIGMA)
    comps = []
    for i in range(4):
        xp, xm = x4.copy(), x4.copy()
        xp[i] += H_X
        xm[i] -= H_X
        comps.append((mod.binned(xp, LO) - mod.binned(xm, LO)) / (2.0 * H_X))
    W = whiten(F)
    B = np.column_stack([W @ np.asarray(v, float) for v in [m0] + comps])
    Q, _ = np.linalg.qr(B)
    u_w = (np.identity(B.shape[0]) - Q @ Q.T) @ (W @ v_sig)
    surviving = float(np.linalg.norm(u_w))
    u_w = u_w / surviving
    u_bins = scipy.linalg.solve_triangular(W, u_w, lower=False)
    Fu = F @ u_bins

    #: the reference at the shared point, from `r7976`'s own cache -- ZERO new CAMB solves
    phys = mod.phys(x4, LO)
    z = np.load(os.path.join(R7976, 'camb_zero_mass.npz'), allow_pickle=True)
    ref = np.asarray(z['ref_full'], float)[keep]
    cached_point = np.asarray(z['point'], float)
    Ar = float((ref @ F @ dat) / (ref @ F @ ref))
    delta = A * m0 - Ar * ref

    #: the three shapes in the range the pull peaks in, exactly as `r7978` ③ built them
    shapes = {}
    a_lo, a_hi = [(x, y) for rn, x, y in RANGES if rn == FIT_RANGE][0]
    for i, s in SPECS:
        sel = (blk == i) & (lo >= a_lo) & (lo < a_hi)
        if not sel.any():
            continue
        mask = np.zeros(len(SC.BLOCK), bool)
        mask[idx[sel]] = True
        Wb = whiten(SC.fisher_for(mask))
        C = (A * m0)[sel]
        ll = mid[sel]
        order = np.argsort(ll)
        dC = np.zeros_like(C)
        dC[order] = np.gradient(C[order], ll[order])
        cols = {k: Wb @ v for k, v in
                (('shift', dC), ('amplitude', C), ('width', C * ll ** 2))}
        y = Wb @ delta[sel]
        M = np.column_stack([cols['shift'], cols['amplitude'], cols['width']])
        coef, *_ = np.linalg.lstsq(M, y, rcond=None)
        joint = float(1.0 - np.linalg.norm(y - M @ coef) ** 2 / np.linalg.norm(y) ** 2)
        got = {}
        for nm_o, keys in (('declared', ('shift', 'amplitude', 'width')),
                           ('reversed', ('width', 'amplitude', 'shift'))):
            basis, share = [], {}
            for k in keys:
                v = cols[k].copy()
                for b2 in basis:
                    v = v - (v @ b2) * b2
                n = float(np.linalg.norm(v))
                if n <= 0:
                    share[k] = 0.0
                    continue
                b2 = v / n
                basis.append(b2)
                share[k] = float((y @ b2) ** 2 / np.linalg.norm(y) ** 2)
            got[nm_o] = share
        shapes[s] = dict(joint_explained=joint, orders=got, bins=int(sel.sum()),
                         norm=float(np.linalg.norm(y)))

    out = dict(leg=os.environ.get('LEG', '?'),
               pol_dir=os.path.basename(os.path.realpath(M3.POL_DIR)),
               pp_dir=os.path.basename(os.path.realpath(os.environ.get('PPGRID', ''))),
               livelens=bool(getattr(M3, 'LIVELENS', False)), bins=int(keep.sum()),
               asked_pol=os.path.basename(_WANT_POL), asked_pp=os.path.basename(_WANT_PP),
               amplitude=A, reference_amplitude=Ar, surviving_fraction=surviving,
               tau=tau, phys={k: float(phys[k]) for k in PARS4},
               cached_point=[float(v) for v in cached_point],
               pull=float(resid @ Fu), delta_projection=float(delta @ Fu), shapes=shapes)
    np.savez_compressed(os.environ['OUT'], keep=keep, F=F, d=dat, m0=m0, resid=resid,
                        u_bins=u_bins, Fu=Fu, delta=delta, ref=ref, v_sig=v_sig,
                        comps=np.asarray(comps), blk=blk, lo=lo, hi=hi, mid=mid, x4=x4,
                        meta=json.dumps(out, sort_keys=True))
    print('@@' + json.dumps(out, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())
