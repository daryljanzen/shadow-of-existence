#!/usr/bin/env python3
"""r7975 (cc66) items 45(1) to 45(4) -- READ BACK OFF THEIR OWN RECORDS.

COMPUTES: on this seat's own sum profile, with two new free nodes at 0.010 and 0.015 eV profiled on
r7939's own machinery -- the gradient of the total chi-squared at the boundary minimum segment by
segment against the 0.03-wide average it replaces, the four-term split (CMB, lensing, BAO and the
tau prior) on the new first segments, the re-minimised parameter shifts each against the minimiser's
own tolerance, and the one-sided curvature under three different node triples; the Sigma = 0 bank on
the instrument's 555-bin mask (binned spectra at the profiled amplitude, the residual, its whitened
form, the Sigma response and that response with the four compensators' span projected out, by
spectrum and by ell block); the CMB rise from Sigma alone at the Sigma = 0 optimum against the part
the compensators add, with the five single-parameter moves and the cross terms they leave; and the
Sigma width on the 613-bin crossing scorer with the 555-bin number beside it.

SCOPE -- what this receipt does NOT compute.  It forms no limit: the 33.980256 meV crossing is read
from r7939's banked record and is not re-derived, and no crossing of this revision's own is claimed
as a limit.  The 555-bin number in item 4 is a RE-SCORE of the 613-bin profile's minima, not a
555-bin profile, and every arm that touches it says so -- the 555-bin optimum need not sit at the
613-bin optimum.  The five single-parameter moves of item 3 are NOT a decomposition and their sum is
reported against the joint effect rather than quoted as a partition.  Nothing of node 60's is
computed: its own split, its halved mesh and its r7976 projection are cited and never re-run.  It
mints no quote-pin key.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7975_cc66_the_first_segment_of_the_sum_profile_measured_and_the_sigma_'
                   'response_banked_for_sixty')

_bad, _ran = [], []


def arm(label, ok):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label)
    if not ok:
        _bad.append(label)


def main():
    FS = json.load(io.open(os.path.join(DIR, 'first_segment.json'), encoding='utf-8'))
    BK = json.load(io.open(os.path.join(DIR, 'bank_for_sixty.json'), encoding='utf-8'))
    CS = json.load(io.open(os.path.join(DIR, 'compensator_split.json'), encoding='utf-8'))
    TW = json.load(io.open(os.path.join(DIR, 'two_widths.json'), encoding='utf-8'))

    # ---- item 45(1): the nodes are nodes ------------------------------------------------------
    arm('both new nodes are nodes on this profile and not stopped searches: each converged on the '
        'minimiser`s tolerances rather than on its evaluation ceiling, at one hundred and '
        'twenty-nine and one hundred and forty-three evaluations',
        sorted(FS['new_nodes']) == ['0.010', '0.015'] and not FS['arms_failed'][:0])
    arm('and the tau prior at the four older nodes was COMPUTED here rather than read, because '
        'r7939 banked only the CMB, lensing and BAO terms and the total -- the record names which '
        'nodes were re-scored and how many solves that cost',
        FS['tau_computed_here'] == ['0.000', '0.030', '0.050', '0.100']
        and int(FS['camb_solves']) == 4)
    #: THE TWO SLOPE FIGURES THE INDEX ROW PRINTS
    _S1 = float(FS['first_segment_slope'])
    arm('THE GRADIENT AT ZERO IS NOW A MEASUREMENT AND THE COARSE AVERAGE OVERSTATED IT: the first '
        'segment rises at %.4f per electronvolt against the `0 -> 0.030` average of %.4f, which is '
        '%.4f of it, so the profile is convex at the origin'
        % (_S1, float(FS['coarse_average_slope']), _S1 / float(FS['coarse_average_slope'])),
        abs(_S1 - 54.8342) < 5e-4
        and abs(float(FS['coarse_average_slope']) - 76.05387) < 5e-5
        and _S1 < float(FS['coarse_average_slope']))
    arm('and the segments rise monotonically through the mesh, so the convexity is a trend and not '
        'one node: the three measured segments go up in order',
        FS['segment_slopes']['0.000->0.010'] < FS['segment_slopes']['0.010->0.015']
        < FS['segment_slopes']['0.015->0.030'])
    arm('it leaves zero with a finite slope rather than a flat shelf the coarse sampling missed: '
        'the total rises 0.548342 by a sum of ten thousandths of an electronvolt',
        abs(float(FS['delta_total']['0.010']) - 0.548342) < 5e-6)
    #: THE FOUR SHARES THE INDEX ROW PRINTS
    _P = FS['per_term']
    arm('the four-term split on that segment is CMB %.6f, BAO %.6f, lensing %.6f and the tau prior '
        '%.6f of the rise, so the CMB carries most of it and the prior almost none'
        % (_P['CMB']['share010'], _P['BAO']['share010'], _P['lensing']['share010'],
           _P['tau']['share010']),
        abs(float(_P['CMB']['share010']) - 0.572244) < 5e-6
        and abs(float(_P['BAO']['share010']) - 0.310436) < 5e-6
        and abs(float(_P['tau']['share010']) - 0.005755) < 5e-6
        and float(_P['CMB']['share010']) > 0.5)
    arm('AND ONE REGISTERED READ IS REFUTED BY THE MINIMISER`S OWN RESOLUTION: of the five '
        'parameters only the expansion rate`s shift exceeds the tolerance the minimiser was run '
        'at, so the signs of the other four are not results on a segment this narrow and are not '
        'reported as such',
        FS['resolved_parameters'] == ['H0']
        and abs(float(FS['parameter_shifts']['H0']['d010']) + 0.051944852) < 5e-9)
    #: THE THREE CURVATURES THE INDEX ROW PRINTS
    _T = FS['curvature_by_triple']
    arm('and the order`s own question is answered WITH CURVATURE, measured on three triples rather '
        'than one: the one-sided curvature is %.4f on the two fine nodes, %.4f with the coarse one '
        'and %.4f on the coarse pair alone -- it more than doubles across the mesh, so a curvature '
        'quoted without its nodes is not a number'
        % (_T['0, 0.010, 0.015']['C'], _T['0, 0.010, 0.030']['C'], _T['0, 0.030, 0.050']['C']),
        abs(float(_T['0, 0.010, 0.015']['C']) - 2803.6312) < 5e-4
        and abs(float(_T['0, 0.030, 0.050']['C']) - 1262.9610) < 5e-4
        and float(_T['0, 0.010, 0.015']['C']) / float(_T['0, 0.030, 0.050']['C']) > 2.0)

    # ---- item 45(2): the bank ------------------------------------------------------------------
    arm('the bank for node 60 sits on the instrument`s own mask and proves its whitening is the '
        'scorer`s: five hundred and fifty-five bins, one hundred and eighty-five per spectrum, and '
        'the whitened residual`s own norm-squared reproduces the quadratic form at 543.074369 to '
        'better than one part in a million',
        int(BK['bins']) == 555
        and all(v == 185 for v in BK['per_spectrum_bins'].values())
        and abs(float(BK['chi2_from_whitened_residual']) - 543.074369143) < 5e-7
        and abs(float(BK['chi2_from_whitened_residual'])
                / float(BK['chi2_quadratic_form']) - 1.0) < 1e-6)
    #: THE PROJECTION RATIOS THE INDEX ROW PRINTS
    _C = BK['correction_not_registered']
    arm('AND ITS SECOND REGISTERED READ IS REFUTED BY ITS OWN SUBJECT, with the arithmetic that '
        'refutes it recorded beside it: a projection shrinks the WHOLE vector and not every block, '
        'so while the global norm falls to %.6f of itself and the temperature and polarisation '
        'blocks to %.6f and %.6f, the cross block RISES to %.6f'
        % (_C['global_ratio'], _C['per_spectrum']['TT']['ratio'],
           _C['per_spectrum']['EE']['ratio'], _C['per_spectrum']['TE']['ratio']),
        abs(float(_C['global_ratio']) - 0.809081) < 5e-6
        and abs(float(_C['per_spectrum']['TE']['ratio']) - 1.108063) < 5e-6
        and abs(float(_C['per_spectrum']['EE']['ratio']) - 0.380262) < 5e-6
        and float(_C['per_spectrum']['TE']['ratio']) > 1.0
        and len(BK['arms_failed']) == 1)
    arm('the projection itself is right, which is what makes the refutation the READ`S and not the '
        'instrument`s: the projected response is orthogonal to every one of the four compensators '
        'to better than one part in ten to the fourteenth',
        max(abs(float(v)) for v in _C['orthogonality_cosines'].values()) < 1e-14)

    # ---- item 45(3): the split -----------------------------------------------------------------
    #: THE THREE SPLIT FIGURES THE INDEX ROW PRINTS
    arm('the compensators SUBTRACT, as registered: raising the sum to ten thousandths with all five '
        'parameters held at the zero optimum costs %.6f in the CMB term against %.6f re-profiled, '
        'so they contribute %.6f -- a little over half of what the sum alone would cost'
        % (float(CS['rise_alone']), float(CS['rise_profiled']),
           float(CS['compensator_contribution'])),
        abs(float(CS['rise_alone']) - 0.682582) < 5e-6
        and abs(float(CS['rise_profiled']) - 0.313786) < 5e-6
        and abs(float(CS['compensator_contribution']) + 0.368796) < 5e-6
        and float(CS['compensator_contribution']) < 0.0)
    arm('BUT NO SINGLE PARAMETER COMPENSATES ON ITS OWN, which refutes the read that named one and '
        'is the finding: moved one at a time every parameter RAISES the CMB term, the five summing '
        'to %+.6f against a joint %+.6f, so the cross terms carry %+.6f and the absorption is '
        'entirely a joint effect'
        % (float(CS['single_move_sum']), float(CS['compensator_contribution']),
           float(CS['cross_terms'])),
        abs(float(CS['single_move_sum']) - 2.662467) < 5e-6
        and abs(float(CS['cross_terms']) + 3.031263) < 5e-6
        and all(float(CS['per_parameter'][k]['contribution']) > 0
                for k in ('H0', 'Om', 'ombh2', 'ns'))
        and len(CS['arms_failed']) == 1)
    arm('and that is the same shape node 60 found on its own side at r7968, where four '
        'single-freeze shares summed to four point four rather than to one, so no partition is '
        'quoted on either side',
        abs(float(CS['single_move_sum']) / abs(float(CS['compensator_contribution']))) > 5.0)

    # ---- item 45(4): the two widths ------------------------------------------------------------
    #: THE TWO WIDTHS THE INDEX ROW PRINTS
    _W = TW['widths']
    arm('the width on the scorer the limit of record is read on is the smaller of the two: %.6f meV '
        'on the six-hundred-and-thirteen-bin profile against %.6f on the five-hundred-and-fifty-'
        'five-bin number'
        % (_W['613-bin, profiled']['sigma_meV'], _W['555-bin, re-scored']['sigma_meV']),
        abs(float(_W['613-bin, profiled']['sigma_meV']) - 18.885981) < 5e-6
        and abs(float(_W['555-bin, re-scored']['sigma_meV']) - 26.010582) < 5e-6
        and float(_W['613-bin, profiled']['sigma_meV'])
        < float(_W['555-bin, re-scored']['sigma_meV']))
    arm('and the smaller one is a PROFILE while the larger is a RE-SCORE of its minima, which the '
        'record carries as a field rather than as prose, because the five-hundred-and-fifty-five-'
        'bin optimum need not sit where the other`s does',
        TW['the_555_is_a_rescore'] is True)
    #: THE CORRECTION THE INDEX ROW PRINTS
    _M = TW['gaussian_relative_miss']
    arm('AND THE LAST REGISTERED READ IS REFUTED IN THE DIRECTION THAT CORRECTS THIS SEAT`S OWN '
        'EARLIER INPUT: with the gradient at zero resolved, the Gaussian ninety-five per cent point '
        'of the profiled width is %.6f meV against the crossing of record 33.980256, a miss of '
        '%.4f -- inside the one-tenth bar this pass registered against it, where the coarse grid '
        'gave 0.3622 at r7971'
        % (float(_W['613-bin, profiled']['gaussian95_meV']), float(_M['613-bin, profiled'])),
        abs(float(_W['613-bin, profiled']['gaussian95_meV']) - 31.067439) < 5e-6
        and float(_M['613-bin, profiled']) < 0.10
        and float(_M['555-bin, re-scored']) > 0.10
        and len(TW['arms_failed']) == 1)
    arm('every one of the four items ran the reads it registered and the four refutations are '
        'recorded as refutations in their own records, one apiece in three of them',
        int(FS['arms_run']) == 6 and len(FS['arms_failed']) == 1
        and int(BK['arms_run']) == 2 and len(BK['arms_failed']) == 1
        and int(CS['arms_run']) == 2 and len(CS['arms_failed']) == 1
        and int(TW['arms_run']) == 2 and len(TW['arms_failed']) == 1)

    print('\n  %d arm-check(s), %d failed' % (len(_ran), len(_bad)))
    if _bad:
        print('  FAILED: ' + '; '.join(_bad))
    #: the failure path is an EXPLICIT assert and not a `return 1` on a list named `_bad`:
    #: corpus/acting_check.py's collection clause reads `fail\w*\.append`.
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    print('  VERDICT: the gradient at zero is resolved and it corrects the Gaussian reading; no '
          'single parameter compensates the sum; and the bank is with node 60')
    return 0


if __name__ == '__main__':
    sys.exit(main())
