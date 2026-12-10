"""P15 ⌗ r7978 (60) — THE TWO OPTIMA ADD `-0.461` ON TOP OF THE SHAPE DIFFERENCE AND THEY DO IT
ALMOST ENTIRELY IN `TE`; AT ITS OWN OPTIMUM THE REFERENCE's RESIDUAL **PENALISES** RAISING `Σ` WHERE
THE INSTRUMENT's PAYS; AND THE RESIDUAL's PULL AND THE SHAPE DIFFERENCE DO **NOT** LIVE IN THE SAME
`ℓ` RANGE.

COMPUTES: nothing physical.  This receipt imports no model, spends no CAMB solve, forms no response
and pins no parameter.  Every figure is RE-DERIVED from `r7978`'s own committed record, and each
numeric literal is written INLINE in its own two-sided comparison, because a module-level name is not
a literal the figure gate can see and a one-sided inequality is not a pin.

⛭ WHY IT READS A RECORD.  The projections need `model3` wired with the lensing switch, `RUNG` and
`POL_DIR` that are all read at IMPORT, and the `555`-bin Cholesky factors of four separate blocks.
⇒ The receipt rebuilds every reading from the record so it runs where the suite runs it.

⛭⛭ ** WHAT IT ASSERTS, AND FIVE OF THE ARMS ARE THIS SEAT'S OWN REGISTERED CALLS COMING BACK AGAINST
IT. **
  ⒜ Form ⒝ ADDS to form ⒜ (`-1.16521353` against `-0.70424672`), the optima contributing
    `-0.46096681` exactly, and ⒝ keeps the opposite sign at `1.472280x` the residual's magnitude.
  ⒝ ⛔ **The reading ⒜ could not give:** `r7976` put the reference's residual at `+0.08718781`, same
    sign as the instrument's; at its OWN optimum it is `-0.37377900`, so it PENALISES raising `Σ`.
    That is the sign `r7977`'s uncompensated pair reports from the other side, so the two agree.
  ⒞ The optima act almost entirely in `TE` (`-0.49704191` of their `-0.46096681`), flipping that
    block from paying to penalising while `TT` barely moves.
  ⒟ ⛔ `Ⓛ⓵` REFUTED: the pull is in `ℓ 500`-`800`, not `200`-`500`, and `30`-`200` pulls the OTHER
    way.  ⛔ `Ⓛ⓶` REFUTED and it is the finding: ⒜'s difference peaks in `200`-`500`, **a different
    range**, so `r7976`'s `89` per cent is a fact about the TOTALS and not a co-location.
  ⒠ ⛔ `Ⓕ⓵`, `Ⓕ⓶` and `Ⓕ⓷` all REFUTED: the three shapes explain `86`-`96` per cent rather than
    leaving over a quarter, and the shift is largest only in `TE` -- the only spectrum whose ranking
    survives reversing the Gram-Schmidt order.

⛔ AND THREE NON-IMPLICATIONS ARE ASSERTED AS GUARDS rather than mentioned:
  ⓵ `ℓ 2`-`30` holds ZERO bins on this mask, so it is UNREADABLE and not a projection of zero -- the
    arm asserts the count and the reporting, because a number where there is no measurement is worse
    than a gap;
  ⓶ the per-template shares move by `0.731201` between two Gram-Schmidt orders, so only the JOINT
    fraction and a ranking that survives reversal may be read -- `TT`'s and `EE`'s rankings are
    artefacts and the arm says so; and
  ⓷ both stops held EXACTLY (`0.000e+00` on each), which is what makes ⒝ like-for-like and puts ⒜
    and ⒝ on ONE direction rather than on two with the same name.
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R78 = glob.glob(os.path.join(BW, 'r7978_60_*'))[0]
READ, ARMS, FAILS = [], [], []


def rd(path):
    READ.append(os.path.relpath(path, ROOT))
    return json.loads(io.open(path, encoding='utf-8').read())


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    ARMS.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


SH = rd(os.path.join(R78, 'shape.json'))


def main():
    print(__doc__)
    print('=' * 100)

    # ── Ⓢ the two stops ────────────────────────────────────────────────────────────────────────
    print('\n  Ⓢ  THE TWO STOPS, WHICH ARE WHAT MAKE ⒝ LIKE-FOR-LIKE')
    print('  ' + '-' * 98)
    arm('Ⓢ⓵ `cc66`s bank is on THIS mask bin for bin and carries the same data EXACTLY -- '
        '`0.000e+00` relative -- and the direction reproduces `r7976`s `+0.79143453` to `0.000e+00`, '
        'so ⒜ and ⒝ sit on ONE direction and not on two with the same name',
        SH['bank_bins_identical'] is True
        and float(SH['bank_data_relative']) == 0.0
        and float(SH['direction_agrees_with_r7976_to']) == 0.0
        and abs(SH['projection_residual'] - 0.79143453) < 5e-08,
        'bins %s, data %.3e, direction %.3e, projection %+.8f'
        % (SH['bank_bins_identical'], SH['bank_data_relative'],
           SH['direction_agrees_with_r7976_to'], SH['projection_residual']))
    arm('Ⓢ⓶ and the control is the SAME OBJECT `r7976` read: ⒜ comes back at `-0.70424672`, with '
        'ZERO CAMB solves in the whole revision against a registered zero',
        abs(SH['projection_delta_a'] - (-0.70424672)) < 5e-08
        and float(SH['delta_a_matches_r7976']) < 1e-10
        and int(SH['camb_solves']) == 0,
        '⒜ %+.8f, apart from r7976 by %.3e, %d solve(s)'
        % (SH['projection_delta_a'], SH['delta_a_matches_r7976'], SH['camb_solves']))

    # ── ① form ⒝ and the subtraction ───────────────────────────────────────────────────────────
    print('\n  ①  FORM ⒝, THE SUBTRACTION, AND THE SIGN ⒜ COULD NOT PUT ON IT')
    print('  ' + '-' * 98)
    print('    residual %+.8f   ⒜ %+.8f   ⒝ %+.8f   optima %+.8f'
          % (SH['projection_residual'], SH['projection_delta_a'], SH['projection_delta_b'],
             SH['projection_optima']))
    arm('Ⓐ⓵ the two optima ADD: ⒝ is `-1.16521353` against ⒜`s `-0.70424672`, `1.472280x` the '
        'residual`s own magnitude, and their contribution is `-0.46096681` -- which is `⒝ - ⒜` '
        'exactly, by construction and not by fit',
        abs(SH['projection_delta_b'] - (-1.16521353)) < 5e-08
        and abs(SH['projection_optima'] - (-0.46096681)) < 5e-08
        and abs(SH['b_over_residual'] - 1.472280) < 5e-06
        and abs((SH['projection_delta_b'] - SH['projection_delta_a'])
                - SH['projection_optima']) < 1e-12
        and abs(SH['projection_delta_b']) > abs(SH['projection_delta_a']),
        '⒝ %+.8f, optima %+.8f, ⒝/residual %.6f'
        % (SH['projection_delta_b'], SH['projection_optima'], SH['b_over_residual']))
    arm('Ⓐ⓶ ⛔ AND THE READING ⒜ COULD NOT GIVE: `r7976` put the reference`s residual at '
        '`+0.08718781`, the SAME sign as the instrument`s, which made it look nearly neutral along '
        '`Σ`; at its OWN optimum it is `-0.37377900`, so it PENALISES raising `Σ` where the '
        'instrument`s `+0.79143453` pays',
        abs(SH['reference_residual_on_a'] - 0.08718781) < 5e-08
        and abs(SH['reference_residual_on_b'] - (-0.37377900)) < 5e-08
        and SH['reference_residual_on_b'] < 0.0 < SH['projection_residual']
        and SH['reference_residual_on_a'] > 0.0,
        'on ⒜ %+.8f, on ⒝ %+.8f, the instrument at %+.8f'
        % (SH['reference_residual_on_a'], SH['reference_residual_on_b'],
           SH['projection_residual']))
    sp = SH['additive']
    arm('Ⓐ⓷ and the optima act almost entirely in `TE`: `-0.49704191` of their `-0.46096681`, with '
        '`TT` barely moving at `-0.05133557` and `EE` partly offsetting at `+0.08741066` -- and `TE` '
        'is the block that FLIPS between the two forms, `+0.12430899` on ⒜ against `-0.37273292` '
        'on ⒝',
        abs(sp['optima']['by_spectrum']['TE'] - (-0.49704191)) < 5e-08
        and abs(sp['optima']['by_spectrum']['TT'] - (-0.05133557)) < 5e-08
        and abs(sp['optima']['by_spectrum']['EE'] - 0.08741066) < 5e-08
        and abs(sp['delta_a']['by_spectrum']['TE'] - 0.12430899) < 5e-08
        and abs(sp['delta_b']['by_spectrum']['TE'] - (-0.37273292)) < 5e-08
        and sp['delta_a']['by_spectrum']['TE'] * sp['delta_b']['by_spectrum']['TE'] < 0.0
        and abs(sp['optima']['by_spectrum']['TE']) > abs(SH['projection_optima']),
        'TE %+.8f of %+.8f; TT %+.8f; EE %+.8f; TE flips %+.8f -> %+.8f'
        % (sp['optima']['by_spectrum']['TE'], SH['projection_optima'],
           sp['optima']['by_spectrum']['TT'], sp['optima']['by_spectrum']['EE'],
           sp['delta_a']['by_spectrum']['TE'], sp['delta_b']['by_spectrum']['TE']))
    arm('Ⓐ⓸ the shape difference still outweighs the optima -- `0.70424672` against `0.46096681` -- '
        'so the gap stays in the spectra rather than moving to the fits, BUT only by a factor of '
        '`1.5`, which is the size the next revision has to respect',
        abs(SH['projection_optima']) < abs(SH['projection_delta_a'])
        and abs(abs(SH['projection_delta_a'] / SH["projection_optima"]) - 1.527760) < 5e-06,
        'the shape is %.6fx the optima' % abs(SH['projection_delta_a'] / SH['projection_optima']))

    # ── ② the ranges ───────────────────────────────────────────────────────────────────────────
    print('\n  ②  THE RANGES, AND THE ONE THE MASK CANNOT ANSWER')
    print('  ' + '-' * 98)
    cnt, rr, ra = SH['range_bin_counts'], sp['residual']['by_range'], sp['delta_a']['by_range']
    print('    counts: 2-30 %d, 30-200 %d, 200-500 %d, 500-800 %d'
          % (cnt['ell 2-30']['total'], cnt['ell 30-200']['total'],
             cnt['ell 200-500']['total'], cnt['ell 500-800']['total']))
    arm('Ⓑ⓵ ⛔ `ℓ 2`-`30` holds ZERO bins on this mask and is carried as UNREADABLE rather than as '
        'a projection of zero, with `30`-`200` at `36` bins and the two upper ranges at `99` each -- '
        'a number where there is no measurement being worse than a gap',
        cnt['ell 2-30']['total'] == 0 and SH['unreadable_ranges'] == ['ell 2-30']
        and cnt['ell 30-200']['total'] == 36 and cnt['ell 200-500']['total'] == 99
        and cnt['ell 500-800']['total'] == 99,
        '0 / 36 / 99 / 99 bins; unreadable %s' % SH['unreadable_ranges'])
    arm('Ⓑ⓶ ⛔ `Ⓛ⓵` REFUTED: the residual`s pull is in `ℓ 500`-`800` at `+0.80171166`, NOT in '
        '`200`-`500`, which is nearly inert at `+0.04308195` -- `5` per cent of it -- while '
        '`30`-`200` pulls the OTHER WAY at `-0.21858902`',
        abs(rr['ell 500-800'] - 0.80171166) < 5e-08
        and abs(rr['ell 200-500'] - 0.04308195) < 5e-08
        and abs(rr['ell 30-200'] - (-0.21858902)) < 5e-08
        and SH['largest_readable_range_residual'] == 'ell 500-800'
        and rr['ell 30-200'] * SH['projection_residual'] < 0.0,
        '30-200 %+.8f, 200-500 %+.8f, 500-800 %+.8f'
        % (rr['ell 30-200'], rr['ell 200-500'], rr['ell 500-800']))
    arm('Ⓑ⓷ ⛔ `Ⓛ⓶` REFUTED AND IT IS THE FINDING OF THE ITEM: ⒜`s difference peaks in `200`-`500` '
        'at `-0.84893531`, a DIFFERENT RANGE from the residual`s `500`-`800` -- so the pull and the '
        'shape difference part in `ℓ` as well as in spectrum, and `r7976`s `89` per cent is a fact '
        'about the TOTALS and not a co-location',
        abs(ra['ell 200-500'] - (-0.84893531)) < 5e-08
        and abs(ra['ell 500-800'] - (-0.42101712)) < 5e-08
        and SH['largest_readable_range_delta_a'] == 'ell 200-500'
        and SH['largest_readable_range_delta_a'] != SH['largest_readable_range_residual'],
        '⒜ peaks in %s (%+.8f), the residual in %s (%+.8f)'
        % (SH['largest_readable_range_delta_a'], ra['ell 200-500'],
           SH['largest_readable_range_residual'], rr['ell 500-800']))
    cr = sp['residual']['cells']
    arm('Ⓑ⓸ and `r7976`s `TE` finding carries down into the range the pull occupies: `TE` '
        '`+0.42760783` against `TT` `+0.39267745`, with `EE` nearly absent at `-0.01857362`',
        abs(cr['TE ell 500-800'] - 0.42760783) < 5e-08
        and abs(cr['TT ell 500-800'] - 0.39267745) < 5e-08
        and abs(cr['EE ell 500-800'] - (-0.01857362)) < 5e-08
        and abs(cr['TE ell 500-800']) > abs(cr['TT ell 500-800']),
        'TE %+.8f, TT %+.8f, EE %+.8f' % (cr['TE ell 500-800'], cr['TT ell 500-800'],
                                          cr['EE ell 500-800']))

    # ── ③ the shapes ───────────────────────────────────────────────────────────────────────────
    print('\n  ③  THE THREE SHAPES IN ℓ 500-800, AND WHICH OF THEM IS A FACT')
    print('  ' + '-' * 98)
    S, dec, rev = SH['shapes'], 'declared: shift, amplitude, width', 'reversed: width, amplitude, shift'
    for s in ('TT', 'TE', 'EE'):
        print('    %-3s joint %.6f  left %.6f   declared shift %.6f   reversed shift %.6f'
              % (s, S[s]['joint_explained'], S[s]['left'], S[s]['orders'][dec]['shift'],
                 S[s]['orders'][rev]['shift']))
    arm('Ⓒ⓵ ⛔ THE METHOD IS GATED BEFORE THE PHYSICS IS READ: the three templates are NOT '
        'orthogonal and the per-template shares move by `0.731201` between the declared '
        'Gram-Schmidt order and its reverse -- so only the JOINT fraction is order-free and only a '
        'ranking that survives reversal is a fact about the difference',
        abs(SH['order_changes_the_shares_by'] - 0.731201) < 5e-06
        and SH['order_changes_the_shares_by'] > 1e-06,
        'the largest share moved by %.6f' % SH['order_changes_the_shares_by'])
    arm('Ⓒ⓶ ⛔ `Ⓕ⓶` REFUTED: the three leave only `0.097051`, `0.139127` and `0.038892` -- not the '
        'registered quarter -- so they explain `86` to `96` per cent and THE DIFFERENCE IS THESE '
        'THREE SHAPES; the next question is which parameter moves them, not what a fourth shape is',
        abs(S['TT']['left'] - 0.097051) < 5e-06 and abs(S['TE']['left'] - 0.139127) < 5e-06
        and abs(S['EE']['left'] - 0.038892) < 5e-06
        and float(SH['most_left_unexplained']) < 0.25
        and all(S[s]['joint_explained'] > 0.75 for s in ('TT', 'TE', 'EE')),
        'TT %.6f, TE %.6f, EE %.6f explained'
        % (S['TT']['joint_explained'], S['TE']['joint_explained'], S['EE']['joint_explained']))
    arm('Ⓒ⓷ ⛔ `Ⓕ⓵` AND `Ⓕ⓷` REFUTED, and what survives is ONE statement: `TE`s largest single '
        'share is the SHIFT -- `0.748782` declared and `0.671643` reversed, largest under BOTH -- '
        'while `TT`s and `EE`s rankings FLIP from amplitude to width and are therefore artefacts of '
        'the ordering rather than facts about `Δ`',
        abs(S['TE']['orders'][dec]['shift'] - 0.748782) < 5e-06
        and abs(S['TE']['orders'][rev]['shift'] - 0.671643) < 5e-06
        and SH['largest_template']['TE'] == 'shift'
        and SH['ranking_is_order_robust']['TE'] is True
        and SH['ranking_is_order_robust']['TT'] is False
        and SH['ranking_is_order_robust']['EE'] is False
        and SH['largest_template']['TE'] != SH['largest_template']['TT'],
        'TE shift %.6f / %.6f robust; TT %s and EE %s are artefacts'
        % (S['TE']['orders'][dec]['shift'], S['TE']['orders'][rev]['shift'],
           SH['largest_template']['TT'], SH['largest_template']['EE']))
    arm('Ⓒ⓸ and the fit was taken in the range ② NAMED rather than the one registered, on `33` bins '
        'per spectrum, which is what makes ③ a reading of where the pull is and not of where the '
        'register guessed it would be',
        SH['shape_range'] == SH['largest_readable_range_residual'] == 'ell 500-800'
        and all(int(S[s]['bins']) == 33 for s in ('TT', 'TE', 'EE')),
        'fitted in %s on %d bins per spectrum' % (SH['shape_range'], S['TT']['bins']))

    # ── Ⓔ the discipline ───────────────────────────────────────────────────────────────────────
    print('\n  Ⓔ  WHAT THE RECORD SAYS ABOUT ITS OWN DISCIPLINE')
    print('  ' + '-' * 98)
    arm('Ⓔ⓵ the record declares itself BLIND and carries FIVE refuted registered calls with every '
        'one restated by a gate that ran and passed -- which the module`s own `Ⓔ⓵` asserts -- and '
        'nothing failed',
        SH['blind'] is True and len(SH['refuted']) == 5 and SH['failed'] == []
        and all(by for by in SH['refuted'].values()),
        'blind %s, %d refuted, %d failed' % (SH['blind'], len(SH['refuted']), len(SH['failed'])))

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed; %d record(s) read' % (len(ARMS), len(FAILS), len(READ)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    for p in sorted(set(READ)):
        print('    read: %s' % p)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
