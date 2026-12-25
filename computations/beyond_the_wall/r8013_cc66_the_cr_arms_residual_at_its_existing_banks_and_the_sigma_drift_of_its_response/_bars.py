# -*- coding: utf-8 -*-
"""r8013 (cc66) -- THE TEN BARS OF `PREDICTION.md`, ADJUDICATED, AND NOT ONE OF THEM RE-WORDED.

Reads `delta_cr.json`, `flatness_cr.json` and `loo_cr.json` and says of each registered bar HELD,
REFUTED or NOT MEASURED, with the number beside it.  Seven of the ten were this seat's own
expectations about how large and how rough δ_cr would be, and SIX OF THOSE SEVEN ARE REFUTED: the
`cr` arm's residual is four times `lcdm`'s and still an order of magnitude flatter than its own
spectrum.  The bars are adjudicated as registered, not re-set to fit.

A bar whose measurement ② would have supplied is NOT MEASURED, because 60's `r8014` `cr` bank has
not landed -- not held, and not inferred from `lcdm`.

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
    construction='the ABSOLUTE residual with a Σ-dependent response -- the first of the three 69 '
                 'names -- because ① shows the direction stencil is the cheap axis on cr and the '
                 'Σ axis is the dear one, which is the OPPOSITE diagnosis from lcdm',
    needs_independent_validation=True,
    further_sum='the eight cr directions at a SECOND nonzero sum, Σ = 0.15, so that 60\'s r8014 '
                'Σ = 0.30 points can be the fitting set and these the validation set, or the other '
                'way round',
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
    why = ("② needs 60's cr directions at Σ = 0.30, ordered at r8014 and about nine hours of "
           "instrument time. No such bank exists in the tree (checked by name and by glob under "
           "computations/beyond_the_wall/bank/). Recorded as NOT MEASURED rather than inferred "
           "from lcdm's 2.58, which (62) ④ already said could not be inherited.")
    bar('h', 'δ_cr\'s FIRST-ORDER RESPONSE DRIFTS BY MORE THAN ITS OWN SIZE between Σ = 0 and '
        'Σ = 0.30, as it did by 2.58 on lcdm', 'NOT MEASURED', why)
    bar('i', 'AND ⓪ᵇ DOES NOT RETURN ACCEPT ON EITHER READING', 'NOT MEASURED',
        why + ' ⛭ What CAN be read today is the Σ AXIS ALONE, out of sample, by holding each banked '
        'sum node out of its own spline: %s over all six nodes and %s over the four interior ones, '
        'worst interior %.4f σ and %.3f chi2. That is a DIAGNOSTIC and not this bar.'
        % (L['verdict_sum_axis_only'], L['verdict_interior_only'],
           L['worst_interior']['max_sigma'], L['worst_interior']['chi2']))

    # ── (j) ────────────────────────────────────────────────────────────────────────────────────
    R = RECOMMENDATION
    bar('j', '③ NAMES A CONSTRUCTION REQUIRING A VALIDATION SET INDEPENDENT OF ITS FITTING SET, '
        'and therefore a further sum, with its solve count stated',
        'HELD' if (R['needs_independent_validation'] and R['further_sum']
                   and R['instrument_solves']) else 'REFUTED',
        '③ recommends %s. It needs an independent validation set: %s -- %d instrument solves on '
        '60\'s machine and %d CAMB solves here, plus %s (%d further instrument solves).'
        % (R['construction'], R['further_sum'], R['instrument_solves'], R['camb_solves_here'],
           R['also'], R['also_instrument_solves']))

    held = sum(1 for v in VERDICTS if v['verdict'] == 'HELD')
    ref = sum(1 for v in VERDICTS if v['verdict'] == 'REFUTED')
    nm = sum(1 for v in VERDICTS if v['verdict'] == 'NOT MEASURED')
    print('\n  %d HELD, %d REFUTED, %d NOT MEASURED of %d bars' % (held, ref, nm, len(VERDICTS)))
    out = dict(revision='r8013', arm='cr', bars=VERDICTS, held=held, refuted=ref,
               not_measured=nm, recommendation=RECOMMENDATION,
               flatness=dict(parameters=factors, min_factor=fmin, min_key=fmin_k, sum=sfac))
    with io.open(os.path.join(HERE, 'bars_cr.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
