#!/usr/bin/env python3
"""r7971 (cc66) items 43(1) and 43(2) -- READ BACK OFF THEIR OWN RECORDS.

COMPUTES: on node 60's own stated object -- the unwhitened sup-norm of the per-multipole
lensed-TT-over-unlensed-TT ratio's move on 100 <= l <= 1996, base Sigma = 0, denominator one 0.06 eV
sum node, the two arms of each parameter step taken separately -- the four ratios CAMB returns at
this seat's own point, against node 60's four instrument ratios and against the four reads registered
at r7967 for item 41(5); and, from this seat's own banked Sigma profile, the location of its minimum,
two one-sided curvature estimates there, the crossing a pure quadratic carrying that curvature would
give, the signed departure beyond the nodes, and the Gaussian-sigma reading that curvature implies.

SCOPE -- what this receipt does NOT compute.  It forms no limit and no crossing of its own: the
33.980256 meV figure is read from r7939's banked record and is not re-derived, and nothing here moves
it.  It computes no instrument-side quantity: node 60's operator, its grid, its limit columns and its
shares are cited and never re-run.  It does not rescore the WHITENED question r7967 item 41(5) first
asked -- that construction is not the object node 60 published, and it stays in r7967's record as a
different question, still unasked.  The profile's four node values and the location of its minimum
were ALREADY OBSERVED in this seat's own landed r7939 record before r7971's registration was written,
which that registration states in terms; only the derived quantities were registered.  It mints no
quote-pin key.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DIR = os.path.join(ROOT, 'computations', 'beyond_the_wall',
                   'r7971_cc66_the_sup_norm_object_measured_in_camb_and_the_references_sigma_'
                   'profile_curvature_and_its_departure_from_quadratic')

_bad, _ran = [], []


def arm(label, ok):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label)
    if not ok:
        _bad.append(label)


def main():
    SN = json.load(io.open(os.path.join(DIR, 'sup_norm_object.json'), encoding='utf-8'))
    PR = json.load(io.open(os.path.join(DIR, 'sigma_profile.json'), encoding='utf-8'))
    rows, sixty = SN['rows'], SN['sixty']
    F = PR['rows']['free']

    # ---- item 43(1): the construction, before any figure is read -----------------------------
    arm('the object measured is node 60`s own and every part of it is asserted rather than assumed: '
        'the base sum is zero, the denominator is one sum node at six hundredths of an electronvolt, '
        'the window is the scored range from one hundred to one thousand nine hundred and ninety-six, '
        'and it carries one thousand eight hundred and ninety-seven integer multipoles',
        float(SN['base_sum']) == 0.0 and abs(float(SN['node_sum']) - 0.06) < 1e-12
        and SN['window'] == [100, 1996] and int(SN['bins']) == 1897)
    arm('no whitening, mask, amplitude or quadratic form enters it, which is what makes it a '
        'different quantity from the one r7967 measured: the record names the object as node 60`s '
        'unwhitened sup-norm with the arms separate',
        'unwhitened' in SN['object'] and 'arms separate' in SN['object'])
    arm('the point is this seat`s own and not node 60`s, the same point r7967 and r7969 measured on',
        abs(SN['point']['H0'] - 68.398611536) < 1e-9
        and abs(SN['point']['OM'] - 0.301316597) < 1e-9
        and abs(SN['point']['WB'] - 0.022526822) < 1e-9
        and abs(SN['point']['NS'] - 0.968718454) < 1e-9)
    arm('the solve budget registered in advance was spent exactly: ten CAMB solves, and the ratio '
        'exists at every multipole it was measured at -- no unlensed value in the window is zero in '
        'any solve, so nothing was patched or dropped',
        int(SN['camb_solves']) == 10 and int(SN['zero_denominators']) == 0)

    # ---- item 43(1): the figures, each pinned by a comparison ---------------------------------
    #: THE DENOMINATOR THE INDEX ROW PRINTS
    _N = float(SN['node_sup'])
    arm('the denominator is the same size in both codes: CAMB`s own sum-node sup-norm is %.9f '
        'against node 60`s 0.001988266, a factor of 0.986457 -- so the two codes agree on what one '
        'sum node does to the ratio to within two per cent' % _N,
        abs(_N - 0.001961339) < 5e-9
        and abs(_N / float(SN['sixty_node']) - 0.986457) < 5e-6)
    #: THE FOUR RATIOS THE INDEX ROW PRINTS, each against node 60's own
    _R = {p: float(rows[p]['ratio']) for p in ('H0', 'OM', 'WB', 'NS')}
    arm('and the four ratios reproduce node 60`s to within five per cent each: CAMB gives 15.7620 '
        'against 16.0746 for the expansion rate, 8.6533 against 8.3537 for the matter density, '
        '2.9926 against 3.1327 for the baryon density and 0.6379 against 0.6364 for the tilt',
        abs(_R['H0'] - 15.762041) < 5e-5 and abs(_R['OM'] - 8.653349) < 5e-5
        and abs(_R['WB'] - 2.992624) < 5e-5 and abs(_R['NS'] - 0.637853) < 5e-5
        and all(abs(float(rows[p]['factor_against_sixty']) - 1.0) < 0.05
                for p in ('H0', 'OM', 'WB', 'NS')))
    arm('THE BAR THAT COULD HAVE FAILED HOLDS ON ALL FOUR, and it is the arm that decides whose '
        'claim the finding is: every CAMB ratio lies within the registered factor of three of node '
        '60`s, so one grid step moving the operator more than one whole sum node is PHYSICS and not '
        'an artefact of the instrument that reported it',
        float(SN['bar']) == 3.0 and all(rows[p]['within_bar'] for p in rows)
        and not SN['arms_failed'])
    arm('the ordering is shared and there is no inverted neighbouring pair: the expansion rate, the '
        'matter density, the baryon density and the tilt in that order, with the first above one '
        'and the last below it',
        SN['ordering'] == ['H0', 'OM', 'WB', 'NS'] and not SN['inversions']
        and _R['H0'] > 1.0 and _R['NS'] < 1.0)
    arm('and the single place the two codes differ is a coin flip rather than a disagreement: three '
        'of the four parameters put the worse arm on the same side as node 60, and the one that '
        'does not is the expansion rate, whose two arms differ by less than half a per cent of each '
        'other',
        sum(1 for p in rows if rows[p]['arm_matches_sixty']) == 3
        and not rows['H0']['arm_matches_sixty']
        and abs(float(rows['H0']['arm_p']) / float(rows['H0']['arm_m']) - 1.0) < 0.005)

    # ---- item 43(2): the profile, and what it does not have ----------------------------------
    arm('the profile item spent no solve, as registered, and reads this seat`s own banked record',
        int(PR['camb_solves']) == 0 and PR['source'].startswith('r7939_cc66'))
    arm('the minimum sits at the sampled boundary on all four configurations, so every curvature '
        'here is ONE-SIDED and the record says so rather than presenting a two-sided number',
        PR['minimum_is_at_the_sampled_boundary'] is True
        and PR['curvature_is_one_sided'] is True
        and all(float(PR['rows'][c]['min_at']) == 0.0 for c in PR['rows']))
    #: THE CURVATURE SPREAD THE INDEX ROW PRINTS
    _S = float(F['C_spread'])
    arm('THE CURVATURE AT THAT MINIMUM IS NOT A USABLE QUANTITY, measured and not asserted: the '
        'three-node estimate is 1262.9610 and the four-node one 453.4025, which differ by %.4f of '
        'the smaller -- so the single number the question asks for depends on which nodes are used '
        'to read it' % _S,
        abs(float(F['C_three']) - 1262.9610) < 5e-4
        and abs(float(F['C_four']) - 453.4025) < 5e-4 and _S > 1.5)
    arm('and the reason is the shape: the profile is closer to LINEAR than to quadratic in the sum, '
        'the one-parameter linear fit leaving an RMS residual of 0.338064 against the quadratic`s '
        '1.187244, a factor above three',
        F['closer_to'] == 'linear' and abs(float(F['linear_rms']) - 0.338064) < 5e-6
        and abs(float(F['quadratic_rms']) - 1.187244) < 5e-6
        and float(F['quadratic_rms']) / float(F['linear_rms']) > 3.0)
    #: THE TWO CROSSINGS THE INDEX ROW PRINTS, pinned against the banked measured one
    _Q = float(F['quadratic_crossing_meV'])
    arm('so a quadratic carrying that curvature misses the crossing by nearly a factor of two: it '
        'reaches 2.71 at %.6f meV where the banked profile reaches it at 33.980256, a relative miss '
        'of 0.9279' % _Q,
        abs(_Q - 65.509559) < 5e-6
        and abs(float(F['crossing_meV']) - 33.980256) < 5e-6
        and abs(float(F['quadratic_crossing_relative_miss']) - 0.9279) < 5e-4)
    arm('the departure is signed and that is measured too: beyond the nodes the quadratic '
        'OVERSHOOTS, giving 12.025743 at a sum of a tenth of an electronvolt where 9.711180 was '
        'measured',
        F['quadratic_overshoots_at_tenth'] is True
        and abs(float(F['quadratic_at_tenth']) - 12.025743) < 5e-6
        and abs(float(F['measured_at_tenth']) - 9.711180) < 5e-6)
    arm('AND THE CROSSING THEREFORE CANNOT BE QUOTED AS A GAUSSIAN NINETY-FIVE PER CENT LIMIT AT '
        'THAT CURVATURE: the width it implies is 28.138765 meV, whose 1.645 point is 46.288268 '
        'against the measured 33.980256 -- a relative miss of 0.3622',
        abs(float(F['one_sigma_meV']) - 28.138765) < 5e-6
        and abs(float(F['gaussian_95_meV']) - 46.288268) < 5e-6
        and float(F['gaussian_relative_miss']) > 0.10)
    arm('and none of it is peculiar to the free configuration: all four put the minimum at the '
        'boundary, all four are closer to linear than to quadratic, all four quadratics overshoot '
        'at a tenth of an electronvolt, and all four relative misses exceed nine tenths',
        all(PR['rows'][c]['closer_to'] == 'linear'
            and PR['rows'][c]['quadratic_overshoots_at_tenth'] is True
            and float(PR['rows'][c]['quadratic_crossing_relative_miss']) > 0.9
            for c in PR['rows']) and len(PR['rows']) == 4)
    arm('both items ran the reads they registered and nothing else, with nothing failing in either '
        'record', int(SN['arms_run']) == 7 and not SN['arms_failed']
        and int(PR['arms_run']) == 6 and not PR['arms_failed'])

    print('\n  %d arm-check(s), %d failed' % (len(_ran), len(_bad)))
    if _bad:
        print('  FAILED: ' + '; '.join(_bad))
    #: the failure path is an EXPLICIT assert, not a `return 1` on a list named `_bad`:
    #: corpus/acting_check.py's collection clause reads `fail\w*\.append`, so a receipt collecting
    #: into any other name and acting on its return value reads as carrying NO CHECK AT ALL --
    #: which is what the fast job's assertion census caught on this seat's r7969 receipt.
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    print('  VERDICT: one grid step beats one sum node in CAMB too, so the operator finding is '
          'physics; and the sum profile has no usable curvature at its boundary minimum')
    return 0


if __name__ == '__main__':
    sys.exit(main())
