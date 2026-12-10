"""P15 ⌗ r7976 (60) — THE INSTRUMENT'S CMB TERM DOES NOT GAIN FROM RAISING `Σ`. `Σ` ALONE COSTS IT
`+3.854`, `ω_b` AND `Ω_m` PAY THE WHOLE FALL, AND THE PULL THE `Σ = 0` RESIDUAL DOES HAVE SITS IN `TE`
BELOW `ℓ 800` RATHER THAN IN THE DAMPING TAIL.

COMPUTES: nothing physical.  This receipt imports no model, spends no CAMB solve, forms no response
and pins no parameter.  Every figure is RE-DERIVED from `r7976`'s own two committed records, and each
numeric literal is written INLINE in its own two-sided comparison, because a module-level name is not
a literal the figure gate can see and a one-sided inequality is not a pin.

⛭ WHY IT READS RECORDS.  The split and the projection need `model6` and `model3` wired with the
lensing switch, `RUNG` and `POL_DIR` that are all read at IMPORT, and item ③ spent a CAMB solve under
a registered bound of two.  ⇒ The receipt rebuilds every reading from the records so it runs where
the suite runs it, and the trackedness of what it reads is the whole of its binding.

⛭⛭ ** WHAT IT ASSERTS, AND SIX OF THE ARMS ARE THIS SEAT'S OWN REGISTERED CALLS COMING BACK AGAINST
IT. **
  ⒜ ⛔ The order's premise is withdrawn: `Σ` ALONE **raises** the CMB term by `+3.85359585`, and the
    whole `-1.16358426` fall is the compensators' `-5.01718010`.
  ⒝ ⛔ `ω_b` is the largest payer and `n_s` the smallest, refuting this seat's `Ⓞ⓵` -- while `n_s` is
    the LARGEST MOVER of the four in grid steps.  The size of a move is not the size of a payment.
  ⒞ ⛔ `H0` CHARGES the CMB term while the share is negative, so only three of the four pay it.
  ⒟ ⛔ The pull sits in `TE` below `ℓ 800`, refuting both `Ⓡ⓵` (`TT`) and `Ⓡ⓶` (the damping tail),
    and the two independent block readings AGREE on both rankings.
  ⒠ ⛔ The projection PAYS, refuting `Ⓡ⓷` -- and the contradiction with ⒜ is a change of clock and
    not a sign slip: the gradient at `Σ = 0` is negative and the term dips to `-0.42594354` at
    `Σ = 0.030` before it climbs.
  ⒡ `89` per cent of the pull is a ONE-COSMOLOGY code-to-code shape difference, and `Δ`'s sign is
    OPPOSITE the residual's, which is what leaves the reference's own residual at `11` per cent of it.

⛔ AND TWO NON-IMPLICATIONS ARE ASSERTED AS GUARDS rather than mentioned:
  ⓵ item ③ is **NOT** the object `r7975` registered -- that one needs `cc66`'s own `Σ = 0` best-fit
    spectra (`㊺ ②`), which is unanswered and banked nowhere -- so the receipt asserts that the
    record SAYS SO, because a substituted object that is not labelled is how a cross-model
    comparison becomes a finding; and
  ⓶ the `Σ = 0` quadratic is **not** a model of the `0` to `0.060` range (`11.2x` out on the dip,
    `2.14x` on the chord), so the reconciliation of ⒜ with ⒠ is qualitative, and the arm asserts the
    limit rather than the agreement.
"""
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R76 = glob.glob(os.path.join(BW, 'r7976_60_*'))[0]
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


SP = rd(os.path.join(R76, 'split.json'))
PJ = rd(os.path.join(R76, 'project.json'))


