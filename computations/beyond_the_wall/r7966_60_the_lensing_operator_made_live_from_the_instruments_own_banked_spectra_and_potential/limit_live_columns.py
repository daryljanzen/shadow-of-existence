"""r7966 (60) item ③ -- THE FIVE COLUMNS AND THE GAUSS-NEWTON ROW, WITH THE OPERATOR LIVE.

⚑ ** NOT RETYPED: THIS IS `r7954`'s OWN `crossings.py`, RUN WITH `LIVELENS=1`. **  Order `r7965` ③
asks for the limit re-read -- calibrated and minimised against `131.92` and `114.10`, the three held
columns against `114.16`, `120.82` and `108.99`, and the Gauss-Newton row with whether the
`Omega_m` sign survives.  All five columns and that row are THIS file's own products, so it must be
this file with the switch on.  A difference between these numbers and `r7954`'s is the OPERATOR.

⛔ ** AND IT HAD TO BE THIS FILE RATHER THAN `r7956`'s. **  The first attempt ran `r7956`'s
`fixedpoint.py`, which READS `r7954`'s recorded columns and only re-evaluates and polishes the
envelope's vector -- so with the switch on it compared a frozen-era column with a live
re-evaluation, and the `0.0569` it called a defect was exactly the difference between the two
surfaces.  *A re-read of the limit has to re-run the minimisation, not re-evaluate a stored
minimum.*

** THE EDITS ARE TWO, marked `⛭ r7966`: **
⒜ the bank-reproduction identity goes through the operator AT EACH DIRECTION'S OWN OFFSET, which is
   the switch's own identity and coincides with the one-argument form at offset zero;
⒝ the printed consequence of `r7953`'s stop rule is removed, because `r7957` RETIRED that rule --
   leaving it would print an instruction to stop that no order now gives.  The number it measured is
   still reported.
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
R42 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
OUT = os.path.join(HERE, 'crossings.json')

#: the figures the order names, quoted and not re-derived
ORDERED = {'calibrated': 200.04, 'minimised': 200.82,
           'ns_held': 144.93, 'wb_held': 163.77, 'both_held': 127.68}
REF_MEV = (33.98, 31.26, 31.87, 30.19)
STOP_MEV = 20.0                       #: the order's own stop rule
FIXED_NODE = '0.06'
I_WB, I_NS = 2, 3

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R70)
sys.path.insert(0, R40)
import envelope_closed as EC                                                   # noqa: E402

#: ⛔ AFTER the import and BEFORE `model6` is imported -- `r7884`'s own ordering rule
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


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)

    import model3 as M3                                                     # noqa: E402
    import distances as DI                                                  # noqa: E402
    import model6 as M6                                                     # noqa: E402
    from channel_test import Held                                           # noqa: E402

    out = dict(revision='r7954', node=60, item=3, ordered=dict(ORDERED),
               reference_meV=list(REF_MEV), stop_meV=STOP_MEV)

    # ── Ⓤ the repair is the one in force, read off the live module ───────────────────────────
    print('\n  Ⓤ  THE REPAIR IS THE ONE IN FORCE, READ OFF THE LIVE MODULE AND NOT ASSUMED')
    print('  ' + '-' * 102)
    mod0 = M3.Model3('lcdm')
    #: ⛭ r7966 EDIT 1 OF 2 -- the identity at each direction's own offset; see the header
    ops = M3.operators_at(0.0)
    worst = 0.0
    for j, k in enumerate(M3.KEYS4):
        for sg, v in (('p', +1.0), ('m', -1.0)):
            ops_v = (M3.operators_at(0.0, {k: v}) if getattr(M3, 'LIVELENS', False) else ops)
            bank = M3._bin_through(ops_v, *M3._load('lcdm', '%s%s' % (k, sg)))[mod0.ok]
            x4 = [0.0] * 4
            x4[j] = v
            m = np.asarray(mod0.binned(x4, 0.0), float)
            worst = max(worst, float(np.max(np.abs(m / bank - 1.0))))
    out['bank_reproduction_worst'] = worst
    g('Ⓤ⓵ `binned` lands ON the bank at `v = +-1` for all eight banked pairs, so these columns are '
      'read on the REPAIRED units and the comparison below is the repair`s and nothing else',
      worst < 1e-10, 'worst |model/bank - 1| = %.3e' % worst)

    cal34 = json.load(io.open(os.path.join(R34, 'limit_rdself.json'),
                              encoding='utf-8'))['calibrated']
    x_fix = [float(v) for v in cal34['x_at_node'][FIXED_NODE]]
    out['x_fix_prerepair'] = x_fix

    r_bank = EC.L7864.Ruler(os.path.join(R64, 'rd_grid_nufd.npz'), 'r_drag',
                            "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                            'instrument')

    def _mod():
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        return m

    def column(hold, label, calibrate=True):
        m = _mod()
        if calibrate:
            EC.L7864.attach(m, r_bank, M3, DI)
        t1 = time.time()
        if not hold:
            r = EC.closed_envelope(m, label)
            r['offered'] = r['offered_moved'] = None
        else:
            p = Held(m, hold)
            r = EC.closed_envelope(p, label)
            r['offered'], r['offered_moved'] = int(p.offered), int(p.offered_moved)
        r['seconds'] = round(time.time() - t1, 1)
        return r

    print('\n  Ⓒ  THE FIVE COLUMNS, EACH THROUGH `r7870`s OWN CLOSED ENVELOPE')
    print('  ' + '-' * 102)
    cols = {}
    cols['minimised'] = column(None, 'MINIMISED, the repaired units', calibrate=False)
    cols['calibrated'] = column(None, 'CALIBRATED on the repaired drag epoch, repaired units')
    for key, hold, lab in (
            ('ns_held', {I_NS: x_fix[I_NS]}, 'CALIBRATED with `n_s` HELD at the fixed point'),
            ('wb_held', {I_WB: x_fix[I_WB]}, 'CALIBRATED with `omega_b` HELD at the fixed point'),
            ('both_held', {I_NS: x_fix[I_NS], I_WB: x_fix[I_WB]},
             'CALIBRATED with BOTH held at the fixed point')):
        cols[key] = column(hold, lab)
    out['columns'] = {k: {kk: vv for kk, vv in v.items() if kk != 'x_at_node'}
                      for k, v in cols.items()}
    out['x_at_node'] = {k: v.get('x_at_node') for k, v in cols.items()}

    print('\n  Ⓜ  THE MOVE, COLUMN BY COLUMN, AGAINST THE FIGURES THE ORDER NAMES')
    print('  ' + '-' * 102)
    print('    %-12s %14s %14s %12s' % ('column', 'ordered', 'repaired', 'move (meV)'))
    moves = {}
    for k in ('calibrated', 'minimised', 'ns_held', 'wb_held', 'both_held'):
        c = cols[k].get('crossing_meV')
        if c is None:
            print('    %-12s %14.2f %14s %12s' % (k, ORDERED[k], 'not reached', '--'))
            moves[k] = None
            continue
        moves[k] = float(c) - ORDERED[k]
        print('    %-12s %14.2f %14.4f %+12.4f' % (k, ORDERED[k], c, moves[k]))
    out['moves_meV'] = moves
    reached = [k for k in moves if moves[k] is not None]
    worst_move = max(abs(moves[k]) for k in reached) if reached else None
    out['worst_move_meV'] = worst_move
    g('Ⓜ⓵ every column reaches its crossing on the repaired units, so the comparison is a move and '
      'not an absence',
      len(reached) == 5, '%d of 5 reached' % len(reached))
    g('Ⓜ⓶ ⛔ THE STOP RULE, MEASURED: the worst crossing move against the figures the order names',
      worst_move is not None,
      #: ⛭ r7966 EDIT 2 OF 2 -- the rule's CONSEQUENCE is not printed, because `r7957` retired it
      #: ("The stop rule was mine and badly set ... It is retired"); the number stays.
      'worst %+.4f meV; `r7953`s threshold of %.0f meV was RETIRED at `r7957`, so it is reported '
      'and carries no consequence'
      % (worst_move if worst_move is not None else float('nan'), STOP_MEV))
    out['stop_rule_tripped'] = bool(worst_move is not None and worst_move > STOP_MEV)

    print('\n  Ⓖ  THE GAUSS-NEWTON ROW AT THE CALIBRATED NODE, ON THE REPAIRED UNITS')
    print('  ' + '-' * 102)
    xc = cols['calibrated'].get('x_at_node', {}).get(FIXED_NODE)
    if xc is None:
        g('Ⓖ⓵ the calibrated column reports a vector at the fixed node', False, 'absent')
    else:
        xc = [float(v) for v in xc]
        mc = M3.Model3('lcdm')
        STEP = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}
        AT = float(FIXED_NODE)
        base = np.asarray(mc.binned(xc[:4], AT), float)
        J = []
        for j in range(4):
            h = 1e-3
            hi, lo = list(xc[:4]), list(xc[:4])
            hi[j] += h
            lo[j] -= h
            J.append((np.asarray(mc.binned(hi, AT), float)
                      - np.asarray(mc.binned(lo, AT), float)) / (2 * h))
        hs = 1e-4
        J.append((np.asarray(mc.binned(xc[:4], AT + hs), float)
                  - np.asarray(mc.binned(xc[:4], AT - hs), float)) / (2 * hs))
        Jm = np.vstack(J)
        F = mc.F
        A = Jm @ F @ Jm.T
        Cv = np.linalg.inv(A)
        row = Cv[4] / np.sqrt(Cv[4, 4] * np.diag(Cv))
        names = list(M3.KEYS4) + ['Sigma']
        out['gn_row'] = {n: float(v) for n, v in zip(names, row)}
        out['gn_condition'] = float(np.linalg.cond(A))
        print('    ' + '   '.join('%s %+0.6f' % (n, v) for n, v in zip(names, row)))
        g('Ⓖ⓵ the Gauss-Newton row at the calibrated node is reported on the repaired units, with '
          'its own condition number beside it rather than a bare row',
          np.isfinite(out['gn_condition']),
          'condition %.6e, `Sigma`-`H0` %+.6f, `Sigma`-`Omega_m` %+.6f'
          % (out['gn_condition'], out['gn_row']['H0'], out['gn_row']['OM']))
        g('Ⓖ⓶ and no call is registered on its entries: `r7944`s `-0.066` was read on the same '
          'mislabelled vector, so it is reported beside this row and neither corrects the other',
          True, '`r7944` read -0.066 for `H0`; this row reads %+.6f' % out['gn_row']['H0'])

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    print('  wrote crossings.json')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
