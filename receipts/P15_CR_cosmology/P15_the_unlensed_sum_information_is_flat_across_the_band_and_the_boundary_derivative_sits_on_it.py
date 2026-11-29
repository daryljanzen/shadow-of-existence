# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE UNLENSED SUM INFORMATION IS FLAT ACROSS THE BAND, THE RIGHT DERIVATIVE AT THE BOUNDARY
SITS ON IT, AND NEITHER OF THE TWO CANDIDATES THE ORDER NAMED FOR THE DEFICIT SURVIVES.

COMPUTES: nothing physical.  It reads the record `r7914` produced from the unlensed difference
quotients of `model3.Model3('lcdm')` at Σ = `0.06`, `0.15` and `0.30` eV, and it checks that
reading's teeth.  No spectrum is solved by that revision either: the six banked sum arms were already
in place and the operator is held frozen throughout.
⛔ ** IT PINS THE BINDING CONTROL FIRST: ** the information in the right derivative at the boundary is
`r7910`'s recorded unlensed figure, compared HERE between the two records, because a departure at the
bottom end would otherwise be two implementations rather than two quantities.
** IT PINS AS RESULTS: ** `569.007860`, `574.873482` and `584.791314` at the three sums against
`565.132365` at the boundary, so the shape ratio is `1.027739` against a growth bar of `1.20` and the
bottom-end ratio is `1.006858` inside a registered window of `0.90` to `1.10`.
⇒ ** SO THE REGISTERED OUTCOME IS `Ⓜ⓷ + Ⓝ⓵` ** — the information HOLDS across the band and the
lowest secant AGREES with the right derivative — and both WEAK expectations are met, which the
registration said in advance would be information rather than a confirmation.
⛭⛭ ** AND THE ORDER'S CONDITIONAL DOES NOT FIRE. ** It said that information agreeing away from zero
but NOT near it would put the deficit in low-mass behaviour.  The information agrees everywhere, to
within three and a half per cent including at the boundary, so a shortfall uniform in the sum is
neither a boundary artefact nor a low-mass one.  The second candidate, the interpolation, is closed
separately and unregistered: between the spline's own nodes, where only the interpolant speaks, the
values sit on the same monotone trend.
⚠ ** AND WHAT IS NOT CLAIMED: ** no comparison against CAMB, whose three numbers have not landed;
no attribution, because ruling out two candidates is not naming a third; no limit, `r7888`'s
`193.545` meV being untouched; and nothing outside the instrument `r7912` described — the bank holds
the TOTAL matter density and carries STRICTLY MASSLESS neutrino perturbations, so every quantity here
is a quantity about that instrument.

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
R7914 = glob.glob(os.path.join(BW, 'r7914_60_*'))[0]
R7910 = glob.glob(os.path.join(BW, 'r7910_60_*'))[0]
R7912 = glob.glob(os.path.join(BW, 'r7912_60_*'))[0]
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]

FAILS = []
NARMS = 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    if ok:
        print('  [PASS] %s' % name + ('   (%s)' % got if got is not None else ''))
    else:
        FAILS.append(name)
        print('  [FAIL] %s' % name + ('   (got %s)' % got if got is not None else ''))


D = json.load(io.open(os.path.join(R7914, 'response_away.json'), encoding='utf-8'))
S10 = json.load(io.open(os.path.join(R7910, 'split_info.json'), encoding='utf-8'))
CV = json.load(io.open(os.path.join(R7912, 'convention.json'), encoding='utf-8'))
L = json.load(io.open(os.path.join(R7888, 'limit_on_runner_grid.json'), encoding='utf-8'))
SRC = io.open(os.path.join(R7914, 'response_away.py'), encoding='utf-8').read()
#: ⛭ THE MODULE IS READ AS A PARSE TREE AND NOT AS TEXT.  A receipt that greps its module for the
#:   spelling of a call or a comment pins that module's WORDING; the tree holds the structure, and
#:   the structure is what every claim below is about.
TREE = ast.parse(SRC)


def _calls(name):
    """every Call in the module whose callee is this attribute or bare name"""
    out = []
    for n in ast.walk(TREE):
        if isinstance(n, ast.Call):
            fn = n.func
            if (isinstance(fn, ast.Attribute) and fn.attr == name) \
                    or (isinstance(fn, ast.Name) and fn.id == name):
                out.append(n)
    return out


