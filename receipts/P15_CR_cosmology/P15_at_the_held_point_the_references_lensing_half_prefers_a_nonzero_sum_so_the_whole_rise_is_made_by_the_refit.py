# -*- coding: utf-8 -*-
"""P15 -- AT THE HELD POINT THE REFERENCE'S LENSING HALF PREFERS A NONZERO NEUTRINO SUM, SO THE
WHOLE OF ITS +14.11 IS MADE BY THE REFIT; AND THE FIXED-TO-PROFILE SPLIT CLOSES ONLY WHEN THE
DERIVATIVE IS TAKEN AT THE MIDPOINT OF THE MOVE.

COMPUTES: (30(1)) the reference's lensing chi2 from CAMB at r7927's calibrated point with nothing
re-minimised, at Sigma = 0/0.06/0.15/0.30 and at three added nodes, under both a frozen and a
per-sum amplitude; and (30(2)) the reference's fixed-to-profile change per parameter -- H0, Om,
omega_b, n_s, amplitude, tau -- as a first-order split with its closure, for the lensing, CMB and
BAO terms, at the fixed point and at the midpoint of each move. IT DOES NOT COMPUTE a limit, does
not profile anything, reads no crossing, and says nothing about whether the INSTRUMENT's lensing
half is right.

Order r7937 (69) item 30. PREDICTION.md committed ALONE at 33323657f and pushed before a line of
either computation existed. Records are held_point.json and split_fixed_to_profile.json.

WHAT HOLDS AND WHAT IS REFUTED:

  30(1) THREE OF FIVE REGISTERED ARMS ARE REFUTED, AND THE REFUTATION IS THE RESULT. I registered a
  monotone rise and a positive gain in the band 4 to 14.111696. The held-point lensing chi2 FALLS to
  a minimum and rises again -- 16.505002, 13.079994, 9.447142, 11.311879 -- so the Sigma 0 to 0.30
  gain is NEGATIVE at -5.193123, and the band had the wrong sign at both ends. At fixed parameters,
  raising the neutrino sum IMPROVES the reference's lensing fit.

  ON A SEVEN-NODE GRID THE MINIMUM SITS AT Sigma = 0.20 eV at 9.027139. Three nodes were added
  beyond the order's four as a declared extension, because four nodes cannot say where a minimum
  sits.
  => So the whole of the profile's +14.111696 is made by the REFIT. The term's own response to Sigma
  at fixed parameters is -5.193123, and the refit spends 19.304819 chi2 of lensing to buy CMB. And
  the two instruments are OPPOSITE IN BOTH READINGS, which is the like-for-like answer the order
  asked for: the reference reads held -5.193123 against profile +14.111696, where 60's instrument
  reads held +6.72 against profile -0.71.

  THE ONE DATUM I REGISTERED FROM IS CONFIRMED AND POINTED FURTHER THAN I TOOK IT. The held point's
  Om 0.314821028 is above every point on the profile, which ran 0.298818279 to 0.312001229, so the
  held model sits higher and above the data in more bandpowers. I wrote that suppression would
  "cost less" here. It does not cost -- it PAYS, and I stopped halfway along my own reasoning.

  Freezing the amplitude was a real choice and not a formality: per-sum gives -4.600981 against the
  frozen -5.193123. Both are negative, so the finding does not turn on which reading is the
  headline, and both are banked.

  30(2) MY FIRST READING OF THIS ITEM ANSWERED THE WRONG QUESTION, AND MY OWN CLOSURE GATE CAUGHT
  IT. I split the ABSOLUTE fixed-to-profile change at each sum. That move is 1877.129651 chi2 on the
  CMB term at Sigma = 0.30, because the instrument's calibrated point is nowhere near the
  REFERENCE's own CMB minimum, and no first-order split spans it: closures up to 424.743 per cent.
  But 60's comparison is +6.72 at a fixed point against -0.71 along the profile, which is about each
  term's SIGMA-GAIN, where that common offset cancels. On the Sigma-gain the first-order split gives
  +24.227122 against the actual +19.304819, out by 25.4978 per cent.

  AND I CALLED THAT FAILURE NONLINEARITY WHEN IT WAS MY BASE POINT. Derivatives at the MIDPOINT of
  each move -- the trapezoidal reading, second-order accurate -- rescue the split: the worst absolute
  closure falls from 424.743 to 3.988886 per cent, and the Sigma-gain closes to 0.018883 per cent,
  +19.301174 against +19.304819. The fault was taking the derivative at ONE END of a long move,
  which is what the order's letter asks for and what I registered a 20 per cent band on.
  => The recommendation banked for 60's r7938 is the MIDPOINT split, with both readings in the
  record and the fixed-point one kept because the order asked for it.

  AND THE THREE ATTRIBUTION CALLS ALL MOVED. On the Sigma-gain the amplitude and Om together carry
  0.7487 of the lensing change, Om alone +16.233923 of +24.227122 -- which HOLDS, where the same
  claim read on the absolute split at Sigma = 0.30 alone gives only 0.2335. The CMB split is
  dominated by H0 at -2939.607600 and not by the amplitude at +5.586100: the closed form is exactly
  what stops the amplitude carrying the change, because it is re-solved at every point and so
  ABSORBS rather than drives. And the BAO split is dominated by Om at +7.282378 and not by H0 at
  -3.073173, which move in opposite directions here.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7937_cc66_the_references_held_point_lensing_and_its_fixed_to_profile_split')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


H = json.load(io.open(os.path.join(R, 'held_point.json'), encoding='utf-8'))
S = json.load(io.open(os.path.join(R, 'split_fixed_to_profile.json'), encoding='utf-8'))

print(__doc__)
print('=' * 100)

# ── A. 30(1) the registered band ────────────────────────────────────────────────────────────────
print('\nA  30(1): THE HELD-POINT LENSING chi2, AGAINST WHAT I REGISTERED')
LF = H['lens_frozen']
arm('the four held-point values are 16.505002, 13.079994, 9.447142 and 11.311879, which FALL to a '
    'minimum and rise again -- so my registered monotone rise is REFUTED',
    not all(LF[i + 1] > LF[i] for i in range(3))
    and abs(LF[0] - 16.505002) < 5e-07 and abs(LF[1] - 13.079994) < 5e-07
    and abs(LF[2] - 9.447142) < 5e-07 and abs(LF[3] - 11.311879) < 5e-07,
    '  '.join('%.6f' % v for v in LF))
arm('so the Sigma 0 to 0.30 gain is NEGATIVE at -5.193123, refuting my registered positive gain: '
    'at fixed parameters, raising the neutrino sum IMPROVES the reference\'s lensing fit',
    H['gain_frozen'] < 0.0 and abs(H['gain_frozen'] + 5.193123) < 5e-07,
    'gain %+.9f chi2' % H['gain_frozen'])
arm('and it lies BELOW my registered band of 4 to 14.111696, which had the wrong sign at both ends '
    'so no part of it could have been right',
    H['gain_frozen'] < H['band'][0]
    and abs(H['band'][0] - 4.0) < 5e-04 and abs(H['band'][1] - 14.111696) < 5e-07,
    'gain %+.6f against the band [%.1f, %.6f]' % (H['gain_frozen'], H['band'][0], H['band'][1]))
arm('the one registered arm that HELD is that the gain is smaller than the profile\'s +14.111696 -- '
    'and it held by a far wider margin than I registered, since I called it smaller-but-positive',
    H['gain_frozen'] < H['profile_gain'] and abs(H['profile_gain'] - 14.111696) < 5e-07,
    'held %+.6f against profile %+.6f' % (H['gain_frozen'], H['profile_gain']))
arm('and the builds are degenerate at every nonzero sum, 3 massive species in 1 eigenstate, and '
    'convention-free at zero with no massive species and omnuh2 exactly 0.0',
    all(int(H['rows']['%.2f' % s]['config']['num_nu_massive']) == 3
        for s in (0.06, 0.15, 0.30))
    and int(H['rows']['0.00']['config']['num_nu_massive']) == 0
    and float(H['rows']['0.00']['config']['omnuh2']) == 0.0,
    'zero: %d massive, omnuh2 %.1f' % (int(H['rows']['0.00']['config']['num_nu_massive']),
                                       float(H['rows']['0.00']['config']['omnuh2'])))
scope('five parameters and the amplitude are held. This is not a limit, not a profile and not a '
      'crossing, and no bound is read off it.')

# ── B. 30(1) where the minimum sits ─────────────────────────────────────────────────────────────
print('\nB  30(1): WHERE THE MINIMUM SITS, AND WHAT THAT MAKES OF THE +14.11')
arm('on a seven-node grid the minimum sits at Sigma = 0.20 eV at 9.027139 -- so at the control\'s '
    'own point the reference\'s lensing half PREFERS a nonzero neutrino sum',
    abs(H['min_at'] - 0.20) < 5e-03 and abs(H['min_lens'] - 9.027139) < 5e-07
    and len(H['grid_sums']) == 7,
    'minimum %.6f at Sigma = %.2f eV over %d nodes' % (H['min_lens'], H['min_at'],
                                                       len(H['grid_sums'])))
arm('so the whole of the profile\'s +14.111696 is made by the REFIT: the term\'s own response at '
    'fixed parameters is -5.193123, and the refit spends 19.304819 chi2 of lensing to buy CMB',
    abs(H['spend'] - 19.304819) < 5e-07,
    'profile %+.6f minus held %+.6f = %+.6f spent' % (H['profile_gain'], H['gain_frozen'],
                                                      H['spend']))
arm('and the two instruments are OPPOSITE IN BOTH READINGS: the reference reads held -5.193123 and '
    'profile +14.111696 where 60\'s instrument reads held +6.72 and profile -0.71',
    H['gain_frozen'] < 0.0 < H['profile_gain'] and abs(H['sixty_held_gain'] - 6.72) < 5e-03,
    'reference %+.6f -> %+.6f; 60 %+.2f -> -0.71' % (H['gain_frozen'], H['profile_gain'],
                                                     H['sixty_held_gain']))
arm('the datum I registered from is confirmed and pointed FURTHER than I took it: the held Om '
    '0.314821028 is above every profile Om, which ran 0.298818279 to 0.312001229',
    H['om_held'] > max(H['om_profile']) and abs(H['om_held'] - 0.314821028) < 5e-10
    and abs(min(H['om_profile']) - 0.298818279) < 5e-10
    and abs(max(H['om_profile']) - 0.312001229) < 5e-10,
    'held %.9f against profile %.9f to %.9f' % (H['om_held'], min(H['om_profile']),
                                                max(H['om_profile'])))
arm('and freezing the amplitude was a real choice: per-sum gives -4.600981 against the frozen '
    '-5.193123, and BOTH are negative so the finding does not turn on which was the headline',
    H['gain_perSum'] < 0.0 and abs(H['gain_perSum'] + 4.600981) < 5e-07
    and abs(H['gain_perSum'] - H['gain_frozen']) > 1e-06,
    'frozen %+.9f, per-sum %+.9f' % (H['gain_frozen'], H['gain_perSum']))
arm('and NEITHER reading reproduces the instrument\'s 9.002603089 at this point, as the '
    'registration said it should not: that is the instrument\'s own term, never a target here',
    abs(H['lens_frozen'][1] - H['instrument_at_point_not_a_target']) > 1e-03
    and abs(H['instrument_at_point_not_a_target'] - 9.002603089) < 5e-10,
    'frozen %.6f at Sigma=0.06 against the instrument\'s %.9f'
    % (H['lens_frozen'][1], H['instrument_at_point_not_a_target']))
scope('the three added nodes are a DECLARED extension beyond the order\'s four sums, taken because '
      'four nodes cannot locate a minimum. The order\'s four remain the headline. And the minimum '
      'at 0.20 eV sitting beside r7935\'s crossings (200.0354, 200.8163, 209.6792 meV) is '
      'OBSERVED AND NOT CLAIMED -- a single term at a fixed point and a Delta chi2 = 2.71 point on '
      'the total profile are different objects.')

# ── C. 30(2) the split and its closure ──────────────────────────────────────────────────────────
print('\nC  30(2): THE FIXED-TO-PROFILE SPLIT, AND WHICH OBJECT CLOSES')
G = S['gain_change']
PS = S['per_sum']
worst_abs = max(PS[k]['closure_pct'][t] for k in PS for t in S['terms'])
arm('the first-order split at the FIXED point does NOT close within the registered 20 per cent: on '
    'the absolute change it is out by up to 424.743 per cent',
    worst_abs > S['closure_band_pct'] and abs(worst_abs - 424.743) < 5e-04
    and abs(S['closure_band_pct'] - 20.0) < 5e-04,
    'worst absolute closure %.3f per cent against the registered %.1f' % (worst_abs,
                                                                          S['closure_band_pct']))
arm('and the reason is measured, not asserted: the instrument\'s calibrated point sits 1877.129651 '
    'chi2 from the REFERENCE\'s own CMB minimum at Sigma = 0.30, and no first-order split spans a '
    'move that large',
    abs(PS['0.30']['actual_change']['chi2_cmb'] + 1877.129651) < 5e-07,
    'CMB move at Sigma=0.30 is %+.6f chi2' % PS['0.30']['actual_change']['chi2_cmb'])
arm('on the SIGMA-GAIN -- which is what 60\'s +6.72-against--0.71 comparison is about, and where '
    'that common offset cancels -- the actual lensing change is +19.304819 and the first-order '
    'split gives +24.227122, out by 25.4978 per cent',
    abs(G['actual']['chi2_lens'] - 19.304819) < 5e-07
    and abs(G['first_order_total']['chi2_lens'] - 24.227122) < 5e-07
    and abs(G['closure_pct']['chi2_lens'] - 25.4978) < 5e-05,
    'actual %+.6f, first-order %+.6f, closure %.4f per cent'
    % (G['actual']['chi2_lens'], G['first_order_total']['chi2_lens'],
       G['closure_pct']['chi2_lens']))
worst_mid = max(PS[k]['closure_mid_pct'][t] for k in PS for t in S['terms'])
arm('AND THE BASE POINT WAS THE FAULT, NOT NONLINEARITY: derivatives at the MIDPOINT of each move '
    'bring the worst absolute closure from 424.743 down to 3.988886 per cent',
    worst_mid < S['closure_band_pct'] and abs(worst_mid - 3.988886) < 5e-07,
    'worst midpoint closure %.6f per cent' % worst_mid)
arm('and on the Sigma-gain the midpoint reading closes to 0.018883 per cent, +19.301174 against '
    'the actual +19.304819, so the per-parameter attribution is exact for practical purposes once '
    'the derivative is taken in the right place',
    abs(G['closure_mid_pct']['chi2_lens'] - 0.018883) < 5e-07
    and abs(G['first_order_mid_total']['chi2_lens'] - 19.301174) < 5e-07,
    'midpoint %+.6f at %.6f per cent' % (G['first_order_mid_total']['chi2_lens'],
                                         G['closure_mid_pct']['chi2_lens']))
scope('the split is FIRST ORDER by the order\'s own words, so it attributes a finite move to '
      'single parameters, which is an approximation by construction. Its closure is measured and '
      'stated at both base points rather than assumed, and BOTH readings are banked so whichever '
      '60\'s r7938 uses is in the record.')

# ── D. 30(2) the three attribution calls ────────────────────────────────────────────────────────
print('\nD  30(2): THE THREE ATTRIBUTION CALLS, ALL OF WHICH MOVED')
DL = G['first_order']['chi2_lens']
tot_abs = sum(abs(v) for v in DL.values())
frac = (abs(DL['amplitude']) + abs(DL['Om'])) / tot_abs
arm('the amplitude and Om together carry 0.7487 of the lensing Sigma-gain change, Om alone '
    '+16.233923 of +24.227122 -- which HOLDS on the Sigma-gain, where the same claim read on the '
    'absolute split at Sigma = 0.30 alone gives only 0.2335',
    frac > 0.5 and abs(frac - 0.7487) < 5e-05 and abs(DL["Om"] - 16.233923) < 5e-07,
    'Om %+.6f + amplitude %+.6f of %.6f absolute = %.4f' % (DL['Om'], DL['amplitude'],
                                                            tot_abs, frac))
frac_abs = ((abs(S['per_sum']['0.30']['first_order']['chi2_lens']['amplitude'])
             + abs(S['per_sum']['0.30']['first_order']['chi2_lens']['Om']))
            / sum(abs(v) for v in S['per_sum']['0.30']['first_order']['chi2_lens'].values()))
arm('and the 0.2335 that the same claim reads on the absolute split at Sigma = 0.30 alone is '
    'measured here rather than quoted, so the contrast between the two objects is pinned at both '
    'ends',
    abs(frac_abs - 0.2335) < 5e-05,
    'absolute-split fraction %.4f against the Sigma-gain %.4f' % (frac_abs, frac))
arm('and 60\'s profile reading of -0.71 is carried beside its held +6.72 as the two literals the '
    'order states, so the opposite-in-both-readings claim prints no figure it does not hold',
    abs(H['sixty_held_gain'] - 6.72) < 5e-03
    and abs(H['sixty_profile_gain'] + 0.71) < 5e-03
    and abs(H['profile_gain'] - 14.111696) < 5e-07,
    '60 reads held %+.2f and profile %+.2f; the reference reads profile %+.6f'
    % (H['sixty_held_gain'], H['sixty_profile_gain'], H['profile_gain']))
DC = G['first_order']['chi2_cmb']
arm('REFUTED: the CMB split is dominated by H0 at -2939.607600, not by the amplitude at +5.586100 '
    '-- and the closed form is exactly what stops the amplitude carrying the change, since it is '
    're-solved at every point and so ABSORBS rather than drives',
    max(DC, key=lambda q: abs(DC[q])) == 'H0'
    and abs(DC['H0'] + 2939.607600) < 5e-05 and abs(DC['amplitude'] - 5.586100) < 5e-05,
    'H0 %+.4f against amplitude %+.4f' % (DC['H0'], DC['amplitude']))
DB = G['first_order']['chi2_bao']
arm('REFUTED: the BAO split is dominated by Om at +7.282378, not by H0 at -3.073173 -- I reasoned '
    'from the distance scale that H0 sets, and the two move in OPPOSITE directions here with Om the '
    'larger',
    max(DB, key=lambda q: abs(DB[q])) == 'Om'
    and abs(DB['Om'] - 7.282378) < 5e-07 and abs(DB['H0'] + 3.073173) < 5e-07,
    'Om %+.6f against H0 %+.6f' % (DB['Om'], DB['H0']))
scope('30(2) computes THE REFERENCE\'s split. 60\'s r7936 found the instrument\'s suppression '
      'present and reaching its score, and this is the like-for-like counterpart 69 ordered, not a '
      'verdict between the two. The 49.8 per cent normalisation drift and chi2/dof = 2.05 on the '
      'nine bandpowers stand untouched, as does r7935\'s ~2.3 meV reading systematic.')

print('\n' + '=' * 100)
print('  ran %d arm(s): ok %d  FAIL %d' % (_ran[0], _ran[0] - len(_bad), len(_bad)))
if _bad:
    print('  FAILED: %s' % '; '.join(_bad))
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
