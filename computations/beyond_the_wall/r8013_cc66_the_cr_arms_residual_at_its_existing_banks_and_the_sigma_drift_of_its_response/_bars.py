# -*- coding: utf-8 -*-
"""r8013 (cc66) -- THE TEN BARS OF `PREDICTION.md`, ADJUDICATED, AND NOT ONE OF THEM RE-WORDED.

Reads `delta_cr.json`, `flatness_cr.json` and `loo_cr.json` and says of each registered bar HELD,
REFUTED or NOT MEASURED, with the number beside it.  Seven of the ten were this seat's own
expectations about how large and how rough δ_cr would be, and SIX OF THOSE SEVEN ARE REFUTED: the
`cr` arm's residual is four times `lcdm`'s and still an order of magnitude flatter than its own
spectrum.  The bars are adjudicated as registered, not re-set to fit.

60's `r8014` `cr` bank HAS now landed (`r8015`), so ② ran -- and ②ᶜ found that the repaired leg
banks its two arms at DIFFERENT `DNEFF` (`lcdm` at 0.04437, `cr` at `None`) while 60's new bank sits
at the `lcdm`/CAMB value.  ②'s comparison therefore straddles an N_eff change as well as a Σ change,
and **(h) and (i) stay NOT MEASURED -- now WITH their numbers reported** rather than for want of a
bank.  Neither is read as held on a comparison the register did not ask for.

    python3 _bars.py           writes `bars_cr.json`
"""
import glob
import io
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
KEYS4 = ('H0', 'OM', 'WB', 'NS')
VERDICTS = []

#: ③'s recommendation, stated here as DATA so that bar (j) is adjudicated against what ③ actually
#: says and not against a paraphrase of it.  `RESULT.md` carries the same words.
RECOMMENDATION = dict(
    construction='the ABSOLUTE residual with a Sigma-dependent response -- the first of the three 69 '
                 'names -- because (1) shows the direction stencil is the cheap axis on cr and the '
                 'Sigma axis is the dear one, which is the OPPOSITE diagnosis from lcdm',
    precondition='BUT NOTHING SHOULD BE BUILT ON THE PRESENT cr BANKS AT ALL, because (2)c found '
                 'the repaired leg banks its two arms at different DNEFF -- lcdm at 0.04437234, cr '
                 'at None -- and the control is at CAMB\'s own 3.044, so delta_cr as (1) measured '
                 'it is in the majority an N_eff mismatch and not the arm. The first ask is a '
                 'MATCHED REBANK of the cr arm at DNEFF = 0.04437234, not a new sum',
    rebank_points=14,
    rebank_instrument_solves=28,
    rebank_hours_one_wide='about 17 to 19 hours one-wide, at r8014\'s own 2100 to 2460 '
                          'seconds a leg',
    rebank_camb_solves_here=14,
    minimum_for_item_two='10 of those 14 -- the eight Sigma = 0 directions and the centre at '
                         'Sigma = 0 and 0.30 -- which with 60\'s r8014 points already banked makes '
                         'the Sigma-drift a within-setting difference: 20 instrument solves, about '
                         '12 to 14 hours one-wide',
    needs_independent_validation=True,
    further_sum='AFTER the rebank, the eight cr directions at a SECOND nonzero sum, Sigma = 0.15, so '
                'that 60\'s r8014 Sigma = 0.30 points can be the fitting set and these the '
                'validation set, or the other way round',
    instrument_solves=16,
    camb_solves_here=8,
    also='two further cr sum nodes between 0.30 and 0.60, where the held-out spline error is worst '
         '(0.4688 sigma extrapolating to 0.60 against 0.0620 interpolating to 0.30)',
    also_instrument_solves=4)


def bar(letter, text, verdict, got):
    VERDICTS.append(dict(bar=letter, text=text, verdict=verdict, measured=got))
    print('  [%-11s] (%s) %s\n        %s' % (verdict, letter, text, got))


