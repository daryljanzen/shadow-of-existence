# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE LENSING HALF CARRIES THE SUM's SUPPRESSION AT EVERY STAGE, AND THE TWO INSTRUMENTS PART
ONLY IN ITS `L`-SHAPE.

COMPUTES: nothing physical, and it pins no model parameter.  The bandpowers were formed elsewhere;
what is re-derived here is the SHAPE of the chain that carries them -- read off the parse trees of
the modules that form it -- and a set of identities over three committed records.
⛭ ** IT READS ONLY TRACKED BYTES. **
** IT PINS AS RESULTS: ** that the bank's own `d ln C_L^phiphi / dSigma` is negative on all
thirty-six entries and grows MONOTONICALLY with `L` at every NONZERO sum -- the zero-sum row's own
finest adjacent step WITHDRAWN at `r7946` ①, which measured the quadrature floor's incoherence
across sums and found that step inside its bound at `Sigma = 0` and clear at every nonzero sum --
so the free-streaming suppression is in the bank and is scale-ordered; that the units stage leaves that response unchanged to
`9.498e-14`, which the resolver's own single-factor refusal makes nearly a theorem; that the
amplitude the CMB half fits FALLS with the sum rather than rising, cancelling none of the
suppression and deepening it by a median `5.01` per cent, so stage (c) carries the whole of stage
(a)'s fall and the chain loses nothing; that thirty-five of thirty-six entries of the two sides'
derivative ratio lie inside `[0.5, 2.0]` with the one excursion `2.4723` at the lowest bandpower and
the largest sum, the ratio falling from low `L` to high at every sum, so the two suppressions part
in SHAPE and not by a factor; that the mass enters the bank's growth scale-dependently, `-7.9086`
per cent at `k = 0.300` against `-4.1681` at `k = 0.005`; and that the term gains `+6.7203` of
`chi2` at the control's FIXED point where it gains `-0.7071` along the profile -- opposite signs and
a factor of `9.50`.
⛔ ** AND THE DRIFT CLAUSE's ANSWER IS A REFUSAL: ** the two modules that assert the `49.8` per cent
normalisation drift state it in prose and compute nothing like it, the quantity their words describe
is `+26.0313` per cent on one grid and `-14.3511` per cent on the other and MONOTONE ON NEITHER,
while the companion figure reproduces exactly at `2.048681`.  The systematic itself is real --
the nine implied normalisations spread `64.5155` and `35.0760` per cent -- so what is refused is the
figure and the word, not the caveat.
⚠ ** AND WHAT IS NOT CLAIMED: ** no repair; one arm and one configuration, with the reference's rows
read as committed at the reference's own point; the separable approximation stands; and WHY the fit
spends the suppression along the profile is not measured here.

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
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7925 = glob.glob(os.path.join(BW, 'r7925_cc66_*'))[0]
R7936 = glob.glob(os.path.join(BW, 'r7936_60_*'))[0]
TAGS4 = ('S000', 'S006', 'S015', 'S030')

ARMS, FAILS = [], []


def arm(name, ok, got=None):
    ARMS.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def src(p):
    return io.open(p, encoding='utf-8').read()


def tree(p):
    return ast.parse(src(p))


def fn(p, name):
    f = [n for n in ast.walk(tree(p)) if isinstance(n, ast.FunctionDef) and n.name == name]
    return f[0] if len(f) == 1 else None


def names_in(node):
    return {n.id for n in ast.walk(node) if isinstance(n, ast.Name)} | \
           {n.attr for n in ast.walk(node) if isinstance(n, ast.Attribute)} | \
           {n.arg for n in ast.walk(node) if isinstance(n, ast.arg)}


print(__doc__)
print('=' * 100)

S = json.loads(src(os.path.join(R7936, 'stages.json')))
D = json.loads(src(os.path.join(R7936, 'drift_definition.json')))
G2 = json.loads(src(os.path.join(R7925, 'two_grids.json')))

