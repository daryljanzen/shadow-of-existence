# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE FROZEN LENSING DIRECTION IS PER-CENT WRONG PER BANDPOWER AND A FOUR-THOUSANDTH OF A
`chi2` IN THE SCORE — SO THE HELD-PARAMETER CHANNEL IS REAL AND THERE IS NOTHING TO REPAIR.

COMPUTES: nothing physical, and it pins no model parameter.  What is RE-DERIVED here, from TRACKED
bank bytes alone, is the two lensing response directions themselves -- the carried one at `Sigma=0`
and the re-solved one at `Sigma=0.30` -- and their ratio; everything else is identities over four
committed records and one parse tree.
⛭ ** IT READS ONLY TRACKED BYTES. **  The computation it checks reads an assembled, gitignored
grid; this receipt reads the THREE TRACKED BANKS the assembly is made of, and its re-derivation
reproducing the record bit for bit IS the proof that the assembly carried those bytes.
** IT PINS AS RESULTS: ** that the carried tilt direction is built from offsets at `mnu = 0.0` and
the re-solved one from offsets at `mnu = 0.30` at the SAME offset values, so the difference is the
sum; that per bandpower the tilt direction departs by `1.767705` to `11.760819` per cent on the
`lcdm` arm and `1.762315` to `11.466461` on the `cr` arm once the one bandpower where the carried
direction CHANGES SIGN is set aside, and that the departure is larger at the small scales than at
the large on both arms; that the lensing `chi2` gradient at the `Sigma = 0.30` profile point moves
by only `+0.017293` in the tilt and `+0.021811` in `omega_b`, which over the displacement the refit
makes is `+0.000254` and `+0.000007` of `chi2` against the `7.427400` the absorption costs --
`3.418041e-05` and `9.902454e-07` of the registered bars; that holding the tilt at the fixed point
tightens the calibrated crossing from `200.035378` to `144.931066` meV and holding `omega_b` to
`163.766637`, while holding BOTH gives `127.676595` -- more than either alone and LESS than their
sum, so the two channels overlap and neither is a clean coordinate; and that the midpoint split
closes the lensing change to `0.156862` per cent where a first-order split at the fixed point did
not close at all.
⛔ ** AND ONE REGISTERED CALL FAILED AND IS ITSELF A RESULT: ** that the eight re-solved points
share the carried sum nodes' primordial factor.  They carry SIX factors, because that factor is
`(4/9) A_s k_p^(1 - ns)` and the tilt offsets are the files that move `ns` -- forbidden by the
definition rather than absent by accident, and `model6._units` already takes its base factor from
the sum nodes for this reason.
⛔ ** AND TWO ERRATA ON `r7938` ARE PINNED HERE, BOTH PROVED FROM ITS OWN BANKED NUMBERS: ** that
its entire `omega_b` column is the model's refusal differenced against itself, which its banked
curvature `7.999999995659024e+14` identifies exactly as `800 * (1e12 - c0)`; and that re-read at
its own locus with a step chosen per direction, only `H0` and `tau` reproduce, while `n_s`, `Omega_m`
and `omega_b` move -- so its ORDERING stands in its first three places, its last two SWAP, and its
magnitudes are not results.
⚠ ** AND WHAT IS NOT CLAIMED: ** no repair, and none is needed by the bar that was registered; the
held crossings do NOT reach the reference's band, `127.676595` against `30.56` to `54.00` meV, so
the two channels carry part of the gap and not all of it; no call is made on `omega_b`'s ratio or on
any sign; and the question of whether the banked tilt response should carry the primordial
amplitude's own `ns` dependence at all is ROUTED and not settled.

    python3 <this file>
