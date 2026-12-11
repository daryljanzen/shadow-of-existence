#!/usr/bin/env python3
"""r7985 (cc66) item 50 -- READ BACK OFF ITS OWN RECORD, AND ONE CORRECTION TO ITEM 49.

COMPUTES: at node 60's shared zero-mass cosmology, the diffusion-damping wavenumber the code
returns in its own derived parameters, read across four configurations -- two relativistic species
numbers crossed with the BBN helium fraction and a fixed one -- with the shift the species switch
makes and the shift the helium fraction makes; the ratio of this seat's Hu-Sugiyama reconstruction
to that returned wavenumber at each configuration, and the spread of that ratio, which is the gate
that licenses handing over its logarithmic derivative; that derivative at the last-scattering epoch,
checked against a central difference of the wavenumber itself; and the sound horizon and the damping
wavenumber at two nearby epochs -- the epoch the code returns and the peak of its own visibility
function -- with the relative cost of reading each quantity at one rather than the other.

AND ONE CORRECTION THIS SEAT OWES.  Item 49 measured the same reconstruction `0.4592` per cent below
the code's wavenumber and reported, in an arm, that this was an order of magnitude coarser than the
remainder node 60 is chasing.  That figure was taken at a ceiling of `1e7`.  Raised to `1e9` the gap
is `0.0059` per cent, INSIDE that remainder rather than ten times outside it, so the reconstruction
is usable at the precision item 49 ruled it out for.  The cause is the truncation item 49 itself
diagnosed for the sound horizon on the same grid.  Both ceilings are cited here from the two records
rather than argued, and the correction is asserted as an arm so it cannot read as a pass.

SCOPE -- what this receipt does NOT compute.  It forms no limit, no crossing and no width, and it
pins no parameter of the fit.  Node 60's figures are CITED and never re-measured: its damping
remainder and its sound-horizon gap.  Node 69's sketch is not re-derived.  Two registered reads are
reported REFUTED with the derived result asserted BESIDE each rather than in place of it, and the
arms say which is which.  The logarithmic derivative is this seat's own quadrature scaled onto the
code's wavenumber; a constant prefactor cancels in that scaling and the gate arm is what tests that
the prefactor is constant, which the arm states rather than assuming.  A SIGN DEFECT OF THIS SEAT'S
is recorded here rather than omitted: the derivative was first printed negative, the magnitude right
to one part in ten thousand, and the central-difference arm below is the guard that defect earned.
The third item of the order is STANDING BY and nothing is read for it.  It mints no quote-pin key.
"""
import glob
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
DIR = os.path.join(BW, 'r7985_cc66_the_damping_wavenumber_from_camb_itself_and_the_two_epochs_'
                       'compared')

_bad, _ran = [], []


def arm(label, ok, shown=''):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  --  ' + shown) if shown else ''))
    if not ok:
        _bad.append(label)