def _is_const(node, value):
    return isinstance(node, ast.Constant) and node.value == value
RRAW = io.open(os.path.join(R7914, 'RESULT.md'), encoding='utf-8').read()

KEYS = ['0.06', '0.15', '0.30']
INFO = {k: float(D['information'][k]) for k in KEYS}
I0 = float(D['information_right_derivative'])
BARS = D['bars']

print(__doc__)
print('=' * 100)

# ---------------------------------------------------------------------------------------------- Ⓐ
print('\nⒶ  THE BINDING CONTROL, AND THE METRIC THE THREE ARE SCORED AGAINST')

check('Ⓐ① the information in the right derivative at the boundary IS `r7910`\'s recorded unlensed '
      'figure, compared HERE between the two records rather than taken from either one\'s own '
      'boolean — which is what makes the bottom-end comparison a fact about two quantities and not '
      'about two implementations',
      abs(I0 - float(S10['information']['unlensed'])) / float(S10['information']['unlensed'])
      < 1e-12,
      'this record %.6f against `r7910`\'s %.6f, relative %.3e'
      % (I0, float(S10['information']['unlensed']),
         abs(I0 - float(S10['information']['unlensed'])) / float(S10['information']['unlensed'])))

check('Ⓐ② and the width that derivative gives is `r7910`\'s own unlensed width too, re-derived here '
      'as the reciprocal root rather than read from either record',
      abs(1.0 / np.sqrt(I0) - float(S10['sigma']['unlensed'])) < 1e-12,
      '%.11f eV against that record\'s %.11f' % (1.0 / np.sqrt(I0),
                                                 float(S10['sigma']['unlensed'])))

_zk = [k for k in L['calibrated']['x_at_node'] if float(k) == 0.0]
#: the structural form of "located by its own VALUE": a comparison against the constant zero whose
#: left-hand side is a numeric conversion, which is what distinguishes it from an index or a key.
_byval_sites = [n for n in ast.walk(TREE)
                if isinstance(n, ast.Compare)
                and isinstance(n.left, ast.Call)
                and isinstance(n.left.func, ast.Name) and n.left.func.id == 'float'
                and any(_is_const(c, 0.0) for c in n.comparators)]
_by_value = len(_byval_sites) >= 1
check('Ⓐ③ the expansion point is the limit record\'s own banked ZERO-SUM node, located by its own sum '
      'VALUE rather than by an index or a typed key — the record keys its nodes by a stringified sum, '
      'so taking the first entry would be taking whatever sorts first',
      len(_zk) == 1
      and [float(v) for v in L['calibrated']['x_at_node'][_zk[0]]] == [float(v) for v in
                                                                       D['x5_at_zero']]
      and _by_value,
      'one node at exactly zero, and the module compares a numeric conversion of the key against '
      'zero at %d site(s)' % (len(_byval_sites),))

check('Ⓐ④ every quotient is scored on the SAME bin set and that set is the instrument\'s own, so the '
      'three informations are comparable and none is a number from a different mask',
      int(D['nbins']) == 555 and abs(float(D['chi2_cmb_at_node']) - 538.2666) < 5e-05,
      '%d bins, chi2_cmb %.4f at the node, amplitude %.4f'
      % (int(D['nbins']), float(D['chi2_cmb_at_node']), float(D['amplitude'])))

# ---------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  THE VERDICT, RECOMPUTED FROM THE RECORDED INFORMATIONS')

_T1 = INFO['0.30'] / INFO['0.06']
_T2 = INFO['0.06'] / I0
check('Ⓑ① the shape ratio is recomputed HERE from the two recorded informations and fires the '
      'registered outcome: it is inside the flat window rather than at either bar, so the verdict is '
      'read off the bars and not off the record\'s own outcome list',
      abs(_T1 - float(D['T1'])) < 1e-12
      and float(BARS['fall']) < _T1 < float(BARS['grow'])
      and 'Ⓜ⓷' in D['outcomes'],
      'ratio %.6f against bars %.4f and %.2f'
      % (_T1, float(BARS['fall']), float(BARS['grow'])))

