# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE TILT BUYS THE LENSING `chi2`, BUT `tau` IS WHAT MOVES — AND THE INSTRUMENT's SUM
DEGENERACY IS RE-ROUTED OUT OF `H0` AND INTO `omega_b` AND THE TILT.

COMPUTES: nothing physical, and it pins no model parameter.  The split and the two sides' points
were computed elsewhere; what is re-derived here is the shape of the chain that carries the tilt --
read off `model6`'s own parse tree -- and a set of identities over four committed records.
⛭ ** IT READS ONLY TRACKED BYTES. **
** IT PINS AS RESULTS: ** that the tilt carries the largest absolute first-order term in the lensing
change at every node of either column whose change exceeds half a `chi2`, six readings of six, with
`tau` second at five; that `Omega_m`'s term has the OPPOSITE SIGN at the top sum, so its move costs
the lensing half rather than spending it; that the instrument nevertheless moves every one of the
four cosmological parameters far LESS than the reference -- fractional ratios `0.0594`, `0.0565`,
`-0.0035`, `0.0022` -- and only `tau` at the reference's own scale, `0.8217`; that the tilt
therefore dominates the TERM through this instrument's GRADIENT, buying `-22978.9` of lensing `chi2`
per unit of its own fractional move against `-18.4` for `tau`; that `Omega_m` moves in OPPOSITE
SENSES on the two sides; and that the instrument's `Sigma` degeneracy sits in `omega_b` and the tilt
(`+0.711125`, `+0.769479`) where the reference's sits in `H0` (`-0.485012`) and the instrument is
nearly orthogonal (`+0.048917`).
⛔ ** AND FOUR REGISTERED CALLS FAILED; ALL FOUR ARE THE RESULT: ** the twenty-per-cent closure,
which misses with no ordering by the size of the change while a diagonal second order helps one node
and hurts another, so the split is a direction-finder and not a decomposition; `Omega_m` as the
spender, which is the tilt; the instrument moving the spender FURTHER than the reference, which it
moves less; and the tilt as the largest degeneracy excess, which is `omega_b`.
⚠ ** AND WHAT IS NOT CLAIMED: ** no repair; the place named is a CANDIDATE and the measurement that
would settle it is stated and not made; the reference's per-parameter lensing derivatives are not
banked, so item ①'s split has no reference half; and a direction-finder's magnitudes are reported
nowhere as a decomposition.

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
R7846 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
R7923C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7924 = glob.glob(os.path.join(BW, 'r7924_60_*'))[0]
R7935C = glob.glob(os.path.join(BW, 'r7935_cc66_*'))[0]
R7938 = glob.glob(os.path.join(BW, 'r7938_60_*'))[0]
DIRS = ('H0', 'OM', 'WB', 'NS', 'tau')
SUMS = ('0.0', '0.06', '0.15', '0.3')

ARMS, FAILS = [], []


def arm(name, ok, got=None):
    ARMS.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def src(p):
    return io.open(p, encoding='utf-8').read()


print(__doc__)
print('=' * 100)

SP = json.loads(src(os.path.join(R7938, 'split_by_parameter.json')))
BS = json.loads(src(os.path.join(R7938, 'both_sides.json')))
LB = json.loads(src(os.path.join(R7935C, 'lens_bandpowers.json')))
FI = json.loads(src(os.path.join(R7924, 'full_block.json')))
F7 = json.loads(src(os.path.join(R7923C, 'fisher7.json')))

