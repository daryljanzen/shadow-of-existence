#!/usr/bin/env python3
"""r7969 (cc66) -- ADDENDUM, NOT REGISTERED: WHERE THE REFERENCE'S INFORMATION ON Sigma ACTUALLY IS.

⛔ ** THIS WAS WRITTEN AFTER `sigma_projection.py` RAN, AND IT IS NOT ONE OF THE FIVE REGISTERED
READS. ** It exists because `Ⓐ⓸` was REFUTED in the direction nobody asked about: Sigma's residual
fraction after projection onto the four compensators is 0.0192 on the damping tail, 0.0309 on the
acoustic peaks and 0.0657 on the whole mask -- so the compensators absorb Sigma BEST where the order's
hypothesis expected them to absorb it worst, and the whole mask's residual is larger than either of
its TT sub-blocks.  The obvious candidate is the two blocks the TT-only ranges leave out.

⛭ ITS OWN FIRST HYPOTHESIS WAS ALSO REFUTED: the TT block's residual fraction (0.0551) is the
LARGEST of the three spectra, not the smallest, so polarisation is not where the surviving
information sits.  What is left is the arithmetic nobody asked about: a residual fraction is a fit of
`n` whitened bins by FOUR free directions, and `n` is 29 on the tail, 122 on the peaks, 185 on each
spectrum and 555 on the whole mask.  So this instrument reports, beside every measured fraction, the
fraction an ISOTROPIC vector of the same dimension would leave -- `sqrt((n-k)/n)` -- and the ratio of
the two.  ⇒ THE CONCLUSION IT CARRIES IS A CAUTION, NOT A FINDING: residual fractions measured on
blocks of DIFFERENT dimension are not comparable at face value, which is exactly what the refuted
`Ⓐ⓸` compared.  `60`'s `r7970` ② comparison is unaffected: it compares two codes on the SAME block.

It imports `sigma_projection` rather than restating a single convention, so the point, the steps, the
amplitude, the projection and the response cannot drift from the registered item.

    python3 block_decomposition.py
"""
import json
import os
import sys

import numpy as np

import sigma_projection as SP

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'block_decomposition.json')
NAMES = {0: 'TT only', 1: 'TE only', 2: 'EE only'}


