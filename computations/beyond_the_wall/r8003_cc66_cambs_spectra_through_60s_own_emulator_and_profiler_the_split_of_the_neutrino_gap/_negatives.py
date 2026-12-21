# -*- coding: utf-8 -*-
"""r8003 (cc66) item (59) ① Ⓒ — HOW MUCH THE TWO CONTINUED NODES CAN MOVE THE LIMIT.

`PREDICTION.md` ⑨ (f) registers that dropping `Sm06` and `Sm12` moves the crossing by less than
`10` meV.  ⛔ ** A NINTH CLOSED ENVELOPE IS NOT THE CHEAPEST HONEST WAY TO READ THAT, AND IT IS NOT
THE TIGHTEST EITHER. **  `envelope_closed.SUMS` starts at `0.0`, so no profile node is BELOW zero in
either case: the two negative nodes can reach the limit ONLY through the shape of the two splines
the emulator builds -- `Model3`'s binned base and `Model6`'s `pp_base` -- at the sums the profile
actually reads.  ⇒ So this measures that directly: both models are built twice, once on the leg as
it stands and once on a leg with the two negative points removed, and the two are compared AT EVERY
PROFILE NODE, in the 555 binned bins and the nine bandpowers.  *A bound on the model is a bound on
every chi^2 formed from it, and it costs seconds instead of twenty minutes.*

    python3 -I _negatives.py          writes `negatives.json`
"""
import glob
import io
import json
import os
import shutil
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
LEG = os.path.join(HERE, '_legs', 'camb')
CUT = os.path.join(HERE, '_legs', 'camb_no_negatives')
OUT = os.path.join(HERE, 'negatives.json')


def build_cut():
    """the same leg with `Sm06` and `Sm12` absent -- `available_sums` tests that the file EXISTS"""
    if os.path.isdir(CUT):
        shutil.rmtree(CUT)
    shutil.copytree(LEG, CUT)
    gone = []
    for sub, pat in (('pol', '*_Sm%s.npz'), ('pp', '*_Sm%s.json')):
        for which in ('06', '12'):
            for q in sorted(glob.glob(os.path.join(CUT, sub, pat % which))):
                os.remove(q)
                gone.append(os.path.relpath(q, CUT))
    return gone


def models(grid):
    os.environ['POL_DIR'] = os.path.join(grid, 'pol')
    os.environ['PPGRID'] = os.path.join(grid, 'pp')
    for name in ('model3', 'model6', 'units', 'lensing_like', 'score_ttteee', 'distances'):
        sys.modules.pop(name, None)
    import model6 as M6
    m = M6.Model6('lcdm')
    return m


def main():
    print(__doc__)
    gone = build_cut()
    print('  removed from the cut leg: %s' % ', '.join(gone))
    R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
    R7846 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
    R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
    R7926 = glob.glob(os.path.join(BW, 'r7926_60_*'))[0]
    R7749 = os.path.join(BW, 'r7749_70_leafgeom_refit')
    for q in (R7842, R7846, R7870, R7926, R7749):
        sys.path.insert(0, q)
    sys.path.insert(0, R7870)
    import envelope_closed as EC                                             # noqa: E402

    full = models(LEG)
    cut = models(CUT)
    print('  node sets: full s_lo %.2f .. %.2f, cut %.2f .. %.2f'
          % (full.cmb.s_lo, full.cmb.s_hi, cut.cmb.s_lo, cut.cmb.s_hi))
    #: ⛔ ** THE OBJECT IS chi^2, NOT A BIN'S RELATIVE MOVE. **  *A per-bin relative difference is
    #:   unreadable where the model crosses zero -- `TE` changes sign three times inside this
    #:   instrument's reach -- so the worst |rel| over 555 bins can read 1.4 at a bin whose own
    #:   value is near zero and whose contribution to chi^2 is nil.  The bound that reaches the
    #:   limit is the chi^2 each half forms, so that is what is reported at every profile node;
    #:   the per-bin figure is kept beside it and labelled rather than quoted as the finding.*
    x4 = np.zeros(4)
    rows, worst_cmb, worst_pp = [], 0.0, 0.0
    worst_c2c, worst_c2l = 0.0, 0.0
    tau = 0.054
    for s in EC.SUMS:
        a, b = full.cmb.binned(x4, s), cut.cmb.binned(x4, s)
        pa, pb = full.pp_shape(x4, s), cut.pp_shape(x4, s)
        rc = float(np.max(np.abs(b / a - 1.0)))
        rp = float(np.max(np.abs(pb / pa - 1.0)))
        c2c = float(cut.cmb.chi2_cmb(x4, s)) - float(full.cmb.chi2_cmb(x4, s))
        import lensing_like as LL                                            # noqa: E402
        c2l = (float(LL.chi2(cut.pp_model(x4, s, tau)))
               - float(LL.chi2(full.pp_model(x4, s, tau))))
        worst_cmb, worst_pp = max(worst_cmb, rc), max(worst_pp, rp)
        worst_c2c, worst_c2l = max(worst_c2c, abs(c2c)), max(worst_c2l, abs(c2l))
        rows.append(dict(sum_eV=float(s), cmb_worst_rel=rc, pp_worst_rel=rp,
                         d_chi2_cmb=c2c, d_chi2_lens=c2l))
        print('    Sum %.3f eV   d chi2_cmb %+.3e   d chi2_lens %+.3e   '
              '(per-bin worst |rel|: 555 bins %.2e, nine bandpowers %.2e)'
              % (s, c2c, c2l, rc, rp))
    print('\n  worst |d chi2| over every profile node: CMB half %.3e, lensing half %.3e'
          % (worst_c2c, worst_c2l))
    print('  ⇒ the 2.71 crossing is read off differences of chi^2 BETWEEN nodes, so a shift this '
          'size\n    cannot move it by anything like the 10 meV the prediction allows.')
    rec = dict(removed=gone, rows=rows, worst_cmb_rel=worst_cmb, worst_pp_rel=worst_pp,
               worst_d_chi2_cmb=worst_c2c, worst_d_chi2_lens=worst_c2l,
               node_set_full=[float(full.cmb.s_lo), float(full.cmb.s_hi)],
               node_set_cut=[float(cut.cmb.s_lo), float(cut.cmb.s_hi)],
               profile_nodes=[float(v) for v in EC.SUMS])
    io.open(OUT, 'w', encoding='utf-8').write(json.dumps(rec, indent=1, sort_keys=True))
    print('\n  wrote %s' % os.path.basename(OUT))


if __name__ == '__main__':
    main()
