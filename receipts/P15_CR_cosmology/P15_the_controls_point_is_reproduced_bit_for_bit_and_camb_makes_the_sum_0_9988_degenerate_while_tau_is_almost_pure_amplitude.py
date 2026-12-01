# -*- coding: utf-8 -*-
"""P15 -- THE CONTROL'S POINT IS REPRODUCED BIT FOR BIT, CAMB's 555-BIN BLOCK MAKES THE SUM 0.9988
DEGENERATE WITH THE OTHER FIVE, AND tau IS ALMOST PURE AMPLITUDE -- WHICH REFUTES MY OWN
REGISTERED ORDERING.

COMPUTES: (a) the control's own calibrated profile point at Sigma = 0.06 eV, in the lcdm arm's
physical parameters, reproduced from the committed banks rather than restated; and (b) CAMB's seven
per-bin response vectors there -- dC/dtheta for Sigma, H0, Om, wb, ns, tau plus the amplitude
direction -- on the instrument's 555-bin mask, amplitude projected, degenerate, with their steps,
their Fisher-metric cosines, the Sigma-span cosine and the block's marginal and conditional widths
for Sigma. IT DOES NOT COMPUTE a limit, does not re-fit either side, does not compare against the
instrument's own vectors (60 banks those; the comparison is item 27(2) and is NOT begun here), and
rules on nothing about 60's repair.

Order r7927 (69) item 27(1). PREDICTION.md committed at c3350571c BEFORE a line of the computation
existed; records are response7.json and control_track.json.

WHAT HOLDS AND WHAT IS REFUTED:

  THE POINT IS THE CONTROL'S, PROVED RATHER THAN ASSERTED. 60's record is an untracked byproduct
  absent from this container, so limits_nuhier.py was re-run whole and unmodified; it reproduced
  60's calibrated crossing of 200.035378 meV and its minimum at 0.100 eV, and the split at the
  0.06 eV node reproduces r7926's TRACKED limit_split row on all four terms and the total with
  worst difference exactly 0.0.

  27(1) HOLDS as registered on the projection, the build, the mask and the step. The amplitude
  projection is exact to 1.0e-13; CAMB builds three massive species in one degenerate eigenstate
  and none massless; the mask is 555 bins, 185 per block, counted off BIN_LO/BIN_HI; and the
  one-sided Sigma step is converged -- halving moves the norm 1.80 then 1.44 per cent with rung
  cosines above 0.99994.

  MY REGISTERED ORDERING IS REFUTED, AND THE CAUSE IS MEASURED, NOT ASSERTED. I registered that
  the Fisher cosine with dC/dSigma would fall in r7923's own measured order H0 > Om > tau > ns > wb.
  It falls H0 > wb > Om > ns > tau. The like-for-like repeat of what r7923 actually measured --
  how much HOLDING each parameter tightens sigma(Sigma) in THIS block -- gives
  H0 > Om > wb > ns > tau, so r7923's top two survive and the mapping from pairwise to
  conditional is not what moved it. tau is what moved: it falls from third to last in BOTH
  readings, because the amplitude projection the order requires strips 99.78 per cent of tau's
  response where it strips at most 9.96 per cent of any other parameter's. => tau's purchase on
  Sigma at r7923 was carried by the tau prior and the lensing bandpowers, both absent from a
  CMB-only block, and in that block tau's response is almost exactly the amplitude direction.

  MY DERIVED SHARPENING HOLDS, AND STRONGLY. I derived 0.926078 for the Sigma-span cosine from
  r7923's own marginal/conditional ratio and registered that the CMB-only block would exceed it
  because BAO and the bandpowers, which break the H0-Om-Sigma degeneracy, are absent. Measured:
  0.998815, with the block's own width ratio 20.546 against r7923's 2.650. The same cosine read
  geometrically and read off the two widths agree to 3.6e-12, so it is a statement about a width
  and not only about an angle.

  UNREGISTERED COMPANION, AND TWO GUESSES OF MINE FAILED IN IT. Of the three parameters the order
  names as this instrument's Sigma absorbers -- ns, wb, Om -- only ns moves materially along the
  control's own profile: 0.0596 of its own CMB-block width against wb's 0.0016 and Om's 0.0011.
  The second largest mover is H0, which the order assigns to the reference's absorbers. I first
  asked wb to be the smallest mover (it is second smallest; Om is smaller) and tau to be the
  largest (it is third; ns is largest), and both arms are replaced by the claims they were written
  for rather than loosened. Every move is under a tenth of its own width, so "the profiled
  parameters absorb the Sigma response" is not a statement about large parameter excursions.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7927_cc66_cambs_seven_response_vectors_at_the_controls_own_point')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


D = json.load(io.open(os.path.join(R, 'response7.json'), encoding='utf-8'))
T = json.load(io.open(os.path.join(R, 'control_track.json'), encoding='utf-8'))

print(__doc__)
print('=' * 100)

# ── A. the point, proved rather than restated ───────────────────────────────────────────────────
print('\nA  THE CONTROL\'S OWN POINT, AND THE PROOF THAT IT IS THE CONTROL\'S')
P, SP, TR = D['point_physical'], D['split_here'], D['split_tracked']
worst = max(abs(SP[k] - TR[k]) for k in TR)
arm('the re-run\'s split at this point reproduces r7926\'s TRACKED limit_split row on every term '
    'and the total, with worst difference exactly 0.0',
    worst == 0.0, 'worst %.3e over %d term(s)' % (worst, len(TR)))
arm('and the four terms reconstruct the total here, so the split is a decomposition',
    abs(SP['reconstruction']) < 1e-9, 'residual %.3e' % SP['reconstruction'])
arm('the re-run reproduces 60\'s calibrated crossing of 200.035378 meV',
    abs(D['crossing_meV'] - 200.035378) < 5e-06, '%.6f meV' % D['crossing_meV'])
arm('and its minimum at 0.100 eV', abs(D['min_at'] - 0.100) < 5e-04, '%.3f eV' % D['min_at'])
arm('the control is the lcdm arm, and the scorer that reproduced the split holds the ASSEMBLED '
    'composite in the record\'s own absolute units -- so a disagreeing split could only have been '
    'a wrong point',
    D['arm'] == 'lcdm' and SP['holds_assembled'] and SP['units'] == 'DECLARED_ABSOLUTE'
    and abs(SP['amp_prim'] - float(D['record_stamp']['lensing_amp_prim'])) < 1e-24,
    'arm %s, grid %s, units %s, amp_prim %.9e' % (D['arm'], SP['pp_grid'], SP['units'],
                                                  SP['amp_prim']))
arm('the point in physical parameters: H0 = 68.5455795, Om = 0.314821028, wb = 0.022399917, '
    'ns = 0.96486947, tau = 0.051942119, at Sigma = 0.06 eV',
    abs(P['H0'] - 68.5455795) < 5e-08 and abs(P['Om'] - 0.314821028) < 5e-10
    and abs(P['ombh2'] - 0.022399917) < 5e-10 and abs(P['ns'] - 0.96486947) < 5e-09
    and abs(P['tau'] - 0.051942119) < 5e-10 and abs(P['Sum'] - 0.06) < 1e-12,
    'H0 %.9f  Om %.9f  wb %.9f  ns %.9f  tau %.9f' % (P['H0'], P['Om'], P['ombh2'], P['ns'],
                                                      P['tau']))
scope('the point is a PROFILED point, so it carries whatever that profile\'s convergence is worth. '
      'A above tests that this IS 60\'s point, never that 60\'s point is a global minimum.')
scope('60\'s record is a byproduct it rewrites on every run and .gitignore excludes; it is not '
      'committed here. What IS committed is the re-run that regenerates it from the tracked banks.')

# ── B. the build, the mask and the steps ────────────────────────────────────────────────────────
print('\nB  THE BUILD, THE MASK AND THE STEPS -- MEASURED, NOT TYPED')
C = D['config_at_point']
arm('CAMB builds THREE massive species in ONE degenerate eigenstate and none massless at this '
    'point, read off the params object',
    C['num_nu_massive'] == 3 and C['nu_mass_eigenstates'] == 1
    and abs(C['num_nu_massless']) < 1e-9,
    '%d massive / %d eigenstate(s) / %.4f massless' % (C['num_nu_massive'],
                                                       C['nu_mass_eigenstates'],
                                                       C['num_nu_massless']))
arm('the mask is the instrument\'s own 555 bins with 185 in each of TT, TE and EE, counted off '
    'BIN_LO/BIN_HI rather than taken from the order\'s wording',
    D['nbins'] == 555 and all(int(v) == 185 for v in D['per_block'].values()),
    '%d bins, %s' % (D['nbins'], D['per_block']))
arm('every one of the fourteen solves is finite on that mask',
    bool(D['solves_all_finite']), 'all finite')
# the TARGET is parsed out of the record's own step description and compared as a number -- a
# string match on "one-sided" would leave the 0.15 unpinned, and the step must land ON the
# instrument's 0.15 node or it is not the one-sided difference the order asked for.
_to = float(D['steps']['Sum']['kind'].rsplit(None, 1)[-1])
arm('Sigma\'s one-sided step lands exactly on the instrument\'s own 0.15 node: the target parsed '
    'from the record is 0.15 and the base point plus the step reaches it',
    abs(_to - 0.15) < 5e-04
    and abs(D['point_physical']['Sum'] + D['steps']['Sum']['h'] - _to) < 1e-12,
    'target %.2f, %.2f + %.2f = %.2f' % (_to, D['point_physical']['Sum'],
                                         D['steps']['Sum']['h'],
                                         D['point_physical']['Sum'] + D['steps']['Sum']['h']))
arm('Sigma\'s step is ONE-SIDED toward 0.15 at h = 0.09, and the other five are CENTRAL at half '
    'the instrument\'s own grid step where it has one',
    D['steps']['Sum']['h'] == 0.09 and 'one-sided' in D['steps']['Sum']['kind']
    and all(D['steps'][k]['kind'] == 'central' for k in ('H0', 'Om', 'ombh2', 'ns', 'tau'))
    and D['steps']['H0']['h'] == 1.0 and D['steps']['Om']['h'] == 0.0075
    and D['steps']['ombh2']['h'] == 0.0004 and D['steps']['ns']['h'] == 0.010
    and D['steps']['tau']['h'] == 0.005,
    'Sum %s h=%g; H0 %g, Om %g, wb %g, ns %g, tau %g'
    % (D['steps']['Sum']['kind'], D['steps']['Sum']['h'], D['steps']['H0']['h'],
       D['steps']['Om']['h'], D['steps']['ombh2']['h'], D['steps']['ns']['h'],
       D['steps']['tau']['h']))

# ── C. the projection ───────────────────────────────────────────────────────────────────────────
print('\nC  THE AMPLITUDE PROJECTION')
wo = max(D['orthogonality'].values())
arm('every projected vector is Fisher-orthogonal to the amplitude direction to better than 1e-10, '
    'and the amplitude\'s own projection is identically zero',
    wo < 1e-10 and D['amplitude_projected_norm'] == 0.0,
    'worst |cos| %.3e, amplitude residual %.1f' % (wo, D['amplitude_projected_norm']))
scope('the amplitude direction IS the spectrum: the model enters as A*C, so dC/dlnA = C and the '
      'seventh vector is not an independent solve.')

# ── D. the registered ordering, refuted, with its cause measured ────────────────────────────────
print('\nD  MY REGISTERED ORDERING IS REFUTED, AND THE CAUSE IS MEASURED')
cw = D['cos_with_sum']
got = sorted(cw, key=lambda k: -cw[k])
arm('REFUTED: the registered order was H0 > Om > tau > ns > wb and the measured order is '
    'H0 > wb > Om > ns > tau',
    tuple(got) == ('H0', 'ombh2', 'Om', 'ns', 'tau'),
    '  '.join('%s %.6f' % (k, cw[k]) for k in got))
arm('r7923\'s LEADER survives: H0 is still the most degenerate with Sigma',
    got[0] == 'H0', 'H0 %.6f against the next %.6f' % (cw['H0'], cw[got[1]]))
# the ordering is DERIVED from the numbers, then cross-checked against the record's own stored
# key. The first form read the stored key alone, so perturbing `tightening` to nonsense left every
# arm green -- a pin on a conclusion the record had already drawn rather than on its measurements.
tgo = sorted(D['tightening'], key=lambda k: -D['tightening'][k])
arm('the tightening order DERIVED from the per-parameter numbers agrees with the order the record '
    'itself stored, so D reads the measurements and not a conclusion drawn beside them',
    tuple(tgo) == tuple(D['tightening_order']),
    'derived %s against stored %s' % (' > '.join(tgo), ' > '.join(D['tightening_order'])))
arm('and on the like-for-like repeat of what r7923 actually measured -- how much HOLDING each '
    'parameter tightens sigma(Sigma) in THIS block -- the order is H0 > Om > wb > ns > tau, so '
    'r7923\'s top TWO survive and the pairwise-versus-conditional mapping is not what moved it',
    tuple(tgo) == ('H0', 'Om', 'ombh2', 'ns', 'tau'),
    '  '.join('%s %.6f' % (k, D['tightening'][k]) for k in tgo))
arm('tau falls to LAST in BOTH readings, which is the whole of the refutation',
    got[-1] == 'tau' and tgo[-1] == 'tau',
    'pairwise %.6f, tightening %.6f' % (cw['tau'], D['tightening']['tau']))
strip = {k: 100.0 * (1.0 - D['norms_projected'][k] / D['norms_raw'][k]) for k in D['norms_raw']}
arm('THE CAUSE, MEASURED: the amplitude projection strips 99.78 per cent of tau\'s response',
    abs(strip['tau'] - 99.78) < 5e-03, '%.4f per cent' % strip['tau'])
others = [k for k in strip if k != 'tau']
arm('and at most 9.96 per cent of any other parameter\'s, so tau\'s CMB-only response is almost '
    'exactly the amplitude direction and nothing else\'s is',
    abs(max(strip[k] for k in others) - 9.96) < 5e-03 and strip['tau'] > 10.0 * max(
        strip[k] for k in others),
    'worst other %.4f per cent (%s), ratio %.1fx'
    % (max(strip[k] for k in others), max(others, key=lambda k: strip[k]),
       strip['tau'] / max(strip[k] for k in others)))
scope('THAT IS A STATEMENT ABOUT THIS BLOCK, NOT ABOUT tau. r7923\'s likelihood carried the tau '
      'prior and the nine lensing bandpowers, which is what gave tau purchase on Sigma; the order '
      'names neither in 27(1). Nothing here says tau is unconstrained in the full likelihood.')
scope('the raw norms are NOT comparable across parameters -- each is per unit of its own '
      'parameter, so wb\'s 16202 and H0\'s 27.7 reflect their units. Only the cosines, the '
      'projection fractions and the sigma-normalised moves are read.')

# ── E. the derived sharpening, which holds ──────────────────────────────────────────────────────
print('\nE  THE DERIVED SHARPENING, WHICH HOLDS -- AND IT IS A WIDTH, NOT ONLY AN ANGLE')
cs = D['cos_sum_vs_span']
arm('cos(dC/dSigma, span of the other five) is 0.998815',
    abs(cs - 0.998815) < 5e-07, '%.9f' % cs)
arm('which exceeds the 0.926078 I DERIVED from r7923\'s own marginal/conditional ratio, as '
    'registered, so dropping BAO and the bandpowers tightened the degeneracy rather than loosening '
    'it',
    cs >= D['derived_cos'] and abs(D['derived_cos'] - 0.926078) < 5e-07,
    'measured %.9f against the derived %.9f' % (cs, D['derived_cos']))
arm('this block\'s own width ratio for Sigma is 20.546, against r7923\'s 2.650 on the full '
    'likelihood', abs(D['sigma_ratio'] - 20.546) < 5e-04,
    'marginal %.9f eV, conditional %.9f eV, ratio %.9f'
    % (D['sigma_sum_marginal'], D['sigma_sum_conditional'], D['sigma_ratio']))
arm('and the cosine read GEOMETRICALLY equals the one those two widths imply, to 3.6e-12, which is '
    'what makes E a statement about a width',
    abs(D['cos_from_width'] - cs) < 1e-09,
    'geometric %.12f, from the widths %.12f, differ %.3e'
    % (cs, D['cos_from_width'], abs(D['cos_from_width'] - cs)))
off = [D['cos_matrix'][a][b] for a in D['cos_matrix'] for b in D['cos_matrix'][a]
       if a != b and 'Sum' not in (a, b)]
arm('and the span is genuinely five-dimensional, not a disguised single row: its most separated '
    'pair sits at 0.012365',
    abs(min(off) - 0.012365) < 5e-07, 'most separated %.6f, closest %.6f' % (min(off), max(off)))

# ── F. the one-sided step's convergence ─────────────────────────────────────────────────────────
print('\nF  THE ONE-SIDED STEP, AS REGISTERED')
mv = max(D['ladder_norm_moves'].values())
mc = min(D['ladder_cos'].values())
arm('halving the one-sided step moves the norm by 1.8045 then 1.4390 per cent, both under the '
    'registered fifteen',
    abs(100.0 * D['ladder_norm_moves']['0.0900->0.0450'] - 1.8045) < 5e-04
    and abs(100.0 * D['ladder_norm_moves']['0.0450->0.0225'] - 1.4390) < 5e-04
    and mv < 0.15, 'worst %.4f per cent' % (100.0 * mv))
arm('and the cosine between successive rungs stays above the registered 0.999',
    mc > 0.999, 'worst rung cosine %.9f' % mc)
scope('a one-sided difference carries O(h) error where the five central ones carry O(h^2). The '
      'ladder bounds it; no account of the ladder\'s SHAPE is offered, because my account of '
      'r7923\'s ladder was wrong and withdrawn there.')

# ── G. the unregistered companion ───────────────────────────────────────────────────────────────
print('\nG  UNREGISTERED: THE CONTROL\'S OWN TRACK, AND TWO GUESSES OF MINE THAT FAILED')
M = T['move_in_sigma']
arm('of the three the order names as this instrument\'s absorbers -- ns, wb, Om -- only ns moves '
    'materially along the control\'s own profile: 0.0596 of its own CMB-block width',
    abs(M['ns'] - 0.0596) < 5e-05 and M['ns'] > 10.0 * M['ombh2'] and M['ns'] > 10.0 * M['Om'],
    'ns %.6f against wb %.6f (%.1fx) and Om %.6f (%.1fx)'
    % (M['ns'], M['ombh2'], M['ns'] / M['ombh2'], M['Om'], M['ns'] / M['Om']))
arm('the largest mover IS ns and the second largest is H0, which the order assigns to the '
    'REFERENCE\'s absorbers rather than to this instrument\'s',
    T['ranked'][0] == 'ns' and T['ranked'][1] == 'H0', 'ranked %s' % ' > '.join(T['ranked']))
arm('and every move is under a tenth of its own width, so absorption here is not a large '
    'parameter excursion',
    max(M.values()) < 0.10, 'largest %.6f, smallest %.6f' % (max(M.values()), min(M.values())))
scope('MY TWO FIRST ARMS HERE FAILED AND ARE CORRECTED, NOT LOOSENED. I asked wb to be the '
      'smallest mover -- it is SECOND smallest, Om is smaller -- and tau to be the largest -- it '
      'is THIRD, ns is largest. I had read wb in grid steps without checking Om, and tau in raw '
      'units without normalising.')
scope('the normalisation is DECLARED: each move is divided by that parameter\'s marginal width in '
      'the CMB-only block of section E, while the track itself is profiled on the full likelihood. '
      'So G measures the move in units of what the CMB half alone can say, and is read as that.')

# ── H. what this does not do ────────────────────────────────────────────────────────────────────
print('\nH  WHAT 27(1) DOES NOT DO')
scope('item 27(2) is NOT begun. The order gates it on both sides being banked and 60\'s seven do '
      'not exist yet. Nothing here is a comparison between the two instruments.')
scope('one warning for 27(2), from D: after the amplitude projection the order requires, tau\'s '
      'vector is 0.22 per cent of its raw response on this side. A cosine between two such '
      'residuals compares what each side\'s projection left behind, so the tau row of 27(2) will '
      'be the least robust of the six whatever it reads.')
scope('no limit, no re-fit, no ruling on 60\'s repair, and no claim that either side is right. A '
      'response vector is a derivative, not a verdict.')

print('\n' + '=' * 100)
print('  %d arm-checks, %d failed' % (_ran[0], len(_bad)))
for b in _bad:
    print('    FAILED: %s' % b)
print('=' * 100)
assert len(_bad) == 0, '%d arm(s) failed: %s' % (len(_bad), '; '.join(_bad))
sys.exit(1 if _bad else 0)
