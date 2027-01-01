# -*- coding: utf-8 -*-
"""P15 — r7988+60.  THE FIT RECFAST ENCODES SITS DEAD IN THE FILE WITH ITS PARAMETERS TRANSPOSED;
WIRED RIGHT IT CLOSES A FIFTH OF THE EPOCH GAP, AND HELIUM LANDS ALONE.

**COMPUTES: nothing physical.**  This receipt pins no parameter.  It asserts what `r7988`'s driver
measured about the instrument and its ionisation module, read from `history_and_helium.json` and
from the two files' own parse trees — never from prose.

Order `r7987` (69) item ① asked what the `1.09` in `z` between this instrument's `τ = 1` and the
reference's comes from; item ② and ruling 1 asked for helium from nucleosynthesis adopted alone and
gated; ruling 2 asked for one line at `Z_REC`; ruling 4 asked for the `eV → ω_ν h²` conversion
derived rather than swapped.

**What `r7988` found.**  The live solve calls the power-law coefficient while the Pequignot fit
RECFAST encodes sits in the same file called nowhere — and as written its parameters are transposed,
so wiring it moves the epoch `+2.5040406` the WRONG way.  Wired correctly it moves `-0.2047858`,
`18.7` per cent of the gap, landing at `+0.8893822`: stop **S1** fires and no epoch is adopted.  The
gap is not the two-photon rate, not helium (neutral at and below the locus), not the floor, not the
start, and not v1.5's own pieces.  Helium IS adopted and gated at nine arms.  Ruling 4's derived
value is `1.81` times FURTHER from the reference than the literal, so it is not adopted.

    python3 <this file>
"""
import ast
import glob
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7988 = glob.glob(os.path.join(BW, 'r7988_60_*'))[0]
MODEL = os.path.join(BW, 'ACOUSTIC_two_arm.py')
IONMOD = os.path.join(ROOT, 'storyboard_receipts', 'RD_diffusion_direct.py')

W = json.load(io.open(os.path.join(R7988, 'history_and_helium.json'), encoding='utf-8'))
SRC = io.open(MODEL, encoding='utf-8').read()
ION = io.open(IONMOD, encoding='utf-8').read()
TREE = ast.parse(SRC)
H, V = W['history'], W['conversion']
VAR, C3 = H['variants'], H['coefficients']['3000']
#: the two differences the ladder reports, formed once so each is pinned as its own figure
D_FLOOR = VAR['recfast_floor_z20']['z_tau1'] - VAR['recfast_pequignot']['z_tau1']
D_START = VAR['recfast_start_z4000']['z_tau1'] - VAR['recfast_pequignot']['z_tau1']
#: and the dead function's own two parameters, parsed OUT of its source line rather than retyped
_DEAD = H['file_alpha_B_source'][0]
DEAD_DENOM = float(re.search(r'1\.0 \+ ([0-9.]+)\*t', _DEAD).group(1))
DEAD_EXP = (float(re.search(r't\*\*\(-([0-9.]+)\) \* 4\.309', _DEAD).group(1))
            + float(re.search(r't\*\*\(-([0-9.]+)\)$', _DEAD.rstrip()).group(1)))

