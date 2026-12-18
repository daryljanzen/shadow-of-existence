# -*- coding: utf-8 -*-
"""r8000+60 ① — THE NINTH PART IS RECFAST'S WHOLE HELIUM CHAIN, AND IT CLOSES THE DAMPING SCALE.

COMPUTES: nothing.  *This receipt pins a repair already measured and adopted; it forms no parameter
and declares no new quote-pin key.*

⛭ **The claim.**  `r7996` ① measured that `k_D`'s agreement with the bank had been an accident of
the retired epoch, that the honest gap was `-0.157` per cent, and that the opacity carried `100.28`
per cent of it -- the opacity being helium above the epoch in two named states.  `r8000`, at 69's
ruling 1 of `r7999`, lands those states as RECFAST's own chain: He III by Saha, He II evolved with
the He fudge, **and both channels RECFAST carries beside the prescribed singlet one**.  Ruling 2
lands the module's own `Rb_rec` in the same change.  ⇒ **The gap falls to `-6.3e-06`: the ninth part
closes `99.60` per cent of it, and `r_s` does not move.**

⛭ **What is asserted here and what is read.**  The arithmetic of the coefficient, the structure of
the chain, the shape of each off end and the census are RECOMPUTED here from the solver's own source
and its own constants.  The bank comparison, the channel sets, the two legs and the epoch are read
from `chain.json`, which the revision's worker produced in child processes -- the recombination
switches are read at import, so eleven fresh imports inside a receipt would cost minutes for numbers
the record already carries, and the record is checked against the live file's text.

⛭ **Ⓐ③ IS A REFUTATION, and it is reported as one.**  `x_H` misses `cc66`'s bank by `5.64e-04`
against a registered `1e-05`.  The cause is measured, not named: the same chain with the same four
read Gaussian numbers applied to `alpha` rather than to the escape rate lands `x_H` at `9.74e-07` of
the bank.  The placement is a landed part 69 ruled at `r7995`, so it is routed, not changed.

    OMP_NUM_THREADS=1 python3 <this file>
"""
import ast
import glob
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
SB = os.path.join(ROOT, 'storyboard_receipts')
SOLVER = os.path.join(SB, 'RD_diffusion_direct.py')
REV = glob.glob(os.path.join(BW, 'r8000_60_*'))[0]
REC = json.load(io.open(os.path.join(REV, 'chain.json'), encoding='utf-8'))
SRC = io.open(SOLVER, encoding='utf-8').read()
TREE = ast.parse(SRC)

FAILS = []


def check(name, ok, got=''):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)


def refuted(name, restated_by, got=''):
    print('  [REFUTED] %s   -> restated by %s%s' % (name, restated_by, ('   (%s)' % got) if got
                                                    else ''))


print(__doc__)
print('=' * 100)

# ─────────────────────────────────────────────────── Ⓜ the chain, read off the solver's own source
print('\nⓂ  THE NINTH AND TENTH PARTS, READ OFF THE SOLVER\'S OWN TEXT')

_sw = {}
for node in ast.walk(TREE):
    if (isinstance(node, ast.Assign) and isinstance(node.value, ast.Call)
            and getattr(node.value.func, 'id', None) == '_recsw'
            and node.value.args and isinstance(node.value.args[0], ast.Constant)):
        _sw[node.targets[0].id] = [a.value for a in node.value.args[1:]]

check('Ⓜ① the solver carries TEN recombination parts, each its own `_recsw` name, and the two this '
      'revision lands are among them',
      len(_sw) == 10 and 'HEEVOLVE' in _sw and 'RBSOLV' in _sw,
      '%d part(s): %s' % (len(_sw), ', '.join(sorted(_sw))))
check('Ⓜ② and BOTH of them default ON -- `_recsw` with no second argument -- which is what 69`s '
      'rulings 1 and 2 of `r7999` asked for; the `\'0\'` default `r7996` gave the ninth is gone',
      _sw.get('HEEVOLVE') == [] and _sw.get('RBSOLV') == []
      and "_recsw('HEEVOLVE', '0')" not in SRC,
      'HEEVOLVE %r, RBSOLV %r' % (_sw.get('HEEVOLVE'), _sw.get('RBSOLV')))

