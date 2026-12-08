"""P15 ⌗ r7966 (60) — THE LENSING OPERATOR MADE LIVE AT EVERY NODE AND EVERY DIRECTION, THE
ANTI-ALIGNMENT REPAIRED, AND THE LIMIT LOOSENING ON ALL EIGHT COLUMNS.

COMPUTES: nothing physical.  This receipt imports no model, forms no operator, spends no solve and
re-fits no parameter.  Every figure below is RE-DERIVED from `r7966`'s own committed records; the
numeric literals exist so the figure gate can see one for each printed number, and each is written
INLINE in its own two-sided comparison, because a module-level name is not a literal the gate can
see and a one-sided inequality is not a pin.

⛭ WHY IT READS RECORDS.  The fifteen potential extensions behind item ① cost about `450` s each, and
the four limit columns behind item ③ cost `1906`, `3384`, `3` and `3342` s.  This receipt rebuilds the
build's gates, the operator's shape, the alignment and all eight crossings from the records, so it
runs where the suite runs it.

⛭⛭ ** WHAT IT ASSERTS. **  Three things the revision established, and three it refuted.
  ⒜ The operator is LIVE at all sixteen `lcdm` points and byte-identical with the switch off,
    measured in two worktrees rather than read off the diff; the reference-node reproduction, which
    was the registered STOP, lands at exactly `0.0`.
  ⒝ The anti-alignment is GONE: the tail `Omega_m` cosine between the two codes' lensing parts goes
    `-0.589961789` to `+0.992958768`, and the lowest of four live cosines is that same number.
  ⒞ All eight crossings LOOSEN, and the `Omega_m` sign in the Gauss-Newton row survives.

⛔ AND THE THREE REFUTATIONS ARE ASSERTED AS REFUTATIONS, because two of them are worth more than
their fates.
  ⒟ `Ⓛ⓶`: one grid step moves the live operator MORE than one whole sum node does, not less -- `H0`
    by `16.07` times -- so the operator's parameter dependence is the larger part of its behaviour
    and not a correction on top of its sum dependence.
  ⒠ `Ⓐ⓶`: the share does not fall, and the reading the call named has a numerator the operator
    CANNOT move -- measured unmoved to exactly `0.0` relative -- so the mechanism registered for the
    fall shrinks only its denominator and therefore RAISES it.  The reading that does answer the
    question falls to `0.3105` of its frozen value.
  ⒡ `r7956`'s `Ⓗ⓸` split and `r7954`'s `Ⓡ⓸` direction are NOT adjudicated here: they are those
    revisions' calls on those revisions' registrations.  `r7966`'s own calls live in `r7966`'s own
    four verdict records, and this receipt asserts THAT as a property of the records.
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R66 = glob.glob(os.path.join(BW, 'r7966_60_*'))[0]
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


def J(name):
    return json.loads(rd(os.path.join(R66, name)))


GA = J('gates.json')
AX = J('axis_probe.json')
PB = J('live_probe.json')
OP = J('live_operator.json')
SP = J('live_shape.json')
AV = J('shares_verdict.json')
LV = J('limit_verdict.json')
HD = J('held.json')
FX = J('fixedpoint.json')


def main():
    print(__doc__)
    print('=' * 100)

    # ── Ⓖ  the build's gates ───────────────────────────────────────────────────────────────────
    print('\n  Ⓖ  THE BUILD -- THE STOP, THE INERTNESS AND THE TWO IDENTITIES')
    print('  ' + '-' * 98)
    print('    reference-node worst %.1e against a bar of %.0e' % (GA['reference_node_worst'],
                                                                   GA['reference_node_bar']))
    print('    off digests  this tree %s   origin/main %s'
          % (GA['off_digest_this_tree'][:16], GA['off_digest_origin_main'][:16]))
    print('    on digest    %s' % GA['on_digest'][:16])
    arm('Ⓖ⓵ THE STOP: with the switch on, the operator at the reference node IS the kernel on that '
        'node`s own banked spectra and its own potential, to `0.0` against a registered bar of '
        '`1e-10`',
        float(GA['reference_node_worst']) == 0.0
        and abs(float(GA['reference_node_bar']) - 1e-10) < 1e-18,
        'worst %.1e, bar %.0e' % (GA['reference_node_worst'], GA['reference_node_bar']))
    arm('Ⓖ⓶ BYTE-IDENTICAL OFF, measured in two worktrees: the binned rows this tree returns with '
        'the switch unset carry the same digest as `origin/main``s pre-switch model`s, over a '
        '`8`-by-`613` block, and the switch ON moves that digest',
        GA['off_digest_this_tree'] == GA['off_digest_origin_main']
        and GA['on_digest'] != GA['off_digest_this_tree']
        and list(GA['off_shape']) == [8, 613] and GA['one_arg_identical_off'] is True,
        'off %s == %s, on differs, shape %s'
        % (GA['off_digest_this_tree'][:12], GA['off_digest_origin_main'][:12], GA['off_shape']))
    arm('Ⓖ⓹ THE GENERALISED UNITS IDENTITY WITH THE SWITCH ON, which is the gate the corpus`s own '
        'cannot be: at offset zero the two identities coincide, so the shipped gate passed while '
        'every direction`s response was missing.  Worst `6.883383e-15` over the eight pairs',
        abs(float(GA['generalised_units_worst_on']) - 6.883383e-15) < 1e-20,
        '%.6e' % GA['generalised_units_worst_on'])
    arm('Ⓖ⓸ the convention is a number the gate can see: the normalised field lenses by '
        '`0.074337777` and the raw field by `4.412007e-07`, a factor of `1.684897e+05`',
        abs(float(PB['tt_departure_normalised']) - 0.074337777) < 5e-10
        and abs(float(PB['tt_departure_raw']) - 4.412007e-07) < 5e-13
        and abs(float(PB['convention_factor']) - 168489.711150) < 5e-5,
        'normalised %.9f, raw %.6e, factor %.6f'
        % (PB['tt_departure_normalised'], PB['tt_departure_raw'], PB['convention_factor']))
    arm('Ⓖ⓺ and the operator is live at all SIXTEEN `lcdm` points -- the eight sum nodes and the '
        'eight one-step directions -- each formed through the kernel at the inputs` own maximum',
        int(OP['n_tags']) == 16 and len(OP['points']) == 16 and int(OP['lmax']) == 4000,
        '%d point(s), lmax %d' % (OP['n_tags'], OP['lmax']))

    # ── Ⓧ  the axis rule, measured and not chosen ──────────────────────────────────────────────
    print('\n  Ⓧ  THE BANK`S AXIS, AND THE RULE FOR CARRYING IT BACK')
    print('  ' + '-' * 98)
    better = AX['rules'][AX['better_rule']]
    worse = AX['rules']['flat']
    ratio = max(worse.values()) / max(better.values())
    print('    the bank`s axis %d of %d multipoles, l = %d to %d by %d'
          % (AX['bank_axis']['n'], AX['dense_n'], AX['bank_axis']['lo'], AX['bank_axis']['hi'],
             AX['bank_axis']['step']))
    print('    camb_shape worst %.6e   flat worst %.6e   ratio %.0f'
          % (max(better.values()), max(worse.values()), ratio))
    arm('Ⓧ⓵ THE BANK`S AXIS IS NOT A DENSE SPECTRUM: `238` of `4001` multipoles, `l = 100` to '
        '`1996` by `8`, where the kernel reads every one',
        int(AX['bank_axis']['n']) == 238 and int(AX['dense_n']) == 4001
        and int(AX['bank_axis']['lo']) == 100 and int(AX['bank_axis']['hi']) == 1996
        and int(AX['bank_axis']['step']) == 8,
        '%d of %d, %d..%d by %d' % (AX['bank_axis']['n'], AX['dense_n'], AX['bank_axis']['lo'],
                                    AX['bank_axis']['hi'], AX['bank_axis']['step']))
    arm('Ⓧ⓶ the rule is SEPARATED BY MEASUREMENT and not by taste: CAMB`s own shape rescaled to '
        'join reproduces CAMB`s own lensing ratio to `8.039363e-06` on the scored range, which is '
        '`1.094205e-04` of what the operator itself does, while flat continuation is `71386` times '
        'worse',
        abs(float(AX['worst_for_better_rule']) - 8.039363e-06) < 5e-12
        and abs(float(AX['rule_error_over_operator_size']) - 1.094205e-04) < 5e-10
        and abs(ratio - 71386.0) < 1.0 and AX['better_rule'] == 'camb_shape',
        'better %.6e (%.6e of the operator), ratio %.0f'
        % (AX['worst_for_better_rule'], AX['rule_error_over_operator_size'], ratio))

    # ── Ⓛ  the operator's own shape, with one call refuted ─────────────────────────────────────
    print('\n  Ⓛ  THE OPERATOR`S OWN SHAPE -- THREE REGISTERED CALLS, ONE REFUTED')
    print('  ' + '-' * 98)
    L1, L2, L3 = SP['L1'], SP['L2'], SP['L3']
    print('    Ⓛ⓵ worst |live/frozen - 1| %.9f at l = %d' % (L1['pointwise_worst'],
                                                             int(L1['worst_at_l'])))
    for k in ('H0', 'OM', 'WB', 'NS'):
        print('    Ⓛ⓶ %-3s one step moves the operator %8.4f x one sum node`s move'
              % (k, L2['ratio_to_sum'][k]))
    print('    Ⓛ⓷ %d TE sign change(s) located on the scored range; %d point(s) non-finite'
          % (L3['n_crossings'], len(L3['non_finite_anywhere'])))
    arm('Ⓛ⓵ HELD: the live TT operator at the zero node differs from the frozen template`s by '
        '`0.003309941` at worst on the scored range, at `l = 1571`, against the `0.01` registered',
        abs(float(L1['pointwise_worst']) - 0.003309941) < 5e-9
        and int(L1['worst_at_l']) == 1571 and float(L1['pointwise_worst']) < 0.01,
        '%.9f at l = %d' % (L1['pointwise_worst'], int(L1['worst_at_l'])))
    arm('Ⓛ⓶ ⛔ REFUTED, AND THE REFUTATION IS THE FINDING: one grid step moves the live operator '
        'MORE than one whole sum node does, by `16.0746` for `H0`, `8.3537` for `Omega_m` and '
        '`3.1327` for `omega_b`, with only the tilt smaller at `0.6364`.  `0.06` eV enters the '
        'potential only through the growth suppression; `H0` and `Omega_m` move the geometry and '
        'the growth normalisation together',
        abs(float(L2['ratio_to_sum']['H0']) - 16.0746) < 5e-4
        and abs(float(L2['ratio_to_sum']['OM']) - 8.3537) < 5e-4
        and abs(float(L2['ratio_to_sum']['WB']) - 3.1327) < 5e-4
        and abs(float(L2['ratio_to_sum']['NS']) - 0.6364) < 5e-4
        and L2['as_registered_holds'] is False,
        'H0 %.4f, OM %.4f, WB %.4f, NS %.4f; as registered %s'
        % (L2['ratio_to_sum']['H0'], L2['ratio_to_sum']['OM'], L2['ratio_to_sum']['WB'],
           L2['ratio_to_sum']['NS'], L2['as_registered_holds']))
    arm('Ⓛ⓷ HELD, and checked at the loci its own argument names: the quantity is finite for all '
        '`16` points everywhere on the scored range, including at the `10` loci where the bank`s '
        'own unlensed `C_TE` changes sign.  ⌗ *The registration said "three"; that was a '
        'description and the count is measured*',
        int(L3['n_crossings']) == 10 and int(L3['points']) == 16
        and not L3['non_finite_anywhere'] and not L3['non_finite_at_crossings'],
        '%d crossing(s), %d point(s), %d non-finite'
        % (L3['n_crossings'], L3['points'], len(L3['non_finite_anywhere'])))

    # ── Ⓐ  the alignment, and the metric that does not measure what it was used for ────────────
    print('\n  Ⓐ  THE ALIGNMENT -- REPAIRED, AND THE SHARE REFUTED BY ITS OWN REASON')
    print('  ' + '-' * 98)
    for k in sorted(AV['cos']):
        print('    %-28s frozen %+0.9f   live %+0.9f'
              % (k.replace('|', ' '), AV['cos'][k]['frozen'], AV['cos'][k]['live']))
    t = AV['A2']['the damping tail|OM']
    print('    the share %.9f -> %.9f;  its denominator x %.6f;  the template reading x %.4f'
          % (t['potential_frozen'], t['potential_live'], t['denominator_ratio'],
             t['template_ratio']))
    arm('Ⓐ⓵ HELD: the anti-alignment is REPAIRED on all four block-and-parameter pairs -- the tail '
        '`Omega_m` cosine between the two codes` lensing parts goes `-0.589961789` to '
        '`+0.992958768`, the tail `H0` `-0.565458178` to `+0.997073221`, and the two peak pairs '
        'from `+0.072127414` and `+0.088130886` to `+0.995421938` and `+0.995391103`',
        abs(float(AV['cos']['the damping tail|OM']['frozen']) + 0.589961789) < 5e-9
        and abs(float(AV['cos']['the damping tail|OM']['live']) - 0.992958768) < 5e-9
        and abs(float(AV['cos']['the damping tail|H0']['frozen']) + 0.565458178) < 5e-9
        and abs(float(AV['cos']['the damping tail|H0']['live']) - 0.997073221) < 5e-9
        and abs(float(AV['cos']['the acoustic peaks|OM']['frozen']) - 0.072127414) < 5e-9
        and abs(float(AV['cos']['the acoustic peaks|OM']['live']) - 0.995421938) < 5e-9
        and abs(float(AV['cos']['the acoustic peaks|H0']['frozen']) - 0.088130886) < 5e-9
        and abs(float(AV['cos']['the acoustic peaks|H0']['live']) - 0.995391103) < 5e-9
        and AV['A1_as_registered_holds'] is True,
        'worst live %+0.9f' % min(v['live'] for v in AV['cos'].values()))
    arm('Ⓐ⓶ ⛔ REFUTED BY ITS OWN STATED REASON: the share rises `0.680868245` to `1.686377963`, '
        'and the reading the call names has for its numerator the REFERENCE`s lensing response with '
        'the instrument`s set to zero -- unmoved to `0.0` relative across all four pairs -- so the '
        'operator can move only the denominator, which the registered mechanism SHRINKS, to '
        '`0.403746` of its value.  The direction called contradicted the mechanism it was called '
        'from',
        abs(float(t['potential_frozen']) - 0.680868245) < 5e-9
        and abs(float(t['potential_live']) - 1.686377963) < 5e-9
        and abs(float(t['denominator_ratio']) - 0.403746) < 5e-6
        and float(AV['A2_numerator_worst_relative_move']) == 0.0
        and AV['A2_as_registered_holds'] is False,
        'share %.9f, denominator x %.6f, numerator move %.1e'
        % (t['potential_live'], t['denominator_ratio'], AV['A2_numerator_worst_relative_move']))
    arm('Ⓐ⓷ and the reading that DOES answer the question falls on all four pairs: the one whose '
        'numerator is the part the two codes` lensing parts differ by goes `0.739276777` to '
        '`0.229550185` on the tail `Omega_m`, `0.310506` of its frozen value, while the '
        'instrument`s own lensing response goes `0.092581319` to `1.787577123` of the disagreement',
        abs(float(t['template_frozen']) - 0.739276777) < 5e-9
        and abs(float(t['template_live']) - 0.229550185) < 5e-9
        and abs(float(t['template_ratio']) - 0.310506) < 5e-6
        and abs(float(t['instrument_lensing_frozen']) - 0.092581319) < 5e-9
        and abs(float(t['instrument_lensing_live']) - 1.787577123) < 5e-9
        and AV['A2_template_falls_everywhere'] is True,
        'template x %.6f; instrument lensing %.9f -> %.9f'
        % (t['template_ratio'], t['instrument_lensing_frozen'], t['instrument_lensing_live']))

    # ── Ⓡ  the limit: eight columns, one direction, two constructions ──────────────────────────
    print('\n  Ⓡ  THE LIMIT -- EIGHT COLUMNS, ALL ONE WAY, AND TWO CONSTRUCTIONS KEPT APART')
    print('  ' + '-' * 98)
    for k in sorted(LV['moves']):
        m = LV['moves'][k]
        print('    %-40s %11.4f -> %11.4f   %+9.4f'
              % (k.replace('|', '  '), m['frozen'], m['live'], m['move']))
    #: ⛔ EACH SIDE OF EACH FIGURE IS ITS OWN LITERAL COMPARISON, not a table walked by a
    #:   comprehension.  A constant reached through a loop variable is not a literal the figure gate
    #:   can see, and the INDEX row prints all ten of these at two decimals -- which is exactly the
    #:   shape `check_figures_pinned` exists to catch.
    M = LV['moves']
    ok = (abs(float(M['free|calibrated']['frozen']) - 131.919927) < 5e-6
          and abs(float(M['free|calibrated']['live']) - 144.052733) < 5e-6
          and abs(float(M['free|minimised']['frozen']) - 114.099579) < 5e-6
          and abs(float(M['free|minimised']['live']) - 126.680931) < 5e-6
          and abs(float(M['held at the OPTIMUM|ns_held']['frozen']) - 114.16) < 5e-6
          and abs(float(M['held at the OPTIMUM|ns_held']['live']) - 120.035821) < 5e-6
          and abs(float(M['held at the OPTIMUM|wb_held']['frozen']) - 120.82) < 5e-6
          and abs(float(M['held at the OPTIMUM|wb_held']['live']) - 128.154066) < 5e-6
          and abs(float(M['held at the OPTIMUM|both_held']['frozen']) - 108.99) < 5e-6
          and abs(float(M['held at the OPTIMUM|both_held']['live']) - 113.562957) < 5e-6)
    arm('Ⓡ⓵ THE FIVE FIGURES THE ORDER NAMES, each against this run`s own: calibrated `131.919927` '
        'to `144.052733`, minimised `114.099579` to `126.680931`, and the three held at the free '
        'column`s own optimum `114.16` to `120.035821`, `120.82` to `128.154066`, `108.99` to '
        '`113.562957` -- so the calibrated crossing moves `+12.132806` meV against the `1` meV '
        'registered',
        ok and abs(float(LV['calibrated']['move']) - 12.132806) < 5e-6,
        'calibrated move %+0.6f meV' % LV['calibrated']['move'])
    arm('Ⓡ⓶ the `Omega_m` sign in the Gauss-Newton row SURVIVES -- `-0.403788439` to `-0.504763027`, '
        'strengthening rather than weakening -- and no entry of the row flips.  ⌗ *Reported and not '
        'registered: the `H0` entry nearly vanishes, `-0.122030039` to `-0.012955356`, and the '
        'row`s condition falls `415.487371` to `382.507731`*',
        abs(float(LV['gn']['frozen']['OM']) + 0.403788439) < 5e-9
        and abs(float(LV['gn']['live']['OM']) + 0.504763027) < 5e-9
        and abs(float(LV['gn']['frozen']['H0']) + 0.122030039) < 5e-9
        and abs(float(LV['gn']['live']['H0']) + 0.012955356) < 5e-9
        and abs(float(LV['gn']['condition_frozen']) - 415.487371) < 5e-6
        and abs(float(LV['gn']['condition_live']) - 382.507731) < 5e-6
        and all(LV['gn']['signs_same'].values()),
        'OM %+0.9f -> %+0.9f; no flip %s'
        % (LV['gn']['frozen']['OM'], LV['gn']['live']['OM'], all(LV['gn']['signs_same'].values())))
    arm('Ⓡ⓷ THE DIRECTION, on which no expectation was registered: all `8` columns across the three '
        'constructions LOOSEN, worst `+12.581351` meV, and a larger crossing is further from the '
        'reference, whose own free figure is `33.98` meV',
        len(LV['moves']) == 8 and not LV['direction']['tightened']
        and len(LV['direction']['loosened']) == 8
        and abs(float(LV['worst_move_meV']) - 12.581351) < 5e-6
        and abs(float(LV['reference_free_meV']) - 33.98) < 5e-9,
        '%d loosened, %d tightened, worst %+0.6f meV'
        % (len(LV['direction']['loosened']), len(LV['direction']['tightened']),
           LV['worst_move_meV']))
    arm('Ⓡ⓸ AND THE TWO "HELD" CONSTRUCTIONS PART COMPANY, which one word would hide: against this '
        'revision`s own free crossing `144.052733`, holding at the LANDED values loosens all three '
        'while holding at the free column`s own OPTIMUM tightens all three.  Only a hold AT the '
        'optimum is a restriction of the same minimisation, so `r7940`s structural reading survives '
        'on the construction that was ever entitled to it',
        abs(float(LV['hold_tightens']['free_live']) - 144.052733) < 5e-6
        and all(LV['hold_tightens']['at_the_optimum'].values())
        and not any(LV['hold_tightens']['at_the_landed_values'].values()),
        'optimum all below %s; landed none below %s'
        % (all(LV['hold_tightens']['at_the_optimum'].values()),
           not any(LV['hold_tightens']['at_the_landed_values'].values())))
    arm('Ⓡ⓹ and the premise the direction reasons from is GATED rather than assumed: every held '
        'total sits at or above the free column`s own refined total at every node, the three '
        'collapse into a band of `14.591110` meV, and the bound re-derived from this revision`s own '
        'free column is `144.052733` meV and is not approached',
        not HD['nodes_below_free']
        and abs(float(HD['band_meV']) - 14.591110) < 5e-6
        and abs(float(HD['bound_meV']) - 144.052733) < 5e-6
        and max(float(v) for v in HD['crossing_meV'].values()) < float(HD['bound_meV']),
        'band %.6f meV, bound %.6f meV, worst column %.6f'
        % (HD['band_meV'], HD['bound_meV'], max(float(v) for v in HD['crossing_meV'].values())))

    # ── Ⓝ  the block as a block ────────────────────────────────────────────────────────────────
    print('\n  Ⓝ  THE BLOCK AS A BLOCK')
    print('  ' + '-' * 98)
    verdicts = ['live_shape.json', 'shares_verdict.json', 'limit_verdict.json', 'gates.json']
    present = [v for v in verdicts if os.path.exists(os.path.join(R66, v))]
    rev_ok = all(json.loads(io.open(os.path.join(R66, v), encoding='utf-8').read())
                 .get('revision') == 'r7966' for v in present)
    failed = []
    for v in present:
        d = json.loads(io.open(os.path.join(R66, v), encoding='utf-8').read())
        failed += list(d.get('failed') or [])
    arm('Ⓝ⓵ `r7966`s OWN calls are adjudicated in `r7966`s own records and nowhere else: the four '
        'verdict records are present, each stamped `r7966`, and none of them carries a failed call. '
        '⌗ *The carried modules` records keep their ORIGIN revision, because the modules are carried '
        'verbatim and the directory names the revision that ran them*',
        len(present) == 4 and rev_ok and not failed,
        '%d record(s), all stamped r7966 %s, %d failed call(s)' % (len(present), rev_ok,
                                                                   len(failed)))
    arm('Ⓝ⓶ and NO record of this revision publishes a limit: the point of record is an envelope '
        'point, the crossings are envelope crossings, and the `cr` arm is untouched -- `%s` is the '
        'only arm any of them names' % OP['points']['S000']['potential'].split('/')[0][:5],
        FX['point_of_record'] in ('polished', 'envelope')
        and all('cr' not in str(t) for t in OP['tags']),
        'point of record %s; %d lcdm tag(s), no cr tag'
        % (FX['point_of_record'], len(OP['tags'])))

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed; %d record(s) read' % (len(ARMS), len(FAILS), len(READ)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    for p in sorted(set(READ)):
        print('    read: %s' % p)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