# ── the chain: where the tilt enters, off the parse tree ─────────────────────────────────────────
print('\n  Ⓢ  WHERE THE TILT ENTERS THE LENSING HALF, READ OFF THE PARSE TREE')
print('  ' + '-' * 98)
_m6 = ast.parse(src(os.path.join(R7846, 'model6.py')))
_init = [n for n in ast.walk(_m6) if isinstance(n, ast.FunctionDef) and n.name == '__init__']
_b0_from_s000, _dirs_over_b0, _divided = False, 0, 0
if len(_init) == 1:
    for n in ast.walk(_init[0]):
        #: `b0 = g['S000']` -- the direction coefficients' denominator is the ZERO-sum node
        if (isinstance(n, ast.Assign) and len(n.targets) == 1
                and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'b0'
                and isinstance(n.value, ast.Subscript)
                and isinstance(n.value.slice, ast.Constant) and n.value.slice.value == 'S000'):
            _b0_from_s000 = True
        #: ⌗ EVERY assignment to a direction coefficient, both the measured branch and the
        #:   zero fallback, and separately the ones that actually DIVIDE by the zero-sum node.
        #:   A first form of this arm counted two and found four, because the fallback mentions
        #:   `b0` too -- and four is the stronger statement, so it is the one asserted.
        if (isinstance(n, ast.Assign) and len(n.targets) == 1
                and isinstance(n.targets[0], ast.Subscript)
                and isinstance(n.targets[0].value, ast.Attribute)
                and n.targets[0].value.attr in ('pp_g', 'pp_h')
                and any(isinstance(x, ast.Name) and x.id == 'b0'
                        for x in ast.walk(n.value))):
            _dirs_over_b0 += 1
            if any(isinstance(x, ast.BinOp) and isinstance(x.op, ast.Div)
                   and isinstance(x.right, ast.Name) and x.right.id == 'b0'
                   for x in ast.walk(n.value)):
                _divided += 1
arm('Ⓢ⓵ the lensing half`s parameter directions are built at the ZERO-sum node and divided by it: '
    'the denominator is the `S000` file, EVERY one of the four direction-coefficient assignments is '
    'formed over it, and the two measured ones divide by it -- so the tilt`s lensing response is '
    'carried `Sigma`-INDEPENDENTLY as a property of the code and not as a sentence about it',
    _b0_from_s000 and _dirs_over_b0 == 4 and _divided == 2,
    'the denominator is the zero-sum file: %s;  %d assignment(s) formed over it, %d of them '
    'dividing' % (_b0_from_s000, _dirs_over_b0, _divided))

# ── ① the split ──────────────────────────────────────────────────────────────────────────────────
print('\n  ①  THE SPLIT: WHAT IT CAN BE, AND WHAT IT FINDS')
print('  ' + '-' * 98)
_cl = {}
for col in ('minimised', 'calibrated'):
    v = [SP['split'][col][s]['lensing']['closure'] for s in SUMS]
    _cl[col] = [x for x in v if isinstance(x, (int, float)) and np.isfinite(x)]
_ratio = max(max(_cl[c]) / min(_cl[c]) for c in _cl)
_worst_exact = {c: [abs(SP['split'][c][s]['lensing']['exact']) for s in SUMS] for c in _cl}
#: ⛭ the decisive point about the closure is not that it misses but that the MISS DOES NOT TRACK
#:   the size of the change -- which is what rules out "a small difference of two large numbers"
_best = min(_cl['minimised'])
_worst = max(_cl['minimised'])
_ix = [SP['split']['minimised'][s]['lensing'] for s in SUMS]
_pair = [(w['closure'], abs(w['exact'])) for w in _ix if np.isfinite(w['closure'])]
_bc = min(_pair)[1]
_wc = max(_pair)[1]
arm('Ⓜ⓵ ⛔ the first-order closure MISSES and the miss does not track the size of the change -- the '
    'best and worst closures sit at nodes whose changes agree to two parts in a thousand -- and the '
    'closures spread by more than a factor of five, so the split cannot be a decomposition',
    _ratio > 5.0 and _worst > 0.20 and abs(_bc / _wc - 1.0) < 0.01,
    'spread x%.1f;  best %.4f at |change| %.4f against worst %.4f at |change| %.4f'
    % (_ratio, _best, _bc, _worst, _wc))
#: and the diagonal second order helps one node and hurts another, which names the cross terms
_h = {c: sum(1 for s in SUMS
             if np.isfinite(SP['split'][c][s]['lensing']['closure'])
             and SP['split'][c][s]['lensing']['closure_through_second']
             > SP['split'][c][s]['lensing']['closure']) for c in _cl}