def main():
    print(__doc__)
    print('=' * 104)
    D = json.load(io.open(os.path.join(HERE, 'delta_cr.json'), encoding='utf-8'))
    F = json.load(io.open(os.path.join(HERE, 'flatness_cr.json'), encoding='utf-8'))
    L = json.load(io.open(os.path.join(HERE, 'loo_cr.json'), encoding='utf-8'))
    V = json.load(io.open(os.path.join(HERE, 'validation_cr.json'), encoding='utf-8'))
    G = json.load(io.open(os.path.join(HERE, 'legs_cr.json'), encoding='utf-8'))
    P, S, FD = D['points'], F['size'], F['directions']
    c = S['centre']
    factors = {k: FD[k]['factor'] for k in KEYS4}
    fmin = min(factors.values())
    fmin_k = min(KEYS4, key=lambda k: factors[k])
    sfac = F['sum']['factor']

    # ── (a) ────────────────────────────────────────────────────────────────────────────────────
    bar('a', 'δ_cr AT THE cr CENTRE EXCEEDS lcdm\'s BY A FACTOR 10 IN THE MAX NORM: '
        'max|δ|/σ > 2.0 against (62)\'s 0.1993',
        'HELD' if c['max_sigma'] > 2.0 else 'REFUTED',
        'max|δ|/σ = %.4f (bar > 2.0). It is %.2f times lcdm\'s, not ten: the arm\'s departure from '
        'CAMB-LCDM at the banked centre is FOUR FIFTHS of one data sigma in its worst bin, where '
        'this seat registered more than two.' % (c['max_sigma'], c['max_sigma'] / 0.1993))

    # ── (b) ────────────────────────────────────────────────────────────────────────────────────
    bar('b', 'AND EXCEEDS 100 IN chi2 OVER THE 555 BINS against (62)\'s 1.912',
        'HELD' if c['chi2'] > 100.0 else 'REFUTED',
        'chi2(δ) = %.3f (bar > 100), which is %.1f times lcdm\'s and still under half the bar. In '
        'chi2 the arm IS plainly distinguishable from CAMB-LCDM -- 53 units on 555 bins -- but not '
        'by the margin registered.' % (c['chi2'], c['chi2'] / 1.912))

    # ── (c) ────────────────────────────────────────────────────────────────────────────────────
    bar('c', 'NO cr POINT OF THE 14 IS AS SMALL AS lcdm\'s WORST OF 22: every point > 0.4585 σ',
        'HELD' if S['min_sigma'] > 0.4585 else 'REFUTED',
        'the smallest of the 14 is %.4f σ (bar > 0.4585), and the largest %.4f σ at %s. Every '
        'banked cr point is further from CAMB than lcdm\'s worst, so the separation is uniform '
        'across the stencil rather than concentrated anywhere.'
        % (S['min_sigma'], S['worst_sigma']['value'], S['worst_sigma']['key']))

    # ── (d) ────────────────────────────────────────────────────────────────────────────────────
    bar('d', 'THE LENSING HALF AT THE cr CENTRE EXCEEDS 1.0 BANDPOWER SIGMA against (62)\'s 0.5750',
        'HELD' if c['bp_sigma'] > 1.0 else 'REFUTED',
        'the worst of the nine bandpowers is %.4f σ (bar > 1.0) -- SMALLER than lcdm\'s own 0.5750 '
        'at its centre. The lensing half of the arm is closer to CAMB-LCDM than the polarisation '
        'half is, which this seat did not expect and does not explain here. The worst over all 14 '
        'is %.4f at %s.' % (c['bp_sigma'], S['worst_bp']['value'], S['worst_bp']['key']))

    # ── (e) ────────────────────────────────────────────────────────────────────────────────────
    bar('e', 'δ_cr IS NOT FLAT THE WAY lcdm\'s WAS: the flatness factor is BELOW 10 on at least '
        'one of the four directions, against lcdm\'s 59.9 / 55.7 / 65.2 / 327.7',
        'HELD' if fmin < 10.0 else 'REFUTED',
        'the smallest factor is %.2f on %s (bar < 10); all four are '
        % (fmin, fmin_k) + ', '.join('%s %.2f' % (k, factors[k]) for k in KEYS4)
        + '. δ_cr is 2.9 to 4.5 times less flat than lcdm\'s δ and still 19 to 73 times flatter '
          'than the cr spectrum itself: the direction stencil carries δ_cr an order of magnitude '
          'more easily than it carries the spectrum.')

    # ── (f) ────────────────────────────────────────────────────────────────────────────────────
    bar('f', 'AND THE Σ FLATNESS FACTOR IS BELOW 10 between Σ = 0 and Σ = 0.30, against lcdm\'s 58.7',
        'HELD' if sfac < 10.0 else 'REFUTED',
        'the Σ factor is %.2f (bar < 10): δ_cr moves %.4f σ where the cr spectrum moves %.4f.'
        % (sfac, F['sum']['delta'], F['sum']['spectrum']))

    # ── (g) ────────────────────────────────────────────────────────────────────────────────────
    bar('g', 'THE STRONG FORM: for at least one direction the factor is BELOW 2, i.e. δ_cr carries '
        'at least half of that direction\'s whole response',
        'HELD' if fmin < 2.0 else 'REFUTED',
        'the smallest factor is %.2f (bar < 2), so δ_cr carries at most %.1f per cent of any one '
        'direction\'s response. The banks are NOT doing the physics direction by direction; the '
        'arm\'s departure is nearly constant across the stencil.' % (fmin, 100.0 / fmin))

    # ── (h) and (i) ────────────────────────────────────────────────────────────────────────────
    neff = G['moves'][0]
    why = ("60's r8014 cr bank landed at r8015, so ② RAN -- but ②ᶜ found the repaired leg banks its "
           "two arms at different DNEFF (lcdm 0.04437, cr None) while that new bank sits at the "
           "lcdm/CAMB value, so the Sigma = 0 stencil and the Sigma = 0.30 points differ in N_eff "
           "as well as in Sigma. Moving the CONTROL's N_eff from 3.044 to 3.0 and nothing else is "
           "worth %.4f sigma and %.3f chi2 at the cr centre, %.1f%% of delta_cr's own max norm "
           "there. The registered comparison is a Sigma-drift; this one is not it."
           % (neff['max_sigma'], neff['chi2'], 100.0 * neff['share_of_delta_max']))
    dr = max(V['drift'], key=lambda d: d['first_order_ratio'])
    bar('h', 'δ_cr\'s FIRST-ORDER RESPONSE DRIFTS BY MORE THAN ITS OWN SIZE between Σ = 0 and '
        'Σ = 0.30, as it did by 2.58 on lcdm', 'NOT MEASURED',
        'the number IS reported: the worst first-order ratio is %.4f on %s (bar > 1.00, lcdm 2.58), '
        'the response moving %.4f sigma on a response of %.4f, and all four keys read %s. A '
        'sign-independent leg offset cancels exactly out of an antisymmetric response, but the '
        'offset\'s OWN odd part across each +/- pair does not, and the ratio sits %.1f%% above its '
        'own bar -- too close to call across a setting change. %s'
        % (dr['first_order_ratio'], dr['key'], dr['first_order_drift_sigma'],
           dr['first_order_scale_sigma'],
           ', '.join('%s %.4f' % (d['key'], d['first_order_ratio']) for d in V['drift']),
           100.0 * (dr['first_order_ratio'] - 1.0), why))
    vf, va = V['verdict']['fractional'], V['verdict']['absolute']
    bar('i', 'AND ⓪ᵇ DOES NOT RETURN ACCEPT ON EITHER READING', 'NOT MEASURED',
        'the number IS reported: ⓪ᵇ returns %s on the fractional reading (worst %.4f sigma, %.3f '
        'chi2, %.4f bandpower sigma) and %s on the absolute one (worst %.4f sigma, %.3f chi2, '
        '%.4f bandpower sigma), against ACCEPT at 0.10 / 1.0 / 0.10 and REJECT past 0.30 / 9.0, and '
        'the residual-over-spectrum factor is %.2f and %.2f -- BELOW ONE, so delta carries no '
        'advantage over the full cr spectrum at these points. The narrow words of this bar are '
        'satisfied, but the REJECT is dominated by the even offset between the two legs -- one '
        'common vector, pairwise correlation %.4f to %.4f across the four directions, %.4f '
        'sigma in max -- and NOT by the expansion, so it is not counted as held. %s'
        % (vf['call'], vf['worst_max_sigma'], vf['worst_chi2'], vf['worst_bp_sigma'],
           va['call'], va['worst_max_sigma'], va['worst_chi2'], va['worst_bp_sigma'],
           vf['worst_factor_sigma'], va['worst_factor_sigma'],
           V['common_even']['corr_lo'], V['common_even']['corr_hi'],
           V['common_even']['max_sigma'], why))

    # ── (j) ────────────────────────────────────────────────────────────────────────────────────
    R = RECOMMENDATION
    bar('j', '③ NAMES A CONSTRUCTION REQUIRING A VALIDATION SET INDEPENDENT OF ITS FITTING SET, '
        'and therefore a further sum, with its solve count stated',
        'HELD' if (R['needs_independent_validation'] and R['further_sum']
                   and R['instrument_solves']) else 'REFUTED',
        '③ recommends %s. %s -- %d points, %d instrument solves, %s, and %d CAMB '
        'solves here; the minimum for ② alone is %s. It then needs an independent validation set: '
        '%s -- %d instrument solves on 60\'s machine and %d CAMB solves here, plus %s (%d further '
        'instrument solves).'
        % (R['construction'], R['precondition'], R['rebank_points'],
           R['rebank_instrument_solves'], R['rebank_hours_one_wide'],
           R['rebank_camb_solves_here'], R['minimum_for_item_two'], R['further_sum'],
           R['instrument_solves'], R['camb_solves_here'], R['also'],
           R['also_instrument_solves']))

    held = sum(1 for v in VERDICTS if v['verdict'] == 'HELD')
    ref = sum(1 for v in VERDICTS if v['verdict'] == 'REFUTED')
    nm = sum(1 for v in VERDICTS if v['verdict'] == 'NOT MEASURED')
    print('\n  %d HELD, %d REFUTED, %d NOT MEASURED of %d bars' % (held, ref, nm, len(VERDICTS)))
    out = dict(revision='r8013', arm='cr', bars=VERDICTS, held=held, refuted=ref,
               not_measured=nm, recommendation=RECOMMENDATION,
               second_item=dict(verdict=V['verdict'], drift=V['drift'],
                                worst_first_order_ratio=V['worst_first_order_ratio'],
                                legs_split=G['arms_split'], neff_move=G['moves'][0]),
               flatness=dict(parameters=factors, min_factor=fmin, min_key=fmin_k, sum=sfac))
    with io.open(os.path.join(HERE, 'bars_cr.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
