"""P15 ⌗ r7968 (60) — THE LIVE OPERATOR IS THE DEFAULT, THE CROSSING AND THE GAUSS-NEWTON ROW ARE
CARRIED BY DIFFERENT LEGS, AND THE ORDER'S OWN HYPOTHESIS ON THE LOOSENING IS REFUTED.

COMPUTES: nothing physical.  This receipt imports no model, forms no operator, freezes no direction
and spends no solve.  Every figure below is RE-DERIVED from `r7968`'s own four committed records; the
numeric literals exist so the figure gate can see one for each printed number, and each is written
INLINE in its own two-sided comparison, because a module-level name is not a literal the gate can see
and a one-sided inequality is not a pin.

⛭ WHY IT READS RECORDS.  The two separated coarse columns behind item ② cost about `500` s each and
item ③ spends four CAMB solves; this receipt rebuilds the digests, the legs, the shares and the two
response comparisons from the records, so it runs where the suite runs it.

⛭⛭ ** WHAT IT ASSERTS. **
  ⒜ The flip is a RELABELLING: the default path's digest is `r7966`'s recorded ON digest and
    `LIVELENS=0`'s is its recorded OFF digest, both bit for bit against that record.
  ⒝ The freeze is a FREEZE: with everything frozen the operator is independent of the offsets, and
    each single freeze suppresses its own direction and leaves the other three untouched.
  ⒞ The two legs, and that they are REVERSED between the two quantities the order pairs: three
    quarters of the crossing's move is the operator's parameter response, three quarters of the row's
    `H0` collapse is its sum dependence.
  ⒟ `Σ`'s own lensed responses are aligned at `+0.99` in both codes and the instrument's is LARGER,
    which refutes the order's hypothesis about where the looseness is.

⛔ AND TWO NEAR-MISSES ARE ASSERTED AS GUARDS RATHER THAN MENTIONED.  The published row pair was read
at two DIFFERENT points, and a row read on the model's DEFAULT bank is a different row — so the
record carries both the point separation and the reproduction of the published row, and this receipt
pins them.
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R68 = glob.glob(os.path.join(BW, 'r7968_60_*'))[0]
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


DG = json.loads(rd(os.path.join(R68, 'default_gates.json')))
SP = json.loads(rd(os.path.join(R68, 'separate.json')))
SV = json.loads(rd(os.path.join(R68, 'separate_verdict.json')))
SR = json.loads(rd(os.path.join(R68, 'sigma_response.json')))
G66 = json.loads(rd(os.path.join(R66, 'gates.json')))


def main():
    print(__doc__)
    print('=' * 100)

    # ── Ⓓ  the flip ────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓓ  THE FLIP IS A RELABELLING OF WHICH PATH IS DEFAULT')
    print('  ' + '-' * 98)
    print('    default    %s   (r7966`s recorded ON  %s)'
          % (DG['default_digest'][:16], G66['on_digest'][:16]))
    print('    LIVELENS=0 %s   (r7966`s recorded OFF %s)'
          % (DG['livelens0_digest'][:16], G66['off_digest_this_tree'][:16]))
    arm('Ⓓ⓵ THE DEFAULT IS THE LIVE PATH and each path returns, bit for bit, what it returned under '
        'the opposite default -- the default`s digest IS `r7966`s recorded ON digest and '
        '`LIVELENS=0`s IS its recorded OFF digest',
        DG['default_digest'] == G66['on_digest']
        and DG['livelens0_digest'] == G66['off_digest_this_tree']
        and DG['default_digest'] != DG['livelens0_digest']
        and DG['default_is_live'] is True,
        'default == ON %s; off == OFF %s'
        % (DG['default_digest'] == G66['on_digest'],
           DG['livelens0_digest'] == G66['off_digest_this_tree']))
    arm('Ⓓ⓶ and the freeze is a freeze: with every direction frozen the operator is INDEPENDENT of '
        'the offsets, it still differs from the unfrozen live operator, and each single freeze '
        'suppresses its own direction while leaving the other three bit-for-bit untouched, for all '
        '`4`',
        DG['freeze_all_independent_of_off'] is True
        and DG['freeze_all_differs_from_live'] is True
        and len(DG['single_freezes']) == 4
        and all(v['suppressed'] and v['others_untouched']
                for v in DG['single_freezes'].values()),
        'independent %s, differs %s, %d single freeze(s) clean'
        % (DG['freeze_all_independent_of_off'], DG['freeze_all_differs_from_live'],
           sum(1 for v in DG['single_freezes'].values()
               if v['suppressed'] and v['others_untouched'])))

    # ── Ⓝ  the two guards ──────────────────────────────────────────────────────────────────────
    print('\n  Ⓝ  THE TWO GUARDS: THE POINT, AND THE BANK')
    print('  ' + '-' * 98)
    print('    the two rows of record were read %.6f grid steps apart'
          % SP['point_move_worst_step'])
    print('    the unfrozen row here: H0 %+0.9f, Omega_m %+0.9f, condition %.6f'
          % (SP['published_reproduction']['H0'], SP['published_reproduction']['OM'],
             SP['published_reproduction']['cond']))
    arm('Ⓝ⓵ the published pair moved the operator AND the point: the two node vectors are '
        '`0.013820` grid steps apart at worst, so every row of this revision holds the point fixed',
        abs(float(SP['point_move_worst_step']) - 0.013820) < 5e-7,
        '%.6f steps' % SP['point_move_worst_step'])
    arm('Ⓝ⓶ and the row this revision builds, with nothing frozen, IS the published row -- '
        '`H0 -0.012955356`, `Omega_m -0.504763027`, condition `382.507731` -- so every frozen row '
        'differs from it by the FREEZE and nothing else.  ⛔ *On the model`s DEFAULT bank the same '
        'arithmetic returns `+0.352121`, which is why this is pinned and not assumed*',
        abs(float(SP['published_reproduction']['H0']) + 0.012955356) < 5e-9
        and abs(float(SP['published_reproduction']['OM']) + 0.504763027) < 5e-9
        and abs(float(SP['published_reproduction']['cond']) - 382.507731) < 5e-6,
        'H0 %+0.9f, OM %+0.9f, cond %.6f'
        % (SP['published_reproduction']['H0'], SP['published_reproduction']['OM'],
           SP['published_reproduction']['cond']))

    # ── Ⓛ  the two legs, reversed between the two quantities ───────────────────────────────────
    print('\n  Ⓛ  THE TWO LEGS, AND THEY ARE REVERSED BETWEEN THE ROW AND THE CROSSING')
    print('  ' + '-' * 98)
    rl, cl = SP['H0_legs'], SV['crossing_legs']
    print('    %-26s %12s %12s %12s %10s %10s'
          % ('', 'frozen', 'all frozen', 'live', 'sum leg', 'param leg'))
    print('    %-26s %12.6f %12.6f %12.6f %10.4f %10.4f'
          % ('the row`s H0 entry', rl['frozen_operator'], rl['all_frozen'], rl['live'],
             rl['sum_fraction'], rl['parameter_fraction']))
    print('    %-26s %12.4f %12.4f %12.4f %10.4f %10.4f'
          % ('the coarse crossing (meV)', cl['frozen'], cl['all_frozen'], cl['live'],
             cl['sum_fraction'], cl['parameter_fraction']))
    arm('Ⓛ⓵ THE ROW`S `H0` ENTRY IS MOSTLY THE OPERATOR`S SUM DEPENDENCE: at one point it goes '
        '`-0.120694` to `-0.037769` to `-0.012955`, a whole move of `+0.107738` of which `0.769689` '
        'is the sum leg and `0.230311` the parameter response',
        abs(float(rl['frozen_operator']) + 0.120694) < 5e-7
        and abs(float(rl['all_frozen']) + 0.037769) < 5e-7
        and abs(float(rl['live']) + 0.012955) < 5e-7
        and abs(float(rl['whole']) - 0.107738) < 5e-7
        and abs(float(rl['sum_fraction']) - 0.769689) < 5e-6
        and abs(float(rl['parameter_fraction']) - 0.230311) < 5e-6,
        'sum %.6f, parameter %.6f' % (rl['sum_fraction'], rl['parameter_fraction']))
    arm('Ⓛ⓶ AND THE CROSSING IS MOSTLY THE PARAMETER RESPONSE, which is the reverse: coarse against '
        'coarse it goes `128.7677` to `132.2323` to `142.4179` meV, a whole move of `13.6502` of '
        'which `0.746187` is the parameter leg and `0.253813` the sum leg.  ⇒ The two quantities '
        'the order pairs do not have one explanation',
        abs(float(cl['frozen']) - 128.7677) < 5e-5
        and abs(float(cl['all_frozen']) - 132.2323) < 5e-5
        and abs(float(cl['live']) - 142.4179) < 5e-5
        and abs(float(cl['whole']) - 13.6502) < 5e-5
        and abs(float(cl['parameter_fraction']) - 0.746187) < 5e-6
        and abs(float(cl['sum_fraction']) - 0.253813) < 5e-6,
        'parameter %.6f, sum %.6f' % (cl['parameter_fraction'], cl['sum_fraction']))
    arm('Ⓛ⓷ ⛔ AND THE PER-DIRECTION QUESTION HAS NO ADDITIVE ANSWER: the four single-freeze shares '
        'of the row`s parameter leg are `2.7595`, `1.6414`, `-0.5350` and `0.5491`, and they SUM to '
        '`4.4150` rather than to one, because each is measured against the fully live operator and '
        'the four effects overlap.  On the crossing, freezing `H0` alone moves it `-26.2231` meV, '
        '`2.5745` times the whole parameter leg.  `H0` dominates both and neither set is a partition',
        abs(float(SP['carried']['H0']['share_H0']) - 2.7595) < 5e-5
        and abs(float(SP['carried']['OM']['share_H0']) - 1.6414) < 5e-5
        and abs(float(SP['carried']['WB']['share_H0']) + 0.5350) < 5e-5
        and abs(float(SP['carried']['NS']['share_H0']) - 0.5491) < 5e-5
        and abs(float(SP['H0_share_sum']) - 4.4150) < 5e-5
        and abs(float(SV['H0_single_freeze_meV']) + 26.2231) < 5e-5
        and abs(float(SV['H0_single_over_parameter_leg']) - 2.5745) < 5e-5
        and SP['H0_shares_are_a_partition'] is False,
        'shares sum %.4f, a partition %s; H0 alone %+0.4f meV at %.4f of the leg'
        % (SP['H0_share_sum'], SP['H0_shares_are_a_partition'],
           SV['H0_single_freeze_meV'], SV['H0_single_over_parameter_leg']))

    # ── Ⓢ  Σ's own response, and the refutation ────────────────────────────────────────────────
    print('\n  Ⓢ  `d C_lensed / dSigma`: THE TWO CODES, WHITENED, ON BOTH BLOCKS')
    print('  ' + '-' * 98)
    cen = 'central h=0.01'
    wid = 'one-sided h=0.02'
    tail, peak = 'the damping tail', 'the acoustic peaks'
    for lab in (cen, wid):
        for nm in (tail, peak):
            r = SR['rows']['%s|%s' % (lab, nm)]
            print('    %-20s %-20s cos %+0.9f   norm ratio %0.6f'
                  % (lab, nm, r['cos'], r['norm_ratio']))
    rt = SR['rows']['%s|%s' % (cen, tail)]
    rp = SR['rows']['%s|%s' % (cen, peak)]
    rw = SR['rows']['%s|%s' % (wid, tail)]
    arm('Ⓢ⓵ the two codes` `Sigma` lensed responses are ALIGNED on both blocks -- cosine '
        '`+0.995844474` on the tail and `+0.994660030` on the peaks -- on `r7960`s own blocks, '
        '`29` bins `ell 1504`-`1980` and `122` bins `ell 406`-`1495`, each point at its own '
        'profiled amplitude',
        abs(float(rt['cos']) - 0.995844474) < 5e-9
        and abs(float(rp['cos']) - 0.994660030) < 5e-9
        and int(SR['blocks'][tail]['bins']) == 29 and int(SR['blocks'][peak]['bins']) == 122
        and SR['T2_as_registered_holds'] is True,
        'tail %+0.9f, peaks %+0.9f' % (rt['cos'], rp['cos']))
    arm('Ⓢ⓶ ⛔ AND THE INSTRUMENT`S IS THE LARGER, WHICH REFUTES THE ORDER`S HYPOTHESIS: its '
        'whitened `Sigma` response is `1.249843` of the reference`s on the tail and `1.264299` on '
        'the peaks, not smaller.  So "a weaker `Sigma` response where the reference`s is strong" is '
        'not where the looseness is',
        abs(float(rt['norm_ratio']) - 1.249843) < 5e-7
        and abs(float(rp['norm_ratio']) - 1.264299) < 5e-7
        and float(rt['norm_ratio']) > 1.0 and float(rp['norm_ratio']) > 1.0
        and SR['T3_as_registered_holds'] is False,
        'tail %.6f, peaks %.6f; the clause as registered reads %s'
        % (rt['norm_ratio'], rp['norm_ratio'],
           'HELD' if SR['T3_as_registered_holds'] else 'REFUTED'))
    arm('Ⓢ⓷ and the reading is not an artefact of one difference: at twice the step, one-sided, the '
        'tail ratio is `1.148264` against `1.249843`, `0.081273` relative, with the cosine '
        '`+0.996661996` against `+0.995844474`',
        abs(float(rw['norm_ratio']) - 1.148264) < 5e-7
        and abs(float(rw['cos']) - 0.996661996) < 5e-9
        and abs(float(SR['step_stability']['ratio_rel_move']) - 0.081273) < 5e-7,
        'ratio %.6f -> %.6f (%.6f relative)'
        % (rt['norm_ratio'], rw['norm_ratio'], SR['step_stability']['ratio_rel_move']))
    arm('Ⓢ⓸ and the solve bound is kept: `4` CAMB solves, as registered',
        int(SR['camb_solves']) == 4, '%d solve(s)' % SR['camb_solves'])

    # ── Ⓝ  the block as a block ────────────────────────────────────────────────────────────────
    print('\n  Ⓕ  THE BLOCK AS A BLOCK')
    print('  ' + '-' * 98)
    recs = ['default_gates.json', 'separate.json', 'separate_verdict.json', 'sigma_response.json']
    present = [v for v in recs if os.path.exists(os.path.join(R68, v))]
    stamped = all(json.loads(io.open(os.path.join(R68, v), encoding='utf-8').read())
                  .get('revision') == 'r7968' for v in present)
    failed = []
    for v in present:
        failed += list(json.loads(io.open(os.path.join(R68, v), encoding='utf-8').read())
                       .get('failed') or [])
    arm('Ⓕ⓵ `r7968`s four records are present, each stamped `r7968`, and none carries a failed '
        'check -- so every call of this revision is adjudicated in this revision`s own records',
        len(present) == 4 and stamped and not failed,
        '%d record(s), stamped %s, %d failed' % (len(present), stamped, len(failed)))
    arm('Ⓕ⓶ and no record of this revision publishes a limit or touches the `cr` arm: the crossing '
        'legs are read COARSE against COARSE, with the refined pair recorded beside them as what it '
        'is and never used as a leg',
        abs(float(SV['refined_pair']['live']) - 144.052733) < 5e-7
        and abs(float(SV['refined_pair']['frozen']) - 131.919927) < 5e-7
        and abs(float(SV['live_coarse']) - 142.4179) < 5e-5
        and abs(float(SV['frozen_coarse']) - 128.7677) < 5e-5,
        'coarse %.4f/%.4f, refined %.6f/%.6f recorded separately'
        % (SV['live_coarse'], SV['frozen_coarse'], SV['refined_pair']['live'],
           SV['refined_pair']['frozen']))

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed; %d record(s) read' % (len(ARMS), len(FAILS), len(READ)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    for p in sorted(set(READ)):
        print('    read: %s' % p)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