"""
import ast
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
BANK = os.path.join(BW, 'bank')
R7846 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
R7938 = glob.glob(os.path.join(BW, 'r7938_60_*'))[0]
R7940 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]

NUFD = 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only'
NUHI = 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier'
OFF30 = NUHI + '_off030'
ARMS_2 = ('lcdm', 'cr')
#: the `chi2` the absorption costs, as `69` states it in the order `r7938` was issued on
ABSORPTION = 7.4274

ARMS, FAILS, READ = [], [], []


def arm(name, ok, got=None):
    ARMS.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def rd(path):
    """read one file and REMEMBER it, so `Ⓣ⓵` can assert every read was of tracked bytes"""
    READ.append(os.path.relpath(path, ROOT))
    return io.open(path, encoding='utf-8').read()


def rj(path):
    return json.loads(rd(path))


def bp(bank, arm_, tag):
    return np.asarray(rj(os.path.join(BANK, bank, '%s_%s.json' % (arm_, tag)))['bandpowers'],
                      float)


def sw(bank, arm_, tag):
    return rj(os.path.join(BANK, bank, '%s_%s.json' % (arm_, tag)))


# ══ the records ═════════════════════════════════════════════════════════════════════════════════
FC = rj(os.path.join(R7940, 'frozen_check.json'))
CT = rj(os.path.join(R7940, 'channel_test.json'))
L34 = rj(os.path.join(R7934, 'limit_rdself.json'))
SB34 = rj(os.path.join(R7934, 'split_by_ruler.json'))
S38 = rj(os.path.join(R7938, 'split_by_parameter.json'))

print(__doc__)
print('=' * 104)

print('\n  Ⓐ  THE TWO DIRECTIONS, RE-DERIVED FROM THE TRACKED BANKS')
print('  ' + '-' * 102)
#: ⛭ the carried offsets and the zero node live in the TRACKED `nufd_only` bank and the `S030`
#:   node in the TRACKED `nuhier` bank -- the two halves `limits_nuhier.py` assembles.  The
#:   computation read the ASSEMBLY; this re-derivation reproducing it bit for bit is what says the
#:   assembly carried these bytes, and it needs no read of the gitignored farm.
reproduced = {}
for a in ARMS_2:
    b0, b30 = bp(NUFD, a, 'S000'), bp(NUHI, a, 'S030')
    for d in ('NS', 'WB'):
        gf = (bp(NUFD, a, d + 'p') - bp(NUFD, a, d + 'm')) / 2.0 / b0
        gr = (bp(OFF30, a, d + 'p030') - bp(OFF30, a, d + 'm030')) / 2.0 / b30
        row = FC['ratio']['%s_%s' % (a, d)]
        reproduced['%s_%s' % (a, d)] = (
            float(np.max(np.abs(gf - np.asarray(row['pp_g_carried'], float)))),
            float(np.max(np.abs(gr - np.asarray(row['pp_g_resolved'], float)))))
arm('Ⓐ⓵ the CARRIED direction re-derived from the tracked `nufd_only` bank reproduces the record '
    'BIT FOR BIT, all four arm-direction pairs',
    max(v[0] for v in reproduced.values()) == 0.0,
    'worst max|diff| %.3e' % max(v[0] for v in reproduced.values()))
arm('Ⓐ⓶ and the RE-SOLVED direction re-derived from the tracked `off030` bank over the tracked '
    '`nuhier` `S030` node reproduces it bit for bit too',
    max(v[1] for v in reproduced.values()) == 0.0,
    'worst max|diff| %.3e' % max(v[1] for v in reproduced.values()))
arm('Ⓐ⓷ ⇒ so the assembled grid the computation read carried the TRACKED banks` bytes in these '
    'twelve files, which is the claim its header makes',
    max(max(v) for v in reproduced.values()) == 0.0, '12 files, 2 arms, 2 directions')

print('\n  Ⓕ  THE FROZEN APPROXIMATION, LOCATED IN THE BYTES')
print('  ' + '-' * 102)
mz = [float(sw(NUFD, a, d + s)['mnu']) for a in ARMS_2 for d in ('NS', 'WB') for s in ('p', 'm')]
mt = [float(sw(OFF30, a, d + s + '030')['mnu'])
      for a in ARMS_2 for d in ('NS', 'WB') for s in ('p', 'm')]
arm('Ⓕ⓵ every CARRIED offset the response is built from records `mnu = 0.0`, and every RE-SOLVED '
    'one records `mnu = 0.30`',
    max(abs(v) for v in mz) == 0.0 and max(abs(v - 0.30) for v in mt) < 1e-12,
    'carried %s, re-solved %s' % (sorted(set(mz)), sorted(set(mt))))
KEY = {'NS': 'NS', 'WB': 'WBH2'}
worst_off = 0.0
for a in ARMS_2:
    for d in ('NS', 'WB'):
        for s in ('p', 'm'):
            c = float(sw(NUFD, a, d + s)['switches'][KEY[d]])
            n = float(sw(OFF30, a, d + s + '030')['switches'][KEY[d]])
            worst_off = max(worst_off, abs(c - n))
arm('Ⓕ⓶ and each re-solved point sits at the SAME offset value as the carried point it replaces, '
    'so the only thing that differs between the two directions is the SUM',
    worst_off == 0.0, 'worst offset difference %.3e' % worst_off)

tree = ast.parse(rd(os.path.join(R7846, 'model6.py')))
over, dividing = 0, 0
for node in ast.walk(tree):
    if not isinstance(node, ast.Assign):
        continue
    t = node.targets[0]
    if not (isinstance(t, ast.Subscript) and isinstance(t.value, ast.Attribute)
            and t.value.attr in ('pp_g', 'pp_h')):
        continue
    if 'b0' not in {n.id for n in ast.walk(node.value) if isinstance(n, ast.Name)}:
        continue
    over += 1
    for sub in ast.walk(node.value):
        if isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Div) \
                and any(isinstance(n, ast.Name) and n.id == 'b0' for n in ast.walk(sub.right)):
            dividing += 1
            break
arm('Ⓕ⓷ `model6` forms 4 of 4 `pp_g`/`pp_h` assignments over `b0 = g[\'S000\']`, 2 of them '
    'DIVIDING by it, so the responses are referred to the ZERO node and carried to every sum',
    (over, dividing) == (4, 2), 'over b0 %d, dividing %d' % (over, dividing))

print('\n  Ⓓ  THE DEPARTURE, AND THE SIGN CHANGE THAT CONDITIONS IT')
print('  ' + '-' * 102)
for a in ARMS_2:
    r = FC['ratio']['%s_NS' % a]
    g_c = np.asarray(r['pp_g_carried'], float)
    s_ = np.sign(g_c)
    idx = [i for i in range(1, len(g_c)) if s_[i] != s_[i - 1]]
    arm('Ⓓ⓵%s the carried tilt direction CHANGES SIGN exactly once inside the band on the %s arm, '
        'at the seventh bandpower' % ('ab'[ARMS_2.index(a)], a),
        idx == [6], 'crossings at %s' % idx)
    arm('Ⓓ⓶%s and the record`s own conditioning control agrees' % 'ab'[ARMS_2.index(a)],
        FC['sign_crossing'][a]['index'] == [6] and FC['sign_crossing'][a]['dropped'] == [6],
        'index %s' % FC['sign_crossing'][a]['index'])
arm('Ⓓ⓷ the departure is LARGER at the small scales than at the large on BOTH arms, which is what '
    'a `k`-dependent suppression against a `k`-re-weighting predicts',
    all(FC['ratio']['%s_NS' % a]['last_departure_pct']
        > FC['ratio']['%s_NS' % a]['first_departure_pct'] for a in ARMS_2),
    '; '.join('%s %.6f %% against %.6f %%'
              % (a, FC['ratio']['%s_NS' % a]['first_departure_pct'],
                 FC['ratio']['%s_NS' % a]['last_departure_pct']) for a in ARMS_2))

print('\n  Ⓖ  THE BAR, AND THAT IT IS NOT REACHED')
print('  ' + '-' * 102)
#: ⛔ the two bars are not pasted: they are `ABSORPTION` over the displacement the refit makes,
#:   and that displacement is read from `r7934`'s calibrated column, whose two records must agree
x_fix = [float(v) for v in L34['calibrated']['x_at_node']['0.06']]
x_top = [float(v) for v in L34['calibrated']['x_at_node']['0.3']]
row30 = [float(v) for v in SB34['rows']['0.3']['point']]
arm('Ⓖ⓵ the two landed records name ONE `Sigma = 0.30` profile point, so the gradient is read at '
    'one locus and not across two',
    max(abs(a - b) for a, b in zip(row30, x_top)) == 0.0,
    'worst component difference %.3e' % max(abs(a - b) for a, b in zip(row30, x_top)))
bars = {'NS': ABSORPTION / abs(x_top[3] - x_fix[3]),
        'WB': ABSORPTION / abs(x_top[2] - x_fix[2])}
arm('Ⓖ⓶ the bars the registration fixed ARE that arithmetic, to the digit',
    all(abs(bars[d] - float(FC['bar'][d])) < 5e-9 for d in bars),
    '; '.join('%s %.7f against the record`s %.7f' % (d, bars[d], float(FC['bar'][d]))
              for d in sorted(bars)))
arm('Ⓖ⓷ NEITHER bar is reached, and not narrowly: the change is under a ten-thousandth of either',
    max(float(FC['bar_reached_fraction'][d]) for d in bars) < 1e-4,
    '; '.join('%s %.6e of its bar' % (d, float(FC['bar_reached_fraction'][d]))
              for d in sorted(bars)))
arm('Ⓖ⓸ and every gradient it is read from used a step that REFUSED NOTHING and was stable under '
    'halving to better than a tenth of a per cent',
    all(v['h'] is not None
        and abs(v['halved'] - v['gradient']) <= 1e-3 * abs(v['gradient'])
        for v in FC['gradient'].values()),
    'steps %s' % sorted({'%.3g' % v['h'] for v in FC['gradient'].values()}))

print('\n  Ⓗ  THE CHANNEL TEST')
print('  ' + '-' * 102)
c0 = float(CT['crossings']['free'])
arm('Ⓗ⓵ the free calibrated column re-run inside the channel test reproduces the LANDED calibrated '
    'column node for node, so a held column`s difference is the hold',
    max(abs(a - b) for a, b in zip(CT['free']['totals'], L34['calibrated']['totals'])) == 0.0
    and abs(c0 - float(L34['calibrated']['crossing_meV'])) < 1e-9,
    'worst node %.3e, crossing %.9f against the banked %.9f'
    % (max(abs(a - b) for a, b in zip(CT['free']['totals'], L34['calibrated']['totals'])),
       c0, float(L34['calibrated']['crossing_meV'])))
tight = {k: c0 - float(CT['crossings'][k]) for k in ('ns_held', 'wb_held', 'both_held')}
arm('Ⓗ⓶ holding the tilt TIGHTENS the crossing toward the reference`s band, and so does holding '
    '`omega_b`',
    tight['ns_held'] > 1.0 and tight['wb_held'] > 1.0,
    '`n_s` %+.6f, `omega_b` %+.6f meV' % (tight['ns_held'], tight['wb_held']))
arm('Ⓗ⓷ holding BOTH tightens by MORE than either alone and by LESS than their sum, so the two '
    'channels OVERLAP and neither is a clean coordinate for the freedom',
    tight['both_held'] > max(tight['ns_held'], tight['wb_held'])
    and tight['both_held'] < tight['ns_held'] + tight['wb_held'],
    'both %+.6f against the larger single %+.6f and the sum %+.6f meV'
    % (tight['both_held'], max(tight['ns_held'], tight['wb_held']),
       tight['ns_held'] + tight['wb_held']))
arm('Ⓗ⓸ and holding both does NOT reach the reference`s band, so the two channels carry part of '
    'the gap and not all of it',
    float(CT['crossings']['both_held']) > float(CT['reference_meV'][1]),
    'both held %.6f meV against the band`s top %.2f'
    % (float(CT['crossings']['both_held']), float(CT['reference_meV'][1])))
arm('Ⓗ⓹ no held column`s total falls BELOW the free column`s by more than the minimiser`s own '
    'tolerance, which a hold cannot do',
    min(float(v) for v in CT['worst_total_below_free'].values()) > -1e-6,
    '; '.join('%s %+.3e' % (k, float(v))
              for k, v in sorted(CT['worst_total_below_free'].items())))
arm('Ⓗ⓺ the minimiser DID offer moves in the held direction at every single offer and was '
    'overridden, so each hold bit rather than coinciding with the optimum',
    all(int(CT[k]['offered_moved']) >= int(CT[k]['offered']) > 0
        for k in ('ns_held', 'wb_held', 'both_held')),
    '; '.join('%s %d of %d' % (k, int(CT[k]['offered_moved']), int(CT[k]['offered']))
              for k in ('ns_held', 'wb_held', 'both_held')))
#: ⌗ the node the held values were TAKEN FROM is the node a hold cannot cost anything at, and the
#:   four columns meeting there to the minimiser's tolerance is the internal control on that
n06 = [float(CT[k]['totals'][2]) for k in ('free', 'ns_held', 'wb_held', 'both_held')]
arm('Ⓗ⓻ all four columns meet at the `Sigma = 0.06` node -- the node the held values were taken '
    'from, where a hold is not a constraint -- to within the minimiser`s tolerance',
    (max(n06) - min(n06)) < 1e-5, 'spread %.3e over %s' % (max(n06) - min(n06),
                                                           ['%.10f' % v for v in n06]))

print('\n  Ⓔ  THE TWO ERRATA ON `r7938`, FROM ITS OWN BANKED NUMBERS')
print('  ' + '-' * 102)
#: ⛔ ** THE REFUSAL IS IDENTIFIED BY ARITHMETIC ON `r7938`'s OWN RECORD, with no model run. **
#:   `Model6.chi2` returns `model3`'s `1e12` unchanged, so a central difference across it is
#:   exactly zero and a diagonal second difference is exactly `(2e12 - 2 c0) / h**2`.
H38 = 0.05
bad = []
for col in ('minimised', 'calibrated'):
    for s in S38['split'][col]:
        for term in ('cmb', 'lensing', 'bao'):
            bad.append(float(S38['split'][col][s][term]['gradient']['WB']))
arm('Ⓔ⓵ EVERY `omega_b` gradient in `r7938`s record is exactly zero -- all three scored terms, '
    'both columns, all four sums',
    len(bad) == 24 and max(abs(v) for v in bad) == 0.0,
    '%d readings, worst |value| %.3e' % (len(bad), max(abs(v) for v in bad)))
cmb_cur = float(S38['split']['calibrated']['0.0']['cmb']['curvature']['WB'])
c0_cmb = float(S38['split']['calibrated']['0.0']['cmb']['exact'])
pred = (2.0e12 - 2.0 * 0.0) / H38 ** 2
arm('Ⓔ⓶ and its banked CMB curvature IS the refusal`s arithmetic: `2e12 / h**2` at `h = 0.05` to '
    'better than a part in a million, which no response of a finite `chi2` can be',
    abs(cmb_cur - pred) / pred < 1e-6,
    'banked %.9e against `2e12/h**2` = %.9e, relative %.3e'
    % (cmb_cur, pred, abs(cmb_cur - pred) / pred))
lens_cur = float(S38['split']['calibrated']['0.0']['lensing']['curvature']['WB'])
lens_c0 = 10.604209985691842
arm('Ⓔ⓷ and its banked LENSING curvature is `-2 c0 / h**2` at the same step, which identifies the '
    'lensing reading as the SAME refusal differenced against itself',
    abs(lens_cur - (-2.0 * lens_c0 / H38 ** 2)) < 5e-6,
    'banked %.9f against %.9f' % (lens_cur, -2.0 * lens_c0 / H38 ** 2))
RR = FC['rank_at_top_sum_reread']
arm('Ⓔ⓸ re-read at `r7938`s own locus with a step chosen per direction, the ordering stands in its '
    'first three places and the last two SWAP',
    FC['rank_at_top_sum_order'] == ['NS', 'tau', 'OM', 'WB', 'H0'],
    're-read %s against `r7938`s [NS, tau, OM, H0, WB]' % FC['rank_at_top_sum_order'])
arm('Ⓔ⓹ and only `H0` and `tau` reproduce: three of the five magnitudes move, so what `r7938` '
    'established is the ORDERING and not the numbers beside it',
    sorted(FC['r7938_gradient_reproduced']) == ['H0', 'tau']
    and sorted(FC['r7938_gradient_moved']) == ['NS', 'OM', 'WB'],
    'reproduced %s, moved %s' % (sorted(FC['r7938_gradient_reproduced']),
                                 sorted(FC['r7938_gradient_moved'])))

print('\n  Ⓤ  THE UNITS CALL THAT FAILED, AND WHY IT HAD TO')
print('  ' + '-' * 102)
facs = sorted({'%.9e' % float(v['amp_prim']) for v in FC['units_new'].values()})
arm('Ⓤ⓵ ⛔ the registered call is REFUTED: the eight re-solved points carry SIX primordial '
    'factors, not one',
    len(facs) == 6, 'factors %s' % facs)
ns_set = sorted({float(sw(OFF30, a, t)['switches']['NS'])
                 for a in ARMS_2 for t in ('NSp030', 'NSm030', 'WBp030', 'WBm030')})
arm('Ⓤ⓶ and it had to be: the factor carries `k_p^(1 - ns)` and the tilt offsets are the files '
    'that MOVE `ns` -- six distinct tilts across the eight points',
    len(ns_set) == 6, 'ns values %s' % ns_set)
#: ⛔ ASSERTED OFF THE PARSE TREE, not as a quoted expression: the clause the argument reasons FROM
#:   is that `resolve` forms `amp_prim` as a POWER whose exponent carries the file's own `ns`.  A
#:   quote of the expression would fail on a cosmetic reorder and pass on a changed exponent --
#:   exactly backwards.
src26 = rd(glob.glob(os.path.join(BW, 'r7926_60_*', 'units.py'))[0])
_res = [n for n in ast.walk(ast.parse(src26))
        if isinstance(n, ast.FunctionDef) and n.name == 'resolve']
_pow_over_ns = 0
for fn in _res:
    for node in ast.walk(fn):
        if not isinstance(node, ast.Call):
            continue
        if not (isinstance(node.func, ast.Attribute) and node.func.attr == 'update'):
            continue
        for kw in node.keywords:
            if kw.arg != 'amp_prim':
                continue
            for sub in ast.walk(kw.value):
                if isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Pow) \
                        and any(isinstance(n2, ast.Name) and n2.id == 'ns'
                                for n2 in ast.walk(sub.right)):
                    _pow_over_ns += 1
arm('Ⓤ⓷ `units.resolve` forms `amp_prim` as a POWER whose exponent carries the file`s own `ns` -- '
    'read off its parse tree, so the gate asserts the dependence the argument needs and not a '
    'spelling of it',
    len(_res) == 1 and _pow_over_ns == 1,
    '%d `resolve` definition(s), %d power(s) over `ns` in its `amp_prim`'
    % (len(_res), _pow_over_ns))
m6 = rd(os.path.join(R7846, 'model6.py'))
#: ⛔ ASSERTED OFF THE PARSE TREE and not off a substring: the clause the argument reasons FROM is
#:   that `_units` selects its base factor by the tag starting with `S`, which is a structure in
#:   the module and not a sentence about it.  The sentence is checked too, but separately.
_u = [n for n in ast.walk(ast.parse(m6))
      if isinstance(n, ast.FunctionDef) and n.name == '_units']
_sfilter = 0
for fn in _u:
    for node in ast.walk(fn):
        if not isinstance(node, (ast.SetComp, ast.ListComp, ast.DictComp)):
            continue
        for cond in [c for gen in node.generators for c in gen.ifs]:
            for call in ast.walk(cond):
                if (isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute)
                        and call.func.attr == 'startswith'
                        and any(isinstance(a, ast.Constant) and a.value == 'S'
                                for a in call.args)):
                    _sfilter += 1
arm('Ⓤ⓸ `model6._units` selects its base primordial factor by the tag STARTING WITH `S` -- the '
    'sum nodes -- and that is a filter in its parse tree, so the base factor cannot pick up a '
    'parameter direction`s own tilt',
    len(_u) == 1 and _sfilter == 1,
    '%d `_units` definition(s), %d `S`-filter(s) inside it' % (len(_u), _sfilter))
#: ⌗ *`model6` also says why in a comment beside that filter.  That sentence is NOT asserted: a
#:   reword would fail this receipt with nothing having changed, and `Ⓤ⓸` already carries the claim
#:   as a structure.  The sentence is quoted in `RESULT.md`, where a quotation belongs.*
tsv = rd(os.path.join(BANK, 'PHIPHI_UNITS.tsv'))
rows = [ln.split('\t') for ln in tsv.splitlines()
        if ln.strip() and not ln.lstrip().startswith('#')]
tbl = {r[0].strip(): r for r in rows}
arm('Ⓤ⓺ the new bank is ADJUDICATED in the committed table, at the same amplitude and pivot the '
    'carried `nuhier` bank is adjudicated at, with its own evidence named',
    OFF30 in tbl and tbl[OFF30][1].strip() == 'absolute'
    and tbl[OFF30][2].strip() == tbl[NUHI][2].strip()
    and tbl[OFF30][3].strip() == tbl[NUHI][3].strip()
    and len(tbl[OFF30][4].strip()) > 40,
    'units %s, a_s %s, pivot %s' % (tbl[OFF30][1].strip(), tbl[OFF30][2].strip(),
                                    tbl[OFF30][3].strip()))

print('\n  Ⓜ  THE MIDPOINT SPLIT')
print('  ' + '-' * 102)
cl = {k: float(FC['midpoint_split'][k]['closure_pct']) for k in ('carried', 'resolved')}
arm('Ⓜ⓵ the MIDPOINT split closes the lensing change to better than a fifth of a per cent on BOTH '
    'response sets',
    max(cl.values()) < 0.2, '; '.join('%s %.6f %%' % (k, v) for k, v in sorted(cl.items())))
arm('Ⓜ⓶ and re-solving the direction moves the tilt`s own midpoint share by less than a '
    'thousandth of a `chi2`, against the absorption`s cost',
    abs(float(FC['midpoint_share_change']['NS'])) < 1e-3,
    'tilt %+.9f, `omega_b` %+.9f against %.4f'
    % (float(FC['midpoint_share_change']['NS']),
       float(FC['midpoint_share_change']['WB']), ABSORPTION))

print('\n  Ⓣ  THE READS')
print('  ' + '-' * 102)
import subprocess                                                              # noqa: E402
untracked = []
for rel in sorted(set(READ)):
    p = subprocess.run(['git', '-C', ROOT, 'ls-files', '--error-unmatch', rel],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if p.returncode != 0:
        untracked.append(rel)
arm('Ⓣ⓵ ** EVERY FILE THIS RECEIPT READ IS TRACKED **, which is what makes it runnable where the '
    'suite runs it and not only where the computation was done',
    not untracked, '%d file(s) read, %d untracked%s'
    % (len(set(READ)), len(untracked), (': ' + '; '.join(untracked)) if untracked else ''))

print('\n  Ⓟ  THE FIGURES, PINNED ONE AT A TIME')
print('  ' + '-' * 102)
arm('Ⓟ the absorption`s cost is `7.4274` of `chi2`', abs(ABSORPTION - 7.4274) < 5e-5,
    '%.6f' % ABSORPTION)
arm('Ⓟ the tilt`s bar is `505.923802` per unit `x`', abs(float(FC['bar']['NS']) - 505.923802) < 5e-6,
    '%.6f' % float(FC['bar']['NS']))
arm('Ⓟ the baryon density`s bar is `22026.023208`',
    abs(float(FC['bar']['WB']) - 22026.023208) < 5e-6, '%.6f' % float(FC['bar']['WB']))
arm('Ⓟ the carried tilt gradient at the top-sum profile point is `-277.971271`',
    abs(float(FC['gradient']['carried_NS']['gradient']) + 277.971271) < 5e-6,
    '%.6f' % float(FC['gradient']['carried_NS']['gradient']))
arm('Ⓟ the re-solved one is `-277.953978`',
    abs(float(FC['gradient']['resolved_NS']['gradient']) + 277.953978) < 5e-6,
    '%.6f' % float(FC['gradient']['resolved_NS']['gradient']))
arm('Ⓟ the carried `omega_b` gradient there is `-31.277796`',
    abs(float(FC['gradient']['carried_WB']['gradient']) + 31.277796) < 5e-6,
    '%.6f' % float(FC['gradient']['carried_WB']['gradient']))
arm('Ⓟ the re-solved one is `-31.255985`',
    abs(float(FC['gradient']['resolved_WB']['gradient']) + 31.255985) < 5e-6,
    '%.6f' % float(FC['gradient']['resolved_WB']['gradient']))
arm('Ⓟ the tilt`s re-solution moves `+0.000254` of `chi2` over the refit`s own displacement',
    abs(float(FC['chi2_moved']['NS']) - 0.000254) < 5e-7, '%.9f' % float(FC['chi2_moved']['NS']))
arm('Ⓟ the baryon density`s moves `+0.000007`',
    abs(float(FC['chi2_moved']['WB']) - 0.000007) < 5e-7, '%.9f' % float(FC['chi2_moved']['WB']))
arm('Ⓟ the tilt`s departure on the `lcdm` arm runs from `1.767705` per cent',
    abs(float(FC['sign_crossing']['lcdm']['least']) - 1.767705) < 5e-6,
    '%.6f' % float(FC['sign_crossing']['lcdm']['least']))
arm('Ⓟ to `11.760819` per cent away from the sign change',
    abs(float(FC['sign_crossing']['lcdm']['worst']) - 11.760819) < 5e-6,
    '%.6f' % float(FC['sign_crossing']['lcdm']['worst']))
arm('Ⓟ and on the `cr` arm from `1.762315`',
    abs(float(FC['sign_crossing']['cr']['least']) - 1.762315) < 5e-6,
    '%.6f' % float(FC['sign_crossing']['cr']['least']))
arm('Ⓟ to `11.466461`', abs(float(FC['sign_crossing']['cr']['worst']) - 11.466461) < 5e-6,
    '%.6f' % float(FC['sign_crossing']['cr']['worst']))
arm('Ⓟ the free calibrated crossing is `200.035378` meV', abs(c0 - 200.035378) < 5e-6, '%.6f' % c0)
arm('Ⓟ with the tilt held it is `144.931066`',
    abs(float(CT['crossings']['ns_held']) - 144.931066) < 5e-6,
    '%.6f' % float(CT['crossings']['ns_held']))
arm('Ⓟ with `omega_b` held it is `163.766637`',
    abs(float(CT['crossings']['wb_held']) - 163.766637) < 5e-6,
    '%.6f' % float(CT['crossings']['wb_held']))
arm('Ⓟ with both held it is `127.676595`',
    abs(float(CT['crossings']['both_held']) - 127.676595) < 5e-6,
    '%.6f' % float(CT['crossings']['both_held']))
arm('Ⓟ the reference`s band runs from `30.56` meV',
    abs(float(CT['reference_meV'][0]) - 30.56) < 5e-3, '%.2f' % float(CT['reference_meV'][0]))
arm('Ⓟ to `54.00` meV',
    abs(float(CT['reference_meV'][1]) - 54.00) < 5e-3, '%.2f' % float(CT['reference_meV'][1]))
arm('Ⓟ the top sum the direction is re-solved at is `0.30` eV',
    abs(float(FC['top_sum']) - 0.30) < 5e-3, '%.6f eV' % float(FC['top_sum']))
arm('Ⓟ the midpoint closure on the carried responses is `0.156862` per cent',
    abs(cl['carried'] - 0.156862) < 5e-6, '%.6f' % cl['carried'])
arm('Ⓟ `r7938`s banked `omega_b` CMB curvature is `7.999999995659024e+14`',
    abs(cmb_cur - 7.999999995659024e14) / 7.999999995659024e14 < 5e-15, '%.9e' % cmb_cur)
arm('Ⓟ and its banked `omega_b` lensing curvature is `-8483.367989`',
    abs(lens_cur + 8483.367989) < 5e-6, '%.6f' % lens_cur)
arm('Ⓟ the re-read tilt gradient at `r7938`s locus is `-633.327789`',
    abs(float(RR['NS']['gradient']) + 633.327789) < 5e-6, '%.6f' % float(RR['NS']['gradient']))
arm('Ⓟ and the re-read `omega_b` one is `-270.418028`',
    abs(float(RR['WB']['gradient']) + 270.418028) < 5e-6, '%.6f' % float(RR['WB']['gradient']))

print('\n  ran %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
print('  %d tracked file(s) read' % len(set(READ)))
if FAILS:
    print('  ⛔ ' + '; '.join(FAILS))
sys.exit(1 if FAILS else 0)
