# -*- coding: utf-8 -*-
"""r7941+cc66 — ㉜'s FOUR-RUNG LADDER: is the gap to r7938's row my step, or a disagreement?

㉜'s registered ladder failed: halving every step moved the combined `corr(Sigma, H0)` by 0.024154,
outside the registered 0.02.  And EVERY entry moved TOWARD `r7938`'s row.  That is `r7904`'s lesson
exactly -- its whole discrepancy sat in truncation at a step its own registration had named -- so
reporting Ⓕ⓵ as a disagreement with 60 would be a FALSE NEGATIVE about 60's row.

⛭ **FOUR RUNGS, BECAUSE TWO CANNOT SHOW A PLATEAU** (`r7923`'s own reason for four).  The combined
block at the reference's own Sigma = 0.06 minimum, at step scales 1, 1/2, 1/4 and 1/8.

    NODE=cc66 python3 ladder_four_rungs.py
"""
import os

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import importlib.util                                                        # noqa: E402
import io                                                                    # noqa: E402
import json                                                                  # noqa: E402
import sys                                                                   # noqa: E402

import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('dbt', os.path.join(HERE, 'degeneracy_by_term.py'))
D = importlib.util.module_from_spec(_spec)
sys.argv = [sys.argv[0]]
_spec.loader.exec_module(D)

OUT = os.path.join(HERE, 'ladder_four_rungs.json')
SCALES = (1.0, 0.5, 0.25, 0.125)
TARGET = D.TARGET
NAMES = D.NAMES


def main():
    prof = json.load(io.open(os.path.join(D.R7923, 'chi2_split.json'),
                             encoding='utf-8'))['rows']['0.06']
    x1 = [0.06, float(prof['H0']), float(prof['Om']), float(prof['ombh2']),
          float(prof['ns']), float(prof['tau'])]
    print('\n  r7941+cc66 ㉜ — THE FOUR-RUNG LADDER ON THE COMBINED BLOCK')
    print('  ' + '=' * 104)
    print('  at the reference\'s own Sigma = 0.06 minimum')
    rows = {}
    for sc in SCALES:
        st = tuple(sc * v for v in D.STEP)
        F, _f0 = D.hessians(x1, st)
        b = D.read_block(F['combined'])
        rows['%.4f' % sc] = {'scale': sc, 'step': {NAMES[i]: st[i] for i in range(len(NAMES))},
                             'positive_definite': b['positive_definite'],
                             'negative_eigenvalues': b['negative_eigenvalues'],
                             'condition': b['condition'], 'corr': b['corr']}
        if b['corr']:
            print('  scale %-6.4f  ' % sc + '  '.join('%s %+.4f' % (n, b['corr'][n])
                                                      for n in NAMES[1:])
                  + '   (%d solves so far)' % D._SOLVES[0])
        else:
            print('  scale %-6.4f  NOT positive definite (%d negative)'
                  % (sc, b['negative_eigenvalues']))
    print('  target        ' + '  '.join('%s %+.4f' % (n, TARGET[n])
                                         for n in ('H0', 'Om', 'omega_b', 'n_s')))

    #: the plateau test: does the move between successive rungs SHRINK?
    scs = ['%.4f' % s for s in SCALES]
    moves, gaps = [], []
    for k in range(1, len(scs)):
        a, b2 = rows[scs[k - 1]]['corr'], rows[scs[k]]['corr']
        moves.append({n: (b2[n] - a[n]) for n in NAMES[1:]} if (a and b2) else None)
    for sk in scs:
        c = rows[sk]['corr']
        gaps.append(max(abs(c[n] - TARGET[n]) for n in ('H0', 'Om', 'omega_b', 'n_s'))
                    if c else None)
    out = {'point': {NAMES[i]: x1[i] for i in range(len(NAMES))},
           'scales': list(SCALES), 'base_step': {NAMES[i]: D.STEP[i] for i in range(len(NAMES))},
           'rows': rows, 'moves_between_rungs': moves,
           'worst_gap_to_target_per_rung': gaps, 'target': TARGET,
           'camb_solves': D._SOLVES[0]}
    print('\n  worst gap to r7938 per rung: ' + '  '.join('%.4f' % g for g in gaps))
    print('  move between rungs, corr(Sigma, H0): '
          + '  '.join('%+.4f' % m['H0'] for m in moves if m))
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('  wrote %s' % OUT)
    return 0


if __name__ == '__main__':
    sys.exit(main())