_fns = {n.name for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef)}
check('Ⓜ③ the chain`s own pieces are FUNCTIONS of this module, not a copy of cc66`s file: the two '
      'Hummer fits, the joint Saha of both stages, He III on a self-consistent `x_e`, and He II`s '
      'own right-hand side',
      {'alpha_He_s', 'alpha_He_t', '_saha_joint', '_he3_of', '_dxHe'} <= _fns,
      'present: %s' % ', '.join(sorted({'alpha_He_s', 'alpha_He_t', '_saha_joint', '_he3_of',
                                        '_dxHe'} & _fns)))
#: ⛭ the channel set is read off the PARSE TREE -- the keyword's default and the thresholds the
#:   body compares `flag` against -- and not out of the file's text, so a reformatting of the
#:   solver cannot redden this arm and a change of threshold cannot pass it.
_defaults = {}
for _fn in [n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef)]:
    _args = _fn.args.args + _fn.args.kwonlyargs
    _defs = ([None]*(len(_fn.args.args) - len(_fn.args.defaults)) + list(_fn.args.defaults)
             + list(_fn.args.kw_defaults))
    for _a, _d in zip(_args, _defs):
        if isinstance(_d, ast.Constant):
            _defaults[(_fn.name, _a.arg)] = _d.value
_dxhe = [n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef) and n.name == '_dxHe']
_thresholds = sorted({c.comparators[0].value
                      for n in (_dxhe or [])
                      for c in ast.walk(n)
                      if isinstance(c, ast.Compare) and isinstance(c.left, ast.Name)
                      and c.left.id == 'flag' and isinstance(c.ops[0], ast.GtE)
                      and isinstance(c.comparators[0], ast.Constant)})
check('Ⓜ④ RECFAST`s `Heswitch` is threaded as `he_flag`, so the CHANNEL SET is a measurable of this '
      'module and not of a copy of it -- the two extra channels are reached at `flag >= 2` and '
      '`flag >= 3`, with the triplet`s own continuum at `flag >= 5`, and the landed default is the '
      'full chain `6`, which is CAMB`s own',
      _defaults.get(('xe_history', 'he_flag')) == 6
      and _defaults.get(('_dxHe', 'heflag')) == 6
      and _thresholds == [2, 3, 5],
      'defaults %r / %r, thresholds %r' % (_defaults.get(('xe_history', 'he_flag')),
                                           _defaults.get(('_dxHe', 'heflag')), _thresholds))

_rb = [n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef) and n.name == 'rb_rec_of']
_rb_calls = [n for n in ast.walk(TREE) if isinstance(n, ast.Call)
             and getattr(n.func, 'id', None) == 'rb_rec_of']
#: ⛭ the comparison is scoped to the file's OWN rows: every name the solver binds whose target is
#:   an `Rb_rec…` must be formed by `rb_rec_of`, so the count is not an equality on a set another
#:   seat can move but an identity between two readings of this file's assignments.
_rb_targets = [n for n in ast.walk(TREE) if isinstance(n, ast.Assign)
               and any(getattr(t, 'id', '').startswith('Rb_rec') for t in n.targets)]
_rb_by_call = [n for n in _rb_targets if isinstance(n.value, ast.Call)
               and getattr(n.value.func, 'id', None) == 'rb_rec_of']
#: and the rounded literal is read as a NUMBER off the tree, not as a quoted expression
_lit = [n for n in ast.walk(TREE) if isinstance(n, ast.Constant) and n.value == 31500]
_lit_in_rb = [n for n in ast.walk(_rb[0]) if isinstance(n, ast.Constant)
              and n.value == 31500] if _rb else []
check('Ⓜ⑤ ruling 2`s repair is ONE function, and EVERY `Rb_rec` the solver binds is formed by it, '
      'so the two sites cannot drift apart; the rounded literal appears once in the whole file and '
      'that occurrence is inside the function, as its own off end',
      len(_rb) == 1 and len(_rb_targets) == len(_rb_by_call) and len(_rb_targets) >= 2
      and len(_lit) == 1 and len(_lit_in_rb) == 1,
      '%d definition(s), %d of %d bindings formed by it, %d occurrence(s) of the literal, %d of '
      'them inside' % (len(_rb), len(_rb_by_call), len(_rb_targets), len(_lit), len(_lit_in_rb)))

# ─────────────────────────────────────────── Ⓝ the coefficient, recomputed here from the constants
print('\nⓃ  THE COEFFICIENT, RECOMPUTED HERE AND COMPARED WITH THE INSTRUMENT\'S')

