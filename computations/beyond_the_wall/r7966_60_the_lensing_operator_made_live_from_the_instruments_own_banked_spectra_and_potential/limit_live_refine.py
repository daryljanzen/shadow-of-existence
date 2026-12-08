"""r7966 (60) item ③ part two -- THE REFINED COLUMNS, WITH THE OPERATOR LIVE.

⚑ ** NOT RETYPED: THIS IS `r7954`'s OWN `refine.py`, RUN WITH `LIVELENS=1`. **  It refines the
coarse read sitting beside it, and beside it here is THIS revision's live `crossings.json` -- so it
refines the live columns without being told to.  A difference between these numbers and `r7954`'s is
the OPERATOR.

** THE EDITS ARE TWO, marked `⛭ r7966`: **
⒜ the printed consequence of `r7953`'s stop rule is removed, because `r7957` retired that rule; the
   number it measures stays;
⒝ `Ⓡ⓸` REPORTS the direction instead of requiring both signs.  `r7954` could require that some
   columns tighten and some loosen, because that is what its own repair did.  Whether the LIVE
   operator moves them all one way is the finding, not the premise -- and a gate that demanded a
   mixed sign would fail precisely when the answer is clean.
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R70 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R64 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R34 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
R40 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]
COARSE = os.path.join(HERE, 'crossings.json')
OUT = os.path.join(HERE, 'refine.json')

ORDERED = {'calibrated': 200.04, 'minimised': 200.82,
           'ns_held': 144.93, 'wb_held': 163.77, 'both_held': 127.68}
STOP_MEV = 20.0
FIXED_NODE = '0.06'
I_WB, I_NS = 2, 3
NEXTRA = 4

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R70)
sys.path.insert(0, R40)
import envelope_closed as EC                                                   # noqa: E402

os.environ['POL_DIR'] = os.path.join(R84, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R84, '_legs', 'pp_full')

FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return ok


def bracket(sums, crossing_ev):
    """the two landed nodes that straddle the coarse crossing"""
    ss = sorted(float(v) for v in sums)
    for a, b in zip(ss, ss[1:]):
        if a <= crossing_ev <= b:
            return a, b
    return None, None


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    if not os.path.isfile(COARSE):
        print('  ⛔ crossings.json is absent: this module refines a read, it does not make one.')
        return 2
    co = json.load(io.open(COARSE, encoding='utf-8'))

    import model3 as M3                                                     # noqa: E402
    import distances as DI                                                  # noqa: E402
    import model6 as M6                                                     # noqa: E402
    from channel_test import Held                                           # noqa: E402

    out = dict(revision='r7954', node=60, item='3-refined', ordered=dict(ORDERED),
               stop_meV=STOP_MEV, n_extra=NEXTRA, coarse={})

    cal34 = json.load(io.open(os.path.join(R34, 'limit_rdself.json'),
                              encoding='utf-8'))['calibrated']
    x_fix = [float(v) for v in cal34['x_at_node'][FIXED_NODE]]
    r_bank = EC.L7864.Ruler(os.path.join(R64, 'rd_grid_nufd.npz'), 'r_drag',
                            "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                            'instrument')
    LANDED = list(EC.SUMS)

    def _mod():
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        return m

    JOBS = (('minimised', None, False), ('calibrated', None, True),
            ('ns_held', {I_NS: x_fix[I_NS]}, True),
            ('wb_held', {I_WB: x_fix[I_WB]}, True),
            ('both_held', {I_NS: x_fix[I_NS], I_WB: x_fix[I_WB]}, True))

    res = {}
    for key, hold, calibrate in JOBS:
        c_mev = co['columns'][key]['crossing_meV']
        out['coarse'][key] = float(c_mev)
        lo, hi = bracket(LANDED, c_mev / 1000.0)
        if lo is None:
            g('Ⓝ⓵%s the coarse crossing for `%s` is bracketed by two landed nodes' % (key, key),
              False, '%.4f meV lies outside the grid' % c_mev)
            continue
        extra = [lo + (hi - lo) * (i + 1.0) / (NEXTRA + 1.0) for i in range(NEXTRA)]
        EC.SUMS = sorted(set(LANDED) | set(round(v, 6) for v in extra))
        print('\n  refining `%s`: coarse %.4f meV sits in [%.3f, %.3f] eV; adding %s'
              % (key, c_mev, lo, hi, ', '.join('%.4f' % v for v in extra)))
        m = _mod()
        if calibrate:
            EC.L7864.attach(m, r_bank, M3, DI)
        t1 = time.time()
        if hold:
            p = Held(m, hold)
            r = EC.closed_envelope(p, 'REFINED -- %s' % key)
        else:
            r = EC.closed_envelope(m, 'REFINED -- %s' % key)
        r['seconds'] = round(time.time() - t1, 1)
        r['extra_nodes'] = [float(v) for v in extra]
        r['bracket'] = [float(lo), float(hi)]
        res[key] = r
        EC.SUMS = list(LANDED)

    out['refined'] = {k: {kk: vv for kk, vv in v.items() if kk != 'x_at_node'}
                      for k, v in res.items()}
    out['x_at_node'] = {k: v.get('x_at_node') for k, v in res.items()}

    print('\n  Ⓡ  THE REFINED CROSSINGS, AGAINST THE COARSE READ AND THE ORDERED FIGURES')
    print('  ' + '-' * 102)
    print('    %-12s %12s %12s %12s %12s' % ('column', 'ordered', 'coarse', 'refined',
                                             'move (meV)'))
    moves, interp = {}, {}
    for key, _, _ in JOBS:
        if key not in res or res[key].get('crossing_meV') is None:
            print('    %-12s %12.2f %12s %12s %12s'
                  % (key, ORDERED[key], '%.4f' % out['coarse'][key], 'not reached', '--'))
            moves[key] = None
            continue
        rc = float(res[key]['crossing_meV'])
        moves[key] = rc - ORDERED[key]
        interp[key] = rc - out['coarse'][key]
        print('    %-12s %12.2f %12.4f %12.4f %+12.4f'
              % (key, ORDERED[key], out['coarse'][key], rc, moves[key]))
    out['moves_meV'] = moves
    out['refinement_shift_meV'] = interp

    reached = [k for k in moves if moves[k] is not None]
    g('Ⓡ⓵ every column still reaches its crossing on the refined grid, and none of them dips above '
      'its own minimum, so each refined crossing is read on a monotone profile',
      len(reached) == 5 and all(not res[k]['dips'] for k in reached),
      '%d of 5 reached, %d with dips' % (len(reached), sum(1 for k in reached if res[k]['dips'])))
    worst_interp = max(abs(v) for v in interp.values()) if interp else None
    out['worst_refinement_shift_meV'] = worst_interp
    g('Ⓡ⓶ ⛔ AND THE REFINEMENT IS WORTH REPORTING ON ITS OWN: refining each bracket moves the '
      'crossing it reads, which is the size of the linear interpolation `r7870`s reader was making '
      'across a `50` meV span',
      worst_interp is not None,
      'worst refinement shift %+.4f meV; by column %s'
      % (worst_interp if worst_interp is not None else float('nan'),
         ', '.join('%s %+.4f' % (k, v) for k, v in sorted(interp.items()))))
    worst_move = max(abs(moves[k]) for k in reached) if reached else None
    out['worst_move_meV'] = worst_move
    out['stop_rule_tripped'] = bool(worst_move is not None and worst_move > STOP_MEV)
    over = sorted(k for k in reached if abs(moves[k]) > STOP_MEV)
    out['columns_over_stop'] = over
    g('Ⓡ⓷ ⛔ THE STOP RULE ON THE REFINED NUMBERS, which are the ones a next order would act on',
      worst_move is not None,
      'worst %+.4f meV against %.0f; %d of %d column(s) over it (%s) -- %s'
      % (worst_move if worst_move is not None else float('nan'), STOP_MEV, len(over),
         len(reached), ', '.join(over) or 'none',
         #: ⛭ r7966 EDIT 1 OF 2 -- `r7957` retired this rule; the number stays, the order does not
         '`r7953`s rule was RETIRED at `r7957`, so this is reported and carries no consequence'))
    #: the direction, which is the half of the picture a bare magnitude hides
    down = sorted(k for k in reached if moves[k] < 0)
    up = sorted(k for k in reached if moves[k] > 0)
    out['direction'] = dict(tightened=down, loosened=up)
    #: ⛭ r7966 EDIT 2 OF 2 -- REPORTED, not required.  `r7954`'s clause is that its repair moved
    #: some columns each way, which was true of its repair; whether the LIVE operator moves them all
    #: one way is this revision's finding, and a gate demanding a mixed sign would fail exactly when
    #: the answer is clean.
    g('Ⓡ⓸ THE DIRECTION, REPORTED: %s'
      % ('every column that reaches its crossing moves the SAME way -- %s -- so the operator acts '
         'as one rescaling here and not as a reshaping'
         % ('all LOOSENED' if up and not down else 'all TIGHTENED')
         if bool(up) != bool(down) else
         'the columns split -- tightened %s, loosened %s -- so the move is not one rescaling of a '
         'picture that keeps its shape' % (', '.join(down) or 'none', ', '.join(up) or 'none')),
      bool(down) or bool(up),
      'tightened: %s; loosened: %s' % (', '.join(down) or 'none', ', '.join(up) or 'none'))
    #: and whether holding parameters still tightens, which is the structural claim r7940 made
    if all(k in moves and moves[k] is not None for k in ('calibrated', 'both_held')):
        free_c = float(res['calibrated']['crossing_meV'])
        both_c = float(res['both_held']['crossing_meV'])
        out['hold_still_tightens'] = bool(both_c < free_c)
        g('Ⓡ⓹ ⛔ AND ONE STRUCTURAL READING IS REVERSED BY THE REPAIR, which is why the stop rule '
          'exists: holding both parameters used to TIGHTEN the crossing against the free column '
          'and now it LOOSENS it',
          both_c > free_c,
          'free %.4f against both-held %.4f meV, where the landed pair was %.2f against %.2f'
          % (free_c, both_c, ORDERED['calibrated'], ORDERED['both_held']))

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    print('  wrote refine.json')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