arm('Ⓜ⓶ and a DIAGONAL second order helps the top node while HURTING another on both columns, so '
    'what the gradient split is missing is the CROSS terms and no diagonal correction can stand in '
    'for them',
    all(_h[c] >= 1 for c in _h)
    and all(SP['split'][c]['0.3']['lensing']['closure_through_second']
            < SP['split'][c]['0.3']['lensing']['closure'] for c in _cl),
    'it hurts %s node(s) per column; at the top sum it improves %.4f -> %.4f on the minimised '
    'column' % (sorted(_h.values()), SP['split']['minimised']['0.3']['lensing']['closure'],
                SP['split']['minimised']['0.3']['lensing']['closure_through_second']))

lead = [tuple(x) for x in SP['ordering_at_the_large_nodes']]
_n1 = sum(1 for x in lead if x[2] == 'NS')
_t2 = sum(1 for x in lead if x[3] == 'tau')
arm('Ⓜ⓷ ⛭ what survives is the ORDERING: the tilt carries the largest absolute term at EVERY node '
    'of either column whose lensing change exceeds half a `chi2`, with `tau` second at all but one '
    '-- so the direction-finder finds one direction and names its companion',
    len(lead) >= 6 and _n1 == len(lead) and _t2 == len(lead) - 1,
    'the tilt first at %d of %d, `tau` second at %d' % (_n1, len(lead), _t2))
f30 = SP['split']['minimised']['0.3']['lensing']['first_order']
arm('Ⓜ⓸ ⛔ and the registered `Omega_m` is refuted TWICE: the spender is the tilt, and `Omega_m`s '
    'term has the OPPOSITE SIGN at the top sum, so its move COSTS the lensing half',
    f30['NS'] < 0.0 < f30['OM'] and abs(f30['NS']) > 5.0 * abs(f30['OM']),
    'tilt %+.4f, `tau` %+.4f, `Omega_m` %+.4f' % (f30['NS'], f30['tau'], f30['OM']))
_z = SP['split']['calibrated']['0.06']['shift_offset_units']
arm('Ⓜ⓹ the FIXED point IS the calibrated column`s own `0.06` node -- every shift there exactly '
    'zero -- so the two loci compared are the two the record says they are',
    all(float(v) == 0.0 for v in _z.values()),
    'the five shifts there: %s' % ' '.join('%+.1e' % float(v) for v in _z.values()))

# ── ② the two sides ──────────────────────────────────────────────────────────────────────────────
print('\n  ②  THE TWO SIDES: WHO MOVES, AND BY HOW MUCH')
print('  ' + '-' * 98)
top = BS['shifts']['0.3']
_cos = [k for k in DIRS if k != 'tau']
arm('Ⓑ⓵ ⛔ the instrument moves every one of the four COSMOLOGICAL parameters far LESS than the '
    'reference -- every fractional ratio under a tenth -- and the only direction it moves at the '
    'reference`s own scale is `tau`, so the profile spends its preference through `tau` and not by '
    'moving the cosmology',
    all(abs(float(top[k]['ratio'])) < 0.10 for k in _cos)
    and float(top['tau']['ratio']) > 0.5,
    'the five ratios: %s'
    % ', '.join('%s %.4f' % (k, float(top[k]['ratio']))
                for k in sorted(DIRS, key=lambda q: -abs(float(top[q]['ratio'])))))
per = BS['lensing_term_per_fractional_move']
_ord = sorted(DIRS, key=lambda k: -abs(float(per[k])))
arm('Ⓑ⓶ ⛭ and that reconciles the two: per unit of its OWN fractional move the tilt buys more '
    'lensing `chi2` than any other direction and more than twice the next, so the largest TERM is '
    'a fact about this instrument`s gradient and not about the size of its move',
    _ord[0] == 'NS' and abs(float(per['NS'])) > 2.0 * abs(float(per[_ord[1]]))
    and abs(float(per['NS'])) > 100.0 * abs(float(per['tau'])),
    'tilt %+.1f, `Omega_m` %+.1f, `H0` %+.1f, `tau` %+.1f'
    % (float(per['NS']), float(per['OM']), float(per['H0']), float(per['tau'])))
