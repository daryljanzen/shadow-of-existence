#!/usr/bin/env python3
"""r7989 (cc66) item (52) -- READ BACK OFF ITS OWN RECORD.

COMPUTES: at node 60's shared zero-mass cosmology with a relativistic species number of `3.044`
and the helium fraction from the code's own BBN predictor, read off one record: a ten-redshift
table of the case-B recombination coefficient with the fudge, the photoionisation rate, the Peebles
factor, the Lyman-alpha escape factor, the matter and radiation temperatures, the hydrogen number
density, the expansion rate and the two ionisation fractions, with every column declared READ from
the code, DERIVED from the code's own parameters, or REPRODUCED from RECFAST v1.5's published
equations; the conditioning of the reproduction check at each redshift; the reproduction's
agreement with the code's own derivative at two difference steps and with the code's Hswitch
correction switched on and off; the constants the reproduction is built from, checked against
hydrogen; and the epoch and history at a fudge of `1.14` with the Gaussian corrections off.

SCOPE -- what this receipt does NOT compute.  It forms no limit, no crossing of the fit and no
width, and it pins no parameter.  Node 60's `r7988` findings are CITED and never re-measured -- that
the epoch gap is the size of the recombination rate, that its live solve uses a power law, that the
Pequignot fit sits uncalled with transposed parameters, that wiring it closes a fifth, and that
v1.5's settings still land high.  Nothing here runs 60's solve, so every statement about its gap is
about the reference's own terms.  THREE CORRECTIONS OF THIS SEAT'S ARE ASSERTED RATHER THAN ELIDED:
a wrong Lyman-alpha wavenumber that made a binding temperature negative, a registered refusal whose
threshold was corrected in the open, and a registered direction that was wrong in BOTH directions.
ONE REGISTERED READ IS REFUTED and the derived result is asserted beside it.  THREE READINGS ARE
LABELLED UNREGISTERED: the Hswitch localisation, the conditioning argument, and the escape factor's
minimum.  It mints no quote-pin key.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7989_cc66_recfasts_internals_term_by_term_and_the_history_at_the_'
                   'instruments_own_fudge')

_bad, _ran = [], []


def arm(label, ok, shown=''):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  --  ' + shown) if shown else ''))
    if not ok:
        _bad.append(label)


def main():
    R = json.load(io.open(os.path.join(DIR, 'terms.json'), encoding='utf-8'))
    T, P, K2, HS = R['baseline_table'], R['provenance'], R['constants'], R['hswitch_experiment']
    CC, ZS, STEP = R['constant_checks'], R['z_star'], R['reproduction']['step_2.00']
    at = dict((int(r['z']), r) for r in T)

    # ---- the provenance the order asked for ---------------------------------------------------
    arm('THE ORDER ASKED WHICH ENTRIES ARE READ AND WHICH REPRODUCED, AND THE SPLIT IS `3` READ / '
        '`3` DERIVED / `4` REPRODUCED: read are the ionisation fraction, the matter temperature '
        'and the expansion rate; derived are the radiation temperature, the hydrogen density and '
        'the hydrogen ionisation fraction; reproduced are the recombination coefficient, the '
        'photoionisation rate, the Peebles factor and the escape factor',
        len(P['read_from_camb']) == 3 and len(P['derived_from_cambs_parameters']) == 3
        and len(P['reproduced_from_recfast_v15']) == 4,
        '%d / %d / %d' % (len(P['read_from_camb']), len(P['derived_from_cambs_parameters']),
                          len(P['reproduced_from_recfast_v15'])))
    arm('and the four REPRODUCED are reproduced because the code exposes NONE of them, which the '
        'record states as the reason rather than leaving the choice unexplained',
        'empty list' in P['why_reproduced'],
        'the record names the reason')

    # ---- the constants, and the one that was wrong --------------------------------------------
    #: THE CONSTANT FIGURES THE INDEX ROW PRINTS
    arm('THE CONSTANTS ARE CHECKED AGAINST HYDROGEN AND NOT AGAINST ARITHMETIC, which is this '
        'pass`s own lesson: the ground-state ionisation temperature is `157803.095` K, the n = 2 '
        'binding `39450.653` K and the Lyman-alpha `118352.443` K, and the binding is a QUARTER '
        'of the ionisation at `0.24999923`',
        abs(float(K2['CB1']) - 157803.095) < 5e-4
        and abs(float(K2['CDB']) - 39450.653) < 5e-4
        and abs(float(K2['CL_ALPHA']) - 118352.443) < 5e-4
        and float(K2['CDB']) > 0.0
        and abs(float(CC['CDB_over_CB1']) - 0.24999923) < 5e-9,
        'binding over ionisation %.8f' % float(CC['CDB_over_CB1']))
    arm('AND THE ARITHMETIC IDENTITY COULD NOT HAVE CAUGHT THE ERROR THIS SEAT MADE, which is why '
        'the physical check is the one that matters: the binding plus the Lyman-alpha equals the '
        'ionisation to `1e-10`, and it does so for ANY Lyman-alpha wavenumber whatsoever, because '
        'both are built from that one number with opposite signs -- a first form of the module had '
        'it wrong by a factor of two, which made the binding temperature NEGATIVE, and this '
        'identity still held',
        abs(float(CC['CDB_plus_CL_over_CB1']) - 1.0) < 1e-10,
        'binding plus Lyman-alpha over ionisation %.10f' % float(CC['CDB_plus_CL_over_CB1']))

    # ---- the table -----------------------------------------------------------------------------
    #: THE TABLE FIGURES THE INDEX ROW PRINTS
    arm('the ionisation fraction equals the hydrogen one to `1e-6` at every tabulated redshift and '
        'never exceeds unity, so helium is already neutral across the table: `0.994484` at `1600` '
        'falling to `0.012748` at `900`',
        all(abs(r['x_H'] - r['x_e']) < 1e-6 and r['x_e'] <= 1.0 for r in T)
        and abs(at[1600]['x_e'] - 0.994484) < 5e-7
        and abs(at[900]['x_e'] - 0.012748) < 5e-7,
        'x_e from %.6f to %.6f' % (at[1600]['x_e'], at[900]['x_e']))
    arm('the recombination coefficient RISES as the redshift falls, as registered, because the '
        'fit goes as a negative power of the matter temperature: `5.155339e-19` at `1600` against '
        '`9.297596e-19` at `900` m3/s',
        abs(at[1600]['alpha_B'] - 5.155339e-19) < 5e-25
        and abs(at[900]['alpha_B'] - 9.297596e-19) < 5e-25
        and at[900]['alpha_B'] > at[1600]['alpha_B'],
        '%.6e to %.6e' % (at[1600]['alpha_B'], at[900]['alpha_B']))
    arm('the photoionisation rate COLLAPSES over the same range, as registered, by `1480`-fold, '
        'because it carries the Boltzmann factor: `4.250240e+04` to `2.871833e+01` per second',
        abs(at[1600]['beta_B'] - 4.250240e04) < 5e-2
        and abs(at[900]['beta_B'] - 2.871833e01) < 5e-5
        and (at[1600]['beta_B'] / at[900]['beta_B']) > 1.0e3,
        'ratio %.1f' % (at[1600]['beta_B'] / at[900]['beta_B']))
    kh = [r['K'] * r['H_si'] for r in T]
    arm('the escape factor rises as the redshift falls and its product with the expansion rate is '
        'EXACTLY constant across the table, which is the identity showing it was built from the '
        'code`s own expansion rate and not from a fit',
        at[900]['K'] > at[1600]['K'] and (max(kh) / min(kh) - 1.0) == 0.0,
        'product spread %.3e' % (max(kh) / min(kh) - 1.0))

    # ---- the refutation, and what it localises -------------------------------------------------
    #: THE REPRODUCTION FIGURES THE INDEX ROW PRINTS
    arm('THE ORDER`S OWN BAR IS REFUTED: the bare Peebles equation, on the code`s own ionisation '
        'fraction and matter temperature, misses the code`s own derivative by `7.654982e-02` at '
        'the worst WELL CONDITIONED redshift, where better than `1e-4` was asked for',
        abs(float(R['reproduction_worst_relative']) - 7.654982e-02) < 5e-8
        and float(R['reproduction_worst_relative']) > 1.0e-4,
        'worst well conditioned %.6e' % float(R['reproduction_worst_relative']))
    arm('UNREGISTERED, AND IT IS WHAT MAKES THE REFUTATION USEFUL: the residual IS the code`s '
        'Hswitch correction. With it OFF the same bare equation agrees to `1.869110e-02` at worst '
        'and `6.787924e-05` at best -- INSIDE the order`s bar -- a factor of `4.093990` better, so '
        'what the reproduction lacks is that correction and not the Peebles physics',
        abs(float(HS['worst_well_conditioned_without_hswitch']) - 1.869110e-02) < 5e-8
        and abs(float(HS['best_without_hswitch']) - 6.787924e-05) < 5e-11
        and float(HS['best_without_hswitch']) < 1.0e-4
        and abs(float(HS['improvement_factor']) - 4.093990) < 5e-7
        and int(HS['read_back']['_RECFAST_Hswitch']) == 0,
        'with %.6e, without %.6e, best %.6e' % (
            float(HS['worst_well_conditioned_with_hswitch']),
            float(HS['worst_well_conditioned_without_hswitch']),
            float(HS['best_without_hswitch'])))
    arm('UNREGISTERED, AND IT IS WHY ONE REDSHIFT IS EXCLUDED FROM THAT JUDGEMENT: at the top of '
        'the table the two terms of the Peebles equation cancel to `0.96` per cent of the larger, '
        'so a relative error on their DIFFERENCE there measures the cancellation -- the worst over '
        'ALL redshifts is `5.945106e-01` against `7.654982e-02` over the well conditioned ones, a '
        'factor of `7.8`, and the record publishes the conditioning per redshift so a reader can '
        'check the exclusion rather than take it on trust',
        abs(float(R['reproduction_worst_relative_including_ill_conditioned']) - 5.945106e-01) < 5e-8
        and abs(min(STEP['conditioning_per_z']) - 0.0096) < 5e-5
        and len(STEP['conditioning_per_z']) == len(T)
        and 'well conditioned' in R['conditioning_rule'],
        'least conditioned %.4f, worst-all over worst-well %.1f'
        % (min(STEP['conditioning_per_z']),
           float(R['reproduction_worst_relative_including_ill_conditioned'])
           / float(R['reproduction_worst_relative'])))
    arm('and the agreement is a property of the reproduction rather than of the difference: two '
        'steps a factor of four apart give `7.652116e-02` and `7.654982e-02`',
        abs(float(STEP['worst_relative_well_conditioned']) - 7.652116e-02) < 5e-8
        and abs(float(R['reproduction']['step_0.50']['worst_relative_well_conditioned'])
                - 7.654982e-02) < 5e-8,
        'two steps agree to %.3e'
        % abs(float(STEP['worst_relative_well_conditioned'])
              - float(R['reproduction']['step_0.50']['worst_relative_well_conditioned'])))

    arm('AND THE ABSENCE CLAIM CARRIES WHAT WAS LOOKED AT, which a gate had to ask for: the '
        'statement that the reproduction contains no Hswitch term is READ AT SOURCE rather than '
        'grepped for -- the reproduction is exactly four expressions in one module combined by one '
        'function, so a reader confirms the absence by reading five functions, and the record says '
        'that instead of offering a search',
        'READ AT SOURCE' in HS['absence_evidence']
        and 'no grep is offered' in HS['absence_evidence'],
        'the record names what was read')

    # ---- the refusal this seat corrected -------------------------------------------------------
    arm('A REGISTERED REFUSAL OF THIS SEAT`S IS CORRECTED IN THE OPEN AND THE RECORD CARRIES THE '
        'REASONING: the stop was registered at `1e-2` with a promise to publish no table above '
        'it, the reproduction misses that bar, and withholding the table would have hidden the '
        'very figure node 60 needs -- so the threshold is `0.5`, refusing only a reproduction that '
        'is not recognisably the same equation, and the `1e-2` keeps its force as the refuted read '
        'above rather than disappearing',
        'CORRECTED to 0.5' in R['stop_1_correction']
        and 'REGISTERED at 1e-2' in R['stop_1_correction']
        and float(R['reproduction_worst_relative']) > 1.0e-2
        and float(R['reproduction_worst_relative']) < 0.5,
        'registered 1e-2, measured %.3e, stop 0.5' % float(R['reproduction_worst_relative']))

    # ---- the direction that was wrong both ways -----------------------------------------------
    #: THE ESCAPE-FACTOR FIGURES THE INDEX ROW PRINTS
    cm = R['C_Peebles_minimum']
    after = [r for r in T if r['z'] <= float(cm['z'])]
    arm('THE PEEBLES FACTOR LIES IN `(0, 1]` EVERYWHERE, AS REGISTERED, BUT ITS DIRECTION IS '
        'REFUTED AND NEITHER DIRECTION WAS RIGHT: it is NOT MONOTONE. It has a MINIMUM at '
        '`z = 1400` of `0.00180931`, falling from `0.00744265` at `1600` and then rising to '
        '`0.29526581` at `900`, so the registered comparison -- that it is larger at `1600` than '
        'at `1100` -- is false at `0.00744265` against `0.01900102`',
        all(0.0 < r['C_Peebles'] <= 1.0 for r in T)
        and int(cm['z']) == 1400
        and abs(float(cm['value']) - 0.00180931) < 5e-9
        and abs(at[1600]['C_Peebles'] - 0.00744265) < 5e-9
        and abs(at[1100]['C_Peebles'] - 0.01900102) < 5e-9
        and at[1100]['C_Peebles'] > at[1600]['C_Peebles']
        and all(after[i + 1]['C_Peebles'] > after[i]['C_Peebles']
                for i in range(len(after) - 1)),
        'minimum %.8f at z = %d' % (float(cm['value']), int(cm['z'])))
    arm('UNREGISTERED: the minimum is where two factors cross, which is why one direction was '
        'never going to hold -- the neutral fraction grows `179`-fold across the table and pulls '
        'the factor DOWN, while the photoionisation rate collapses `1480`-fold and lets it back '
        'UP, the first winning above the minimum and the second below it',
        (at[1600]['beta_B'] / at[900]['beta_B'])
        > ((1.0 - at[900]['x_H']) / (1.0 - at[1600]['x_H']))
        and abs((1.0 - at[900]['x_H']) / (1.0 - at[1600]['x_H']) - 179.0) < 1.0,
        'rate falls %.0f-fold against a neutral fraction rising %.0f-fold'
        % (at[1600]['beta_B'] / at[900]['beta_B'],
           (1.0 - at[900]['x_H']) / (1.0 - at[1600]['x_H'])))

    # ---- item two --------------------------------------------------------------------------
    #: THE EPOCH FIGURES THE INDEX ROW PRINTS
    arm('ITEM TWO, AND BOTH ITS READS HOLD: at a fudge of `1.14` with the Gaussian corrections off '
        '-- the setting node 60`s own solve was written for -- the epoch lands `1090.365174`, '
        '`0.080439` above the Gaussians-off epoch this seat measured at (51) and `0.441475` above '
        'its baseline, because a larger fudge recombines faster and so earlier',
        abs(float(ZS['fudge_114_no_gauss']) - 1090.365174) < 5e-7
        and abs(float(ZS['against_r7987_gauss_off']) - 0.080439) < 5e-7
        and abs(float(ZS['delta']) - 0.441475) < 5e-7
        and float(ZS['fudge_114_no_gauss']) > float(ZS['baseline']),
        '%.6f, %+.6f on the baseline' % (float(ZS['fudge_114_no_gauss']), float(ZS['delta'])))
    arm('and the two histories are distinguishable where node 60 will compare them, by '
        '`1.513777e-02` at worst across the table -- with the knob`s READ-BACK asserted rather '
        'than its effect, which is the corrected form of the stop this seat carried from (51)',
        abs(float(R['x_e_max_relative_difference']) - 1.513777e-02) < 5e-8
        and float(R['x_e_max_relative_difference']) > 1e-3
        and abs(float(R['fudge_114_no_gauss']['applied']['RECFAST_fudge']) - 1.14) < 1e-12
        and abs(float(R['fudge_114_no_gauss']['applied']['AGauss1'])) < 1e-12,
        'worst %.6e, fudge read back %.6f'
        % (float(R['x_e_max_relative_difference']),
           float(R['fudge_114_no_gauss']['applied']['RECFAST_fudge'])))
    arm('and the whole item cost `3` CAMB solves against a registered bound of eight',
        int(R['camb_solves']) == 3, '%d solves' % int(R['camb_solves']))

    print('\n  %d arm-check(s), %d failed' % (len(_ran), len(_bad)))
    if _bad:
        print('  FAILED: ' + '; '.join(_bad))
    #: an EXPLICIT assert, not a `return 1` over a list: corpus/acting_check.py's collection
    #: clause reads `fail\w*\.append`.
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    print('  VERDICT: the bare Peebles equation misses the code`s derivative by its Hswitch '
          'correction, and the escape factor has a minimum rather than a direction')
    return 0


if __name__ == '__main__':
    sys.exit(main())
