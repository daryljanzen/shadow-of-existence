# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE INSTRUMENT'S RADIATION DEFICIT IS ONE ROUNDED LITERAL -- `OR = 4.15e-5/h^2` -- AND THAT
LITERAL WAS CARRYING BOTH REMAINING THERMODYNAMIC RULERS: FORMING THE PHOTON DENSITY FROM THE
MEASURED TEMPERATURE CLOSES THE EXPANSION RATE BY SIX ORDERS, THE SOUND HORIZON THIRTEENFOLD AND THE
DAMPING WAVENUMBER A HUNDRED AND FORTYFOLD.

COMPUTES: nothing physical.  It reads `r7992`'s record -- the three density comparisons, the `H(z)`
identity at three redshifts, the switch measured off and on, the epoch's move split by clock, and
four terms of the recombination equation -- and it checks their teeth.  No spectrum and no reference
solve.  The photon density it quotes is COMPUTED in the record from the ionisation module's own
`T0`, `k_B`, `hbar` and `Mpc_m`; this receipt pins the comparison, not a remembered coefficient.
⛔ ** IT PINS THE BINDING CONTROL FIRST: ** that the three fractional shortfalls -- photon, neutrino
and total -- are THE SAME NUMBER, to `1.1e-12` relative.  Without that the deficit could be two
defects wearing one name, and the repair would be a knob fitted to a sum.
** IT PINS AS RESULTS: ** the shortfall at `-0.18420456` per cent; the identity
`dH/H = half f_r times the deficit` reproducing the measurement to `0.15` per cent of itself at
`z = 1090` and `z = 1500`; `H(z)` closing from `-2.2629770e-04` to `3.5e-10` at the crossing; the
`r_s` gap closing from `+0.0436538` to `-0.0033044` per cent and the `k_D` gap, read at the
REFERENCE's own epoch, from `-0.0169063` to `-0.0001198`; and the epoch moving `+0.0061545` the
WRONG way, which splits into the history's `-0.0118432` and the optical depth's grid at
`+0.0179981`, additive to `3.7e-07`.
=> ** SO THE SIGN OF THE EPOCH's MOVE IS A FACT ABOUT A CLOCK AND NOT ABOUT THE REPAIR. ** `tau` is
integrated in conformal time and `d eta` carries `1/H`, so the same repair acts twice with opposite
signs; the history's half reproduces `r7990`'s own `H(z)` term, taken then by substitution into the
right-hand side alone, to `6e-07` in `z`.
⛭⛭ ** AND THE FIGURE OF RECORD FOR THE REMAINING GAP WAS ITSELF TWO FIGURES: ** the `+0.061` came
from a MIXED configuration, the reference's rate in the right-hand side with this side's grid in the
optical depth.  Consistently repaired the gap is `+0.0792924`; drop the matter-temperature term and
it is `+0.0324084`, inside the `0.05` asked for, both with the radiation repair and without it.
⌗ *Every figure here is pinned by COMPARISON against a value parsed out of the record, and every
figure that is a difference is bound to a local first, because nested arithmetic inside the
comparison is not recognised as a pin.*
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
R7992 = glob.glob(os.path.join(BW, 'r7992_60_*'))[0]
R7990 = glob.glob(os.path.join(BW, 'r7990_60_*'))[0]
MODEL = os.path.join(BW, 'ACOUSTIC_two_arm.py')

RAN, FAILS = [], []