arm('Ⓑ⓷ ⛭ `Omega_m` moves in OPPOSITE SENSES on the two sides -- the instrument`s falls with the '
    'sum where the reference`s rises -- which is `r7931`s parting of the two `Omega_m` directions, '
    'now in the PROFILES and not only in the response vectors',
    BS['opposite_sense'] == ['OM']
    and float(top['OM']['inst_frac']) < 0.0 < float(top['OM']['ref_frac']),
    'instrument %+.6f against reference %+.6f'
    % (float(top['OM']['inst_frac']), float(top['OM']['ref_frac'])))
#: ⛭ re-derived from `cc66`'s own two derivative sets, paired on their own loci, rather than taken
#:   from the summary that formed them
_held = {k: np.asarray([float(x) for x in v], float) for k, v in LB['dln_dsum_held'].items()}
_tr = {k: np.asarray([float(x) for x in v], float) for k, v in LB['dln_dsum_track'].items()}
_pairs = [(iv, iv.split('-')[0]) for iv in sorted(_tr) if iv.split('-')[0] in _held]
_up = max(float(np.max(np.abs((_tr[iv] - _held[a]) / _held[a]))) for iv, a in _pairs[1:])
arm('Ⓑ⓸ ⛔ the reference`s refit has no single direction -- it deepens its suppression in the '
    'lowest interval and undoes a little of it in the two above -- but its SIZE is uniform and '
    'small: above `0.06` eV it changes the reference`s own lensing response by under a tenth, '
    'where this instrument`s refit turns a gain into a loss',
    bool(np.all(_tr[_pairs[0][0]] - _held[_pairs[0][1]] < 0.0))
    and all(bool(np.all(_tr[iv] - _held[a] > 0.0)) for iv, a in _pairs[1:])
    and _up < 0.15 and abs(_up - float(BS['reference_refit_upper_relative_max'])) < 1e-9,
    'the upper intervals change it by at most %.6f of the held reading, re-derived here from '
    '`cc66`s own two sets on %d matched interval(s)' % (_up, len(_pairs)))

# ── ③ the degeneracy ─────────────────────────────────────────────────────────────────────────────
print('\n  ③  THE DEGENERACY, AND THAT IT IS RE-ROUTED')
print('  ' + '-' * 98)
deg = BS['sigma_correlations']
#: re-derived from each side's own banked matrix rather than taken from the module that compared them
C = np.asarray(FI['covariance'], float)
sd = np.sqrt(np.diag(C))
Ri = C / np.outer(sd, sd)
ni = list(FI['names'])
rung = BS['reference_ladder_rung']
Rr = np.asarray(F7['ladder'][rung]['corr'], float)
nr = list(F7['names'])
FK = {'H0': 'H0', 'OM': 'Om', 'WB': 'omega_b', 'NS': 'n_s'}
worst = 0.0
for k in FK:
    a = float(Ri[ni.index('Sigma')][ni.index(k)])
    b = float(Rr[nr.index('Sigma')][nr.index(FK[k])])
    worst = max(worst, abs(a - float(deg[k]['instrument'])), abs(b - float(deg[k]['reference'])))
arm('Ⓓ⓵ both sides` correlations are re-derived here from their own banked matrices and reproduce '
    'the record exactly, so neither is taken on trust from the module that compared them',
    worst < 1e-12, 'worst departure %.3e over %d pairs' % (worst, 2 * len(FK)))
arm('Ⓓ⓶ ⛔ the tilt is NOT the largest degeneracy excess -- `omega_b` is -- so the registered call '
    'is refuted even though the tilt`s own excess is above three',
    max(FK, key=lambda k: float(deg[k]['abs_ratio'])) == 'WB'
    and float(deg['NS']['abs_ratio']) > 3.0,
    '`omega_b` %.3f against the tilt`s %.3f'
    % (float(deg['WB']['abs_ratio']), float(deg['NS']['abs_ratio'])))
