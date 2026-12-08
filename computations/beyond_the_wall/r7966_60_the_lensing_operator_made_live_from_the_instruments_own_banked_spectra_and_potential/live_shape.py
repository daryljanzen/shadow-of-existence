#!/usr/bin/env python3
"""r7966 (60) item ① part five -- THE Ⓛ BLOCK: THE LIVE OPERATOR'S OWN SHAPE, ADJUDICATED.

`PREDICTION.md` registered three calls about the operator's SHAPE -- `Ⓛ⓵`, `Ⓛ⓶`, `Ⓛ⓷` -- and the
build's four gates (`gates.py`) do not reach them: they establish that the operator is wired in,
reproduces at the reference node and is inert with the switch off.  Register-before-measure needs
every registered call's fate stated, so this module states these three.

** NO SOLVE IS SPENT HERE. **  Everything is read off `live_ratio_grid.npz`, which item ① already
banked, the FROZEN template's own `ratio_grid3.npz`, and the instrument's banked unlensed spectra.
⌗ *Which is also why it can run while a column is running: it is numpy and two file reads.*

⛔ ** `Ⓛ⓷`'s ARGUMENT IS ABOUT THE LOCI WHERE `C_TE` VANISHES, so the gate is checked there. **  The
clause reasons from the form of the quantity -- `(C_TE_lensed - C_TE_unlensed) / C_TT_unlensed`, a
denominator that is not `C_TE` -- so a gate that only checked finiteness on a generic grid would not
be asserting what the argument says.  The crossings are LOCATED in the bank's own unlensed `C_TE` at
the reference node, on the bank's own axis, and the quantity is read at them.  ⌗ *`PREDICTION.md`
says "TE's three zero crossings"; the count is MEASURED here rather than assumed, because three was
my description of the scored range and not something I had counted.*
"""
import glob
import io
import json
import os
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
GRID = os.path.join(HERE, 'live_ratio_grid.npz')
FROZEN = glob.glob(os.path.join(BW, 'r7842_60_*', 'ratio_grid3.npz'))[0]
BANK = glob.glob(os.path.join(BW, 'r7884_60_*', '_legs', 'pol_full', 'lcdm_S000.npz'))
OUT = os.path.join(HERE, 'live_shape.json')
SCORED_LO, SCORED_HI = 100, 1996
#: the four one-step sizes and the one sum node the comparison is against
STEP = dict(H0=2.0, OM=0.0150, WB=0.0008, NS=0.020)
SUM_NODE = 0.06
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = dict(revision='r7966', node=60, item=1, part='shape',
               scored=[SCORED_LO, SCORED_HI], steps=dict(STEP), sum_node=SUM_NODE)

    z = np.load(GRID, allow_pickle=True)
    tags = [str(t) for t in z['tags']]
    ls = np.asarray(z['ls'], float)
    rtt = np.asarray(z['ratio_tt'], float)
    cte = np.asarray(z['dte_over_tt'], float)
    w = (ls >= SCORED_LO) & (ls <= SCORED_HI)
    i0 = tags.index('S000')

    # ── Ⓛ⓵ the live TT operator at the zero node against the frozen template's ──────────────────
    print('\n  Ⓛ⓵  THE LIVE TT OPERATOR AT THE ZERO NODE, AGAINST THE FROZEN TEMPLATE`S')
    print('  ' + '-' * 102)
    fz = np.load(FROZEN)
    ls_f = np.asarray(fz['ls'], float)
    r0_f = np.asarray(fz['ratio_tt'], float)[0]          # the frozen operator AT THE ZERO NODE
    fro = np.interp(ls[w], ls_f, r0_f)
    liv = rtt[i0][w]
    pointwise = float(np.max(np.abs(liv / fro - 1.0)))
    at = float(ls[w][int(np.argmax(np.abs(liv / fro - 1.0)))])
    dep_live = float(np.max(np.abs(liv - 1.0)))
    dep_froz = float(np.max(np.abs(fro - 1.0)))
    rec['L1'] = dict(pointwise_worst=pointwise, worst_at_l=at,
                     live_departure=dep_live, frozen_departure=dep_froz,
                     departure_ratio=dep_live / dep_froz if dep_froz else None)
    print('    worst pointwise |live/frozen - 1| on the scored range  %.9f   at l = %d'
          % (pointwise, int(at)))
    print('    the two departures from identity: live %.9f, frozen %.9f  (ratio %.6f)'
          % (dep_live, dep_froz, dep_live / dep_froz if dep_froz else float('nan')))
    g('Ⓛ⓵ WEAK, as registered: the live TT operator at the zero node differs from the frozen '
      'template`s by `%.6f` per cent at worst on the scored range (`l = %d`), against the one per '
      'cent I registered -- so it %s'
      % (100.0 * pointwise, int(at),
         'HOLDS' if pointwise < 0.01 else 'is REFUTED, and the finding is the operator`s INPUT: '
         'the instrument`s own potential and CAMB`s disagree at the reference point by more than '
         'the operator can absorb'),
      pointwise < 0.01, 'worst %.9f at l = %d' % (pointwise, int(at)))

    # ── Ⓛ⓶ one grid step against one sum node ───────────────────────────────────────────────────
    print('\n  Ⓛ⓶  ONE GRID STEP IN EACH OF THE FOUR, AGAINST ONE SUM NODE')
    print('  ' + '-' * 102)
    base = rtt[i0][w]
    sum_move = float(np.max(np.abs(rtt[tags.index('S006')][w] - base)))
    moves = {}
    for k in ('H0', 'OM', 'WB', 'NS'):
        arms = {}
        for sg in ('p', 'm'):
            t = '%s%s' % (k, sg)
            arms[sg] = float(np.max(np.abs(rtt[tags.index(t)][w] - base)))
        moves[k] = max(arms.values())
        print('    %-4s one step (%8.4f)   worst |move| %.9f   (+ %.9f, - %.9f)   %.4f x the sum'
              % (k, STEP[k], moves[k], arms['p'], arms['m'],
                 moves[k] / sum_move if sum_move else float('nan')))
    print('    sum  one node (%8.4f)   worst |move| %.9f' % (SUM_NODE, sum_move))
    rec['L2'] = dict(sum_node_move=sum_move, offset_moves=moves,
                     ratio_to_sum={k: (moves[k] / sum_move if sum_move else None)
                                   for k in moves})
    bigger = sorted(k for k in moves if moves[k] >= sum_move)
    rec['L2']['offsets_moving_more_than_the_sum'] = bigger
    #: ⛔ THE GATE ASSERTS THE MEASUREMENT AND THE LABEL SAYS HOW THE REGISTRATION LANDED, which is
    #:   `r7956`'s `Ⓟ⓵` form.  A gate that REQUIRED my registered expectation would be asserting the
    #:   expectation rather than the quantity it was about, and the negative was declared reachable.
    _ord = sorted(moves, key=lambda k: -moves[k])
    rec['L2']['as_registered_holds'] = bool(not bigger)
    g('Ⓛ⓶ WEAK, and %s: one grid step in each of the four, against one sum node (`%.2f` eV) -- '
      '`%s`, in that order by size, at `%s` of the sum`s move.  %s'
      % ('HELD' if not bigger else 'REFUTED',
         SUM_NODE, '`, `'.join(_ord),
         '`, `'.join('%.4f' % (moves[k] / sum_move) for k in _ord) if sum_move else 'n/a',
         'The registered ground was that one grid step is a smaller move than one sum node; that '
         'is wrong, and the reason the measurement gives is that `%.2f` eV enters the potential '
         'ONLY through the growth suppression, which at that mass is a small suppression, while '
         '`H0` and `Omega_m` move the geometry and the growth normalisation together -- so the '
         'operator`s parameter dependence is not a small correction on top of its sum dependence, '
         'it is the larger part of it.  ⌗ *Which is the quantity the frozen template held at '
         'IDENTICALLY zero.*' % SUM_NODE if bigger else
         'The registered ground holds as stated.'),
      sum_move > 0.0 and all(np.isfinite(v) for v in moves.values()),
      'sum %.9f; ' % sum_move
      + '; '.join('%s %.9f (%.4f x)' % (k, moves[k], moves[k] / sum_move)
                  for k in ('H0', 'OM', 'WB', 'NS'))
      + '; the clause as registered reads %s' % ('HELD' if not bigger else 'REFUTED'))

    # ── Ⓛ⓷ finiteness, AT THE LOCI WHERE C_TE VANISHES ──────────────────────────────────────────
    print('\n  Ⓛ⓷  `c_TE` AT THE LOCI THE OBJECT ITSELF DISTINGUISHES: WHERE `C_TE` VANISHES')
    print('  ' + '-' * 102)
    rec['L3'] = dict(points=len(tags))
    if not BANK:
        g('Ⓛ⓷ the bank`s own unlensed `C_TE` is not readable here, so the crossings cannot be '
          'located and the clause`s own loci cannot be visited', False, 'no lcdm_S000.npz')
    else:
        b = np.load(BANK[0], allow_pickle=True)
        ls_b = np.asarray(b['ls'], float)
        te_b = np.asarray(b['Dl_TE'], float)
        m = (ls_b >= SCORED_LO) & (ls_b <= SCORED_HI)
        lb, tb = ls_b[m], te_b[m]
        cross = []
        for a, c in zip(range(len(tb) - 1), range(1, len(tb))):
            if tb[a] == 0.0 or tb[a] * tb[c] < 0.0:
                #: linear in `l` between the two bank samples that straddle the sign change
                x = (lb[a] if tb[a] == 0.0
                     else lb[a] + (lb[c] - lb[a]) * abs(tb[a]) / (abs(tb[a]) + abs(tb[c])))
                cross.append(float(x))
        rec['L3']['te_zero_crossings'] = cross
        rec['L3']['n_crossings'] = len(cross)
        print('    the bank`s unlensed `C_TE` changes sign %d time(s) on the scored range: %s'
              % (len(cross), ', '.join('l = %.1f' % x for x in cross) or 'none'))
        bad_at_cross, bad_anywhere = {}, {}
        for i, t in enumerate(tags):
            v = cte[i][w]
            if not np.all(np.isfinite(v)):
                bad_anywhere[t] = int(np.count_nonzero(~np.isfinite(v)))
            if cross:
                vc = np.interp(np.asarray(cross, float), ls[w], v)
                if not np.all(np.isfinite(vc)):
                    bad_at_cross[t] = [float(x) for x, ok in zip(cross, np.isfinite(vc))
                                       if not ok]
        rec['L3']['non_finite_at_crossings'] = bad_at_cross
        rec['L3']['non_finite_anywhere'] = bad_anywhere
        at_cross = {}
        for i, t in enumerate(tags):
            if cross:
                at_cross[t] = [float(v) for v in
                               np.interp(np.asarray(cross, float), ls[w], cte[i][w])]
        rec['L3']['value_at_crossings'] = at_cross
        if cross:
            print('    `c_TE` there, at the reference node: %s'
                  % ', '.join('%+.9f' % v for v in at_cross['S000']))
        g('Ⓛ⓷ STRONG, as registered: the live `c_TE` is finite everywhere on the scored range for '
          'all `%d` point(s), INCLUDING at the `%d` locus/loci where the bank`s own unlensed `C_TE` '
          'changes sign -- which is the clause`s own argument, that the denominator is `C_TT` and '
          'not `C_TE`' % (len(tags), len(cross)),
          not bad_anywhere and not bad_at_cross and bool(cross),
          '%d point(s) non-finite somewhere, %d non-finite at a crossing, %d crossing(s) located'
          % (len(bad_anywhere), len(bad_at_cross), len(cross)))

    rec['ran'], rec['failed'] = list(RAN), list(FAILS)
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d call(s) adjudicated, %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(OUT)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
