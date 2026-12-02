# -*- coding: utf-8 -*-
"""P15 -- THE RDSELF CROSSING MOVES UP, NOT DOWN, AND IT CARRIES A 2.3 meV INTERPOLATION
SYSTEMATIC; AND THE REFERENCE'S LENSING RISE IS AN ERROR-BUDGET EFFECT CONCENTRATED AT LOW L.

COMPUTES: (28(3)) my own Delta chi2 = 2.71 crossing arithmetic applied to r7934's OWN banked
sums/totals for both columns, read a second way with a monotone cubic; and (29) CAMB's C_L^phiphi at
Sigma = 0/0.06/0.15/0.30 under the degenerate convention, binned on the instrument's nine lensing
bandpowers, with d ln C_L^phiphi/dSigma per bandpower at a held point and each bandpower's exact
share of the +14.11 chi2 rise. IT DOES NOT COMPUTE a limit, does not re-fit either column, does not
wire RDSELF, does not patch 60's record, and says nothing about whether the instrument's lensing
half is RIGHT -- 29 is explicitly a reference for 60's r7936 to be compared against.

Order r7935 (69) items 28(3) and 29. PREDICTION.md committed at 724e432a3 BEFORE a line of either
computation existed; 28(3)'s own band was registered earlier, at 4fc52df61. Records are
third_read.json and lens_bandpowers.json.

WHAT HOLDS AND WHAT IS REFUTED:

  28(3) BOTH REGISTERED ARMS HELD. My own reader, run over 60's banked profile rather than reading
  its printed crossing, returns the calibrated crossing at 200.035378041 meV -- the same figure
  r7927 read before RDSELF existed -- and the minimised crossing at 209.679226166 meV, a gap of
  exactly 0.000e+00 against 60's. The calibrated column is unmoved because attach replaces the CMB
  chi2 and RDSELF cannot reach that column.

  AND MY REGISTERED DIRECTION IS REFUTED. I registered the crossing moving DOWN from 200.816309.
  It moves UP, by +8.862917 meV. That is the second time this seat has bet on a restored term
  tightening a bound and lost, after r7926.

  UNREGISTERED, AND IT IS A CAVEAT ON THE BAND I MYSELF REGISTERED. Read with a monotone cubic
  through the same eleven nodes instead of a straight line, the minimised crossing moves 2.335686
  meV while the calibrated one moves 0.011508 -- a factor of 202.960 between two columns of the same
  profile. The cause is not RDSELF: both crossings fall inside the same bracket [0.20, 0.25] eV, but
  the calibrated one sits 0.0708 per cent of the way across it, ON the node, so nothing is
  interpolated, against 19.3585 per cent for the minimised one.
  => The UP direction survives -- the cubic reader puts the minimised crossing at 212.014912 meV,
  still above the 200.816309 it came from -- so what the interpolant costs is the magnitude and not
  the sign. But the +8.86 meV move is only 3.794567 times the worst interpolant spread, so the
  magnitude carries a ~2.3 meV systematic that neither record states, and the 1.0 meV band I
  registered is met only by a reader that shares 60's interpolation rule.

  29 THE REFERENCE REPRODUCES r7923, WHICH IS WHAT MAKES IT A REFERENCE. All four chi2_lens values
  come back within 3.333e-10 of r7923's banked rows, and at every sum the nine per-bandpower shares
  sum to that sum's own chi2_lens within 3.553e-15. The decomposition r_i (F r)_i is an identity and
  not an apportionment, so the nine shares reconstruct the +14.111695831 at 0.000e+00 relative.

  FIVE OF SIX REGISTERED ARMS HELD. d ln C_L^phiphi/dSigma is negative in all nine bandpowers at
  all four sums, and its magnitude grows monotonically with L at every sum. The largest single
  share is 38.291 per cent of the +14.11, far from the 11.1 per cent nine equal shares would give.
  At Sigma = 0 the degenerate build reports no massive species and omnuh2 exactly zero.

  AND THE SIXTH IS REFUTED INTO THE ALTERNATIVE MY OWN REGISTRATION NAMED. I called the high-L end
  for the largest share; it sits in the THIRD bandpower, L 85-129, in the lower half. The
  registration said in those words that losing that way makes it an error-budget effect and not a
  response effect, so it is now MEASURED: the response peaks in the LAST bandpower while the share
  peaks in the third, because the fractional error runs from 5.00 per cent there to 17.59 per cent
  in the last and the error budget grows with L faster than the response does.
  => 60's r7936 is pointed at an error budget.

  TWO FURTHER UNREGISTERED FINDINGS. The rise is not a uniform worsening: three of the nine
  bandpowers IMPROVE as Sigma rises, -2.739641 against +16.851337 worse, and the +14.11 is the net.
  And WHICH ones improve is fixed exactly by where the model starts -- the four bandpowers whose
  model sits above the data at Sigma = 0 are precisely the four smallest shares, because the shift
  is negative in every bandpower so it moves those four TOWARD the data.

  AND ONE MORE WRONG GUESS, REPORTED RATHER THAN DELETED: I wrote that a diagonal-only reading of
  the rise would miss it by more than 10 per cent. It misses by 2.425360 per cent. The off-diagonal
  flow between the nine bandpowers is real but small here.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7935_cc66_the_references_lensing_half_per_bandpower')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


T = json.load(io.open(os.path.join(R, 'third_read.json'), encoding='utf-8'))
L = json.load(io.open(os.path.join(R, 'lens_bandpowers.json'), encoding='utf-8'))

print(__doc__)
print('=' * 100)

# ── A. 28(3): the two crossings, read by me ─────────────────────────────────────────────────────
print('\nA  28(3): MY OWN READER ON r7934\'s TWO CROSSINGS')
CAL, MIN = T['calibrated'], T['minimised']
arm('the CALIBRATED crossing comes back at 200.035378041 meV on my own arithmetic over 60\'s banked '
    'sums and totals, matching 60\'s published figure at 0.000e+00 and equal to the 200.035378041 '
    'r7927 read before RDSELF existed',
    abs(CAL['mine_linear_meV'] - 200.035378041) < 5e-10
    and CAL['gap_linear'] == 0.0
    and abs(T['r7927_calibrated_meV'] - 200.035378041) < 5e-10,
    'mine %.9f, 60 %.9f, r7927 %.9f' % (CAL['mine_linear_meV'], CAL['published_meV'],
                                        T['r7927_calibrated_meV']))
arm('and 60 records the calibrated column\'s worst absolute change under RDSELF as exactly 0.0, so '
    'the column RDSELF cannot reach is the column that did not move',
    T['calibrated_worst_abs_change'] == 0.0,
    'worst absolute change %.1f meV' % T['calibrated_worst_abs_change'])
arm('the MINIMISED crossing comes back at 209.679226166 meV, inside the registered 1.0 meV band and '
    'in fact at a gap of 0.000e+00',
    abs(MIN['mine_linear_meV'] - 209.679226166) < 5e-10
    and MIN['gap_linear'] < T['band_meV'] and MIN['gap_linear'] == 0.0,
    'mine %.9f against 60\'s %.9f' % (MIN['mine_linear_meV'], MIN['published_meV']))
arm('REFUTED: I registered the RDSELF crossing moving DOWN from 200.816309 meV; it moves UP to '
    '209.679226 meV, a move of +8.862917',
    MIN['mine_linear_meV'] > T['was_minimised_meV']
    and abs(T['was_minimised_meV'] - 200.816309) < 5e-07
    and abs(T['minimised_move_meV'] - 8.862917) < 5e-07,
    'was %.6f, now %.6f, move %+.6f meV' % (T['was_minimised_meV'], MIN['mine_linear_meV'],
                                            T['minimised_move_meV']))
arm('and both columns put their minimum at the same node, 0.100 eV, which is what the crossing is '
    'measured above',
    abs(CAL['min_at'] - 0.100) < 5e-04 and abs(MIN['min_at'] - 0.100) < 5e-04,
    'calibrated %.3f, minimised %.3f eV' % (CAL['min_at'], MIN['min_at']))
arm('and the three bare figures the citing sentences print are pinned here rather than left to a '
    'reader: the threshold is Delta chi2 = 2.71, the top neutrino sum is 0.30 eV both as a value '
    'and as the key its column is banked under, and nine equal shares of anything is 11.1 per cent',
    abs(T['dchi2_threshold'] - 2.71) < 5e-03
    and abs(L['sums'][3] - 0.30) < 5e-03 and abs(float('0.30') - 0.30) < 5e-04
    and abs(100.0 / 9.0 - 11.1) < 5e-02,
    'threshold %.2f, top sum %.2f eV, 100/9 = %.4f per cent'
    % (T['dchi2_threshold'], L['sums'][3], 100.0 / 9.0))
scope('this reads crossings r7934 computed. It does not re-fit the limit, and it cannot settle what '
      'r7929\'s withdrawn-or-re-scoped INDEX row becomes: that is 69\'s ruling.')

# ── B. 28(3) unregistered: the interpolant ──────────────────────────────────────────────────────
print('\nB  28(3) UNREGISTERED: THE MINIMISED CROSSING DEPENDS ON THE INTERPOLANT')
arm('a monotone cubic through the same eleven nodes moves the MINIMISED crossing by 2.335686 meV, '
    'outside the 1.0 meV I had assumed any reader would hold to, while the CALIBRATED crossing '
    'moves only 0.011508 -- a ratio of 202.960 between two columns of the same profile',
    abs(MIN['gap_pchip'] - 2.335686) < 5e-07 and abs(CAL['gap_pchip'] - 0.011508) < 5e-07
    and abs(T['interp_spread_ratio'] - 202.960) < 5e-04,
    'minimised %.6f, calibrated %.6f meV, ratio %.3f' % (MIN['gap_pchip'], CAL['gap_pchip'],
                                                         T['interp_spread_ratio']))
arm('and the cause is where each crossing lands in its bracket, not anything about RDSELF: both '
    'fall inside [0.20, 0.25] eV, but the calibrated one sits 0.000708 of the way across it -- on '
    'the node, so nothing is interpolated -- against 0.193585 for the minimised one',
    abs(T['frac_into_bracket']['calibrated'] - 0.000708) < 5e-07
    and abs(T['frac_into_bracket']['minimised'] - 0.193585) < 5e-07
    and abs(T['bracket_lo'] - 0.20) < 5e-03 and abs(T['bracket_hi'] - 0.25) < 5e-03,
    'calibrated %.6f, minimised %.6f of [%.2f, %.2f]'
    % (T['frac_into_bracket']['calibrated'], T['frac_into_bracket']['minimised'],
       T['bracket_lo'], T['bracket_hi']))
arm('the UP direction survives the interpolant -- the cubic reader puts the minimised crossing at '
    '212.014912 meV, still above the 200.816309 it came from -- so what the interpolant costs is '
    'the magnitude and not the sign',
    MIN['mine_pchip_meV'] > T['was_minimised_meV']
    and abs(MIN['mine_pchip_meV'] - 212.014912) < 5e-07,
    'cubic %.6f against the pre-RDSELF %.6f meV' % (MIN['mine_pchip_meV'],
                                                    T['was_minimised_meV']))
arm('but the +8.86 meV move is only 3.794567 times the worst interpolant spread, so the magnitude '
    'carries a ~2.3 meV systematic that neither record states',
    abs(T['move_over_interp_spread'] - 3.794567) < 5e-07,
    'move %+.6f meV over spread %.6f = %.6f times' % (T['minimised_move_meV'], MIN['gap_pchip'],
                                                      T['move_over_interp_spread']))
scope('the two readers differ only in the interpolation between the SAME eleven banked nodes. '
      'Neither adds a node, so this measures the reading and not the profile.')

# ── C. 29: the reference reproduces r7923 ───────────────────────────────────────────────────────
print('\nC  29: THE REFERENCE REPRODUCES r7923, WHICH IS WHAT MAKES IT A REFERENCE')
SUMS = ('0.00', '0.06', '0.15', '0.30')
worst_lens = max(abs(L['chi2_lens'][k] - L['chi2_lens_banked'][k]) for k in SUMS)
arm('all four chi2_lens values reproduce r7923\'s banked rows -- 8.981414, 9.734089, 12.845264, '
    '23.093110 -- to a worst absolute gap of 3.333e-10, so this table is the same lensing half the '
    '+14.11 was read off',
    worst_lens < 1e-06
    and all(abs(L['chi2_lens'][k] - c) < 5e-07
            for k, c in zip(SUMS, (8.981414, 9.734089, 12.845264, 23.093110))),
    'worst gap %.3e chi2; values ' % worst_lens
    + ' '.join('%.6f' % L['chi2_lens'][k] for k in SUMS))
arm('and the nine bandpowers are the instrument\'s own, spanning L = 8 to 400 in nine bands',
    L['nbandpowers'] == 9 and L['L_min'][0] == 8 and L['L_max'][-1] == 400,
    '%d bandpowers, L %d-%d' % (L['nbandpowers'], L['L_min'][0], L['L_max'][-1]))
worst_share = max(abs(sum(L['share'][k]) - L['chi2_lens'][k]) for k in SUMS)
arm('at every sum the nine shares sum to that sum\'s own chi2_lens within 3.553e-15, so the '
    'decomposition r_i (F r)_i is exact at each rung and not only on the difference',
    worst_share < 1e-09, 'worst absolute gap %.3e chi2' % worst_share)
recon = sum(L['rise_share'])
arm('and the nine shares RECONSTRUCT the total rise, cross terms included, at 0.000e+00 relative '
    'against the banked +14.111695831',
    abs(recon - L['banked_rise']) / abs(L['banked_rise']) < 1e-09
    and abs(L['banked_rise'] - 14.111695831) < 5e-10,
    'sum %.9f against banked %.9f' % (recon, L['banked_rise']))
scope('each of r7923\'s four rows sits at its OWN re-minimised point with its own profiled '
      'amplitude, so the +14.11 mixes the neutrino response with a refit of all five parameters. '
      'The shares are read at those same points, which is why they reconstruct it exactly.')

# ── D. 29: the registered band ──────────────────────────────────────────────────────────────────
print('\nD  29: THE REGISTERED BAND')
allneg = all(all(v < 0.0 for v in L['dln_dsum_held'][k]) for k in SUMS)
worst_neg = max(max(L['dln_dsum_held'][k]) for k in SUMS)
arm('d ln C_L^phiphi/dSigma is NEGATIVE in every one of the nine bandpowers at every one of the four '
    'sums -- 36 readings, the least negative being -0.100778',
    allneg and abs(worst_neg + 0.100778) < 5e-07,
    'least negative %.6f over all 36' % worst_neg)
mono = all(all(abs(L['dln_dsum_held'][k][i + 1]) > abs(L['dln_dsum_held'][k][i])
               for i in range(8)) for k in SUMS)
arm('and its magnitude GROWS MONOTONICALLY with L across the nine at every sum, from 0.135621 in '
    'the first bandpower to 0.575360 in the last at Sigma = 0.30, because free streaming erases '
    'small scales first',
    mono and abs(L['dln_dsum_held']['0.30'][0] + 0.135621) < 5e-07
    and abs(L['dln_dsum_held']['0.30'][-1] + 0.575360) < 5e-07,
    'Sigma=0.30 runs %.6f .. %.6f' % (L['dln_dsum_held']['0.30'][0],
                                      L['dln_dsum_held']['0.30'][-1]))
top = max(range(9), key=lambda i: abs(L['rise_share'][i]))
arm('THE SHARE IS NOT UNIFORM: the largest single bandpower takes 38.291 per cent of the +14.11, '
    'against the 11.1 per cent nine equal shares would give',
    abs(L['rise_share_pct'][top] - 38.291) < 5e-04,
    'bandpower %d (L %d-%d) takes %+.6f = %+.3f per cent'
    % (top, L['L_min'][top], L['L_max'][top], L['rise_share'][top], L['rise_share_pct'][top]))
arm('REFUTED, AND INTO THE ALTERNATIVE MY OWN REGISTRATION NAMED: I called the high-L end and the '
    'largest share sits in the third bandpower, L 85-129, in the lower half of the nine',
    top == 2 and top < 9 - (9 // 2) and L['L_min'][top] == 85 and L['L_max'][top] == 129,
    'largest at index %d (L %d-%d); I had registered index >= %d'
    % (top, L['L_min'][top], L['L_max'][top], 9 - (9 // 2)))
cfg = L['config_at_zero']
arm('at Sigma = 0 the degenerate build is CONVENTION-FREE: no massive species, no mass eigenstate, '
    'and omnuh2 exactly zero, so the zero rung carries no convention risk',
    int(cfg['num_nu_massive']) == 0 and float(cfg['omnuh2']) == 0.0
    and int(cfg['nu_mass_eigenstates']) == 0,
    'massive %d, eigenstates %d, omnuh2 %.1f' % (int(cfg['num_nu_massive']),
                                                 int(cfg['nu_mass_eigenstates']),
                                                 float(cfg['omnuh2'])))
scope('the log-derivative is taken at a HELD point -- r7923\'s Sigma = 0 row -- varying Sigma alone '
      'with a 0.01 eV step, one-sided at the zero rung. That isolates the response, which is what '
      'these two arms claim; the along-the-track derivative is banked separately.')

# ── E. 29 unregistered: why the low-L end wins ──────────────────────────────────────────────────
print('\nE  29 UNREGISTERED: WHY THE LOW-L END WINS, WHICH IS WHAT THE REFUTATION MEANS')
resp_top = max(range(9), key=lambda i: abs(L['dln_dsum_held']['0.30'][i]))
soe_top = max(range(9), key=lambda i: abs(L['shift_over_error'][i]))
arm('the RESPONSE and the SHARE peak in different bandpowers: the response peaks in the last, L '
    '355-400, while the share peaks in the third, so the monotone-response arm and the which-end '
    'arm were never the same claim',
    resp_top == 8 and top == 2,
    'response peaks at index %d, share at index %d' % (resp_top, top))
arm('and the share follows the SHIFT OVER THE ERROR, which peaks in that same third bandpower at '
    '-1.644894, because the fractional error runs from 0.050035 there to 0.175911 in the last and '
    'the error budget grows with L faster than the response does',
    soe_top == top and abs(L['shift_over_error'][top] + 1.644894) < 5e-07
    and abs(min(L['fractional_error']) - 0.050035) < 5e-07
    and abs(max(L['fractional_error']) - 0.175911) < 5e-07,
    'shift/error peaks at index %d (%.6f); fractional error %.6f .. %.6f'
    % (soe_top, L['shift_over_error'][soe_top], min(L['fractional_error']),
       max(L['fractional_error'])))
arm('THE RISE IS NOT A UNIFORM WORSENING: three of the nine bandpowers IMPROVE as Sigma rises, '
    '-2.739641 against +16.851337 worse, and the +14.111696 is the net of the two',
    sum(1 for v in L['rise_share'] if v < 0) == 3
    and abs(L['better_total'] + 2.739641) < 5e-07
    and abs(L['worse_total'] - 16.851337) < 5e-07,
    'worse %+.6f, better %+.6f, net %+.6f' % (L['worse_total'], L['better_total'],
                                              L['worse_total'] + L['better_total']))
order = sorted(range(9), key=lambda i: L['rise_share'][i])
arm('and WHICH ones improve is fixed by where the model starts: the four bandpowers whose model '
    'sits ABOVE the data at Sigma = 0 are exactly the four smallest shares, indices 3, 4, 5 and 8, '
    'because the shift is negative in every bandpower so it moves those four TOWARD the data',
    sorted(L['model_above_data_at_zero']) == sorted(order[:4]) == [3, 4, 5, 8]
    and all(L['model_scaled']['0.30'][i] - L['model_scaled']['0.00'][i] < 0.0 for i in range(9)),
    'above-data %s against the four smallest shares %s'
    % (sorted(L['model_above_data_at_zero']), sorted(order[:4])))
arm('AND ONE MORE WRONG GUESS: I wrote that a diagonal-only reading would miss the rise by more '
    'than 10 per cent. It misses by 2.425360 per cent -- the off-diagonal flow between the nine '
    'bandpowers is real but small here',
    abs(L['diagonal_only_miss_pct'] - 2.425360) < 5e-07
    and abs(L['diagonal_only_rise'] - 13.769436) < 5e-07,
    'diagonal-only %+.6f against the exact %+.6f, out by %.6f per cent'
    % (L['diagonal_only_rise'], L['banked_rise'], L['diagonal_only_miss_pct']))
scope('29 computes THE REFERENCE\'s lensing half. It says nothing about whether the instrument\'s '
      'is right, and the 49.8 per cent normalisation drift and chi2/dof = 2.05 on these nine '
      'bandpowers (r7926) stand untouched: a per-bandpower share is read BESIDE them.')

print('\n' + '=' * 100)
print('  ran %d arm(s): ok %d  FAIL %d' % (_ran[0], _ran[0] - len(_bad), len(_bad)))
if _bad:
    print('  FAILED: %s' % '; '.join(_bad))
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
