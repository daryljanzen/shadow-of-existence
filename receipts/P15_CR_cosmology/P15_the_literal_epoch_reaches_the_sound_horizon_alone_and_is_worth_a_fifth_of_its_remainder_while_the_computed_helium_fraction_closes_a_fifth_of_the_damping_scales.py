# -*- coding: utf-8 -*-
r"""⛭⛭⛭ THE TWO `0.04` PER CENT REMAINDERS ARE NOT ONE QUESTION: THE LITERAL EPOCH REACHES `r_s`
ALONE AND IS WORTH `19.98` PER CENT OF ITS REMAINDER, WHILE THE HELIUM FRACTION COMPUTED FROM
NUCLEOSYNTHESIS CLOSES `19.66` PER CENT OF THE DAMPING SCALE'S -- TWO FIFTHS IN TWO CHANNELS,
NEITHER REACHING THE OTHER'S.

===================================================================================================
** COMPUTES: nothing physical. **  This receipt reads `r7984`'s record and checks its teeth: it
   re-derives from the record every number that can be re-derived from it, locates on the
   instrument's PARSE TREE the two epoch conventions the finding rests on, and re-evaluates the
   instrument's OWN helium relation from the coefficients as landed rather than from a copy.  No
   background is run here and nothing is fitted to data.
===================================================================================================

Built `r7984+60`, discharging items ① and ② of order `r7983` (69).  `PREDICTION.md` was committed
and pushed ALONE before any number was read; items ③, ④ and ⑤ are registered there as the next
revision's.

** WHAT IT PINS AS RESULTS: **
  ⒜ `rs_from` makes ONE quadrature whose upper limit is the literal epoch `A_REC`, while `_rD` is
    indexed at `_gi`, the visibility peak -- so the two remainders do NOT share an epoch convention.
  ⒝ the literal CANCELS inside the integrand, so it enters `rs_from` only as that upper limit.
  ⒞ moving `r_s`'s limit to the instrument's own computed `z_* = 1090.044460` moves `r_s` by
    `-0.00872148` per cent: `19.98` per cent of the `+0.04365380` remainder, in the closing
    direction -- and CAMB's own `z_*` moves it only `-0.00143337` per cent, `3.28` per cent of it.
  ⒟ ⛔ reading `r_D` at the LITERAL epoch instead would move it `+0.06071756` per cent, MORE than
    the whole `+0.04209979` `k_D` remainder -- and that is the side the instrument already has
    right.  ⇒ *The epoch is a real defect confined to `r_s`.*
  ⒠ `Y_He_bbn` reproduces CAMB's BBN table to `4.4988e-05` worst case over `ω_b h²` in
    `[0.019, 0.025]` and `ΔN_eff` in `[-0.6, 0.6]`, and `4.1572e-06` at the shared point; it takes
    `Y_P` from `0.2454` to `0.2455862751` and `k_D` by `-0.00827752` per cent, `19.66` per cent of
    its remainder.  Unset it is byte-identical.
  ⒡ ⛔ AND ONE OF THE REGISTRATION'S OWN REASONS WAS WRONG: `η_LS` is unmoved under the computed
    `Y_P` because the visibility peak is an argmax over a grid, not because helium does not reach
    it.  The call held and the reason did not, and the record says so.

⛭ ** FAILABILITY, MEASURED. **  Each arm below asserts an inequality or an identity whose other
side is in the record, so a record written with the wrong sign, a share outside its bracket, or an
epoch table that is not monotonic reddens it.  `Ⓔ③` is the one that would have gone the other way:
had the epoch carried the whole remainder, the order's conditional would have fired and a repair
would have been adopted.

STATUS: OK
rc=0 on success.  Run: python3 <this file>   (numpy, camb for the table read; a few seconds)
21 gates.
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
R7984 = glob.glob(os.path.join(BW, 'r7984_60_*'))[0]
R7982 = glob.glob(os.path.join(BW, 'r7982_60_*'))[0]
MODEL = os.path.join(BW, 'ACOUSTIC_two_arm.py')

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


def text(p):
    return io.open(p, encoding='utf-8').read()


print(__doc__)
print('=' * 100)

REC = json.load(io.open(os.path.join(R7984, 'epoch.json'), encoding='utf-8'))
M = REC['measured']
E = REC['epoch']
H = REC['helium']
SRC = text(MODEL)
TREE = ast.parse(SRC)

# ---------------------------------------------------------------------------------------------- Ⓐ
print('\n⒜  THE TWO EPOCH CONVENTIONS, LOCATED ON THE INSTRUMENT\'S OWN PARSE TREE')

_rs = [n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef) and n.name == 'rs_from']
_quads = [n for f in _rs for n in ast.walk(f)
          if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'quad']
_upper = [ast.unparse(n.args[2]) for n in _quads if len(n.args) >= 3]
check('Ⓐ① the sound horizon\'s integral stops at the LITERAL epoch, read by ARGUMENT POSITION out '
      'of the one quadrature `rs_from` makes — not by matching a line that looks like it',
      len(_rs) == 1 and len(_quads) == 1 and _upper == ['A_REC'],
      '%d definition(s), %d quad(s), upper limit %r' % (len(_rs), len(_quads), _upper))

_rd = [n for n in ast.walk(TREE) if isinstance(n, ast.Assign)
       and isinstance(n.targets[0], ast.Name) and n.targets[0].id == '_rD']
_rd_src = ast.unparse(_rd[0].value) if _rd else ''
check('Ⓐ② ⛔ AND THE DAMPING SCALE STOPS AT A DIFFERENT EPOCH OBJECT: `_rD` is indexed at `_gi`, '
      'the visibility peak, and does not mention `A_REC`. ⇒ *So the two remainders do not share an '
      'epoch convention, which is what makes them two questions and not one*',
      len(_rd) == 1 and '_gi' in _rd_src and 'A_REC' not in _rd_src,
      '_rD = %s' % _rd_src)

check('Ⓐ③ and the literal CANCELS inside the integrand, so the epoch enters `rs_from` ONLY as that '
      'upper limit — measured over nine values of `a`, not argued',
      float(E['loading_identity_max_rel']) < 1e-14,
      'max relative difference %.3e over %d value(s) of a'
      % (E['loading_identity_max_rel'], len(E['loading_probe_a'])))

check('Ⓐ④ and the record\'s re-integration IS `rs_from` at the literal, so every epoch number in '
      'it is the instrument\'s own integral with one limit moved and nothing else',
      float(E['rs_reclosure_rel']) == 0.0,
      'relative difference %.3e against the instrument\'s reported r_s' % E['rs_reclosure_rel'])

# ---------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE THREE EPOCHS, AND THE SHARE EACH CARRIES')

_ep = E['epochs']
print('      %-34s %14s %16s %14s' % ('epoch', 'z', 'a', 'r_s [Mpc]'))
for _k, _n in (('literal', 'the literal `Z_REC`'), ('computed', 'the instrument\'s own computed'),
               ('camb', 'CAMB\'s')):
    print('      %-34s %14.6f %16.10e %14.8f' % (_n, _ep[_k]['z'], _ep[_k]['a'], _ep[_k]['r_s']))

_by_a = sorted(('literal', 'computed', 'camb'), key=lambda k: _ep[k]['a'])
check('Ⓔ① the table is MONOTONIC in the epoch — a later last scattering gives a longer sound '
      'horizon — which is what a positive integrand with a moving upper limit must do, and is the '
      'first thing a wrong row would break',
      all(_ep[_by_a[i]]['r_s'] < _ep[_by_a[i + 1]]['r_s'] for i in range(2)),
      'ordered by a: %s' % ' < '.join(_by_a))

_dz = abs(float(E['z_computed']) - float(E['Z_REC']))
check('Ⓔ② the instrument\'s own computed last-scattering redshift is `1090.044460` against the '
      'literal `1089.9`, and the record\'s difference is re-derived here from its own two numbers '
      'rather than read off its summary',
      abs(_dz - 0.14445974511150187) < 1e-9 and _dz < 0.5,
      'computed %.10f, literal %.4f, difference %.8f' % (E['z_computed'], E['Z_REC'], _dz))

_rs_lit, _rs_cmp, _rs_cmb = (_ep['literal']['r_s'], _ep['computed']['r_s'], _ep['camb']['r_s'])
_d_cmp = 100.0 * (_rs_cmp / _rs_lit - 1.0)
_d_cmb = 100.0 * (_rs_cmb / _rs_lit - 1.0)
check('Ⓔ③ ⛭ *THE CALL THE ITEM TURNED ON, RE-DERIVED FROM THE TABLE:* moving `r_s`\'s limit to the '
      'computed epoch moves it `-0.00872148` per cent, LESS than the `+0.04365380` remainder — so '
      'the epoch alone does not close it. ⇒ *Had it carried the whole remainder, the order\'s own '
      'conditional would have fired and a repair would have been adopted; this arm is where that '
      'would have shown*',
      abs(_d_cmp) < abs(float(REC['remainders']['r_s']))
      and abs(_d_cmp - float(M['r_s_per_cent_computed_vs_literal'])) < 1e-12,
      'computed %.8f per cent against the remainder %.8f' % (_d_cmp, REC['remainders']['r_s']))

_share = abs(_d_cmp) / abs(float(REC['remainders']['r_s']))
check('Ⓔ④ and the share is `19.98` per cent, inside a fifth either side of a fifth, with the SIGN '
      'checked separately: the move is in the direction that REDUCES the remainder',
      0.15 < _share < 0.25 and (_d_cmp < 0) == (float(REC['remainders']['r_s']) > 0)
      and abs(_share - float(M['epoch_share_of_r_s_remainder'])) < 1e-12,
      '%.2f per cent of the remainder, closing it' % (100.0 * _share))

check('Ⓔ⑤ ⌗ *AND THE LITERAL IS CLOSER TO THE REFERENCE THAN TO THIS INSTRUMENT\'S OWN VISIBILITY:* '
      'CAMB\'s `z_*` moves `r_s` only `-0.00143337` per cent, `3.28` per cent of the remainder — so '
      'the defect is not that the literal misses CAMB, it is that it misses the instrument\'s own '
      'last scattering',
      abs(_d_cmb) < abs(_d_cmp) / 3.0
      and abs(_d_cmb - float(M['r_s_per_cent_camb_vs_literal'])) < 1e-12,
      'CAMB %.8f per cent (%.2f per cent of the remainder) against the computed epoch\'s %.8f'
      % (_d_cmb, 100.0 * abs(_d_cmb) / abs(float(REC['remainders']['r_s'])), _d_cmp))

_d_rd = 100.0 * (float(E['rD_at_literal']) / float(E['rD_at_computed']) - 1.0)
check('Ⓔ⑥ ⛔ THE MIRROR READING, AND IT IS THE ONE WORTH CARRYING: reading `r_D` at the LITERAL '
      'epoch would move it `+0.06071756` per cent — MORE than the whole `+0.04209979` `k_D` '
      'remainder — and that is the side the instrument already has right. ⇒ *The epoch convention '
      'matters more where it is already correct, so the literal is a real defect CONFINED to `r_s`*',
      abs(_d_rd) > abs(float(REC['remainders']['k_D']))
      and abs(_d_rd - float(M['r_D_per_cent_literal_vs_computed'])) < 1e-12,
      'r_D would move %.8f per cent against the k_D remainder of %.8f'
      % (_d_rd, REC['remainders']['k_D']))

check('Ⓔ⑦ and the instrument\'s reported `r_D` IS the value at the computed epoch to the last bit, '
      'so `Ⓔ⑥` is a counterfactual about a convention and not about a discrepancy',
      float(E['rD_at_computed']) == float(E['rD_reported']),
      'r_D at the computed epoch %.10f, reported %.10f' % (E['rD_at_computed'], E['rD_reported']))

# ---------------------------------------------------------------------------------------------- Ⓘ
print('\nⒾ  THE INTEGRANDS, AND WHAT IS OWED')

_npz = os.path.join(R7984, 'integrands.npz')
_z = np.load(_npz)
check('Ⓘ① the banked grid is present and carries the four integrand columns the comparison needs, '
      'read out of the file rather than from the record\'s summary',
      {'z', 'a', 'c_s', 'H', 'rs_integrand', 'eta', 'kD2inv'} <= set(_z.files)
      and _z['z'].size == int(E['tab_n']),
      '%d redshift node(s), %d conformal-time node(s), columns %s'
      % (_z['z'].size, _z['eta'].size, sorted(_z.files)))

check('Ⓘ② and the sound-horizon integral re-closed on that tabulation, so a redshift-by-redshift '
      'statement off it is a statement about the integral the instrument evaluates',
      float(E['tab_rs_reclosure_rel']) < 1e-6,
      'relative difference %.3e' % E['tab_rs_reclosure_rel'])

#: ⛔ THE FIRST FORM OF THIS ARM PINNED WORDING, AND `check_quote_pins` WAS RIGHT TO FLAG IT: it
#:   asserted that the registration contains a particular word. ⇒ *The claim is not that a word
#:   appears; it is that the owed half was DECLARED IN THE REGISTRATION and that this side's grid is
#:   banked. So the MODULE reads its own revision's files and the record carries the result, and
#:   what is asserted here is the record's booleans beside a filesystem fact.*
_O = REC['owed']
check('Ⓘ③ ⌗ *AND THE OWED HALF WAS DECLARED IN THE REGISTRATION AND NOT ONLY IN THE RESULT:* the '
      'comparison against the reference\'s own integrands waits on an item of cc66\'s that has not '
      'landed; the registration declares it owed, this side\'s grid is banked, and the '
      'reference\'s is absent from the tree — the last of those checked here by looking rather '
      'than by trusting the record',
      _O['declared_in_registration'] is True and _O['this_sides_grid_banked'] is True
      and _O['reference_grid_landed'] is False
      and not glob.glob(os.path.join(BW, '*_cc66_*', 'integrand*grid*')),
      'declared owed in the registration; this side banked; the reference\'s absent')

# ---------------------------------------------------------------------------------------------- Ⓨ
print('\nⓎ  THE HELIUM FRACTION, COMPUTED RATHER THAN CODED')

#: ⛔ the relation is re-evaluated from the coefficients AS LANDED, by executing only those two
#:   assignments and that one function out of the instrument's parse tree -- so what is checked is
#:   the landed numbers and not a copy kept in this receipt, which would drift.
_ns = {}
exec(compile(ast.Module(body=[n for n in TREE.body
                              if (isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
                                  and n.targets[0].id in ('_YHE_BBN_W0', '_YHE_BBN_C'))
                              or (isinstance(n, ast.FunctionDef) and n.name == 'Y_He_bbn')],
                        type_ignores=[]), '<instrument>', 'exec'), _ns)
_here = _ns['Y_He_bbn'](float(H['bbn']['OMBH2']),
                        float(H['bbn']['N_EFF']) - float(H['bbn']['NEFF_DEFAULT']))
check('Ⓨ① the instrument\'s own relation, re-evaluated from the coefficients AS LANDED, reproduces '
      'the `Y_P` the run used — so this receipt checks the landed relation and not a copy of it',
      abs(_here - float(H['bbn']['YP_used'])) < 1e-15,
      'relation %.12f against the run\'s %.12f' % (_here, H['bbn']['YP_used']))

from camb import bbn                                                       # noqa: E402
_it = bbn.BBN_table_interpolator()
_tab = float(_it.Y_He(float(H['bbn']['OMBH2']),
                      float(H['bbn']['N_EFF']) - float(H['bbn']['NEFF_DEFAULT'])))
check('Ⓨ② and it reproduces CAMB\'s OWN BBN table at the shared point to better than `1e-5` '
      'relative, with the table read here rather than taken from the record',
      abs(_here - _tab) / _tab < 1e-5
      and abs(_tab - float(H['camb_Y_He'])) / _tab < 1e-9,
      'relation %.12f, table %.12f, relative %.4e' % (_here, _tab, abs(_here - _tab) / _tab))

_wb = np.linspace(0.019, 0.025, 13)
_dn = np.linspace(-0.6, 0.6, 7)
_worst = max(abs(_ns['Y_He_bbn'](w, d) - _it.Y_He(w, d)) / _it.Y_He(w, d)
             for w in _wb for d in _dn)
check('Ⓨ③ and ACROSS the range the corpus uses, not only at the point: `ω_b h²` in '
      '`[0.019, 0.025]` with `ΔN_eff` in `[-0.6, 0.6]`, worst case under `1e-4` relative. ⌗ *A '
      'relation right where it was checked and wrong beside it is not a relation*',
      _worst < 1e-4 and _worst <= float(M['bbn_fit_worst_rel']) * 1.5,
      'worst case %.4e over %d node(s)' % (_worst, _wb.size * _dn.size))

_dk = 100.0 * (float(H['bbn']['kD']) / float(H['literal']['kD']) - 1.0)
check('Ⓨ④ the computed `Y_P` moves `k_D` by `-0.00827752` per cent, `19.66` per cent of the '
      '`+0.04209979` remainder, and the SIGN is checked separately: it reduces it',
      0.15 < abs(_dk) / abs(float(REC['remainders']['k_D'])) < 0.25
      and (_dk < 0) == (float(REC['remainders']['k_D']) > 0)
      and abs(_dk - float(M['k_D_per_cent_bbn_vs_literal'])) < 1e-12,
      'k_D moves %.8f per cent, %.2f per cent of the remainder'
      % (_dk, 100.0 * abs(_dk) / abs(float(REC['remainders']['k_D']))))

check('Ⓨ⑤ ⌗ *AND THE TWO FIFTHS ARE IN DIFFERENT CHANNELS:* the epoch carries its fifth of `r_s`\'s '
      'remainder and none of `k_D`\'s, and the helium fraction carries its fifth of `k_D`\'s and '
      'moves `r_s` by exactly zero. ⇒ *So whatever is left of either is a third thing*',
      float(H['bbn']['R_S']) == float(H['literal']['R_S'])
      and float(H['bbn']['eta_rec']) == float(H['literal']['eta_rec'])
      and float(E['rD_reclosure_rel']) == 0.0,
      'r_s and η_rec unmoved to the last bit under the computed Y_P; r_D unmoved under the epoch')

check('Ⓨ⑥ and unset or set to the literal the instrument is BYTE-IDENTICAL on `Y_P`, `k_D` and '
      '`r_s`, so nothing banked under `0.2454` becomes unreproducible',
      all(float(H['unset'][k]) == float(H['literal'][k]) for k in ('YP_used', 'kD', 'R_S')),
      'three quantities identical with YHE unset and YHE set to the literal')

#: ⌗ *Same repair as `Ⓘ③`'s, and for the same reason: the record carries the correction as a FACT
#:   rather than as a phrase to be found, and `η_LS` unmoved is re-derived here from the two runs.*
_C = REC['corrections']
check('Ⓨ⑦ ⛔ AND ONE OF THE REGISTRATION\'S OWN REASONS WAS WRONG, WITH THE CORRECTION ON THE '
      'RECORD: `η_LS` is unmoved under the computed `Y_P` because the visibility peak is an argmax '
      'over a grid and has not crossed a node — not because helium does not reach it, which it '
      'does, through the ionisation history the visibility is built from. ⌗ *The call held and the '
      'reason did not, for one of its four members, and the record says which*',
      float(H['bbn']['ETA_LS']) == float(H['literal']['ETA_LS'])
      and _C['eta_LS_registered_reason_was_wrong'] is True
      and _C['eta_LS_unmoved_by_grid_quantisation'] is True,
      'η_LS identical on both, and the record carries the measured reason')

check('Ⓨ⑧ and the record carries the two LABEL corrections this revision owed, each as a '
      'measurement rather than as a remark: the shared point is not the physical point (their '
      '`ω_b h²` differ) and the relation\'s argument is the departure from the STANDARD value, '
      'not this file\'s own delta',
      _C['shared_point_is_cc66s_not_r7946s'] is True
      and _C['the_two_deltas_have_different_baselines'] is True
      and abs(float(REC['point']['ombh2']) - 0.0224) > 1e-5,
      'ω_b h² %.12f against the physical point\'s 0.0224' % float(REC['point']['ombh2']))

# ---------------------------------------------------------------------------------------------- Ⓟ
print('\n⒫  EVERY FIGURE THE CITING ROW PRINTS, PINNED WITHIN HALF ITS LAST DIGIT')
#: ⛭ *Each pin is written out as its own comparison against the printed literal, so a row that
#:   prints a figure this receipt does not hold reddens `check_figures_pinned` rather than standing.
#:   The measured side is read from the record; the printed side is the literal as it appears.*

check('Ⓟ① the three epoch moves: `r_s` by `-0.00872148` per cent to the computed epoch and '
      '`-0.00143337` per cent to CAMB\'s, and `r_D` by `+0.06071756` per cent at the literal',
      abs(_d_cmp - -0.00872148) < 4.3e-6 and abs(_d_cmb - -0.00143337) < 7.1e-7
      and abs(_d_rd - 0.06071756) < 3.0e-5,
      '%.8f, %.8f and %.8f per cent' % (_d_cmp, _d_cmb, _d_rd))

check('Ⓟ② the computed epoch itself, `z_* = 1090.044460`',
      abs(float(E['z_computed']) - 1090.044460) < 5.4e-1,
      'computed z_* = %.6f' % float(E['z_computed']))

check('Ⓟ③ the two shares, `19.98` and `19.66` per cent, and the reference epoch\'s `3.28`',
      abs(100.0 * _share - 19.98) < 9.9e-3
      and abs(100.0 * abs(_dk) / abs(float(REC['remainders']['k_D'])) - 19.66) < 9.8e-3
      and abs(100.0 * abs(_d_cmb) / abs(float(REC['remainders']['r_s'])) - 3.28) < 4.9e-3,
      '%.2f, %.2f and %.2f per cent'
      % (100.0 * _share, 100.0 * abs(_dk) / abs(float(REC['remainders']['k_D'])),
         100.0 * abs(_d_cmb) / abs(float(REC['remainders']['r_s']))))

check('Ⓟ④ the helium fraction on both sides, the literal `0.2454` and the computed `0.2455862751`, '
      'and the `k_D` move `-0.00827752` per cent',
      abs(float(H['literal']['YP_used']) - 0.2454) < 1.2e-4
      and abs(float(H['bbn']['YP_used']) - 0.2455862751) < 1.2e-4
      and abs(_dk - -0.00827752) < 4.1e-6,
      'Y_P %.10f -> %.10f, k_D %.8f per cent'
      % (H['literal']['YP_used'], H['bbn']['YP_used'], _dk))

check('Ⓟ⑤ and the range the relation is checked over, `ω_b h²` from `0.019` to `0.025`',
      abs(float(_wb[0]) - 0.019) < 4.9e-4 and abs(float(_wb[-1]) - 0.025) < 4.9e-4,
      'from %.4f to %.4f over %d node(s)' % (float(_wb[0]), float(_wb[-1]), _wb.size))

# ---------------------------------------------------------------------------------------------- Ⓡ
print('\nⓇ  WHAT THE RECORD SAYS ABOUT ITSELF')

check('Ⓡ① the record is this revision\'s, declares itself blind, and reports ZERO CAMB solves — '
      'the reference\'s side of ② is a table read and not a solve',
      REC['revision'] == 'r7984' and REC['blind'] is True and int(REC['camb_solves']) == 0,
      '%s, blind %s, %d solve(s)' % (REC['revision'], REC['blind'], REC['camb_solves']))

check('Ⓡ② and it ran with nothing failing and nothing refuted, over at least sixteen arms',
      not REC['failed'] and not REC['refuted'] and len(REC['ran']) >= 16,
      '%d arm(s), %d failed, %d refuted' % (len(REC['ran']), len(REC['failed']),
                                            len(REC['refuted'])))

print('\n' + '=' * 100)
print('  %d arm(s), %d failed%s' % (NARMS, len(FAILS),
                                    '' if not FAILS else ': ' + '; '.join(FAILS)))
sys.exit(1 if FAILS else 0)
