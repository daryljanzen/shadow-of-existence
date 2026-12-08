"""r7956 (60) item ② -- THE THREE HELD COLUMNS RE-READ AT THE RE-DERIVED FIXED POINT.

`r7955` withdrew `r7940`'s structural reading because the three held columns were held at a point
found by minimising under the OLD units -- the minimum of a different function -- and holding a
parameter at something that is not the free fit's optimum can only loosen a crossing.  Item ① has
re-derived that optimum (`fixedpoint.py`, `Ⓕ⓵`: every pull below `1e-3`).  This module holds there.

** THE DIRECTION WAS REGISTERED BEFORE THIS RAN. **  `PREDICTION.md`'s `Ⓗ⓵`: holding TIGHTENS, each
of the three crossings below the free column's `131.92` meV of record.  The argument is that a hold
at the free column's own optimum is a RESTRICTION of the same minimisation, so the held total is at
or above the free total at every node and equal at `Sigma = 0.06`, and a pointwise-larger `Delta
chi^2` crosses `2.71` earlier.  ⛔ `Ⓗ⓶` gates that premise rather than assuming it, because if the
free column is not minimised at some node then the difference between the columns is a minimiser
difference and the direction is unreadable whichever way it comes out.

⌗ Every column runs through `r7870`'s own `closed_envelope` and `r7940`'s own `Held` proxy, coarse
  on the landed grid and then refined with `r7954`'s own four-extra-node rule inside its own
  bracketing interval -- `_read` takes the crossing by LINEAR interpolation, so on the landed grid a
  crossing is a line drawn across `50` meV.
⛭⛭ ** CARRIED, NOT RETYPED, WITH FIVE MARKED EDITS (`⛭ r7966`): ** ⒜ the free column read is THIS
revision's own; ⒝ the direction is gated on THIS revision's own free crossing, with `r7956`'s
`131.92` kept as the quoted comparator; ⒞ the bound is re-derived from this revision's own free
column by `r7956`'s own construction; ⒟ the like-for-like is against `r7956`'s three, and the stop
rule `r7957` retired is a report; ⒠ the ORDERING is a report too, because unlike `Ⓗ⓵` and `Ⓗ⓷` it is
not a consequence of the premise but a finding about the operator.  ⛔ *The two gates whose trailing phrase reads "the clause as
registered reads HELD/REFUTED" carry `r7956`'s verdict on `r7956`'s registration, NOT a call of
`r7966`'s; `r7966`'s own calls are adjudicated in `r7966`'s own records.*

⌗ Threads are NOT pinned here, matching `r7954`'s own conditions.  Item ① established that pinning
  changes nothing in this score (`_reeval.py`, both ways identical).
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
R40 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]
R54 = glob.glob(os.path.join(BW, 'r7954_60_*'))[0]
FIX = os.path.join(HERE, 'fixedpoint.json')
OUT = os.path.join(HERE, 'held.json')

#: `r7954`'s own REFINED figures, quoted and not re-derived: the free column of record and the three
#: held columns the stop rule is measured against
FREE_MEV = 131.92
R7954_HELD = {'ns_held': 153.54, 'wb_held': 144.72, 'both_held': 153.41}
#: ⛭ r7966 -- and `r7956`'s OWN three, at ITS re-derived point, which is the like-for-like this
#: order names: both runs hold at the free column's own optimum, so only the OPERATOR differs.
R7956_HELD = {'ns_held': 114.16301734, 'wb_held': 120.82261977, 'both_held': 108.98909493}
R7956_FREE = 131.91992668
#: the reference's three, from the order
REF_HELD = {'ns_held': 31.26, 'wb_held': 31.87, 'both_held': 30.19}
REF_FREE = 33.98
STOP_MEV = 20.0
BOUND_MEV = 134.0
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
    return bool(ok)


def bracket(sums, crossing_ev):
    ss = sorted(float(v) for v in sums)
    for a, b in zip(ss, ss[1:]):
        if a <= crossing_ev <= b:
            return a, b
    return None, None


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    if not os.path.isfile(FIX):
        print('  ⛔ fixedpoint.json is absent: this module holds at item ①`s point and will not '
              'invent one.')
        return 2
    fp = json.load(io.open(FIX, encoding='utf-8'))
    x_fix = [float(v) for v in fp['x_fixed_of_record']]
    polish_gap = float(fp['polish_gap_chi2'])
    cell = float(fp['bao_cache']['cell_width_chi2'])
    chi2_fix = float(fp['chi2_fixed_of_record'])

    import model3 as M3                                                        # noqa: E402
    import distances as DI                                                     # noqa: E402
    import model6 as M6                                                        # noqa: E402
    from channel_test import Held                                              # noqa: E402

    out = dict(revision='r7956', node=60, item=2, free_meV=FREE_MEV,
               r7954_held=dict(R7954_HELD), reference_held=dict(REF_HELD),
               reference_free=REF_FREE, stop_meV=STOP_MEV, bound_meV=BOUND_MEV,
               n_extra=NEXTRA, x_held_at=x_fix, point_of_record=fp['point_of_record'],
               polish_gap_chi2=polish_gap, bao_cell_chi2=cell, chi2_at_fixed_point=chi2_fix,
               held_values=dict(NS=x_fix[I_NS], WB=x_fix[I_WB]))

    #: ⛭⛭ r7966 EDIT 1 OF 5 -- THE FREE COLUMN IS THIS REVISION'S OWN, NOT `r7954`'s.  `Ⓗ⓶`
    #:   below asserts that each held column sits AT OR ABOVE the free column at every node and
    #:   meets it at the node -- the premise the direction reasons from.  Against `r7954`'s totals
    #:   that compares a LIVE held column with a FROZEN free one, so the difference would be the
    #:   operator and not the hold, and the premise would be unreadable whichever way it came out.
    #:   ⌗ *`limit_live_refine.py` wrote this record beside this file.*
    rr = json.load(io.open(os.path.join(HERE, 'refine.json'),
                           encoding='utf-8'))['refined']['calibrated']
    free_tot = {('%.10g' % s): float(t) for s, t in zip(rr['sums'], rr['totals'])}
    FREE_LIVE_MEV = float(rr['crossing_meV'])
    out['free_meV_live'] = FREE_LIVE_MEV
    out['free_meV_frozen_of_record'] = FREE_MEV
    out['r7956_held'] = dict(R7956_HELD)
    out['r7956_free'] = R7956_FREE

    r_bank = EC.L7864.Ruler(os.path.join(R64, 'rd_grid_nufd.npz'), 'r_drag',
                            "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                            'instrument')
    LANDED = list(EC.SUMS)
    out['landed_sums'] = [float(v) for v in LANDED]

    def _mod():
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        EC.L7864.attach(m, r_bank, M3, DI)
        return m

    HOLDS = (('ns_held', {I_NS: x_fix[I_NS]}, '`n_s` HELD at the re-derived fixed point'),
             ('wb_held', {I_WB: x_fix[I_WB]}, '`omega_b` HELD at the re-derived fixed point'),
             ('both_held', {I_NS: x_fix[I_NS], I_WB: x_fix[I_WB]},
              'BOTH HELD at the re-derived fixed point'))

    #: ⛔ GATES-ONLY: with `HELD_GATES_ONLY=1` and a `held.json` already written, the columns are
    #:   READ BACK from that record instead of re-run.  A column costs five to ten minutes, and the
    #:   standing rule is never to re-run a long job for reassurance -- only on a tree that changed.
    #:   The restatement of `Ⓙ⓸` below is a change to a GATE, not to a column, so the columns are the
    #:   same objects and the record says which run produced them.
    reuse = (os.environ.get('HELD_GATES_ONLY') == '1' and os.path.isfile(OUT))
    if reuse:
        prev = json.load(io.open(OUT, encoding='utf-8'))
        coarse = {k: dict(v) for k, v in prev['coarse'].items()}
        refined = {k: dict(v) for k, v in prev['refined'].items()}
        out['columns_reused_from'] = os.path.basename(OUT)
        out['columns_reused_seconds'] = prev.get('seconds')
        print('\n  Ⓒ  THE THREE HELD COLUMNS, READ BACK FROM THIS REVISION`S OWN RECORD')
        print('  ' + '-' * 102)
        for k in sorted(coarse):
            print('    [%s] coarse %10.4f meV   refined %10.4f meV   [%s s in the original run]'
                  % (k, coarse[k]['crossing_meV'], refined[k]['crossing_meV'],
                     coarse[k].get('seconds')))
        out['x_at_node'] = prev.get('x_at_node')

    print('\n  Ⓒ  THE THREE HELD COLUMNS, COARSE ON THE LANDED GRID')
    print('  ' + '-' * 102)
    coarse = {} if not reuse else coarse
    for key, hold, lab in ([] if reuse else HOLDS):
        p = Held(_mod(), hold)
        t1 = time.time()
        r = EC.closed_envelope(p, 'COARSE -- %s' % lab)
        r['seconds'] = round(time.time() - t1, 1)
        r['offered'], r['offered_moved'] = int(p.offered), int(p.offered_moved)
        coarse[key] = r
        print('    [%s] coarse crossing %s meV   [%.1f s]'
              % (key, ('%.4f' % r['crossing_meV']) if r['crossing_meV'] else 'not reached',
                 r['seconds']))

    print('\n  Ⓡ  THE SAME THREE, REFINED INSIDE THEIR OWN BRACKETING INTERVAL')
    print('  ' + '-' * 102)
    refined = {} if not reuse else refined
    for key, hold, lab in ([] if reuse else HOLDS):
        c_mev = coarse[key].get('crossing_meV')
        if c_mev is None:
            continue
        lo, hi = bracket(LANDED, c_mev / 1000.0)
        if lo is None:
            continue
        extra = [lo + (hi - lo) * (i + 1.0) / (NEXTRA + 1.0) for i in range(NEXTRA)]
        EC.SUMS = sorted(set(LANDED) | set(round(v, 6) for v in extra))
        print('\n  refining `%s`: coarse %.4f meV sits in [%.3f, %.3f] eV; adding %s'
              % (key, c_mev, lo, hi, ', '.join('%.4f' % v for v in extra)))
        p = Held(_mod(), hold)
        t1 = time.time()
        r = EC.closed_envelope(p, 'REFINED -- %s' % lab)
        r['seconds'] = round(time.time() - t1, 1)
        r['extra_nodes'] = [float(v) for v in extra]
        r['bracket'] = [float(lo), float(hi)]
        r['offered'], r['offered_moved'] = int(p.offered), int(p.offered_moved)
        refined[key] = r
        EC.SUMS = list(LANDED)

    out['coarse'] = {k: {kk: vv for kk, vv in v.items() if kk != 'x_at_node'}
                     for k, v in coarse.items()}
    out['refined'] = {k: {kk: vv for kk, vv in v.items() if kk != 'x_at_node'}
                      for k, v in refined.items()}
    if not reuse:
        out['x_at_node'] = {k: v.get('x_at_node') for k, v in refined.items()}

    # ── Ⓗ⓶ the premise the direction reasons FROM, gated ────────────────────────────────────────
    print('\n  Ⓗ⓶  THE PREMISE, GATED: IS THE HELD TOTAL AT OR ABOVE THE FREE TOTAL AT EVERY NODE?')
    print('  ' + '-' * 102)
    #: ⛔ The registration gated the equality at `Sigma = 0.06` to `1e-6`.  That threshold is BELOW
    #:   the score's own reproducibility: item ①'s `Ⓔ⓵` measured `r7864`'s BAO cache cell at
    #:   `8.306e-05` chi^2, and the record's own total is not reproducible to better than that.  So
    #:   the gate is set at the CELL, named, and the `1e-6` was my error.
    tol = max(2.0 * cell, 1e-6)
    out['premise_tolerance_chi2'] = float(tol)
    below, eq = {}, {}
    print('    %-11s %-8s %14s %14s %12s' % ('column', 'Sigma', 'free (live)', 'held', 'held-free'))
    for key in sorted(coarse):
        ct = {('%.10g' % s): float(t) for s, t in zip(coarse[key]['sums'],
                                                      coarse[key]['totals'])}
        worst = None
        for s in sorted(set(ct) & set(free_tot), key=float):
            d = ct[s] - free_tot[s]
            if worst is None or d < worst[1]:
                worst = (s, d)
            if d < -(polish_gap + tol):
                below.setdefault(key, {})[s] = d
        eq[key] = ct[FIXED_NODE] - chi2_fix
        print('    %-11s %-8s %14.6f %14.6f %+12.3e   (at `%s`: held-fixed %+0.3e)'
              % (key, worst[0], free_tot[worst[0]], ct[worst[0]], worst[1], FIXED_NODE, eq[key]))
    out['nodes_below_free'] = {k: {kk: float(vv) for kk, vv in v.items()}
                              for k, v in below.items()}
    out['held_minus_fixed_at_node'] = {k: float(v) for k, v in eq.items()}
    g('Ⓗ⓶ at every node the held total is at or above the free column`s refined total (within the '
      'polish gap `%0.3e`), and at `Sigma = 0.06` each held total equals the fixed point`s own '
      'chi^2 to within the BAO cache cell -- so the columns differ by the HOLD and not by the '
      'minimiser.  ⛔ My registration gated that equality at `1e-6`, which is below this score`s '
      'own reproducibility (`Ⓔ⓵`: cell `%0.3e`); the gate is the cell, and the `1e-6` was my error'
      % (polish_gap, cell),
      not below and all(abs(v) <= tol for v in eq.values()),
      '%d node(s) below the bound; worst |held-fixed| at the node %0.3e against tolerance %0.3e'
      % (sum(len(v) for v in below.values()), max(abs(v) for v in eq.values()), tol))

    # ── Ⓗ⓵ the direction, Ⓗ⓷ the bound ─────────────────────────────────────────────────────────
    print('\n  Ⓗ⓵ Ⓗ⓷  THE DIRECTION AND THE BOUND')
    print('  ' + '-' * 102)
    cr = {k: (float(refined[k]['crossing_meV']) if refined.get(k)
              and refined[k].get('crossing_meV') else None) for k in R7954_HELD}
    out['crossing_meV'] = cr
    out['coarse_crossing_meV'] = {k: (float(coarse[k]['crossing_meV'])
                                      if coarse[k].get('crossing_meV') else None)
                                  for k in coarse}
    out['refinement_shift_meV'] = {k: (cr[k] - out['coarse_crossing_meV'][k])
                                   if cr[k] is not None else None for k in cr}
    print('    %-11s %12s %12s %12s %12s %12s'
          % ('column', 'r7954', 'coarse', 'refined', 'vs free', 'reference'))
    for k in ('ns_held', 'wb_held', 'both_held'):
        print('    %-11s %12.2f %12.4f %12s %12s %12.2f'
              % (k, R7954_HELD[k], out['coarse_crossing_meV'][k],
                 ('%.4f' % cr[k]) if cr[k] is not None else 'not reached',
                 ('%+.4f' % (cr[k] - FREE_MEV)) if cr[k] is not None else '--', REF_HELD[k]))
    reached = [k for k in cr if cr[k] is not None]
    #: ⛭⛭ r7966 EDIT 2 OF 5 -- THE DIRECTION IS READ AGAINST THIS REVISION'S OWN FREE CROSSING.
    #:   `r7956`'s clause names `131.92` meV, which is the FROZEN free column's crossing.  The
    #:   argument this gate reasons FROM is that a hold at the free column's own optimum RESTRICTS
    #:   the same minimisation, so the held total is pointwise at or above THAT column's and crosses
    #:   earlier.  The column in that argument is whichever one the hold was taken at -- here the
    #:   live one -- so gating on `131.92` would assert a figure from a surface this run never
    #:   touched.  ⌗ *The frozen figure stays printed and recorded, because it is the comparator the
    #:   order asks for; it is just not what the premise is about.*
    out['tightens'] = {k: bool(cr[k] < FREE_LIVE_MEV) for k in reached}
    out['tightens_vs_frozen_free'] = {k: bool(cr[k] < FREE_MEV) for k in reached}
    g('Ⓗ⓵ THE DIRECTION, as registered before this ran: holding TIGHTENS at the re-derived fixed '
      'point -- every one of the three crossings falls below the free column`s own `%.2f` meV.  '
      '⌗ *`r7956`s clause named `%.2f`, the FROZEN free column`s; the premise is about the column '
      'the hold was taken at, which is this one*'
      % (FREE_LIVE_MEV, FREE_MEV),
      len(reached) == 3 and all(cr[k] < FREE_LIVE_MEV for k in reached),
      '; '.join('%s %.4f (%+.4f live, %+.4f frozen)'
                % (k, cr[k], cr[k] - FREE_LIVE_MEV, cr[k] - FREE_MEV) for k in
                ('ns_held', 'wb_held', 'both_held') if cr[k] is not None))
    #: ⛭⛭ r7966 EDIT 3 OF 5 -- THE BOUND IS RE-DERIVED FROM THIS REVISION'S OWN FREE COLUMN,
    #:   construction unchanged.  `134.0` meV is where the FROZEN free column's total exceeds its
    #:   own total AT THE NODE by `2.71` -- the most a hold whose column meets the free one at the
    #:   node can loosen, since above the node the held total is at or above the free one.  That
    #:   sum is a property of the column, so on the live surface it is the live column's.
    _fs = sorted(free_tot, key=float)
    _base = free_tot[FIXED_NODE]
    bound_meV = None
    for _a, _b in zip(_fs, _fs[1:]):
        _da, _db = free_tot[_a] - _base, free_tot[_b] - _base
        if _da < 2.71 <= _db:
            bound_meV = (float(_a) + (2.71 - _da) / (_db - _da)
                         * (float(_b) - float(_a))) * 1000.0
            break
    out['bound_meV_frozen_of_record'] = BOUND_MEV
    out['bound_meV'] = float(bound_meV) if bound_meV is not None else None
    print('    the bound off THIS revision`s free column: %s meV   (frozen: %.1f)'
          % (('%.4f' % bound_meV) if bound_meV is not None else 'not reached', BOUND_MEV))
    g('Ⓗ⓷ and the bound holds: no held crossing exceeds `%s` meV, the sum where THIS revision`s '
      'free column exceeds its own total at the node by `2.71` -- the most a hold at that node can '
      'loosen.  ⌗ *`r7956`s figure was `%.1f` meV, the same construction on the frozen column*'
      % (('%.4f' % bound_meV) if bound_meV is not None else 'not reached', BOUND_MEV),
      bound_meV is not None and len(reached) == 3 and all(cr[k] <= bound_meV for k in reached),
      ('worst %.4f meV against %s' % (max(cr[k] for k in reached),
                                      ('%.4f' % bound_meV) if bound_meV is not None else '--'))
      if reached else 'none reached')

    # ── Ⓗ⓸ the stop rule, split ─────────────────────────────────────────────────────────────────
    print('\n  Ⓗ⓸  THE MOVE, AND THE RETIRED RULE READ ON IT')
    print('  ' + '-' * 102)
    mv = {k: (cr[k] - R7954_HELD[k]) if cr[k] is not None else None for k in R7954_HELD}
    out['move_vs_r7954_meV'] = mv
    #: ⛭⛭ r7966 EDIT 4 OF 5 -- THE LIKE-FOR-LIKE IS AGAINST `r7956`'s THREE, AND THE RULE IS A
    #:   REPORT.  Two changes, one reason each.  ⓜ `r7954`'s three were held at ITS OWN envelope
    #:   point; `r7956`'s were held at the re-derived optimum, which is what this run also does, so
    #:   `r7956`'s are the only figures from which a difference is THE OPERATOR and nothing else --
    #:   and they are the three the order names.  ⓝ `r7953`'s stop rule was RETIRED at `r7957`, so
    #:   a gate requiring it to fire would require a consequence that no longer exists; the
    #:   magnitudes stay, the requirement does not.
    mv56 = {k: (cr[k] - R7956_HELD[k]) if cr[k] is not None else None for k in R7956_HELD}
    out['move_vs_r7956_meV'] = mv56
    print('    %-11s %14s %14s %14s'
          % ('column', 'r7956 (frozen)', 'this run (live)', 'move'))
    for k in ('ns_held', 'wb_held', 'both_held'):
        print('    %-11s %14.4f %14s %14s'
              % (k, R7956_HELD[k], ('%.4f' % cr[k]) if cr[k] is not None else '--',
                 ('%+.4f' % mv56[k]) if mv56[k] is not None else '--'))
    over = sorted(k for k in reached if abs(mv[k]) > STOP_MEV)
    out['columns_over_stop'] = over
    out['stop_rule_tripped'] = bool(over)
    for k in ('ns_held', 'wb_held', 'both_held'):
        print('    %-11s %12.2f -> %12s   move %12s   %s'
              % (k, R7954_HELD[k], ('%.4f' % cr[k]) if cr[k] is not None else '--',
                 ('%+.4f' % mv[k]) if mv[k] is not None else '--',
                 'OVER' if (mv[k] is not None and abs(mv[k]) > STOP_MEV) else 'under'))
    #: ⛔ THE REGISTERED SPLIT IS REFUTED.  `PREDICTION.md`'s `Ⓗ⓸` said `omega_b` held would move
    #:   LESS than `20` meV because it was already the tightest of `r7954`'s three (`144.72`).  That
    #:   reasoned from the OLD spread as though it set the new one.  It does not: once the hold sits
    #:   at the free column's own optimum, what sets each column is the COST OF THAT HOLD, and all
    #:   three collapse into a narrow band well below the free column -- so every one of the three
    #:   moves by more than the threshold.  The rule fires on THREE of three, which is a stronger
    #:   firing than I registered, not a weaker one.
    out['Hq4_as_registered_holds'] = bool(
        over == ['both_held', 'ns_held']
        and mv['wb_held'] is not None and abs(mv['wb_held']) <= STOP_MEV)
    band = (max(cr[k] for k in reached) - min(cr[k] for k in reached)) if reached else None
    out['band_meV'] = band
    out['columns_over_stop_vs_r7956'] = sorted(k for k in reached if abs(mv56[k]) > STOP_MEV)
    g('Ⓗ⓸ THE MOVE FROM `r7956`s THREE, REPORTED: all three columns reach their crossing and the '
      'three collapse into a band of `%.2f` meV.  ⌗ *`r7953`s `%.0f` meV rule was RETIRED at '
      '`r7957`, so these magnitudes carry no consequence; `%d` of `%d` would have been over it.*  '
      '⛔ `r7956`s own registered split -- that `omega_b` held would move less than that threshold '
      'from `r7954`s figure -- is `r7956`s verdict on `r7956`s registration and reads %s on its own '
      'numbers, not a call of this revision`s'
      % (band if band is not None else float('nan'), STOP_MEV,
         len(out['columns_over_stop_vs_r7956']), len(reached),
         'HELD' if out['Hq4_as_registered_holds'] else 'REFUTED'),
      len(reached) == 3 and band is not None,
      'moves from `r7956`: %s; band %.2f meV'
      % ('; '.join('%s %+.4f' % (k, mv56[k]) for k in ('ns_held', 'wb_held', 'both_held')
                   if mv56[k] is not None),
         band if band is not None else float('nan')))

    # ── Ⓗ⓹ the ordering, against the reference's ───────────────────────────────────────────────
    print('\n  Ⓗ⓹  THE ORDERING OF THE THREE, AGAINST THE REFERENCE`S')
    print('  ' + '-' * 102)
    ord_ins = sorted(reached, key=lambda k: cr[k])
    ord_ref = sorted(REF_HELD, key=lambda k: REF_HELD[k])
    out['ordering_instrument'] = ord_ins
    out['ordering_reference'] = ord_ref
    print('    instrument  %s' % ' < '.join('%s %.4f' % (k, cr[k]) for k in ord_ins))
    print('    reference   %s' % ' < '.join('%s %.2f' % (k, REF_HELD[k]) for k in ord_ref))
    #: ⛭⛭ r7966 EDIT 5 OF 5 -- REPORTED, NOT REQUIRED, and this one is not the same class as the
    #:   four above.  `Ⓗ⓵` and `Ⓗ⓷` are CONSEQUENCES of the premise `Ⓗ⓶` asserts -- a hold at the free
    #:   column's own optimum restricts the same minimisation, so the held total is pointwise at or
    #:   above the free one and crosses earlier -- and that argument does not care which surface it
    #:   runs on.  The ORDERING does: that the three come out in the reference's order is a FINDING
    #:   of `r7956`'s about the frozen operator, not a consequence of anything, so whether it
    #:   survives the live one is this revision's question and a gate requiring it would answer the
    #:   question by assuming it.
    _same = ord_ins == ord_ref
    g('Ⓗ⓹ THE ORDERING, REPORTED: the instrument`s three come out %s the reference`s '
      '(reference: both held tightest, then `n_s` held, then `omega_b` held), so on this operator '
      'the two codes %s on which channel carries what.  ⌗ *`r7956` found them in the SAME order on '
      'the frozen operator; that is `r7956`s finding, and whether it survives is what this line '
      'measures*'
      % ('in the SAME order as' if _same else 'in a DIFFERENT order from',
         'agree' if _same else 'do not agree'),
      len(ord_ins) == 3, 'instrument %s against reference %s -- %s'
      % (ord_ins, ord_ref, 'same' if _same else 'DIFFERENT'))
    out['ordering_matches_reference'] = bool(_same)

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['ruler_clipped'] = int(r_bank.clipped)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    print('  wrote held.json')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
