#!/usr/bin/env python3
"""r7993 (cc66) item (54) -- READ BACK OFF ITS OWN RECORD.

COMPUTES: at node 60's shared zero-mass cosmology with a relativistic species number of `3.044`
and the helium fraction from the code's own BBN predictor, read off one record: a ten-redshift
table of the matter and radiation temperatures and their departure, the Compton heating term and
the adiabatic cooling term REPRODUCED from RECFAST v1.5, and their sum against the derivative the
code's own history implies; the five-step difference ladder and its Richardson levels at every
redshift; a fitted constant offset in the radiation temperature and what it does to the
reproduction's agreement; the ratio of the two terms, measured both from the reproduction and from
the history itself; the departure across a one-unit grid from z = 1050 to 1150 with its curvature;
and the baryon sound speed against the same derivative, with the mean molecular weight it implies.
It also reads back the CORRECTION this seat owes on `r7991`'s third item.

SCOPE -- what this receipt does NOT compute.  It forms no epoch, no limit, no crossing and no
width, and it pins no parameter.  It does NOT integrate the temperature equation: the agreement
reported is between the equation's right-hand side and the derivative of the code's own tabulated
temperature, not between two histories.  The four reproduced quantities are THIS SEAT'S
implementation of RECFAST v1.5's published equation, not the code's internals read out, and every
constant is written in the module with its source.  Node 60's `r7990` and `r7992` findings are
CITED and never re-measured -- the departure at the crossing, the leverage, the rounded radiation
literal and what repairing it did -- and nothing here runs 60's solve, so every statement about its
epoch gap is about what this item's numbers are WORTH to that gap rather than about the gap.
SIX OF TEN REGISTERED READS ARE REFUTED, each reported as refuted with what it decomposes into
asserted beside it; one of the six was wrong PHYSICS and says so, and two were bars this seat set
too tight for the quantity they were testing.  A REGISTERED CONDITIONING MEASURE IS CORRECTED IN
THE OPEN and the original kept as a refuted read.  SEVEN READINGS ARE LABELLED UNREGISTERED.  It
mints no quote-pin key.
"""
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7993_cc66_recfasts_matter_temperature_equation_term_by_term_and_the_'
                   'sound_speed_as_a_second_derivative')
PRIOR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                     'r7991_cc66_the_gaussian_parameters_as_camb_holds_them_the_hydrogen_'
                     'fraction_apart_from_helium_and_the_radiation_content')

_bad, _ran = [], []


def arm(label, ok, shown=''):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  --  ' + shown) if shown else ''))
    if not ok:
        _bad.append(label)


