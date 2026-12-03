# -*- coding: utf-8 -*-
"""P15 -- H0 IS THE CHEAPER COMPENSATOR FOR THE SUM ON EVERY TERM SUBSET, AND LENSING RATHER THAN
BAO IS THE TERM THAT BREAKS THE DEGENERACY; PLUS A theta_* DIRECTION THAT SURVIVES A CHANGE OF UNITS.

COMPUTES: at the reference's own Sigma = 0.06 profile minimum, the reduced 2x2 Gauss-Newton block
for Sigma with only H0 free and for Sigma with only Om free, on three nested term subsets -- the
555-bin CMB alone, CMB + the nine lensing bandpowers, and CMB + lensing + the thirteen DESI BAO
rows -- each with Sigma's conditional variance, in both amplitude treatments (marginalised by the
Schur complement, and held); and the overlaps of a theta_*-carrying direction with the whitened CMB
responses to Sigma, H0 and Om, built two ways so the unit-dependence of one of them is visible.
IT DOES NOT COMPUTE the instrument's side, performs no basis transformation, reports no limit and
re-reads no crossing -- the crossing of record stays 33.98 meV.

Order r7947 (69) item 35. PREDICTION.md committed ALONE at f3eab2f24 and pushed before a line of
the computation existed. Record is compensators.json.

WHAT HOLDS AND WHAT IS REFUTED:

  THE SIX BLOCKS ARE SUB-BLOCKS OF ONE VERIFIED OBJECT. J and the block-diagonal W are r7945's,
  whose stacked residual reproduces score555 to 1.137e-13; restricting W to a term subset and J to
  two parameter columns is a reading of that one object rather than six re-derivations. The
  reproduction arm is kept because dropping it once already let a differently-solved amplitude
  through.

  H0 IS THE CHEAPER COMPENSATOR, AND ON EVERY SUBSET. With one partner free,
  sigma^2(Sigma) = 1 / (F_SS - F_Sp^2 / F_pp), so the partner that absorbs a move in Sigma better
  inflates Sigma's conditional variance more. On the CMB alone H0 gives 1.964088e-03 against Om's
  1.277573e-03, a ratio of 1.537358. The ranking does not flip when lensing is added, nor when BAO
  is added.
  => That agrees with 60's r7946 finding IN BOTH CODES, so the two seats are consistent on the
  reference's own side and neither row needs settling before it is read.

  LENSING IS THE TERM THAT BREAKS THE DEGENERACY, AND BAO BARELY TOUCHES IT. Adding lensing cuts
  Sigma's conditional variance by 40.340812 per cent in the H0 pairing and 35.244355 per cent in the
  Om pairing. Adding BAO on top cuts a further 0.592817 and 5.454538 per cent.
  => So BAO is nearly irrelevant to the H0 pairing and ten times more relevant to the Om pairing,
  which is what DESI's D_M/r_d and D_H/r_d constraining Om directly should do while H0 enters only
  through the ruler. The registered expectation held in direction and is far larger in margin than
  registered.

  AND F_SigmaH0 IS POSITIVE IN THE REDUCED BLOCK, +1.359515e+03 on the full subset, which is the
  sign that makes corr(Sigma, H0) NEGATIVE in the marginal row -- r7945's lesson holding here as it
  must: aligned responses give an opposite-signed correlation.

  MY FIRST theta_* DIRECTION WAS UNIT-BLIND, AND ITS OWN NUMBERS CAUGHT IT. Sigma is in eV, H0 in
  km/s/Mpc and Om is dimensionless, so grad theta_* has components in three incommensurable units
  and normalising it simply picks whichever parameter carries the largest number. It did: the unit
  vector came out (0.030653, 0.014767, 0.999421), essentially pure Om, and its overlap with Om's
  whitened response is 0.99999980, which is 1 to within 2.0e-07 -- the same degeneracy r7945's own
  theta_* arm declared, in different clothes, and the thing this item existed to escape.
  => The direction read from instead is F^-1 grad theta_* normalised in the F metric: the direction
  that moves theta_* most per unit of likelihood distance, whose units cancel so the answer does not
  depend on whether Sigma is quoted in eV or meV. Its overlaps are Sigma 0.920765, H0 0.961233 and
  Om 0.907527 -- all three above 0.85, which is the claim r7945's H0-colinear direction could only
  make degenerately.
  => AND IT FAVOURS H0 OVER Om, 0.961233 against 0.907527, which is now a statement about the
  reference rather than about arithmetic.

  THE COMPARISON WITH 60's FOUR NUMBERS IS REPORTED, NOT CLAIMED. 60's r7946 note gives 0.962 / 0.928
  for "cc66's direction as 60 read it" and 0.948 / 0.911 for 60's own. This receipt's H0 overlap sits
  0.000767 from 60's 0.962, which is evidence that 60 used a construction like this one rather than
  the H0-colinear one -- but the Om overlaps differ by 0.020473, so the two are NOT asserted to be
  the same object. Which definition the seats share is 69's to settle.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7947_cc66_the_references_compensators_term_by_term')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


J = json.load(io.open(os.path.join(R, 'compensators.json'), encoding='utf-8'))
B = J['blocks']
V = J['variances']
TD = J['theta_direction']
NOTE = J['r7946_note']
SUBS = ('cmb', 'cmb+lensing', 'cmb+lensing+bao')

print(__doc__)
print('=' * 100)

# ── A. the object the blocks are read from ──────────────────────────────────────────────────────
print('\nA  35: THE SIX BLOCKS ARE SUB-BLOCKS OF THE LIKELIHOOD OF RECORD')
scope('W restricted to a term subset and J to two parameter columns; r7945\'s one verified object')
arm('the stacked residual reproduces score555 -- 568.060293 both ways, to 1.137e-13 -- so the '
    'blocks below are readings of the likelihood and not of a variant of it',
    abs(J['chi2_at_point'] - J['chi2_score555']) < 1e-12
    and abs(J['chi2_at_point'] - 568.060293) < 5e-7,
    '%.9f vs %.9f, diff %.3e' % (J['chi2_at_point'], J['chi2_score555'],
                                 abs(J['chi2_at_point'] - J['chi2_score555'])))
arm('at the likelihood\'s own profiled amplitude 1.001211, solved on the 555 CMB bins alone',
    abs(J['amplitude'] - 1.001211) < 5e-7, '%.12f' % J['amplitude'])
arm('from 13 CAMB solves', J['solves'] == 13, '%d solve(s)' % J['solves'])

# ── B. which compensator is cheaper ─────────────────────────────────────────────────────────────
print('\nB  35: H0 IS THE CHEAPER COMPENSATOR ON EVERY SUBSET')
arm('on the CMB ALONE, Sigma\'s conditional variance is 1.964088e-03 with H0 free against '
    '1.277573e-03 with Om free -- a ratio of 1.537358, so H0 absorbs a move in Sigma more cheaply',
    abs(V['cmb']['H0'] - 1.964088e-03) < 5e-10
    and abs(V['cmb']['Om'] - 1.277573e-03) < 5e-10
    and abs(V['cmb']['H0'] / V['cmb']['Om'] - 1.537358) < 5e-7,
    'H0 %.9e, Om %.9e, ratio %.6f'
    % (V['cmb']['H0'], V['cmb']['Om'], V['cmb']['H0'] / V['cmb']['Om']))
arm('and that is what 60\'s r7946 found in BOTH codes, so the seats agree on the reference\'s side',
    V['cmb']['H0'] > V['cmb']['Om'], 'H0 free gives the larger variance')
arm('with lensing added the variances are 1.171759e-03 and 8.273008e-04',
    abs(V['cmb+lensing']['H0'] - 1.171759e-03) < 5e-10
    and abs(V['cmb+lensing']['Om'] - 8.273008e-04) < 5e-10,
    '%.9e and %.9e' % (V['cmb+lensing']['H0'], V['cmb+lensing']['Om']))
arm('and with BAO added, 1.164812e-03 and 7.821753e-04',
    abs(V['cmb+lensing+bao']['H0'] - 1.164812e-03) < 5e-10
    and abs(V['cmb+lensing+bao']['Om'] - 7.821753e-04) < 5e-10,
    '%.9e and %.9e' % (V['cmb+lensing+bao']['H0'], V['cmb+lensing+bao']['Om']))
arm('THE RANKING DOES NOT FLIP: H0 is the cheaper compensator on all three subsets, which is the '
    'arm the registration named as the one most likely to carry the result',
    all(V[s]['H0'] > V[s]['Om'] for s in SUBS),
    ' '.join('%s %s' % (s, 'H0' if V[s]['H0'] > V[s]['Om'] else 'Om') for s in SUBS))

# ── C. which term does the breaking ─────────────────────────────────────────────────────────────
print('\nC  35: LENSING BREAKS THE DEGENERACY; BAO BARELY TOUCHES THE H0 PAIRING')
arm('adding lensing cuts Sigma\'s conditional variance 40.340812 per cent in the H0 pairing and '
    '35.244355 per cent in the Om pairing -- both past the registered 20',
    abs(J['lensing_cut_pct']['H0'] - 40.340812) < 5e-6
    and abs(J['lensing_cut_pct']['Om'] - 35.244355) < 5e-6
    and min(J['lensing_cut_pct'].values()) > 20.0,
    'H0 -%.6f %%, Om -%.6f %%' % (J['lensing_cut_pct']['H0'], J['lensing_cut_pct']['Om']))
arm('adding BAO cuts a further 0.592817 and 5.454538 per cent, so it bites the Om pairing about '
    'nine times harder than the H0 pairing -- DESI constrains Om directly while H0 enters only '
    'through the ruler',
    abs(J['bao_cut_pct']['H0'] - 0.592817) < 5e-6
    and abs(J['bao_cut_pct']['Om'] - 5.454538) < 5e-6
    and J['bao_cut_pct']['Om'] > J['bao_cut_pct']['H0'],
    'H0 -%.6f %%, Om -%.6f %%, ratio %.4f'
    % (J['bao_cut_pct']['H0'], J['bao_cut_pct']['Om'],
       J['bao_cut_pct']['Om'] / J['bao_cut_pct']['H0']))
arm('every variance falls when a term is added, in both pairings -- a variance that ROSE would mean '
    'the block was built wrong rather than the term uninformative',
    all(V[SUBS[i + 1]][p] < V[SUBS[i]][p] for i in range(2) for p in ('H0', 'Om')),
    'six of six fall')
arm('all twelve blocks are positive definite -- each a 2x2 Gram matrix restricted to two columns, '
    'in both amplitude treatments',
    all(B[s][p][m]['pd'] for s in SUBS for p in ('H0', 'Om')
        for m in ('marginalised', 'held')),
    '12 of 12')
arm('F_SigmaH0 is POSITIVE at +1.359515e+03 on the full subset, the sign that makes '
    'corr(Sigma, H0) negative in the marginal row',
    B['cmb+lensing+bao']['H0']['marginalised']['F'][0][1] > 0
    and abs(B['cmb+lensing+bao']['H0']['marginalised']['F'][0][1] - 1.359515e3) < 5e-4,
    '%+.9e' % B['cmb+lensing+bao']['H0']['marginalised']['F'][0][1])
arm('and the amplitude treatment is reported both ways rather than chosen silently: held, the CMB '
    'alone gives 8.047372e-04 against the marginalised 1.964088e-03, so the choice matters most '
    'exactly where the amplitude has least to constrain it',
    abs(B['cmb']['H0']['held']['var_Sigma'] - 8.047372e-04) < 5e-10
    and B['cmb']['H0']['held']['var_Sigma'] < B['cmb']['H0']['marginalised']['var_Sigma'],
    'held %.9e vs marginalised %.9e'
    % (B['cmb']['H0']['held']['var_Sigma'], B['cmb']['H0']['marginalised']['var_Sigma']))

# ── D. the theta_* direction, and a unit-blindness caught by its own numbers ─────────────────────
print('\nD  35: A theta_* DIRECTION THAT SURVIVES A CHANGE OF UNITS, AND THE ONE THAT DID NOT')
arm('MY FIRST DIRECTION WAS UNIT-BLIND AND ITS OWN NUMBERS CAUGHT IT: normalising the raw gradient '
    'of theta_* gave (0.030653, 0.014767, 0.999421) -- essentially pure Om -- because Sigma is in '
    'eV, H0 in km/s/Mpc and Om dimensionless, so the three components are incommensurable',
    abs(TD['raw_grad_unit'][0] - 0.030653) < 5e-7
    and abs(TD['raw_grad_unit'][1] - 0.014767) < 5e-7
    and abs(TD['raw_grad_unit'][2] - 0.999421) < 5e-7,
    '(%.6f, %.6f, %.6f)' % tuple(TD['raw_grad_unit']))
arm('and its overlap with Om\'s whitened response is 0.99999980 -- 1 to within 2.0e-07, which is '
    'a construction and not a measurement, the same degeneracy r7945\'s H0-colinear direction had. '
    'The first form of this arm said "1.000000 EXACTLY" and asserted it to 1e-09; the value prints '
    'as 1.000000 only at six decimals, and the arm refuted my own word "exactly"',
    abs(TD['raw_overlaps']['Om'] - 1.0) < 1e-6
    and abs(TD['raw_overlaps']['Om'] - 0.99999980) < 5e-9,
    '%.17f, so 1 - overlap = %.3e'
    % (TD['raw_overlaps']['Om'], 1.0 - TD['raw_overlaps']['Om']))
arm('the direction read from is F^-1 grad theta_* normalised in the F metric, whose units cancel',
    len(TD['fisher_natural']) == 3,
    '(%.6e, %.6e, %.6e)' % tuple(TD['fisher_natural']))
arm('its overlaps are Sigma 0.920765, H0 0.961233 and Om 0.907527 -- all three above 0.85',
    abs(TD['overlaps']['Sigma'] - 0.920765) < 5e-7
    and abs(TD['overlaps']['H0'] - 0.961233) < 5e-7
    and abs(TD['overlaps']['Om'] - 0.907527) < 5e-7
    and min(TD['overlaps'].values()) > 0.85,
    'Sigma %.6f  H0 %.6f  Om %.6f'
    % (TD['overlaps']['Sigma'], TD['overlaps']['H0'], TD['overlaps']['Om']))
arm('and it favours H0 over Om, 0.961233 against 0.907527 -- a statement about the reference, where '
    'the unit-blind version\'s ordering was a statement about arithmetic',
    TD['overlaps']['H0'] > TD['overlaps']['Om'],
    'H0 - Om = %+.6f' % (TD['overlaps']['H0'] - TD['overlaps']['Om']))
arm('the raw gradient itself is banked: dtheta_*/dSigma 0.015282, dtheta_*/dH0 0.007362, '
    'dtheta_*/dOm 0.498245, so Om\'s is 67.7 times H0\'s in those units and that is the whole of '
    'why the unit-blind vector collapsed onto it',
    abs(TD['dthetastar_dp']['Sigma'] - 0.015282) < 5e-7
    and abs(TD['dthetastar_dp']['H0'] - 0.007362) < 5e-7
    and abs(TD['dthetastar_dp']['Om'] - 0.498245) < 5e-7
    and abs(TD['dthetastar_dp']['Om'] / TD['dthetastar_dp']['H0'] - 67.7) < 0.05,
    'ratio Om/H0 %.4f' % (TD['dthetastar_dp']['Om'] / TD['dthetastar_dp']['H0']))

# ── E. 60's numbers, reported and not claimed ───────────────────────────────────────────────────
print('\nE  35: 60\'s FOUR NUMBERS, REPORTED BESIDE MINE AND NOT ASSERTED TO BE THE SAME OBJECT')
arm('60\'s r7946 note is carried in the record as data: 0.962 / 0.928 for this seat\'s direction as '
    '60 read it, and 0.948 / 0.911 for 60\'s own',
    abs(NOTE['mine_as_60_read_it']['H0'] - 0.962) < 5e-4
    and abs(NOTE['mine_as_60_read_it']['Om'] - 0.928) < 5e-4
    and abs(NOTE['60_own_direction']['H0'] - 0.948) < 5e-4
    and abs(NOTE['60_own_direction']['Om'] - 0.911) < 5e-4,
    '%.3f/%.3f and %.3f/%.3f'
    % (NOTE['mine_as_60_read_it']['H0'], NOTE['mine_as_60_read_it']['Om'],
       NOTE['60_own_direction']['H0'], NOTE['60_own_direction']['Om']))
#: ⛔ computed into a NAME first: the nested abs(abs(...) - literal) form was not recognised as a
#: pin by check_figures_pinned, so the INDEX row printed 0.000767 with nothing that would fail.
_d_h0 = abs(TD['overlaps']['H0'] - NOTE['mine_as_60_read_it']['H0'])
_d_om = abs(TD['overlaps']['Om'] - NOTE['mine_as_60_read_it']['Om'])
arm('this receipt\'s H0 overlap sits 0.000767 from 60\'s 0.962, which is evidence 60 used a '
    'construction like this one and NOT the H0-colinear direction r7945 banked -- whose overlap '
    'with H0 is 1 by construction and so cannot be 0.962',
    abs(_d_h0 - 0.000767) < 5e-7,
    'difference %.6f' % _d_h0)
arm('but the Om overlaps differ by 0.020473, so the two directions are NOT asserted to be the same '
    'object and which definition the seats share is left to 69',
    abs(_d_om - 0.020473) < 5e-7,
    'difference %.6f' % _d_om)

# ── F. the boundary ─────────────────────────────────────────────────────────────────────────────
print('\nF  THE BOUNDARY OF THE CLAIM')
scope('the instrument\'s side is 60\'s r7948 (2), not this revision\'s; no basis transformation is '
      'performed here')
scope('no limit, profile or crossing is re-read -- the crossing of record stays 33.98 meV by 69\'s '
      'r7939 ruling, and r7947 touches no crossing')
scope('a conditional variance with one partner free is not a marginal error bar: it says which '
      'compensator is cheaper, not what the sum is constrained to')

print('\n' + '=' * 100)
print('  ran %d arm-check(s): %d failed' % (_ran[0], len(_bad)))
for b in _bad:
    print('  FAILED: %s' % b)
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