arm('Ⓓ⓷ ⛭ and the four together are the finding: the instrument`s `Sigma` degeneracy is RE-ROUTED '
    '-- the reference`s strongest sits in `H0` where the instrument is nearly orthogonal, and the '
    'instrument`s two strongest sit in `omega_b` and the tilt where the reference is weak',
    abs(float(deg['H0']['instrument'])) < 0.1 < abs(float(deg['H0']['reference']))
    and min(abs(float(deg[k]['instrument'])) for k in ('WB', 'NS')) > 0.7
    and max(abs(float(deg[k]['reference'])) for k in ('WB', 'NS')) < 0.3
    and BS['degeneracy_rerouted'] == {'instrument_strongest': 'NS',
                                      'reference_strongest': 'H0'},
    'instrument H0 %+.6f / omega_b %+.6f / tilt %+.6f;  reference H0 %+.6f / omega_b %+.6f / '
    'tilt %+.6f' % (float(deg['H0']['instrument']), float(deg['WB']['instrument']),
                    float(deg['NS']['instrument']), float(deg['H0']['reference']),
                    float(deg['WB']['reference']), float(deg['NS']['reference'])))
_rungs = sorted(k for k, v in F7['ladder'].items() if isinstance(v, dict) and 'corr' in v)
arm('Ⓓ⓸ the reference`s correlation is read at the FINEST rung of its own convergence ladder and is '
    'stable across every rung, so it is its converged number and not one rung`s luck',
    rung == 'eighth' and len(_rungs) >= 4
    and float(BS['reference_ns_corr_spread_across_rungs']) < 0.05,
    'rung %r of %s;  spread %.6f' % (rung, ', '.join(_rungs),
                                     float(BS['reference_ns_corr_spread_across_rungs'])))

# ── every figure a citing sentence prints ────────────────────────────────────────────────────────
print('\n  Ⓟ  THE FIGURES THE CITING SENTENCES PRINT')
print('  ' + '-' * 98)
arm('Ⓟ the tilt`s term at the top sum is `-8.4081` and `Omega_m`s `+1.4219`',
    abs(f30['NS'] + 8.4081) < 5e-5 and abs(f30['OM'] - 1.4219) < 5e-5,
    '%+.6f and %+.6f' % (f30['NS'], f30['OM']))
arm('Ⓟ `tau`s term is `-3.1362` and the first-order total `-10.0598` against an exact `-8.1850`',
    abs(f30['tau'] + 3.1362) < 5e-5
    and abs(SP['split']['minimised']['0.3']['lensing']['first_order_total'] + 10.0598) < 5e-5
    and abs(SP['split']['minimised']['0.3']['lensing']['exact'] + 8.1850) < 5e-5,
    '%+.6f, %+.6f, %+.6f' % (f30['tau'],
                             SP['split']['minimised']['0.3']['lensing']['first_order_total'],
                             SP['split']['minimised']['0.3']['lensing']['exact']))
arm('Ⓟ the two closures the comparison rests on are `0.0058` and `0.5030`, at changes `-0.7554` '
    'and `-0.7576`',
    abs(_best - 0.0058) < 5e-5 and abs(_worst - 0.5030) < 5e-5
    and abs(_bc - 0.7554) < 5e-5 and abs(_wc - 0.7576) < 5e-5,
    '%.6f at %.6f and %.6f at %.6f' % (_best, _bc, _worst, _wc))
arm('Ⓟ the top node`s closure improves `0.2291` to `0.0613` under the diagonal second order',
    abs(SP['split']['minimised']['0.3']['lensing']['closure'] - 0.2291) < 5e-5
    and abs(SP['split']['minimised']['0.3']['lensing']['closure_through_second'] - 0.0613) < 5e-5,
    '%.6f -> %.6f' % (SP['split']['minimised']['0.3']['lensing']['closure'],
                      SP['split']['minimised']['0.3']['lensing']['closure_through_second']))
arm('Ⓟ the five fractional ratios are `0.0594`, `0.0565`, `-0.0035`, `0.0022` and `0.8217`',
    all(abs(float(top[k]['ratio']) - v) < 5e-5 for k, v in
        (('H0', 0.0594), ('NS', 0.0565), ('OM', -0.0035), ('WB', 0.0022), ('tau', 0.8217))),
    ', '.join('%s %.6f' % (k, float(top[k]['ratio'])) for k in DIRS))