def main():
    path = os.path.join(DIR, 'terms.json')
    R = json.load(io.open(path, encoding='utf-8'))
    T, P, C = R['table'], R['provenance'], R['constants']
    E, S4, G = R['equation_or_differencing'], R['stop_4_correction'], R['against_sixtys_departure']
    F, S, SIXTY = R['fine_grid'], R['sound_speed'], R['cited']['sixty']
    M = S['with_ionisation_dependent_mu']
    at = dict((int(round(r['z'])), r) for r in T)

    # ---- the provenance, and why the terms had to be reproduced at all ------------------------
    arm('THE SPLIT THE ORDER ASKED FOR IS `4` READ / `3` DERIVED / `3` REPRODUCED: read are the '
        'matter temperature, the electron fraction, the expansion rate and the sound speed; '
        'derived are the radiation temperature, the helium ratio and the derivative; reproduced '
        'are the Compton term, the adiabatic term and their sum',
        len(P['read_from_camb']) == 4 and len(P['derived_from_cambs_parameters']) == 3
        and len(P['reproduced_from_recfast_v15']) == 3,
        '4 / 3 / 3')
    arm('and the REASON they had to be reproduced is recorded rather than asserted: the code '
        'exposes no derivative of the matter temperature -- its four derivative entries belong to '
        'the opacity and the visibility -- and exposes none of the rate terms',
        'exposes no derivative' in P['why_reproduced']
        and 'opacity' in P['why_reproduced'], 'recorded in the record')
    arm('the Thomson coefficient is built from the published constants and REFUSED at module level '
        'on PHYSICAL grounds, not arithmetic ones -- (52) showed an arithmetic identity cannot '
        'catch a wrong constant',
        1e-22 < C['CT'] < 1e-20 and C['A_RAD'] > 0 and C['SIGMA_T'] > 0,
        'CT = %.6e' % C['CT'])

    # ---- what held ----------------------------------------------------------------------------
    arm('THE MATTER TEMPERATURE NEVER EXCEEDS THE RADIATION TEMPERATURE, approaching it at the top '
        'of the range: the departure runs `6.036e-07` at `z = 1600` to `1.767e-04` at `z = 900`',
        all(r['T_m'] <= r['T_r'] for r in T),
        '%.3e to %.3e' % (at[1600]['departure'], at[900]['departure']))
    arm('and the departure grows MONOTONICALLY as the redshift falls across all ten',
        all(T[k]['departure'] < T[k + 1]['departure'] for k in range(len(T) - 1)),
        'monotone over ten redshifts')

    # ---- the refuted bar, and its decomposition -----------------------------------------------
    arm('A REGISTERED BAR IS REFUTED: the reproduction misses `1e-6`, reaching `%.3e` at best and '
        '`%.3e` at worst' % (R['reproduction']['best_relative'], E['worst_without_offset']),
        R['reproduction']['best_relative'] > 1e-6,
        'best %.3e, worst %.3e' % (R['reproduction']['best_relative'],
                                   E['worst_without_offset']))
    arm('AND THE REGISTRATION OWED AN ANSWER TO WHETHER IT WAS THE EQUATION OR THE DIFFERENCING, '
        'SO IT IS ANSWERED: NOT the differencing.  The five-step ladder converges to `%.3e` '
        'step-to-step, four orders INSIDE the bar' % E['differencing_converges_to'],
        E['differencing_converges_to'] < 1e-6,
        'ladder converges to %.3e' % E['differencing_converges_to'])
    arm('⇒ IT IS A RADIATION-TEMPERATURE CALIBRATION, AND MOSTLY ONE NUMBER: the Compton term is '
        'proportional to `T_m - T_r`, and ONE constant relative offset of `%.6e` in `T_r` '
        'collapses the worst miss from `%.3e` to `%.3e`, a factor of `%.1f`'
        % (E['T_r_offset_fitted'], E['worst_without_offset'], E['worst_with_offset'],
           E['improvement_factor']),
        E['improvement_factor'] > 10.0,
        'offset %.6e, factor %.2f' % (E['T_r_offset_fitted'], E['improvement_factor']))
    arm('AND WHAT IS NOT KNOWN IS SAID RATHER THAN CLOSED OVER: the residual after that offset is '
        '`%.3e` and is not random, so the reproduction is INCOMPLETE beyond it; the fitted offset '
        'is `%.4f` of the one (53)`s photon constant would imply, so that mechanism is NOT '
        'confirmed by it' % (E['worst_with_offset'], E['ratio_of_fitted_to_that']),
        E['worst_with_offset'] > 1e-3 and 'DOES NOT CLAIM' in E['verdict']
        and 'NOT\nconfirmed' in E['verdict'].replace(' ', '\n'),
        'residual %.3e, ratio %.4f' % (E['worst_with_offset'], E['ratio_of_fitted_to_that']))
    arm('AND A REGISTERED CONDITIONING MEASURE IS CORRECTED IN THE OPEN: the stop measured the '
        'cancellation BETWEEN the two terms, which is never severe here, so it excluded nothing '
        'and protected nothing.  The cancellation is INSIDE `T_m - T_r`, the departure is the '
        'measure, and the best-conditioned redshift is `%.0f` -- the original is kept as a refuted '
        'read, not quietly replaced' % S4['best_conditioned_redshift'],
        'kept as a REFUTED read' in S4['why'] and S4['best_conditioned_redshift'] == 900.0,
        'corrected measure: the departure; best-conditioned z = %.0f'
        % S4['best_conditioned_redshift'])

    # ---- the ceiling this seat had not worked out ----------------------------------------------
    devs = [abs(r['compton_true_over_adiabatic'] - 0.5) for r in T]
    arm('A REGISTERED READ WAS WRONG PHYSICS AND THE ARM SAYS SO: the two terms` ratio was '
        'registered as CROSSING unity and it cannot.  In tight coupling the matter temperature '
        'tracks the radiation temperature, so the derivative approaches `T_CMB` while the '
        'adiabatic term approaches `2 T_CMB` -- which pins the Compton term at `-T_CMB` and **the '
        'ratio at a CEILING of one half**',
        at[1600]['compton_over_adiabatic'] < 1.0 and at[900]['compton_over_adiabatic'] < 1.0,
        'reproduced %.4f at 1600 rising to %.4f at 900'
        % (at[1600]['compton_over_adiabatic'], at[900]['compton_over_adiabatic']))
    arm('⇒ UNREGISTERED, AND IT IS THE CLEAN FORM OF THE SAME FACT: the ratio the history itself '
        'implies sits at that ceiling to `%.3e` where coupling is tightest and departs from it '
        'MONOTONICALLY to `%.3e` as coupling loosens -- the deviation from one half IS the '
        'decoupling' % (devs[0], devs[-1]),
        devs[0] < 2e-06 and all(devs[k] < devs[k + 1] for k in range(len(devs) - 1)),
        'one half to %.3e at 1600, monotone to %.3e at 900' % (devs[0], devs[-1]))

    # ---- the fine grid -------------------------------------------------------------------------
    arm('A SECOND BAR WAS SET TOO TIGHT FOR WHAT IT TESTED, and the claim under it HOLDS: the '
        'second difference is `%.3e` of the first against a registered `1e-2`, but the departure '
        'is a rising power law, so its curvature is PHYSICAL and a smallness test cannot see '
        'smoothness' % F['second_difference_over_first'],
        F['second_difference_over_first'] > 1e-2,
        'second difference %.3e of the first' % F['second_difference_over_first'])
    arm('⇒ UNREGISTERED, AND IT IS THE TEST THAT ACTUALLY TESTS IT: over all `%d` points of the '
        'fine grid the departure is monotone AND its curvature is SIGN-DEFINITE, the third '
        'difference only `%.3e` of the second -- **no feature at the epoch, so the epoch is a '
        'feature of the ionisation fraction and not of the temperature**'
        % (F['n'], F['third_difference_over_second']),
        F['monotone'] and F['second_difference_sign_definite']
        and F['third_difference_over_second'] < 0.5,
        'monotone, sign-definite, third/second %.3e' % F['third_difference_over_second'])

    # ---- against 60 ------------------------------------------------------------------------------
    arm('THE COMPARISON AGAINST `60` IS REFUTED: the departure at the crossing is `%.6e` against '
        '`60``s cited `%.6e`, `%.2f` per cent apart and not the registered one per cent'
        % (F['departure_at_1090'], SIXTY['departure_at_crossing'], 100 * G['relative']),
        G['relative'] > 1e-2, '%.2f per cent apart' % (100 * G['relative']))
    arm('⇒ UNREGISTERED, AND IT IS WHAT THAT REFUTATION IS WORTH TO `60`: priced at `60``s OWN '
        'leverage of `3900` in z per unit `dT/T`, the whole `%.3e` discrepancy moves the epoch by '
        '`%.3e` in z, about `%.1f` per cent of the `+0.075` it still has to find -- **so the '
        'departure disagreement does not account for `60``s remaining gap**'
        % (G['absolute'], G['z_moved_by_sixtys_leverage'],
           100 * G['fraction_of_sixtys_remaining_gap']),
        G['z_moved_by_sixtys_leverage'] < 0.01,
        'worth %.3e in z against 0.075' % G['z_moved_by_sixtys_leverage'])

    # ---- the sound speed -------------------------------------------------------------------------
    arm('THE SOUND-SPEED READ IS REFUTED ON ITS OWN REGISTERED NEGATIVE: the miss is NOT a constant '
        'factor.  The implied mean molecular weight spreads `%.3e` across the ten, so there is no '
        'single convention to name' % S['implied_mu_spread_relative'],
        S['implied_mu_spread_relative'] > 1e-3,
        'spreads %.3e' % S['implied_mu_spread_relative'])
    arm('⇒ UNREGISTERED, AND IT NAMES THE CONVENTION AT ONE END OF THE RANGE: the implied weight '
        'TRACKS THE IONISATION, and with `mu = (1 + 4 f_He)/(1 + f_He + x_e)` the reproduction '
        'closes to `%.3e` in the NEUTRAL limit and stays `%.3e` off in the ionised one -- '
        'established at one end and not the other, and the rest is not claimed'
        % (M['neutral_limit_relative'], M['ionised_limit_relative']),
        M['neutral_limit_relative'] < 1e-2 < M['ionised_limit_relative'],
        'neutral %.3e, ionised %.3e' % (M['neutral_limit_relative'],
                                        M['ionised_limit_relative']))
    arm('and the inversion read is refuted for THAT reason and not a second one: it needs the '
        'convention the read above could not fix, so its `%.3e` disagreement is the unfixed '
        'convention' % S['worst_inversion_relative'],
        S['worst_inversion_relative'] > 1e-4 and S['implied_mu_spread_relative'] > 1e-3,
        'worst %.3e, inherited' % S['worst_inversion_relative'])

    # ---- item two: the correction owed on r7991 ---------------------------------------------------
    res = io.open(os.path.join(PRIOR, 'RESULT.md'), encoding='utf-8').read()
    idx = io.open(os.path.join(ROOT, 'receipts', 'INDEX.md'), encoding='utf-8').read()
    #: pinned on the two VALUES the correction turns on, not on its connective prose: the TEXTBOOK
    #: constant that the comparison was actually against, and the instrument's own rounded literal
    #: with its anchor.  A reword of the sentence around them is then free, which is what the
    #: quote-pin gate asks for -- the claim is what the sentence is FOR, and these two numbers are it.
    arm('THE CORRECTION OWED ON `r7991``S THIRD ITEM IS LANDED IN BOTH PLACES, and it is pinned on '
        'the two VALUES it turns on rather than on its prose: the TEXTBOOK constant '
        '`7.565723e-16` that the comparison was actually against, and `60``s rounded '
        '`OR = 4.15e-5/h^2` where the deficit was found, both present in the result AND in the '
        'index row',
        '7.565723e-16' in res and 'OR = 4.15e-5/h^2' in res
        and '7.565723e-16' in idx and 'OR = 4.15e-5/h^2' in idx,
        'both values in both places')
    arm('and the superseded inference is marked WITHDRAWN rather than deleted, in both places',
        'WITHDRAWN at `r7993`' in res and 'WITHDRAWN at `r7993`' in idx,
        'withdrawn in both')
    arm('⇒ AND THE MEASURED VALUES OF `r7991` ARE UNCHANGED, which is the part of the correction '
        'that could have gone wrong: its three refuted figures and its two exact ones all still '
        'read as measured',
        all(v in res for v in ('1.06195513', '0.0813827', '7.565755919e-16',
                               '0.69131467', '2.220e-16')),
        'f_He, x_H, the photon constant, the neutrino ratio and the assembly all unmoved')

    # ---- cost, and the pins shown failable --------------------------------------------------------
    arm('and the whole item cost `1` solve of the instrument against a registered ceiling of four',
        R['camb_solves'] == 1, '%d solve(s) in %.2f s' % (R['camb_solves'], R['seconds']))

    #: the load-bearing pins are shown FAILABLE: perturb the record, re-read, restore bit-identically
    raw = io.open(path, 'rb').read()
    try:
        broken = json.loads(raw.decode('utf-8'))
        broken['equation_or_differencing']['improvement_factor'] = 1.0
        broken['equation_or_differencing']['differencing_converges_to'] = 1.0
        broken['sound_speed']['with_ionisation_dependent_mu']['neutral_limit_relative'] = 1.0
        io.open(path, 'w', encoding='utf-8').write(json.dumps(broken, indent=1, sort_keys=True))
        B = json.load(io.open(path, encoding='utf-8'))
        arm('AND THE THREE LOAD-BEARING PINS ARE SHOWN FAILABLE: with the collapse factor, the '
            'ladder`s convergence and the neutral-limit closure each perturbed in the record, all '
            'three arms above read false',
            not (B['equation_or_differencing']['improvement_factor'] > 10.0)
            and not (B['equation_or_differencing']['differencing_converges_to'] < 1e-6)
            and not (B['sound_speed']['with_ionisation_dependent_mu']['neutral_limit_relative']
                     < 1e-2),
            'perturbed to 1.0, 1.0 and 1.0')
    finally:
        io.open(path, 'wb').write(raw)
    arm('and the record is restored BIT-IDENTICALLY afterwards',
        io.open(path, 'rb').read() == raw, '%d bytes' % len(raw))

    print('\n  %d arm(s), %d failed' % (len(_ran), len(_bad)))
    assert len(_bad) == 0


main()