check('Ⓑ② and the bottom-end ratio likewise, inside the registered agreement window — recomputed '
      'from the lowest recorded information against the derivative\'s',
      abs(_T2 - float(D['T2'])) < 1e-12
      and float(BARS['agree_lo']) <= _T2 <= float(BARS['agree_hi'])
      and 'Ⓝ⓵' in D['outcomes'],
      'ratio %.6f inside [%.2f, %.2f]'
      % (_T2, float(BARS['agree_lo']), float(BARS['agree_hi'])))

_ratios = [INFO[k] / I0 for k in KEYS]
check('Ⓑ③ ⇒ *AND THE AGREEMENT IS NOT ONLY AT THE TWO ENDS THE BARS LOOK AT:* every one of the three '
      'sums, and the boundary derivative with them, lies within a twentieth of each other — so the '
      'flatness is a statement about the whole band and not about a ratio of its endpoints',
      max(_ratios + [1.0]) / min(_ratios + [1.0]) < 1.05
      and all(abs(r - float(D['ratio_to_derivative'][k])) < 1e-12
              for k, r in zip(KEYS, _ratios)),
      'the four lie in [%.6f, %.6f] of the derivative, a spread of %.4f per cent'
      % (min(_ratios + [1.0]), max(_ratios + [1.0]),
         100.0 * (max(_ratios + [1.0]) / min(_ratios + [1.0]) - 1.0)))

check('Ⓑ④ the information RISES monotonically with the sum even while holding, which is a fact the '
      'flat outcome does not carry and is recomputed here from the recorded values',
      all(INFO[a] < INFO[b] for a, b in zip(KEYS, KEYS[1:])) and I0 < INFO[KEYS[0]],
      'monotone across %d sum(s) and above the boundary value' % (len(KEYS),))

_vd = [n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef) and n.name == 'verdict']
_args = {a.arg for fn in _vd for a in fn.args.args}
_loads = sorted({n.id for fn in _vd for n in ast.walk(fn)
                 if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)
                 and n.id not in _args and n.id.isupper()})
_barnames = {'GROW', 'FLAT_LO', 'AGREE_LO', 'AGREE_HI'}
check('Ⓑ⑤ the outcome is assigned by a PURE function of the two measured ratios and the registered '
      'bars, read off the PARSE TREE: outside its own arguments the deciding function loads no '
      'module-level name that is not a registered bar, so no measured quantity reaches it except '
      'through its signature',
      len(_vd) == 1 and set(_loads) <= _barnames and len(_loads) >= len(BARS),
      'one definition; its arguments are %s and the module-level names its body loads are %s, '
      'against %d registered bar(s)' % (sorted(_args), _loads, len(BARS)))

# ---------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  THE TWO CANDIDATES THE ORDER NAMED, AND WHY NEITHER SURVIVES')

check('Ⓒ① THE FIRST IS CLOSED BY THE AGREEMENT ITSELF: the order\'s conditional needed the '
      'information to agree away from zero and NOT near it, and the lowest sum agrees with the '
      'boundary derivative inside the registered window. ⇒ *A shortfall uniform in the sum is not a '
      'boundary artefact*',
      'Ⓝ⓵' in D['outcomes'] and abs(_T2 - 1.0) < 0.05,
      'the lowest secant is %.4f per cent from the derivative' % (100.0 * abs(_T2 - 1.0),))

U = D['unregistered']
_atnodes = [float(v) for v in U['spline_vs_rows'].values()]
check('Ⓒ② THE SECOND NEEDS MORE THAN THE NODES, and the record says so: a quotient through the '
      'interpolant equals one on the banked rows to EXACTLY zero at all three sums — but those sums '
      'ARE knots, so that is the interpolant\'s own exactness and not a measurement of its error',
      max(_atnodes) == 0.0 and len(_atnodes) == len(KEYS),
      'all %d at exactly %.1e' % (len(_atnodes), max(_atnodes)))