A = np.asarray(S['stage_a'], float)
B = np.asarray(S['stage_b'], float)
C = np.asarray(S['stage_c'], float)
dA = np.asarray(S['dlnC_dsum_stage_a'], float)
dB = np.asarray(S['dlnC_dsum_stage_b'], float)
dC = np.asarray(S['dlnC_dsum_stage_c'], float)
damp = np.asarray(S['dln_amp_dsum'], float)
ratio = np.asarray(S['dlnC_ratio'], float)
SUMS = [float(v) for v in S['sums']]
L_AV = [float(v) for v in S['L_av']]

# ── ⓵ the chain's SHAPE, off the parse trees of the modules that form it ─────────────────────────
print('\n  ⓵  THE CHAIN, READ OFF THE PARSE TREES AND NOT OFF ITS PROSE')
print('  ' + '-' * 98)
_clpp = fn(os.path.join(R7846, 'phiphi.py'), 'clpp')
_mass_into_growth = False
if _clpp is not None:
    for node in ast.walk(_clpp):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr == 'GrowthKDep'
                and any(isinstance(a, ast.Name) and a.id == 'mnu_ev' for a in node.args)):
            _mass_into_growth = True
arm('Ⓢ⓵ the generator passes the MASS into the growth and not only into the background: `clpp` '
    'constructs `GrowthKDep` with its own `mnu_ev` argument, read off the call',
    _mass_into_growth, 'clpp constructs GrowthKDep(mnu_ev): %s' % _mass_into_growth)

#: ⛭ the separable approximation as a SHAPE: the parameter factor is built from the direction
#:   coefficients and the four offsets and NEVER from the sum, which is what "Sum-independent
#:   parameter response" means as a fact about the code rather than as a sentence in a docstring
_shape = fn(os.path.join(R7846, 'model6.py'), 'pp_shape')
_fac = [n for n in ast.walk(_shape) if isinstance(n, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == 'fac' for t in n.targets)]
_fac_names = set().union(*[names_in(n.value) for n in _fac]) if _fac else set()
arm('Ⓢ⓶ the parameter factor is built from the direction coefficients and the four offsets and '
    'never from the sum, so the separable approximation is a property of the code and not a '
    'sentence about it',
    bool(_fac_names) and 'sum_ev' not in _fac_names
    and {'pp_g', 'pp_h'} <= _fac_names and 'x4' in _fac_names,
    'the factor is formed from %s' % ', '.join(sorted(n for n in _fac_names
                                                      if n in ('pp_g', 'pp_h', 'x4', 'sum_ev',
                                                               'base'))))

_model = fn(os.path.join(R7846, 'model6.py'), 'pp_model')
_ret = [n for n in ast.walk(_model) if isinstance(n, ast.Return)]
_is_product = any(isinstance(r.value, ast.BinOp) and isinstance(r.value.op, ast.Mult)
                  for r in _ret if r.value is not None)
_amp_in = any('amp_cmb' in names_in(r) for r in _ret) or 'amp_cmb' in names_in(_model)
arm('Ⓢ⓷ what the likelihood scores is a PRODUCT of the fitted amplitude and the shape, so a '
    'logarithmic response decomposes exactly into the two -- which is what makes the stage split '
    'a decomposition and not a difference of two numbers',
    _is_product and _amp_in, 'pp_model returns a product: %s; it calls the amplitude: %s'
    % (_is_product, _amp_in))

_units = fn(os.path.join(R7846, 'model6.py'), '_units')
_refuses = False
if _units is not None:
    for node in ast.walk(_units):
        if not isinstance(node, ast.If):
            continue
        if not any(isinstance(x, ast.Raise) for x in ast.walk(node)):
            continue
        t = node.test
        if (isinstance(t, ast.Compare)
                and any(isinstance(c, ast.Call) and isinstance(c.func, ast.Name)
                        and c.func.id == 'len' for c in ast.walk(t))):
            _refuses = True
arm('Ⓢ⓸ and the resolver REFUSES a grid whose sum nodes do not carry one single primordial factor '
    '-- a raise guarded by a count -- which is what makes the units stage`s inertness in the sum a '
    'theorem rather than a coincidence of this bank',
    _refuses, '_units raises on a counted comparison: %s' % _refuses)

