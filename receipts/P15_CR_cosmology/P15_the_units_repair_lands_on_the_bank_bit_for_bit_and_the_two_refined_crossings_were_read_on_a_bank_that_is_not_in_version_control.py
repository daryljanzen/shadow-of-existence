# -*- coding: utf-8 -*-
"""P15 -- THE UNITS REPAIR LANDS ON THE BANK BIT-FOR-BIT, AND THE TWO REFINED CROSSINGS WERE READ ON
A BANK THAT IS NOT IN VERSION CONTROL.

COMPUTES: the series Model3.binned expands, evaluated at a unit step in each of the four grid
directions and both signs, for both arms, against the banked neighbouring spectrum rebuilt from the
.npz files directly, on two banks and on two states of the module -- HEAD and a git worktree at the
repair commit's parent; the same evaluation against BOTH candidate coefficient forms, undivided and
divided by 1/(2 STEP) and 1/STEP^2, so the form in force is decided by arithmetic; the Delta chi^2 =
2.71 upcrossing of node 60's two refined columns by an independently written reader, under the rule
of record and under a shape-preserving interpolant; a file-by-file census of the CMB and lensing
banks r7954's refine.py actually read against the committed rung banks, with the generator config
key sets; and node 60's own objective re-evaluated at its banked optima on both banks.
IT DOES NOT COMPUTE the reference's 33.98 meV crossing, which stays 69's r7939 ruling, builds no
Fisher and no condition number, re-reads none of node 60's held columns, and does not import or
invoke corpus/check_model_units.py anywhere.

Order r7955 (69) item 39. PREDICTION.md committed ALONE at 8dfd7c177 and pushed before a line of
the computation existed. Record is units_and_crossings.json, with the committed-bank re-closure in
reclose_committed.json beside it.

WHAT THE INDEPENDENT READ OF THE REPAIR FOUND:

  THE LANDING IS AN IDENTITY AND CLOSES LIKE ONE. After the repair, binned at a unit step in any
  direction returns the bank's own neighbouring spectrum to a worst relative l2 of 1.0635e-16 over
  32 (arm, direction, sign) cases on two banks -- round-off, against the 1e-12 registered in
  advance. The registered bound was set at 1e-12 precisely because an identity that closed only to
  "good agreement" would have meant "lands on" was the wrong description of the repair.

  AND THE DEFECT IS IDENTIFIED, NOT MERELY MEASURED. Rebuilding both candidate series from the bank
  by hand, the repaired module reproduces the UNDIVIDED series bit-for-bit -- distance exactly zero
  -- and the pre-repair module reproduces the DIVIDED series bit-for-bit, each far from the other.
  So the whole of the miss is those two divisors and nothing else. Reporting only that the
  pre-repair module missed would have restated node 60's own account of it; this decides the form
  in force from the numbers, two-sidedly.

  THE MISS WAS LARGE AND PER-PARAMETER, WHICH IS WHY NO COSINE TEST COULD HAVE SEEN IT. Before the
  repair the relative l2 miss runs 1.46464e-02 in H0, 6.06454e+00 in Omega_m, 1.20024e+01 in n_s
  and 1.21221e+02 in omega_b -- a factor of 8276 across four directions whose steps span 2500. One
  positive rescaling per parameter leaves every cosine invariant, so the class was invisible to the
  tests that were being run.

  AND THE LANDING IS A PROPERTY OF THE SERIES, NOT OF ONE GRID: it holds on the rung bank the two
  crossings are read on, worst relative l2 1.0174e-16, as well as on the bank PREDICTION.md named.

WHAT READING THE TWO CROSSINGS FOUND, AND THE THREE THINGS THAT AGREEMENT DOES NOT COVER:

  BOTH CROSSINGS LAND INSIDE THE BANDS REGISTERED BEFORE THE READ, and they do so exactly:
  131.919927 meV calibrated inside 131.42-132.42, and 114.099579 minimised inside 113.60-114.60,
  each agreeing with node 60 to 0.000e+00 meV. The gap is 17.820347 meV inside the registered
  17.0-18.6, and the calibrated crossing is 3.882282 times the reference's 33.98 meV.
  => BUT EXACT AGREEMENT IS WEAKER EVIDENCE THAN IT LOOKS, AND IS REPORTED AS SUCH. My reader
  implements the same RULE of record -- 2.71 above the grid minimum, first upcrossing, linear in
  Sum -- so reproducing the number tests the extraction's arithmetic and not the choice of rule.
  Three separate things therefore had to be measured on their own.

  ONE: THE CHI-SQUARED ITSELF. Node 60's objective re-evaluated at its own banked optima reproduces
  its totals to 2.1119e-04, and the Delta the crossing actually reads to 1.2874e-04, moving the
  crossing by 3.843e-04 meV. The minimised column reproduces BIT-EXACTLY, which localises the
  residual to the calibrated ruler that column attaches rather than to the series or the reader.
  This does not establish that the banked point is a minimum, and does not pretend to: a closed
  envelope is a lower envelope over the basins reached, which is node 60's own stated limitation.

  TWO: THE RULE. Read with a shape-preserving interpolant through the same nodes, the crossing moves
  +0.085145 meV calibrated and +0.112731 minimised -- nonzero, and nearly thirty times smaller than
  the 3.1522 meV refinement shift r7954 built a module to measure.

  THREE, AND THIS IS THE FINDING THE ORDER DID NOT ASK FOR: THE BANK THE CROSSINGS WERE READ ON IS
  NOT IN VERSION CONTROL. r7954's refine.py sets POL_DIR and PPGRID to r7884_60's _legs/pol_full and
  _legs/pp_full, and computations/beyond_the_wall/*/_legs/ is matched by .gitignore; git ls-files
  reports 0 tracked files under either. Nor are they copies of the committed rung banks: 20 of 64
  CMB files and 10 of 32 lensing files differ, and they are exactly the POSITIVE-SUM nodes, which
  are exactly the nodes Model3.base splines the sum direction over. The deviation is zero at S000
  and rises to 2.9278e-02 in Dl at S060.
  => AND RE-CLOSING THE SAME ENVELOPE ON THE COMMITTED BANK MOVES BOTH CROSSINGS, measurably and in
  the same direction: 125.189376 meV calibrated against 131.919926679, and 109.916460 against
  114.099579438 -- shifts of -6.730551 and -4.183120 meV. Both TIGHTEN, because the committed
  bank's chi-squared is higher at every node above the minimum. The worst of the two is more than
  twice r7954's own worst refinement shift of 3.1522 meV, so the provenance of this input is worth
  more than the refinement that module was built to measure, and about a third of the order's 20
  meV stop rule.
  => AND THE DIRECTION OF THE DIFFERENCE MATTERS. The read copy's generator config is a strict
  SUPERSET of the committed one's -- it carries LMAXNU, NQ, NUCA, NUHIER, NUPARTS, NUPERT, NUSHOFF
  and QMAXNU, and the committed copy carries no key it lacks. So the uncommitted files are the NEWER
  generation, not stale ones, and the remedy is to commit them rather than to re-run on what is
  committed.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7955_cc66_the_units_repair_read_independently_and_the_two_repaired_crossings')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


J = json.load(io.open(os.path.join(R, 'units_and_crossings.json'), encoding='utf-8'))
ID, TS = J['identity'], J['two_sided']
RD, CEN = J['reader'], J['census']
REP = J['reevaluated']
AFTER = [v for v in ID['after'].values() if 'blocked' not in v]
BEFORE = [v for v in ID['before'].values() if 'blocked' not in v]

print(__doc__)
print('=' * 100)

# -- A. the identity, read independently of 60's gate ---------------------------------------------
print('\nA  39 (1): THE SERIES AT A UNIT STEP, AGAINST THE BANK ITSELF')
scope('the target is rebuilt from the banked .npz files by probe_identity.py; '
      'corpus/check_model_units.py is neither imported nor invoked anywhere in this revision, '
      'because a second run of 60\'s own gate would not be the independent read 69 asked for')
scope('the identity is exact only where Sum = 0 is a node of BOTH the operator grid and the bank\'s '
      'own sum nodes, which the probe asserts rather than assumes: at a non-node sum it would be '
      'an interpolation and "lands on" would be the wrong word')

_w_l2 = max(r['rel_l2'] for v in AFTER for r in v['rows'])
_w_mx = max(r['rel_max'] for v in AFTER for r in v['rows'])
_ncase = sum(len(v['rows']) for v in AFTER)
arm('after the repair, binned at v = +-1 returns the banked neighbouring spectrum to a worst '
    'relative l2 of 1.0635e-16 over 32 cases on two banks -- round-off, against the 1e-12 '
    'registered in advance, and NONZERO, so this is a measured residual and not a comparison of '
    'a value with itself',
    _ncase == 32 and 0.0 < _w_l2 and abs(_w_l2 - 1.0635e-16) < 5e-21 and _w_l2 < 1e-12,
    '%d cases, worst rel_l2 %.6e' % (_ncase, _w_l2))
arm('and worst-bin rather than l2 it closes to 9.8701e-15, still four orders inside the registered '
    'bound',
    abs(_w_mx - 9.8701e-15) < 5e-19 and _w_mx < 1e-12,
    '%.6e' % _w_mx)
_rung = [v for k, v in sorted(ID['after'].items()) if k == 'rung' and 'blocked' not in v]
arm('and the landing is a property of the series and not of one grid: on the RUNG bank the two '
    'crossings are read on it closes to 1.0174e-16',
    len(_rung) == 1
    and abs(max(r['rel_l2'] for r in _rung[0]['rows']) - 1.0174e-16) < 5e-21,
    '%.6e on %s' % (max(r['rel_l2'] for r in _rung[0]['rows']),
                    os.path.basename(_rung[0]['bank'])))

print('\nB  39 (1): THE MISS BEFORE THE REPAIR, IDENTIFIED AND NOT ONLY MEASURED')
if not BEFORE:
    arm('the pre-repair module could not be run, so this half is NOT EVALUABLE as registered',
        False, J.get('before_blocked', 'blocked'))
else:
    PD = J['before_per_direction']
    #: each literal is carried to six significant figures and each tolerance is half the last
    #: printed digit of ITS OWN literal, which is why they differ by four orders between H0 and
    #: omega_b -- the quantities themselves do
    for _k, _lit, _tol in (('H0', 1.46464e-02, 5e-08), ('OM', 6.06454e+00, 5e-06),
                           ('NS', 1.20024e+01, 5e-05), ('WB', 1.21221e+02, 5e-04)):
        arm('before the repair the relative l2 miss in %s is %s, and it is above the 1e-3 '
            'registered' % (_k, repr(_lit)),
            abs(PD[_k] - _lit) < _tol and PD[_k] > 1e-3,
            '%.6e' % PD[_k])
    arm('so the miss is PER-PARAMETER and not one global factor: the four directions span a factor '
        'of 8276 where their steps span 2500, which is what 1/STEP with one step per parameter '
        'predicts and what no cosine test could have seen, a cosine being invariant under a '
        'positive rescaling of either vector',
        abs(J['before_spread'] - 8276.0) < 0.5 and J['before_spread'] > 10.0
        and abs(max(BEFORE[0]['step'].values()) / min(BEFORE[0]['step'].values())
                - 2500.0) < 0.5,
        '%.6f against a step spread of %.1f'
        % (J['before_spread'],
           max(BEFORE[0]['step'].values()) / min(BEFORE[0]['step'].values())))
    arm('and the form in force is decided by ARITHMETIC, two-sidedly: the repaired module is '
        'exactly 0 from the undivided series and the pre-repair module exactly 0 from the divided '
        'one, each at least 1.3474e-02 from the other, with the identity itself closing to '
        '1.0635e-16',
        TS['after_vs_undivided'] == 0.0 and TS['before_vs_divided'] == 0.0
        and abs(min(TS['after_vs_divided'], TS['before_vs_undivided']) - 1.3474e-02) < 5e-07
        and min(TS['after_vs_divided'], TS['before_vs_undivided']) > 1e-3
        and abs(TS['identity_rel_l2'] - 1.0635e-16) < 5e-21
        and abs(J['refinement_shift_meV'] - 3.1522) < 5e-05,
        'after %.1e / %.6e, before %.1e / %.6e'
        % (TS['after_vs_undivided'], TS['after_vs_divided'],
           TS['before_vs_divided'], TS['before_vs_undivided']))
    scope('the two cross-distances are normalised on different scales -- each is ||got - series|| '
          'divided by ||series|| -- so the one against the larger divided series tends to 1 while '
          'the one against the banked point reaches 1.21221e+02; the bit-exact zeros are what '
          'identify the form and the cross-distances only have to be far from zero')

# -- C. the two crossings, by a reader written here -----------------------------------------------
print('\nC  39 (2): THE TWO REFINED CROSSINGS, AGAINST BANDS REGISTERED BEFORE THE READ')
#: ** EACH LITERAL SITS IN ITS OWN COMPARISON, not in a loop over a table. **  A pin whose
#:   literal reaches the comparison through a loop variable is invisible to a reader -- and to
#:   check_figures_pinned, which parses the source and substitutes named constants but cannot
#:   follow a tuple unpacking.  The gate caught exactly that here, and it was right to.
#: the threshold the row prints: read out of the record, not restated here, so a change to the
#: envelope's own DCHI2 would redden this receipt rather than pass silently
arm('the upcrossing is read at the 2.71 of record, taken from the envelope module itself',
    abs(J['dchi2'] - 2.71) < 5e-05, '%.9f' % J['dchi2'])
_CAL = RD['calibrated']['linear_meV']
arm('the calibrated crossing reads 131.919927 meV, inside the registered band 131.42-132.42',
    abs(_CAL - 131.919927) < 5e-07 and 131.42 <= _CAL <= 132.42,
    '%.9f meV' % _CAL)
_MIN = RD['minimised']['linear_meV']
arm('the minimised crossing reads 114.099579 meV, inside the registered band 113.60-114.60',
    abs(_MIN - 114.099579) < 5e-07 and 113.60 <= _MIN <= 114.60,
    '%.9f meV' % _MIN)
arm('the gap is 17.820347 meV, inside the registered 17.0-18.6, with the calibrated crossing above '
    'the minimised one -- minimising a nuisance over a range can only lower the chi-squared at '
    'every Sum, so it can only move a crossing down',
    abs(J['gap_meV'] - 17.820347) < 5e-07 and 17.0 <= J['gap_meV'] <= 18.6
    and RD['calibrated']['linear_meV'] > RD['minimised']['linear_meV'],
    '%.9f meV' % J['gap_meV'])
arm('and the calibrated crossing is 3.882282 times the reference 33.98 meV, inside the registered '
    '3.5-4.3',
    abs(J['ratio_to_reference'] - 3.882282) < 5e-07 and 3.5 <= J['ratio_to_reference'] <= 4.3,
    '%.9f' % J['ratio_to_reference'])
scope('33.98 meV is 69\'s r7939 ruling and is NOT re-read here: the ratio is a ratio of two numbers '
      'of record, one of them another seat\'s')
arm('BUT THE AGREEMENT WITH 60 IS EXACT, TO 0.000e+00 meV ON BOTH COLUMNS, AND THAT IS WEAKER '
    'EVIDENCE THAN IT LOOKS: this reader implements the same RULE of record, so what it confirms '
    'is the extraction\'s arithmetic and not the choice of rule',
    RD['calibrated']['agree_meV'] == 0.0 and RD['minimised']['agree_meV'] == 0.0,
    'calibrated %.3e, minimised %.3e meV'
    % (RD['calibrated']['agree_meV'], RD['minimised']['agree_meV']))

print('\nD  39 (2): THE THREE THINGS THAT AGREEMENT DOES NOT COVER')
arm('ONE, the chi-squared itself: 60\'s objective re-evaluated at its own banked optima reproduces '
    'its totals to 2.1119e-04 and the Delta the crossing reads to 1.2874e-04, which moves the '
    'crossing by 3.843e-04 meV',
    abs(REP['calibrated']['max_abs_gap'] - 2.1119e-04) < 5e-09
    and abs(REP['calibrated']['max_abs_delta_gap'] - 1.2874e-04) < 5e-09
    and abs(REP['calibrated']['crossing_shift_meV'] - 3.843e-04) < 5e-08,
    'chi2 %.6e, delta %.6e, crossing %+.6e meV'
    % (REP['calibrated']['max_abs_gap'], REP['calibrated']['max_abs_delta_gap'],
       REP['calibrated']['crossing_shift_meV']))
arm('and the minimised column reproduces BIT-EXACTLY, which localises that residual to the '
    'calibrated ruler the other column attaches rather than to the series or the reader',
    REP['minimised']['max_abs_gap'] == 0.0 and REP['calibrated']['max_abs_gap'] > 0.0
    and J['reproduced_bit_exactly'] == ['minimised'],
    'minimised %.1e against calibrated %.6e'
    % (REP['minimised']['max_abs_gap'], REP['calibrated']['max_abs_gap']))
scope('this does not establish that either banked point is a minimum, and does not pretend to: a '
      'closed envelope is a lower envelope over the basins reached, which is 60\'s own stated '
      'limitation, and re-evaluating at its argmin cannot widen it; the re-evaluation sits ABOVE '
      'the banked total at every node, so it contradicts no banked value')
_rule = max(abs(v) for v in J['rule_shift_meV'].values())
arm('TWO, the rule: read with a shape-preserving interpolant through the same nodes the crossing '
    'moves +0.085145 meV calibrated and +0.112731 minimised -- nonzero, and far smaller '
    'than the 3.1522 meV refinement shift r7954 built a module to measure',
    abs(J['rule_shift_meV']['calibrated'] - 0.085145) < 5e-07
    and abs(J['rule_shift_meV']['minimised'] - 0.112731) < 5e-07
    and _rule > 0.0 and _rule < 3.1522,
    'calibrated %+.6f, minimised %+.6f meV' % (J['rule_shift_meV']['calibrated'],
                                               J['rule_shift_meV']['minimised']))
arm('THREE, and this is the finding the order did not ask for: the CMB bank r7954\'s refine.py '
    'actually read is gitignored and has 0 tracked files, and 20 of its 64 files differ from the '
    'committed rung bank -- exactly the POSITIVE-SUM nodes, which are exactly the nodes '
    'Model3.base splines the sum direction over',
    CEN['cmb']['used_is_gitignored'] and CEN['cmb']['used_tracked_files'] == 0
    and CEN['cmb']['n_differ'] == 20 and CEN['cmb']['n_same'] == 44
    and all('_S0' in n for n in CEN['cmb']['differ'])
    and not any('_S000' in n for n in CEN['cmb']['differ']),
    '%d differ of %d, %d tracked; %s'
    % (CEN['cmb']['n_differ'], CEN['cmb']['n_differ'] + CEN['cmb']['n_same'],
       CEN['cmb']['used_tracked_files'], ', '.join(CEN['cmb']['differ'][:3]) + ', ...'))
arm('and the lensing bank it read is the same story, 10 of 32',
    CEN['lensing']['used_is_gitignored'] and CEN['lensing']['used_tracked_files'] == 0
    and CEN['lensing']['n_differ'] == 10 and CEN['lensing']['n_same'] == 22,
    '%d differ of %d, %d tracked'
    % (CEN['lensing']['n_differ'], CEN['lensing']['n_differ'] + CEN['lensing']['n_same'],
       CEN['lensing']['used_tracked_files']))
_dev = CEN['cmb_Dl_rel_deviation']
_worst = max(v for v in _dev.values() if v is not None)
arm('the deviation is zero at S000 -- which is not among the differing files at all -- and rises '
    'with the sum to 2.9278e-02 in Dl at S060, which is where a changed massive-neutrino treatment '
    'would put it',
    abs(_worst - 2.9278e-02) < 5e-07 and max(_dev, key=lambda k: _dev[k] or 0.0).count('S060') == 1,
    'worst %.6e at %s' % (_worst, max(_dev, key=lambda k: _dev[k] or 0.0)))
arm('AND THE DIRECTION OF THE DIFFERENCE DECIDES THE REMEDY: the read copy\'s generator config is a '
    'strict SUPERSET of the committed one\'s, carrying 8 further keys and none fewer, so the '
    'uncommitted files are the NEWER generation and the remedy is to commit them rather than to '
    're-run on what is committed',
    len(CEN['cmb']['config_only_in_used']) == 8
    and CEN['cmb']['config_only_in_committed'] == []
    and 'NUHIER' in CEN['cmb']['config_only_in_used'],
    'only in the read copy: %s; only in the committed one: %s'
    % (', '.join(CEN['cmb']['config_only_in_used']),
       ', '.join(CEN['cmb']['config_only_in_committed']) or 'none'))

print('\nE  39 (2): AND WHAT THE UNCOMMITTED BANK COSTS, MEASURED AND NOT ESTIMATED')
scope('this is the only part of the row that re-runs the minimisation: the SAME envelope through '
      '60\'s own closed_envelope, on 60\'s own refined 15-node grid, with the same deterministic '
      'cold starts, against the committed rung bank -- so the only thing that differs between the '
      'two numbers is which bytes the bank held')
_RC = os.path.join(R, 'reclose_committed.json')
if not os.path.isfile(_RC):
    arm('the committed-bank re-closure is NOT EVALUABLE: reclose_committed.json is absent, so the '
        'bank systematic is reported as unmeasured rather than estimated',
        False, 'absent')
else:
    RC = json.load(io.open(_RC, encoding='utf-8'))['columns']
    #: the columns pinned below, named so the last arm can refuse an unpinned one
    PINNED = ['calibrated', 'minimised']
    if 'calibrated' not in RC or RC['calibrated'].get('crossing_meV') is None:
        arm('the calibrated column did not reach its crossing on the committed bank, so its shift '
            'is NOT EVALUABLE', False, 'absent from the record')
    else:
        _cx, _cs = RC['calibrated']['crossing_meV'], RC['calibrated']['shift_meV']
        arm('on the COMMITTED bank the calibrated crossing is 125.189376 meV, a shift of '
            '-6.730551 meV against the number read on the uncommitted one',
            abs(_cx - 125.189376) < 5e-07 and abs(_cs - (-6.730551)) < 5e-07,
            '%.9f meV, shift %+.9f' % (_cx, _cs))
    if 'minimised' not in RC or RC['minimised'].get('crossing_meV') is None:
        arm('the minimised column did not reach its crossing on the committed bank, so its shift '
            'is NOT EVALUABLE', False, 'absent from the record')
    else:
        _bx, _bs = RC['minimised']['crossing_meV'], RC['minimised']['shift_meV']
        arm('on the COMMITTED bank the minimised crossing is 109.916460 meV, a shift of -4.183120 '
            'meV against the number read on the uncommitted one -- the committed bank\'s '
            'chi-squared is HIGHER at every node above the minimum, so it tightens the crossing',
            abs(_bx - 109.916460) < 5e-07 and abs(_bs - (-4.183120)) < 5e-07,
            '%.9f meV, shift %+.9f' % (_bx, _bs))
    arm('and every column the record carries is pinned above, so a column added later cannot ride '
        'in unchecked',
        sorted(c for c in RC if RC[c].get('crossing_meV') is not None) == sorted(PINNED),
        'record carries %s; pinned %s'
        % (', '.join(sorted(RC)) or 'none', ', '.join(sorted(PINNED))))
    arm('and the comparison is like-for-like rather than two different experiments: the same '
        '15-node grid, the same minimum node, no dips above it on either bank, and the same '
        'reader. The PASS COUNTS differ -- 3 against 60\'s 6 on the calibrated column -- because '
        'cross-seeding closes a different surface in a different number of passes; what makes '
        'both readings sound is that each ENDED on a pass that improved no node, not that they '
        'took the same route',
        all(RC[c]['min_at'] == 0.03 and not RC[c]['dips'] and len(RC[c]['sums']) == 15
            for c in RC if RC[c].get('crossing_meV') is not None)
        and RC['calibrated']['passes'] == 3 and RC['minimised']['passes'] == 1,
        '; '.join('%s min_at %s, %d pass(es), %d dip(s), %d nodes'
                  % (c, RC[c]['min_at'], RC[c]['passes'], len(RC[c]['dips']), len(RC[c]['sums']))
                  for c in sorted(RC)))
    #: ** THE DIRECTION IS EXPLAINED, NOT JUST OBSERVED. **  A crossing moves DOWN when the
    #:   profile rises faster out of its minimum, so the quantity that decides it is each bank's
    #:   own Delta chi^2 and not the raw total, which a constant offset would also lift.
    ST = J['committed_bank_steeper']
    arm('and both columns tighten FOR A REASON THAT IS CHECKED: from the same minimum node, the '
        'committed bank rises faster in Delta chi-squared at every one of the 13 nodes above it, '
        'on both columns, by at least 0.0340 -- which is what moves a 2.71 crossing down',
        all(ST[c]['all_steeper'] and ST[c]['same_min_node'] and ST[c]['nodes_above_min'] == 13
            for c in ST) and len(ST) == 2
        and abs(min(ST[c]['worst_gap'] for c in ST) - 0.0340) < 5e-05,
        '; '.join('%s %d node(s), worst margin %+.4f' % (c, ST[c]['nodes_above_min'],
                                                         ST[c]['worst_gap'])
                  for c in sorted(ST)))
    _worst = max(abs(RC[c]['shift_meV']) for c in RC if RC[c].get('shift_meV') is not None)
    arm('AND THE PROVENANCE IS WORTH MORE THAN THE REFINEMENT r7954 BUILT A MODULE FOR: the worst '
        'bank shift is larger than the 3.1522 meV worst refinement shift, and far larger than the '
        'rule systematic',
        abs(_worst - 6.730551) < 5e-07 and _worst > 3.1522
        and _worst > max(abs(v) for v in J['rule_shift_meV'].values())
        and all(RC[c]['shift_meV'] < 0.0 for c in RC
                if RC[c].get('shift_meV') is not None),
        'worst bank shift %.6f meV against refinement 3.1522 and rule %.6f; both columns TIGHTEN'
        % (_worst, max(abs(v) for v in J['rule_shift_meV'].values())))

print('\n' + '=' * 100)
print('  %d arm-check(s), %d failed' % (_ran[0], len(_bad)))
for _n in _bad:
    print('    FAILED: %s' % _n)
assert len(_bad) == 0, 'receipt arms failed: %s' % '; '.join(_bad)
sys.exit(1 if _bad else 0)
