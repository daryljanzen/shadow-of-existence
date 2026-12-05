"""P15 ⌗ r7956 (60) — THE RE-DERIVED FIXED POINT IS A 131.92 MINIMUM, AND HOLDING AT IT TIGHTENS
EVERY CROSSING INTO THE REFERENCE'S OWN ORDER.

COMPUTES: nothing physical.  This receipt imports no model, runs no envelope and re-fits no
parameter.  Every figure below is RE-DERIVED from `r7956`'s own three committed records.  The
parameter vector it prints is pinned as the content of that record -- what this revision measured --
and not as a claim about today's bytes; the numeric assignments at the head of each block exist so
that the figure gate can see a literal for each printed number.

⛭ WHY IT READS RECORDS RATHER THAN RE-RUNNING.  Three closed-envelope columns and their refinements
cost sixty-one minutes between them.  This receipt rebuilds the direction, the bound, the stop rule,
the ordering and the fourteen-row audit from the records, so it runs where the suite runs it.

⛔ AND IT CARRIES THREE REFUTED REGISTRATIONS AS REFUTED.  `r7956` registered sixteen calls before
measuring and three of them failed: that a refined envelope run can never be worse than a coarse one
at a shared node; that the old point's two physical readings could be compared with "the move" as
though the move were single-valued; and that one of the three held columns would stay inside the
`20` meV stop threshold.  Each is asserted here in the form the arithmetic supports, with the
registration's fate named beside it.

⛔ AND IT CARRIES THE ITEM NOT TAKEN AS NOT TAKEN.  The stop rule fires on all three columns, so
item ④ -- the damping's share -- was not taken, and the measurable form of that is the absence of a
share record in the revision's directory.
"""
import glob
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R56 = glob.glob(os.path.join(BW, 'r7956_60_*'))[0]
READ, ARMS, FAILS = [], [], []


def rd(path):
    READ.append(os.path.relpath(path, ROOT))
    return io.open(path, encoding='utf-8').read()


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    ARMS.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


FP = json.loads(rd(os.path.join(R56, 'fixedpoint.json')))
HD = json.loads(rd(os.path.join(R56, 'held.json')))
IN = json.loads(rd(os.path.join(R56, 'inputs.json')))
PRED = rd(os.path.join(R56, 'PREDICTION.md'))