def main():
    print(__doc__)
    print('=' * 100)

    # ── ① the fall, split ──────────────────────────────────────────────────────────────────────
    print('\n  ①  THE FALL: Σ ALONE AGAINST THE COMPENSATORS')
    print('  ' + '-' * 98)
    print('    total %+.8f   Sigma alone %+.8f   compensators %+.8f'
          % (SP['total'], SP['sigma_alone'], SP['compensators']))
    arm('Ⓐ⓵ ⛔ THE ORDER`S PREMISE IS WITHDRAWN: `Σ` ALONE RAISES the CMB term by `+3.85359585`, and '
        'the whole `-1.16358426` fall is the compensators` `-5.01718010` -- so the term does not '
        'gain from `Σ` at all',
        abs(SP['sigma_alone'] - 3.85359585) < 5e-08
        and abs(SP['compensators'] - (-5.01718010)) < 5e-08
        and abs(SP['total'] - (-1.16358426)) < 5e-08
        and SP['sigma_alone'] > 0.0 and SP['compensators'] < 0.0,
        'Sigma alone %+.8f, compensators %+.8f, total %+.8f'
        % (SP['sigma_alone'], SP['compensators'], SP['total']))
    arm('Ⓐ⓶ and the split CLOSES: both closures are exactly `0.000e+00` and the total reproduces '
        '`r7974` ②`s recorded fall to `1.737e-09` relative',
        float(SP['closure_compensators']) == 0.0 and float(SP['closure_total']) == 0.0
        and abs(SP['relative_against_r7974'] - 1.737e-09) < 5e-12
        and SP['relative_against_r7974'] < 1e-06,
        'closures %.3e / %.3e, against r7974 %.3e'
        % (SP['closure_compensators'], SP['closure_total'], SP['relative_against_r7974']))

    bp, st = SP['by_parameter'], SP['steps_in_grid_units']
    print('    omega_b %+.8f (step %+.8f)   Omega_m %+.8f (step %+.8f)'
          % (bp['WB'], st['WB'], bp['OM'], st['OM']))
    print('    H0      %+.8f (step %+.8f)   n_s     %+.8f (step %+.8f)   interaction %+.8f'
          % (bp['H0'], st['H0'], bp['NS'], st['NS'], SP['interaction']))
    arm('Ⓑ⓵ ⛔ `Ⓞ⓵` REFUTED: `ω_b` is the largest payer at `-3.95238392` and `n_s` the SMALLEST at '
        '`-0.23484716`, while `n_s` is the LARGEST MOVER of the four at `+0.15168082` grid steps '
        'against `ω_b`s `+0.10009357` -- the size of a parameter`s move is not the size of its '
        'payment',
        abs(bp['WB'] - (-3.95238392)) < 5e-08 and abs(bp['NS'] - (-0.23484716)) < 5e-08
        and abs(st['NS'] - 0.15168082) < 5e-08 and abs(st['WB'] - 0.10009357) < 5e-08
        and SP['largest'] == 'WB' and SP['the_tilt_is_the_smallest'] is True
        and abs(st['NS']) > abs(st['WB']),
        'omega_b %+.8f on %+.8f steps; n_s %+.8f on %+.8f steps'
        % (bp['WB'], st['WB'], bp['NS'], st['NS']))
    arm('Ⓑ⓶ ⛔ `Ⓞ⓶` REFUTED: the pair that carries it is the GEOMETRIC one -- `ω_b` with `Ω_m` take '
        '`76.63` per cent of the magnitude against the registered `n_s`/`ω_b` pair`s `43.90`',
        abs(SP['wb_plus_om_share_of_magnitude'] - 0.766276) < 5e-06
        and abs(SP['ns_plus_wb_share_of_magnitude'] - 0.439046) < 5e-06
        and SP['wb_plus_om_share_of_magnitude'] > 0.5
        and SP['ns_plus_wb_share_of_magnitude'] < 0.5,
        'omega_b+Omega_m %.6f against n_s+omega_b %.6f'
        % (SP['wb_plus_om_share_of_magnitude'], SP['ns_plus_wb_share_of_magnitude']))
    arm('Ⓑ⓷ ⛔ `H0` CHARGES this term rather than paying it, `+1.99420147` against a share of '
        '`-5.01718010`, so only three of the four compensators move the CMB term the way the '
        'profile wants',
        abs(bp['H0'] - 1.99420147) < 5e-08 and SP['h0_charges_the_cmb_term'] is True
        and bp['H0'] * SP['compensators'] < 0.0,
        'H0 %+.8f against a share of %+.8f' % (bp['H0'], SP['compensators']))
    arm('Ⓑ⓸ the interaction remainder `+0.53152277` is smaller than the largest single share, so a '
        'single parameter CAN be named as the payer rather than the four only working jointly',
        abs(SP['interaction'] - 0.53152277) < 5e-08
        and abs(SP['interaction']) < abs(bp['WB']),
        'interaction %+.8f against omega_b %+.8f' % (SP['interaction'], bp['WB']))
    arm('Ⓑ⓹ and the `FOURPI` halving is INERT on this term, bit-identically, because the term '
        'profiles its own amplitude -- `539.01715581` and `537.85357155` either way, so no number '
        'in ① is read on the halved model every crossing in the record is read on',
        SP['halving_is_inert_on_the_cmb_term'] is True
        and abs(SP['cmb_at_lo'] - 539.01715581) < 5e-08
        and abs(SP['cmb_at_hi'] - 537.85357155) < 5e-08,
        '%.8f and %.8f, inert %s'
        % (SP['cmb_at_lo'], SP['cmb_at_hi'], SP['halving_is_inert_on_the_cmb_term']))

    # ── ② the projection ──────────────────────────────────────────────────────────────────────
    print('\n  ②  THE Σ = 0 RESIDUAL ON THE COMPENSATOR-PROJECTED Σ DIRECTION')
    print('  ' + '-' * 98)
    ad, br = PJ['additive'], PJ['block_restricted']
    print('    surviving the span %.6f   projection %+.8f   raw %+.8f'
          % (PJ['sigma_fraction_surviving_the_compensators'], PJ['projection_total'],
             PJ['projection_on_the_raw_sigma_direction']))
    arm('Ⓒ⓵ the compensators and the amplitude absorb `97.4` per cent of the whitened `Σ` '
        'direction: only `2.5956` per cent of it survives the span',
        abs(PJ['sigma_fraction_surviving_the_compensators'] - 0.0259559) < 5e-07
        and PJ['sigma_fraction_surviving_the_compensators'] < 0.05,
        '%.6f of it survives' % PJ['sigma_fraction_surviving_the_compensators'])
    arm('Ⓒ⓶ and the reading rests on a real projector and a real amplitude convention: idempotent '
        'to `1.443e-15`, annihilating the span to `8.827e-16`, the residual `F`-orthogonal to the '
        'model to `-1.561e-14`, and the unit direction the SAME vector built from the bare or the '
        'fitted response, `3.254e-14` apart',
        PJ['projector_idempotent'] < 1e-10 and PJ['projector_annihilates_the_span'] < 1e-10
        and abs(PJ['residual_is_F_orthogonal_to_the_model']) < 1e-10
        and PJ['amplitude_convention_moves_the_direction_by'] < 1e-10,
        'idempotent %.3e, span %.3e, r F m %.3e, convention %.3e'
        % (PJ['projector_idempotent'], PJ['projector_annihilates_the_span'],
           PJ['residual_is_F_orthogonal_to_the_model'],
           PJ['amplitude_convention_moves_the_direction_by']))
    arm('Ⓒ⓷ ⛔ `Ⓡ⓵` AND `Ⓡ⓶` REFUTED: the pull is largest in `TE` at `+0.61803834` against `TT`s '
        '`+0.33788532`, with `EE` pulling the OTHER way at `-0.16448913`; and largest below '
        '`ℓ 800` at `+0.62620458` against the damping tail`s `+0.21384706` -- so the tail where '
        '`r7960` and `r7970` put the code-to-code RESPONSE disagreement is not where the residual`s '
        'own pull sits',
        abs(ad['by_spectrum']['TE'] - 0.61803834) < 5e-08
        and abs(ad['by_spectrum']['TT'] - 0.33788532) < 5e-08
        and abs(ad['by_spectrum']['EE'] - (-0.16448913)) < 5e-08
        and abs(ad['by_range']['ell < 800'] - 0.62620458) < 5e-08
        and abs(ad['by_range']['ell > 1500'] - 0.21384706) < 5e-08
        and PJ['additive_largest_spectrum'] == 'TE'
        and PJ['additive_largest_range'] == 'ell < 800'
        and ad['by_spectrum']['EE'] * PJ['projection_total'] < 0.0,
        'TE %+.8f, TT %+.8f, EE %+.8f;  <800 %+.8f, >1500 %+.8f'
        % (ad['by_spectrum']['TE'], ad['by_spectrum']['TT'], ad['by_spectrum']['EE'],
           ad['by_range']['ell < 800'], ad['by_range']['ell > 1500']))
    arm('Ⓒ⓸ and the ranking is not an artefact of one construction: the exactly additive split '
        'closes on the whole projection at `0.000e+00`, and the independent block-restricted '
        'reading -- each block whitened by its own factor -- agrees on BOTH rankings, `TE` '
        '`+0.91420947` and `ℓ < 800` `+0.85512938`',
        float(PJ['additive_closes_to']) == 0.0
        and abs(br['TE'] - 0.91420947) < 5e-08 and abs(br['ell < 800'] - 0.85512938) < 5e-08
        and PJ['block_restricted_largest_spectrum'] == PJ['additive_largest_spectrum']
        and PJ['block_restricted_largest_range'] == PJ['additive_largest_range'],
        'closes %.3e;  additive %s / %s against restricted %s / %s'
        % (PJ['additive_closes_to'], PJ['additive_largest_spectrum'],
           PJ['additive_largest_range'], PJ['block_restricted_largest_spectrum'],
           PJ['block_restricted_largest_range']))
    lad = PJ['sigma_alone_ladder']
    arm('Ⓒ⓹ ⛔ `Ⓡ⓷` REFUTED AND THE CONTRADICTION WITH ① IS A CHANGE OF CLOCK, NOT A SIGN SLIP: the '
        'projection PAYS at `+0.79143453`, the gradient of the term along `Σ` alone at `Σ = 0` is '
        '`-13.412769` per eV with the same sign, and the measured term DIPS to `-0.42594354` at '
        '`Σ = 0.030` eV before climbing to `+3.85359585` at `0.060` -- so `Σ` alone would put the '
        'CMB term`s own minimum at `0.030`, and the compensators are what move it to `0.060`',
        abs(PJ['projection_total'] - 0.79143453) < 5e-08 and PJ['projection_total'] > 0.0
        and abs(PJ['sigma_alone_gradient_per_eV'] - (-13.412769)) < 5e-06
        and PJ['sigma_alone_gradient_per_eV'] < 0.0
        and abs(PJ['sigma_alone_measured_dip_depth'] - (-0.42594354)) < 5e-08
        and abs(float(PJ['sigma_alone_measured_dip_at_eV']) - 0.030) < 5e-08
        and abs(lad['0.06'] - 3.85359585) < 5e-08 and lad['0.03'] < 0.0 < lad['0.06'],
        'projection %+.8f, gradient %+.6f per eV, dip %+.8f at %.3f eV, chord %+.8f'
        % (PJ['projection_total'], PJ['sigma_alone_gradient_per_eV'],
           PJ['sigma_alone_measured_dip_depth'], float(PJ['sigma_alone_measured_dip_at_eV']),
           lad['0.06']))
    arm('Ⓒ⓺ ⛔ AND THE LIMIT IS ASSERTED RATHER THAN THE AGREEMENT: the `Σ = 0` quadratic is NOT a '
        'model of this range -- it puts the dip `11.2x` too close in and its chord to `0.060` is '
        '`2.14x` too large, `+8.231380` against `+3.853596` -- so the reconciliation of ① with ② is '
        'QUALITATIVE, the sign at the origin and the dip, and nothing more',
        abs(PJ['quadratic_understates_the_dip_location_by'] - 11.228287) < 5e-06
        and abs(PJ['quadratic_overstates_the_chord_by'] - 2.136026) < 5e-06
        and abs(PJ['sigma_alone_quadratic_prediction_at_006'] - 8.231380) < 5e-06
        and PJ['quadratic_understates_the_dip_location_by'] > 3.0,
        'dip %.6fx out, chord %.6fx large (%+.6f against %+.6f)'
        % (PJ['quadratic_understates_the_dip_location_by'],
           PJ['quadratic_overstates_the_chord_by'],
           PJ['sigma_alone_quadratic_prediction_at_006'], lad['0.06']))

    # ── ③ the two codes at zero mass ──────────────────────────────────────────────────────────
    print('\n  ③  THE TWO CODES AT ONE COSMOLOGY, AT ZERO MASS')
    print('  ' + '-' * 98)
    da = PJ['delta_additive']
    print('    Delta`s projection %+.8f   = %.6f of the residual`s   reference keeps %+.8f'
          % (PJ['delta_projection'], PJ['delta_over_residual_projection'],
             PJ['reference_residual_projection']))
    arm('Ⓓ⓵ ⛔ ITEM ③ IS NOT THE OBJECT `r7975` REGISTERED, AND THE RECORD SAYS SO: that one needs '
        '`cc66`s own `Σ = 0` best-fit spectra (`㊺ ②`), which is unanswered and banked nowhere, so '
        'the registered form is carried as OWED and what ran is a ONE-COSMOLOGY code-to-code '
        'comparison at the instrument`s own `Σ = 0` optimum with no fit on either side',
        PJ['item3_is_not_the_registered_object'] is True
        and '㊺' in PJ['item3_owed_on']
        and float(PJ['shared_point']['Sigma']) == 0.0
        and abs(PJ['shared_point']['H0'] - 68.0372665) < 5e-07
        and abs(PJ['shared_point']['OM'] - 0.30267205) < 5e-09,
        'owed on %s;  the shared point Sigma %.4f H0 %.6f Omega_m %.6f'
        % (PJ['item3_owed_on'], PJ['shared_point']['Sigma'], PJ['shared_point']['H0'],
           PJ['shared_point']['OM']))
    arm('Ⓓ⓶ `89` per cent of the pull is that shape difference: `Δ`s projection is `-0.70424672` '
        'against the residual`s `+0.79143453`, `0.889836` of it in magnitude, on all `555` bins of '
        'the mask and for ONE CAMB solve of the two the bound allowed',
        abs(PJ['delta_projection'] - (-0.70424672)) < 5e-08
        and abs(PJ['delta_over_residual_projection'] - 0.889836) < 5e-06
        and PJ['delta_over_residual_projection'] > 0.5
        and int(PJ['bins']) == 555 and int(PJ['camb_solves']) == 1,
        'Delta %+.8f, %.6f of it, %d bins, %d solve(s)'
        % (PJ['delta_projection'], PJ['delta_over_residual_projection'], PJ['bins'],
           PJ['camb_solves']))
    arm('Ⓓ⓷ ⛔ `Ⓓ⓷` REFUTED AND THE REFUTATION IS THE FINDING: `Δ`s sign is OPPOSITE the residual`s, '
        'which is exactly what leaves the reference`s own residual at the SAME parameters holding '
        'only `+0.08718781` -- `11.02` per cent of the instrument`s pull -- so with the two codes` '
        '`Σ` responses aligned at `+0.996` (`r7969`) it is the INSTRUMENT`s zero-mass spectrum that '
        'carries a pull along `Σ` and the reference`s that does not',
        PJ['delta_projection'] * PJ['projection_total'] < 0.0
        and abs(PJ['reference_residual_projection'] - 0.08718781) < 5e-08
        and abs(PJ['reference_keeps_this_fraction_of_the_pull'] - 0.110164) < 5e-06
        and PJ['reference_keeps_this_fraction_of_the_pull'] < 0.2,
        'reference keeps %+.8f = %.6f of %+.8f'
        % (PJ['reference_residual_projection'],
           PJ['reference_keeps_this_fraction_of_the_pull'], PJ['projection_total']))
    arm('Ⓓ⓸ ⛔ `Ⓓ⓶` REFUTED IN HALF, and the unexplained part is carried rather than smoothed: `Δ` '
        'and the residual AGREE on the `ℓ` range, both largest below `ℓ 800` at `-1.12352216` and '
        '`+0.62620458`, and PART on the spectrum -- `Δ`s largest block is `TT` at `-0.52180476` '
        'against the residual`s `TE`, so the block that holds the pull is not the block where the '
        'two codes most disagree',
        abs(da['by_range']['ell < 800'] - (-1.12352216)) < 5e-08
        and abs(da['by_spectrum']['TT'] - (-0.52180476)) < 5e-08
        and PJ['delta_largest_range'] == PJ['additive_largest_range']
        and PJ['delta_largest_spectrum'] == 'TT'
        and PJ['delta_largest_spectrum'] != PJ['additive_largest_spectrum'],
        'Delta %s / %s against the residual %s / %s'
        % (PJ['delta_largest_spectrum'], PJ['delta_largest_range'],
           PJ['additive_largest_spectrum'], PJ['additive_largest_range']))

    # ── Ⓔ the discipline the records carry ─────────────────────────────────────────────────────
    print('\n  Ⓔ  WHAT THE RECORDS SAY ABOUT THEIR OWN DISCIPLINE')
    print('  ' + '-' * 98)
    arm('Ⓔ⓵ ⛔ ITEM ①`s TWO HALVES WERE SEEN BEFORE THE REGISTER WAS PUSHED, and the record carries '
        'that rather than hiding it: `split.json` declares itself NOT blind and says which numbers '
        'it saw, while the per-parameter split it is read for stayed blind',
        SP['blind'] is False and 'unregistered probe' in SP['blind_note']
        and 'per-parameter' in SP['blind_note'],
        'blind %s -- %s' % (SP['blind'], SP['blind_note']))
    arm('Ⓔ⓶ and EIGHT registered calls were refuted across the two records with every one of them '
        'restated by a gate that ran and passed, which is what the modules` own `Ⓔ⓵` asserts: no '
        'refutation is logged with nothing standing where the refuted sentence stood',
        len(SP['refuted']) == 2 and len(PJ['refuted']) == 6
        and SP['failed'] == [] and PJ['failed'] == []
        and all(by for by in list(SP['refuted'].values()) + list(PJ['refuted'].values())),
        '%d + %d refuted, 0 failed across both records'
        % (len(SP['refuted']), len(PJ['refuted'])))
    arm('Ⓔ⓷ and the bounds held: ONE CAMB solve of the two registered, no envelope run and no '
        'minimisation, with the `Σ` response norm stable to `0.85` per cent across a `4x` step '
        'range so the direction is not a step artefact',
        int(PJ['camb_solves']) == 1
        and abs(PJ['sigma_response_step_spread'] - 0.0084818) < 5e-07
        and PJ['sigma_response_step_spread'] < 0.01
        and abs(PJ['h_sigma'] - 0.01) < 1e-12 and abs(PJ['h_x'] - 1e-03) < 1e-15,
        '%d solve(s); the response norm spread %.6f across h = 0.005, 0.01, 0.02'
        % (PJ['camb_solves'], PJ['sigma_response_step_spread']))

    print('\n' + '=' * 100)
    print('  %d arm(s), %d failed; %d record(s) read' % (len(ARMS), len(FAILS), len(READ)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    for p in sorted(set(READ)):
        print('    read: %s' % p)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