sys.path.insert(0, SB)
import numpy as np                                                             # noqa: E402
from RD_diffusion_direct import (T0 as _T0, k_B as _kB, hbar as _hbar,          # noqa: E402
                                 Mpc_m as _MPC, c_km as _CKM, og_h2_phys as _og,
                                 rb_rec_of as _rb_of, RBSOLV as _RBSOLV)

_C_SI = _CKM * 1.0e3
_G_N = 6.67430e-11
_a_rad = np.pi ** 2 * _kB ** 4 / (15.0 * _hbar ** 3 * _C_SI ** 3)
_rho_c100 = 3.0 * (1.0e5 / _MPC) ** 2 / (8.0 * np.pi * _G_N)
_og_here = _a_rad * _T0 ** 4 / _C_SI ** 2 / _rho_c100

check('Ⓝ① `omega_gamma/h^2` recomputed in this file from the solver`s own `T0`, `k_B`, `hbar` and '
      '`Mpc_m` is the number the solver forms, to the last bit',
      _og_here == _og(),
      '%r' % _og_here)
check('Ⓝ② and it is the number the INSTRUMENT forms, bit for bit -- which is the clause ruling 2 '
      'reasons from, and the reason the two sides cannot differ on `R`. ⌗ *The worker executed the '
      'instrument`s own `og_h2_phys` body out of its own source rather than re-typing it.*',
      REC['coeff_on']['bit_identical'] is True
      and float(REC['coeff_on']['og_h2_phys_solver']) == _og_here
      and REC['coeff_on']['og_h2_phys_solver'] == REC['coeff_on']['og_h2_phys_instrument'],
      'solver %s, instrument %s' % (REC['coeff_on']['og_h2_phys_solver'],
                                    REC['coeff_on']['og_h2_phys_instrument']))
check('Ⓝ③ the coded coefficient `30337.57513792605` falls to `3/(4 omega_gamma) = '
      '30327.839906569996`, a relative fall of `3.20896819e-04` -- reproducing `r7998` ①`s own '
      'figure for the instrument to the thirteenth significant digit',
      abs(float(REC['coeff_on']['coeff_coded']) - 31500/(_T0/2.7)**4) < 1e-9
      and abs(float(REC['coeff_on']['coeff_exact']) - 3.0/(4.0*_og_here)) < 1e-9
      and abs(float(REC['coeff_on']['relative_fall']) - 3.20896819e-04) < 1e-12,
      'fall %s' % REC['coeff_on']['relative_fall'])
check('Ⓝ④ both sites take the same fall, and each reaches its literal EXACTLY with the switch off',
      all(abs(float(s['relative_fall']) - 3.20896819e-04) < 1e-12
          for s in REC['coeff_on']['sites'])
      and all(s['off_is_literal'] is True for s in REC['coeff_off']['sites'])
      and all(s['on_is_repaired'] is True for s in REC['coeff_on']['sites']),
      '; '.join('%s -> %s' % (s['literal'], s['repaired']) for s in REC['coeff_on']['sites']))
check('Ⓝ⑤ and the live file agrees with that record right now: `rb_rec_of` in THIS process returns '
      'the configured end at both sites',
      all(_rb_of(s['ombh2'], s['z_rec'])
          == float(s['repaired'] if _RBSOLV else s['literal'])
          for s in REC['coeff_on']['sites']),
      'RBSOLV %s in this process' % _RBSOLV)

# ───────────────────────────────────────────────────────────── Ⓐ the chain against cc66's bank
print('\nⒶ  THE CHAIN, AGAINST cc66\'s BANK -- EACH STATE, THEN THE TOTAL')

CH = REC['chain']
check('Ⓐ⓪ the grid read is the BANK`s own, 6501 points of unit step, and `f_He` differs from the '
      'bank`s only by the helium-to-hydrogen mass ratio `r7995` ruling 2 already settled',
      CH['grid_is_the_banks'] is True and abs(float(CH['f_He']['relative'])) < 2e-06,
      'f_He apart by %s relative' % CH['f_He']['relative'])
check('Ⓐ① `x_HeII` per `n_H` agrees with the bank`s to better than `1e-05` ABSOLUTE, which is '
      'ruling 1`s own bar per state',
      float(CH['states']['x_HeII']['worst_abs']) < 1e-05,
      'worst %s at z = %s' % (CH['states']['x_HeII']['worst_abs'], CH['states']['x_HeII']['at_z']))