# ── ⓶ the measurements ───────────────────────────────────────────────────────────────────────────
print('\n  ⓶  THE THREE STAGES')
print('  ' + '-' * 98)
#: ⛔⛭ ** THE ZERO-SUM ROW OF THIS ORDERING IS WITHDRAWN, ON `69`'s STANDING RULING AT `r7945` ④
#:   AND `r7946`'s MEASUREMENT OF IT. **  *`r7942` found the banked lensing bandpowers carry a
#:   quadrature floor; `r7944` ④ showed a perfectly COHERENT level error cancels exactly in
#:   `d ln C/dSigma` because the four-sum spline's derivative weights sum to zero, so only the part
#:   that varies ACROSS SUMS survives; `r7946` ① measured that incoherence at `8.363217e-05` from
#:   two tightened points, which propagates to a bound of `0.005947` at `Sigma = 0` and `0.001422`
#:   to `0.008177` at the nonzero sums.  The finest adjacent step of this row at `Sigma = 0` is
#:   `3.130872e-03` -- INSIDE that bound -- while every nonzero sum's finest step is clear.  ⇒ The
#:   ordering is asserted at the nonzero sums, and at `Sigma = 0` the gate asserts the WITHDRAWAL,
#:   because a gate that kept demanding it would be demanding something the instrument cannot
#:   resolve.*
_zero_step = float(np.min(np.abs(np.diff(np.abs(dA[0])))))
_nz_steps = [float(np.min(np.abs(np.diff(np.abs(dA[i]))))) for i in range(1, dA.shape[0])]
arm('Ⓜ⓵ the bank`s own `Sigma` response is negative on all %d entries and its magnitude grows '
    'MONOTONICALLY with `L` at every NONZERO sum, so the suppression is in the bank and is '
    'scale-ordered' % dA.size,
    bool(np.all(dA < 0.0)) and bool(np.all(np.diff(np.abs(dA[1:]), axis=1) > 0.0)),
    'weakest %+.6f, strongest %+.6f; monotone in L at %d of %d sums, the three nonzero ones'
    % (float(dA.max()), float(dA.min()), dA.shape[0] - 1, dA.shape[0]))
arm('Ⓜ⓵ᵃ ⛔ and the ZERO-SUM row is WITHDRAWN rather than dropped: its finest adjacent step is '
    '`3.130872e-03`, inside the `0.005947` bound `r7946` ① measured for the quadrature floor there, '
    'while every nonzero sum`s finest step is clear of its own bound',
    abs(_zero_step - 3.130872e-03) < 5e-9
    and _zero_step < 0.005947 and min(_nz_steps) > 0.001422,
    'zero sum %.6e against the bound 0.005947; the nonzero sums` finest are %s'
    % (_zero_step, ' '.join('%.4e' % v for v in _nz_steps)))
arm('Ⓜ⓵ᵇ and what the withdrawal does NOT touch: the response`s NEGATIVITY, whose weakest entry '
    'clears the largest of the four bounds by better than a factor of ten',
    float(np.min(np.abs(dA))) > 10.0 * 0.008177,
    'weakest |d ln C/dΣ| %.6f against the largest bound 0.008177, a factor of %.2f'
    % (float(np.min(np.abs(dA))), float(np.min(np.abs(dA))) / 0.008177))
#: ⛭ re-derived from the record's own stage arrays rather than taken from its summary: a record
#:   agreeing with its own summary proves nothing about either
_ab = float(np.max(np.abs(dA - dB)))
_fac_ab = A / B
arm('Ⓜ⓶ the units stage leaves the response unchanged to round-off, and the reason is visible in '
    'the arrays: stage (b) is stage (a) divided by ONE constant, the same at every sum and every '
    'bandpower',
    _ab < 1e-12 and float(np.ptp(_fac_ab)) < 1e-6,
    'worst response difference %.3e; the divisor spreads %.3e over %d entries'
    % (_ab, float(np.ptp(_fac_ab)), A.size))

arm('Ⓜ⓷ ⛔ the amplitude FALLS with the sum at every node, so it cancels NONE of the bank`s '
    'suppression and deepens it -- the cancelled fraction is negative at every one of the %d '
    'entries' % ratio.size,
    bool(np.all(damp < 0.0))
    and bool(np.all(np.asarray(S['cancelled_fraction'], float) < 0.0)),
    'd ln amp / dSigma = %s' % ' '.join('%+.5f' % v for v in damp))
