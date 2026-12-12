#!/usr/bin/env python3
"""r7987 (cc66) item (51) -- READ BACK OFF ITS OWN RECORD.

COMPUTES: at node 60's shared zero-mass cosmology with a relativistic species number of `3.044`
and the helium fraction from the code's own BBN predictor, read off one record: the epoch at which
the RECOMBINATION optical depth reaches unity, with reionisation excluded by construction rather
than subtracted, against the epoch the code itself returns; the uniqueness and monotonicity of that
crossing and the width of the bracket that locates it; the ionisation fraction across the grid and
at the criterion; the visibility peak and its width; and the same epoch for five variants of the
recombination corrections -- the hydrogen fudge set to one, the two Gaussian corrections off, two
helium substitutes, and every correction off at once -- with the shift each makes.

SCOPE -- what this receipt does NOT compute.  It forms no limit, no crossing of the fit and no
width, and it pins no parameter.  Node 60's epoch of `1091.0112` and its `r7986` findings are CITED
and never re-measured: nothing here runs 60's history, so every statement about 60's gap is a
statement about the SIZE of a piece of the reference's own history and not about 60's code.  Two
registered reads are reported REFUTED with the derived result asserted BESIDE each rather than in
place of it, and the arms say which is which.  TWO READINGS ARE LABELLED UNREGISTERED: the
all-corrections-off bound and the sign-aware share were added after the registered reads were
refuted, and the arms say so rather than presenting them as predictions that held.  The helium
variant the order asked for DOES NOT EXIST in this build; its absence is asserted and two labelled
substitutes are read in its place.  It mints no quote-pin key.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7987_cc66_cambs_ionisation_history_and_the_recfast_corrections_switched_off_'
                   'one_at_a_time')

_bad, _ran = [], []


def arm(label, ok, shown=''):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  --  ' + shown) if shown else ''))
    if not ok:
        _bad.append(label)


def main():
    R = json.load(io.open(os.path.join(DIR, 'history.json'), encoding='utf-8'))
    B, V = R['baseline'], R['variants']
    T, X = B['tau_equals_one'], B['x_e_at']
    H = V['hydrogen fudge -> 1']
    G = V['Gaussian corrections off']
    AO = V['ALL corrections off at once [NOT REGISTERED]']
    HE = [V[k] for k in V if 'SUBSTITUTE' in k]

    # ---- the criterion, which is the load-bearing read ---------------------------------------
    #: THE EPOCH FIGURES THE INDEX ROW PRINTS
    arm('THE LOAD-BEARING READ, AND IT HOLDS: the recombination depth reaches unity at '
        '`1089.923698` against the `1089.923737` the code itself returns -- a gap of `3.904e-05` '
        'in redshift, so the code`s own epoch IS this criterion on this history and comparing '
        '60`s `1091.0112` to it is like-for-like rather than two different definitions',
        abs(float(T['z']) - 1089.923698) < 5e-7
        and abs(abs(float(B['gap_to_camb_zstar'])) - 3.903686e-05) < 5e-11
        and abs(float(B['gap_to_camb_zstar'])) < 0.01,
        '%.6f against %.6f' % (float(T['z']), float(R['cited']['zstar_camb'])))
    arm('and the identity is asserted from the OTHER side too, so it is not one interpolation '
        'reading itself back: the depth evaluated AT the code`s returned epoch is `1.0000004566`',
        abs(float(B['tau_at_camb_zstar']) - 1.0000004566) < 5e-11,
        'depth %.10f at the returned epoch' % float(B['tau_at_camb_zstar']))
    arm('REIONISATION IS EXCLUDED BY CONSTRUCTION AND NOT BY SUBTRACTION, which is what makes the '
        'identity above a measurement rather than an arithmetic consequence: every history in the '
        'record is solved with reionisation switched OFF, and the record says so in its own field',
        'EXCLUDED BY CONSTRUCTION' in R['reionisation']
        and 'subtracted' in R['reionisation'],
        'the record names the construction')
    arm('the crossing is UNIQUE and the depth is monotone in redshift, so `the` epoch is well '
        'posed on this history at all -- one sign change over `144999` grid points',
        int(T['crossings']) == 1 and bool(T['monotone']) and int(R['grid']['n']) == 144999,
        '%d crossing(s), monotone %s' % (int(T['crossings']), T['monotone']))
    #: THE BRACKET FIGURE THE INDEX ROW PRINTS
    arm('and the order`s own bar is met by the GRID`S STEP rather than by a fit: the bracket '
        'straddling unity is `1089.920000` to `1089.925000`, `0.005000` wide against the `0.01` '
        'asked for',
        abs(float(T['bracket_width']) - 0.005) < 5e-9
        and float(T['bracket_width']) < 0.01
        and abs(float(T['bracket_lo']) - 1089.92) < 5e-7,
        'bracket width %.6f' % float(T['bracket_width']))

    # ---- the history itself -------------------------------------------------------------------
    #: THE IONISATION FIGURES THE INDEX ROW PRINTS
    arm('the ionisation fraction EXCEEDS UNITY at the top of the grid, because helium still '
        'contributes free electrons per hydrogen there: `1.08187925` at `3000` against '
        '`0.13188605` at the criterion and `2.599e-04` at `80`',
        float(X['3000.00']) > 1.0
        and abs(float(X['3000.00']) - 1.0818792547) < 5e-11
        and abs(float(X['1089.92']) - 0.1318860534) < 5e-11
        and abs(float(X['80.00']) - 0.0002599209) < 5e-11,
        'x_e(3000) = %.8f' % float(X['3000.00']))
    arm('and it falls monotonically across every reported redshift from `3000` down to `80`, so '
        'the grid spans one recombination and not a reionised tail',
        all(float(X['%.2f' % a]) > float(X['%.2f' % b]) for a, b in
            ((3000.0, 2000.0), (2000.0, 1500.0), (1500.0, 1200.0), (1200.0, 1000.0),
             (1000.0, 800.0), (800.0, 500.0), (500.0, 200.0), (200.0, 80.0))),
        'monotone over 9 reported redshifts')
    #: THE VISIBILITY FIGURES THE INDEX ROW PRINTS
    arm('the visibility peaks BELOW the criterion, at `1088.820000` with a width of `196.775000` '
        'in redshift, and it sits `0.003737` from the figure this seat banked at item 50 -- so '
        'that argmax was grid-limited by less than the `2.0` registered here',
        abs(float(B['visibility_peak']) - 1088.82) < 5e-7
        and float(B['visibility_peak']) < float(T['z'])
        and abs(float(B['visibility_fwhm']) - 196.775) < 5e-7
        and abs(float(B['visibility_peak']) - float(R['cited']['zpeak'])) < 2.0,
        'peak %.6f, width %.6f' % (float(B['visibility_peak']), float(B['visibility_fwhm'])))
    arm('and the helium fraction is the code`s own BBN value rather than a literal, `0.245585254151`'
        ', which is the same figure this seat measured at item 49 from the predictor directly',
        abs(float(B['Y_He_from_BBN']) - 0.245585254151) < 5e-13,
        'Y_He = %.12f' % float(B['Y_He_from_BBN']))

    # ---- the variants, and the two refutations -----------------------------------------------
    #: THE VARIANT FIGURES THE INDEX ROW PRINTS
    arm('THE FIRST REFUTATION: the hydrogen fudge taken from `1.125` to `1.0` moves the epoch '
        '`-0.762615` in redshift, where MORE THAN `1.0` was registered -- the direction registered '
        '(downward) is right and the magnitude is not',
        abs(float(H['delta_z']) + 0.762614789) < 5e-9
        and float(H['delta_z']) < 0.0
        and abs(float(H['delta_z'])) < 1.0,
        '%+.6f in z' % float(H['delta_z']))
    arm('and the Gaussian corrections off move it LESS, as registered, and in the OPPOSITE '
        'direction: `+0.361037` against `-0.762615`',
        abs(float(G['delta_z']) - 0.361036891) < 5e-9
        and abs(float(G['delta_z'])) < abs(float(H['delta_z']))
        and float(G['delta_z']) > 0.0,
        '%+.6f against %+.6f' % (float(G['delta_z']), float(H['delta_z'])))
    arm('THE SECOND REFUTATION, AND IT IS THE ANSWER TO THE ORDER`S QUESTION: no single variant '
        'reaches `1.0` in redshift, so 60`s gap of `1.087463` is NOT the size of any one named '
        'piece of this history -- the largest is the hydrogen fudge at `0.762615`, seven tenths of '
        'it',
        abs(float(R['largest_delta_z']) - 0.762614789) < 5e-9
        and float(R['largest_delta_z']) < 1.0
        and R['largest_variant'] == 'hydrogen fudge -> 1'
        and abs(float(B['gap_of_sixty']) - 1.087462830) < 5e-9
        and not bool(R['largest_is_over_sixtys_gap']),
        'largest %.6f against the gap %.6f' % (float(R['largest_delta_z']),
                                               float(B['gap_of_sixty'])))
    arm('UNREGISTERED, AND THE ARM SAYS SO: with EVERY correction off at once the epoch moves '
        'only `-0.399015`, LESS than the hydrogen fudge alone, because the fudge and the Gaussians '
        'pull OPPOSITE ways and partly cancel -- so the gap is not the correction set either',
        abs(float(AO['delta_z']) + 0.399015140) < 5e-9
        and abs(float(AO['delta_z'])) < abs(float(H['delta_z']))
        and abs(float(AO['delta_z'])) < abs(float(B['gap_of_sixty']))
        and 'NOT REGISTERED' in AO['why'],
        'all-off %+.6f' % float(AO['delta_z']))
    arm('UNREGISTERED, AND THE SHARPER FORM: 60`s epoch sits ABOVE the reference`s, so only an '
        'UPWARD mover could account for it -- the hydrogen fudge moves DOWN, and the one upward '
        'mover, the Gaussian pair, reaches `0.331999` of the gap',
        R['largest_upward_variant'] == 'Gaussian corrections off'
        and abs(float(R['upward_share_of_sixtys_gap']) - 0.331999293) < 5e-9
        and float(R['upward_share_of_sixtys_gap']) < 0.5
        and float(B['gap_of_sixty']) > 0.0,
        '%.6f of the gap, upward' % float(R['upward_share_of_sixtys_gap']))

    # ---- the absent variant, and the corrected stop -------------------------------------------
    arm('THE VARIANT THE ORDER ASKED FOR DOES NOT EXIST, and it is reported absent rather than '
        'silently replaced: no field of the recombination object switches helium recombination '
        'off, so the order`s own conditional resolves to no, and the record says that in its own '
        'field',
        'NOT EXPOSED' in R['helium_variant_as_asked']
        and all('SUBSTITUTE' in V[k]['why'] for k in V if 'SUBSTITUTE' in k)
        and len(HE) == 2,
        '%d labelled substitute(s)' % len(HE))
    arm('and both substitutes are GENUINE NULLS rather than knobs that failed to apply, which is '
        'the distinction this pass had to correct: each READS BACK at the value it was set to and '
        'still moves the epoch by about `1e-07`, so helium is not where an epoch discrepancy of '
        'order one lives',
        all(abs(float(v['delta_z'])) < 1e-5 for v in HE)
        and any(abs(float(v['applied'].get('RECFAST_fudge_He', -1.0)) - 1.0) < 1e-12 for v in HE)
        and any(abs(float(v['applied'].get('_RECFAST_He_rate_correction', -1.0))) < 1e-12
                for v in HE),
        'read back, and %s' % '; '.join('%.3e' % abs(float(v['delta_z'])) for v in HE))
    arm('every variant leaves the crossing UNIQUE, so each variant`s epoch is well posed by the '
        'same criterion as the baseline`s, and the whole item cost `6` solves against a registered '
        'bound of twelve',
        all(int(V[k]['tau_equals_one']['crossings']) == 1 for k in V if 'delta_z' in V[k])
        and int(R['camb_solves']) == 6,
        '%d solves' % int(R['camb_solves']))

    print('\n  %d arm-check(s), %d failed' % (len(_ran), len(_bad)))
    if _bad:
        print('  FAILED: ' + '; '.join(_bad))
    #: an EXPLICIT assert, not a `return 1` over a list: corpus/acting_check.py's collection
    #: clause reads `fail\w*\.append`.
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    print('  VERDICT: the code`s own epoch is the recombination depth at unity, and 60`s gap is '
          'not in the recombination corrections')
    return 0


if __name__ == '__main__':
    sys.exit(main())