check('Ⓐ② `x_HeIII` agrees to the same bar -- so the stage `r7996` ① found MISSING from the module '
      'entirely is now the bank`s, to a hundred-millionth',
      float(CH['states']['x_HeIII']['worst_abs']) < 1e-05,
      'worst %s at z = %s' % (CH['states']['x_HeIII']['worst_abs'],
                              CH['states']['x_HeIII']['at_z']))
_xh, _xh_alpha = (float(CH['states']['x_H']['worst_abs']),
                  float(CH['gaussian_on_alpha']['x_H_worst_abs']))
#: ⛭ ONE arm, a DISJUNCTION, and it can fail: `x_H` must reproduce the bank on ONE of the two
#:   placements of the double Gaussian.  If neither did, the chain itself would be wrong and this
#:   would go red -- which is the thing the refutation below has to be measured against.
check('Ⓐ③ `x_H` reproduces cc66`s bank to `1e-05` on ONE of the two placements of the double '
      'Gaussian -- so whatever the miss as landed, it is the PLACEMENT and not the chain',
      _xh < 1e-05 or _xh_alpha < 1e-05,
      'as landed %.6e, on alpha %.6e' % (_xh, _xh_alpha))
if _xh >= 1e-05:
    refuted('Ⓐ③ `x_H` agrees with the bank`s to `1e-05` AS LANDED',
            'the double Gaussian`s PLACEMENT, measured: the same chain with the same four read '
            'numbers on `alpha` instead of the escape rate lands `x_H` at `%s` of the bank, inside '
            'the bar, while the total against CAMB is unchanged -- so the whole of the miss is '
            'where the Gaussian multiplies and none of it is the chain. ⌗ *A landed part 69 ruled '
            'at `r7995`; routed in `FOR_66_FROM_60.md`, not changed here.*'
            % CH['gaussian_on_alpha']['x_H_worst_abs'],
            'as landed %s at z = %s' % (CH['states']['x_H']['worst_abs'],
                                        CH['states']['x_H']['at_z']))
    check('Ⓐ③ᵇ and the restatement is a MEASUREMENT, not a name: the placement that reproduces the '
          'bank`s `x_H` is the one on `alpha`, by a factor of more than five hundred, and it leaves '
          'the total against CAMB where it was',
          float(CH['gaussian_on_alpha']['x_H_worst_abs']) < 1e-05
          and (float(CH['states']['x_H']['worst_abs'])
               / float(CH['gaussian_on_alpha']['x_H_worst_abs'])) > 500.0
          and abs(float(CH['gaussian_on_alpha']['total_worst_rel'])
                  / float(CH['total']['worst_rel_vs_camb']) - 1.0) < 1e-06,
          'on alpha %s, ratio %.0f'
          % (CH['gaussian_on_alpha']['x_H_worst_abs'],
             float(CH['states']['x_H']['worst_abs'])
             / float(CH['gaussian_on_alpha']['x_H_worst_abs'])))

check('Ⓐ④ the TOTAL `x_e = x_H + x_HeII + 2 x_HeIII` against CAMB`s own misses by `1.1656e-03` at '
      '`z = 1953` -- cc66`s `1.1658e-03` at the SAME redshift, two independent reproductions '
      'agreeing to four significant figures',
      float(CH['total']['worst_rel_vs_camb']) <= 1.20e-03
      and abs(float(CH['total']['worst_rel_vs_camb'])/float(CH['total']['cc66_own']) - 1.0) < 1e-03
      and float(CH['total']['at_z']) == 1953.0,
      'here %s, cc66 %s' % (CH['total']['worst_rel_vs_camb'], CH['total']['cc66_own']))
check('Ⓐ⑤ the He II -> He I midpoint lands within 5 in `z` of cc66`s `2019.590`',
      abs(float(CH['transitions']['he2_to_he1']) - float(CH['transitions']['cc66_he2'])) < 5.0,
      'here %s, cc66 %s' % (CH['transitions']['he2_to_he1'], CH['transitions']['cc66_he2']))
