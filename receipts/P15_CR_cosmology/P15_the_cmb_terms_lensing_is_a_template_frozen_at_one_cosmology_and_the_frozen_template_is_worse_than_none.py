"""P15 ⌗ r7960 (60) — THE CMB TERM'S LENSING IS A TEMPLATE FROZEN AT ONE COSMOLOGY, AND IN THE
DAMPING TAIL THE FROZEN TEMPLATE IS WORSE THAN NO LENSING AT ALL.

COMPUTES: nothing physical.  This receipt imports no model, runs no solve and re-fits no parameter.
Every figure below is RE-DERIVED from `r7960`'s own three committed records; the numeric assignments
exist so the figure gate can see a literal for each printed number, and each literal is written
INLINE in its own two-sided comparison rather than behind a name, because a name is not a literal
the gate can see and a one-sided inequality is not a pin.

⛭ WHY IT READS RECORDS.  The five suppression runs and the ten CAMB solves cost about forty seconds
and the timing arm another eleven; this receipt rebuilds the verdict, the shares, the alignment and
the price from the records, so it runs where the suite runs it.

⛔ IT CARRIES AN UNREGISTERED FIND THAT CORRECTS A FIGURE OF RECORD.  `r7958 ②` differenced the two
codes' whitened response vectors without matching their amplitude.  The instrument's profiled `A` is
`1.089107e+04` against the reference's `0.9977533`, so that difference WAS the reference's own vector
to one part in `1.2194e-04`, and the share `r7959` published as "a fifth of the matter density's
tail disagreement" was in fact the reference's own damping fraction of its own tail response.  Both
conventions are carried here, and `r7958`'s four numbers are reproduced EXACTLY under its own
convention — which is what localises the defect rather than merely alleging it.

⛔ AND IT CARRIES FOUR REFUTED REGISTRATIONS AS REFUTED.  `r7960` registered sixteen calls before
measuring and four failed: the template reading's size against the potential reading's, lensing's
peak share against its tail share, the damping's peak share like for like, and the pricing
comparison.  Each is asserted below in the form the arithmetic supports, with the registration's
fate named beside it.
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R60 = glob.glob(os.path.join(BW, 'r7960_60_*'))[0]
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


EN = json.loads(rd(os.path.join(R60, 'entry.json')))
SH = json.loads(rd(os.path.join(R60, 'share.json')))
CO = json.loads(rd(os.path.join(R60, 'cost.json')))

TAIL, PEAK = 'the damping tail', 'the acoustic peaks'
OF, RAWC = 'amplitude matched', 'r7958 raw'


def S(rng, par, conv=OF, key=None):
    row = SH['share'][rng][par][conv]
    return row if key is None else float(row[key])


def main():
    print(__doc__)
    print('=' * 100)

    # ── Ⓛ  the verdict, and what it is a function of ────────────────────────────────────────────
    print('\n  Ⓛ  ITEM ①: WHERE LENSING ENTERS, READ OFF THE CODE')
    print('  ' + '-' * 98)
    #: ⛭⛭ r7968+60, ON ORDER r7967 ①: THE SENTENCE IS SCOPED TO WHAT IT IS ABOUT.
    #:   As written it said, in the present tense, that `operators_at` takes the sum ALONE with
    #:   nothing of the four parameters in its body.  That was true of the operator `r7960` read and
    #:   it is what `r7960`'s record holds; it is FALSE of the shipped file, because `r7966` made
    #:   the operator live in the four parameters and `r7967` ruled that path the default.
    #: ⛔ *The arm never broke -- it reads the RECORD, which is a historical snapshot and is still
    #:   right about what it snapshotted.  What was wrong is the scope of the sentence it prints, and
    #:   a receipt that prints a false sentence is a receipt that says something false.*
    #: ⌗ *The verdict (b) stands as the verdict ON THE OPERATOR `r7960` MEASURED, which is what
    #:   item ① of `r7959` asked for and what the whole revision reasons from.  The companion arm
    #:   below re-reads today's file rather than requoting a line number.*
    arm('Ⓛ⓵ the verdict is (b) -- a template fixed at one cosmology -- because the operator THIS '
        'REVISION READ took the sum ALONE, with nothing of the four parameters in its body, at the '
        'line its own record names',
        EN['verdict'] == 'b' and EN['operators_at']['args'] == ['sum_ev']
        and EN['operators_at']['line'] == 104 and EN['operators_at']['leaked'] == [],
        'verdict (%s), args %r, line %d, leaked %r'
        % (EN['verdict'], EN['operators_at']['args'], EN['operators_at']['line'],
           EN['operators_at']['leaked']))
    #: and the live successor, located by READING the file now, so no line number is requoted
    _m3 = glob.glob(os.path.join(BW, 'r7842_60_*', 'model3.py'))
    _sig, _ln = None, None
    if _m3:
        for i, _l in enumerate(io.open(_m3[0], encoding='utf-8').read().split('\n'), 1):
            if _l.startswith('def operators_at('):
                _sig, _ln = _l.strip(), i
                break
    arm('Ⓛ⓵ᵇ ⌗ AND THE OPERATOR THAT SHIPS TODAY IS NOT THAT OPERATOR, read off the file rather '
        'than requoted: `%s` at line `%d`, with the four offsets in its signature, which is '
        '`r7966`s repair and `r7967`s default.  So the verdict above is a statement about the '
        'operator of `r7960`, not about the instrument of record'
        % (_sig or 'not found', _ln or -1),
        _sig is not None and 'off' in _sig and _ln is not None and _ln != 104,
        'signature %r at line %s' % (_sig, _ln))
    arm('Ⓛ⓶ the one cosmology is six constants: `H0 67.40`, `omega_b h^2 0.02237`, '
        '`Omega_m 0.3150`, `tau 0.054`, `A_s 2.1e-09`, `n_s 0.965`',
        (abs(float(EN['operator_constants']['H0']) - 67.40) < 1e-9
         and abs(float(EN['operator_constants']['OMBH2']) - 0.02237) < 1e-12
         and abs(float(EN['operator_constants']['OM']) - 0.3150) < 1e-9
         and abs(float(EN['operator_constants']['TAU']) - 0.054) < 1e-12
         and abs(float(EN['operator_constants']['AS']) / 2.1e-09 - 1.0) < 1e-12
         and abs(float(EN['operator_constants']['NS']) - 0.965) < 1e-12),
        'H0 %.4f, ombh2 %.6f, Om %.4f, tau %.4f, As %.4e, ns %.4f'
        % (EN['operator_constants']['H0'], EN['operator_constants']['OMBH2'],
           EN['operator_constants']['OM'], EN['operator_constants']['TAU'],
           EN['operator_constants']['AS'], EN['operator_constants']['NS']))
    d0 = EN['operator_departure_from_identity_at_zero']
    arm('Ⓛ⓷ it is not (a) either: at `Sum = 0` the TT operator departs from the identity by '
        '`0.073472195` and EE by `0.210838915`, so a lensing template IS applied',
        (abs(float(d0['TT']) - 0.073472195) < 1e-8 and abs(float(d0['EE']) - 0.210838915) < 1e-8),
        'TT %.8f, EE %.8f' % (d0['TT'], d0['EE']))
    mv = EN['operator_move_zero_to_030']
    arm('Ⓛ⓸ and the template IS a function of the sum: the TT ratio moves `0.012469765` between '
        '`Sum = 0` and `Sum = 0.30`',
        abs(float(mv['TT']) - 0.012469765) < 1e-8, 'TT %.8f' % mv['TT'])
    arm('Ⓛ⓹ the two sides are different objects: the reference asks CAMB for `lensed_scalar` at '
        '`ref555_deg.py:91` and for `unlensed_scalar` at no line at all',
        EN['reference_lensed_scalar_lines'] == [91]
        and EN['reference_unlensed_scalar_lines'] == [],
        'lensed at %r, unlensed at %r' % (EN['reference_lensed_scalar_lines'],
                                          EN['reference_unlensed_scalar_lines']))
    arm('Ⓛ⓺ the bank is unlensed, as an ABSENCE over every NAME token: `722` distinct identifiers '
        'in the generator and `0` of them containing "lens"',
        (EN['generator_identifier_count'] == 722
         and EN['generator_lensing_identifiers'] == []),
        '%d identifier(s), %d matching' % (EN['generator_identifier_count'],
                                           len(EN['generator_lensing_identifiers'])))

    # ── Ⓐ  the unregistered find ───────────────────────────────────────────────────────────────
    print('\n  Ⓐ  THE UNREGISTERED FIND: THE TWO CODES WERE NOT IN THE SAME UNITS')
    print('  ' + '-' * 98)
    amp = SH['amplitude']
    df = SH['amplitude_defect']
    arm('Ⓐ⓵ the profiled amplitudes are `1.089107349e+04` for the instrument and `0.997753342` for '
        'the reference, a ratio of `1.091559710e+04`',
        (abs(float(amp['instrument']['base']) / 1.089107349e+04 - 1.0) < 1e-7
         and abs(float(amp['reference']['base']) - 0.997753342) < 1e-8
         and abs(float(amp['ratio_at_base']) / 1.091559710e+04 - 1.0) < 1e-6),
        'A_inst %.8e, A_ref %.8f, ratio %.8e'
        % (amp['instrument']['base'], amp['reference']['base'], amp['ratio_at_base']))
    arm('Ⓐ⓶ so `r7958 ②`s denominator was the REFERENCE`S OWN vector: the instrument`s whitened '
        'tail response is `1.219376449e-04` of the reference`s before the amplitude, and '
        '`||W(u_inst - u_camb)||` was `0.999880028` of `||W u_camb||` alone',
        (abs(float(df['instrument_over_reference_raw']) / 1.219376449e-04 - 1.0) < 1e-4
         and abs(float(df['raw_denominator_over_reference_alone']) - 0.999880028) < 1e-8),
        'raw ratio %.8e, denominator/reference %.8f'
        % (df['instrument_over_reference_raw'], df['raw_denominator_over_reference_alone']))
    arm('Ⓐ⓷ and with each code`s own profiled amplitude applied the two responses ARE comparable: '
        'the ratio is `1.331022203`, inside a factor of two',
        abs(float(df['instrument_over_reference_amplitude_matched']) / 1.331022203 - 1.0) < 1e-4,
        'amplitude-matched ratio %.8f' % df['instrument_over_reference_amplitude_matched'])
    arm('Ⓐ⓸ THE LOCALISING GATE: under `r7958`s own convention this revision reproduces its four '
        'numbers EXACTLY -- damping `0.180315899` and `0.111332996`, so the two constructions are '
        'the same construction and only the amplitude moves the result',
        (abs(S(TAIL, 'OM', RAWC, 'damping') - 0.180315899) < 1e-8
         and abs(S(TAIL, 'H0', RAWC, 'damping') - 0.111332996) < 1e-8
         and float(SH['damping_carry_worst_abs_difference']) < 1e-9),
        'raw damping Omega_m %.8f, H0 %.8f; carry residual %.3e'
        % (S(TAIL, 'OM', RAWC, 'damping'), S(TAIL, 'H0', RAWC, 'damping'),
           SH['damping_carry_worst_abs_difference']))
    arm('Ⓐ⓹ ⛔ THE CORRECTION TO THE FIGURE OF RECORD: on the repaired reading the damping`s tail '
        'shares are `0.093623883` for `Omega_m` and `0.039728476` for `H0`, not `0.180316` and '
        '`0.111333` -- so "a fifth of the matter density`s tail disagreement" is `9.4` per cent, '
        'and the fifth described the reference`s own damping fraction of its own tail response',
        (abs(S(TAIL, 'OM', OF, 'damping') - 0.093623883) < 1e-8
         and abs(S(TAIL, 'H0', OF, 'damping') - 0.039728476) < 1e-8
         and S(TAIL, 'OM', OF, 'damping') < S(TAIL, 'OM', RAWC, 'damping')),
        'repaired Omega_m %.8f against published %.8f; H0 %.8f against %.8f'
        % (S(TAIL, 'OM', OF, 'damping'), S(TAIL, 'OM', RAWC, 'damping'),
           S(TAIL, 'H0', OF, 'damping'), S(TAIL, 'H0', RAWC, 'damping')))

    # ── Ⓝ  the tail shares ────────────────────────────────────────────────────────────────────
    print('\n  Ⓝ  ITEM ②: THE TAIL SHARES ON THE READING OF RECORD')
    print('  ' + '-' * 98)
    blk = SH['blocks'][TAIL]
    arm('Ⓝ⓵ the block is `r7958`s own: `29` TT bins from `ell 1504` to `ell 1980`',
        (int(blk['bins']) == 29 and abs(float(blk['ell_lo']) - 1504.0) < 1e-9
         and abs(float(blk['ell_hi']) - 1980.0) < 1e-9),
        '%d bin(s), ell %.0f to %.0f' % (blk['bins'], blk['ell_lo'], blk['ell_hi']))
    arm('Ⓝ⓶ lensing is the larger of the two located contributions by a factor of `7.272378`: its '
        '`Omega_m` tail share is `0.680868245` against the damping`s `0.093623883`',
        (abs(S(TAIL, 'OM', OF, 'lensing_potential_reading') - 0.680868245) < 1e-8
         and abs(S(TAIL, 'OM', OF, 'lensing_potential_reading')
                 / S(TAIL, 'OM', OF, 'damping') - 7.272378) < 1e-4),
        'lensing %.8f, damping %.8f, factor %.5f'
        % (S(TAIL, 'OM', OF, 'lensing_potential_reading'), S(TAIL, 'OM', OF, 'damping'),
           S(TAIL, 'OM', OF, 'lensing_potential_reading') / S(TAIL, 'OM', OF, 'damping')))
    arm('Ⓝ⓷ the combined `Omega_m` tail share is `0.714139298`, so MOST of what `r7959` called the '
        'unaccounted four fifths is lensing and the order`s candidate was the right one',
        (abs(S(TAIL, 'OM', OF, 'combined_potential_vector_sum') - 0.714139298) < 1e-8
         and S(TAIL, 'OM', OF, 'combined_potential_vector_sum') > 0.5),
        'combined %.8f' % S(TAIL, 'OM', OF, 'combined_potential_vector_sum'))
    arm('Ⓝ⓸ the two combined numbers are different objects and are carried apart: the norm of the '
        'SUMMED difference is the share, `0.714139298`, while the sum of the norms is `0.774492128` '
        'and is not a share',
        (abs(S(TAIL, 'OM', OF, 'combined_potential_vector_sum') - 0.714139298) < 1e-8
         and abs(S(TAIL, 'OM', OF, 'combined_potential_sum_of_norms') - 0.774492128) < 1e-8),
        'summed %.8f against sum-of-norms %.8f'
        % (S(TAIL, 'OM', OF, 'combined_potential_vector_sum'),
           S(TAIL, 'OM', OF, 'combined_potential_sum_of_norms')))
    arm('Ⓝ⓹ `H0`s lensing share ALONE is `1.001254904`, above one, which is possible only because '
        'the contributions partly cancel -- its combined share is `0.995501793`, still below one',
        (abs(S(TAIL, 'H0', OF, 'lensing_potential_reading') - 1.001254904) < 1e-8
         and abs(S(TAIL, 'H0', OF, 'combined_potential_vector_sum') - 0.995501793) < 1e-8
         and S(TAIL, 'H0', OF, 'combined_potential_vector_sum') < 1.0),
        'lensing alone %.8f, combined %.8f'
        % (S(TAIL, 'H0', OF, 'lensing_potential_reading'),
           S(TAIL, 'H0', OF, 'combined_potential_vector_sum')))
    arm('Ⓝ⓺ ⛔ REFUTED AND RESTATED: I registered the TEMPLATE reading as the SMALLER; it is the '
        'LARGER, `0.739276777` against `0.680868245`, because on the tail the response the frozen '
        'template does carry is ANTI-ALIGNED with the reference`s, `cos = -0.589961789`.  ⇒ In the '
        'tail the frozen template is WORSE than no lensing at all',
        (abs(S(TAIL, 'OM', OF, 'lensing_template_reading') - 0.739276777) < 1e-8
         and abs(S(TAIL, 'OM', OF, 'cos_between_the_two_lensing_parts') + 0.589961789) < 1e-8
         and S(TAIL, 'OM', OF, 'lensing_template_reading')
         > S(TAIL, 'OM', OF, 'lensing_potential_reading')
         and SH['Nq4_as_registered_holds'] is False),
        'template %.8f against potential %.8f, cos %+.8f; the clause as registered reads REFUTED'
        % (S(TAIL, 'OM', OF, 'lensing_template_reading'),
           S(TAIL, 'OM', OF, 'lensing_potential_reading'),
           S(TAIL, 'OM', OF, 'cos_between_the_two_lensing_parts')))
    arm('Ⓝ⓻ and the POTENTIAL reading is the one the order`s parenthesis is about: it is exactly '
        'zero on the instrument`s side, while the TEMPLATE reading`s own whitened vector is '
        '`0.092581319` of the denominator -- two objects under one label',
        (abs(S(TAIL, 'OM', OF, 'instrument_template_lensing_norm_rel') - 0.092581319) < 1e-8
         and SH['Lq5_template_reading_is_nonzero'] is True),
        'template-reading norm %.8f of the denominator'
        % S(TAIL, 'OM', OF, 'instrument_template_lensing_norm_rel'))

    # ── Ⓟ  the peaks ──────────────────────────────────────────────────────────────────────────
    print('\n  Ⓟ  ITEM ③: THE SAME CONSTRUCTION ON THE ACOUSTIC PEAKS')
    print('  ' + '-' * 98)
    pb = SH['blocks'][PEAK]
    arm('Ⓟ⓵ the peak block is `r7946`s own range: `122` TT bins from `ell 406` to `ell 1495`, and '
        'each block`s own factor reproduces a vector`s `chi^2` to `2.22e-16`',
        (int(pb['bins']) == 122 and abs(float(pb['ell_lo']) - 406.0) < 1e-9
         and abs(float(pb['ell_hi']) - 1495.0) < 1e-9
         and float(pb['chi2_through_the_factor_rel']) < 1e-14
         and float(SH['blocks'][TAIL]['chi2_through_the_factor_rel']) < 1e-14),
        '%d bin(s), ell %.0f to %.0f, chi^2 to %.3e'
        % (pb['bins'], pb['ell_lo'], pb['ell_hi'], pb['chi2_through_the_factor_rel']))
    arm('Ⓟ⓶ ⛔ REFUTED AND NEARLY A TIE: lensing`s `Omega_m` peak share is `0.664182026` against '
        '`0.680868245` on the tail, `2.45` per cent lower where I registered it higher.  ⇒ What '
        'holds is stronger -- lensing dominates the codes` disagreement about EQUALLY in both '
        'ranges, so it is not a tail effect the peaks happen to share',
        (abs(S(PEAK, 'OM', OF, 'lensing_potential_reading') - 0.664182026) < 1e-8
         and S(PEAK, 'OM', OF, 'lensing_potential_reading')
         < S(TAIL, 'OM', OF, 'lensing_potential_reading')
         and abs(S(PEAK, 'OM', OF, 'lensing_potential_reading')
                 / S(TAIL, 'OM', OF, 'lensing_potential_reading') - 0.975493) < 1e-4
         and SH['Pq2_as_registered_holds'] is False),
        'peaks %.8f against tail %.8f -- the clause as registered reads REFUTED'
        % (S(PEAK, 'OM', OF, 'lensing_potential_reading'),
           S(TAIL, 'OM', OF, 'lensing_potential_reading')))
    arm('Ⓟ⓷ ⛔ TWO-VALUED, AND BOTH VALUES ARE GIVEN: the damping`s `Omega_m` peak share is '
        '`0.127425795`, BELOW `r7958`s published tail `0.180315899` (HELD as registered) and ABOVE '
        'the repaired tail `0.093623883` (REFUTED like for like).  ⇒ Like for like it is LARGER on '
        'the peaks, and the reason is the DENOMINATOR: the codes disagree far more in the tail',
        (abs(S(PEAK, 'OM', OF, 'damping') - 0.127425795) < 1e-8
         and S(PEAK, 'OM', OF, 'damping') < 0.180315899
         and S(PEAK, 'OM', OF, 'damping') > S(TAIL, 'OM', OF, 'damping')
         and SH['Pq3_as_registered_holds_against_r7958'] is True
         and SH['Pq3_as_registered_holds_like_for_like'] is False),
        'peaks %.8f; against the published %.8f HELD, against the repaired %.8f REFUTED'
        % (S(PEAK, 'OM', OF, 'damping'), 0.180315899, S(TAIL, 'OM', OF, 'damping')))
    arm('Ⓟ⓸ on the peaks the combined `Omega_m` share is `0.668897830`, below one, and `H0`s is '
        '`0.823102503`',
        (abs(S(PEAK, 'OM', OF, 'combined_potential_vector_sum') - 0.668897830) < 1e-8
         and abs(S(PEAK, 'H0', OF, 'combined_potential_vector_sum') - 0.823102503) < 1e-8
         and S(PEAK, 'OM', OF, 'combined_potential_vector_sum') < 1.0),
        'Omega_m %.8f, H0 %.8f'
        % (S(PEAK, 'OM', OF, 'combined_potential_vector_sum'),
           S(PEAK, 'H0', OF, 'combined_potential_vector_sum')))
    arm('Ⓟ⓹ and on the peaks the two lensing readings nearly coincide, because there the same two '
        'vectors are nearly ORTHOGONAL rather than anti-aligned: `cos = +0.072127414`',
        (abs(S(PEAK, 'OM', OF, 'cos_between_the_two_lensing_parts') - 0.072127414) < 1e-8
         and abs(S(PEAK, 'OM', OF, 'lensing_template_reading')
                 - S(PEAK, 'OM', OF, 'lensing_potential_reading')) < 0.01),
        'cos %+.8f; the two readings differ by %.8f'
        % (S(PEAK, 'OM', OF, 'cos_between_the_two_lensing_parts'),
           abs(S(PEAK, 'OM', OF, 'lensing_template_reading')
               - S(PEAK, 'OM', OF, 'lensing_potential_reading'))))

    # ── Ⓒ  item ④ ────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓒ  ITEM ④: WHAT A LIVE LENSING WOULD TAKE, AND WHAT IT WOULD COST')
    print('  ' + '-' * 98)
    arm('Ⓒ⓵ the order`s condition is met -- verdict (b) and a combined tail share above a half -- '
        'so the item is taken rather than declined',
        CO['condition_met'] is True and CO['verdict_from_entry'] == 'b'
        and float(CO['combined_tail_OM_share']) > 0.5,
        'verdict (%s), combined %.8f' % (CO['verdict_from_entry'], CO['combined_tail_OM_share']))
    arm('Ⓒ⓶ ⛔ A PREMISE OF THE ORDER IS CORRECTED: this instrument SOLVES NOTHING PER POINT.  Its '
        'CMB term is a spline over `32` banked rows at `8` sum nodes with a `21`-point operator '
        'grid, so there is no per-point spectrum for a convolution to act on',
        (CO['cmb_term_is_a_spline_over_banked_rows'] is True
         and int(CO['bank']['tracked_lcdm_files']) == 32
         and len(CO['bank']['sum_nodes']) == 8
         and int(CO['bank']['operator_grid_points']) == 21),
        '%d row(s), %d sum node(s), %d operator-grid point(s)'
        % (CO['bank']['tracked_lcdm_files'], len(CO['bank']['sum_nodes']),
           CO['bank']['operator_grid_points']))
    arm('Ⓒ⓷ and the two costs are five orders apart, measured: one evaluation is under `2.00e-04` '
        'and above `1.00e-06` seconds while one CAMB solve returning both spectra is above '
        '`1.00e+00` and below `6.00e+01` seconds',
        (1.00e-06 < float(CO['measured_seconds']['one_instrument_cmb_evaluation']) < 2.00e-04
         and 1.00e+00 < float(CO['measured_seconds']['one_camb_lensed_and_unlensed_solve'])
         < 6.00e+01),
        'evaluation %.6e s, solve %.4f s'
        % (CO['measured_seconds']['one_instrument_cmb_evaluation'],
           CO['measured_seconds']['one_camb_lensed_and_unlensed_solve']))
    miss = [q for q in CO['pieces'] if q['status'].startswith('MISSING')]
    arm('Ⓒ⓸ exactly ONE piece is missing -- the operator`s PARAMETER dependence -- and the piece a '
        'reader would expect to be missing, a per-point convolution, is not needed at all',
        (len(miss) == 1 and 'parameter dependence' in miss[0]['piece']
         and int(EN['modules_probed_for_a_convolution']) == 72
         and EN['convolution_sites'] == []),
        '%d missing piece(s): %r; %d module(s) probed, %d convolution site(s)'
        % (len(miss), [q['piece'] for q in miss], EN['modules_probed_for_a_convolution'],
           len(EN['convolution_sites'])))
    arm('Ⓒ⓹ the price is `8` CAMB solves at the zero node or `168` across the operator grid, ONCE, '
        'and `0.0` seconds added per likelihood evaluation',
        (int(CO['build_cost'][0]['solves']) == 8 and int(CO['build_cost'][1]['solves']) == 168
         and abs(float(CO['per_evaluation_added_cost_seconds']) - 0.0) < 1e-12),
        '%d or %d solve(s); %.1f s or %.1f s at build; %.1f s per evaluation'
        % (CO['build_cost'][0]['solves'], CO['build_cost'][1]['solves'],
           CO['build_cost'][0]['seconds'], CO['build_cost'][1]['seconds'],
           CO['per_evaluation_added_cost_seconds']))
    arm('Ⓒ⓺ ⛔ REFUTED AS FRAMED: the registered pricing compared "one `C_L^phiphi` evaluation" with '
        '"one spectrum solve", and neither is a per-point call in this instrument, so the ratio has '
        'no referent.  The module records that rather than reporting an unmeasurable number',
        CO['Cq2_as_registered_is_measurable'] is False,
        'the registered comparison has no referent in this instrument')
    arm('Ⓒ⓻ and nothing in the instrument was changed: all `4` probed files are byte-identical to '
        'their `HEAD` blobs',
        len(CO['instrument_files_probed']) == 4 and CO['instrument_files_differing'] == [],
        '%d probed, %d differing' % (len(CO['instrument_files_probed']),
                                     len(CO['instrument_files_differing'])))

    # ── Ⓡ  the registration's own record ──────────────────────────────────────────────────────
    print('\n  Ⓡ  THE REGISTRATION`S OWN RECORD, AS DATA RATHER THAN AS PROSE')
    print('  ' + '-' * 98)
    fates = {k: SH[k] for k in sorted(SH) if k.endswith('_as_registered_holds')}
    fates.update({k: SH[k] for k in sorted(SH)
                  if k.endswith('_as_registered_holds_like_for_like')
                  or k.endswith('_as_registered_holds_against_r7958')})
    refuted = sorted(k for k, v in fates.items() if v is False)
    arm('Ⓡ⓵ the refuted registrations are counted off the modules` OWN recorded flags, not off a '
        'sentence of the registration`s prose: `3` flags read false in `share.json` and `1` in '
        '`cost.json`, and every one of them is asserted above in the form the arithmetic supports',
        (len(refuted) == 3 and CO['Cq2_as_registered_is_measurable'] is False),
        '%d false flag(s) in share.json: %r; cost.json pricing measurable: %s'
        % (len(refuted), refuted, CO['Cq2_as_registered_is_measurable']))
    arm('Ⓡ⓶ and the three modules ran `11`, `17` and `7` checks with none failing',
        (int(EN['ran'] and len(EN['ran'])) == 11 and not EN['failed']
         and int(SH['gates_ran']) == 17 and int(SH['gates_failed']) == 0
         and int(CO['gates_ran']) == 7 and int(CO['gates_failed']) == 0),
        'entry %d/%d, share %d/%d, cost %d/%d'
        % (len(EN['ran']), len(EN['failed']), SH['gates_ran'], SH['gates_failed'],
           CO['gates_ran'], CO['gates_failed']))

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed; %d record(s) read' % (len(ARMS), len(FAILS), len(READ)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