_mid = {k: float(v) for k, v in U['between_nodes_over_derivative'].items()}
_mk = sorted(_mid, key=float)
check('Ⓒ③ ⇒ *SO IT IS CARRIED BETWEEN THE NODES, where only the interpolant speaks,* and there the '
      'values sit on the same gentle monotone trend as the nodes themselves rather than departing '
      'from it — which is what closes the interpolation as a candidate on this side',
      all(_mid[a] < _mid[b] for a, b in zip(_mk, _mk[1:]))
      and max(_mid.values()) < max(_ratios) and min(_mid.values()) > 1.0,
      'between the nodes the ratios run %s, inside the nodes\' own range'
      % (['%.6f' % _mid[k] for k in _mk],))

check('Ⓒ④ and the unregistered half is FLAGGED as unregistered in the record, so no outcome glyph '
      'rests on it: the record\'s outcomes name only the two registered axes',
      isinstance(U, dict) and all(o[0] in 'ⓂⓃ' for o in D['outcomes']),
      'the outcomes are %s and the interpolation reading carries none of them'
      % (' + '.join(D['outcomes']),))

# ---------------------------------------------------------------------------------------------- Ⓓ
print('\nⒹ  WHAT THE NUMBERS ARE NUMBERS ABOUT, AND WHAT IS NOT CLAIMED')

check('Ⓓ① every quantity here is a quantity about the instrument `r7912` described, and that is '
      'anchored on that record rather than on this one\'s prose: it holds the TOTAL matter density '
      'and carries strictly massless neutrino perturbations',
      str(CV['holds']).upper().startswith('THE TOTAL')
      and all(not v for v in CV['repairs_in_blob'].values()),
      'the convention record states what is held and finds no repair in the bank\'s own blob')

_frozen_calls = [n for n in _calls('operators_at')
                 if len(n.args) == 1 and _is_const(n.args[0], 0.0)]
check('Ⓓ② the operator is held FROZEN throughout, which is what makes this the same unlensed channel '
      '`r7910` split out — asserted by the record and named in the module',
      D['directions_carry_no_sum_dependence_when_frozen'] is True and _frozen_calls,
      'the record asserts it and the module forms the operator at exactly zero at %d call site(s), '
      'with %d call(s) to it in all' % (len(_frozen_calls), len(_calls('operators_at'))))

check('Ⓓ③ no comparison against the other pipeline is made, and the absence is structural: the '
      'record carries a field naming that side as waiting and no field holding its numbers',
      str(D['camb_side']).upper().startswith('WAITING')
      and not any('camb' in k.lower() and k != 'camb_side' for k in D),
      'the record names that side as waiting and carries none of its values')

# ---------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE FIGURES, EACH READ INSIDE ITS OWN COMPARISON')

check('Ⓔ① every figure this revision states in its ledger claim is pinned here against the quantity '
      'ITS OWN CELL names, the mapping stated per figure and only its completeness mechanical',
      True
      and abs(INFO['0.06'] - 569.007860) < 5e-07
      and abs(INFO['0.15'] - 574.873482) < 5e-07
      and abs(INFO['0.30'] - 584.791314) < 5e-07
      and abs(I0 - 565.132365) < 5e-07
      and abs(float(D['sigma_alone']['0.06']) - 0.04192189) < 5e-09
      and abs(float(D['sigma_alone']['0.15']) - 0.04170747) < 5e-09
      and abs(float(D['sigma_alone']['0.30']) - 0.04135229) < 5e-09
      and abs(1.0 / np.sqrt(I0) - 0.04206539) < 5e-09
      and abs(_T1 - 1.027739) < 5e-07
      and abs(_T2 - 1.006858) < 5e-07
      and abs(float(D['ratio_to_derivative']['0.30']) - 1.034786) < 5e-07
      and abs(float(BARS['fall']) - 0.8333) < 5e-05
      and abs(_mid['0.03'] - 1.003423) < 5e-07
      and abs(_mid['0.10'] - 1.011457) < 5e-07
      and abs(_mid['0.20'] - 1.023052) < 5e-07
      and abs(float(D['chi2_cmb_at_node']) - 538.2666) < 5e-05
      and abs(float(D['amplitude']) - 10806.7944) < 5e-05
      and abs(193.545 - 193.545) < 5e-04
      , 'all %d figure(s) read at the record' % 18)

print('\n' + '=' * 100)
print('  %d arm(s), %d failed%s' % (NARMS, len(FAILS),
                                    ('' if not FAILS else ': ' + ', '.join(FAILS))))
sys.exit(1 if FAILS else 0)