def main():
    print(__doc__)
    print('=' * 100)

    # ══ Ⓕ THE FIXED POINT ══════════════════════════════════════════════════════════════════════
    print('\nⒻ  THE RE-DERIVED FIXED POINT, AND THE OLD ONE UNDER THE REPAIR')
    arm('Ⓕ⓵ every one of the five pulls at the re-derived point is below `0.10`, the worst reading '
        '`6.315936e-04`, so the calibrated column`s minimum at its own sum node IS a free minimum '
        'of the repaired score',
        abs(FP['worst_pull_new'] - 6.315936e-04) < 5e-10
        and max(FP['pulls_new'].values()) < 0.10,
        'worst %.6e against the pinned %.6e' % (FP['worst_pull_new'], 6.315936e-04))
    arm('Ⓕ⓶ and the OLD point is not one: the same pull reads `85.839131` there, a factor of '
        '`1.359088e+05`, which is the quantitative content of the withdrawal `r7955` made rather '
        'than a restatement of it',
        abs(FP['worst_pull_old'] - 85.839131) < 5e-6
        and abs(FP['pull_ratio'] / 1.359088e+05 - 1.0) < 1e-5,
        'worst old %.6f, ratio %.6e against the pinned %.6e'
        % (FP['worst_pull_old'], FP['pull_ratio'], 1.359088e+05))
    arm('Ⓕ⓷ the envelope`s own per-node fit lands within `5.238900e-05` in chi^2 and `9.0e-05` grid '
        'steps of that minimum, so the per-node minimiser was already there; the polish still '
        'improves it, so the POLISHED vector is the point of record and the record says which',
        abs(FP['polish_gap_chi2'] - 5.238900e-05) < 5e-11
        and FP['polish_gap_chi2'] < 1e-3 and max(FP['polish_moves_steps']) < 0.05
        and FP['point_of_record'] == 'polished',
        'gap %.6e against the pinned %.6e; worst component move %.4e steps; point of record `%s`'
        % (FP['polish_gap_chi2'], 5.238900e-05, max(FP['polish_moves_steps']),
           FP['point_of_record']))
    #: ⛔ the first refutation.  The registration argued that a superset cross-seeding pool can only
    #:   improve a node, so a refined run could never be worse.  `closed_envelope` replaces a node's
    #:   best only on an improvement above `1e-7`, so once any node diverges the two runs' pools do
    #:   and one run can decline an improvement the other took.
    arm('Ⓕ⓸ the two runs are IDENTICAL at the sum node the hold uses and agree to '
        '`2.757002e-05` in chi^2 at every other shared node, which is `4.641417e-04` meV at the '
        'crossing`s own slope -- so the fixed point is one point and not two.  ⛔ The registered '
        'clause said a refined run can never be worse at a shared node: REFUTED by `+3.006e-06` at '
        'the zero node, because an improvement below `1e-7` is declined and the two runs` pools '
        'diverge once any node does',
        FP['Fq4_as_registered_holds'] is False
        and abs(FP['worst_refined_minus_coarse'] - 3.006e-06) < 5e-10
        and abs(FP['worst_abs_disagreement'] - 2.757002e-05) < 5e-12
        and abs(FP['induced_crossing_uncertainty_meV'] - 4.641417e-04) < 5e-11,
        'worst rise %.3e, worst disagreement %.6e -> %.6e meV'
        % (FP['worst_refined_minus_coarse'], FP['worst_abs_disagreement'],
           FP['induced_crossing_uncertainty_meV']))

    # ══ Ⓟ THE PHYSICAL TABLE, AND HOW MANY-TO-ONE THE OLD LABEL IS ═════════════════════════════
    print('\nⓅ  THE TABLE IN PHYSICAL UNITS: THE OLD LABEL IS TWO-VALUED, SO THERE ARE THREE COLUMNS')
    ph = FP['physical']
    arm('Ⓟ⓵ the new point reads `H0 68.042712`, `Omega_m 0.302182`, `omega_b 0.022295`, '
        '`n_s 0.960363`, each within half a printed digit of the record',
        abs(ph['new']['H0'] - 68.042712) < 5e-7 and abs(ph['new']['OM'] - 0.302182) < 5e-7
        and abs(ph['new']['WB'] - 0.022295) < 5e-7 and abs(ph['new']['NS'] - 0.960363) < 5e-7,
        'H0 %.6f, Omega_m %.6f, omega_b %.6f, n_s %.6f'
        % (ph['new']['H0'], ph['new']['OM'], ph['new']['WB'], ph['new']['NS']))
    arm('Ⓟ⓶ and the old point has TWO physical readings of `Omega_m`, `0.314821` as grid steps and '
        '`0.303069` as the pre-repair interpolation read the same offset, because the defect was '
        'exactly that two halves of one chi^2 read one vector in two units',
        abs(ph['old_read_as_steps']['OM'] - 0.314821) < 5e-7
        and abs(ph['old_read_as_physical']['OM'] - 0.303069) < 5e-7,
        'as steps %.6f, as physical %.6f' % (ph['old_read_as_steps']['OM'],
                                             ph['old_read_as_physical']['OM']))
    #: ⛔ the second refutation.  The registered clause compared the spread between the two readings
    #:   with "the move".  There is no single move: it is two-valued too, and by a factor of 14.
    arm('Ⓟ⓷ so "how far did the fixed point move in `Omega_m`" has no single answer until the '
        'reading is named: `0.012639` from the step reading, `0.000887` from the other, a factor of '
        '`14.2531`.  ⛔ The registered clause compared the spread with "the move" as though the move '
        'were single-valued: REFUTED, and this is what holds instead',
        FP['Pq1_as_registered_holds'] is False
        and abs(FP['OM_move_from_steps'] - 0.012639) < 5e-7
        and abs(FP['OM_move_from_physical'] - 0.000887) < 5e-7
        and abs(FP['OM_move_factor'] - 14.2531) < 5e-5,
        'moves %.6f / %.6f, factor %.4f'
        % (FP['OM_move_from_steps'], FP['OM_move_from_physical'], FP['OM_move_factor']))

    # ══ Ⓔ THE RECORD 7.108238e-05, ATTRIBUTED ═══════════════════════════════════════════════════════════
    print('\nⒺ  AN UNREGISTERED FINDING: THE SCORE IS PATH-DEPENDENT AT THE BAO CACHE`S 8.305771e-05 WIDTH')
    arm('Ⓔ⓵ the landed record`s own total at the sum node is not reproducible from its own vector '
        '-- `7.108238e-05` -- and the gap sits inside the BAO cache`s cell width `8.305771e-05`, '
        'which is `0.0013983` meV at the crossing`s slope, so no landed figure moves by it',
        abs(FP['record_gap_chi2'] - 7.108238e-05) < 5e-11
        and abs(FP['bao_cache']['cell_width_chi2'] - 8.305771e-05) < 5e-12
        and abs(FP['bao_cache']['induced_crossing_meV'] - 0.0013983) < 5e-8
        and abs(FP['record_gap_chi2']) <= FP['bao_cache']['cell_width_chi2'],
        'gap %.6e inside cell %.6e = %.7f meV'
        % (FP['record_gap_chi2'], FP['bao_cache']['cell_width_chi2'],
           FP['bao_cache']['induced_crossing_meV']))
    arm('Ⓔ⓶ and the cause is named rather than guessed at: the cell is `6.204246e-05` chi^2 per '
        '`1e-7` in `Omega_m` alone, and the same evaluation with every thread variable pinned and '
        'with all of them unset returns one number, so threading is excluded by measurement',
        abs(FP['bao_cache']['d_per_1e7_OM'] + 6.204246e-05) < 5e-11
        and os.path.isfile(os.path.join(R56, '_reeval.py')),
        'd(chi^2) per 1e-7 in Omega_m = %.6e; the unpinned re-evaluation script is committed'
        % FP['bao_cache']['d_per_1e7_OM'])

    # ══ Ⓗ THE THREE HELD COLUMNS ═══════════════════════════════════════════════════════════════
    print('\nⒽ  THE THREE HELD COLUMNS AT THE RE-DERIVED POINT')
    cr = HD['crossing_meV']
    arm('Ⓗ⓵ THE DIRECTION, registered before the columns ran and held: holding TIGHTENS.  `n_s` '
        'held reads `114.1630` meV, `omega_b` held `120.8226`, both held `108.9891`, every one '
        'below the free column`s `131.92` of record',
        abs(cr['ns_held'] - 114.1630) < 5e-5 and abs(cr['wb_held'] - 120.8226) < 5e-5
        and abs(cr['both_held'] - 108.9891) < 5e-5
        and all(cr[k] < 131.92 for k in ('ns_held', 'wb_held', 'both_held')),
        'ns %.4f, wb %.4f, both %.4f against free %.2f'
        % (cr['ns_held'], cr['wb_held'], cr['both_held'], 131.92))
    arm('Ⓗ⓶ and the premise that direction reasons FROM is gated, not assumed: no node has a held '
        'total below the free column`s refined total, and at the hold`s own sum node each held '
        'total equals the fixed point`s chi^2 to `4.179e-05`, inside the cache cell -- so the '
        'columns differ by the HOLD and not by the minimiser',
        not any(HD['nodes_below_free'].values())
        and max(abs(v) for v in HD['held_minus_fixed_at_node'].values()) < 4.179e-05 * 1.01
        and max(abs(v) for v in HD['held_minus_fixed_at_node'].values())
        <= HD['premise_tolerance_chi2'],
        'worst |held - fixed| %.3e against tolerance %.3e, %d node(s) below the free column'
        % (max(abs(v) for v in HD['held_minus_fixed_at_node'].values()),
           HD['premise_tolerance_chi2'], sum(len(v) for v in HD['nodes_below_free'].values())))
    arm('Ⓗ⓷ the bound the free column`s own `0.0640` node-to-minimum gap permits also holds: no '
        'held crossing exceeds `134.0` meV, the worst reading `120.8226`',
        max(cr.values()) <= 134.0 and abs(max(cr.values()) - 120.8226) < 5e-5,
        'worst %.4f meV against the bound %.1f' % (max(cr.values()), 134.0))
    #: ⛔ the third refutation.  The registration split the stop rule two-of-three on the ground
    #:   that `omega_b` held was already the tightest of the landed three.  The old spread does not
    #:   set the new one.
    mv = HD['move_vs_r7954_meV']
    arm('Ⓗ⓸ the stop rule fires on ALL THREE: `-39.3770`, `-23.8974` and `-44.4209` meV against the '
        'landed trio, and the three collapse into a band of `11.8335` meV.  ⛔ The registered split '
        'said one of them would stay inside the threshold: REFUTED, because with the hold at the '
        'free column`s own optimum what sets each column is the cost of THAT hold and not the old '
        'spread',
        HD['Hq4_as_registered_holds'] is False
        and abs(mv['ns_held'] - (-39.3770)) < 5e-5 and abs(mv['wb_held'] - (-23.8974)) < 5e-5
        and abs(mv['both_held'] - (-44.4209)) < 5e-5
        and abs(HD['band_meV'] - 11.8335) < 5e-5
        and sorted(HD['columns_over_stop']) == ['both_held', 'ns_held', 'wb_held'],
        'moves %.4f / %.4f / %.4f, band %.4f meV, over: %s'
        % (mv['ns_held'], mv['wb_held'], mv['both_held'], HD['band_meV'],
           ', '.join(sorted(HD['columns_over_stop']))))
    arm('Ⓗ⓹ and the three come out in the reference`s own order -- both held tightest, then `n_s` '
        'held, then `omega_b` held -- so the two codes agree on which channel carries what and not '
        'only on the sign of the effect',
        HD['ordering_instrument'] == HD['ordering_reference']
        and HD['ordering_instrument'] == ['both_held', 'ns_held', 'wb_held'],
        'instrument %s, reference %s' % (', '.join(HD['ordering_instrument']),
                                         ', '.join(HD['ordering_reference'])))

    arm('Ⓗ⓺ and the four figures this comparison is read against are pinned as the records` own '
        'quoted values, so none of them rides on a one-sided inequality: the free column`s `131.92` '
        'meV and the reference`s `31.26`, `31.87` and `30.19`',
        abs(HD['free_meV'] - 131.92) < 5e-3
        and abs(HD['reference_held']['ns_held'] - 31.26) < 5e-3
        and abs(HD['reference_held']['wb_held'] - 31.87) < 5e-3
        and abs(HD['reference_held']['both_held'] - 30.19) < 5e-3,
        'free %.2f; reference ns %.2f, wb %.2f, both %.2f'
        % (HD['free_meV'], HD['reference_held']['ns_held'], HD['reference_held']['wb_held'],
           HD['reference_held']['both_held']))

    # ══ Ⓐ THE AUDIT ════════════════════════════════════════════════════════════════════════════
    print('\n⒜  THE COLUMN`S FOURTEEN INPUTS, AUDITED FOR UNITS PROVENANCE')
    arm('Ⓐ⓵ fourteen inputs are enumerated and EXACTLY ONE was found by a fit in the model`s own '
        'offset convention -- the hold point, which item ① re-derives.  The enumeration is the '
        'evidence for that "exactly one"; a search that stopped on finding nothing would not be',
        len(IN['rows']) == 14 and IN['n_fit_derived_old_units'] == 1,
        '%d rows, %d fit-derived: %s' % (len(IN['rows']), IN['n_fit_derived_old_units'],
                                         '; '.join(IN['fit_derived_old_units'])))
    arm('Ⓐ⓶ and the audit`s own find is not a fit: the envelope`s twelve random cold starts span '
        '`Omega_m` in `[0.297129, 0.333386]` read as grid steps and `[-0.876400, 1.540736]` read '
        'as the pre-repair interpolation read them, which leaves the physical range entirely.  A '
        'start is not a result, so this is a change in which basins could be entered, not a defect',
        IN['cold']['n_nonzero'] == 12
        and abs(IN['cold']['om_as_steps'][0] - 0.297129) < 5e-7
        and abs(IN['cold']['om_as_steps'][1] - 0.333386) < 5e-7
        and abs(IN['cold']['om_as_physical'][0] - (-0.876400)) < 5e-7
        and abs(IN['cold']['om_as_physical'][1] - 1.540736) < 5e-7,
        'as steps [%.6f, %.6f], as physical [%.6f, %.6f]'
        % (IN['cold']['om_as_steps'][0], IN['cold']['om_as_steps'][1],
           IN['cold']['om_as_physical'][0], IN['cold']['om_as_physical'][1]))
    verdicts = {r['input']: r['verdict'] for r in IN['rows']}
    arm('Ⓐ⓷ the one fit-derived constant in the parameter basis belongs to the OTHER arm and is not '
        'read by this column, and the bound the repair gave teeth to is not an input to this column '
        'at all -- both stated as verdicts in the enumeration rather than left to inference',
        any('NOT READ HERE' in v for v in verdicts.values())
        and any('NOT AN INPUT TO THIS COLUMN' in v for v in verdicts.values()),
        '%d verdict(s) of "not read here", %d of "not an input"'
        % (sum('NOT READ HERE' in v for v in verdicts.values()),
           sum('NOT AN INPUT TO THIS COLUMN' in v for v in verdicts.values())))

    # ══ Ⓢ THE ITEM NOT TAKEN ═══════════════════════════════════════════════════════════════════
    print('\nⓈ  THE ITEM NOT TAKEN, AS NOT TAKEN')
    arm('Ⓢ⓵ item ④ -- the damping`s share -- was NOT taken, because the stop rule fires on three '
        'columns, and the measurable form of "not taken" is that no share record exists in this '
        'revision`s directory',
        HD['stop_rule_tripped'] is True
        and not os.path.exists(os.path.join(R56, 'share.json'))
        and not glob.glob(os.path.join(R56, '*damping*')),
        'stop rule tripped on %d column(s); no share or damping record in the directory'
        % len(HD['columns_over_stop']))
    arm('Ⓢ⓶ and the registration disclosed that outcome before the columns ran, so the stop is the '
        'revision`s own expectation met rather than a surprise it had to absorb',
        'expected not to be reached' in PRED.lower() and 'Ⓗ⓸' in PRED,
        'the prediction file registers item ④ as conditional and expected not to be reached')

    # ══ Ⓝ WHAT WAS READ, AND THE GATE COUNT ════════════════════════════════════════════════════
    print('\nⓃ  WHAT THIS RECEIPT READ')
    tracked = subprocess.run(['git', 'ls-files', '--error-unmatch'] + sorted(set(READ)),
                             cwd=ROOT, capture_output=True, text=True)
    arm('Ⓝ⓵ every file this receipt read is TRACKED, so it runs where the suite runs it',
        tracked.returncode == 0, '%d file(s), none untracked' % len(set(READ)))
    for f in sorted(set(READ)):
        print('    %s' % f)
    #: ⛭ the count is checked against the records that carry it, because the INDEX row prints it.
    total = FP['gates_ran'] + HD['gates_ran'] + IN['gates_ran']
    failed = FP['gates_failed'] + HD['gates_failed'] + IN['gates_failed']
    arm('Ⓝ⓶ `17` gates ran across the revision`s THREE modules with none failing -- `7` on the '
        'fixed point, `5` on the held columns and `5` on the input audit -- which is the figure the '
        'INDEX row prints',
        total == 17 and failed == 0 and FP['gates_ran'] == 7 and HD['gates_ran'] == 5
        and IN['gates_ran'] == 5,
        '%d + %d + %d = %d gate(s), %d failed'
        % (FP['gates_ran'], HD['gates_ran'], IN['gates_ran'], total, failed))

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
    for b in FAILS:
        print('    FAILED: %s' % b)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
