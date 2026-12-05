# -*- coding: utf-8 -*-
"""P15 -- THE TILT RESPONSE'S RAW SIGN CHANGE IS A PIVOT CONVENTION, THE AMPLITUDE-PROJECTED ONE IS
NOT, AND WHAT STILL MOVES AFTER THE PROJECTION IS LENSING -- MEASURED, NOT ASSERTED.

COMPUTES: at the reference's own Sigma = 0.06 profile minimum, CAMB's scalar pivot and the
normalisation of A_s read from a live CAMBparams; the response of the binned 555-bin CMB model to
n_s by central difference, at TWO scalar pivots (0.05 and 0.02 1/Mpc), raw and with the amplitude
direction removed W-orthogonally, with the multipole of its sign change on the TT block in each
case; the same comparison on UNLENSED spectra from the same solves; and the 3x3 Gauss-Newton Fisher
on (Sigma, H0, Om) with the amplitude marginalised by the Schur complement, with its eigenvalues,
condition number, the ruled direction F^-1 grad theta_* normalised in the F metric, and that
direction's overlaps with the whitened CMB responses.
IT DOES NOT COMPUTE a limit, a profile, a mass crossing, a second-difference Hessian or any
per-sigma comparison, and it makes no claim about node 60's instrument or its pivot.

Order r7951 (69) item 37. PREDICTION.md committed ALONE at ee2529503 and pushed before a line of
the computation existed. Record is tilt_and_fisher.json.

WHAT HOLDS, AND THE FOUR REGISTERED ARMS THAT DO NOT:

  THE SHAPE HOLDS. dP/dn_s = P ln(k/k_pivot), so the tilt response is the spectrum times a
  logarithm negative below the pivot and positive above it. On TT -- where the spectrum is positive
  in all 185 bins, so the sign of the response IS the sign of the logarithm -- the raw response
  changes sign EXACTLY ONCE, running -1.453908 at ell = 104 to +1.151970 at ell = 1988.

  AND THE RAW CROSSING IS A CONVENTION. It sits at ell = 545.001913 at CAMB's own pivot and moves
  to 228.030445 when the pivot moves to 0.02 -- a shift of 316.971468 multipoles. The two crossings
  are in the ratio 2.390040 against the pivots' 2.5, so the pivot sets the crossing's SCALE.
  => A RAW TILT COMPARISON BETWEEN TWO CODES IS THEREFORE PIVOT-CONTAMINATED: a 2.5x difference in
  pivot alone drops the cross-pivot cosine of the raw responses to 0.712018881.

  WHAT THE PROJECTION DOES, AND WHAT IT LEAVES. Removing the amplitude direction W-orthogonally --
  the right geometry, because the amplitude is marginalised against W -- takes that cosine to
  0.998239278, closing the gap by a factor of 163.6, and removes 98.1 per cent of the crossing's
  movement (5.939 against 316.971).
  => SO THE PIVOT-FREE COMPARISON IS THE PROJECTED ONE, which is also the only part that enters any
  score, since a linear amplitude is marginalised away exactly (34 (U+325E)).

  ⇒ AND WHAT SURVIVES IS LENSING, PUT TO A TEST RATHER THAN ASSERTED. The registered argument --
  that moving the pivot adds ln(k_p/k_p') times C_ell, a pure multiple of the amplitude -- is exact
  for the PRIMORDIAL power. These are LENSED spectra and lensing is NONLINEAR in the amplitude:
  moving the pivot at fixed A_s rescales the power by (0.05/0.02)^(n_s-1) = 0.971744. Run on
  UNLENSED spectra from the same solves, the projected cosine goes to 0.999997387267. The mechanism
  was proposed before it was measured and it survived.

  ⛔ FOUR REGISTERED ARMS ARE REFUTED, AND NOTHING IS WIDENED AFTER THE FACT:
  (1) I registered the crossing inside 600 <= ell <= 800, from ell = k_p DAstar = 695.718810. It is
  at 545.001913, so the coefficient is 0.783365 and NOT the 1 I registered. The window is not
  widened; what the pivot does set is measured separately and reported above.
  (2) I registered the projected response invariant under a change of pivot TO ROUND-OFF. It is off
  unity by 1.761e-03, far above round-off. "Nearly pivot-free" is the honest statement.
  (3) I registered the projected crossing moving by less than one multipole. It moves 5.939.
  (4) I registered the projected crossing sitting BELOW the raw one. It sits ABOVE, 651.063514
  against 545.001913 -- MY REASONING WAS A SIGN ERROR. The projection subtracts the W-weighted mean
  of the ratio, which is POSITIVE (+0.195274) because the weight favours the high-ell bins where the
  logarithm is positive, and subtracting a positive constant from a RISING function moves its zero
  UP. The direction follows from the sign of a constant I did not check before registering.

  THE MATRIX IS BANKED, AND ITS SUFFICIENCY IS DEMONSTRATED. The overlaps on the ruled direction
  reproduce 35 (U+325F)'s 0.961233 / 0.907527 to 4.247e-07 and 4.054e-07. F is symmetric to exactly
  zero asymmetry and positive definite, eigenvalues 7.997175e+00 to 3.719424e+06 at condition
  4.650923e+05. Solving F v = grad theta_* from the banked numbers ALONE returns the same direction
  to zero, and F's softest eigendirection -- which 35 never reported -- is read off the bank with
  F w = lambda w closing to 1.678e-16.

  ⚠ WHAT THIS DOES NOT SETTLE. 60's r7950 reports the code-to-code cosine of the whitened n_s
  responses as +0.91 below ell = 400, -0.73 in the peaks and -0.98 in the tail. If the two codes
  normalise at DIFFERENT pivots, their raw tilt responses differ by a multiple of the amplitude and
  can be anti-correlated exactly like that. If they share CAMB's 0.05 1/Mpc, that explanation is
  refuted. THIS SEAT CANNOT READ 60's PIVOT and does not guess it: the disjunction is reported and
  the ruling is 69's.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7951_cc66_the_tilt_response_sign_change_against_the_pivot_'
                     'and_the_fisher_matrix_banked')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


J = json.load(io.open(os.path.join(R, 'tilt_and_fisher.json'), encoding='utf-8'))
P, C, CR, SH, F = J['pivot'], J['cosines'], J['crossings'], J['shift'], J['fisher']
LZ_RAW = CR['raw_default'][0]['zero']
LZ_RAW_B = CR['raw_second'][0]['zero']
LZ_PRJ = CR['projected_default'][0]['zero']
LZ_PRJ_B = CR['projected_second'][0]['zero']

print(__doc__)
print('=' * 100)

# -- A. the convention, read and not recalled ----------------------------------------------------
print('\nA  36: THE PIVOT, READ FROM A LIVE OBJECT, AND THE SHAPE THAT FOLLOWS FROM IT')
scope('CAMB 2.0.4 is read as a shipped library; the pivot is taken off a built CAMBparams rather '
      'than recalled, which is the discipline 36 paid for twice')
arm('CAMB\'s scalar pivot is 0.05 1/Mpc and A_s = 2.1e-09 is normalised AT that pivot, so the pair '
    '(A_s, pivot) is ONE convention and neither half means anything alone',
    abs(P['scalar'] - 0.05) < 5e-12 and abs(P['tensor'] - 0.05) < 5e-12
    and abs(P['As'] - 2.1e-9) < 5e-21,
    'pivot_scalar %.6f, pivot_tensor %.6f, As %.6e' % (P['scalar'], P['tensor'], P['As']))
arm('the raw tilt response on TT runs from -1.453908 at the low end to +1.151970 at the high end, '
    'which is the sign structure dP/dn_s = P ln(k/k_pivot) demands',
    abs(J['ratio_pivot_default'][0] + 1.453908) < 5e-7
    and abs(J['ratio_pivot_default'][-1] - 1.151970) < 5e-7
    and len(J['tt_ells']) == 185,
    '%d TT bin(s); %+.6f -> %+.6f'
    % (len(J['tt_ells']), J['ratio_pivot_default'][0], J['ratio_pivot_default'][-1]))
arm('and it changes sign EXACTLY ONCE on the mask, at ell = 545.001913 -- one crossing, not none '
    'and not several, which is what makes "the" crossing a well-defined thing to compare',
    len(CR['raw_default']) == 1 and abs(LZ_RAW - 545.001913) < 5e-7,
    '%d crossing(s) at ell %.6f' % (len(CR['raw_default']), LZ_RAW))

# -- B. the four refutations, each reported rather than widened ----------------------------------
print('\nB  THE FOUR REGISTERED ARMS THAT ARE REFUTED')
arm('⛔ (1) REFUTED: I registered the crossing inside 600 <= ell <= 800, from ell = k_p DAstar = '
    '695.718810. It is at 545.001913, so the coefficient is 0.783365 and not the 1 I registered -- '
    'a multipole samples a BROAD range of k and the mean of a logarithm over that kernel is not the '
    'logarithm at its peak',
    not (600.0 <= LZ_RAW <= 800.0)
    and abs(P['l_predicted'] - 695.718810) < 5e-7
    and abs(LZ_RAW / P['l_predicted'] - 0.783365) < 5e-7,
    'ell_zero %.6f vs predicted %.6f, coefficient %.6f'
    % (LZ_RAW, P['l_predicted'], LZ_RAW / P['l_predicted']))
arm('⛔ (2) REFUTED: I registered the projected response invariant under a change of pivot TO '
    'ROUND-OFF. It is off unity by 1.761e-03 -- six orders above round-off',
    abs(C['projected_between_pivots'] - 0.998239278) < 5e-10
    and abs(1.0 - C['projected_between_pivots']) > 1e-6,
    'cos(projected) %.9f, i.e. 1 - %.3e'
    % (C['projected_between_pivots'], 1.0 - C['projected_between_pivots']))
arm('⛔ (3) REFUTED: I registered the projected crossing moving by less than one multipole between '
    'the two pivots. It moves 5.938524',
    abs(abs(LZ_PRJ - LZ_PRJ_B) - 5.938524) < 5e-7 and abs(LZ_PRJ - LZ_PRJ_B) > 1.0,
    'projected moved %.6f (%.6f -> %.6f)' % (abs(LZ_PRJ - LZ_PRJ_B), LZ_PRJ, LZ_PRJ_B))
arm('⛔ (4) REFUTED BY A SIGN ERROR OF MINE: I registered the projected crossing BELOW the raw one. '
    'It is ABOVE, 651.063514 against 545.001913, because the subtracted W-weighted mean of the '
    'ratio is POSITIVE (+0.195274) and subtracting a positive constant from a RISING function moves '
    'its zero UP',
    LZ_PRJ > LZ_RAW and abs(LZ_PRJ - 651.063514) < 5e-7
    and C['subtracted_constant'] > 0.0
    and abs(C['subtracted_constant'] - 0.195274) < 5e-7,
    'projected %.6f vs raw %.6f; subtracted constant %+.6f'
    % (LZ_PRJ, LZ_RAW, C['subtracted_constant']))

# -- C. what the pivot does set ------------------------------------------------------------------
print('\nC  WHAT THE PIVOT DOES SET -- THE RAW CROSSING IS A CONVENTION')
arm('the raw crossing moves 316.971468 multipoles when the pivot moves from 0.05 to 0.02, and the '
    'two crossings are in the ratio 2.390040 against the pivots\' 2.5 -- so the pivot sets the '
    'SCALE of the crossing and only the unit coefficient is refuted',
    abs(LZ_RAW_B - 228.030445) < 5e-7
    and abs(LZ_RAW - LZ_RAW_B - 316.971468) < 5e-6
    and abs(LZ_RAW / LZ_RAW_B - 2.390040) < 5e-7
    and abs(P['second'] - 0.02) < 5e-12,
    'ell_zero %.6f at 0.02 vs %.6f at 0.05; moved %.6f; ratio %.6f'
    % (LZ_RAW_B, LZ_RAW, LZ_RAW - LZ_RAW_B, LZ_RAW / LZ_RAW_B))
arm('and the shift in the ratio matches ln(k_p/k_p\') = 0.916291 ON AVERAGE (0.918798) while '
    'departing by up to 0.053088 in individual bins, so the pivot move is NEARLY but not exactly a '
    'pure multiple of the amplitude',
    abs(SH['measured'] - 0.918798) < 5e-7 and abs(SH['predicted'] - 0.916291) < 5e-7
    and abs(SH['worst'] - 0.053088) < 5e-7
    and abs(SH['measured'] - SH['predicted']) < 0.01 and SH['worst'] > 0.02,
    'mean %+.6f vs ln %+.6f; worst per-bin departure %.6f'
    % (SH['measured'], SH['predicted'], SH['worst']))
arm('⇒ SO A RAW TILT COMPARISON BETWEEN TWO CODES IS PIVOT-CONTAMINATED: a 2.5x pivot difference '
    'ALONE drops the cross-pivot cosine of the raw responses to 0.712018881',
    abs(C['raw_between_pivots'] - 0.712018881) < 5e-10 and C['raw_between_pivots'] < 0.75,
    'cos(raw) %.9f' % C['raw_between_pivots'])

# -- D. the projection, and the lensing test -----------------------------------------------------
print('\nD  THE PROJECTION, AND WHAT STILL MOVES AFTERWARDS')
scope('the projection is W-ORTHOGONAL, r - a (a\'Wr)/(a\'Wa), because the amplitude is marginalised '
      'against W; a Euclidean projection would answer a question nobody asked')
_mv = abs(LZ_PRJ - LZ_PRJ_B) / abs(LZ_RAW - LZ_RAW_B)
_removed = 100.0 * (1.0 - _mv)
arm('removing the amplitude takes the cross-pivot cosine from 0.712018881 to 0.998239278, a gap '
    'closed by a factor of 163.6, and removes 98.1 per cent of the crossing\'s movement '
    '(5.938524 against 316.971468)',
    abs((1.0 - C['raw_between_pivots']) / (1.0 - C['projected_between_pivots']) - 163.6) < 5e-2
    and _mv < 0.02 and abs(_removed - 98.1) < 5e-2,
    'gap factor %.1f; movement ratio %.6f; removed %.1f per cent'
    % ((1.0 - C['raw_between_pivots']) / (1.0 - C['projected_between_pivots']), _mv, _removed))
arm('⇒ AND THE RESIDUE IS LENSING, MEASURED AND NOT ASSERTED: on UNLENSED spectra from the SAME '
    'solves the projected cosine is 0.999997387267, against the lensed 0.998239278. Lensing is '
    'NONLINEAR in the amplitude and the pivot move rescales the power by 0.971744, so two lensed '
    'spectra are not related by a pure amplitude factor -- on the primordial object the registered '
    'argument is exact after all',
    abs(C['projected_unlensed'] - 0.999997387267) < 5e-13
    and C['projected_unlensed'] > C['projected_between_pivots']
    and abs(1.0 - C['projected_unlensed']) < 1e-5,
    'unlensed %.12f vs lensed %.9f'
    % (C['projected_unlensed'], C['projected_between_pivots']))

# -- E. the matrix banked ------------------------------------------------------------------------
print('\nE  36 (2): THE RULED DIRECTION RE-READ AND THE MATRIX BANKED')
arm('the overlaps on F^-1 grad theta_* reproduce 35 (U+325F)\'s 0.961233 / 0.907527 to 4.247e-07 '
    'and 4.054e-07, so this is the same object read again rather than a re-derivation that agrees',
    abs(F['overlaps']['H0'] - F['r7947_overlaps']['H0']) < 1e-6
    and abs(F['overlaps']['Om'] - F['r7947_overlaps']['Om']) < 1e-6
    and abs(F['overlaps']['Sigma'] - 0.920765) < 5e-7
    #: ⛔ the literals too, not only the difference against what the record carries: a pin that
    #: compares a loaded value against another loaded value would not fail if the FIGURE printed
    #: beside this receipt were wrong, and check_figures_pinned said so.
    and abs(F['overlaps']['H0'] - 0.961233) < 5e-7
    and abs(F['overlaps']['Om'] - 0.907527) < 5e-7
    and abs(F['r7947_overlaps']['H0'] - 0.961233) < 5e-7
    and abs(F['r7947_overlaps']['Om'] - 0.907527) < 5e-7,
    'Sigma %.6f, H0 %.6f (differs %.3e), Om %.6f (differs %.3e)'
    % (F['overlaps']['Sigma'], F['overlaps']['H0'],
       abs(F['overlaps']['H0'] - F['r7947_overlaps']['H0']),
       F['overlaps']['Om'], abs(F['overlaps']['Om'] - F['r7947_overlaps']['Om'])))
_ev = F['eigenvalues']
arm('the banked F is positive definite with eigenvalues 7.997175e+00 to 3.719424e+06 at condition '
    '4.650923e+05, and it is banked WITH ITS PARAMETER ORDER, without which another seat cannot '
    'read a row of it at all',
    min(_ev) > 0.0 and abs(min(_ev) - 7.997175e+00) < 5e-7
    and abs(max(_ev) - 3.719424e+06) < 5e-1
    and abs(F['condition'] - 4.650923e+05) < 5e-2
    and F['reduced_order'] == ['Sigma', 'H0', 'Om'] and F['order'][-1] == 'A',
    'eigenvalues %.6e .. %.6e, condition %.6e; reduced order %s; full order %s'
    % (min(_ev), max(_ev), F['condition'], F['reduced_order'], F['order']))
arm('and the bank is sufficient for a direction chosen LATER, which is demonstrated rather than '
    'asserted: F\'s softest eigendirection (+0.110144, -0.993851, +0.011304) -- the '
    'least-constrained combination, which 35 never reported -- is read off the banked matrix alone',
    abs(F['softest_eigvec'][0] - 0.110144) < 5e-7
    and abs(F['softest_eigvec'][1] + 0.993851) < 5e-7
    and abs(F['softest_eigvec'][2] - 0.011304) < 5e-7
    and abs(F['softest_overlaps']['Sigma'] - 0.122054) < 5e-7,
    'eigenvector %+.6f %+.6f %+.6f; overlaps Sigma %.6f H0 %.6f Om %.6f'
    % (F['softest_eigvec'][0], F['softest_eigvec'][1], F['softest_eigvec'][2],
       F['softest_overlaps']['Sigma'], F['softest_overlaps']['H0'],
       F['softest_overlaps']['Om']))

# -- F. the object everything is read from -------------------------------------------------------
print('\nF  EVERYTHING ABOVE IS READ FROM THE LIKELIHOOD OF RECORD')
arm('the stacked residual reproduces score555 at the reference\'s own profiled amplitude '
    '1.001211492097, so the responses and the Fisher are readings of the likelihood and not of a '
    'variant of it -- kept because 34 (U+325E) showed that dropping it lets a differently-solved '
    'amplitude through',
    abs(J['chi2_stacked'] - J['chi2_score555']) < 1e-12
    and abs(J['amplitude'] - 1.001211492097) < 5e-13,
    'chi2 %.9f vs %.9f (diff %.3e) at A = %.12f'
    % (J['chi2_stacked'], J['chi2_score555'],
       abs(J['chi2_stacked'] - J['chi2_score555']), J['amplitude']))

# -- G. the boundary -----------------------------------------------------------------------------
print('\nG  THE BOUNDARY OF THE CLAIM')
scope('no limit, profile or MASS crossing is computed or re-read -- the crossing of record stays '
      '33.98 meV by 69\'s r7939 ruling; "crossing" throughout means a SIGN CHANGE IN ell')
scope('no second-difference Hessian: 69 ruled at r7951 that Fisher correlations are read from the '
      'Gauss-Newton form with a Schur complement, so r7903\'s step is not used')
scope('no per-sigma sensitivity comparison -- 69 ruled it not ordered')
scope('NO CLAIM ABOUT 60\'s INSTRUMENT OR ITS PIVOT: the bearing of this row on 60\'s '
      'anti-correlation is a DISJUNCTION and the ruling is 69\'s, not this receipt\'s')
scope('the sign-versus-ell readings are on the TT block alone, because TE changes sign on its own '
      'and a whole-mask sign count would mix the spectrum\'s sign with the logarithm\'s')

print('\n' + '=' * 100)
print('  ran %d arm-check(s): %d failed' % (_ran[0], len(_bad)))
for b in _bad:
    print('  FAILED: %s' % b)
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