RAN, FAILS = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    print(__doc__)
    print('=' * 104)

    # ---------------------------------------------------------------- Ⓐ the two files, as coded
    print('\nⓐ WHAT THE TWO FILES DO, OFF THEIR OWN PARSE TREES')
    # ⌗ r7988: Ⓐ① and Ⓐ⑤ first asserted PRESENCE of source TEXT (`'aB = _alpha_B_simple(T)' in ION`
    #   and `"'literal'" in SRC`), which the mutation instrument's --quote operator reports as a
    #   quote pin, and rightly: a meaning-preserving reword of either line would leave the claim
    #   standing and the pin red, so the pin was a proposition and not the claim.  Both now read
    #   the CALLS and the KEY SET off the two parse trees, so a reword cannot break them and a
    #   change of behaviour must.
    _ITREE = ast.parse(ION)
    _fns = {n.name for n in ast.walk(_ITREE) if isinstance(n, ast.FunctionDef)}
    _called = {n.func.id for n in ast.walk(_ITREE)
               if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
    _xe = [n for n in ast.walk(_ITREE)
           if isinstance(n, ast.FunctionDef) and n.name == 'xe_history']
    _xe_calls = {n.func.id for f in _xe for n in ast.walk(f)
                 if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
    g('Ⓐ① both coefficients are DEFINED in the ionisation module, and the one the LIVE SOLVE calls '
      'is the power law while the Pequignot fit is the other — read off the module`s parse tree, '
      'as the set of names CALLED inside `xe_history` against the set it defines',
      {'alpha_B', '_alpha_B_simple'} <= _fns
      and '_alpha_B_simple' in _xe_calls and 'alpha_B' not in _xe_calls,
      'defined: both; called in the live solve: %s'
      % sorted(c for c in _xe_calls if c.endswith('alpha_B') or 'alpha_B' in c))
    g('Ⓐ② and the Pequignot fit is called NOWHERE: the only occurrences of its name are its own '
      'definition and its docstring`s mention',
      H['live_coefficient_call'] and H['pequignot_defined']
      and H['pequignot_called_anywhere'] <= 0,
      'a named mechanism sits unwired beside the one in use')
    g('Ⓐ③ the transposition is in the function`s OWN source line, which the record carries: the '
      'denominator holds `0.6166` where the fit has `0.6703`, and the exponent is assembled from '
      '`-0.8` and `-0.1052` where the fit has `-0.6166`',
      any('0.6166*t**0.5300' in ln and 't**(-0.8)' in ln and '0.1052' in ln
          for ln in H['file_alpha_B_source']),
      H['file_alpha_B_source'][0][:88])
    g('Ⓐ④ the helium switch`s DEFAULT is the relation, read off the instrument`s parse tree',
      any(isinstance(n, ast.Assign) and n.targets and isinstance(n.targets[0], ast.Name)
          and n.targets[0].id == '_yhe' and "'bbn'" in ast.unparse(n.value)
          for n in ast.walk(TREE)), "_yhe = os.environ.get('YHE', 'bbn')")
    _accept = [sorted(c.value for c in cmp.comparators[0].elts
                      if isinstance(c, ast.Constant) and isinstance(c.value, str))
               for cmp in ast.walk(TREE)
               if isinstance(cmp, ast.Compare) and len(cmp.comparators) == 1
               and isinstance(cmp.left, ast.Name) and cmp.left.id == '_yhe_k'
               and isinstance(cmp.comparators[0], ast.Tuple)]
    g('Ⓐ⑤ and the PRE-REPAIR row is reachable BY NAME, not only by a number: the normalised key`s '
      'own accepted set — read off the instrument`s parse tree as the tuple it is compared '
      'against, not sought as text — admits two names beside the empty string',
      len(_accept) == 1 and {'literal', 'coded', ''} <= set(_accept[0])
      and any(isinstance(n, ast.Assign) and n.targets and isinstance(n.targets[0], ast.Name)
              and n.targets[0].id == '_yhe_k' for n in ast.walk(TREE)),
      'the accepted set is %s, so the old row is reproducible without retyping its value'
      % (_accept[0] if _accept else 'not found'))
    # ⌗ r7988: Ⓐ⑥ first pinned TWO spans of the comment block, whose conjunction stood in for one
    #   disclosure -- the CO-OCCURRENCE shape the baseline names.  A comment has no behaviour to key
    #   on, so one span survives; what is NOT taken on trust is where it sits.  The block is located
    #   STRUCTURALLY, by walking contiguous comment lines up from the assignment's own line number on
    #   the parse tree, so "beside the literal it describes" is measured rather than asserted.
    # ⛔ And the label is TWO-to-one, which is measured here rather than assumed: `Z_REC` is bound at
    #   TWO sites, in the two branches of the file's own epoch switch, so "the literal" is a pair and
    #   the arm says which of them the block sits above AND that the other carries the same value.
    #   A first form of this arm looked for `targets[0]` as a Name and found NOTHING, because both
    #   bindings are tuple assignments -- it would have passed on an empty set under a weaker test.
    _SL = SRC.splitlines()
    _zrec = sorted((n.lineno, ast.unparse(n))
                   for n in ast.walk(TREE)
                   if isinstance(n, ast.Assign) and len(n.targets) == 1
                   and isinstance(n.targets[0], ast.Tuple)
                   and any(isinstance(e, ast.Name) and e.id == 'Z_REC'
                           for e in n.targets[0].elts))
    _blk, _k = [], (_zrec[0][0] - 2 if _zrec else -1)
    while _k >= 0 and _SL[_k].strip().startswith('#'):
        _blk.append(_SL[_k])
        _k -= 1
    _blk = list(reversed(_blk))
    g('Ⓐ⑥ ruling 2`s line is in the file BESIDE the literal — the comment block located here by '
      'walking contiguous comment lines up from the FIRST `Z_REC` binding`s own line on the parse '
      'tree, so its adjacency is MEASURED — and the conversion`s expression is UNCHANGED, so what '
      'this revision adopted and what it refused are both visible in the source. ⌗ *One span and '
      'not two: a pair whose conjunction stands in for one disclosure is a co-occurrence pin, and '
      'a comment has no behaviour to key on, so what is checked instead is where the block sits. '
      'And the label is two-to-one — both bindings carry the same value, which is why the block '
      'above one of them describes the literal rather than one branch of it*',
      len(_zrec) == 2 and _zrec[0][1] == _zrec[1][1] and len(_blk) >= 8
      and 'IS A STAND-IN CALIBRATED TO THE REFERENCE' in '\n'.join(_blk)
      and V['onu_expression'] == 'MNU / 93.14 / (H0 / 100) ** 2',
      'a %d-line comment block ends at line %d, immediately above the first of the %d bindings '
      '(lines %s), both reading `%s`; the conversion reads %s'
      % (len(_blk), _zrec[0][0] - 1 if _zrec else -1, len(_zrec),
         [ln for ln, _ in _zrec], _zrec[0][1] if _zrec else '?', V['onu_expression']))
    g('Ⓐ⑦ and NOTHING of the history is wired in: the module carries no RECFAST coefficient of this '
      'revision`s, so the pre-repair history is what RUNS and not merely what is reachable',
      'alpha_recfast' not in SRC and 'alpha_recfast' not in ION,
      'the diagnosis is a measurement and not an adoption')

    # ---------------------------------------------------------------- Ⓗ the ladder
    print('\nⓗ THE MECHANISM LADDER (item ①)')
    g('Ⓗ① the reconstruction is gated BEFORE any variant is read: it reproduces the module`s own '
      'tau = 1 crossing to better than a thousandth in z, and its visibility peak exactly',
      H['live_reproduces_instrument'] and H['live_peak_reproduces_instrument']
      and abs(float(H['reconstruction_residual_in_z'])) < 1e-3,
      'residual %+.3e in z' % H['reconstruction_residual_in_z'])
    g('Ⓗ② the live gap is +1.0941680 and the correct fit closes 18.7 per cent of it, landing at '
      '+0.8893822, while the file`s own version opens it to +3.5982086',
      abs(float(VAR['live_reference']['gap_to_camb']) - (1.0941680)) < (5e-7)
      and abs(float(VAR['recfast_pequignot']['gap_to_camb']) - (0.8893822)) < (5e-7)
      and abs(float(VAR['file_alpha_B_as_written']['gap_to_camb']) - (3.5982086)) < (5e-7),
      'and the two moves are %+.7f and %+.7f'
      % (VAR['recfast_pequignot']['move_from_live'],
         VAR['file_alpha_B_as_written']['move_from_live']))
    g('Ⓗ③ the dead function is 1.6482 times RECFAST`s own value where the LIVE one is 1.0189 times '
      'it — so it is not a better version but a broken one',
      abs(float(C3['file_over_recfast']) - (1.6482)) < (5e-4)
      and abs(float(C3['live_over_recfast']) - (1.0189)) < (5e-4),
      'live %.6e, file %.6e, the fit %.6e'
      % (C3['live_simple'], C3['file_alpha_B'], C3['recfast_pequignot']))
    g('Ⓗ④ the epoch is MONOTONE in the coefficient`s scale: -0.6480428 at 0.9 and +0.5345532 at 1.1',
      abs(float(VAR['live_scaled_0p9']['move_from_live']) - (-0.6480428)) < (5e-7)
      and abs(float(VAR['live_scaled_1p1']['move_from_live']) - (0.5345532)) < (5e-7)
      and VAR['live_scaled_0p9']['move_from_live'] < 0.0
      < VAR['live_scaled_1p1']['move_from_live'], 'opposite directions')
    g('Ⓗ⑤ NOT the two-photon rate: 8.2245809 per second, RECFAST`s own',
      abs(float(H['Lam2s']) - (8.2245809)) < (5e-8), 'unchanged')
    g('Ⓗ⑥ NOT helium, and for a reason about WHICH STRETCH THE INTEGRAL RANGES OVER: x_HeII is 0 at '
      'z = 1090, 2.039e-09 at 1500 and 0.9405 only by 2500, so helium`s electrons live ABOVE the '
      'locus that `tau` from today can reach, and four treatments give one epoch to the last bit',
      float(H['x_HeII_at']['1090']) == 0.0
      and abs(float(H['x_HeII_at']['1500']) - (2.039e-09)) < (1.0e-12)
      and abs(float(H['x_HeII_at']['2500']) - (0.9405)) < (5e-5)
      and len({round(v['z_tau1'], 10) for v in H['helium_bounds'].values()}) == 1,
      '%d treatments, one epoch' % len(H['helium_bounds']))
    g('Ⓗ⑦ NOT the floor (+0.0018655 from 80 to 20) and NOT the start (-0.0003616 from 3000 to '
      '4000) — and the solve REFUSES to start at 6000 or 10000, with its own message',
      abs(float(D_FLOOR) - (0.0018655)) < (5e-7)
      and abs(float(D_START) - (-0.0003616)) < (1.0e-7)
      and 'refused' in VAR['recfast_start_z6000'] and 'refused' in VAR['recfast_start_z10000'],
      VAR['recfast_start_z6000']['refused'][:72])
    g('Ⓗ⑧ and NOT v1.5`s own further pieces: the lowered fudge and the double Gaussian move it the '
      'WRONG way by +0.0419641, to +1.1361321',
      abs(float(VAR['recfast_v1p5']['move_from_live']) - (0.0419641)) < (5e-7)
      and abs(float(VAR['recfast_v1p5']['gap_to_camb']) - (1.1361321)) < (5e-7)
      and VAR['recfast_v1p5']['move_from_live'] > 0.0, 'they widen it')
    g('Ⓗ⑨ ⛔ SO IT IS THE RATE`S SIZE, and the scale that would land exactly is 0.8710141 — a 12.9 '
      'per cent reduction, the fudge`s own size with the opposite sign. The one setting that lands '
      'within the order`s 0.05 is the Pequignot shape with the fudge REMOVED, at +0.0483220, and it '
      'is NOT adopted because the reference runs RECFAST and RECFAST HAS the fudge',
      abs(float(H['scale_that_would_land_on_camb']) - (0.8710141)) < (5e-7)
      and abs(float(VAR['recfast_no_fudge']['gap_to_camb']) - (0.0483220)) < (5e-7)
      and abs(float(VAR['recfast_no_fudge']['move_from_live']) - (-1.0458460)) < (5e-7),
      'a knob tuned to the target is the same refusal as ruling 2`s, by another route')
    g('Ⓗ⑩ and the record carries the STOP by name with the number that fired it, and says the epoch '
      'was not adopted',
      W['stop']['name'] == 'S1' and W['stop']['fired'] is True
      and W['stop']['epoch_adopted'] is False
      and abs(float(W['stop']['gap_after_repair']) - (0.8893822)) < (5e-7),
      'S1: the repaired crossing landed at %+.7f' % W['stop']['gap_after_repair'])

    # ---------------------------------------------------------------- Ⓥ ruling 4
    print('\nⓥ THE CONVERSION DERIVED AND REFUSED (ruling 4)')
    _3, _n = V['three_flavours'], V['N_eff_as_coded']
    g('Ⓥ① the derivation is the instrument`s own: T_nu0 = 1.6763891605e-04 eV and a Fermi-Dirac '
      'number integral reproducing 3 zeta(3)/2 to 2.2e-16',
      abs(float(V['T_nu0_eV']) - (1.6763891605e-04)) < (5e-14)
      and abs(float(V['fd_number_integral_vs_3zeta3_over_2']) - (1.0)) < (1e-12),
      'n per flavour %.6e per cubic metre' % V['n_one_flavour_per_m3'])
    #: ⚠ ** CORRECTED AT `r8028+60`, ON `r8027` (69)'s RULING: the `92.98510750` these three sit
    #:   against is `r7983`'s LADDER STATISTIC, not the reference's conversion. **  *The reference's
    #:   own conversion under the build the comparison runs is `93.035377` to `93.042077`, drifting
    #:   with Σ.  ** The CLAUSE this arm reasons from is unharmed and is in fact stronger: ** the
    #:   reference still sits BETWEEN `94.064375` and `92.704706`, and against the re-measured
    #:   interval the derivation is `3.16` to `3.45` times further from it than the coded literal
    #:   rather than `1.81`.  The banked values are the record and are not edited.*
    g('Ⓥ② the three figures: 94.064375 at three flavours (+1.160689 per cent), 92.704706 on the '
      'instrument`s own N_eff (-0.301555 per cent), against the 92.98510750 this revision took '
      'for the reference -- `r8028` re-measures that at 93.035 to 93.042 and the bracketing, '
      'which is what this arm reasons from, holds either way',
      abs(float(_3['eV_per_omnuh2']) - (94.064375)) < (5e-6)
      and abs(float(_3['gap_to_reference_per_cent']) - (1.160689)) < (5e-6)
      and abs(float(_n['eV_per_omnuh2']) - (92.704706)) < (5e-6)
      and abs(float(_n['gap_to_reference_per_cent']) - (-0.301555)) < (5e-6)
      and abs(float(V['reference']) - (92.98510750)) < (5e-8),
      'the reference sits BETWEEN the two constructions this instrument admits')
    _cg = 100.0 * (V['coded'] / V['reference'] - 1.0)
    g('Ⓥ③ ⛔ and the coded 93.14 sits +0.166578 per cent away where the derivation sits -0.301555, '
      'so adopting the derivation would move the conversion AWAY by a factor of 1.81 on the figure '
      'read here — which is why the record says it was not adopted, and `r8028``s re-measurement '
      'makes that factor 3.16 to 3.45, so the ruling is reinforced and not disturbed',
      abs(float(_cg) - (0.166578)) < (5e-6)
      and abs(abs(float(_n['gap_to_reference_per_cent'] / _cg)) - (1.81)) < (5e-3)
      and W['conversion_adopted'] is False,
      'ruling 4`s premise fails, and the refusal is on the record')

    # ---------------------------------------------------------------- Ⓟ every printed figure pinned
    print('\nⓟ EVERY FIGURE THIS RECEIPT AND ITS INDEX ROW PRINT, PINNED')
    g('Ⓟ① the ladder`s seven epochs',
      abs(float(VAR['live_reference']['z_tau1']) - (1091.0185156)) < (5e-7)
      and abs(float(VAR['file_alpha_B_as_written']['z_tau1']) - (1093.5225562)) < (5e-7)
      and abs(float(VAR['recfast_pequignot']['z_tau1']) - (1090.8137298)) < (5e-7)
      and abs(float(VAR['recfast_v1p5']['z_tau1']) - (1091.0604797)) < (5e-7)
      and abs(float(VAR['recfast_floor_z20']['z_tau1']) - (1090.8155952)) < (5e-7)
      and abs(float(VAR['recfast_start_z4000']['z_tau1']) - (1090.8133681)) < (5e-7)
      and abs(float(VAR['recfast_no_fudge']['z_tau1']) - (1089.9726696)) < (5e-7),
      'seven pins')
    g('Ⓟ② the moves and the gap fractions: -0.2047858, +2.5040406, 18.7, 12.9 and the instrument`s '
      'own crossing 1091.0187433',
      abs(float(VAR['recfast_pequignot']['move_from_live']) - (-0.2047858)) < (5e-7)
      and abs(float(VAR['file_alpha_B_as_written']['move_from_live']) - (2.5040406)) < (5e-7)
      and abs(float(100.0 * abs(VAR['recfast_pequignot']['move_from_live'])
                    / abs(VAR['live_reference']['gap_to_camb'])) - (18.7)) < (5e-2)
      and abs(float(100.0 * (1.0 - H['scale_that_would_land_on_camb'])) - (12.9)) < (5e-2)
      and abs(float(H['instrument_own_z_tau1']) - (1091.0187433)) < (5e-7),
      'five pins')
    #: ⛭ the helium configurations' own figures are asserted by `check_radiation_content`, which
    #:   reads them from four live imports; this receipt does not reprint them, so it does not have
    #:   to pin them.  What it pins is the TRANSPOSITION's two exponents, which it does print.
    g('Ⓟ③ the transposition`s own numbers: the denominator`s 0.6166 and the assembled -0.9052, both '
      'read off the dead function`s source line rather than retyped',
      abs(float(DEAD_DENOM) - (0.6166)) < (5e-5)
      and abs(float(DEAD_EXP) - (0.9052)) < (5e-5),
      'the fit has t^-0.6166 / (1 + 0.6703 t^0.53)')
    g('Ⓟ④ the conversion`s figures AS THIS REVISION READ THEM: 94.064375, 92.704706, 93.14, '
      '92.98510750, +1.160689, -0.301555, +0.166578 and 1.81 -- the last three superseded for the '
      'LIVE reference by `r8028` and pinned here as the record',
      abs(float(_3['eV_per_omnuh2']) - (94.064375)) < (5e-6)
      and abs(float(_n['eV_per_omnuh2']) - (92.704706)) < (5e-6)
      and abs(float(V['coded']) - (93.14)) < (5e-3)
      and abs(float(V['reference']) - (92.98510750)) < (5e-8)
      and abs(float(_3['gap_to_reference_per_cent']) - (1.160689)) < (5e-6)
      and abs(float(_n['gap_to_reference_per_cent']) - (-0.301555)) < (5e-6)
      and abs(float(_cg) - (0.166578)) < (5e-6)
      and abs(abs(float(_n['gap_to_reference_per_cent'] / _cg)) - (1.81)) < (5e-3),
      'eight pins')
    g('Ⓟ⑤ the coefficient ratios 1.6482 and 1.0189, the two-photon rate 8.2245809, the helium '
      'fractions 2.039e-09 and 0.9405, the floor`s +0.0018655 and the start`s -0.0003616',
      abs(float(C3['file_over_recfast']) - (1.6482)) < (5e-4)
      and abs(float(C3['live_over_recfast']) - (1.0189)) < (5e-4)
      and abs(float(H['Lam2s']) - (8.2245809)) < (5e-8)
      and abs(float(H['x_HeII_at']['1500']) - (2.039e-09)) < (1.0e-12)
      and abs(float(H['x_HeII_at']['2500']) - (0.9405)) < (5e-5)
      and abs(float(VAR['recfast_floor_z20']['z_tau1']
                    - VAR['recfast_pequignot']['z_tau1']) - (0.0018655)) < (5e-7)
      and abs(float(D_START) - (-0.0003616)) < (1.0e-7)
      and abs(float(abs(D_START)) - (0.0003616)) < (1.0e-7)
      and abs(float(D_FLOOR) - (0.0018655)) < (5e-7),
      'nine pins')
    g('Ⓟ⑥ and the counts: 26 arms in the driver, 4 refuted, 0 failed, 0 CAMB solves. ⌗ *Was `24` '
      'and `3`: the fourth refutation is `Ⓦ③`, which the first pass never measured because a '
      'different claim had taken its label*',
      W['arms_run'] == 26 and W['refuted_count'] == 4
      and W['arms_failed'] == [] and W['camb_solves'] == 0,
      '%d arms, %d refuted' % (W['arms_run'], W['refuted_count']))

    # ---------------------------------------------------------------- Ⓡ the record
    print('\nⓡ THE RECORD')
    g('Ⓡ① the point is cc66`s own shared point, not r7946`s physical point',
      abs(float(W['point']['ombh2']) - 0.0224) > 1e-5
      and abs(float(W['point']['H0']) - (68.0372665)) < (5e-7),
      'ombh2 %.18f' % float(W['point']['ombh2']))
    g('Ⓡ② cc66`s history bank has NOT landed, the x_e comparison is declared OWED, and this side`s '
      'two histories are banked so it is one subtraction when it arrives',
      W['owed']['landed'] is False and W['owed']['this_sides_history_banked'] is True
      and os.path.exists(os.path.join(R7988, 'histories.npz')),
      json.dumps(W['owed'], ensure_ascii=False)[:120])
    g('Ⓡ③ and the FOUR refuted calls each carry a restatement on the record, `Ⓦ③` among them — '
      'the registered five-receipt bound, refuted by a sixth that is this line`s own and repaired '
      'rather than routed. ⌗ *A bound this revision first reported as HELD, which is why it is '
      'named here rather than only counted*',
      len(W['refuted']) == 4 and all(v for v in W['refuted'].values())
      and any(k.startswith('Ⓦ③') for k in W['refuted']),
      '%d refuted: %s' % (len(W['refuted']), '; '.join(sorted(k.split(' ')[0] for k in W['refuted']))))

    print('\n' + '=' * 104)
    print('  %d arm-checks, %d failed' % (len(RAN), len(FAILS)))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