#: ⛭ the identity that makes the chain a decomposition, re-derived here from the three arrays
_id = float(np.max(np.abs(dC - (dB + damp[:, None]))))
arm('Ⓜ⓸ and stage (c)`s response IS stage (b)`s plus the amplitude`s, re-derived from the record`s '
    'three arrays, so the amplitude is the ONLY thing between the bank and the score',
    _id < 1e-9, 'worst residual %.3e' % _id)

print('\n  ⓶  AGAINST THE REFERENCE, AND THE SHAPE THEY PART IN')
print('  ' + '-' * 98)
#: the two sides' rows are re-splined HERE, from cc66's own committed bandpowers, so the ratio is
#: not taken on trust from the module that first formed it
from scipy.interpolate import CubicSpline                                    # noqa: E402


def dlog(rows):
    return CubicSpline(np.asarray(SUMS, float), np.log(np.asarray(rows, float)), axis=0)


_cc = np.array([[float(v) for v in G2['rows'][t]['camb']] for t in TAGS4])
_in = np.array([[float(v) for v in G2['rows'][t]['instrument']] for t in TAGS4])
_r2 = np.array([dlog(_in)(s, 1) for s in SUMS]) / np.array([dlog(_cc)(s, 1) for s in SUMS])
arm('Ⓜ⓹ the two sides` derivative ratio re-derived from `cc66`s OWN committed bandpowers '
    'reproduces the record`s exactly, both sides through one spline',
    float(np.max(np.abs(_r2 - ratio))) < 1e-9,
    'worst departure %.3e over %d entries' % (float(np.max(np.abs(_r2 - ratio))), ratio.size))
_out = [(SUMS[i], L_AV[j]) for i in range(ratio.shape[0]) for j in range(ratio.shape[1])
        if not (0.5 <= ratio[i, j] <= 2.0)]
arm('Ⓜ⓺ ⛔ exactly ONE of the %d entries leaves `[0.5, 2.0]`, at the lowest bandpower and the '
    'largest sum -- and the ratio falls from the lowest `L` to the highest at EVERY sum, '
    'monotonically at every nonzero one, so the two suppressions part in SHAPE' % ratio.size,
    len(_out) == 1 and _out[0] == (max(SUMS), min(L_AV))
    and bool(np.all(ratio[:, 0] > ratio[:, -1]))
    and bool(np.all(np.diff(ratio[1:], axis=1) < 0.0)),
    'outside: %s at %.4f;  falls end to end at every sum and monotonically at the three nonzero '
    'ones' % (', '.join('Sigma=%.2f L=%.0f' % x for x in _out), float(ratio.max())))

print('\n  ⓷  THE GROWTH, AND WHERE THE ORDER`S TWO NUMBERS LIVE')
print('  ' + '-' * 98)
_g = S['growth']
_sup = {float(k): float(v) for k, v in _g['suppression_per_cent'].items()}
_klo, _khi = min(_sup), max(_sup)
arm('Ⓜ⓻ the mass enters the growth SCALE-DEPENDENTLY: the massive fraction is nonzero only when '
    'the mass is, a free-streaming scale is formed, and the growth is suppressed more at the small '
    'scale than at the large one',
    float(_g['f_nu_at_0']) == 0.0 and float(_g['f_nu_at_0p30']) > 0.0
    and _sup[_khi] < _sup[_klo] < 0.0 and float(_g['k_fs_at_m_each_0p10']) > 0.0,
    'f_nu 0 -> %.8f;  k_fs %.8f;  %+.4f per cent at k = %.3f against %+.4f at k = %.3f'
    % (float(_g['f_nu_at_0p30']), float(_g['k_fs_at_m_each_0p10']), _sup[_khi], _khi,
       _sup[_klo], _klo))