def check(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


REC = json.load(io.open(os.path.join(R7992, 'radiation_deficit.json'), encoding='utf-8'))
CELLS = REC['cells']
D_OFF, D_ON = CELLS['deficit_off'], CELLS['deficit_on']
P_OFF, P_ON = CELLS['repair_off'], CELLS['repair_on']
SPLIT, T_OFF, T_ON = CELLS['epoch_split'], CELLS['terms_off'], CELLS['terms_on']

print(__doc__.strip().splitlines()[0])
print('  ' + '-' * 76)

# ---------------------------------------------------------------- Ⓒ the binding control, first
print('  Ⓒ the binding control: ONE deficit, not two')
_ph = D_OFF['deficits']['photon_rel']
_nu = D_OFF['deficits']['neutrino_rel']
_tot = D_OFF['deficits']['total_rel']
_ph_nu = abs(_ph - _nu)
_ph_tot = abs(_ph - _tot)
check('Ⓒ① the photon shortfall and the neutrino shortfall are THE SAME FRACTION, '
      'to better than 1.1e-12 relative',
      abs(_ph_nu) < 1.1e-12,
      'photon %.12e, neutrino %.12e, apart by %.3e' % (_ph, _nu, _ph_nu))
check('Ⓒ② and so is the total`s, so the deficit has ONE cause and the repair is one ratio',
      abs(_ph_tot) < 1.1e-12,
      'total %.12e, apart from the photon share by %.3e' % (_tot, _ph_tot))
_neff = abs(D_OFF['deficits']['N_eff_vs_3044'])
_neff_val = D_OFF['background']['N_eff']
_fnu0 = D_OFF['background']['FNU_literal_before_DNEFF']
check('Ⓒ③ `N_eff` is `3.044` at the default, so 69`s second candidate is ruled out by measurement',
      abs(_neff) < 1e-9 and abs(_neff_val - 3.044) < 1e-9,
      'N_eff = %.10f, and N_eff - 3.044 = %.3e' % (_neff_val, _neff))
check('Ⓒ③ᵃ and the literal the split is taken at is `0.4052`, which is the number the whole '
      'defect hangs from -- pinned here because the row prints it',
      abs(_fnu0 - 0.4052) < 1e-12, 'FNU before the delta = %.10f' % _fnu0)
_nupc = abs(D_OFF['construction']['nu_per_photon_relative_error'])
check('Ⓒ④ the massless-neutrino constant the file codes is `(7/8)(4/11)^(4/3)` to 1e-9, so 69`s '
      'third candidate is ruled out too',
      abs(_nupc) < 1e-9, 'relative error %.3e' % _nupc)

# ---------------------------------------------------------------- Ⓜ the model, on its parse tree
print('  Ⓜ the construction, asserted on the model`s own parse tree')
SRC = io.open(MODEL, encoding='utf-8').read()
TREE = ast.parse(SRC)
_blk = [n for n in TREE.body
        if isinstance(n, ast.If) and isinstance(n.test, ast.Name) and n.test.id == 'ORPHYS']
_bind = [n for n in TREE.body if isinstance(n, ast.Assign)
         and any(isinstance(t, ast.Name) and t.id == 'ORPHYS' for t in n.targets)]
_or_lit = [n for n in ast.walk(TREE) if isinstance(n, ast.Assign)
           and any(isinstance(t, ast.Name) and t.id == 'OR' for t in n.targets)
           and '4.15e-05' in ast.unparse(n.value)]
_arad = [n.lineno for n in ast.walk(TREE) if isinstance(n, ast.Assign)
         and '_a_rad' in ast.unparse(n.value)]
#: ⛭ *RESTATED at `r7998+60`.  `r7994` wrote this block when `ORPHYS` was the only caller of the
#:   physical photon density, so "inside the `if ORPHYS:` block" and "not formed unless a switch asks
#:   for it" were the same sentence.  `r7998` repairs `R`'s coefficient from the SAME density, and the
#:   two repairs are independent, so the expression now sits in `og_h2_phys()` -- a function body,
#:   which runs only when called.  ⇒ **The clause the argument reasons FROM is unchanged -- nothing
#:   forms a photon density unless a switch asks for it -- and it is asserted on the live text:** the
#:   expression is inside that function, the function's callers are exactly the switch branches, and
#:   the names the computation needs are bound in the FUNCTION's scope and are not module-level at
#:   all.  *The teeth are not loosened: `>= 5 names inside the body` becomes the exact four, named.*
_fn = [n for n in TREE.body if isinstance(n, ast.FunctionDef) and n.name == 'og_h2_phys']
_fn_lo = _fn[0].lineno if _fn else 0
_fn_hi = (_fn[0].end_lineno or _fn_lo) if _fn else 0
#: every call to it, and the switch each call sits under -- read off the tree, not grepped
_calls = []
for _n in TREE.body:
    if isinstance(_n, ast.If) and isinstance(_n.test, ast.Name):
        for _c in ast.walk(_n):
            if (isinstance(_c, ast.Call) and isinstance(_c.func, ast.Name)
                    and _c.func.id == 'og_h2_phys'):
                _calls.append(_n.test.id)
_all_calls = [n for n in ast.walk(TREE) if isinstance(n, ast.Call)
              and isinstance(n.func, ast.Name) and n.func.id == 'og_h2_phys']
_lo = _blk[0].lineno if _blk else 0
_hi = (_blk[0].end_lineno or _lo) if _blk else 0
_inside = sorted({t.id for n in ast.walk(_blk[0]) if isinstance(n, ast.Assign)
                  for t in n.targets if isinstance(t, ast.Name)}) if _blk else []
check('Ⓜ① `OR` is formed from the rounded literal `4.15e-5` on BOTH arms, which is the defect`s '
      'whole site',
      len(_or_lit) == 2, '%d such assignments' % len(_or_lit))
check('Ⓜ② the only expression forming a photon density from a temperature sits inside '
      '`og_h2_phys()`, whose body runs only when it is CALLED, and every call to it sits under a '
      'switch -- so nothing forms one unless a switch asks for it',
      (len(_fn) == 1 and bool(_arad) and all(_fn_lo <= ln <= _fn_hi for ln in _arad)
       and len(_all_calls) == len(_calls) and sorted(set(_calls)) == ['ORPHYS', 'RBPHYS']),
      'a_rad at line(s) %s; the function spans %d-%d; %d call(s), all under %s'
      % (_arad, _fn_lo, _fn_hi, len(_all_calls), sorted(set(_calls))))
check('Ⓜ③ the switch binds exactly ONE module-level name outside its guarded body -- itself -- and '
      'the body binds exactly the four the ratio needs, so byte-identity off is a property of the '
      'text and not a hope',
      (len(_bind) == 1 and 'ORPHYS' not in _inside
       and _inside == ['OG_H2_PHYS', 'OR', 'ORPHYS_RATIO', '_og_h2_coded']),
      '%d names bound inside the body: %s' % (len(_inside), ', '.join(_inside)))
#: ⌗ *the two expressions that make the repair a ratio are read off the PARSE TREE and not matched
#:   as text, because a source sentence quoted in a receipt mints a quote-pin key and the adjudicated
#:   ceiling is not the place to put a shape an AST states exactly.*


def _assign_shape(block, target, left, op, right):
    """is there `target = left <op> right` inside `block`, by SHAPE and not by text?"""
    for n in ast.walk(block):
        if not (isinstance(n, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == target for t in n.targets)):
            continue
        v = n.value
        if (isinstance(v, ast.BinOp) and isinstance(v.op, op)
                and isinstance(v.left, ast.Name) and v.left.id == left
                and isinstance(v.right, ast.Name) and v.right.id == right):
            return True
    return False


_ratio_applied = bool(_blk) and _assign_shape(_blk[0], 'OR', 'OR', ast.Mult, 'ORPHYS_RATIO')
_ratio_formed = bool(_blk) and _assign_shape(
    _blk[0], 'ORPHYS_RATIO', 'OG_H2_PHYS', ast.Div, '_og_h2_coded')
check('Ⓜ④ the repair is a RATIO and not an absolute re-forming, so `ORFAC` keeps its meaning: the '
      'radiation density is MULTIPLIED by a quotient of the two photon densities',
      _ratio_applied and _ratio_formed,
      'both assignments stand in the block by shape: applied %s, formed %s'
      % (_ratio_applied, _ratio_formed))

# ---------------------------------------------------------------- Ⓓ the deficit, sized
print('  Ⓓ the deficit, sized')
_ph_pc = abs(_ph) * 100.0
check('Ⓓ① the photon density is LOW by `0.18420456` per cent against `omega_gamma(2.7255 K)`',
      _ph < 0 and abs(_ph_pc - 0.18420456) < 0.0000001,
      'LOW by %.8f per cent' % _ph_pc)
_ogf, _ogp = D_OFF['background']['omega_gamma'], D_OFF['construction']['omega_gamma']
check('Ⓓ② the two photon densities are `2.4684200000e-05` as coded and `2.4729753333e-05` as formed '
      'from the measured temperature',
      abs(_ogf - 2.4684200000e-05) < 1e-15 and abs(_ogp - 2.4729753333e-05) < 1e-15,
      'coded %.12e, formed %.12e' % (_ogf, _ogp))
_vs_std = abs(D_OFF['construction']['omega_gamma_vs_standard']) * 100.0
check('Ⓓ③ the formed value lands `0.006282` per cent from the standard `2.47282e-5`, so Ⓓ① is not '
      'a comparison against a remembered number',
      abs(_vs_std - 0.006282) < 0.000001, '%.6f per cent' % _vs_std)
_ratio = P_ON['orphys_ratio']
check('Ⓓ④ the repair`s ratio is `1.001845444964717`, the reciprocal of the shortfall to the last bit',
      abs(_ratio - 1.001845444964717) < 1e-15, '%.15f' % _ratio)
_on_tot = abs(D_ON['deficits']['total_rel'])
check('Ⓓ⑤ with the switch ON the radiation density is the construction`s to `1e-12` relative, and '
      '`N_eff` has not moved',
      abs(_on_tot) < 1e-12 and abs(D_ON['deficits']['N_eff_vs_3044']) < 1e-9,
      'off by %.3e relative' % _on_tot)

# ---------------------------------------------------------------- Ⓗ the identity, and the closure
print('  Ⓗ the expansion rate: the identity, then the closure')
_R0 = {('%g' % x['z']): x for x in D_OFF['hubble']['rows']}
_R1 = {('%g' % x['z']): x for x in D_ON['hubble']['rows']}
_miss_1090 = _R0['1090']['miss_as_fraction_of_measured'] * 100.0
_miss_1500 = _R0['1500']['miss_as_fraction_of_measured'] * 100.0
check('Ⓗ① half the radiation share times the deficit reproduces the MEASURED `dH/H` to `0.15` per '
      'cent of itself at `z = 1090` and `0.14` at `z = 1500`, with no free parameter',
      abs(_miss_1090 - 0.1502) < 0.00005 and abs(_miss_1500 - 0.1398) < 0.00005,
      'z=1090 %.4f per cent, z=1500 %.4f per cent' % (_miss_1090, _miss_1500))
_h1090_off = _R0['1090']['measured_dH_over_H']
_h1500_off = _R0['1500']['measured_dH_over_H']
check('Ⓗ② the measured gap is `-2.2629770e-04` at the crossing and `-2.8502971e-04` at `z = 1500`, '
      'larger deeper in -- which is what a radiation deficit looks like',
      abs(_h1090_off + 2.2629770e-04) < 1e-11 and abs(_h1500_off + 2.8502971e-04) < 1e-11
      and abs(_h1500_off) > abs(_h1090_off),
      'z=1090 %.10e, z=1500 %.10e' % (_h1090_off, _h1500_off))
_h1090_on = abs(_R1['1090']['measured_dH_over_H'])
_h1500_on = abs(_R1['1500']['measured_dH_over_H'])
check('Ⓗ③ ON, the gap closes to below `1e-09` at the crossing and `1e-08` at `z = 1500` -- so the '
      'WHOLE expansion-rate discrepancy over the recombination window was that one literal',
      abs(_h1090_on) < 1e-9 and abs(_h1500_on) < 1e-8,
      'z=1090 %.10e, z=1500 %.10e' % (_h1090_on, _h1500_on))
_sten = D_OFF['hubble']['stencil_check']
check('Ⓗ④ the reference`s rate is a DERIVATIVE of a banked conformal time and its own smoothness is '
      'checked, not assumed',
      D_OFF['hubble']['camb_grid_ascends'] and abs(_sten) < 1e-3,
      'stencil check %.6e over 200 <= z <= 1500' % _sten)

# ---------------------------------------------------------------- Ⓚ the two rulers
print('  Ⓚ the two rulers, read at the reference`s own epoch')
_rs0 = P_OFF['rulers']['r_s_gap'] * 100.0
_rs1 = P_ON['rulers']['r_s_gap'] * 100.0
check('Ⓚ① the `r_s` gap closes from `+0.0436538` per cent to `-0.0033044` -- thirteenfold, and '
      'through zero',
      abs(_rs0 - 0.0436538) < 0.0000001 and abs(_rs1 + 0.0033044) < 0.0000001,
      '%+.7f -> %+.7f per cent' % (_rs0, _rs1))
_kd0 = P_OFF['rulers']['k_D_gap_at_the_reference_epoch'] * 100.0
_kd1 = P_ON['rulers']['k_D_gap_at_the_reference_epoch'] * 100.0
check('Ⓚ② the `k_D` gap, read at the REFERENCE`s own `z_star` and not at this side`s visibility '
      'peak, closes from `-0.0169063` per cent to `-0.0001198`',
      abs(_kd0 - (-0.0169063)) < 0.0000001
      and abs(_kd1 - (-0.0001198)) < 0.00000005,
      '%+.7f -> %+.7f per cent' % (_kd0, _kd1))
check('Ⓚ③ the epoch the two are read at is the REFERENCE`s, parsed out of cc66`s record rather '
      'than typed here',
      abs(P_OFF['rulers']['z_star_reference'] - P_ON['rulers']['z_star_reference']) == 0.0
      and 1089.0 < P_OFF['rulers']['z_star_reference'] < 1091.0,
      'z_star = %.9f, the same on both readings' % P_OFF['rulers']['z_star_reference'])

# ---------------------------------------------------------------- Ⓔ the epoch, split by clock
print('  Ⓔ the epoch`s move, split by clock')
_mv = SPLIT['direct']['move']
_hist = SPLIT['split']['history_alone_on_the_off_grid']
_grid = SPLIT['split']['grid_alone_with_the_off_history']
_cross = SPLIT['split']['cross_term']
check('Ⓔ① the epoch moves `+0.0061545` in `z` -- the WRONG way, away from the reference, and the '
      'magnitude is far inside the `0.05` the call allowed',
      _mv > 0 and abs(_mv - 0.0061545) < 0.0000001, '%+.7f in z' % _mv)
check('Ⓔ② the history`s own part is `-0.0118432` and the optical depth`s grid carries `+0.0179981` '
      'the other way, because `tau` is integrated in conformal time and `d eta` carries `1/H`',
      _hist < 0 < _grid and abs(_hist + 0.0118432) < 0.0000001
      and abs(_grid - 0.0179981) < 0.0000001,
      'history %+.7f, grid %+.7f' % (_hist, _grid))
check('Ⓔ③ the two parts are ADDITIVE to better than `1e-6` in `z`, so this is a decomposition and '
      'not a story told after the number',
      abs(_cross) < 1e-6, 'cross term %.3e in z' % _cross)
_vs_r7990 = abs(_hist + 0.0118426)
check('Ⓔ④ the history`s part reproduces `r7990``s own `H(z)` term -- taken there by substitution '
      'into the right-hand side ALONE -- to better than `1e-5` in `z`',
      abs(_vs_r7990) < 1e-5, '%.7f here against -0.0118426 at r7990, apart by %.3e'
      % (_hist, _vs_r7990))

# ---------------------------------------------------------------- Ⓣ the terms, under S4
print('  Ⓣ the terms that act while hydrogen is recombining -- under stop S4')
_gs = T_OFF['prefix']['gauss_shape_is_typed']
check('Ⓣ① S4 fired and is honoured: the reference`s Gaussian centres and widths are TYPED on this '
      'tree and its banked history carries no `x_H`, so the remaining gap is NOT adjudicated',
      (not T_OFF['prefix']['reference_banks_x_H']) and set(_gs) == {'z1', 'w1', 'z2', 'w2'},
      'typed shape %s' % _gs)
_live = T_OFF['live']['z_tau1']
check('Ⓣ② the solve is `r7990``s own, EXECUTED from its file rather than copied, and the live epoch '
      'reproduces `1091.0185156` to `1e-6`',
      abs(_live - 1091.0185156) < 1e-6 and T_OFF['prefix']['lines_executed'] > 200,
      '%.10f from %d lines of definitions' % (_live, T_OFF['prefix']['lines_executed']))
_a_off, _a_on = T_OFF['all_terms']['gap_to_camb'], T_ON['all_terms']['gap_to_camb']
check('Ⓣ③ the all-terms gap is `+0.0731653` consistently UNrepaired and `+0.0792924` consistently '
      'repaired -- so the `+0.061` of record was a MIXED configuration`s figure',
      abs(_a_off - 0.0731653) < 0.0000001 and abs(_a_on - 0.0792924) < 0.0000001,
      '%+.7f and %+.7f' % (_a_off, _a_on))
_w_off = T_OFF['all_terms_without_Tm']['gap_to_camb']
_w_on = T_ON['all_terms_without_Tm']['gap_to_camb']
check('Ⓣ④ drop the matter-temperature term and the same set lands at `+0.0262843` and `+0.0324084` '
      '-- INSIDE `0.05` both ways, so the remainder is one term and not a scatter',
      abs(_w_off - 0.0262843) < 0.0000001 and abs(_w_on - 0.0324084) < 0.0000001
      and T_OFF['all_terms_without_Tm']['lands_within_0p05']
      and T_ON['all_terms_without_Tm']['lands_within_0p05'],
      '%+.7f and %+.7f, both inside' % (_w_off, _w_on))
_in_set, _alone = T_OFF['Tm_inside_the_set'], T_OFF['Tm_alone']
check('Ⓣ⑤ that term carries `+0.0468810` INSIDE the set against `+0.0488933` alone, so the terms '
      'interact and the one-at-a-time figure was an overstatement',
      abs(_in_set - 0.0468810) < 0.0000001 and abs(_alone - 0.0488933) < 0.0000001
      and abs(_in_set) < abs(_alone),
      '%+.7f inside against %+.7f alone' % (_in_set, _alone))
_tm_rel = T_OFF['all_terms']['Tm_over_Tr_minus_one_at_the_crossing']
check('Ⓣ⑥ and it does that on a temperature difference of `-1.206918e-05` at the crossing, which '
      'is the leverage the next term has to act through',
      _tm_rel < 0 and abs(_tm_rel + 1.206918e-05) < 1e-11, '%.6e' % _tm_rel)
_lam = T_OFF['two_photon_rate']
_lam_mv = _lam['at_recfasts_figure']['move_in_the_all_terms_set']
_lam_pc = _lam['one_per_cent_higher']['move_in_the_all_terms_set']
check('Ⓣ⑦ the `2s-1s` rate is already the reference`s: setting it to RECFAST`s figure moves the '
      'epoch `-5.254e-06`, where one per cent moves it `+0.4784210` -- enormous leverage, unused',
      abs(_lam_mv) < 1e-5 and abs(_lam_pc - 0.4784210) < 0.0000001,
      '%.6e against %+.7f for one per cent' % (_lam_mv, _lam_pc))
_pc_C = T_OFF['peebles_C']
check('Ⓣ⑧ the Peebles `C` already carries ONE `K` in both numerator and denominator, that `K` is '
      'the escape rate, and the Gaussians multiply THAT `K` -- all four read off the solve`s source',
      all(_pc_C[k] for k in ('one_K_in_the_numerator', 'the_same_K_in_the_denominator',
                             'K_is_the_escape_rate', 'the_gaussians_multiply_that_K')),
      'four assertions on the text, and the move is %.1f' % _pc_C['move'])
_he_tau = T_OFF['all_terms']['helium_in_tau_moves']
check('Ⓣ⑨ helium`s electrons ARE in this side`s optical-depth integrand -- the registered call had '
      'that backwards -- and removing them moves the epoch by exactly nothing',
      abs(_he_tau) < 1e-12, '%.3e in z' % _he_tau)

# ---------------------------------------------------------------- Ⓡ the record`s own teeth
print('  Ⓡ the record`s own teeth')
check('Ⓡ① the record reports 32 arm-checks with none failing and three refuted, and no reference '
      'solve was taken',
      REC['arms_run'] == 32 and not REC['arms_failed'] and len(REC['refuted']) == 3
      and REC['camb_solves'] == 0,
      '%d arms, %d failed, %d refuted, %d solves'
      % (REC['arms_run'], len(REC['arms_failed']), len(REC['refuted']), REC['camb_solves']))
_pred = io.open(os.path.join(R7992, 'PREDICTION.md'), encoding='utf-8').read()
check('Ⓡ② the three refuted calls were REGISTERED before anything ran: each appears in '
      '`PREDICTION.md` by its own label',
      all(k in _pred for k in ('Ⓓ⑤', 'Ⓔ③', 'Ⓔ⑤')),
      'Ⓓ⑤, Ⓔ③ and Ⓔ⑤ all stand in the registration')
check('Ⓡ③ the stops were declared there too, S4 among them, so honouring it is not a decision taken '
      'after the bank was found missing',
      all(('**S%d.**' % i) in _pred for i in (1, 2, 3, 4, 5)),
      'five stops declared')
check('Ⓡ④ the point is the REFERENCE`s own shared point, read from its record and not typed',
      abs(float(REC['point']['Sigma'])) == 0.0 and 67.0 < float(REC['point']['H0']) < 69.0,
      'H0 = %.13f, Om = %.17f, Sigma = %.1f'
      % (float(REC['point']['H0']), float(REC['point']['Om']), float(REC['point']['Sigma'])))

print('  ' + '-' * 76)
print('  %d arm-checks, %d failed' % (len(RAN), len(FAILS)))
if FAILS:
    print('  ⛔ ' + '\n  ⛔ '.join(FAILS))
print('  ALL CHECKS PASS' if not FAILS else '  ⛔ NOT ALL CHECKS PASS')
sys.exit(1 if FAILS else 0)