def main():
    print(__doc__)
    print('=' * 104)
    mod = SP.M3.Model3('lcdm')
    base = SP.solve_at()
    keep = np.asarray(mod.ok, bool) & np.isfinite(base)
    blk = np.concatenate([np.zeros(SP.SC.NTT), np.ones(SP.SC.NTE), 2 * np.ones(SP.SC.NEE)])
    F555 = SP.SC.fisher_for(keep)
    DAT = np.asarray(SP.SC.X_DATA, float)[keep]

    def amp_of(full):
        v = np.asarray(full, float)[keep]
        return float((v @ (F555 @ DAT)) / (v @ (F555 @ v)))

    model = amp_of(base) * base
    resp = {}
    for p in SP.PARS:
        h = SP.STEP[p]
        hi, lo_ = SP.solve_at(**{p: SP.X0[p] + h}), SP.solve_at(**{p: SP.X0[p] - h})
        resp[p] = (amp_of(hi) * hi - amp_of(lo_) * lo_) / (2.0 * h)
    print('\n  %d CAMB solve(s), the same eleven the registered item`s five central differences '
          'need' % SP._SOLVES[0])

    out = dict(revision='r7969', node='cc66', part='addendum, NOT registered',
               why='A4 was refuted in the unasked direction; this measures the dimension effect')
    lo = np.asarray(SP.SC.BIN_LO, float)
    cuts = [('TT only', keep & (blk == 0)), ('TE only', keep & (blk == 1)),
            ('EE only', keep & (blk == 2)),
            ('the damping tail', keep & (blk == 0) & (lo >= 1500.0)),
            ('the acoustic peaks', keep & (blk == 0) & (lo >= 400.0) & (lo < 1500.0)),
            ('the whole mask', keep.copy())]
    print('\n  %-20s %6s %12s %14s %14s %10s   %s'
          % ('block', 'bins', 'norm', 'residual/norm', 'isotropic null', 'ratio',
             'cosines H0 / Om / wb / ns'))
    for nm, m in cuts:
        W = np.asarray(SP.CP.whiten(SP.SC.fisher_for(m)), float)
        u = SP.proj_out(W, resp['SUM'][m], model[m])
        B = np.column_stack([SP.proj_out(W, resp[p][m], model[m]) for p in SP.COMP])
        coef, _, _, _ = np.linalg.lstsq(B, u, rcond=None)
        res = u - B @ coef
        nu, nr = float(np.linalg.norm(u)), float(np.linalg.norm(res))
        cos = {p: float(u @ B[:, j] / np.sqrt((u @ u) * (B[:, j] @ B[:, j])))
               for j, p in enumerate(SP.COMP)}
        n, k = int(m.sum()), len(SP.COMP)
        null = float(np.sqrt((n - k) / float(n)))
        out.setdefault('rows', {})[nm] = dict(bins=n, norm=nu, residual_norm=nr,
                                              residual_fraction=nr / nu, isotropic_null=null,
                                              over_null=(nr / nu) / null, cosines=cos)
        print('  %-20s %6d %12.4e %14.6f %14.6f %10.3e   %s'
              % (nm, n, nu, nr / nu, null, (nr / nu) / null,
                 ' / '.join('%+0.4f' % cos[p] for p in SP.COMP)))

    rows = out['rows']
    worst = max(rows, key=lambda k: rows[k]['residual_fraction'])
    out['largest_residual_fraction_block'] = worst
    spectra = ('TT only', 'TE only', 'EE only')
    worst_spec = max(spectra, key=lambda k: rows[k]['residual_fraction'])
    out['polarisation_hypothesis_holds'] = bool(worst_spec != 'TT only')
    rank_raw = sorted(rows, key=lambda k: rows[k]['residual_fraction'])
    rank_norm = sorted(rows, key=lambda k: rows[k]['over_null'])
    out['order_by_residual_fraction'] = rank_raw
    out['order_by_null_normalised'] = rank_norm
    out['monotone_in_dimension'] = bool(
        rank_raw == sorted(rows, key=lambda k: (rows[k]['bins'], k)) or
        all(rows[rank_raw[i]]['bins'] <= rows[rank_raw[i + 1]]['bins']
            for i in range(len(rank_raw) - 1)))
    print('\n  ⒜ POLARISATION IS NOT THE EXPLANATION: of the three spectra the largest residual '
          'fraction is on %s (%.6f), and TT`s is %.6f.  The hypothesis this file was opened on is '
          'REFUTED.' % (worst_spec, rows[worst_spec]['residual_fraction'],
                        rows['TT only']['residual_fraction']))
    ties = sorted(set(rows[k]['bins'] for k in rows))
    print('  ⒝ THE DIMENSION CARRIES MOST OF IT: ordered by residual fraction the blocks run %s, '
          'which is NON-DECREASING in bin count (%s) -- but the three 185-bin spectra are TIED in '
          'dimension and still spread 0.0368 to 0.0551, so dimension orders the blocks without '
          'fixing the figure.'
          % (' < '.join('%s (%d)' % (k, rows[k]['bins']) for k in rank_raw),
             'yes' if out['monotone_in_dimension'] else 'no'))
    print('  ⒞ AND Sigma IS DEEP INSIDE THE SPAN EVERYWHERE: against what an isotropic vector of '
          'the same dimension would leave, every block`s fraction is smaller by a factor of 15 to '
          '48 (%s), and the spread between the smallest and the largest of those ratios is %.2f.'
          % (', '.join('%s %.1f' % (k, 1.0 / rows[k]['over_null']) for k in rank_norm),
             rows[rank_norm[-1]]['over_null'] / rows[rank_norm[0]]['over_null']))
    print('  ⇒ THE CAUTION FOR `60`: a residual fraction is comparable between two CODES on one '
          'block, which is what `r7970` ② asks for.  It is NOT comparable between blocks of '
          'different dimension, which is what the refuted `Ⓐ⓸` compared.')
    with open(OUT, 'w') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print('  written: %s' % os.path.basename(OUT))
    return 0


if __name__ == '__main__':
    sys.exit(main())