_fx = float(S['lensing_gain_fixed'])
_pr = float(S['lensing_gain_profile'])
arm('Ⓜ⓼ ⛭ the order`s `-0.71` is a PROFILE reading and the same term at the control`s FIXED point '
    'gains `chi2` instead: the two differ in SIGN and by a factor of nine, so they are facts about '
    'two different objects and a missing suppression cannot be read off either alone',
    _fx > 0.0 > _pr and abs(_fx) > 5.0 * abs(_pr),
    'fixed %+.4f against profile %+.4f, a factor of %.2f' % (_fx, _pr, abs(_fx / _pr)))

#: ⛭ the composite is DERIVED and gitignored, so the receipt asserts the rebuild's own manifest
#:   rather than reading the directory: which bank each of the four sums came from, from the record
_ts = S['tag_source']
arm('Ⓜ⓽ the four sums come from TWO banks, and the record names which -- the zero node from the '
    'carried bank and the three nonzero ones from the hierarchy bank, which is the composite the '
    'limit reads',
    'nufd_only' in _ts['S000'] and all('nuhier' in _ts[t] for t in TAGS4[1:]),
    'S000 <- %s;  the three others <- %s' % (_ts['S000'], _ts['S006']))

# ── ⓸ the drift clause ───────────────────────────────────────────────────────────────────────────
print('\n  ⓸  THE DRIFT CLAUSE')
print('  ' + '-' * 98)
_g1, _g2 = D['rows']['r7846_grid'], D['rows']['limit_bank']
arm('Ⓓ⓵ ⛔ the quantity the claim`s own words describe is neither the claimed figure on either '
    'grid nor MONOTONE on either, and one of the two has the opposite sign',
    abs(float(_g1['end_to_end_per_cent']) - 49.8) > 10.0
    and abs(float(_g2['end_to_end_per_cent']) - 49.8) > 10.0
    and not _g1['monotone'] and not _g2['monotone']
    and float(_g1['end_to_end_per_cent']) * float(_g2['end_to_end_per_cent']) < 0.0,
    '%+.4f per cent and %+.4f per cent against a claimed 49.8, monotone on neither'
    % (float(_g1['end_to_end_per_cent']), float(_g2['end_to_end_per_cent'])))
#: ⛭ re-derived from the record's own nine implied normalisations rather than from its summary
for tag, row in (('r7846`s grid', _g1), ('the limit`s bank', _g2)):
    a = np.asarray(row['implied'], float)
    ends = 100.0 * (a[-1] / a[0] - 1.0)
    spread = 100.0 * (a.max() / a.min() - 1.0)
    arm('Ⓓ⓶ on %s the two figures ARE the nine implied normalisations` own end-to-end change and '
        'spread, re-derived here from them' % tag,
        abs(ends - float(row['end_to_end_per_cent'])) < 1e-9
        and abs(spread - float(row['spread_per_cent'])) < 1e-9,
        'end to end %+.4f, spread %.4f per cent' % (ends, spread))
arm('Ⓓ⓷ the COMPANION figure reproduces exactly, so the pair was not left uncomputed and the '
    'first one`s absence is a gap rather than a convention',
    abs(float(D['chi2_dof_reproduced']) - 2.05) < 5e-3,
    '%.6f against the claimed 2.05' % float(D['chi2_dof_reproduced']))
arm('Ⓓ⓸ ⚠ and the systematic itself is REAL and large on both grids, so what is refused is the '
    'figure and the word and not the caveat',
    float(_g1['spread_per_cent']) > 20.0 and float(_g2['spread_per_cent']) > 20.0,
    'the nine spread %.4f per cent and %.4f per cent'
    % (float(_g1['spread_per_cent']), float(_g2['spread_per_cent'])))

# ── every figure a citing sentence prints, held by its own literal ───────────────────────────────
print('\n  Ⓟ  THE FIGURES THE CITING SENTENCES PRINT')
print('  ' + '-' * 98)
arm('Ⓟ the units stage`s worst response difference is `9.498e-14`',
    abs(_ab - 9.498e-14) < 5e-17, '%.6e' % _ab)
arm('Ⓟ the product identity`s worst residual is `9.259e-14`',
    abs(_id - 9.259e-14) < 5e-17, '%.6e' % _id)
_med = float(np.median(np.asarray(S['cancelled_fraction'], float)))
arm('Ⓟ the amplitude deepens the fall by a median `5.01` per cent',
    abs(-100.0 * _med - 5.01) < 5e-3, '%.6f per cent' % (-100.0 * _med))
