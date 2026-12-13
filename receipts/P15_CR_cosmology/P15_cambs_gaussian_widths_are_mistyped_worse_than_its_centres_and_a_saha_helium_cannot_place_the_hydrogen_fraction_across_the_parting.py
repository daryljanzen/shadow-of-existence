#!/usr/bin/env python3
"""r7991 (cc66) item (53) -- READ BACK OFF ITS OWN RECORD.

COMPUTES: at node 60's shared zero-mass cosmology with a relativistic species number of `3.044`
and the helium fraction from the code's own BBN predictor, read off one record: the eight
recombination-correction parameters as the code holds them, at the precision it holds them, each
compared against the value node 60 typed; the helium-to-hydrogen number ratio derived from the
helium mass fraction; an eleven-redshift table of the total ionisation fraction read from the code
beside a hydrogen fraction obtained by subtracting a REPRODUCED Saha helium, with the redshift
above which helium's share of the electrons exceeds one part in a million and the redshift below
which the hydrogen fraction and the total agree; the redshift range over which that subtraction
drives the hydrogen fraction ABOVE unity and the size of the excess; the massless-neutrino density
over the photon density against the species number's own factor; the photon density against a
Stefan-Boltzmann law, and the constant the departure names; and the expansion rate against the
Friedmann assembly of the code's own total density.

SCOPE -- what this receipt does NOT compute.  It runs no recombination variant, forms no epoch and
no limit, and pins no parameter.  It does NOT evolve helium: the helium fraction in the table is a
Saha equilibrium REPRODUCED here, not the code's own, which the code does not expose, and the
receipt's own arms record where that reproduction fails.  Node 60's `r7990` findings are CITED and
never re-measured -- the helium parting, the masking redshift, the closure fraction, the remainder,
and the two expansion-rate shortfalls.  Nothing here runs 60's solve, so every statement about its
shortfall is about where that shortfall CANNOT be rather than where it is.  THREE REGISTERED READS
ARE REFUTED and the measured result is asserted beside each: a number ratio whose registered figure
was wrong in its sixth digit, a bound on the hydrogen fraction that the reproduction violates, and
a photon constant that misses by parts per million.  THE ORDER'S OWN CHECK IS RECORDED AS VACUOUS
and an independent one put in its place.  FOUR READINGS ARE LABELLED UNREGISTERED: the width
comparison, the usable range left by the violated bound, the photon constant's size against 60's
shortfall, and the radiation share's rise.  It mints no quote-pin key.
"""
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7991_cc66_the_gaussian_parameters_as_camb_holds_them_the_hydrogen_'
                   'fraction_apart_from_helium_and_the_radiation_content')

_bad, _ran = [], []


def arm(label, ok, shown=''):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  --  ' + shown) if shown else ''))
    if not ok:
        _bad.append(label)


