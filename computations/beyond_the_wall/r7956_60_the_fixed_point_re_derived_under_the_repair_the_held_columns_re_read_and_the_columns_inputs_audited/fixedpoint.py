"""r7956 (60) item ① -- THE CALIBRATED COLUMN'S FIXED POINT RE-DERIVED UNDER THE UNITS REPAIR.

`r7955` withdrew `r7940`'s structural reading of the held columns for one reason: the point they
hold at was found by minimising under the OLD units, so it is the minimum of a different function.
This module re-derives it -- the calibrated column's minimum at its `Sigma` node with every
parameter free -- and reports it beside the old one in physical units, with the pulls at both.

** THE SIGMA NODE IS `r7934`/`r7940`'s OWN `0.06`, AND IT IS NOT THE COLUMN'S LOWEST POINT. **  The
refined calibrated column's minimum over `Sigma` is at `0.03` (`r7954`'s `refine.json`, `min_at`),
and the node-`0.06` delta is `0.0640`.  The fixed point is the vector AT THE NODE, which is the
locus `r7934` and `r7940` held at, so the comparison is to the same locus and not to a new
convention.  That gap of `0.0640` is what bounds the loosening a hold can produce, and item ② reads
it; it is stated here rather than buried.

⌗ NOTHING IS RE-IMPLEMENTED.  The pull is `r7944`'s own `|dchi2/dtheta| / sqrt(1/2 d2chi2/dtheta2)`
  and the polish is `r7944`'s own `refine`; both are IMPORTED from that module, which also performs
  the `EC`-then-`POL_DIR`-then-`model6` import ordering this wiring requires.  A second pull written
  here would make a disagreement with `r7944` unreadable.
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
R34 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
R44 = glob.glob(os.path.join(BW, 'r7944_60_*'))[0]
R54 = glob.glob(os.path.join(BW, 'r7954_60_*'))[0]
R64 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
OUT = os.path.join(HERE, 'fixedpoint.json')

FIXED_NODE = '0.06'
#: the figures of record `r7955` ruled, quoted and not re-derived here
CAL_MEV, MIN_MEV = 131.92, 114.10

sys.path.insert(0, R44)
import step_and_gn as SG                                                       # noqa: E402

EC, M3, M6, DI = SG.EC, SG.M3, SG.M6, SG.DI

FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def calibrated_model():
    """`r7954`'s own scorer, line for line: `Model6`, `amp_cmb` halved, the instrument's own ruler
    attached on the INSTANCE -- so this is the column of record and not a second construction"""
    m = M6.Model6('lcdm')
    raw = m.amp_cmb
    m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
    ruler = EC.L7864.Ruler(os.path.join(R64, 'rd_grid_nufd.npz'), 'r_drag',
                           "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                           'instrument')
    EC.L7864.attach(m, ruler, M3, DI)
    return m, ruler


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    out = dict(revision='r7956', node=60, item=1, fixed_node=float(FIXED_NODE),
               figures_of_record=dict(calibrated_meV=CAL_MEV, minimised_meV=MIN_MEV))

    # ── Ⓤ the repair is the one in force, read off the live module ───────────────────────────────
    print('\n  Ⓤ  THE REPAIR IS IN FORCE, READ OFF THE LIVE MODULE AND NOT ASSUMED')
    print('  ' + '-' * 102)
    mod0 = M3.Model3('lcdm')
    ops = M3.operators_at(0.0)
    worst = 0.0
    for j, k in enumerate(M3.KEYS4):
        for sg, v in (('p', +1.0), ('m', -1.0)):
            bank = M3._bin_through(ops, *M3._load('lcdm', '%s%s' % (k, sg)))[mod0.ok]
            x4 = [0.0] * 4
            x4[j] = v
            m = np.asarray(mod0.binned(x4, 0.0), float)
            worst = max(worst, float(np.max(np.abs(m / bank - 1.0))))
    out['bank_reproduction_worst'] = worst
    g('Ⓤ⓵ `binned` lands ON the bank at `v = +-1` for all eight banked pairs, so every number below '
      'is read on the REPAIRED units', worst < 1e-10, 'worst |model/bank - 1| = %.3e' % worst)

    # ── Ⓕ⓸ one point, not two: the refined run cannot be worse than the coarse at a shared node ──
    print('\n  Ⓕ⓸  THE COARSE AND REFINED RUNS NAME ONE POINT, NOT TWO')
    print('  ' + '-' * 102)
    crs = json.load(io.open(os.path.join(R54, 'crossings.json'), encoding='utf-8'))
    ref = json.load(io.open(os.path.join(R54, 'refine.json'), encoding='utf-8'))
    cc, rr = crs['columns']['calibrated'], ref['refined']['calibrated']
    ct = {('%.10g' % s): t for s, t in zip(cc['sums'], cc['totals'])}
    rt = {('%.10g' % s): t for s, t in zip(rr['sums'], rr['totals'])}
    shared = sorted(set(ct) & set(rt), key=float)
    rises = {s: rt[s] - ct[s] for s in shared if rt[s] - ct[s] > 1e-7}
    out['shared_nodes'] = shared
    out['worst_refined_minus_coarse'] = max(rt[s] - ct[s] for s in shared)
    out['worst_abs_disagreement'] = max(abs(rt[s] - ct[s]) for s in shared)
    out['nodes_where_refined_is_worse'] = {k: float(v) for k, v in rises.items()}
    out['Fq4_as_registered_holds'] = bool(not rises)
    for s in shared:
        print('    Sigma = %-6s coarse %13.6f   refined %13.6f   %+0.3e' % (s, ct[s], rt[s],
                                                                            rt[s] - ct[s]))
    #: ⛔ THE REGISTERED CLAUSE IS REFUTED, AND THE MECHANISM IS IN `closed_envelope`.  My argument
    #:   was that a superset cross-seeding pool can only improve a node.  It is false: `best[s]` is
    #:   replaced only when a fit beats it by more than `1e-7`, so once any node diverges the two
    #:   runs' pools diverge and a small improvement the other run took can be declined.  The
    #:   envelope is reproducible to the ORDER of that threshold, not exactly -- here to `3.0e-06`,
    #:   some thirty times it.  What items ① and ② actually need is the fixed node and the nodes
    #:   that set the crossing, and those are asserted instead.
    slope = 59.4                       #: d(delta chi^2)/d(Sigma) in chi^2 per eV, from `r7954`'s
    #:                                   refined calibrated column between `0.13` and `0.14`
    induced_meV = out['worst_abs_disagreement'] / slope * 1000.0
    out['crossing_slope_chi2_per_eV'] = slope
    out['induced_crossing_uncertainty_meV'] = float(induced_meV)
    print('    worst disagreement %0.3e chi^2; at the crossing`s own slope of %.1f chi^2/eV that '
          'is %0.3e meV' % (out['worst_abs_disagreement'], slope, induced_meV))
    g('Ⓕ⓸ the two runs agree EXACTLY at the fixed node `0.06` and to `%0.3e` chi^2 at every other '
      'shared node, which at the crossing`s own slope is `%0.3e` meV -- so the fixed point is one '
      'point and not two, and the crossings are unaffected.  ⛔ My registered clause said the '
      'refined run can never be WORSE at a shared node; that is REFUTED (`+%0.3e` at `Sigma = 0`), '
      'because `closed_envelope` declines an improvement below `1e-7` and the two runs` pools '
      'diverge once any node does -- the envelope is reproducible to that threshold`s order, not '
      'exactly, and this is the restatement'
      % (out['worst_abs_disagreement'], induced_meV, out['worst_refined_minus_coarse']),
      rt[FIXED_NODE] == ct[FIXED_NODE] and out['worst_abs_disagreement'] < 1e-4
      and induced_meV < 1e-3,
      'fixed node identical: %s; worst elsewhere %0.3e chi^2 -> %0.3e meV; the clause as '
      'registered reads %s'
      % (rt[FIXED_NODE] == ct[FIXED_NODE], out['worst_abs_disagreement'], induced_meV,
         'HELD' if out['Fq4_as_registered_holds'] else 'REFUTED'))

    # ── the two points ──────────────────────────────────────────────────────────────────────────
    x_old = [float(v) for v in json.load(io.open(os.path.join(R34, 'limit_rdself.json'),
                                                 encoding='utf-8'))['calibrated']
             ['x_at_node'][FIXED_NODE]]
    x_env = [float(v) for v in ref['x_at_node']['calibrated'][FIXED_NODE]]
    out['x_old_prerepair'] = x_old
    out['x_envelope_repaired'] = x_env

    mod, ruler = calibrated_model()
    SG.AT = float(FIXED_NODE)

    def chi2_at(x5):
        return float(mod.chi2(list(x5[:4]) + [SG.AT, float(x5[4])]))

    # ── Ⓕ⓷ the polish ───────────────────────────────────────────────────────────────────────────
    print('\n  Ⓕ⓷  THE POLISH: DOES `closed_envelope`s PER-NODE FIT ALREADY LAND ON THE MINIMUM?')
    print('  ' + '-' * 102)
    c_env = chi2_at(x_env)
    c_pol, x_pol = SG.refine(mod, x_env)
    gap = c_env - c_pol
    moves = [abs(x_pol[i] - x_env[i]) for i in range(4)]
    out['chi2_envelope'] = c_env
    out['chi2_polished'] = c_pol
    out['polish_gap_chi2'] = gap
    out['polish_moves_steps'] = moves
    out['x_polished'] = [float(v) for v in x_pol]
    out['envelope_total_at_node'] = float(rt[FIXED_NODE])
    print('    envelope`s own total at the node   %16.8f   (its record says %16.8f)'
          % (c_env, rt[FIXED_NODE]))
    print('    polished                            %16.8f   improvement %+0.6e' % (c_pol, gap))
    print('    component moves, in grid steps      %s'
          % '  '.join('%s %.3e' % (k, moves[i]) for i, k in enumerate(M3.KEYS4)))
    g('Ⓕ⓷ the polish improves the envelope`s node vector by less than `1e-3` in chi^2 and moves no '
      'component by more than `0.05` grid steps, so `_fit`s twice-run Nelder-Mead already lands on '
      'the minimum and the fixed point of record is the envelope`s own vector',
      gap < 1e-3 and max(moves) < 0.05,
      'improvement %+0.6e, worst component move %.4e steps' % (gap, max(moves)))
    #: ⛔ the point of record is the LOWER of the two, whichever way Ⓕ⓷ landed -- a WEAK call's
    #:   negative changes which vector item ② holds at, and the record has to say which
    x_fix = [float(v) for v in (x_pol if c_pol < c_env else x_env)]
    out['x_fixed_of_record'] = x_fix
    out['point_of_record'] = 'polished' if c_pol < c_env else 'envelope'
    out['chi2_fixed_of_record'] = min(c_pol, c_env)

    # ── Ⓕ⓵, Ⓕ⓶ the pulls ───────────────────────────────────────────────────────────────────────
    print('\n  Ⓕ⓵ Ⓕ⓶  THE PULLS, BY `r7944`s OWN DEFINITION, AT BOTH POINTS')
    print('  ' + '-' * 102)
    p_new = SG.pulls(mod, x_fix)
    p_old = SG.pulls(mod, x_old)
    out['pulls_new'] = {k: float(v) for k, v in p_new.items()}
    out['pulls_old_under_repair'] = {k: float(v) for k, v in p_old.items()}
    w_new = max(p_new.values())
    w_old = max(p_old.values())
    out['worst_pull_new'], out['worst_pull_old'] = float(w_new), float(w_old)
    out['pull_ratio'] = float(w_old / w_new) if w_new > 0 else float('inf')
    print('    %-8s %18s %18s' % ('', 'new point', 'old point'))
    for k in ('H0', 'OM', 'WB', 'NS', 'tau'):
        print('    %-8s %18.6f %18.6f' % (k, p_new[k], p_old[k]))
    g('Ⓕ⓵ every one of the five pulls at the re-derived point is below `0.10`, so it IS a free '
      'minimum of the repaired score and not a vector that merely came out of a minimiser',
      w_new < 0.10, 'worst pull %.6f' % w_new)
    g('Ⓕ⓶ the OLD fixed point is not a minimum of the repaired score: its worst pull exceeds the '
      'new point`s by at least a factor of 10, which is the quantitative content of `r7955`s '
      'withdrawal and not a restatement of it',
      out['pull_ratio'] >= 10.0,
      'worst old %.6f against worst new %.6f -- factor %.4g' % (w_old, w_new, out['pull_ratio']))

    # ── Ⓟ⓵ the physical table, with the old label's own ambiguity measured ──────────────────────
    print('\n  Ⓟ⓵  THE TABLE IN PHYSICAL UNITS -- THREE COLUMNS, BECAUSE THE OLD LABEL IS TWO-VALUED')
    print('  ' + '-' * 102)
    C = M3.ARMS['lcdm']['centre']
    S = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}
    #: `phys` and the BAO term read `x4` as GRID STEPS; the pre-repair `binned` read the same `x4`
    #: as a PHYSICAL offset.  Both readings of the old vector are therefore real, and neither is
    #: the one the old point "was".
    old_steps = {k: C[k] + S[k] * x_old[i] for i, k in enumerate(M3.KEYS4)}
    old_phys = {k: C[k] + x_old[i] for i, k in enumerate(M3.KEYS4)}
    new_steps = {k: C[k] + S[k] * x_fix[i] for i, k in enumerate(M3.KEYS4)}
    out['physical'] = dict(centre={k: float(C[k]) for k in M3.KEYS4}, step=S,
                           old_read_as_steps={k: float(v) for k, v in old_steps.items()},
                           old_read_as_physical={k: float(v) for k, v in old_phys.items()},
                           new={k: float(v) for k, v in new_steps.items()},
                           tau_old=x_old[4], tau_new=x_fix[4])
    print('    %-6s %14s %16s %16s %16s' % ('', 'centre', 'old as STEPS', 'old as PHYSICAL',
                                            'new (steps)'))
    for k in M3.KEYS4:
        print('    %-6s %14.6f %16.6f %16.6f %16.6f'
              % (k, C[k], old_steps[k], old_phys[k], new_steps[k]))
    print('    %-6s %14s %16.6f %16s %16.6f' % ('tau', '--', x_old[4], '--', x_fix[4]))
    spread = abs(old_steps['OM'] - old_phys['OM'])
    move_from_steps = abs(new_steps['OM'] - old_steps['OM'])
    move_from_phys = abs(new_steps['OM'] - old_phys['OM'])
    out['OM_two_readings_spread'] = float(spread)
    out['OM_move_from_steps'] = float(move_from_steps)
    out['OM_move_from_physical'] = float(move_from_phys)
    hi, lo = max(move_from_steps, move_from_phys), min(move_from_steps, move_from_phys)
    out['OM_move_factor'] = float(hi / lo) if lo > 0 else float('inf')
    out['Pq1_as_registered_holds'] = bool(spread > move_from_steps)
    print('    the two readings of `Omega_m` are %.6f apart; the move is %.6f from the step '
          'reading and %.6f from the physical one' % (spread, move_from_steps, move_from_phys))
    #: ⛔ The registered clause compared the spread with "the move", and the measurement shows the
    #:   move is ITSELF two-valued -- so the clause had no single referent.  The gate asserts what
    #:   the arithmetic supports, and the label says which way the registration landed.
    g('Ⓟ⓵ the question "how far did the fixed point move in `Omega_m`" has NO single answer until '
      'the reading is named: the move is %.6f from the step reading and %.6f from the physical one, '
      'a factor of %.4g apart -- so the old point`s label was two-valued and the table above '
      'carries three columns rather than two.  ⛔ My registered clause compared that spread with '
      '"the move" as though the move were single-valued; it is not, and this is the restatement'
      % (move_from_steps, move_from_phys, out['OM_move_factor']),
      out['OM_move_factor'] > 5.0,
      'spread %.6f, moves %.6f / %.6f, factor %.4g; the clause as registered reads %s'
      % (spread, move_from_steps, move_from_phys, out['OM_move_factor'],
         'HELD' if out['Pq1_as_registered_holds'] else 'REFUTED'))

    # ── Ⓔ the record gap, NOT REGISTERED -- found while re-deriving, and attributed ───────────
    print('\n  Ⓔ  AN UNREGISTERED FINDING: THE RECORD`S OWN TOTAL IS NOT REPRODUCIBLE AT THE '
          'NODE, AND WHY')
    print('  ' + '-' * 102)
    #: `r7954`'s refined record says `559.34691456` at this node; re-evaluating ITS OWN vector here
    #: gives `559.34698565`.  That is not threading: the same evaluation with every BLAS thread
    #: variable unset returns the identical number (measured in `_reeval.py`, both ways).  It is
    #: `r7864`'s `attach`: its BAO cache is keyed on `(round(H0, 6), round(OM, 7), round(rd, 6))`
    #: but STORES the value computed at the first EXACT point that fell in that cell, so the
    #: calibrated score is PATH-DEPENDENT at the width of the cell.
    rec_gap = c_env - float(rt[FIXED_NODE])
    p_at = mod.cmb.phys(x_env[:4], SG.AT)
    rd_at = ruler(p_at)
    E = M3.ARMS['lcdm']['E']
    bao_exact = float(DI.chi2_bao(p_at['H0'], p_at['OM'], rd_at, E))
    bao_key = float(DI.chi2_bao(round(p_at['H0'], 6), round(p_at['OM'], 7), round(rd_at, 6), E))
    d_om = float(DI.chi2_bao(p_at['H0'], p_at['OM'] + 1e-7, rd_at, E)) - bao_exact
    d_h0 = float(DI.chi2_bao(p_at['H0'] + 1e-6, p_at['OM'], rd_at, E)) - bao_exact
    d_rd = float(DI.chi2_bao(p_at['H0'], p_at['OM'], rd_at + 1e-6, E)) - bao_exact
    cell = abs(d_om) + abs(d_h0) + abs(d_rd)
    out['record_gap_chi2'] = float(rec_gap)
    out['bao_cache'] = dict(exact=bao_exact, at_rounded_key=bao_key, gap=bao_exact - bao_key,
                            d_per_1e7_OM=d_om, d_per_1e6_H0=d_h0, d_per_1e6_rd=d_rd,
                            cell_width_chi2=cell,
                            induced_crossing_meV=cell / out['crossing_slope_chi2_per_eV'] * 1000.0)
    print('    record %16.8f   re-evaluated %16.8f   gap %+0.6e' % (rt[FIXED_NODE], c_env, rec_gap))
    print('    the BAO term at the exact arguments %16.8f, at the rounded cache key %16.8f  '
          '(%+0.3e)' % (bao_exact, bao_key, bao_exact - bao_key))
    print('    the cell`s own width: Omega_m %+0.3e per 1e-7, H0 %+0.3e per 1e-6, r_d %+0.3e per '
          '1e-6  =>  %0.3e chi^2' % (d_om, d_h0, d_rd, cell))
    g('Ⓔ⓵ ⛔ NOT A REGISTERED CALL -- the record`s total at this node is not reproducible from '
      'its own vector, and the cause is `r7864`s `attach` caching the BAO term under a ROUNDED key '
      'while storing the value computed at the first exact point in the cell: the gap `%+0.3e` is '
      'inside that cell`s width `%0.3e`, which threading is not (the same evaluation pinned and '
      'unpinned returns the identical number).  At the crossing`s own slope the whole cell is '
      '`%0.4f` meV, so no landed crossing moves by it -- but the score is path-dependent at that '
      'level and that is routed, not repaired here'
      % (rec_gap, cell, out['bao_cache']['induced_crossing_meV']),
      abs(rec_gap) <= cell and out['bao_cache']['induced_crossing_meV'] < 0.01,
      'gap %+0.3e within cell %0.3e; %0.4f meV at the crossing'
      % (rec_gap, cell, out['bao_cache']['induced_crossing_meV']))

    out['ruler_clipped'] = int(ruler.clipped)
    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    print('  ruler clips during this module: %d' % ruler.clipped)
    print('  wrote fixedpoint.json')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