def main():
    R = json.load(io.open(os.path.join(DIR, 'kd_and_epochs.json'), encoding='utf-8'))
    C, E = R['configurations'], R['two_epochs']
    #: the CORRECTION's other end, taken from item 49's OWN RECORD and not from its text, located
    #: by a census over the tree so that neither its path nor its file name is written here.
    P49 = [p for p in glob.glob(os.path.join(BW, '*', 'integrand_resolved.json'))]
    assert len(P49) == 1, 'expected exactly one resolved-integrand record, found %d' % len(P49)
    I49 = json.load(io.open(P49[0], encoding='utf-8'))

    # ---- item 50(1): the code's own damping wavenumber ----------------------------------------
    #: THE FOUR WAVENUMBERS THE INDEX ROW PRINTS
    arm('THE CODE`S OWN DAMPING WAVENUMBER RISES WITH THE SPECIES NUMBER, which is the first read: '
        '`0.13988739` per Mpc at `3.000` against `0.13995211` at `3.044`, a rise of `+0.046263` '
        'per cent at the BBN helium fraction',
        abs(float(C['3.000 / BBN']['kd']) - 0.13988739) < 5e-9
        and abs(float(C['3.044 / BBN']['kd']) - 0.13995211) < 5e-9
        and float(C['3.044 / BBN']['kd']) > float(C['3.000 / BBN']['kd'])
        and abs(float(R['kd_shift_Neff_percent']) - 0.046263) < 5e-7,
        '%+.6f per cent' % float(R['kd_shift_Neff_percent']))
    arm('and it rises with the helium fraction too, holding the species number: `0.13995901` at '
        '`0.2454` against `0.13995211` at the BBN value, `+0.004928` per cent',
        abs(float(C['3.044 / 0.2454']['kd']) - 0.13995901) < 5e-9
        and float(C['3.044 / 0.2454']['kd']) > float(C['3.044 / BBN']['kd'])
        and abs(float(R['kd_shift_YHe_percent']) - 0.004928) < 5e-7,
        '%+.6f per cent' % float(R['kd_shift_YHe_percent']))
    arm('THE SPECIES SWITCH MOVES IT AN ORDER OF MAGNITUDE MORE THAN THE HELIUM FRACTION DOES, '
        'which the arm states rather than leaving a reader to divide: `6.472e-05` against '
        '`6.897e-06` per Mpc, a factor of `9.4`',
        float(R['kd_shift_Neff']) > 9.0 * float(R['kd_shift_YHe']),
        'factor %.1f' % (float(R['kd_shift_Neff']) / float(R['kd_shift_YHe'])))
    #: THE GATE FIGURE THE INDEX ROW PRINTS
    arm('THE GATE ON THIS ITEM PASSES: the reconstruction`s ratio to the code`s wavenumber is the '
        'SAME across all four configurations to `4.108e-08`, far inside the `0.05` per cent asked '
        'for -- and it is that constancy, not the ratio`s closeness to one, that licenses handing '
        'the logarithmic derivative to another seat, because a constant prefactor cancels there',
        float(R['reconstruction_ratio_spread']) < 5.0e-4
        and abs(float(R['reconstruction_ratio_spread']) - 4.108e-08) < 5e-11
        and len(C) == 4,
        'spread %.3e relative across %d configurations' % (float(R['reconstruction_ratio_spread']),
                                                           len(C)))
    #: THE DERIVATIVE THE INDEX ROW PRINTS, AND THE DEFECT IT CARRIED
    arm('the logarithmic derivative at the epoch is POSITIVE, as registered: `+4.1876612e-03` per '
        'unit redshift, that is `+5.860720e-04` per Mpc per unit redshift -- an earlier epoch means '
        'less accumulated diffusion and so a LARGER wavenumber',
        float(R['d_ln_kD_dz_at_z_star']) > 0.0
        and abs(float(R['d_ln_kD_dz_at_z_star']) - 0.0041876612) < 5e-10
        and abs(float(R['dkD_dz_at_z_star']) - 5.860720e-04) < 5e-11,
        '%+.7e per unit z' % float(R['d_ln_kD_dz_at_z_star']))
    arm('AND THAT SIGN WAS A DEFECT OF THIS SEAT`S BEFORE IT WAS A READ, recorded rather than '
        'quietly fixed: the cumulative runs from the epoch UPWARD, so the derivative of the '
        'inverse square is MINUS the integrand, and the module first carried the opposite sign '
        'with the magnitude right to one part in ten thousand -- so the guard is a CENTRAL '
        'DIFFERENCE of the wavenumber itself, `+5.861421e-04` against the analytic '
        '`+5.860373e-04`, agreeing to `1.788e-04` relative',
        float(R['central_difference_check']['central']) > 0.0
        and float(R['central_difference_check']['analytic']) > 0.0
        and abs(float(R['central_difference_check']['central']) - 5.861421e-04) < 5e-11
        and float(R['central_difference_check']['relative']) < 1.0e-3
        and abs(float(R['central_difference_check']['relative']) - 1.788e-04) < 5e-8,
        'analytic against difference, %.3e relative'
        % float(R['central_difference_check']['relative']))

    # ---- item 50(2): the two epochs ------------------------------------------------------------
    #: THE TWO EPOCHS THE INDEX ROW PRINTS
    arm('the two candidate epochs are close, as registered: the epoch the code returns is '
        '`1089.923737` and the peak of its own visibility function is `1088.823737`, `1.100000` '
        'apart in redshift',
        abs(float(E['z_star']) - 1089.923737) < 5e-7
        and abs(float(E['visibility_peak']) - 1088.823737) < 5e-7
        and abs(float(E['separation']) - 1.1) < 5e-7
        and float(E['separation']) < 2.0,
        '%.6f apart' % float(E['separation']))
    #: THE REFUTATION THE INDEX ROW PRINTS
    arm('THE FIRST REFUTATION, AND IT IS THE POINT OF THE ITEM: reading the damping length at the '
        'peak instead of at the returned epoch moves the wavenumber by `-0.460825` per cent, where '
        'better than `0.1` per cent was registered -- `0.13929892` against `0.13994381` per Mpc',
        abs(float(E['k_D_percent']) + 0.460825) < 5e-7
        and abs(float(E['k_D_percent'])) > 0.1
        and abs(float(E['k_D_at_peak']) - 0.13929892) < 5e-9
        and abs(float(E['k_D_at_z_star']) - 0.13994381) < 5e-9,
        '%+.6f per cent' % float(E['k_D_percent']))
    arm('and the move costs MORE in the damping wavenumber than in the sound horizon, in relative '
        'terms, as registered: `0.460825` per cent against `0.066481`, a factor of `6.9` -- the '
        'sound horizon is an integral over the whole history and the damping scale is not',
        abs(float(E['k_D_percent'])) > abs(float(E['r_s_percent']))
        and abs(float(E['r_s_percent']) - 0.066481) < 5e-7
        and abs(float(E['r_s_at_peak']) - 145.21660052) < 5e-9,
        'k_D %.6f against r_s %.6f per cent' % (abs(float(E['k_D_percent'])),
                                                abs(float(E['r_s_percent']))))
    arm('THE SECOND REFUTATION, WHICH IS A WARNING AND NOT A CURIOSITY: both moves were registered '
        'as smaller than the `0.042` per cent remainder node 60 is chasing, so that neither epoch '
        'choice could account for it -- and the larger is `0.460825` per cent, ELEVEN TIMES that '
        'remainder, so the epoch convention has to be fixed before the remainder means anything',
        abs(float(E['k_D_percent'])) > 0.042
        and abs(float(E['k_D_percent'])) > 10.0 * 0.042,
        '%.6f per cent against a remainder of 0.042' % abs(float(E['k_D_percent'])))

    # ---- the correction this seat owes to item 49 ---------------------------------------------
    arm('THE CORRECTION THIS SEAT OWES, ASSERTED SO IT CANNOT READ AS A PASS: item 49 measured '
        'this same reconstruction `0.4592` per cent below the code`s wavenumber and reported that '
        'as an order of magnitude COARSER than the `0.042` per cent remainder -- but it took that '
        'figure at a ceiling of `1e7`, and at `1e9` the gap is `0.0059` per cent, INSIDE the '
        'remainder.  Both ceilings are read from the two records here, not argued',
        abs(100.0 * float(I49['k_D_relative_gap']) - 0.4592) < 5e-5
        and float(I49['grid']['z_top']) == 1.0e7
        and abs(float(R['reconstruction_gap_percent']) - 0.005930) < 5e-7
        and float(R['reconstruction_gap_percent']) < 0.042,
        '%.4f per cent at a 1e7 ceiling against %.4f per cent at 1e9'
        % (100.0 * float(I49['k_D_relative_gap']), float(R['reconstruction_gap_percent'])))
    arm('and the cause is the TRUNCATION item 49 itself diagnosed on that grid for the sound '
        'horizon, which is why this is a correction and not a new measurement: the gap falls by a '
        'factor of `77` on raising the ceiling alone, and item 49`s own record names the converged '
        'ceiling as `1e9`',
        float(I49['converged_grid']['z_top']) == 1.0e9
        and (100.0 * float(I49['k_D_relative_gap'])
             / float(R['reconstruction_gap_percent'])) > 50.0,
        'a factor of %.0f on the ceiling alone'
        % (100.0 * float(I49['k_D_relative_gap']) / float(R['reconstruction_gap_percent'])))
    arm('the whole of both items cost `5` CAMB solves, and the third item of the order is STANDING '
        'BY with nothing read for it, which the record says in its own field rather than leaving '
        'the silence to be read as a result',
        int(R['camb_solves']) == 5
        and 'STANDING BY' in R['item_3'],
        '%d solves' % int(R['camb_solves']))

    print('\n  %d arm-check(s), %d failed' % (len(_ran), len(_bad)))
    if _bad:
        print('  FAILED: ' + '; '.join(_bad))
    #: an EXPLICIT assert, not a `return 1` over a list: corpus/acting_check.py's collection
    #: clause reads `fail\w*\.append`.
    assert len(_bad) == 0, 'arms failed: %s' % _bad
    print('  VERDICT: the damping wavenumber rises with the species number, the epoch choice costs '
          'eleven times the remainder, and item 49`s reconstruction gap was truncation')
    return 0


if __name__ == '__main__':
    sys.exit(main())