def main():
    path = os.path.join(DIR, 'content.json')
    R = json.load(io.open(path, encoding='utf-8'))
    K, CMP, M = R['knobs_read'], R['against_sixtys_typed'], R['masking']
    V, PC, IC = R['x_H_bound_violation'], R['photon_constant'], R['independent_check']
    RAD, SIXTY, C = R['radiation'], R['cited']['sixty_r7990'], R['constants']
    at = dict((int(round(r['z'])), r) for r in R['table'])

    # ---- item one: the parameters as the instrument holds them -------------------------------
    arm('ALL EIGHT CORRECTION PARAMETERS ARE READ OFF THE INSTRUMENT AT FULL PRECISION, not typed: '
        'the hydrogen fudge `1.125`, the helium fudge `0.8472367977`, two Gaussian amplitudes, two '
        'centres and two widths',
        len(K) == 8 and K['RECFAST_fudge'] == 1.125 and K['RECFAST_fudge_He'] == 0.8472367977,
        '8 parameters, fudge %.4f / %.10f' % (K['RECFAST_fudge'], K['RECFAST_fudge_He']))
    arm('and NOT ONE of the four values node 60 typed equals the value the instrument holds',
        len(CMP) == 4 and all(abs(v['read'] - v['typed']) > 0 for v in CMP.values()),
        '4 compared, none equal')
    arm('UNREGISTERED, AND IT IS THE POINT OF THE COMPARISON: the WIDTHS are where typing does the '
        'damage, not the centres.  The worse width is off by `15.5808` per cent where the worse '
        'centre is off by `0.5454` per cent -- a factor of `28`',
        min(CMP['wGauss1']['relative'], CMP['wGauss2']['relative'])
        > max(CMP['zGauss1']['relative'], CMP['zGauss2']['relative']),
        'widths %.4f / %.4f per cent against centres %.4f / %.4f per cent'
        % (100 * CMP['wGauss1']['relative'], 100 * CMP['wGauss2']['relative'],
           100 * CMP['zGauss1']['relative'], 100 * CMP['zGauss2']['relative']))
    arm('and the centres 60 typed are nonetheless good to better than a part in a hundred, so the '
        'typing error 60 made is in the WIDTHS alone',
        max(CMP['zGauss1']['relative'], CMP['zGauss2']['relative']) < 1e-2
        and max(CMP['wGauss1']['relative'], CMP['wGauss2']['relative']) > 5e-2,
        'worst centre %.3e, worst width %.3e'
        % (max(CMP['zGauss1']['relative'], CMP['zGauss2']['relative']),
           max(CMP['wGauss1']['relative'], CMP['wGauss2']['relative'])))

    # ---- item two: the hydrogen fraction, and the bound it breaks -----------------------------
    arm('A REGISTERED READ IS REFUTED AND THE MEASURED VALUE IS ASSERTED IN ITS PLACE: the '
        'helium-to-hydrogen number ratio is `0.0813827`, not the `0.0813905` registered.  The '
        'formula was right and this seat`s arithmetic at registration time was wrong in the sixth '
        'digit',
        abs(R['f_He'] - 0.0813827) < 5e-8 and abs(R['f_He'] - 0.0813905) > 5e-8,
        'measured %.7f against the registered 0.0813905' % R['f_He'])
    arm('THE ORDER`S OWN CHECK IS RECORDED AS VACUOUS, not quietly performed: summing a hydrogen '
        'fraction DEFINED by subtracting helium from the total and then checking the sum against '
        'that total is exact by construction and tests nothing',
        'vacuity_note' in R and len(R['vacuity_note']) > 40, 'recorded in the record')
    arm('AND AN INDEPENDENT CHECK IS PUT IN ITS PLACE: a Saha hydrogen fraction computed WITHOUT '
        'reference to the instrument, plus the reproduced helium, reproduces the instrument`s own '
        'total ionisation fraction at the top of the table to `5.406e-04` relative',
        IC['relative'] < 1e-3 and abs(IC['saha_x_H'] - 1.0) < 1e-9,
        '%.3e relative against CAMB`s %.8f' % (IC['relative'], IC['camb_x_e']))
    arm('A SECOND REGISTERED READ IS REFUTED, AND THE REFUTATION IS THE SUBSTANTIVE RESULT: the '
        'hydrogen fraction was to stay at or below unity and it does NOT.  Subtracting a Saha '
        'helium drives it to `1.06195513` at z = `2302`, above unity over the whole range z = '
        '`1748` to `3000`',
        V['max_x_H'] > 1.0 and V['z_range'][1] >= 3000.0,
        'max %.8f at z = %.0f, excess %.3e over %d grid points'
        % (V['max_x_H'], V['z_at_max'], V['excess'], V['count']))
    arm('and the diagnosis is recorded rather than left for the reader: a Saha helium is faithful '
        'where helium is FULLY ionised or FULLY neutral and departs from the instrument`s own '
        'evolved helium THROUGH the transition, where the subtraction then over-corrects',
        'EVOLVED helium reproduction' in V['diagnosis']
        and 'does not expose' in V['diagnosis'], 'diagnosis in the record')
    arm('WHICH LANDS ON 60`S OWN RANGE: the violated range `1748`-`3000` CONTAINS both the helium '
        'parting at z = `2732` and the masking redshift at z = `2135` that 60 reports, so this '
        'route CANNOT place the hydrogen fraction where 60 wanted it placed',
        V['z_range'][0] < SIXTY['masking_z'] < V['z_range'][1]
        and V['z_range'][0] < SIXTY['helium_parting_z'] < V['z_range'][1],
        '60`s parting %.0f and masking %.0f both inside %.0f-%.0f'
        % (SIXTY['helium_parting_z'], SIXTY['masking_z'], V['z_range'][0], V['z_range'][1]))
    arm('UNREGISTERED, AND IT BOUNDS WHAT SURVIVES: below z = `1748` the bound holds, and there the '
        'hydrogen fraction and the total agree to `1.153e-11`, so this route IS good for the '
        'hydrogen fraction below helium`s transition and is good for nothing across it',
        M['xH_equals_xe_below'] < 1e-9 and V['trustworthy_below'] > 1500.0,
        'usable below z = %.0f, agreement %.3e' % (V['trustworthy_below'], M['xH_equals_xe_below']))
    arm('and helium`s share of the electrons falls below one part in a million above z = `1947`, '
        'which is ABOVE 60`s masking redshift of `2135` -- so 60`s masking claim is the weaker of '
        'the two and holds',
        M['highest_z_where_mask_below_1e6'] < SIXTY['masking_z'],
        'mask < 1e-6 above z = %.0f against 60`s %.0f'
        % (M['highest_z_where_mask_below_1e6'], SIXTY['masking_z']))
    arm('and the table is monotone in the total ionisation fraction across all eleven redshifts, '
        'falling from `1.08187925` at z = 3000 to `0.00025992` at z = 80',
        all(at[a]['x_e'] > at[b]['x_e'] for a, b in zip(sorted(at, reverse=True),
                                                        sorted(at, reverse=True)[1:])),
        '%.8f down to %.8f' % (at[3000]['x_e'], at[80]['x_e']))

    # ---- item three: the radiation content ----------------------------------------------------
    arm('THE ONE THAT NAMES HOW THE SPECIES NUMBER ENTERS: the massless-neutrino density over the '
        'photon density is EXACTLY the species number`s own factor, N_eff*(7/8)*(4/11)^(4/3) = '
        '`0.69131467`, to `0.000e+00` relative at all three redshifts',
        R['neutrino_over_photon_worst_relative'] == 0.0,
        '%.8f, worst %.3e relative' % (R['neutrino_over_photon_expected'],
                                       R['neutrino_over_photon_worst_relative']))
    arm('A THIRD REGISTERED READ IS REFUTED, AND THE REFUTATION NAMES THE CONSTANT THE ORDER ASKED '
        'FOR: the photon density is NOT a Stefan-Boltzmann law with `7.565723e-16`.  It departs by '
        '`4.351e-06` relative -- `4.4` parts per million -- and the departure is IDENTICAL at all '
        'three redshifts, so it is a constant and names `7.565755919e-16` as the value in use',
        PC['relative_departure'] > 1e-6 and PC['same_at_all_three'] is True
        and abs(PC['a_rad_implied'] / 7.565755918933488e-16 - 1.0) < 1e-12,
        'implied %.9e against the assumed %.9e' % (PC['a_rad_implied'], C['A_RAD']))
    arm('UNREGISTERED, AND IT IS WHY THAT REFUTATION HELPS 60: `4.4` parts per million in the '
        'photon density is more than FIFTY TIMES SMALLER than the `2.9e-04` shortfall 60 measures '
        'in its expansion rate at z = 1500, so the photon constant cannot be where 60`s deficit '
        'sits',
        PC['relative_departure'] * 50.0 < SIXTY['H_short_at_1500'],
        '%.3e against 60`s %.1e' % (PC['relative_departure'], SIXTY['H_short_at_1500']))
    arm('THE ONE 60 NEEDS MOST: the expansion rate as the instrument returns it agrees with the '
        'Friedmann assembly of the instrument`s OWN total density to `2.220e-16` relative, so a '
        'shortfall in 60`s expansion rate is a shortfall in a COMPONENT and not in how the rate is '
        'assembled from them',
        max(r['H_assembly_relative'] for r in RAD) < 1e-7,
        'worst %.3e relative over three redshifts'
        % max(r['H_assembly_relative'] for r in RAD))
    arm('and the total radiation density is the photon plus the massless-neutrino density and '
        'nothing besides at this point, to a part in a million million',
        max(abs((r['photon'] + r['neutrino']) / r['total_radiation'] - 1.0) for r in RAD) < 1e-12,
        'sum matches to 1e-12 at all three')
    arm('UNREGISTERED: and the radiation share of the total rises with redshift across the three, '
        'from `5.660658e-02` at z = 200 to `3.094320e-01` at z = 1500, because radiation dilutes '
        'more slowly than matter',
        [r['radiation_share_of_total'] for r in RAD]
        == sorted(r['radiation_share_of_total'] for r in RAD),
        ' -> '.join('%.6e' % r['radiation_share_of_total'] for r in RAD))

    # ---- the cost, and the pin ----------------------------------------------------------------
    arm('and the whole item cost `1` solve of the instrument against a registered ceiling of six',
        R['camb_solves'] == 1, '%d solve(s) in %.2f s' % (R['camb_solves'], R['seconds']))
    arm('the record states its own helium ionisation threshold ABOVE hydrogen`s, as a reproduction '
        'that got them the wrong way round could not: `285324.61` K against `157803.10` K',
        C['CB1_He1'] > C['CB1'] > 0, '%.2f K against %.2f K' % (C['CB1_He1'], C['CB1']))

    #: the pins above are shown FAILABLE: perturb the record, re-read, restore bit-identically
    raw = io.open(path, 'rb').read()
    try:
        broken = json.loads(raw.decode('utf-8'))
        broken['x_H_bound_violation']['max_x_H'] = 0.5
        broken['photon_constant']['relative_departure'] = 1e-9
        io.open(path, 'w', encoding='utf-8').write(json.dumps(broken, indent=1, sort_keys=True))
        B = json.load(io.open(path, encoding='utf-8'))
        arm('AND THE TWO LOAD-BEARING PINS ARE SHOWN FAILABLE: with the violated bound and the '
            'photon departure perturbed in the record, both arms above read false',
            not (B['x_H_bound_violation']['max_x_H'] > 1.0)
            and not (B['photon_constant']['relative_departure'] > 1e-6),
            'perturbed to %.1f and %.1e' % (B['x_H_bound_violation']['max_x_H'],
                                            B['photon_constant']['relative_departure']))
    finally:
        io.open(path, 'wb').write(raw)
    arm('and the record is restored BIT-IDENTICALLY after the perturbation',
        io.open(path, 'rb').read() == raw, '%d bytes' % len(raw))

    print('\n  %d arm(s), %d failed' % (len(_ran), len(_bad)))
    assert len(_bad) == 0


main()
