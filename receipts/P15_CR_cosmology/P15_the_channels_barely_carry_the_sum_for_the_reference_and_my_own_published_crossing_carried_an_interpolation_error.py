# -*- coding: utf-8 -*-
"""P15 -- HOLDING BOTH CHANNELS MOVES THE REFERENCE'S CROSSING ONLY 3.79 meV AND THE TWO OVERLAP;
AND MY OWN PUBLISHED 30.56 meV CARRIED A 3.42 meV INTERPOLATION ERROR OF ITS OWN.

COMPUTES: (31(1)) d chi2_lens/dp at r7927's calibrated point for H0, Om, omega_b, n_s, tau and the
amplitude at Sigma = 0, 0.06, 0.15 and 0.30, re-banked from r7937's record with a halved-step
convergence check, plus the midpoint table beside it; and (31(2)) the reference's calibrated
crossing re-profiled on profile_likeforlike's 613-bin scorer with n_s held at that point, with
omega_b held, and with both held, at Sigma = 0, 0.03, 0.05 and 0.10. IT DOES NOT COMPUTE the
instrument's side of either, does not test 60's tilt hypothesis, and reports no limit of record.

Order r7939 (69) item 31. PREDICTION.md committed ALONE at e9acac9ec and pushed before a line of
either computation existed. Records are gradients_for_60.json and channel_test.json, with the 16
profiles under channel_out/.

WHAT HOLDS AND WHAT IS REFUTED:

  31(1) IS A RE-BANKING AND THE REGISTRATION SAID SO BEFORE IT WAS DONE. All 24 numbers already
  existed in r7937's split_fixed_to_profile.json, and all 24 are reproduced here bit-identically.
  60's r7938 could not do its side of the split because r7935's 29 never banked them in a shape it
  could read; that is the gap this closes, and it is not presented as a new measurement.

  WHAT IT ADDS IS THE CONVERGENCE A DERIVATIVE OWED TO ANOTHER SEAT SHOULD CARRY AND MINE DID NOT.
  Every entry is re-measured at a HALVED step: worst disagreement 0.8121 per cent, at n_s and
  Sigma = 0.06, inside the registered 2. Both tables are banked and labelled, and the record names
  the midpoint one as the table to prefer, because r7937 measured it closing the split to 0.018883
  per cent where the held point closes it to 25.4978.

  31(2) FIVE OF SIX REGISTERED ARMS HELD. On the refined grid the crossings are 33.9803 meV free,
  31.2624 with n_s held, 31.8746 with omega_b held and 30.1895 with both held. Every held crossing
  moves DOWN -- the limit tightens, never loosens -- which is what pinning both channels BELOW where
  the profile wants them must do, since the profile wants them higher as the sum rises: n_s runs
  0.968117 to 0.976512 and omega_b 0.022498 to 0.022689 while the held point pins them at
  0.964869470 and 0.022399917. Each single move is under the registered 5 meV and the joint move
  exceeds both.

  AND THE ORDER'S QUESTION, ANSWERED FROM ONE SIDE ONLY: the joint hold moves this crossing by
  -3.7908 meV. So these channels barely carry the sum for the reference, which confirms them
  re-routed IF 60's r7940 finds a large move on the instrument. This half cannot settle that and
  does not claim to.

  THE MACHINERY REPRODUCES THE BANK IT HAD TO REPRODUCE. 605.0005 at Sigma = 0 exactly and 609.4346
  against the banked 609.4347 at Sigma = 0.05, so these crossings are read on the same 613-bin
  object the published figure came from and not on the 555-bin reference used elsewhere in this
  line. That distinction was checked before registering rather than after.

  AND THE SIXTH IS REFUTED, WHICH IS A CORRECTION OWED ABOUT THIS SEAT'S OWN PUBLISHED FIGURE. The
  registration said the baseline re-read with a node at Sigma = 0.03 would stay within 1.0 meV of
  30.56. It is 33.980256, a move of +3.422320. The published 30.5579 interpolated linearly across
  the whole 0-0.05 gap on a profile that is convex there.
  => That is the same defect class as r7935's ~2.3 meV interpolation systematic on 60's minimised
  column, now measured on THIS seat's side and larger. The arm existed to catch it, and every
  crossing reported here is read on the refined grid.

  UNREGISTERED, AND THE ONE THING THE THREE CONFIGURATIONS TOGETHER SAY THAT NO ONE OF THEM CAN:
  the joint move -3.7908 is SMALLER in magnitude than the sum of the two single moves -4.8235, by
  1.0327 meV. So n_s and omega_b are partly REDUNDANT channels here and not independent ones.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7939_cc66_the_lensing_gradients_banked_and_the_references_channel_test')
R7937 = os.path.join(BW, 'r7937_cc66_the_references_held_point_lensing_and_its_fixed_to_profile_split')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


G = json.load(io.open(os.path.join(R, 'gradients_for_60.json'), encoding='utf-8'))
C = json.load(io.open(os.path.join(R, 'channel_test.json'), encoding='utf-8'))
S37 = json.load(io.open(os.path.join(R7937, 'split_fixed_to_profile.json'), encoding='utf-8'))

print(__doc__)
print('=' * 100)

# ── A. 31(1) the gradients banked for 60 ────────────────────────────────────────────────────────
print('\nA  31(1): THE GRADIENTS BANKED FOR 60, WITH THEIR CONVERGENCE')
SUMS4 = ('0.00', '0.06', '0.15', '0.30')
PARAMS = tuple(G['parameters'])
same = all(G['dchi2_lens_dp_at_held_point'][s][p]
           == float(S37['per_sum'][s]['derivative'][p]['chi2_lens'])
           for s in SUMS4 for p in PARAMS)
arm('all 24 entries -- four sums by six parameters -- reproduce r7937\'s banked derivative at '
    '0.000e+00, so 31(1) is a COPY of a measurement that already existed and is not presented as a '
    'new one',
    same and len(PARAMS) == 6 and len(SUMS4) == 4,
    '%d entries, bit-identical' % (4 * len(PARAMS)))
worst = max((G['convergence_pct'][s][p], p, s) for s in SUMS4 for p in PARAMS)
arm('and every entry agrees with a HALVED-step re-measurement to within the registered 2 per cent, '
    'the worst being 0.8121 per cent at n_s and Sigma = 0.06 -- which is what this item adds, since '
    'a derivative owed to another seat should carry its own convergence',
    worst[0] < G['convergence_band_pct'] and abs(worst[0] - 0.8121) < 5e-05
    and worst[1] == 'ns' and worst[2] == '0.06',
    'worst %.4f per cent at %s, Sigma = %s' % worst)
arm('and both tables are present and labelled -- at the held point and at the midpoint of each '
    'fixed-to-profile move -- with the record naming the midpoint one as the table to prefer',
    'dchi2_lens_dp_at_held_point' in G and 'dchi2_lens_dp_at_midpoint_of_move' in G
    and '0.018883' in G['reading_note'] and '25.4978' in G['reading_note'],
    'both tables, %d entries each, and the reading note cites both closures'
    % (4 * len(PARAMS)))
scope('31(1) banks derivatives of THE REFERENCE\'s lensing term. It says nothing about the '
      'instrument\'s, and 60\'s tilt hypothesis is 60\'s to test in r7940 -- this supplies the '
      'counterpart r7938 could not compute, and adjudicates nothing.')

# ── B. 31(2) the registered band ────────────────────────────────────────────────────────────────
print('\nB  31(2): THE CHANNEL TEST, AGAINST WHAT WAS REGISTERED')
M = C['moves_meV']
arm('the four crossings on the refined grid are 33.9803 free, 31.2624 with n_s held, 31.8746 with '
    'omega_b held and 30.1895 with both held',
    abs(C['rows']['free']['crossing_meV'] - 33.9803) < 5e-05
    and abs(C['rows']['ns_held']['crossing_meV'] - 31.2624) < 5e-05
    and abs(C['rows']['wb_held']['crossing_meV'] - 31.8746) < 5e-05
    and abs(C['rows']['both_held']['crossing_meV'] - 30.1895) < 5e-05,
    '  '.join('%s %.4f' % (c, C['rows'][c]['crossing_meV']) for c in C['configs']))
arm('every held crossing moves DOWN, so the limit TIGHTENS and never loosens -- which is what '
    'pinning both channels below where the profile wants them must do',
    all(v < 0.0 for v in M.values()),
    '  '.join('%s %+.4f' % (k, M[k]) for k in ('ns_held', 'wb_held', 'both_held')))
arm('and each single-channel move is inside the registered 5 meV: n_s -2.7178 and omega_b -2.1057',
    abs(M['ns_held']) < C['band_meV'] and abs(M['wb_held']) < C['band_meV']
    and abs(M['ns_held'] + 2.7178) < 5e-05 and abs(M['wb_held'] + 2.1057) < 5e-05
    and abs(C['band_meV'] - 5.0) < 5e-04,
    'ns %+.4f, omega_b %+.4f of a %.1f meV band' % (M['ns_held'], M['wb_held'], C['band_meV']))
arm('and holding BOTH moves it at least as far as either alone, since freedom removed cannot be '
    'recovered -- -3.7908 against -2.7178 and -2.1057',
    abs(M['both_held']) >= abs(M['ns_held']) and abs(M['both_held']) >= abs(M['wb_held'])
    and abs(M['both_held'] + 3.7908) < 5e-05,
    'both %+.4f' % M['both_held'])
arm('THE ORDER\'S QUESTION, ANSWERED FROM ONE SIDE: the joint hold moves this crossing by only '
    '-3.7908 meV of a 5 meV band, so these channels barely carry the sum for the reference',
    abs(M['both_held']) < C['band_meV'],
    'joint %+.4f meV' % M['both_held'])
arm('and the machinery reproduces the bank at both ends -- 605.0005 at Sigma = 0 and 609.4346 '
    'against the banked 609.4347 at Sigma = 0.05 -- so these crossings are read on the same '
    '613-bin object the published figure came from',
    abs(C['rows']['free']['totals'][0] - 605.0005) < 1e-04
    and abs(C['rows']['free']['totals'][2] - 609.4346) < 1e-04,
    'mine %.4f and %.4f' % (C['rows']['free']['totals'][0], C['rows']['free']['totals'][2]))
arm('REFUTED, AND IT CORRECTS THIS SEAT\'S OWN PUBLISHED FIGURE: the baseline re-read with the '
    'Sigma = 0.03 node is 33.980256, not within 1.0 meV of 30.56 -- a move of +3.422320, because '
    'the published 30.5579 interpolated linearly across the whole 0-0.05 gap on a convex profile',
    abs(C['baseline_refined_meV'] - C['published_meV']) > 1.0
    and abs(C['baseline_refined_meV'] - 33.980256) < 5e-07
    and abs(C['node_effect_meV'] - 3.422320) < 5e-07
    and abs(C['published_meV'] - 30.5579) < 5e-05,
    'refined %.6f against published %.4f, move %+.6f meV'
    % (C['baseline_refined_meV'], C['published_meV'], C['node_effect_meV']))
scope('a limit read with a parameter HELD is a diagnostic of where the sum is absorbed, NOT a limit '
      'of record, and none of these four is reported as one. The held values are this seat\'s own '
      'fixed point, r7927\'s calibrated point.')

# ── C. 31(2) unregistered ───────────────────────────────────────────────────────────────────────
PROF = json.load(io.open(os.path.join(
    BW, 'r7853_cc66_the_repaired_transfer_and_the_like_for_like_reference', 'out5',
    'rd_camb_0.000.json'), encoding='utf-8'))
PROF40 = json.load(io.open(os.path.join(
    BW, 'r7853_cc66_the_repaired_transfer_and_the_like_for_like_reference', 'out5',
    'rd_camb_0.400.json'), encoding='utf-8'))
HELD = C['rows']['both_held']['held']
arm('the mechanism\'s own four numbers are read out of the records rather than quoted: the profile '
    'runs n_s 0.968117 to 0.976512 and omega_b 0.022498 to 0.022689, while the held point pins them '
    'at 0.964869470 and 0.022399917 -- BELOW even the lower end of each range, which is why holding '
    'costs more at every higher sum',
    abs(float(PROF['ns']) - 0.968117) < 5e-07 and abs(float(PROF40['ns']) - 0.976512) < 5e-07
    and abs(float(PROF['ombh2']) - 0.022498) < 5e-07
    and abs(float(PROF40['ombh2']) - 0.022689) < 5e-07
    and abs(float(HELD['ns']) - 0.964869470) < 5e-10
    and abs(float(HELD['ombh2']) - 0.022399917) < 5e-10
    and float(HELD['ns']) < float(PROF['ns'])
    and float(HELD['ombh2']) < float(PROF['ombh2']),
    'profile n_s %.6f-%.6f, omega_b %.6f-%.6f; held %.9f and %.9f'
    % (float(PROF['ns']), float(PROF40['ns']), float(PROF['ombh2']), float(PROF40['ombh2']),
       float(HELD['ns']), float(HELD['ombh2'])))
arm('and the grid the crossings are read on is the registered one -- Sigma = 0, 0.03, 0.05, 0.10 -- '
    'with the 0.03 node placed where the crossing falls, which is what put the published figure\'s '
    '+3.42 meV error in view',
    [float(v) for v in C['sums']] == [0.0, 0.03, 0.05, 0.10]
    and abs(C['sums'][1] - 0.03) < 5e-05 and abs(C['sums'][2] - 0.05) < 5e-05,
    'sums %s' % ', '.join('%.2f' % v for v in C['sums']))
arm('and the two closures the reading note cites are the measured ones: r7937 closed the '
    'Sigma-gain split to 0.018883 per cent at the midpoint against 25.4978 at the held point, and '
    'the gradients are banked at Sigma = 0.06 among the four sums',
    abs(float(S37['gain_change']['closure_mid_pct']['chi2_lens']) - 0.018883) < 5e-07
    and abs(float(S37['gain_change']['closure_pct']['chi2_lens']) - 25.4978) < 5e-05
    and abs(float(G['sums'][1]) - 0.06) < 5e-05,
    'midpoint %.6f per cent, held point %.4f per cent; second sum %.2f'
    % (float(S37['gain_change']['closure_mid_pct']['chi2_lens']),
       float(S37['gain_change']['closure_pct']['chi2_lens']), float(G['sums'][1])))

print('\nC  31(2) UNREGISTERED: THE TWO CHANNELS OVERLAP')
arm('the joint move -3.7908 is SMALLER in magnitude than the sum of the two single moves -4.8235, '
    'by 1.0327 meV, so n_s and omega_b are partly REDUNDANT channels here and not independent '
    'ones -- which no single configuration could have shown',
    abs(M['both_held']) < abs(C['single_sum_meV'])
    and abs(C['single_sum_meV'] + 4.8235) < 5e-05
    and abs(C['overlap_meV'] - 1.0327) < 5e-05,
    'joint %+.4f, sum of singles %+.4f, overlap %+.4f meV'
    % (M['both_held'], C['single_sum_meV'], C['overlap_meV']))
arm('and every configuration keeps its minimum at Sigma = 0, so the registration\'s declared '
    'condition for adding more sums never triggered and all four crossings are read above the same '
    'node',
    all(C['rows'][c]['min_at'] == 0.0 for c in C['configs']),
    '  '.join('%s %.3f' % (c, C['rows'][c]['min_at']) for c in C['configs']))
arm('and all 16 profiles are banked, four configurations by four sums, each with its own nfev and '
    'its held values recorded, so the run is auditable rather than summarised',
    all('%.3f' % s in C['rows'][c]['points'] for c in C['configs'] for s in C['sums'])
    and len(C['configs']) * len(C['sums']) == 16,
    '%d profiles' % (len(C['configs']) * len(C['sums'])))
scope('the crossings are read at Delta chi2 = 2.71 off each configuration\'s OWN minimum, which is '
      'r7903\'s ruled convention. A crossing on this profile is an envelope crossing and never a '
      'limit. 69 has ruled the 0.20 eV / 200 meV coincidence not ordered; nothing here revisits it.')

print('\n' + '=' * 100)
print('  ran %d arm(s): ok %d  FAIL %d' % (_ran[0], _ran[0] - len(_bad), len(_bad)))
if _bad:
    print('  FAILED: %s' % '; '.join(_bad))
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