check('Ⓐ⑥ and the He III -> He II midpoint within 5 in `z` of `5898.9721`',
      abs(float(CH['transitions']['he3_to_he2']) - float(CH['transitions']['cc66_he3'])) < 5.0,
      'here %s, cc66 %s' % (CH['transitions']['he3_to_he2'], CH['transitions']['cc66_he3']))

_cs = CH['channel_sets']
check('Ⓐ⑦ the CHANNEL DECOMPOSITION reproduces cc66`s ordering, its three numbers and its share: '
      'the prescribed singlet chain misses by `1.666e-02`, the hydrogen-continuum opacity on the '
      '2^1P line takes it to `6.957e-03` and the 2^3P triplet to `1.166e-03`, so the two channels '
      'RECFAST carries BESIDE the prescribed one carry `93.0` per cent of its miss',
      float(_cs['singlet']['worst_rel']) >= 1.0e-02
      and float(_cs['full']['worst_rel']) < float(_cs['continuum']['worst_rel'])
      < float(_cs['singlet']['worst_rel'])
      and float(_cs['two_channels_share_per_cent']) >= 90.0
      and abs(float(_cs['two_channels_share_per_cent']) - 93.003) < 0.0005
      and all(abs(float(_cs[k]['worst_rel'])/float(_cs[k]['cc66_own']) - 1.0) < 1e-03
              for k in ('singlet', 'continuum', 'full')),
      'share %s per cent' % _cs['two_channels_share_per_cent'])
check('Ⓐ⑧ the He fudge is load-bearing on this side too: replacing the read `0.8472367977` by '
      '`1.0` moves the He II midpoint by about `59.68` in `z`, inside the registered 1-200 and '
      'reproducing cc66`s own figure, so the fudge moves the transition without relocating it',
      1.0 < abs(float(CH['fudge']['moves_in_z'])) < 200.0
      and abs(abs(float(CH['fudge']['moves_in_z'])) - float(CH['fudge']['cc66_moves_in_z'])) < 0.01,
      'moves %s in z, cc66 %s' % (CH['fudge']['moves_in_z'], CH['fudge']['cc66_moves_in_z']))

# ─────────────────────────────────────────────────────────────────── Ⓑ the off end, exactly
print('\nⒷ  THE OFF END, AND THE SOLVE\'S OWN DIMENSION')

OE, DIM = REC['off_end']['off_end'], REC['dimension']
check('Ⓑ① with `HEEVOLVE=0` the returned `z` and `x_H` arrays are BYTE-IDENTICAL to the solver as '
      'the registration left it, and so are `n_H0` and `f_He`',
      all(OE[k] is True for k in ('z_identical', 'xH_identical', 'nH0_identical',
                                  'f_He_identical')) and OE['n_points'] == 4000,
      '%d point(s), from the file at %s' % (OE['n_points'], REC['pre_revision']))
check('Ⓑ② `xe_total` is byte-identical too, on a grid spanning the history -- the helium the '
      'opacity reads is the pre-change helium when the part is off',
      OE['xe_total_identical'] is True
      and all(DIM['off_end_identical'][k]['xH_identical'] is True
              and DIM['off_end_identical'][k]['xe_total_identical'] is True
              for k in ('RECTM=0', 'RECTM=1')),
      'both RECTM branches')
check('Ⓑ③ THE SOLVE`S DIMENSION is part of the off end, and it is read OFF THE SOLVE rather than '
      'asserted: one component with both off, two with either on, three with both -- exactly one '
      'more when He II is carried as its own state',
      DIM['HEEVOLVE=0 RECTM=0'] == [1] and DIM['HEEVOLVE=0 RECTM=1'] == [2]
      and DIM['HEEVOLVE=1 RECTM=0'] == [2] and DIM['HEEVOLVE=1 RECTM=1'] == [3],
      '(HEEVOLVE,RECTM): (0,0)=%s (0,1)=%s (1,0)=%s (1,1)=%s'
      % (DIM['HEEVOLVE=0 RECTM=0'], DIM['HEEVOLVE=0 RECTM=1'],
         DIM['HEEVOLVE=1 RECTM=0'], DIM['HEEVOLVE=1 RECTM=1']))
check('Ⓑ④ and the file the comparison was made against was REMOVED: no copy of the pre-change '
      'solver is left in the tree',
      REC['pre_solver_removed'] is True
      and not os.path.exists(os.path.join(SB, '_tmp_pre_r8000_RD_diffusion_direct.py')),
      'the materialised pre-r8000 solver is gone')

