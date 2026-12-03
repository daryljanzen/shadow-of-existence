# -*- coding: utf-8 -*-
"""P15 -- THE AMPLITUDE DOUBLE-COUNT IS IMMATERIAL BECAUSE MARGINALISING OVER THE AMPLITUDE IS
EXACTLY WHAT REMOVES IT; AND THE TERM GAUSS-NEWTON DROPS IS TOO SMALL TO EXPLAIN THE GAP TO THE
chi^2 HESSIAN, SO THE EARLIER EXPLANATION OF THAT GAP IS WITHDRAWN WHILE THE ROW STANDS.

COMPUTES: Sigma's marginalised Gauss-Newton correlation with H0, Om, omega_b, n_s and tau at the
reference's own Sigma = 0.06 profile minimum, built TWO WAYS from one set of 13 CAMB solves -- the
amplitude HELD with its own column, and the amplitude RE-PROFILED at every perturbed point -- with
the Schur complement checked against inverting the 7x7; the dimensionless pull
|dchi2/dtheta| / sqrt(0.5 d2chi2/dtheta2) per parameter at that point; the diagonal of the dropped
term r^T W d2m/dtheta2 as a fraction of JtWJ's; and the whitened 555-bin CMB response vectors to
Sigma, H0 and Om with their three cosines. IT DOES NOT COMPUTE the instrument's side, performs no
basis transformation, reports no limit and re-reads no crossing -- the crossing of record stays
33.98 meV.

Order r7945 (69) item 34. PREDICTION.md committed ALONE at 829913bbc and pushed before a line of
the computation existed. Record is rebuild_and_responses.json.

WHAT HOLDS AND WHAT IS REFUTED:

  THE DOUBLE-COUNT 60 WARNS OF IS NOT IN r7943's BUILD, AND AT THIS POINT IT COULD NOT HAVE
  MATTERED. Holding the amplitude and carrying it as its own column reproduces r7943's published
  row to 0.000000. Re-profiling the amplitude at every perturbed point -- the construction 60 warns
  against -- moves the row by 0.000646 at worst, against the 0.05 I registered as the expected
  shift. So the second clause of my own registration is REFUTED: the double-count is not merely
  absent, it is IMMATERIAL here.
  => AND THE REASON IS EXACT RATHER THAN LUCKY. The extra term A'(theta) m lies ALONG the amplitude
  column of J, and marginalising over the amplitude removes exactly that component. For an
  amplitude entering LINEARLY, differentiating the already-profiled prediction and inverting the
  amplitude-marginalised Fisher are THE SAME OBJECT. 60's warning is right wherever a nuisance
  enters nonlinearly, or is held away from its optimum without being marginalised; it cannot bite
  on a linear amplitude that is marginalised afterwards.
  => AND THE SCHUR COMPLEMENT IS THAT MARGINALISATION, not an alternative to it: removing the
  amplitude by F_tt - F_tA F_AA^-1 F_At gives the same row as inverting the 7x7 and reading
  Sigma's, to 4.774e-15. So r7943 already did what the order asks, under a different name.

  THERE IS NO r_d TO CARRY. This likelihood runs mode = rd_camb, which takes CAMB's own rdrag as a
  PREDICTION of the cosmology rather than minimising over it, so it is a function of the parameters
  already and not a nuisance to be removed.

  THE POINT DOES MINIMISE THE FUNCTION CURVED, IN THE FIVE THAT WERE PROFILED. The dimensionless
  pull is 0.012718 on H0, 0.000102 on Om, 0.009752 on omega_b, 0.048234 on n_s and 0.120683 on tau
  -- all far below 1 -- while Sigma's is 1.782308, which is as it must be: the point is a profile
  minimum at FIXED Sigma and nothing ever minimised the total in Sigma.

  BUT THE TERM GAUSS-NEWTON DROPS IS SMALL, AND THAT WITHDRAWS r7943's OWN EXPLANATION. r^T W
  d2m/dtheta2 on the diagonal is 2.187234 per cent of JtWJ's at worst (on Sigma), against the 10
  per cent I registered.
  => Compared in the SAME units: the gap to r7941's 1/8 rung is 0.204109, which is 30.909705 per
  cent of the row's own corr(Sigma, H0), against a diagonal omission of 2.187234 per cent -- a
  factor of 14.1319. So the dropped term is an implausible SOLE cause, and r7943's naming of it is
  WITHDRAWN as unsupported. The row itself is unchanged and the gap is unchanged, so "the two are
  different objects" stands as a measurement; what falls is my explanation of WHY.
  => ⛔ AND THE WITHDRAWAL IS BOUNDED BY WHAT WAS MEASURED. A correlation is set by OFF-DIAGONAL
  entries, and only the DIAGONAL of the dropped term was measured. So the explanation is withdrawn
  as NEVER ESTABLISHED rather than disproved, and an ill-conditioned block -- this one's condition
  number is 3.890969e+07 -- can amplify a small perturbation. The remaining candidate is r7941's
  own second differences, whose four rungs never converged.

  AND MY REGISTERED SIGN FOR THE RESPONSE ALIGNMENT WAS A CONFUSION OF TWO OBJECTS. I registered
  cos(Sigma, H0) as NEGATIVE and beyond 0.9 in magnitude. It is +0.777676: positive, and short of
  0.9.
  => The sign I registered was the CORRELATION's. An aligned pair of responses gives the
  OPPOSITE-signed correlation by construction, because F_ij = J_i^T W J_j is positive when the
  responses align and inverting turns a positive off-diagonal into a negative correlation. So the
  +0.777676 alignment is exactly WHAT MAKES corr(Sigma, H0) = -0.660340, and reading the two as
  carrying the same sign was the error.
  => And the near-degenerate pair is not Sigma-H0 at all: it is H0-Om, at cos +0.987936.

  ONE ARM HELD BUT IS NOT INDEPENDENT, AND SAYS SO. The theta_*-direction split puts 0.777676 of
  Sigma's whitened response along the direction carrying the same dtheta_*, above the half I
  registered -- but that direction was built as a SCALAR MULTIPLE of H0's response, so the fraction
  is identically |cos(Sigma, H0)|. It corroborates the alignment by construction rather than by
  evidence. What it does establish is that H0 IS the theta_*-carrying direction in this basis.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7945_cc66_the_gn_row_rebuilt_without_a_double_count_and_the_whitened_response_vectors')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


J = json.load(io.open(os.path.join(R, 'rebuild_and_responses.json'), encoding='utf-8'))
HELD = J['builds']['a_held']['corr']
DBL = J['builds']['a_reprofiled']['corr']
PUB = J['r7943_published']
RUNG8 = J['r7941_rung8']
PULL = J['pulls']
DROP = J['dropped_term']
COS = J['cosines']
RESP = J['responses']
KEYS = ('H0', 'Om', 'omega_b', 'n_s', 'tau')

print(__doc__)
print('=' * 100)

# ── A. the function curved is the likelihood of record ──────────────────────────────────────────
print('\nA  34 (1): THE FUNCTION CURVED IS THE LIKELIHOOD, CHECKED BEFORE ANYTHING RESTS ON IT')
scope('the amplitude is the likelihood\'s own -- solved on the 555 CMB bins alone, then applied to '
      'the lensing bandpowers, as ref555_deg.chi2_555 does')
arm('the stacked residual reproduces score555\'s own total -- 568.060293 both ways, agreeing to '
    '1.137e-13',
    abs(J['chi2_at_point'] - J['chi2_score555']) < 1e-12
    and abs(J['chi2_at_point'] - 568.060293) < 5e-7,
    '%.9f vs %.9f, difference %.3e'
    % (J['chi2_at_point'], J['chi2_score555'],
       abs(J['chi2_at_point'] - J['chi2_score555'])))
arm('at the likelihood\'s own profiled amplitude 1.001211',
    abs(J['amplitude'] - 1.001211) < 5e-7, '%.12f' % J['amplitude'])
arm('from 13 CAMB solves: the base point and twelve perturbations, with the amplitude re-profile '
    'analytic so the second build of the row costs nothing',
    J['solves'] == 13, '%d solve(s)' % J['solves'])

# ── B. the double count ─────────────────────────────────────────────────────────────────────────
print('\nB  34 (1): THE DOUBLE-COUNT IS ABSENT FROM r7943\'s BUILD AND IMMATERIAL AT THIS POINT')
arm('holding the amplitude and carrying it as its own column reproduces r7943\'s published row '
    'EXACTLY, to 0.000000 on all five -- so the double-count was never in that build',
    max(abs(HELD[k] - PUB[k]) for k in KEYS) < 5e-7,
    'worst difference %.9f' % max(abs(HELD[k] - PUB[k]) for k in KEYS))
arm('and the row is H0 -0.6603, Om +0.5555, omega_b +0.2108, n_s +0.2854, tau +0.3386, with the '
    'amplitude\'s own correlation +0.2531',
    abs(HELD['H0'] - -0.6603) < 5e-5 and abs(HELD['Om'] - 0.5555) < 5e-5
    and abs(HELD['omega_b'] - 0.2108) < 5e-5 and abs(HELD['n_s'] - 0.2854) < 5e-5
    and abs(HELD['tau'] - 0.3386) < 5e-5 and abs(HELD['A'] - 0.2531) < 5e-5,
    '  '.join('%s %+.6f' % (k, HELD[k]) for k in KEYS))
arm('MY REGISTERED SECOND CLAUSE IS REFUTED: re-profiling the amplitude at every perturbed point '
    'moves the row by only 0.000646 at worst, against the 0.05 I registered -- so the construction '
    '60 warns against is IMMATERIAL here, not merely absent',
    abs(max(abs(DBL[k] - HELD[k]) for k in KEYS) - 0.000646) < 5e-7
    and max(abs(DBL[k] - HELD[k]) for k in KEYS) < 0.05,
    'worst shift %.9f against a registered 0.05'
    % max(abs(DBL[k] - HELD[k]) for k in KEYS))
arm('and the reason is exact: removing the amplitude by the SCHUR COMPLEMENT gives the same row as '
    'inverting the 7x7, to 4.774e-15, so the extra term A\'(theta)m lies along the column the '
    'marginalisation removes and a LINEAR amplitude cannot be double-counted once it is '
    'marginalised',
    max(abs(J['schur']['corr'][k] - HELD[k]) for k in KEYS) < 1e-10,
    'worst difference %.3e' % max(abs(J['schur']['corr'][k] - HELD[k]) for k in KEYS))
arm('the block stays positive definite with the amplitude carried, smallest eigenvalue '
    '7.116148e+00, condition 3.890969e+07',
    abs(J['builds']['a_held']['eigen_min'] - 7.116148) < 5e-7
    and abs(J['builds']['a_held']['condition'] / 3.890969e7 - 1.0) < 5e-7,
    'eigen_min %.9e, condition %.6e'
    % (J['builds']['a_held']['eigen_min'], J['builds']['a_held']['condition']))

# ── C. the pull ─────────────────────────────────────────────────────────────────────────────────
print('\nC  34 (1): THE POINT MINIMISES THE FUNCTION CURVED, IN THE FIVE THAT WERE PROFILED')
arm('the dimensionless pull is 0.012718 on H0, 0.000102 on Om, 0.009752 on omega_b, 0.048234 on '
    'n_s and 0.120683 on tau -- every one far below 1',
    abs(PULL['H0']['pull'] - 0.012718) < 5e-7 and abs(PULL['Om']['pull'] - 0.000102) < 5e-7
    and abs(PULL['omega_b']['pull'] - 0.009752) < 5e-7
    and abs(PULL['n_s']['pull'] - 0.048234) < 5e-7
    and abs(PULL['tau']['pull'] - 0.120683) < 5e-7
    and all(PULL[k]['pull'] < 1.0 for k in KEYS),
    ' '.join('%s %.6f' % (k, PULL[k]['pull']) for k in KEYS))
arm('and Sigma\'s pull is 1.782308, ABOVE 1, which is as it must be: the point is a profile '
    'minimum at fixed Sigma and nothing ever minimised the total in Sigma',
    abs(PULL['Sigma']['pull'] - 1.782308) < 5e-7 and PULL['Sigma']['pull'] > 1.0,
    '%.6f' % PULL['Sigma']['pull'])

# ── D. the dropped term, and a withdrawal ───────────────────────────────────────────────────────
print('\nD  34 (1): THE DROPPED TERM IS TOO SMALL TO EXPLAIN THE GAP, SO THE EXPLANATION IS WITHDRAWN')
arm('MY REGISTERED 10 PER CENT IS REFUTED: the dropped term r^T W d2m/dtheta2 is 2.187234 per cent '
    'of the curvature at worst, on Sigma, and below 1.6 per cent on every other parameter',
    abs(DROP['Sigma']['pct'] - 2.187234) < 5e-7
    and max(DROP[k]['pct'] for k in KEYS) < 1.6
    and max(DROP[k]['pct'] for k in ('Sigma',) + KEYS) < 10.0,
    ' '.join('%s %.6f%%' % (k, DROP[k]['pct']) for k in ('Sigma',) + KEYS))
gap = max(abs(HELD[k] - RUNG8[k]) for k in KEYS)
rel = gap / abs(HELD['H0']) * 100.0
arm('and the two are compared in the SAME units, which the first form of this arm failed to do: '
    'the gap to r7941\'s 1/8 rung is 0.204109, or 30.909705 per cent of the row\'s own '
    'corr(Sigma, H0), against a diagonal omission of 2.187234 per cent -- a factor of 14.1319. So '
    'the dropped term is an implausible SOLE cause and r7943\'s naming of it is WITHDRAWN as '
    'unsupported',
    abs(gap - 0.204109) < 5e-7 and abs(rel - 30.909705) < 5e-6
    and abs(rel / DROP['Sigma']['pct'] - 14.1319) < 5e-4,
    'gap %.6f = %.6f per cent of the row; omission %.6f per cent; ratio %.4f'
    % (gap, rel, DROP['Sigma']['pct'], rel / DROP['Sigma']['pct']))
arm('⛔ AND THE WITHDRAWAL IS BOUNDED BY WHAT WAS MEASURED, WHICH THIS RECEIPT STATES RATHER THAN '
    'OVERREACHING: a correlation is set by OFF-DIAGONAL entries and only the DIAGONAL of the '
    'dropped term was measured here. So r7943\'s explanation is withdrawn as never established, '
    'NOT disproved, and an ill-conditioned block can amplify a small perturbation -- the condition '
    'number is 3.890969e+07',
    all(k in DROP for k in ('Sigma',) + KEYS)
    and all('dropped' in DROP[k] and 'gn' in DROP[k] for k in ('Sigma',) + KEYS),
    'diagonal measured for all %d parameters; off-diagonal not measured'
    % len(('Sigma',) + KEYS))
arm('and the remaining candidate is named rather than left open: r7941\'s own second differences, '
    'whose four rungs never converged, amplified by this block\'s condition number of 3.890969e+07',
    abs(J['builds']['a_held']['condition'] / 3.890969e7 - 1.0) < 5e-7,
    'condition %.6e' % J['builds']['a_held']['condition'])

# ── E. the whitened responses ───────────────────────────────────────────────────────────────────
print('\nE  34 (2): THE WHITENED CMB RESPONSE VECTORS, BANKED FOR 60\'s r7946 (2)')
arm('MY REGISTERED SIGN IS REFUTED: cos(Sigma, H0) is +0.777676 -- POSITIVE, and short of the 0.9 '
    'I registered. The sign I registered was the CORRELATION\'s, and aligned responses give the '
    'opposite-signed correlation by construction, so this +0.777676 is exactly what MAKES '
    'corr(Sigma, H0) = -0.660340',
    abs(COS['Sigma_H0'] - 0.777676) < 5e-7 and COS['Sigma_H0'] > 0
    and abs(HELD['H0'] - -0.660340) < 5e-7,
    'cos %+.9f against corr %+.9f' % (COS['Sigma_H0'], HELD['H0']))
arm('Sigma is LESS aligned with Om (+0.671775) than with H0, so the degeneracy the row reports '
    'runs through H0 first',
    abs(COS['Sigma_Om'] - 0.671775) < 5e-7 and abs(COS['Sigma_Om']) < abs(COS['Sigma_H0']),
    '%+.9f against %+.9f' % (COS['Sigma_Om'], COS['Sigma_H0']))
arm('and the near-degenerate pair is H0-Om at +0.987936, not Sigma-H0 at all',
    abs(COS['H0_Om'] - 0.987936) < 5e-7 and abs(COS['H0_Om']) > abs(COS['Sigma_H0']),
    '%+.9f' % COS['H0_Om'])
arm('the whitened norms are 56.073009 for Sigma, 28.969913 for H0 and 2143.675836 for Om',
    abs(RESP['Sigma']['whitened_norm'] - 56.073009) < 5e-7
    and abs(RESP['H0']['whitened_norm'] - 28.969913) < 5e-7
    and abs(RESP['Om']['whitened_norm'] - 2143.675836) < 5e-7,
    '%.6f  %.6f  %.6f' % (RESP['Sigma']['whitened_norm'], RESP['H0']['whitened_norm'],
                          RESP['Om']['whitened_norm']))
arm('with dtheta_*/dp of +0.015282 per eV for Sigma, +0.007362 for H0 and +0.498245 for Om',
    abs(RESP['Sigma']['dthetastar_dp'] - 0.015282) < 5e-7
    and abs(RESP['H0']['dthetastar_dp'] - 0.007362) < 5e-7
    and abs(RESP['Om']['dthetastar_dp'] - 0.498245) < 5e-7,
    '%+.9f  %+.9f  %+.9f' % (RESP['Sigma']['dthetastar_dp'], RESP['H0']['dthetastar_dp'],
                             RESP['Om']['dthetastar_dp']))
arm('THE theta_* SPLIT HELD BUT IS NOT INDEPENDENT, AND THIS RECEIPT SAYS SO RATHER THAN LET IT '
    'READ AS CORROBORATION: 0.777676 of Sigma\'s whitened response lies along the direction '
    'carrying the same dtheta_*, above the half I registered, but that direction was built as a '
    'scalar multiple of H0\'s response, so the fraction is IDENTICALLY |cos(Sigma, H0)|',
    abs(J['theta_split']['fraction'] - 0.777676) < 5e-7
    and abs(J['theta_split']['fraction'] - abs(COS['Sigma_H0'])) < 1e-12,
    'fraction %.9f, |cos| %.9f, identical to %.1e'
    % (J['theta_split']['fraction'], abs(COS['Sigma_H0']),
       abs(J['theta_split']['fraction'] - abs(COS['Sigma_H0']))))
arm('what it DOES establish is that H0 is the theta_*-carrying direction in this basis, at '
    '2.075796 units of H0 per unit of Sigma',
    abs(J['theta_split']['k_H0_per_Sigma'] - 2.075796) < 5e-7,
    '%.9f' % J['theta_split']['k_H0_per_Sigma'])
arm('and all three vectors are banked at full precision over 555 bins, whitened by the Cholesky '
    'factor of the data covariance, so 60\'s CAMB numbers and these compare on one object',
    all(len(RESP[k]['whitened']) == 555 for k in ('Sigma', 'H0', 'Om')),
    '3 vectors of %d bins' % len(RESP['Sigma']['whitened']))

# ── F. the boundary ─────────────────────────────────────────────────────────────────────────────
print('\nF  THE BOUNDARY OF THE CLAIM')
scope('no basis transformation is performed: that is 60\'s r7946 (1), not this revision\'s')
scope('no limit, profile or crossing is re-read -- the crossing of record stays 33.98 meV by 69\'s '
      'r7939 ruling, and r7945 touches no crossing')
scope('r7943 ②\'s ROW is unchanged and its "different object" measurement stands; what this '
      'receipt withdraws is only r7943\'s EXPLANATION of the gap')

print('\n' + '=' * 100)
print('  ran %d arm-check(s): %d failed' % (_ran[0], len(_bad)))
for b in _bad:
    print('  FAILED: %s' % b)
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
