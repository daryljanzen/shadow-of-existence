#!/usr/bin/env python3
"""r7981 (cc66) item 48 -- READ BACK OFF ITS OWN THREE RECORDS.

COMPUTES: at node 60's shared zero-mass cosmology, CAMB's sound-horizon integrand banked on thirty
log-spaced redshifts from last scattering to a million -- the photon-baryon sound speed from the
baryon-to-photon density ratio taken from CAMB's own background, the expansion rate, and the
cumulative sound horizon integrated from last scattering upward -- at the relativistic species
number this seat uses and at the instrument's, with the lengthening that switch buys on the code's
own integrator and the two angular-scale identities the order asked to have confirmed; the fourteen
template shares of a previous revision re-read with the amplitude direction removed from the target
and from every template, beside the originals; and that same species switch carried through to the
binned spectra, whitened on the five-hundred-and-fifty-five-bin mask, with the fraction of 60's
difference vector it accounts for below multipole eight hundred and over the whole mask, its
whitened cosine with that vector, and its own shares by spectrum and by multipole.

SCOPE -- what this receipt does NOT compute.  It forms no limit, no crossing and no width, and it
pins no parameter of the fit.  60's own figures are CITED and never re-measured: its total
difference in the sound horizon, its range split, and its conclusions.  THE REMAINDER IS A
SUBTRACTION AND NOT A MEASUREMENT -- 60's figure minus this revision's -- and the arm that reports
it says so, because the two constructions may differ by more than the quantity subtracted.  The
difference vector of the third item is read against a target this seat did not re-derive: 60's own
vector, rebuilt bit-identically at a previous revision and read from that record.  One registered
read is WITHDRAWN as unevaluable rather than adapted, and an arm asserts the withdrawal so it
cannot be mistaken for a pass.  It mints no quote-pin key.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7981_cc66_the_sound_horizon_integrand_the_amplitude_projected_shares_and_'
                   'the_neff_repair_sized_on_the_spectrum')

_bad, _ran = [], []


def arm(label, ok):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label)
    if not ok:
        _bad.append(label)


def main():
    IN = json.load(io.open(os.path.join(DIR, 'integrand.json'), encoding='utf-8'))
    SH = json.load(io.open(os.path.join(DIR, 'shares.json'), encoding='utf-8'))
    NE = json.load(io.open(os.path.join(DIR, 'neff_on_the_spectrum.json'), encoding='utf-8'))
    RAW, PRJ = SH['raw'], SH['amplitude_removed']

    # ---- the order's two questions, answered as identities ------------------------------------
    arm('THE PROJECTION QUESTION IS ANSWERED AS AN IDENTITY AND NOT AS A CLAIM: the acoustic angle '
        'is the sound horizon over `DAstar` to a relative `0.000e+00`, and `DAstar` is the '
        'COMOVING RADIAL distance to last scattering to a relative `0.000e+00` -- so it is the '
        'distance-measure-like one, which is what was asked',
        float(IN['theta_star_identity_relative']) == 0.0
        and float(IN['DAstar_is_comoving_relative']) == 0.0
        and abs(float(IN['DAstar_Mpc']) - 13955.744867) < 5e-6
        and abs(float(IN['comoving_radial_distance_to_z_star']) - 13955.744867) < 5e-6)
    arm('and the other question is answered in the record rather than only in prose: the previous '
        'revision`s shares were read WITHOUT the amplitude direction removed, which is why the '
        're-read below is owed',
        SH['answer_to_sixty'].startswith('NO')
        and int(SH['camb_solves']) == 0)

    # ---- item 48(1): the integrand ------------------------------------------------------------
    #: THE LENGTHENING FIGURE THE INDEX ROW PRINTS
    arm('THE SPECIES SWITCH LENGTHENS THE SOUND HORIZON, AND THE SKETCH HOLDS ON THE REAL '
        'INTEGRAND: from `145.12008398` to `145.34287308` Mpc, a rise of `+0.153521` per cent, '
        'which is `1.0167` of the `+0.151` per cent sketch -- under two per cent away',
        abs(float(IN['r_star_camb']) - 145.12008398) < 5e-8
        and abs(float(IN['r_star_camb_at_3000']) - 145.34287308) < 5e-8
        and float(IN['r_star_camb_at_3000']) > float(IN['r_star_camb'])
        and abs(float(IN['N_eff_percent_on_camb']) - 0.153521) < 5e-6
        and abs(float(IN['fraction_of_69_sketch']) - 1.0167) < 5e-5)
    #: THE SHARE AND THE REMAINDER THE INDEX ROW PRINTS
    arm('and against the total of record that is `0.7833` of it, leaving `+0.042479` per cent -- '
        'BUT THE REMAINDER IS A SUBTRACTION AND NOT A MEASUREMENT, which the record says in its '
        'own field: it is the other seat`s figure minus this one, so it carries whatever the two '
        'constructions differ by',
        abs(float(IN['N_eff_share_of_sixty_total']) - 0.7833) < 5e-5
        and abs(float(IN['remainder_percent_not_measured_here']) - 0.042479) < 5e-7
        #: the FIELD NAME carries the clause, which is why this arm reads the record's own key
        #: and not the module's prose.  A first form of this receipt asserted the sentence "NOT
        #: measured here" out of `integrand.py`, which MINTED A QUOTE-PIN KEY -- the ratchet
        #: caught it on the push, and the header's claim to mint none was false while it stood.
        #: Asserting the key is the same force without pinning anybody's wording.
        and 'remainder_percent_not_measured_here' in IN
        and not any(k == 'remainder_percent' or k == 'remainder' for k in IN))
    #: THE INTEGRAND FIGURES THE INDEX ROW PRINTS
    arm('the integrand is banked from CAMB`s own background and not from a formula of this seat`s: '
        'at last scattering the density ratio is `0.61735046` and the sound speed `0.45398061`, so '
        'its square is `0.20609839` -- between a sixth and a quarter, as a photon-baryon fluid at '
        'that ratio must be',
        abs(float(IN['grid']['R'][0]) - 0.61735046) < 5e-9
        and abs(float(IN['grid']['c_s'][0]) - 0.45398061) < 5e-9
        and 1.0 / 6.0 < float(IN['grid']['c_s'][0]) ** 2 < 0.25
        and int(IN['grid']['n']) == 30)
    arm('and this revision`s own trapezoid is compared against the code`s integrator rather than '
        'trusted: `145.04152565` Mpc against `145.12008398`, `0.0541` per cent apart, which is '
        'reported because it is what bounds a remainder test taken on this grid',
        abs(float(IN['trapezoid_r_s']) - 145.04152565) < 5e-8
        and abs(100.0 * float(IN['trapezoid_vs_camb_relative']) - 0.0541) < 5e-5)

    # ---- item 48(2): the shares re-read -------------------------------------------------------
    arm('the re-read is a RE-READ: its raw column reproduces the previous revision`s own fourteen '
        'figures at a relative `0.000e+00`, at zero new solves',
        float(SH['raw_reproduces_r7977']) == 0.0 and len(RAW) == 14)
    #: THE TWO FACTS THE INDEX ROW PRINTS, AND THEY PULL APART
    arm('AND THE TWO FACTS PULL APART, WHICH IS THE ANSWER: removing the amplitude barely touches '
        'the difference vector -- its window norm falls `3.693530` to `3.691250`, keeping '
        '`0.999383`, because the vector is almost orthogonal to the model already, whose own share '
        'is `0.000617` -- yet the RANKING is reshuffled, the top member changing from the species '
        'number at `0.401254` to the recombination correction at `0.547875`',
        abs(float(SH['delta_norm_in_window']) - 3.693530) < 5e-6
        and abs(float(SH['delta_norm_after_removal']) - 3.691250) < 5e-6
        and abs(float(SH['model_direction_raw_alone_fraction']) - 0.000617) < 5e-6
        and SH['top_member']['raw'] == 'N_eff'
        and SH['top_member']['amplitude_removed'] == 'recomb AGauss1'
        and abs(float(PRJ['recomb AGauss1']) - 0.547875) < 5e-6)
    arm('so what the amplitude removes from the TEMPLATES is large where what it removes from the '
        'target is negligible, and the shares mostly RISE: the helium fraction `0.298091` to '
        '`0.532483` and the optical depth `0.000656` to `0.039984`, while the two weakest '
        'recombination knobs fall almost to nothing',
        abs(float(PRJ['Y_He']) - 0.532483) < 5e-6
        and abs(float(PRJ['tau']) - 0.039984) < 5e-6
        and float(PRJ['Y_He']) > float(RAW['Y_He'])
        and float(PRJ['recomb fudge']) < float(RAW['recomb fudge']))
    arm('TWO REGISTERED READS ARE REFUTED HERE AND THE REASONING BEHIND ONE OF THEM IS NAMED AS '
        'WRONG: shares were registered to fall or stay equal and most rose, because projecting a '
        'shared direction out of BOTH sides can improve the alignment of what remains; and the '
        'six-parameter joint share was registered to fall below `0.631956` and rises to '
        '`0.633309`',
        abs(float(SH['six_parameter_joint']['amplitude_removed']) - 0.633309) < 5e-6
        and float(SH['six_parameter_joint']['amplitude_removed'])
        > float(SH['six_parameter_joint']['raw'])
        and len(SH['arms_failed']) == 2)
    arm('AND ONE READ IS WITHDRAWN AS UNEVALUABLE RATHER THAN ADAPTED, with the withdrawal '
        'recorded in the record`s own field and its cause named: it was registered against an '
        'amplitude member this table does not have, the figure in the registration belonging to a '
        'different revision`s table at a different cosmology -- two tables conflated when the '
        'registration was written',
        SH['withdrawn']['read'] == '\u24b7\u24f7'
        and 'does not have' in SH['withdrawn']['reason']
        and SH['withdrawn']['substitute'] == 'model_direction_raw_alone_fraction'
        and 'A_s' not in RAW)

    # ---- item 48(3): the switch on the spectrum ------------------------------------------------
    #: THE FRACTION FIGURES THE INDEX ROW PRINTS
    arm('CARRIED TO THE SPECTRUM THE SAME SWITCH IS A LARGE PART OF THE DIFFERENCE: its whitened '
        'norm is `0.731515` of the difference vector`s, and it accounts for `0.278823` of it over '
        'the whole mask and `0.422641` below multipole eight hundred -- more where the two codes '
        'part, less overall',
        abs(float(NE['norm_ratio_to_delta']) - 0.731515) < 5e-6
        and abs(float(NE['fraction_whole_mask']) - 0.278823) < 5e-6
        and abs(float(NE['fraction_below_800']) - 0.422641) < 5e-6
        and float(NE['fraction_below_800']) > float(NE['fraction_whole_mask'])
        and max(float(NE['fraction_whole_mask']), float(NE['fraction_below_800'])) < 0.5)
    #: THE COSINE THE INDEX ROW PRINTS, AND THE REFUTATION THAT IS GOOD NEWS
    arm('AND THE LAST REGISTERED READ IS REFUTED IN THE DIRECTION THAT MAKES THE REPAIR WORTH '
        'MAKING: the switch points ALONG the difference, whitened cosine `+0.69275136` over the '
        'whole mask and `+0.81649063` below multipole eight hundred, where a NEGATIVE cosine was '
        'registered -- and with the sign convention the record states, positive is what it should '
        'be, so the registered sign was this seat`s reasoning and not a measurement',
        abs(float(NE['cosine_whole_mask']) - 0.69275136) < 5e-9
        and abs(float(NE['cosine_below_800']) - 0.81649063) < 5e-9
        and float(NE['cosine_whole_mask']) > 0.0
        and 'instrument`s side minus this' in NE['sign_convention']
        and len(NE['arms_failed']) == 1)
    arm('its own weight sits where a damping effect`s should, which is a consistency check on the '
        'switch rather than a new claim: `0.835073` of its norm at or above multipole eight '
        'hundred, and most of it in temperature at `0.708104` against `0.614372` in the cross '
        'spectrum and `0.348045` in polarisation',
        abs(float(NE['own_share_at_or_above_800']) - 0.835073) < 5e-6
        and abs(float(NE['own_share_by_block']['TT']) - 0.708104) < 5e-6
        and abs(float(NE['own_share_by_block']['TE']) - 0.614372) < 5e-6
        and abs(float(NE['own_share_by_block']['EE']) - 0.348045) < 5e-6)
    arm('and the whole revision cost four CAMB solves against a registered bound of fifteen, the '
        'middle item spending none',
        int(IN['camb_solves']) + int(SH['camb_solves']) + int(NE['camb_solves']) == 4
        and int(SH['camb_solves']) == 0)

    print('\n  %d arm-check(s), %d failed' % (len(_ran), len(_bad)))
    if _bad:
        print('  FAILED: ' + '; '.join(_bad))
    #: an EXPLICIT assert, not a `return 1` over a list: corpus/acting_check.py's collection
    #: clause reads `fail\w*\.append`.
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    print('  VERDICT: the species switch lengthens the sound horizon by four fifths of the gap and '
          'points along the difference; the amplitude reshuffles the ranking without touching the '
          'target')
    return 0


if __name__ == '__main__':
    sys.exit(main())