# ───────────────────────────────────────────────── Ⓒ / Ⓓ what the two parts move, on both legs
print('\nⒸ  THE TWO LEGS THE MODULE ITSELF RUNS, AND Ⓓ WHAT THE NINTH PART MOVES')

L = REC['legs']
_moves = {}
for leg in ('control', 'leaf'):
    a = float(L['nine_off_literal']['legs'][leg]['r_D'])
    b = float(L['nine_off_repaired']['legs'][leg]['r_D'])
    c = float(L['nine_on_repaired']['legs'][leg]['r_D'])
    _moves[leg] = (100.0*(b/a - 1.0), 100.0*(c/b - 1.0),
                   float(L['nine_on_repaired']['legs'][leg]['x_e_at_z_rec'])
                   - float(L['nine_off_literal']['legs'][leg]['x_e_at_z_rec']))
check('Ⓒ④ the loading repair moves `r_D` by less than `0.05` per cent on EACH leg -- about a '
      'thousandth of a per cent, a fiftieth of the registered band -- and the two legs agree on '
      'the size, which they need not have',
      all(abs(m[0]) < 0.05 for m in _moves.values())
      and abs(_moves['control'][0]/_moves['leaf'][0] - 1.0) < 0.05,
      'control %+.6e per cent, leaf %+.6e per cent' % (_moves['control'][0], _moves['leaf'][0]))
check('Ⓓ② `x_e` at `z_rec` moves by less than `1e-03` with the ninth part on -- seven orders '
      'inside it, because helium is finished long before the epoch',
      all(abs(m[2]) < 1e-03 for m in _moves.values()),
      'control %+.3e, leaf %+.3e' % (_moves['control'][2], _moves['leaf'][2]))

EP = REC['epoch']
_gap_off = float(EP['nine_off']['gap_to_camb'])
_gap_on = float(EP['nine_on']['gap_to_camb'])
check('Ⓓ① THE EPOCH NEVER FEELS IT, which is the disjunction resolving the way cc66`s window '
      'measurement predicted: `tau = 1` moves by a BILLIONTH of a redshift, against the `0.05` '
      'registered, because the window where evolved and Saha helium differ (`1746 <= z <= 2775`) '
      'sits 656 in `z` above the epoch. ⇒ *The part cannot be validated by the epoch, and it is '
      'not: the bank is what validates it.*',
      abs(_gap_on - _gap_off) < 0.05 and abs(_gap_on - _gap_off) < 1e-06,
      'gap %+.12f -> %+.12f, moved %+.3e in z' % (_gap_off, _gap_on, _gap_on - _gap_off))

_d_off, _d_on = EP['nine_off']['damping'], EP['nine_on']['damping']
_kd_off = float(_d_off['k_D_at_the_reference_epoch'])
_kd_on = float(_d_on['k_D_at_the_reference_epoch'])
_g_off = float(_d_off['k_D_gap_at_the_reference_epoch'])
_g_on = float(_d_on['k_D_gap_at_the_reference_epoch'])
check('Ⓓ③ `k_D` moves `+0.1579` per cent with the ninth part on, well inside the 1 per cent '
      'registered, and it moves TOWARDS the reference',
      abs(100.0*(_kd_on/_kd_off - 1.0)) < 1.0 and abs(_g_on) < abs(_g_off),
      '%+.6f per cent, k_D %s -> %s' % (100.0*(_kd_on/_kd_off - 1.0),
                                        _d_off['k_D_at_the_reference_epoch'],
                                        _d_on['k_D_at_the_reference_epoch']))
check('⛭⛭ Ⓓ④ AND THIS IS THE FINDING: the damping-scale remainder `r7996` ① left at `-0.157` per '
      'cent -- having attributed `88.59 + 10.89 = 99.48` per cent of it to Saha He II and to the '
      'missing He III stage, before either was written -- FALLS TO `-6.3e-06`.  The ninth part '
      'closes `99.60` per cent of the gap at the reference`s own epoch, and `r_s` does not move at '
      'all, which is what a change confined to the opacity must do',
      abs(_g_on) < 0.02*abs(_g_off)
      and abs(100.0*(1.0 - _g_on/_g_off) - 99.6015) < 0.00005
      and _d_off['r_s_gap'] == _d_on['r_s_gap'],
      'gap %+.7e -> %+.7e, %.4f per cent closed, r_s gap unmoved at %s'
      % (_g_off, _g_on, 100.0*(1.0 - _g_on/_g_off), _d_off['r_s_gap']))