arm('Ⓟ the one excursion of the derivative ratio is `2.4723`',
    abs(float(ratio.max()) - 2.4723) < 5e-5, '%.6f' % float(ratio.max()))
arm('Ⓟ the zero row`s single rise is `7.17e-04` in a span of `0.1192`',
    abs(float(S['dlnC_ratio_zero_row_worst_rise']) - 7.17e-4) < 5e-7
    and abs(float(ratio[0, 0] - ratio[0, -1]) - 0.1192) < 5e-5,
    'rise %.2e in a span of %.6f'
    % (float(S['dlnC_ratio_zero_row_worst_rise']), float(ratio[0, 0] - ratio[0, -1])))
arm('Ⓟ the growth is suppressed `7.9086` per cent at the small scale and `4.1681` at the large one',
    abs(_sup[_khi] + 7.9086) < 5e-5 and abs(_sup[_klo] + 4.1681) < 5e-5,
    '%+.6f and %+.6f per cent' % (_sup[_khi], _sup[_klo]))
arm('Ⓟ the massive fraction at `0.30` eV is `0.02250686` and the free-streaming scale `0.05202195`',
    abs(float(_g['f_nu_at_0p30']) - 0.02250686) < 5e-9
    and abs(float(_g['k_fs_at_m_each_0p10']) - 0.05202195) < 5e-9,
    'f_nu %.10f, k_fs %.10f' % (float(_g['f_nu_at_0p30']), float(_g['k_fs_at_m_each_0p10'])))
arm('Ⓟ the term gains `6.7203` of `chi2` at the fixed point and `-0.7071` along the profile, a '
    'factor of `9.50`',
    abs(_fx - 6.7203) < 5e-5 and abs(_pr + 0.7071) < 5e-5
    and abs(abs(_fx / _pr) - 9.50) < 5e-3,
    '%+.6f, %+.6f, factor %.4f' % (_fx, _pr, abs(_fx / _pr)))
arm('Ⓟ the drift`s two measured values are `26.0313` and `-14.3511` per cent',
    abs(float(_g1['end_to_end_per_cent']) - 26.0313) < 5e-5
    and abs(float(_g2['end_to_end_per_cent']) + 14.3511) < 5e-5,
    '%+.6f and %+.6f' % (float(_g1['end_to_end_per_cent']),
                         float(_g2['end_to_end_per_cent'])))
arm('Ⓟ and the nine spread `64.5155` and `35.0760` per cent, against a companion `2.048681`',
    abs(float(_g1['spread_per_cent']) - 64.5155) < 5e-5
    and abs(float(_g2['spread_per_cent']) - 35.0760) < 5e-5
    and abs(float(D['chi2_dof_reproduced']) - 2.048681) < 5e-7,
    '%.6f, %.6f, %.8f' % (float(_g1['spread_per_cent']), float(_g2['spread_per_cent']),
                          float(D['chi2_dof_reproduced'])))
arm('Ⓟ the two wavenumbers the growth is probed at are `0.005` and `0.300`',
    abs(_klo - 0.005) < 5e-6 and abs(_khi - 0.300) < 5e-4, 'k = %.6f and %.6f' % (_klo, _khi))
arm('Ⓟ a limit is `2.71` of `chi2`, and the fixed-point gain is `2.48` times one',
    abs(_fx / 2.71 - 2.48) < 5e-3, '%.6f / 2.71 = %.6f' % (_fx, _fx / 2.71))
arm('Ⓟ the level ratio`s four band means are `1.031385`, `1.031170`, `1.030141` and `1.023150`',
    all(abs(float(a) - b) < 5e-7 for a, b in zip(S['level_ratio_band_mean'],
                                                 (1.031385, 1.031170, 1.030141, 1.023150))),
    ', '.join('%.8f' % float(v) for v in S['level_ratio_band_mean']))

print('\n  ran %d arm(s), %d failed' % (len(ARMS), len(FAILS)))
if FAILS:
    print('  ⛔ ' + '; '.join(FAILS))
sys.exit(1 if FAILS else 0)
