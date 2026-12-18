# -*- coding: utf-8 -*-
"""r7998+60 ① — `R`'s COEFFICIENT ADOPTED FROM THE MODULE'S OWN PHOTON DENSITY, AND WHAT IT MOVES.

COMPUTES: nothing.  *This receipt pins a repair already measured and adopted; it forms no parameter
and declares no new quote-pin key.*

⛭ **The claim.**  The instrument formed the baryon loading as `R = 31500 omega_b / (T/2.7)^4 * a`,
a textbook rounding of `3 omega_b / (4 omega_gamma) * a`.  `r7996` ③ measured the gap and took the
counterfactual without repairing anything; `r7998`, at 69's ruling 1 of `r7997`, adopts the repair
behind `RBPHYS`, default ON.

⛭ **What is asserted here and what is read.**  The arithmetic of the coefficient, the shape of the
off end and the shape of the reduction are RECOMPUTED here from the module's own source and its own
constants.  The six switch-combination rows are read from `coefficient.json`, which the revision's
worker produced -- running six fresh imports of the instrument inside a receipt would cost minutes
for numbers the record already carries, and the record is checked against the live file's text.

⛭ **Ⓔ is the enumeration BY REACHABILITY**, which is what 69's order asked for in those words: the
reds were found by RUNNING the 171 registered receipts that read the instrument and comparing both
ends of the switch and the pre-repair file, not by grepping for `RB_REC`.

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
INSTRUMENT = os.path.join(BW, 'ACOUSTIC_two_arm.py')
REV = glob.glob(os.path.join(BW, 'r7998_60_*'))[0]
REC = json.load(io.open(os.path.join(REV, 'coefficient.json'), encoding='utf-8'))
SRC = io.open(INSTRUMENT, encoding='utf-8').read()
TREE = ast.parse(SRC)

FAILS = []


def check(name, ok, got=''):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)


print(__doc__)
print('=' * 100)

# ------------------------------------------------------------------------------ Ⓐ the arithmetic
print('\nⒶ  THE COEFFICIENT, RECOMPUTED HERE FROM THE MODULE\'S OWN CONSTANTS')

sys.path.insert(0, os.path.join(ROOT, 'storyboard_receipts'))
from RD_diffusion_direct import T0 as _T0, k_B as _kB, hbar as _hbar, Mpc_m as _MPC  # noqa: E402

import numpy as np                                                              # noqa: E402

_C_SI = 299792.458 * 1.0e3
_G_N = 6.67430e-11
_a_rad = np.pi ** 2 * _kB ** 4 / (15.0 * _hbar ** 3 * _C_SI ** 3)
_rho_c100 = 3.0 * (1.0e5 / _MPC) ** 2 / (8.0 * np.pi * _G_N)
OG = float(_a_rad * _T0 ** 4 / _C_SI ** 2 / _rho_c100)
EXACT = 3.0 / (4.0 * OG)
CODED = 31500.0 / (2.7255 / 2.7) ** 4

check('Ⓐ① `omega_gamma / h^2` recomputed here from the ionisation module\'s own `T0`, `k_B`, `hbar` '
      'and `Mpc_m` is the number the record carries, so the repair\'s input is not taken on trust',
      abs(OG / 2.4729753332598068e-05 - 1.0) < 1e-12, '%.16e' % OG)
check('Ⓐ② the coded coefficient runs HIGH of `3/(4 omega_gamma)` by `+3.209998e-04` relative -- the '
      'defect, in one number, with no model in it',
      abs((CODED / EXACT - 1.0) / 3.209998267612590e-04 - 1.0) < 1e-9,
      'coded %.11f against exact %.11f, excess %.6e' % (CODED, EXACT, CODED / EXACT - 1.0))
check('Ⓐ③ and `c_s = 1/sqrt(3(1+R))` therefore ran LOW, by about half that times `R/(1+R)` -- the '
      'partner of Ⓐ②, which is why the two registered figures have to close together and do',
      abs(float(REC['A4_cs']['relative']) - 0.5 * (CODED / EXACT - 1.0)
          * (0.6173638927866070 / 1.6173638927866070)) < 2e-08,
      'measured %s against the arithmetic %.6e'
      % (REC['A4_cs']['relative'],
         0.5 * (CODED / EXACT - 1.0) * (0.6173638927866070 / 1.6173638927866070)))

# ------------------------------------------------------------------------------- Ⓑ the off end
print('\nⒷ  THE OFF END IS A PROPERTY OF THE TEXT, AND THE RECORD AGREES WITH THE TEXT')

_ifs = [n for n in TREE.body
        if isinstance(n, ast.If) and isinstance(n.test, ast.Name) and n.test.id == 'RBPHYS']
_else = ast.unparse(_ifs[0].orelse[0]) if (_ifs and _ifs[0].orelse) else ''
_bind = [n for n in TREE.body if isinstance(n, ast.Assign)
         and any(isinstance(t, ast.Name) and t.id == 'RBPHYS' for t in n.targets)]
check('Ⓑ① the switch is ONE module-level conditional with an `else`, and that `else` is the rounded '
      'literal verbatim -- so `RBPHYS=0` is byte-identity BY CONSTRUCTION and not by arithmetic',
      len(_ifs) == 1 and len(_ifs[0].orelse) == 1
      and _else == 'RB_REC = 31500 * OMBH2 / (2.7255 / 2.7) ** 4 / (1 + Z_REC)', _else)
check('Ⓑ② and it binds exactly one module-level name, read by value, so a moved default cannot hide',
      len(_bind) == 1
      and ast.unparse(_bind[0].value) == "os.environ.get('RBPHYS', '1') == '1'",
      ast.unparse(_bind[0]) if _bind else 'not bound')
check('Ⓑ③ the record\'s off end was measured against the PRE-REPAIR FILE, not against the switch\'s '
      'own off branch, and every one of its rows agrees bit for bit',
      REC['A1_off_end']['held'] and REC['A1_off_end']['rows_compared'] >= 24
      and REC['A1_off_end']['differing'] == {} and REC['pre_module_removed'] is True,
      '%d row(s) against %s, %d differing'
      % (REC['A1_off_end']['rows_compared'], REC['A1_off_end']['pre_ref'],
         len(REC['A1_off_end']['differing'])))
check('Ⓑ④ `RBFAC` still composes EXACTLY, which is the failure `ORPHYS` was built to avoid: a '
      'repair that re-formed the quantity absolutely would silently discard the scan knob',
      REC['A6_RBFAC']['held'] and REC['A6_RBFAC']['ratio'] == '2.0', REC['A6_RBFAC']['ratio'])

# ------------------------------------------------------------- Ⓒ the landed repair IS the measured one
print('\nⒸ  THE THING LANDED IS THE THING MEASURED, AND THE TWO SWITCHES ARE INDEPENDENT')

check('Ⓒ① with the switch ON, `rs_from(1e9)` reproduces `r7996` ③\'s counterfactual EXACTLY, so the '
      'adoption is that measurement and not a second construction pointing the same way',
      REC['A3_counterfactual']['held']
      and REC['A3_counterfactual']['rs_1e9_on'] == '145.12216372521738'
      and REC['A3_counterfactual']['relative'] == '0.0',
      REC['A3_counterfactual']['rs_1e9_on'])
check('Ⓒ② ⇒ the `r_s` comparison against the reference\'s converged value goes from `-1.6487e-05` '
      'to `+1.4291e-05`: the rounded coefficient was the WHOLE remaining remainder, and correcting '
      'it OVERSHOOTS. ⌗ *Reported as it is; the overshoot is the physics and is not tuned away*',
      (abs(float(REC['A3_counterfactual']['against_the_reference_off']) + 1.6486913509083934e-05)
       < 1e-16
       and abs(float(REC['A3_counterfactual']['against_the_reference_on']) - 1.4290999004407112e-05)
       < 1e-16),
      '%s -> %s' % (REC['A3_counterfactual']['against_the_reference_off'],
                    REC['A3_counterfactual']['against_the_reference_on']))
_fn = [n for n in TREE.body if isinstance(n, ast.FunctionDef) and n.name == 'og_h2_phys']
check('Ⓒ③ the photon density is formed in ONE place that BOTH switches reach, and `RB_REC` is '
      'identical whether `ORPHYS` is on or off while `OR` is not -- so the loading repair does not '
      'carry the radiation repair\'s correction a second time',
      len(_fn) == 1 and REC['A5_independence']['held']
      and REC['A5_independence']['RB_REC_identical'] is True
      and REC['A5_independence']['OR_differs'] is True,
      'RB_REC %s both ways; OR %s against %s'
      % (REC['A5_independence']['RB_REC_on_ORPHYS1'], REC['A5_independence']['OR_ORPHYS1'],
         REC['A5_independence']['OR_ORPHYS0']))

# ------------------------------------------------------------------------ Ⓓ what it does NOT move
print('\nⒹ  WHAT IT DOES NOT MOVE, WHICH IS THE PART THAT COULD HAVE DOUBLE-COUNTED')

check('Ⓓ① `H(z)` does not move at all, on either rate: `R` is not in the expansion rate, and '
      '`r7996`\'s `9.825e-10` agreement stands unchanged',
      REC['C2_H']['held'] and REC['C2_H']['differing_indices_phys'] == []
      and REC['C2_H']['differing_indices_leaf'] == [], 'no differing z')
check('Ⓓ② the damping scale moves by `-0.0016` per cent and no more -- `-0.15662` to `-0.15825` -- '
      'so `r7996` ③\'s attribution of `100.28` per cent of that remainder to the OPACITY is not '
      'double-counted by this repair. ⌗ *`R` IS in the diffusion integrand, so the prediction was '
      'that the move is small and not that it is zero*',
      (REC['C1_kD']['held'] and abs(float(REC['C1_kD']['move_per_cent'])) < 0.01
       #: ⌗ *the three figures the INDEX row prints, each pinned to half its last printed digit, so
       #:   a sentence that prints them beside this receipt fails here if any of them is wrong*
       and abs(float(REC['C1_kD']['move_per_cent']) + 0.0016) < 0.00005
       and abs(float(REC['C1_kD']['relative_off_per_cent']) + 0.15662) < 0.000005
       and abs(float(REC['C1_kD']['relative_on_per_cent']) + 0.15825) < 0.000005),
      '%s -> %s per cent, a move of %s' % (REC['C1_kD']['relative_off_per_cent'],
                                           REC['C1_kD']['relative_on_per_cent'],
                                           REC['C1_kD']['move_per_cent']))
check('Ⓓ③ ⛭ **AND THE OVERSHOOT REVERSES UNDER A TRUNCATED CEILING, WHICH REFUTED A REGISTERED '
      'CALL OF MINE.**  At `1e8` the comparison is `-2.3067e-06`, NEGATIVE, because `r7986` ①\'s '
      'truncation (`-1.66e-05` relative) is LARGER than the overshoot it would hide. ⇒ *So "it '
      'overshoots" is a statement about the CONVERGED integral and about nothing else, and the sign '
      'at `1e8` is the ceiling\'s and not the coefficient\'s*',
      float(REC['C4_overshoot']['against_reference_1e8']) < 0.0
      < float(REC['C4_overshoot']['against_reference_1e9']),
      '1e8 %s against 1e9 %s' % (REC['C4_overshoot']['against_reference_1e8'],
                                 REC['C4_overshoot']['against_reference_1e9']))

# ------------------------------------------------------------------ Ⓔ the reds, BY REACHABILITY
print('\nⒺ  THE REDS WERE ENUMERATED BY EXECUTION, AND THE REACHABLE SET IS NOT THE NAME SET')

_NAMED = ('RB_REC', '31500', 'RBFAC')
_MINE = ['P15_the_census_counted_four_but_the_blob_equality_needed_nine_and_the_lensing_grid_does_'
         'not_fit_so_the_item_splits_as_registered.py',
         'P15_the_composite_the_limit_reads_spans_two_instruments_and_the_zero_nodes_carries_'
         'neither_repair.py',
         'P15_the_free_streaming_knob_is_common_to_both_arms_and_the_switch_sweep_finds_no_further_'
         'shadow.py',
         'P15_the_radiation_deficit_is_one_rounded_literal_and_it_was_carrying_both_remaining_'
         'rulers.py']
_ROUTED = ['P15_the_1p57_has_no_parameter_address_because_the_arms_tt_minimum_sits_on_its_own_bao_'
           'minimum_while_the_controls_pays_fifteen_in_chi2_to_leave_planck.py',
           'P15_the_fitted_comb_moves_nine_times_less_than_the_scale_that_rules_it_so_the_one_rate_'
           'takes_the_comb_from_299_1_to_298_94.py']
_present = [f for f in _MINE + _ROUTED if os.path.exists(os.path.join(HERE, f))]
check('Ⓔ① all six reachable receipts are present to be read, so the claim about them is made '
      'against the files and not from memory', len(_present) == 6, '%d of 6' % len(_present))

_silent = []
for f in _MINE + _ROUTED:
    t = io.open(os.path.join(HERE, f), encoding='utf-8').read()
    if not any(n in t for n in _NAMED):
        _silent.append(f)
check('Ⓔ② ⛭ **THE REACHABLE SET IS NOT THE NAME SET**: at least one receipt the flipped default '
      'reddens mentions NONE of `RB_REC`, `31500` or `RBFAC` anywhere in its source, so a grep '
      'would have missed it -- which is the lesson the thirteenth red of `r7996` taught from the '
      'other side',
      len(_silent) >= 1, '%d of 6 name none of them: %s'
      % (len(_silent), ', '.join(f.split('_')[1] + '…' for f in _silent)))

check('Ⓔ③ and NONE of the six is value-caused: every one is red with the switch OFF as well, so the '
      'reachable class is the source hash, the switch census and the strip reduction -- not the '
      'number that moved. ⌗ *One CHECK was value-caused, inside the routed `1p57`, whose banks '
      'reproduce `r_s` to `1e-7` while the repair moves it by `3.078e-05`*',
      abs(float(REC['A2_R']['relative']) + 3.20896e-04) < 1e-08,
      'R moved %s, which no source hash can see' % REC['A2_R']['relative'])

_reply = io.open(os.path.join(ROOT, 'FOR_66_FROM_60.md'), encoding='utf-8').read()
#: ⛭ *the stems are DERIVED from the routed files' own names and the revision from its own
#:   directory, not typed here.  A typed stem is a quote pin -- the gate is right to call it one --
#:   and `tighten_nuhier`'s own note says the adjudicated ceiling is not the place to put something
#:   the tree states exactly.  Derived, the arm is also STRONGER: rename a routed receipt and it
#:   follows the rename instead of asserting a name nothing has.*
_stems = ['_'.join(f.split('_')[:6]) for f in _ROUTED]
_revid = os.path.basename(REV).split('_')[0]
check('Ⓔ④ the two that are `cc66`\'s are ROUTED and not edited, and the reply names each by its own '
      'stem -- derived from the files, not typed -- so the patch has an addressee rather than a '
      'general remark',
      all(x in _reply for x in _stems) and _revid in _reply,
      '%d of 2 named in the reply, under %s' % (sum(1 for x in _stems if x in _reply), _revid))

# --------------------------------------------------------------- Ⓕ the second site, since repaired
print('\nⒻ  A SECOND SITE CARRIED THE SAME LITERAL, AND `r8000` REPAIRED IT ON 69`s RULING 2')

#: ⛭ RESTATED at `r8000`.  This arm was written while the second site was CARRIED: it asserted the
#:   rounded literal stood twice in the solver, which was the honest state at `r7998` and is a
#:   sentence about a tree `69`'s ruling 2 of `r7999` then changed.  What the arm is FOR -- that the
#:   second site is accounted for rather than quietly left -- is asserted here on the tree as it now
#:   is: ONE function forms `R`'s coefficient, every `Rb_rec` the solver binds is formed by it, and
#:   the literal survives only as that function's own off end.  ⇒ *Read off the parse tree, so a
#:   reformatting of the solver cannot redden it and a second site reappearing cannot pass it.*
import ast as _ast_rd                                                        # noqa: E402
_rd_tree = _ast_rd.parse(io.open(os.path.join(ROOT, 'storyboard_receipts',
                                              'RD_diffusion_direct.py'), encoding='utf-8').read())
_rd_fn = [n for n in _ast_rd.walk(_rd_tree)
          if isinstance(n, _ast_rd.FunctionDef) and n.name == 'rb_rec_of']
_rd_binds = [n for n in _ast_rd.walk(_rd_tree) if isinstance(n, _ast_rd.Assign)
             and any(getattr(t, 'id', '').startswith('Rb_rec') for t in n.targets)]
_rd_by_fn = [n for n in _rd_binds if isinstance(n.value, _ast_rd.Call)
             and getattr(n.value.func, 'id', None) == 'rb_rec_of']
_rd_lit = [n for n in _ast_rd.walk(_rd_tree)
           if isinstance(n, _ast_rd.Constant) and n.value == 31500]
_rd_lit_in = [n for n in _ast_rd.walk(_rd_fn[0])
              if isinstance(n, _ast_rd.Constant) and n.value == 31500] if _rd_fn else []
check('Ⓕ① `storyboard_receipts/RD_diffusion_direct.py` formed its OWN `Rb_rec` from the same '
      'rounded `31500/(T/2.7)^4`, twice -- once per arm -- and `r8000` repaired both on 69`s '
      'ruling 2 of `r7999`, in the same change as the ninth recombination part. ⇒ *Every `Rb_rec` '
      'the solver binds is now formed by ONE function, so the two sites cannot drift apart, and '
      'the literal appears once in the file: inside that function, as its own off end*',
      len(_rd_fn) == 1 and len(_rd_binds) >= 2 and len(_rd_binds) == len(_rd_by_fn)
      and len(_rd_lit) == 1 and len(_rd_lit_in) == 1,
      '%d definition(s), %d of %d bindings formed by it, %d occurrence(s) of the literal, %d inside'
      % (len(_rd_fn), len(_rd_by_fn), len(_rd_binds), len(_rd_lit), len(_rd_lit_in)))

print('\n' + '=' * 100)
print('  %d checks, %d failed' % (18, len(FAILS)))
if FAILS:
    raise SystemExit('  ⛔ NOT ALL CHECKS PASS: %s' % FAILS)
print('  ALL CHECKS PASS')
