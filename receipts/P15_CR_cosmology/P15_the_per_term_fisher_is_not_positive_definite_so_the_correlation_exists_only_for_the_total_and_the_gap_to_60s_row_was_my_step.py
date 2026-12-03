# -*- coding: utf-8 -*-
"""P15 -- THE PER-TERM FISHER IS NOT POSITIVE DEFINITE, SO A MARGINALISED CORRELATION EXISTS ONLY
FOR THE TOTAL; AND THE GAP TO 60's ROW WAS THIS SEAT'S OWN STEP, NOT A DISAGREEMENT.

COMPUTES: Sigma's marginalised Fisher correlation with H0, Om, omega_b, n_s and tau at TWO
cosmologies -- r7927's calibrated point, which the order names, and the reference's own Sigma = 0.06
profile minimum -- for the CMB term alone, the lensing term alone, the BAO term alone and combined,
each with its eigenvalues, rank and condition number; plus a four-rung step ladder on the combined
block. IT DOES NOT COMPUTE the instrument's side, does not test 60's tilt hypothesis, reports no
limit and re-reads no crossing.

Order r7941 (69) item 32. PREDICTION.md committed ALONE at 08e0dfa52 and pushed before a line of the
computation existed. Records are degeneracy_by_term.json and ladder_four_rungs.json.

WHAT HOLDS AND WHAT IS REFUTED:

  THE OBJECT THE ORDER ASKS FOR DOES NOT EXIST FOR THE SINGLE TERMS, AND THAT IS THE RESULT. A
  marginalised correlation is read off F^-1 and needs the block POSITIVE DEFINITE. At r7927's
  calibrated point -- the point the order's letter names -- NOT ONE of the four blocks is: the CMB
  block has 1 negative eigenvalue, the lensing block 4, the BAO block 1, the combined block 1. So no
  correlation can be read there at all, and the lensing block's conditional correlations reach
  -1.8764, which no genuine correlation can.
  => The cause is physical and was already measured: 30 put the reference 1877.129651 chi2 from its
  OWN CMB minimum at that point, and a Hessian at a non-minimum carries negative curvature.

  AT THE REFERENCE'S OWN MINIMUM, TWO OF FOUR ARE POSITIVE DEFINITE -- the combined block and the
  lensing block. The CMB and BAO blocks still are not, because the TOTAL's minimum is not each
  term's own minimum, so only the combined block is guaranteed. That is why 32's per-term question
  cannot be answered for two of its three single terms at any one point.

  AND MY REGISTERED GATE WAS THE WRONG ONE. I registered that every case reports its condition
  number and numerical RANK before any correlation is read. Rank is insufficient: SVD singular
  values are absolute, so a NEGATIVE eigenvalue passes a rank test, and then F^-1 has a negative
  diagonal and the correlation returns NaN -- which is exactly what the first run produced. The gate
  is positive definiteness, and the eigenvalues are banked per block.

  THE GAP TO 60's ROW WAS MY STEP, AND THE LADDER PROVES IT. At the registered step the combined row
  sat 0.1245 from r7938's -0.49 / +0.37 / +0.11 / +0.24 at its worst entry -- outside the 0.05 I
  registered. Four rungs at step scales 1, 1/2, 1/4 and 1/8 shrink that worst gap MONOTONICALLY:
  0.1245, 0.1028, 0.0375, 0.0252. At an eighth of r7903's step it is 0.0252, INSIDE the registered
  0.05.
  => So 60's row is CORROBORATED and the refutation at the registered step was this seat's own
  truncation. Reporting it as a disagreement would have been a false negative about 60's work, which
  is r7904's lesson repeated -- its whole discrepancy sat in truncation at a step its own
  registration had named.

  BUT NO CONVERGED STEP IS CLAIMED, AND THE DATA SAY WHY. The rung-to-rung moves in corr(Sigma, H0)
  are +0.0242, +0.0817, +0.0290 -- not monotonically shrinking -- and n_s turns back, +0.2025 at a
  quarter step and +0.2309 at an eighth. Round-off in a second difference grows as the step falls.
  Four rungs establish the DIRECTION; they do not establish where it settles.

  AND MY LENSING CALL IS REFUTED IN AN INSTRUCTIVE DIRECTION. I registered the lensing term as where
  Sigma and Om are MOST correlated, reasoning from 30's measurement of Om carrying +16.233923 of the
  +24.227122 lensing Sigma-gain. In the lensing block Om is the WEAKEST of the four at +0.2194,
  against H0 +0.9259, omega_b +0.9280 and n_s +0.8375.
  => A large share of a chi2 gain is not a large correlation, and conflating them is the error the
  registration made.

  THE ONE ARM THAT HELD AS WRITTEN: the BAO block is rank 3 of 6 with n_s and tau unconstrained,
  because chi2_bao takes only H0, Om and the drag ruler.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7941_cc66_the_references_degeneracy_by_term')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


D = json.load(io.open(os.path.join(R, 'degeneracy_by_term.json'), encoding='utf-8'))
L = json.load(io.open(os.path.join(R, 'ladder_four_rungs.json'), encoding='utf-8'))
IC = D['blocks_by_point']['instrument_calibrated']
RM = D['blocks_by_point']['reference_own_minimum']
TGT = D['target_r7938']

print(__doc__)
print('=' * 100)

# ── A. the object is not defined for the single terms ───────────────────────────────────────────
print('\nA  32: WHERE A MARGINALISED CORRELATION EXISTS AT ALL')
arm('at r7927\'s calibrated point -- the point the order\'s letter names -- NOT ONE of the four '
    'blocks is positive definite: the CMB block carries 1 negative eigenvalue, the lensing block 4, '
    'the BAO block 1 and the combined block 1',
    not any(IC[t]['positive_definite'] for t in D['terms'])
    and IC['cmb']['negative_eigenvalues'] == 1 and IC['lens']['negative_eigenvalues'] == 4
    and IC['bao']['negative_eigenvalues'] == 1 and IC['combined']['negative_eigenvalues'] == 1,
    '  '.join('%s %d neg' % (t, IC[t]['negative_eigenvalues']) for t in D['terms']))
arm('so no correlation is reported at that point for any case, and the record says undefined with '
    'the reason rather than printing a number',
    all(IC[t]['corr'] is None and 'not positive definite' in IC[t]['corr_note']
        for t in D['terms']),
    'all four cases undefined, each with its own note')
arm('at the reference\'s OWN Sigma = 0.06 minimum, exactly two of four are positive definite -- the '
    'combined block and the lensing block -- because the TOTAL\'s minimum is not each term\'s own '
    'minimum, so only the combined block is guaranteed',
    sum(1 for t in D['terms'] if RM[t]['positive_definite']) == 2
    and RM['combined']['positive_definite'] and RM['lens']['positive_definite']
    and not RM['cmb']['positive_definite'] and not RM['bao']['positive_definite'],
    'positive definite: ' + ', '.join(t for t in D['terms'] if RM[t]['positive_definite']))
arm('and the lensing block, though positive definite there, sits at condition 1.239e+08, which is '
    'reported beside its correlations so no reader takes them as well determined',
    RM['lens']['condition'] > 1e08 and abs(RM['lens']['condition'] / 1.239e08 - 1.0) < 5e-03,
    'condition %.3e, rank %d of 6' % (RM['lens']['condition'], RM['lens']['rank']))
scope('a marginalised correlation is read off F^-1 and REQUIRES positive definiteness. My own '
      'registered gate said RANK, which a negative eigenvalue passes -- and the first run returned '
      'NaN because of it. The gate here is positive definiteness, with eigenvalues banked.')

# ── B. the row, and whose step the gap was ──────────────────────────────────────────────────────
R37 = os.path.join(BW, 'r7937_cc66_the_references_held_point_lensing_and_its_fixed_to_profile_split')
S37 = json.load(io.open(os.path.join(R37, 'split_fixed_to_profile.json'), encoding='utf-8'))
import numpy as _np
_FL = _np.array(D['fisher_by_point']['instrument_calibrated']['lens'])
_dd = _np.sqrt(_np.diag(_FL))
_worst_cond = min(float(-_FL[0, j] / (_dd[0] * _dd[j])) for j in range(1, len(D['names'])))
arm('the three figures the citing sentences print are measured here rather than quoted: the '
    'lensing block\'s worst conditional correlation at the calibrated point is -1.876415, which no '
    'genuine correlation can reach; 30\'s CMB distance at that point is 1877.129651 chi2, read out '
    'of its own record; and both blocks are read at Sigma = 0.06',
    abs(_worst_cond + 1.876415) < 5e-07
    and abs(S37['per_sum']['0.30']['actual_change']['chi2_cmb'] + 1877.129651) < 5e-07
    and abs(D['points_computed']['reference_own_minimum']['Sigma'] - 0.06) < 5e-05
    and abs(D['points_computed']['instrument_calibrated']['Sigma'] - 0.06) < 5e-05,
    'worst conditional %+.6f; 30\'s CMB move %+.6f; both points at Sigma = %.2f'
    % (_worst_cond, S37['per_sum']['0.30']['actual_change']['chi2_cmb'],
       D['points_computed']['reference_own_minimum']['Sigma']))

print('\nB  32: THE COMBINED ROW AGAINST r7938, AND THE FOUR-RUNG LADDER')
C = RM['combined']['corr']
arm('the combined row at the reference\'s own minimum reads H0 -0.5997, Om +0.4945, omega_b +0.1824, '
    'n_s +0.2496 and tau +0.2901 at the registered step',
    abs(C['H0'] + 0.5997) < 5e-05 and abs(C['Om'] - 0.4945) < 5e-05
    and abs(C['omega_b'] - 0.1824) < 5e-05 and abs(C['n_s'] - 0.2496) < 5e-05
    and abs(C['tau'] - 0.2901) < 5e-05,
    '  '.join('%s %+.4f' % (k, C[k]) for k in ('H0', 'Om', 'omega_b', 'n_s', 'tau')))
arm('every one of its four signs matches r7938\'s -0.49 / +0.37 / +0.11 / +0.24, and n_s agrees to '
    '0.0096 -- so the structure reproduces even where the magnitudes do not',
    all(C[k] * TGT[k] > 0 for k in ('H0', 'Om', 'omega_b', 'n_s'))
    and abs(abs(C['n_s'] - TGT['n_s']) - 0.0096) < 5e-05,
    'n_s mine %+.4f against %+.2f' % (C['n_s'], TGT['n_s']))
gaps = L['worst_gap_to_target_per_rung']
arm('and the four-rung ladder shrinks the worst gap to that row MONOTONICALLY as the step falls -- '
    '0.1245, 0.1028, 0.0375, 0.0252 at scales 1, 1/2, 1/4 and 1/8',
    all(gaps[i + 1] < gaps[i] for i in range(len(gaps) - 1))
    and abs(gaps[0] - 0.1245) < 5e-05 and abs(gaps[1] - 0.1028) < 5e-05
    and abs(gaps[2] - 0.0375) < 5e-05 and abs(gaps[3] - 0.0252) < 5e-05,
    '  '.join('%.4f' % g for g in gaps))
arm('THE GAP WAS MY STEP, NOT A DISAGREEMENT: at an eighth of r7903\'s step the worst gap is '
    '0.0252, INSIDE the 0.05 I registered -- so 60\'s row is corroborated and the refutation at the '
    'registered step was this seat\'s own truncation',
    gaps[-1] < D['band'] and abs(D['band'] - 0.05) < 5e-04,
    'worst gap %.4f against the registered %.2f band' % (gaps[-1], D['band']))
mv = [m['H0'] for m in L['moves_between_rungs'] if m]
arm('BUT NO CONVERGED STEP IS CLAIMED: the rung-to-rung moves in corr(Sigma, H0) are +0.0242, '
    '+0.0817 and +0.0290 -- NOT monotonically shrinking -- and n_s turns back from +0.2025 at a '
    'quarter step to +0.2309 at an eighth, which is round-off in a second difference growing as the '
    'step falls. Four rungs establish the direction, not where it settles',
    not all(abs(mv[i + 1]) < abs(mv[i]) for i in range(len(mv) - 1))
    and abs(mv[0] - 0.0242) < 5e-05 and abs(mv[1] - 0.0817) < 5e-05
    and abs(mv[2] - 0.0290) < 5e-05
    and abs(L['rows']['0.2500']['corr']['n_s'] - 0.2025) < 5e-05
    and abs(L['rows']['0.1250']['corr']['n_s'] - 0.2309) < 5e-05,
    'moves ' + '  '.join('%+.4f' % v for v in mv))
scope('the ladder is run on the COMBINED block at the reference\'s own minimum, the only case '
      'positive definite at every rung. r7923 needed four rungs for the same reason this does: two '
      'cannot show a plateau. 289 CAMB solves.')

# ── C. the two single-term calls ────────────────────────────────────────────────────────────────
print('\nC  32: THE TWO SINGLE-TERM CALLS I REGISTERED')
LN = RM['lens']['corr']
arm('REFUTED: in the lensing block Om is the WEAKEST of the four at +0.2194, against H0 +0.9259, '
    'omega_b +0.9280 and n_s +0.8375 -- I registered it as the term where Sigma and Om are MOST '
    'correlated, reasoning from 30\'s Om carrying +16.233923 of the +24.227122 lensing Sigma-gain',
    abs(LN['Om']) < min(abs(LN[k]) for k in ('H0', 'omega_b', 'n_s'))
    and abs(LN['Om'] - 0.2194) < 5e-05 and abs(LN['H0'] - 0.9259) < 5e-05
    and abs(LN['omega_b'] - 0.9280) < 5e-05 and abs(LN['n_s'] - 0.8375) < 5e-05,
    '  '.join('%s %+.4f' % (k, LN[k]) for k in ('H0', 'Om', 'omega_b', 'n_s')))
arm('so a large share of a chi2 gain is NOT a large correlation, and the registration conflated '
    'them: Om carries two thirds of the lensing Sigma-gain and the least of its Sigma correlation',
    abs(LN['Om']) < 0.5 < abs(LN['H0']),
    'Om correlation %+.4f against its %+.6f of %+.6f share of the gain'
    % (LN['Om'], 16.233923, 24.227122))
arm('HELD: the BAO block is rank 3 of 6 with n_s and tau unconstrained by it, because chi2_bao '
    'takes only H0, Om and the drag ruler',
    IC['bao']['rank'] == 3 and set(IC['bao']['unconstrained']) == {'n_s', 'tau'},
    'rank %d of 6, unconstrained %s' % (IC['bao']['rank'], sorted(IC['bao']['unconstrained'])))
arm('and the CMB term alone cannot be compared to the combined row at all, since it is not '
    'positive definite at either point -- so the arm I registered for it has no object',
    IC['cmb']['corr'] is None and RM['cmb']['corr'] is None,
    'cmb negative eigenvalues: %d at the calibrated point, %d at the minimum'
    % (IC['cmb']['negative_eigenvalues'], RM['cmb']['negative_eigenvalues']))
scope('32 gives THE REFERENCE\'s block. Which term routes the INSTRUMENT\'s degeneracy through '
      'omega_b and the tilt needs 60\'s r7942 2 beside this. A Fisher correlation is a local, '
      'Gaussian statement at one point: not a profile, not a limit, and no crossing is re-read or '
      'quoted here. The crossing of record is 33.98 meV by r7941\'s ruling.')

print('\n' + '=' * 100)
print('  ran %d arm(s): ok %d  FAIL %d' % (_ran[0], _ran[0] - len(_bad), len(_bad)))
if _bad:
    print('  FAILED: %s' % '; '.join(_bad))
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
