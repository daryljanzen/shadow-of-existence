# -*- coding: utf-8 -*-
"""P15 -- THE REFERENCE HOLDS THE TOTAL MATTER DENSITY, SO Sigma IS PAID FOR BY COLD DARK MATTER;
AND A GAUSS-NEWTON FISHER CONVERGES WHERE THE chi^2 HESSIAN DID NOT, BUT IT IS A DIFFERENT OBJECT
FROM IT, NOT A BETTER ESTIMATE OF IT.

COMPUTES: (a) what the reference's likelihood HOLDS when Sigma moves -- whether Om includes the
neutrinos, whether omega_c or Om is held, whether H0 or theta_* is free -- read off the live
CAMBparams object the reference itself builds, at two sums; (b) Sigma's marginalised correlation
with H0, Om, omega_b, n_s and tau from the Gauss-Newton Fisher Jt C^-1 J at the reference's own
Sigma = 0.06 profile minimum, with the amplitude as a seventh marginalised column, at two
derivative steps; (c) CAMB's dtheta_*/dSigma at fixed (omega_b, omega_c, H0) and at the reference's
own hold, each with a step check and a split into the sound-horizon and angular-distance parts.
IT DOES NOT COMPUTE the instrument's side, does not transform either row into the other's basis,
reports no neutrino-mass limit and re-reads no crossing -- the crossing of record stays 33.98 meV.

Order r7943 (69) item 33. PREDICTION.md committed ALONE at cab443d49 and pushed before a line of
the computation existed. Records are basis_probe.json, gn_fisher.json, theta_star_response.json
and method_gap.json.

WHAT HOLDS AND WHAT IS REFUTED:

  THE BASIS, AND IT IS ESTABLISHED FROM THE OBJECT RATHER THAN FROM THE SOURCE. The source is what
  the question is about, so a grep of it would agree with the answer and establish nothing. Every
  basis arm interrogates a CAMBparams object the reference actually built. Om INCLUDES the
  neutrinos: omega_c is the RESIDUAL Om*h^2 - omega_b - omega_nu, so between Sigma = 0.06 and
  Sigma = 0.16 the held Om*h^2 does not move at all and d(omega_c) + d(omega_nu) is 1.735e-18 --
  a rise in the sum is paid for, exactly, by cold dark matter. omega_c floats rather than being
  fitted; H0 is free and theta_* floats, so the row is in an H0 basis.
  => And 33's own third part asks for a hold the reference does not use: (omega_b, omega_c, H0)
  against the reference's (omega_b, Om, H0). At Sigma = 0.16 the two give omega_c values
  0.001074593 apart, so the two rows are not directly comparable and a transformation is owed
  before any sign difference is called physics.

  THE STACK IS THE LIKELIHOOD, NOT A RECONSTRUCTION OF IT, and that is checked before anything is
  built on it: 555 CMB bins + 9 lensing bandpowers + 13 BAO rows + 1 tau = 578 rows, and the chi^2
  from the stacked residual reproduces score555's total to 1.137e-13 -- round-off between two
  summation orders of the same quadratic form, which is what agreement at double precision looks
  like. The first form of this arm claimed the match was EXACT and asserted == 0.0, and the arm
  itself refuted that; the claim is now the measured bound.

  Jt C^-1 J IS POSITIVE DEFINITE WHERE 32's HESSIAN WAS NOT, and for a structural reason rather
  than a numerical one: a Gram matrix cannot carry a negative eigenvalue. All seven are positive
  and the smallest is 7.116148e+00, so no parameter is even invisible to the stacked data.

  AND IT CONVERGES. Halving every derivative step moves corr(Sigma, H0) by 0.000844 -- twelve times
  inside the registered 0.01 -- where 32's four-rung ladder of second differences never settled. A
  first difference divides CAMB's finite accuracy by h once; a second difference divides it by h^2.

  BUT Ⓑ3 IS REFUTED, AND THE REGISTRATION NAMED THIS AS THE LIKELY OUTCOME. The worst gap to 32's
  1/8 rung is 0.204109 on Om, far outside the registered 0.05.
  => AND THE TREND SAYS WHAT THAT MEANS. As the Hessian's step is refined its row walks AWAY from
  the Gauss-Newton row, monotonically: worst gap 0.060988, 0.084829, 0.166524, 0.204109 down the
  four rungs. So no refinement of the Hessian step will close the gap, 32's unsettled ladder was
  not a ladder converging towards this row, and the ORDER'S PREMISE -- that Gauss-Newton equals the
  Hessian "at a good fit" -- is what fails at chi^2/dof = 2.05, not the step. The agreement at the
  coarse step was a coincidence of truncation.
  => WHAT SURVIVES BOTH CONSTRUCTIONS is the sign pattern, all five: H0 negative, Om positive, and
  omega_b, n_s, tau positive. That is a property of the likelihood rather than of either estimator,
  and it is the part of the row the order's sign question can rest on.

  AND MY REGISTERED SIGN FOR dtheta_*/dSigma IS REFUTED, IN A DIRECTION THAT IS THE MEASUREMENT. I
  registered it NEGATIVE at fixed (omega_b, omega_c, H0), reasoning that the added omega_nu would
  shrink the sound horizon faster than the angular distance. It is POSITIVE, +0.025741210 per eV.
  => Because theta_* = r_s / D_A the response splits, and under the ORDER's hold the sound horizon
  carries 2.0716 per cent of it while the angular diameter distance carries the rest and sets the
  sign. Under the REFERENCE's hold the same split is 82.0201 per cent on the sound horizon. My
  registered reasoning described the reference's hold, not the order's, so the two holds differ by
  41.6469 per cent in magnitude and by a factor of forty in WHICH TERM CARRIES THE RESPONSE, even
  though they agree in sign.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7943_cc66_the_references_basis_the_gauss_newton_row_and_cambs_acoustic_angle_response')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


def load(fn):
    return json.load(io.open(os.path.join(R, fn), encoding='utf-8'))


B = load('basis_probe.json')
G = load('gn_fisher.json')
T = load('theta_star_response.json')
M = load('method_gap.json')
BANDS = load('bands.json')['bands']

LO, HI = B['at']['0.06'], B['at']['0.16']
BLK = G['blocks']['1.0000']
HALF = G['blocks']['0.5000']
CORR, CORR_H = BLK['corr'], HALF['corr']
OC, OM = T['holds']['omegac'], T['holds']['Om']
KEYS = ('H0', 'Om', 'omega_b', 'n_s', 'tau')

print(__doc__)
print('=' * 100)

# ── A. the basis, from the live object ──────────────────────────────────────────────────────────
print('\nA  33 (1): WHAT THE REFERENCE HOLDS WHEN Sigma MOVES')
scope('every arm here reads a CAMBparams object the reference built; none greps the source')
arm('Om INCLUDES the neutrinos -- the held Om*h^2 is identical at the two sums and omega_c is the '
    'residual, so d(omega_c) + d(omega_nu) vanishes to round-off: the sum is paid for exactly by '
    'cold dark matter',
    abs(HI['om_m_held'] - LO['om_m_held']) == 0.0
    and abs((HI['omch2'] - LO['omch2']) + (HI['omnuh2'] - LO['omnuh2'])) < 1e-12,
    'Om*h^2 %.9f at both; d(omega_c)+d(omega_nu) %.3e'
    % (LO['om_m_held'], (HI['omch2'] - LO['omch2']) + (HI['omnuh2'] - LO['omnuh2'])))
arm('the held total matter density is 0.147918549', abs(LO['om_m_held'] - 0.147918549) < 5e-10,
    '%.9f' % LO['om_m_held'])
arm('omega_c FLOATS: it moves 0.001074593 between the two sums, so it is derived from '
    '(H0, Om, omega_b, Sigma) and is not one of the five fitted parameters beside Sigma',
    abs(abs(HI['omch2'] - LO['omch2']) - 0.001074593) < 5e-10,
    '%.9f -> %.9f, moves %.9f' % (LO['omch2'], HI['omch2'], abs(HI['omch2'] - LO['omch2'])))
arm('and the two omega_c values themselves are 0.124873470 and 0.123798877',
    abs(LO['omch2'] - 0.124873470) < 5e-10 and abs(HI['omch2'] - 0.123798877) < 5e-10,
    '%.9f and %.9f' % (LO['omch2'], HI['omch2']))
arm('the two sums the basis is read at are 0.06 and 0.16 -- compared one by one, because a list '
    'equality is not a pin',
    abs(float(B['sums'][0]) - 0.06) < 5e-3 and abs(float(B['sums'][1]) - 0.16) < 5e-3
    and abs(float(LO['sum']) - 0.06) < 5e-3 and abs(float(HI['sum']) - 0.16) < 5e-3,
    'lower %.6f, upper %.6f' % (float(LO['sum']), float(HI['sum'])))
arm('and theta_* itself is 1.049428242 at Sigma = 0.06 and 1.051023750 at Sigma = 0.16',
    abs(LO['thetastar'] - 1.049428242) < 5e-10 and abs(HI['thetastar'] - 1.051023750) < 5e-10,
    '%.9f and %.9f' % (LO['thetastar'], HI['thetastar']))
arm('H0 is FREE and theta_* FLOATS -- H0 is identical at the two sums while theta_* moves '
    '0.001595508, so the row is in an H0 basis and not a theta_* basis',
    abs(HI['H0'] - LO['H0']) == 0.0
    and abs(abs(HI['thetastar'] - LO['thetastar']) - 0.001595508) < 5e-10,
    'theta_* %.9f -> %.9f' % (LO['thetastar'], HI['thetastar']))
arm('the two-pass omega_nu solve is AT its fixed point: a third pass does not move omnuh2',
    abs(B['third_pass'][2] - B['third_pass'][1]) == 0.0,
    'passes %s' % ' '.join('%.9f' % v for v in B['third_pass']))
arm('and omega_nu itself is 0.000645162 at Sigma = 0.06 and 0.001719755 at Sigma = 0.16',
    abs(LO['omnuh2'] - 0.000645162) < 5e-10 and abs(HI['omnuh2'] - 0.001719755) < 5e-10,
    '%.9f and %.9f' % (LO['omnuh2'], HI['omnuh2']))
arm('33 (3) ASKS FOR A DIFFERENT BASIS: holding (omega_b, omega_c, H0) instead of '
    '(omega_b, Om, H0) gives an omega_c differing by 0.001074593 at the same Sigma = 0.16, so the '
    'instrument row and this row are not directly comparable',
    abs(abs(B['omch2_under_omegac_hold'] - HI['omch2']) - 0.001074593) < 5e-10,
    '%.9f under the omega_c hold vs %.9f under the reference hold'
    % (B['omch2_under_omegac_hold'], HI['omch2']))

# ── B. the stack is the likelihood ──────────────────────────────────────────────────────────────
print('\nB  33 (2): THE STACKED RESIDUAL IS THE LIKELIHOOD, CHECKED BEFORE ANYTHING RESTS ON IT')
arm('the stack is 555 CMB bins + 9 lensing bandpowers + 13 BAO rows + 1 tau = 578 rows',
    (G['sizes']['n_cmb'], G['sizes']['n_lens'], G['sizes']['n_bao'], G['sizes']['n_tau'],
     G['sizes']['n']) == (555, 9, 13, 1, 578),
    '%d + %d + %d + %d = %d' % (G['sizes']['n_cmb'], G['sizes']['n_lens'], G['sizes']['n_bao'],
                                G['sizes']['n_tau'], G['sizes']['n']))
arm('and its chi^2 reproduces score555\'s own total -- 568.060293 both ways, agreeing to 1.137e-13, '
    'which is round-off between two summation orders of the same quadratic form and not an exact '
    'match',
    abs(G['chi2_stacked'] - G['chi2_score555']) < 1e-12
    and abs(G['chi2_stacked'] - 568.060293) < 5e-7,
    '%.9f vs %.9f, difference %.3e'
    % (G['chi2_stacked'], G['chi2_score555'], abs(G['chi2_stacked'] - G['chi2_score555'])))
arm('at the profiled amplitude A = 1.001211', abs(G['amplitude'] - 1.001211) < 5e-7,
    '%.12f' % G['amplitude'])

# ── C. the Gauss-Newton block exists and converges ──────────────────────────────────────────────
print('\nC  33 (2): THE GAUSS-NEWTON BLOCK EXISTS WHERE 32\'s DID NOT, AND IT CONVERGES')
arm('all seven eigenvalues of Jt C^-1 J are positive -- a Gram matrix cannot carry a negative one, '
    'so the object 32 could not read at any point exists here by construction',
    BLK['n_positive'] == 7 and BLK['pd'] and BLK['eigen_min'] > 0.0,
    '%d of 7 positive, smallest %.6e' % (BLK['n_positive'], BLK['eigen_min']))
arm('the smallest eigenvalue is 7.116148e+00, so no parameter is invisible to the stacked data',
    abs(BLK['eigen_min'] - 7.116148) < 5e-7, '%.9e' % BLK['eigen_min'])
arm('the condition number is 3.890969e+07', abs(BLK['condition'] / 3.890969e7 - 1.0) < 5e-7,
    '%.6e' % BLK['condition'])
arm('the row is H0 -0.6603, Om +0.5555, omega_b +0.2108, n_s +0.2854, tau +0.3386',
    abs(CORR['H0'] - -0.6603) < 5e-5 and abs(CORR['Om'] - 0.5555) < 5e-5
    and abs(CORR['omega_b'] - 0.2108) < 5e-5 and abs(CORR['n_s'] - 0.2854) < 5e-5
    and abs(CORR['tau'] - 0.3386) < 5e-5,
    '  '.join('%s %+.6f' % (k, CORR[k]) for k in KEYS))
arm('halving every derivative step moves corr(Sigma, H0) by 0.000844, inside the registered 0.01 '
    'and twelve times inside it -- a FIRST difference converges where 32\'s second differences did '
    'not',
    abs(abs(CORR_H['H0'] - CORR['H0']) - 0.000844) < 5e-7
    and abs(CORR_H['H0'] - CORR['H0']) < 0.01,
    '%.6f -> %.6f, moves %.9f' % (CORR['H0'], CORR_H['H0'], abs(CORR_H['H0'] - CORR['H0'])))
arm('and the band it is inside was REGISTERED at 0.01, read out of PREDICTION.md itself rather '
    'than retyped here -- a band quoted from memory is not a registration',
    abs(BANDS['gn_step_band'] - 0.01) < 5e-5
    and abs(CORR_H['H0'] - CORR['H0']) < BANDS['gn_step_band'],
    'registered %s, move %.9f' % (BANDS['gn_step_band'], abs(CORR_H['H0'] - CORR['H0'])))
arm('and the amplitude is carried as a seventh MARGINALISED column, as the likelihood profiles it, '
    'rather than held -- its own correlation with Sigma is +0.2531',
    'A' in CORR and abs(CORR['A'] - 0.2531) < 5e-5, '%.6f' % CORR['A'])

# ── D. the two methods are different objects ────────────────────────────────────────────────────
print('\nD  33 (2): THE HESSIAN LADDER WALKS AWAY FROM Jt C^-1 J, SO THEY ARE DIFFERENT OBJECTS')
scope('this comparison takes no CAMB solve; it reads 32\'s banked ladder and this revision\'s record')
trend = sorted(M['trend'], key=lambda t: -t['scale'])
worsts = [t['worst'] for t in trend]
arm('the worst gap to the Gauss-Newton row GROWS monotonically as the Hessian step is refined: '
    '0.060988, 0.084829, 0.166524, 0.204109 down the four rungs',
    all(b > a for a, b in zip(worsts, worsts[1:]))
    and abs(worsts[0] - 0.060988) < 5e-7 and abs(worsts[1] - 0.084829) < 5e-7
    and abs(worsts[2] - 0.166524) < 5e-7 and abs(worsts[3] - 0.204109) < 5e-7,
    ' -> '.join('%.6f' % w for w in worsts))
arm('so Ⓑ3 is REFUTED -- the gap to 32\'s 1/8 rung is 0.204109, outside the 0.05 registered in '
    'PREDICTION.md -- and the refutation is not a step artefact, because refining the step is what '
    'makes it worse',
    abs(BANDS['gn_value_band'] - 0.05) < 5e-4 and worsts[-1] > BANDS['gn_value_band'],
    'worst gap at the finest rung %.6f against the registered %s'
    % (worsts[-1], BANDS['gn_value_band']))
arm('on corr(Sigma, H0) alone the gaps run 0.060675, 0.084829, 0.166524, 0.195500, so the coarse '
    'rung\'s near-agreement was a coincidence of truncation rather than evidence',
    abs(trend[0]['gap_H0'] - 0.060675) < 5e-7 and abs(trend[3]['gap_H0'] - 0.195500) < 5e-7
    and trend[3]['gap_H0'] > trend[0]['gap_H0'],
    ' -> '.join('%.6f' % t['gap_H0'] for t in trend))
arm('WHAT SURVIVES BOTH: all five signs agree between the converged Gauss-Newton row and the '
    'finest Hessian rung -- H0 negative, Om positive, omega_b, n_s and tau positive',
    all((CORR[k] > 0) == (trend[-1]['corr'][k] > 0) for k in KEYS),
    '  '.join('%s %s' % (k, '+' if CORR[k] > 0 else '-') for k in KEYS))

# ── E. dtheta_*/dSigma, and a refuted sign that carries a measurement ───────────────────────────
print('\nE  33 (3): dtheta_*/dSigma AT BOTH HOLDS, AND MY REGISTERED SIGN REFUTED')
arm('MY REGISTERED SIGN IS REFUTED: dtheta_*/dSigma at fixed (omega_b, omega_c, H0) is POSITIVE at '
    '+0.025741210 per eV, where I registered it negative',
    OC['d_full'] > 0.0 and abs(OC['d_full'] - 0.025741210) < 5e-9,
    '%+.9f per eV' % OC['d_full'])
arm('the step check holds: halving the Sigma step moves it 0.092233 per cent, inside the '
    'registered 2 per cent',
    OC['move_pct'] < 2.0 and abs(OC['move_pct'] - 0.092233) < 5e-6,
    '%.6f per cent (%+.9f -> %+.9f)' % (OC['move_pct'], OC['d_full'], OC['d_half']))
arm('and the refutation is a measurement: theta_* = r_s / D_A, and under the ORDER\'s hold the '
    'sound horizon carries only 2.0716 per cent of the response, so the angular diameter distance '
    'sets the sign on its own',
    OC['rs_share_pct'] < 10.0 and abs(OC['rs_share_pct'] - 2.0716) < 5e-5,
    'r_s share %.6f per cent; dln r_s/dSigma %+.6e, dln D_A/dSigma %+.6e'
    % (OC['rs_share_pct'], OC['dln_rs_dSigma'], OC['dln_DA_dSigma']))
arm('under the REFERENCE\'s own hold the same split is 82.0201 per cent on the sound horizon, so my '
    'registered reasoning described the reference\'s hold and not the order\'s',
    abs(OM['rs_share_pct'] - 82.0201) < 5e-5, 'r_s share %.6f per cent' % OM['rs_share_pct'])
arm('the response under the reference\'s own hold is +0.015020782 per eV, 41.6469 per cent smaller '
    'in magnitude than the order\'s hold, though the two agree in sign',
    abs(OM['d_full'] - 0.015020782) < 5e-9
    and abs(abs(abs(OM['d_full']) - abs(OC['d_full'])) / abs(OC['d_full']) * 100.0 - 41.6469)
    < 5e-5
    and (OM['d_full'] > 0) == (OC['d_full'] > 0),
    '%+.9f vs %+.9f, %.4f per cent apart'
    % (OM['d_full'], OC['d_full'],
       abs(abs(OM['d_full']) - abs(OC['d_full'])) / abs(OC['d_full']) * 100.0))
arm('and the sound horizon is nearly flat under the order\'s hold: r_drag 145.808514 -> 145.806968 '
    'across the step, against 145.781021 -> 145.834480 under the reference\'s',
    abs(OC['at_minus']['rdrag'] - 145.808514) < 5e-7
    and abs(OC['at_plus']['rdrag'] - 145.806968) < 5e-7
    and abs(OM['at_minus']['rdrag'] - 145.781021) < 5e-7
    and abs(OM['at_plus']['rdrag'] - 145.834480) < 5e-7,
    'order %.6f -> %.6f; reference %.6f -> %.6f'
    % (OC['at_minus']['rdrag'], OC['at_plus']['rdrag'],
       OM['at_minus']['rdrag'], OM['at_plus']['rdrag']))
arm('at a base theta_* of 1.049428242 and r_drag of 145.807802',
    abs(T['base']['thetastar'] - 1.049428242) < 5e-10
    and abs(T['base']['rdrag'] - 145.807802) < 5e-7,
    'theta_* %.9f, r_drag %.6f' % (T['base']['thetastar'], T['base']['rdrag']))

# ── F. what this receipt does NOT claim ─────────────────────────────────────────────────────────
print('\nF  THE BOUNDARY OF THE CLAIM')
#: ⛔ these two were written as arm(..., True, ...) and check_cannot_fail was right to redden
#: them: an assertion that cannot fail adds a PASS and tests nothing. They are SCOPE statements,
#: so they are PRINTED (SCOPE-AS-CHECK, r7141) rather than dressed up as checks.
scope('no transformation between the two bases is performed here: 33 (1) establishes that one is '
      'OWED and 33 (3) measures how far apart the holds are -- the instrument row is 60\'s '
      'r7944 (1), not this revision\'s')
scope('no limit, profile or crossing is re-read: the crossing of record stays 33.98 meV by 69\'s '
      'r7939 ruling, and r7943 touches no crossing')
arm('and the Gauss-Newton row is NOT offered as a better estimate of the Hessian: D shows they '
    'diverge under refinement, so it is reported as its own object',
    all(b > a for a, b in zip(worsts, worsts[1:])), 'the two diverge as the step falls')

print('\n' + '=' * 100)
print('  ran %d arm-check(s): %d failed' % (_ran[0], len(_bad)))
for b in _bad:
    print('  FAILED: %s' % b)
#: ⛔ THE EXPLICIT ASSERT IS NOT DECORATION. check_receipts' assertion census asks whether a
#: NON-ZERO EXIT DEPENDS ON THE OUTCOME OF A COMPARISON, and `sys.exit(1 if _bad else 0)` alone
#: did not satisfy it -- the first form of this receipt reddened the census, which was right: a
#: receipt whose exit the rule cannot trace back to a comparison is a print statement with a
#: filename. This is r7941's own closing pattern, which this receipt had dropped.
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