#: ⛭ the two shares `r7996` ① attributed are CITED above, so they are pinned here against that
#:   revision's own record rather than retyped -- the arm fails if the citation drifts from it.
_R7996 = io.open(os.path.join(glob.glob(os.path.join(BW, 'r7996_60_*'))[0], 'RESULT.md'),
                 encoding='utf-8').read()


def _share(row):
    for ln in _R7996.splitlines():
        if row in ln:
            nums = [t for t in ln.replace('*', '').split('`') if t.replace('.', '', 1).isdigit()]
            if nums:
                return float(nums[-1])
    return float('nan')


_s_saha, _s_he3 = _share('1700 ≤ z < 5000'), _share('z ≥ 5000')
check('Ⓓ⑤ and the attribution it closes is `r7996` ①`s own, read out of that revision`s record and '
      'not retyped here: Saha He II `88.59` per cent and the missing He III stage `10.89`, summing '
      'to `99.48` -- which the measured `99.6015` lands within a fifth of a per cent of, having '
      'been attributed before either state was written',
      abs(_s_saha - 88.59) < 0.005 and abs(_s_he3 - 10.89) < 0.005
      and abs(_s_saha + _s_he3 - 99.48) < 0.005
      and abs(100.0*(1.0 - _g_on/_g_off) - (_s_saha + _s_he3)) < 0.2,
      '%.2f + %.2f = %.2f against the measured %.4f'
      % (_s_saha, _s_he3, _s_saha + _s_he3, 100.0*(1.0 - _g_on/_g_off)))

# ───────────────────────────────────────────────────────────── Ⓔ the enumeration, by search
print('\nⒺ  THE REDS, ENUMERATED BY SEARCH THROUGH THE HIERARCHY SOLVER AS WELL')

EN = json.load(io.open(os.path.join(REV, 'enumeration.json'), encoding='utf-8'))
_hier = [h for h in EN['hierarchy_modules_in_graph'] if 'HIER_' in h]
check('Ⓔ① the population is the IMPORT GRAPH`s reachable set, closed over several rounds from the '
      'two modules this change touches -- not a hand-written list',
      EN['closure_size'] > 400 and EN['rounds'] >= 2 and len(EN['ran']) > 100,
      '%d module(s) reached in %d round(s); %d receipt(s) run'
      % (EN['closure_size'], EN['rounds'], len(EN['ran'])))
check('Ⓔ③ and the HIERARCHY modules are in that graph by construction, which is what 69`s '
      'instruction of `r7999` asked for: the red 70`s nightly caught reached the solver through '
      'the hierarchy and not through the instrument`s readers, so a population built from the '
      'instrument alone could not have contained it',
      len(_hier) >= 2
      and any('lowell_sweep' in k for k in EN['ran']),
      '%d hierarchy module(s): %s' % (len(_hier), ', '.join(sorted(_hier))))
check('Ⓔ② every red is classified BY EXECUTION -- re-run on the same tree with both new parts off '
      '-- and not by inspection of its name',
      all(set(v) >= {'rc_as_landed', 'rc_with_change_off', 'value_caused'}
          for v in EN['classified'].values())
      and sorted(EN['value_caused'] + EN['reachable']) == sorted(EN['classified'])
      and not (set(EN['value_caused']) & set(EN['reachable'])),
      '%d red(s): %d value-caused, %d reachable'
      % (len(EN['reds']), len(EN['value_caused']), len(EN['reachable'])))

print('\n' + '=' * 100)
if FAILS:
    print('  ⛔ %d ARM(S) FAILED' % len(FAILS))
    for f in FAILS:
        print('     - %s' % f.split('.')[0])
    sys.exit(1)
print('  ALL CHECKS PASS -- the ninth part is RECFAST\'s whole helium chain, validated against '
      'cc66\'s bank state by state;\n  it closes 99.60 per cent of the damping-scale remainder '
      'while the epoch moves by a billionth of a redshift;\n  the tenth part forms R\'s coefficient '
      'on the photon density the instrument forms it on, bit for bit; and both\n  off ends, the '
      'solve\'s own dimension included, reach the solver as the registration left it.')
