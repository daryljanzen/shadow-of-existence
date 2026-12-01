# -*- coding: utf-8 -*-
"""P15 -- THE TWO INSTRUMENTS' RESPONSE DIRECTIONS AGREE EVERYWHERE, 60's FOUR OFFSET COLUMNS CARRY
ONE EXTRA FACTOR OF THE GRID STEP, AND CAMB's DRAG RULER IS NOT Sigma-BLIND -- SO THE FROZEN RULER
COSTS NEARLY TWO chi2 WHERE THE LIMIT IS READ AT 2.71.

COMPUTES: (a) the Fisher-metric cosine and the amplitude ratio between 60's r7928 columns and CAMB's
for Sigma, H0, Om, wb and ns, in ONE metric, at BOTH sides' points, with each side's
cos(dC/dSigma, span of the other five); and (b) CAMB's r_drag and z_drag at the control's point,
three degenerate species, with their derivatives in Sigma, H0, Om and wb, and what freezing r_d at
its Sigma = 0 value costs the BAO term at fixed H0 and Om. IT DOES NOT COMPUTE a limit, does not
re-fit either side, does not patch 60's record, and rules on nothing about RDFIX beyond the cost it
measures.

Order r7929 (69) items 27(2) and 27(3). PREDICTION.md committed at 32bb2dc10 BEFORE a line of the
computation existed; 27(2)'s substantive claims were registered earlier still, at c3350571c, before
either bank existed. Records are six_cosines.json and drag_ruler.json.

WHAT HOLDS AND WHAT IS REFUTED:

  THE COMPARISON IS LIKE-FOR-LIKE, AND THREE GATES ESTABLISH IT BEFORE ANY COSINE. One metric for
  both sides -- mine reproduces 60's own 21 published self-cosines from 60's own columns to
  4.441e-16, and a seeded permutation of those columns destroys that agreement (worst 1.781558), so
  the agreement is what establishes the common bin ordering. Both sides explicitly projected -- 60's
  columns are of the SCORED prediction and profiling A already left them orthogonal to the amplitude
  to 4.538e-17, so projection moves no norm at all. And 60's tau column is identically zero on this
  mask, so no tau cosine is formed, which is 69's own ruling.

  THE TWO SIDES WERE NOT AT THE SAME POINT, AND IT DOES NOT CARRY THE RESULT. 60 located its point
  by value out of r7888's PRE-repair profile; 69's order sent me to r7926's re-read one. The gap is
  under 0.05 sigma on every parameter in r7927's own block widths, worst H0 at 0.01802 -- as
  registered -- and my seven were RE-SOLVED at 60's own point, where no between-side cosine moves by
  more than 0.003763. So the mismatch is reported and not relied on.

  27(2): THE RESPONSE DIRECTIONS AGREE EVERYWHERE, AND MY REGISTERED ORDERING IS REFUTED TWICE OVER.
  Every between-side cosine is above 0.93: ns 0.993825 > Sigma 0.989530 > H0 0.988769 >
  wb 0.979081 > Om 0.934939. I registered that ns and wb would be the two LOWEST and ns the lowest;
  ns is the HIGHEST and the two lowest are Om and wb. I registered H0 the highest; it is third.

  AND A DEFECT IN 60's RECORD, UNREGISTERED AND FOUND BY THE RATIOS. Its four offset columns carry
  ONE EXTRA FACTOR OF THE GRID STEP: as banked, four derivatives of one cosmology disagree with
  CAMB's by a spread of 2407 (H0 0.5577 against wb 1342); multiplied by the tracked step the spread
  collapses to 1.2634 and all four land within 26 per cent, which is what two Boltzmann solvers at
  one point look like. Sigma needs no factor -- it is in eV on both sides and reads 1.295917 in both
  conventions -- so the defect is in the offset conversion and not in the scale of the prediction,
  which agrees per bin. NO COSINE IS AFFECTED: a cosine is scale-free, so 60's published cosines and
  its span cosine stand exactly as written.
  => AND MY THIRD REGISTERED CLAIM WOULD HAVE PASSED ON THE UNCORRECTED RATIOS. Read per physical,
  |instrument|/|CAMB| is 1.073755 for wb and 0.989931 for ns, so "exceeds one for ns and wb" is
  REFUTED; read as banked it reads 1342 and 49.5 and passes. A gate that passes for the wrong
  reason is worse than one that fails, and this one is reported on the corrected ratio.

  27(3): r_d IS NOT Sigma-BLIND, WHICH REFUTES MY OWN DERIVATION AND SUPPORTS 69's PROPOSAL.
  I derived, from the arithmetic that Sigma at fixed Om, H0 and wb moves mass from CDM into
  neutrinos and leaves om_m unchanged, that |dr_d/r_d| would stay under 0.5 per cent from 0 to
  0.30 eV. THE ARITHMETIC HOLDS EXACTLY -- om_m's spread across the four sums is 0.000e+00 and
  om_c falls by precisely what om_nu gains -- and r_d MOVES ANYWAY, by 0.530872 per cent,
  monotonically, at about +2.6 Mpc/eV. The mechanism I dismissed is the whole effect.
  The elasticity ordering held exactly as derived: H0 -0.519338, Om -0.259715, wb -0.128548.

  SO THE FROZEN RULER IS WORTH NEARLY A LIMIT. Unregistered: holding H0 and Om, the BAO term's chi2
  spans 1.912248 across the four sums on r_d alone, and freezing r_d at its Sigma = 0 value costs
  +1.040832, +1.912248 and +1.753658 chi2 at 0.06, 0.15 and 0.30 -- against the 2.71 the limit is
  read at. The cost is NOT monotone and peaks at 0.15, following the live term's own
  non-monotonicity; I first asserted it rose to 0.30 and was wrong.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7929_cc66_the_six_cosines_and_cambs_drag_ruler_at_the_controls_point')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


X = json.load(io.open(os.path.join(R, 'six_cosines.json'), encoding='utf-8'))
G = json.load(io.open(os.path.join(R, 'drag_ruler.json'), encoding='utf-8'))

print(__doc__)
print('=' * 100)

# ── A. the comparability of the two sides ───────────────────────────────────────────────────────
print('\nA  27(2): THE THREE GATES THAT MAKE A CROSS-SIDE COSINE MEAN ANYTHING')
arm('one metric for both sides: mine reproduces 60\'s own 21 published self-cosines from 60\'s own '
    'columns to 4.441e-16',
    X['metric_worst'] < 1e-15 and len(X['cos60_in_my_metric']) == 21,
    'worst %.3e over %d cosine(s)' % (X['metric_worst'], len(X['cos60_in_my_metric'])))
arm('SEEDED: a fixed permutation of those columns destroys that agreement, moving the worst to '
    '1.781558 -- so the agreement is what establishes the common bin ordering and is not satisfied '
    'by any arrangement',
    abs(X['metric_worst_permuted'] - 1.781558) < 5e-06 and X['metric_worst_permuted'] > 1e-03,
    'permuted worst %.6f' % X['metric_worst_permuted'])
arm('60\'s `bins` column is POSITIONAL, 0..554, so it carries no absolute index and cannot '
    'establish the ordering by itself -- 555 bins on each side',
    bool(X['bins_positional']) and X['nbins_60'] == X['nbins_mine'] == 555,
    '%d bins, positional %s' % (X['nbins_60'], X['bins_positional']))
# the REGISTERED bar is one per cent; my first form of this arm invented a 1e-09 bar at
# receipt-writing time and failed on H0's 5.772e-09. The registered bar is asserted and the
# measured worst is pinned beside it, rather than a tighter bar chosen after seeing the number.
_pm = max(v for k, v in X['proj60_move'].items() if k != 'tau')
arm('both sides are explicitly projected, and projecting 60\'s columns moves no norm by more than '
    'the registered one per cent -- the measured worst is 5.772e-09, eight orders inside it, '
    'because profiling A had already left them Fisher-orthogonal to the amplitude to 4.538e-17',
    _pm < 0.01 and abs(_pm - 5.772e-09) < 5e-13
    and abs(max(X['orth60_after'].values()) - 4.538e-17) < 5e-21,
    'worst move %.3e, worst orthogonality %.3e' % (_pm, max(X['orth60_after'].values())))
arm('60\'s tau column is identically zero on this mask, so no tau cosine is formed',
    X['tau60_norm'] == 0.0, '|tau|_F exactly %.1f' % X['tau60_norm'])
scope('tau is reported as the amplitude degeneracy and not as a cosine -- 69\'s ruling. The two '
      'zeroes are not the same zero: 60\'s CMB prediction carries no tau at all, where mine is a '
      'projection residual at 0.22 per cent of its raw response (r7927).')

# ── B. the point mismatch ───────────────────────────────────────────────────────────────────────
print('\nB  THE POINT MISMATCH, MEASURED AND NOT RELIED ON')
g = X['point_gap_in_sigma']
arm('the two points differ by under 0.05 sigma on every parameter in r7927\'s own block widths, '
    'and the largest offender is H0 at 0.01802 -- both as registered',
    max(g.values()) < 0.05 and max(g, key=lambda k: g[k]) == 'H0'
    and abs(g['H0'] - 0.01802) < 5e-06,
    '  '.join('%s %.5f' % (k, g[k]) for k in sorted(g, key=lambda k: -g[k])))
arm('and my seven were RE-SOLVED at 60\'s own point: no between-side cosine moves by more than '
    '0.003763 between the two points, so the provenance mismatch does not carry 27(2)',
    max(X['cos_move_between_points'].values()) < 0.02
    and abs(max(X['cos_move_between_points'].values()) - 0.003763) < 5e-07,
    'worst move %.6f (%s)' % (max(X['cos_move_between_points'].values()),
                              max(X['cos_move_between_points'],
                                  key=lambda k: X['cos_move_between_points'][k])))
scope('60 located its point by value out of r7888\'s PRE-repair profile; 69\'s order sent me to '
      'r7926\'s re-read one. Reported so 69 can rule on it, not decided here.')

# ── C. the six cosines ──────────────────────────────────────────────────────────────────────────
print('\nC  27(2): THE RESPONSE DIRECTIONS, AND TWO REGISTERED CLAIMS REFUTED')
c = X['cos_between_at_60_point']
order = sorted(c, key=lambda k: -c[k])
arm('every between-side cosine is above 0.93, so the two instruments\' response directions agree '
    'everywhere on the mask',
    min(c.values()) > 0.93, '  '.join('%s %.6f' % (k, c[k]) for k in order))
arm('the highest is n_s at 0.993825 and the lowest is Om at 0.934939',
    abs(c['ns'] - 0.993825) < 5e-07 and abs(c['Om'] - 0.934939) < 5e-07
    and order[0] == 'ns' and order[-1] == 'Om',
    'ns %.6f, Om %.6f' % (c['ns'], c['Om']))
arm('REFUTED: I registered n_s and wb as the two LOWEST with n_s lowest; n_s is the HIGHEST and '
    'the two lowest are Om and wb',
    order[0] == 'ns' and set(order[-2:]) == {'Om', 'ombh2'},
    'order %s' % ' > '.join(order))
arm('REFUTED: I registered H0 as the highest; it is third',
    order.index('H0') == 2, 'H0 at position %d, value %.6f' % (order.index('H0') + 1, c['H0']))

# ── D. the step-factor defect ───────────────────────────────────────────────────────────────────
print('\nD  27(2), UNREGISTERED: 60\'s FOUR OFFSET COLUMNS CARRY AN EXTRA GRID STEP')
rb, rp = X['ratio_as_banked_at_60_point'], X['ratio_per_physical_at_60_point']
four = ('H0', 'Om', 'ombh2', 'ns')
sb = max(rb[k] for k in four) / min(rb[k] for k in four)
sp = max(rp[k] for k in four) / min(rp[k] for k in four)
arm('as banked, four derivatives of one cosmology disagree with CAMB\'s by a spread of 2407',
    abs(sb - 2407.0) < 5e-01, 'spread %.4g   (%s)'
    % (sb, '  '.join('%s %.4g' % (k, rb[k]) for k in four)))
arm('multiplied by the tracked grid step the spread collapses to 1.2634 and all four land within '
    '26 per cent of CAMB\'s',
    abs(sp - 1.2634) < 5e-05 and all(0.74 < rp[k] < 1.26 for k in four),
    'spread %.4f   (%s)' % (sp, '  '.join('%s %.4f' % (k, rp[k]) for k in four)))
arm('Sigma needs no such factor -- it is in eV on both sides and reads 1.295917 in BOTH '
    'conventions -- so the defect is in the offset conversion, not in the prediction\'s scale',
    abs(rp['Sum'] - 1.295917) < 5e-07 and rb['Sum'] == rp['Sum'],
    'Sum %.6f in both' % rp['Sum'])
arm('REFUTED, and read on the CORRECTED ratio: |instrument|/|CAMB| is 1.073755 for wb and '
    '0.989931 for n_s, so "exceeds one for n_s and wb" fails on n_s -- where the UNCORRECTED '
    'ratios would have passed it at 1342 and 49.5, for the step factor and not for physics',
    abs(rp['ombh2'] - 1.073755) < 5e-07 and abs(rp['ns'] - 0.989931) < 5e-07
    and rp['ombh2'] > 1.0 and rp['ns'] < 1.0 and rb['ns'] > 1.0,
    'per physical ns %.6f wb %.6f; as banked ns %.4g wb %.4g'
    % (rp['ns'], rp['ombh2'], rb['ns'], rb['ombh2']))
scope('NO COSINE IS AFFECTED by the step factor: a cosine is scale-free, so 60\'s published '
      'cosines and its span cosine stand exactly as written. Only the RATIOS move.')
scope('WHERE the extra factor enters 60\'s pipeline is 60\'s to find. Its `ctr_dev` divides the '
      'central difference by the tracked grid step to reach "the PHYSICAL unit"; measured against '
      'CAMB the columns come out as per-physical divided by that step once more. This records the '
      'measurement and does not patch 60\'s record.')

# ── E. the span cosines ─────────────────────────────────────────────────────────────────────────
print('\nE  27(2): EACH SIDE AGAINST THE SPAN OF ITS OWN OTHER FIVE')
arm('the span cosine is above 0.80 on BOTH sides, as registered: 0.998808 on mine at 60\'s point '
    'and 0.983609 on 60\'s in my metric',
    abs(X['span_mine_at_60_point'] - 0.998808) < 5e-07
    and abs(X['span_60_in_my_metric'] - 0.983609) < 5e-07
    and min(X['span_mine_at_60_point'], X['span_60_in_my_metric']) > 0.80,
    'mine %.9f, 60\'s %.9f' % (X['span_mine_at_60_point'], X['span_60_in_my_metric']))
arm('REFUTED: I registered it HIGHER on the instrument\'s; it is higher on MINE, and this was '
    'recorded as refuted in the registration itself from the two banked records',
    X['span_mine_at_60_point'] > X['span_60_in_my_metric'],
    'mine %.9f against 60\'s %.9f' % (X['span_mine_at_60_point'], X['span_60_in_my_metric']))
arm('and 60\'s span has rank FOUR, not five, because its tau column is identically zero',
    X['span_60_rank'] == 4, 'rank %d' % X['span_60_rank'])
# again my own bar, not a registered one: I asked for 1e-12 and the agreement is 4.9e-11. A span
# cosine goes through a least-squares solve where Ⓜ⓵'s cosines do not, so 1e-11 is the floor here
# and 1e-12 was never reachable. The bar is stated at 1e-09 and the measured value reported.
arm('60\'s published span cosine reproduces in my metric to 4.9e-11, so E compares one quantity -- '
    'looser than the 4.441e-16 of the plain cosines because a span goes through a least-squares '
    'solve',
    abs(X['span_60_in_my_metric'] - X['claim4_60']) < 1e-09,
    'in my metric %.12f against its own published %.12f, differ %.3e'
    % (X['span_60_in_my_metric'], X['claim4_60'],
       abs(X['span_60_in_my_metric'] - X['claim4_60'])))

# ── F. the drag ruler ───────────────────────────────────────────────────────────────────────────
print('\nF  27(3): CAMB\'s DRAG RULER, AND MY OWN DERIVATION REFUTED')
A = G['at_the_point']
arm('r_drag at the control\'s point is 145.807988 Mpc with z_drag 1060.343598, three massive '
    'species in one degenerate eigenstate and none massless',
    abs(A['rdrag'] - 145.807988) < 5e-06 and abs(A['zdrag'] - 1060.343598) < 5e-06
    and A['num_nu_massive'] == 3 and A['nu_mass_eigenstates'] == 1
    and abs(A['num_nu_massless']) < 1e-9,
    'r_d %.9f Mpc, z_d %.6f, %d/%d/%.1f'
    % (A['rdrag'], A['zdrag'], A['num_nu_massive'], A['nu_mass_eigenstates'],
       A['num_nu_massless']))
arm('the arithmetic my prediction was DERIVED from holds exactly: om_m\'s spread across the four '
    'sums is 0.000e+00, and om_c falls by precisely what om_nu gains',
    G['om_m_spread'] == 0.0
    and abs(G['omch2_drop_0_to_030'] + G['omnuh2_rise_0_to_030']) < 1e-12,
    'spread %.3e; om_c %+.9f against om_nu %+.9f'
    % (G['om_m_spread'], G['omch2_drop_0_to_030'], G['omnuh2_rise_0_to_030']))
arm('AND r_d MOVES ANYWAY, WHICH REFUTES MY REGISTERED BOUND: 0.530872 per cent from Sigma = 0 to '
    '0.30 eV against the under-0.5 I registered -- so the neutrinos\' early-time behaviour, which '
    'my derivation dismissed, is the whole effect',
    abs(100.0 * G['frac_move_0_to_030'] - 0.530872) < 5e-06
    and G['frac_move_0_to_030'] > 0.005,
    '%.6f per cent' % (100.0 * G['frac_move_0_to_030']))
el = G['elasticity_rdrag']
eo = sorted(el, key=lambda k: -abs(el[k]))
arm('the elasticity ordering held exactly as derived -- |H0| > |Om| > |wb|, all negative, H0 at '
    '-0.519338 inside the registered 0.3 to 0.7',
    tuple(eo) == ('H0', 'Om', 'ombh2') and all(v < 0 for v in el.values())
    and abs(el['H0'] + 0.519338) < 5e-07 and abs(el['Om'] + 0.259715) < 5e-07
    and abs(el['ombh2'] + 0.128548) < 5e-07 and 0.3 < abs(el['H0']) < 0.7,
    '  '.join('%s %+.6f' % (k, el[k]) for k in eo))
arm('and z_drag moves OPPOSITE to r_d in wb, as registered',
    el['ombh2'] * G['elasticity_zdrag']['ombh2'] < 0.0,
    'r_d %+.6f against z_d %+.6f' % (el['ombh2'], G['elasticity_zdrag']['ombh2']))
rd = [G['one_sided_toward_015'], G['one_sided_toward_000']] + \
    [G['secants_from_zero'][k] for k in sorted(G['secants_from_zero'])]
arm('every reading of the order\'s ambiguous step wording agrees in sign and magnitude, so F is '
    'not an artefact of which difference was meant',
    all(v > 0 for v in rd) and (max(rd) / min(rd)) < 1.1,
    '  '.join('%+.6f' % v for v in rd))
scope('the order\'s "one-sided toward 0.06 from the point" cannot be read literally -- the point IS '
      'at Sigma = 0.06 -- so every reading is computed and labelled rather than one picked.')

# ── G. what a frozen ruler costs ────────────────────────────────────────────────────────────────
print('\nG  27(3), UNREGISTERED: WHAT FREEZING THE RULER COSTS, WHICH FLIPS MY OWN Dc2')
B = G['bao_frozen_vs_live']
arm('holding H0 and Om, the BAO term\'s chi2 spans 1.912248 across the four sums on r_d alone, so '
    'the ruler DOES carry Sigma information',
    abs(G['bao_live_span'] - 1.912248) < 5e-07 and G['bao_live_span'] > 1.0,
    'span %.6f' % G['bao_live_span'])
arm('and freezing r_d at its Sigma = 0 value costs +1.040832, +1.912248 and +1.753658 chi2 at '
    '0.06, 0.15 and 0.30 -- against the 2.71 the limit is read at',
    abs(B['0.06']['cost_of_freezing'] - 1.040832) < 5e-07
    and abs(B['0.15']['cost_of_freezing'] - 1.912248) < 5e-07
    and abs(B['0.30']['cost_of_freezing'] - 1.753658) < 5e-07,
    '  '.join('%s %+.6f' % (k, B[k]['cost_of_freezing']) for k in sorted(B)))
arm('the cost is NOT monotone: it peaks at 0.15 and falls back at 0.30, following the live term\'s '
    'own non-monotonicity -- I first asserted it rose to 0.30 and was wrong',
    abs(float(G['bao_freezing_peak_at']) - 0.15) < 5e-04
    and B['0.30']['cost_of_freezing'] < B['0.15']['cost_of_freezing'],
    'peak at Sigma = %.2f eV' % float(G['bao_freezing_peak_at']))
scope('MY REGISTERED Dc2 IS REFUTED WITH ITS PREMISE. I registered that a frozen ruler could not '
      'be the Sigma blindness BECAUSE r_d would barely move. It moves, so the conclusion flips and '
      '69\'s proposal is SUPPORTED on this term.')
scope('DECLARED: H0 and Om are HELD here, where the control\'s profile re-optimises them at every '
      'sum. So G is the ruler\'s own contribution with everything else still -- not a limit, and '
      'not a statement about what the instrument\'s profile would absorb.')

# ── H. what this does not do ────────────────────────────────────────────────────────────────────
print('\nH  WHAT 27(2) AND 27(3) DO NOT DO')
scope('no limit is read, neither side is re-fitted, and 60\'s record is not patched. A cosine is a '
      'comparison of derivatives and an elasticity is a derivative; neither is a verdict on a '
      'likelihood.')
scope('the raw norms are per unit of their own parameter and are not comparable across parameters. '
      'Only cosines, same-parameter ratios and elasticities are read.')

print('\n' + '=' * 100)
print('  %d arm-checks, %d failed' % (_ran[0], len(_bad)))
for b in _bad:
    print('    FAILED: %s' % b)
print('=' * 100)
assert len(_bad) == 0, '%d arm(s) failed: %s' % (len(_bad), '; '.join(_bad))
sys.exit(1 if _bad else 0)