arm('Ⓟ the tilt buys `-22978.9` of lensing `chi2` per unit fractional move against `tau`s `-18.4` '
    'and `Omega_m`s `-9173.0`',
    abs(float(per['NS']) + 22978.9) < 0.05 and abs(float(per['tau']) + 18.4) < 0.05
    and abs(float(per['OM']) + 9173.0) < 0.05,
    '%+.4f, %+.4f, %+.4f' % (float(per['NS']), float(per['tau']), float(per['OM'])))
arm('Ⓟ the four `Sigma` correlations are `+0.048917`, `-0.590281`, `+0.711125` and `+0.769479` on '
    'the instrument, against `-0.485012`, `+0.367839`, `+0.114332` and `+0.241334`',
    all(abs(float(deg[k]['instrument']) - a) < 5e-7
        and abs(float(deg[k]['reference']) - b) < 5e-7 for k, a, b in
        (('H0', 0.048917, -0.485012), ('OM', -0.590281, 0.367839),
         ('WB', 0.711125, 0.114332), ('NS', 0.769479, 0.241334))),
    'instrument %s;  reference %s'
    % (' '.join('%+.6f' % float(deg[k]['instrument']) for k in FK),
       ' '.join('%+.6f' % float(deg[k]['reference']) for k in FK)))
arm('Ⓟ the excess ratios are `6.220` for `omega_b`, `3.188` for the tilt and `1.605` for `Omega_m`, '
    'and the ladder spread is `0.036163`',
    abs(float(deg['WB']['abs_ratio']) - 6.220) < 5e-4
    and abs(float(deg['NS']['abs_ratio']) - 3.188) < 5e-4
    and abs(float(deg['OM']['abs_ratio']) - 1.605) < 5e-4
    and abs(float(BS['reference_ns_corr_spread_across_rungs']) - 0.036163) < 5e-7,
    '%.4f, %.4f, %.4f;  spread %.6f'
    % (float(deg['WB']['abs_ratio']), float(deg['NS']['abs_ratio']),
       float(deg['OM']['abs_ratio']), float(BS['reference_ns_corr_spread_across_rungs'])))
#: ⌗ ONE EXPLICIT COMPARISON PER FIGURE: the two arms above compare their tables in a generator,
#:   and a loop over a table pins nothing -- the literal has to sit in the source beside the
#:   quantity it is a figure for.
arm('Ⓟ the top sum is `0.30` eV', abs(float(SUMS[-1]) - 0.30) < 5e-3, 'Σ = %s' % SUMS[-1])
arm('Ⓟ the `H0` fractional ratio is `0.0594`',
    abs(float(top['H0']['ratio']) - 0.0594) < 5e-5, '%.6f' % float(top['H0']['ratio']))
arm('Ⓟ the tilt`s fractional ratio is `0.0565`',
    abs(float(top['NS']['ratio']) - 0.0565) < 5e-5, '%.6f' % float(top['NS']['ratio']))
arm('Ⓟ the `Omega_m` fractional ratio is `-0.0035`',
    abs(float(top['OM']['ratio']) + 0.0035) < 5e-5, '%.6f' % float(top['OM']['ratio']))
arm('Ⓟ the `omega_b` fractional ratio is `0.0022`',
    abs(float(top['WB']['ratio']) - 0.0022) < 5e-5, '%.6f' % float(top['WB']['ratio']))
arm('Ⓟ the `tau` fractional ratio is `0.8217`',
    abs(float(top['tau']['ratio']) - 0.8217) < 5e-5, '%.6f' % float(top['tau']['ratio']))
arm('Ⓟ the instrument`s `Sigma`-to-`Omega_m` correlation is `-0.590281`',
    abs(float(deg['OM']['instrument']) + 0.590281) < 5e-7,
    '%+.8f' % float(deg['OM']['instrument']))
arm('Ⓟ the reference`s `Sigma`-to-`H0` correlation is `-0.485012`',
    abs(float(deg['H0']['reference']) + 0.485012) < 5e-7,
    '%+.8f' % float(deg['H0']['reference']))
arm('Ⓟ the reference`s refit changes its response by at most `0.0872` of it above `0.06` eV',
    abs(_up - 0.0872) < 5e-5, '%.6f' % _up)

print('\n  ran %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
if FAILS:
    print('  ⛔ ' + '; '.join(FAILS))
sys.exit(1 if FAILS else 0)
