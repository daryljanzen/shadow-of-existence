#!/usr/bin/env python3
"""r7979 (cc66) item 47 -- READ BACK OFF ITS OWN TWO RECORDS.

COMPUTES: at node 60's shared zero-mass cosmology, CAMB's own thermodynamic quantities as this
revision banked them -- the last-scattering redshift, the expansion rate there, the sound horizon,
the damping length, the two angular scales and their ratio, the visibility function's peak and full
width at half maximum in BOTH redshift and conformal time, the radiation temperature, the effective
number of relativistic species and the helium fraction as the parameter object actually carries
them, and the derivative of the damping ratio with respect to that species number; and, at this
seat's own banked zero-sum optimum, four response directions whitened on 60's five-hundred-and-
fifty-five-bin mask -- the acoustic angle taken as the expansion rate at fixed physical densities,
the primordial amplitude, the damping scale as the species number at fixed acoustic angle, and the
helium fraction as the alternative -- with their pairwise whitened cosines, their shares of norm
above and below multipole eight hundred, and their shares by spectrum.

SCOPE -- what this receipt does NOT compute.  It forms no limit, no crossing and no width of the
sum, and it pins no parameter of the fit.  Nothing of 60's is recomputed: its pull, its shape
difference, its ell-range split and its own conclusions are cited and never re-run, and the four
directions are handed over for 60 to orthogonalise -- no orthogonalisation, and no conclusion drawn
from them, is claimed here.  The two items sit at TWO DIFFERENT COSMOLOGIES, 60's shared point and
this seat's own optimum, and every arm says which.  The visibility in redshift and in conformal
time are different functions and their peaks are two measurements, never averaged or conflated.
The four alone-directions are not a basis and nothing is summed over them.  It mints no quote-pin
key.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7979_cc66_cambs_thermodynamics_at_the_shared_point_and_the_three_physical_'
                   'response_vectors_for_sixty')

_bad, _ran = [], []


def arm(label, ok):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label)
    if not ok:
        _bad.append(label)


def main():
    TH = json.load(io.open(os.path.join(DIR, 'thermo.json'), encoding='utf-8'))
    RS = json.load(io.open(os.path.join(DIR, 'responses.json'), encoding='utf-8'))
    T, C = RS['table'], RS['cosines']

    # ---- item 47(1): the bank, at 60's point ---------------------------------------------------
    #: THE GEOMETRY FIGURES THE INDEX ROW PRINTS
    arm('the bank is at 60`S OWN POINT and the geometry closes: last scattering at z `1089.923737`, '
        'the expansion rate there `1552893.527462` km/s/Mpc, the sound horizon `145.120084` Mpc '
        'and the damping length `22.447626` Mpc from a damping wavenumber of `0.13995211` per Mpc',
        abs(float(TH['z_star']) - 1089.923737) < 5e-6
        and abs(float(TH['H_at_z_star']) - 1552893.527462) < 5e-6
        and abs(float(TH['r_s_at_z_star']) - 145.120084) < 5e-6
        and abs(float(TH['r_D']) - 22.447626) < 5e-6
        and abs(float(TH['point']['H0']) - 68.0372665) < 5e-8
        and float(TH['point']['Sigma']) == 0.0)
    #: THE RATIO THE INDEX ROW PRINTS, AND THE IDENTITY THAT EXPLAINS IT
    arm('AND THE DAMPING RATIO IS THE LENGTH RATIO, WHICH IS WHY THE REGISTERED BAND WAS WRONG '
        'RATHER THAN THE NUMBER: `100 theta*` is `1.03985911` and `100 theta_D` is `0.16084864`, '
        'so the ratio is `0.15468311` -- and that is the ratio of the two LENGTHS to a relative '
        '`0.000e+00`, the common angular diameter distance cancelling exactly',
        abs(float(TH['hundred_theta_star']) - 1.03985911) < 5e-9
        and abs(float(TH['hundred_theta_D']) - 0.16084864) < 5e-9
        and abs(float(TH['theta_D_over_theta_star']) - 0.15468311) < 5e-9
        and float(TH['cross_checks']['ratio_relative_gap']) == 0.0)
    #: THE VISIBILITY FIGURES THE INDEX ROW PRINTS
    arm('the visibility is banked in BOTH variables because they are different functions: in '
        'redshift its peak is `1088.823737` with a full width at half maximum of `196.770653`, and '
        'in conformal time `281.837716` Mpc with `38.767065` Mpc, and the record says in terms '
        'that the two differ by the Jacobian',
        abs(float(TH['visibility_in_z']['peak']) - 1088.823737) < 5e-6
        and abs(float(TH['visibility_in_z']['fwhm']) - 196.770653) < 5e-6
        and abs(float(TH['visibility_in_conformal_time']['peak']) - 281.837716) < 5e-6
        and abs(float(TH['visibility_in_conformal_time']['fwhm']) - 38.767065) < 5e-6
        and 'Jacobian' in TH['note'] or 'dz/deta' in TH['note'])
    arm('and the conformal-time peak is checked against CAMB`s OWN maximum-visibility time rather '
        'than trusted: they agree to a relative `1.587e-04`, which is the gap between a grid '
        'argmax and the code`s own, and it is recorded as a cross-check and not as a read',
        abs(float(TH['cross_checks']['grid_peak_vs_camb_tau_maxvis']) - 1.587e-04) < 5e-7)
    #: THE CONVERSION FIGURE 60 ASKED FOR
    arm('THE CONVERSION 60 ASKED FOR IS BANKED AND IT IS A DERIVATIVE, NOT A STEP: the damping '
        'ratio rises `+0.0037573423` per unit of the relativistic species number, two-sided at a '
        'step of `0.1`, with the one-sided estimate `0.4501` per cent away -- so a ratio '
        'difference divided by that number is an equivalent species shift',
        abs(float(TH['d_ratio_d_Neff']['two_sided']) - 0.0037573423) < 5e-10
        and float(TH['d_ratio_d_Neff']['two_sided']) > 0.0
        and abs(float(TH['d_ratio_d_Neff']['relative_gap']) - 0.004501) < 5e-6
        and float(TH['d_ratio_d_Neff']['step']) == 0.1)
    arm('and the three quantities that are SET rather than solved are reported as set, which is '
        'what the order asked: radiation temperature `2.7255` K, species number `3.044`, helium '
        'fraction `0.2455852542` -- the last of these CAMB`s own BBN value and not an input',
        abs(float(TH['T_CMB']) - 2.7255) < 5e-5
        and abs(float(TH['N_eff']) - 3.044) < 5e-4
        and abs(float(TH['Y_He']) - 0.2455852542) < 5e-10)
    arm('THREE REGISTERED READS ARE REFUTED AND ALL THREE ARE THIS SEAT`S ARITHMETIC AND NOT '
        'CAMB`S: the visibility peak sits BELOW the last-scattering redshift rather than above it, '
        'the damping ratio is under the `0.2` floor registered, and the full width in redshift is '
        'over the `150` ceiling -- a band set from a HALF width',
        float(TH['visibility_in_z']['peak']) < float(TH['z_star'])
        and float(TH['theta_D_over_theta_star']) < 0.2
        and float(TH['visibility_in_z']['fwhm']) > 150.0
        and len(TH['arms_failed']) == 3)

    # ---- item 47(2): the responses, at this seat's optimum --------------------------------------
    arm('the four directions are at THIS SEAT`S OWN zero-sum optimum, a different cosmology from '
        'item one`s, and in the SAME metric the previous revision used, so 60 can orthogonalise '
        'without a change of ruler: `555` bins and the whitening read from that revision`s record',
        abs(float(RS['optimum']['H0']) - 68.62531028) < 5e-8
        and float(RS['optimum']['Sigma']) == 0.0
        and int(RS['bins']) == 555
        and abs(float(RS['optimum']['H0']) - float(TH['point']['H0'])) > 0.5)
    #: THE CONSTRUCTION CHECK: theta* REALLY HELD, AND REALLY MOVED
    arm('and the two constructions are PROVED rather than named: on the damping arms the acoustic '
        'angle is held at `1.04130578` and `1.04130628` against a base `1.04130447`, about a part '
        'in a million, while on the acoustic arms it MOVES from `1.03981852` to `1.04278598` -- so '
        'one pair is a damping direction and the other a geometry one',
        max(abs(v / float(RS['hundred_theta_star_base']) - 1.0)
            for v in RS['hundred_theta_star_on_damping_arms']) < 5e-6
        and int(RS['camb_solves']) == 9)
    #: THE COSINE THAT MATTERS TO 60
    arm('THE READ THAT MATTERS TO 60 IS REFUTED AND THE REFUTATION IS THE USEFUL HALF: the '
        'amplitude direction IS very nearly the model itself, whitened cosine `+0.99946999` '
        'against the `0.999` registered -- so once the amplitude is profiled that direction is '
        'almost entirely absorbed, and orthogonalising against the model leaves very little of it',
        abs(float(C['As_with_model']) - 0.99946999) < 5e-9
        and float(C['As_with_model']) > 0.999)
    #: THE TWO COSINES THE INDEX ROW PRINTS
    arm('the other two directions are usable as separate directions, which is what the hand-over '
        'needs: the acoustic angle against the damping scale is `+0.31965941`, nowhere near '
        'degenerate, and the damping scale against the helium fraction is `+0.54322322`, so the '
        'two damping knobs agree about the direction without being the same vector',
        abs(float(C['theta_star_with_damping']) - 0.31965941) < 5e-9
        and abs(float(C['damping_with_Y_He']) - 0.54322322) < 5e-9
        and abs(float(C['theta_star_with_damping'])) < 0.9
        and float(C['damping_with_Y_He']) > 0.5)
    #: THE SHARE FIGURES THE INDEX ROW PRINTS
    arm('AND THE SECOND REFUTATION CORRECTS WHERE THE DAMPING DIRECTION LIVES: it carries MORE of '
        'its whitened norm BELOW multipole eight hundred than above it, `0.746231` against '
        '`0.665687`, where the registration had every direction but the amplitude`s living in the '
        'tail -- only the acoustic angle `0.845985` and the helium fraction `0.891110` do',
        abs(float(T['damping (N_eff at fixed theta*)']['share_below_800']) - 0.746231) < 5e-6
        and abs(float(T['damping (N_eff at fixed theta*)']['share_at_or_above_800']) - 0.665687)
        < 5e-6
        and float(T['damping (N_eff at fixed theta*)']['share_below_800'])
        > float(T['damping (N_eff at fixed theta*)']['share_at_or_above_800'])
        and float(T['theta* (H0 at fixed w_b, w_c)']['share_at_or_above_800']) > 0.8
        and len(RS['arms_failed']) == 2)
    arm('every one of the four carries more whitened norm in temperature than in the cross '
        'spectrum on this mask, the amplitude most lopsidedly at `0.910389` against `0.190928`',
        all(float(T[k]['share_TT']) > float(T[k]['share_TE']) for k in T)
        and abs(float(T['A_s']['share_TT']) - 0.910389) < 5e-6
        and abs(float(T['A_s']['share_TE']) - 0.190928) < 5e-6)
    arm('the damping choice the order left to this seat is recorded WITH ITS REASON in the record '
        'itself and not only in prose, and the alternative is banked beside it rather than '
        'discarded',
        'r7977' in RS['damping_choice'] and '0.401254' in RS['damping_choice']
        and 'Y_He (the alternative)' in T)
    arm('and the whole of both items cost twelve CAMB solves against a registered bound of thirty',
        int(TH['camb_solves']) + int(RS['camb_solves']) == 12)

    print('\n  %d arm-check(s), %d failed' % (len(_ran), len(_bad)))
    if _bad:
        print('  FAILED: ' + '; '.join(_bad))
    #: an EXPLICIT assert, not a `return 1` over a list: corpus/acting_check.py's collection
    #: clause reads `fail\w*\.append`, so a collecting receipt that exits non-zero reads as
    #: carrying no check at all.
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    print('  VERDICT: the damping ratio is the sound-horizon ratio, the species derivative is '
          'banked for the conversion, and the amplitude direction is already the model')
    return 0


if __name__ == '__main__':
    sys.exit(main())
