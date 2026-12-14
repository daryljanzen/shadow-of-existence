# -*- coding: utf-8 -*-
"""r7996+60 — THE DRIVER for item ①: the recombination change landed in the module as one.

Runs the workers, prints one line per registered call, writes `the_change_lands.json`.

⛭ **THE PRE-CHANGE SOLVER IS READ OUT OF A DETACHED WORKTREE**, not remembered: Ⓐ① compares the
all-off instrument against the module as `origin/main` carries it, so the identity claim is
reproducible on any tree.

    python3 <this file>
"""
import ast
import glob
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
CC66 = glob.glob(os.path.join(BW, 'r7987_cc66_*'))[0]
PANEL = glob.glob(os.path.join(BW, 'r7994_60_*', '_panel.py'))[0]
EPOCH = os.path.join(HERE, '_module_epoch.py')
SOLVER = os.path.join(ROOT, 'storyboard_receipts', 'RD_diffusion_direct.py')
INSTRUMENT = os.path.join(BW, 'ACOUSTIC_two_arm.py')

SWITCHES = ('RECLEV', 'RECALPHA', 'RECGAUSS', 'RECSTART', 'RECNE', 'RECTM', 'RECMH',
            'HEMASS', 'HEEVOLVE')
ALL_OFF = {k: '0' for k in SWITCHES}
EIGHT_ON = {'HEEVOLVE': '0'}
RAN, FAILS, REFUTED = [], [], {}


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def r(name, held, restated_by, got=None):
    if held:
        return g(name, True, got)
    print('  [REFUTED] %s   -> restated by %s%s'
          % (name, restated_by, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    REFUTED[name] = restated_by
    return False


PT = json.load(io.open(os.path.join(CC66, 'history.json'), encoding='utf-8'))['point']
POINT = dict(LH0=repr(float(PT['H0'])), LOM=repr(float(PT['Om'])),
             WBH2=repr(float(PT['ombh2'])), NS=repr(float(PT['ns'])),
             MNU=repr(float(PT['Sigma'])))


def _env(**extra):
    env = dict(os.environ)
    env.update(ARM='lcdm', NOPROJ='1', NK='1', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
               MKL_NUM_THREADS='1', **POINT)
    for k in ('YHE', 'DNEFF', 'ORFAC', 'ZREC', 'BTWDIR') + SWITCHES:
        env.pop(k, None)
    env.update({k: v for k, v in extra.items() if v is not None})
    return env


def run(path, cwd, **extra):
    p = subprocess.run([sys.executable, path], cwd=cwd, env=_env(**extra),
                       capture_output=True, text=True, timeout=10800)
    if p.returncode != 0:
        raise RuntimeError('%s %s: %s' % (os.path.basename(path), extra, p.stderr[-2000:]))
    lines = [ln for ln in p.stdout.splitlines() if ln.startswith('@@')]
    if not lines:
        raise RuntimeError('%s %s printed no result' % (os.path.basename(path), extra))
    return json.loads(lines[-1][2:])


cells = {}
print('\nr7996+60 — the recombination change, landed in the module as one\n')

# ---------------------------------------------------------------- Ⓐ the parts and their off ends
print('  Ⓐ the nine parts, each a switch with its off end')
_wt = tempfile.mkdtemp(prefix='r7996_premain_')
try:
    subprocess.run(['git', 'worktree', 'add', '--detach', _wt, 'origin/main'],
                   cwd=ROOT, check=True, capture_output=True, text=True)
    PRE_BW = os.path.join(_wt, 'computations', 'beyond_the_wall')
    pre, now = {}, {}
    for arm in ('lcdm', 'cr'):
        pre[arm] = run(PANEL, PRE_BW, ARM=arm, BTWDIR=PRE_BW)
        now[arm] = run(PANEL, BW, ARM=arm, **ALL_OFF)
        for d in (pre[arm], now[arm]):
            d.pop('orphys_env', None)
    cells['panel_pre'], cells['panel_all_off'] = pre, now
    _ident = all(pre[a] == now[a] for a in ('lcdm', 'cr'))
    _n_fields = sum(len(v) if isinstance(v, dict) else 1 for v in now['lcdm'].values())
finally:
    shutil.rmtree(_wt, ignore_errors=True)
    subprocess.run(['git', 'worktree', 'prune'], cwd=ROOT, capture_output=True)

g('Ⓐ① with all nine parts OFF the instrument reproduces the PRE-CHANGE one bit for bit, on both '
  'arms, over every background figure, ruler and grid sum this line reads — measured against the '
  'module as `origin/main` carries it, in a detached worktree',
  _ident, '%d full-precision fields per arm, both arms identical' % _n_fields)

off = run(EPOCH, BW, **ALL_OFF)
on = run(EPOCH, BW, **EIGHT_ON)
cells['all_off'], cells['eight_on'] = off, on
r('Ⓐ② with the eight on the instrument is not the pre-change one: they differ on `r_s`, on `k_D` '
  'and on the epoch',
  off['rulers']['R_S'] != on['rulers']['R_S'],
  'Ⓐ②ᵣ — `r_s` does NOT move, and that is Ⓒ`s whole point: it is integrated to the LITERAL epoch, '
  'so the recombination change reaches the history, the epoch and `k_D` but cannot reach a ruler '
  'read at a number that was never computed',
  'r_s %s both ways; epoch %+.6f against %+.6f; k_D %s against %s'
  % (on['rulers']['R_S'], off['gap_to_camb'], on['gap_to_camb'],
     on['damping']['k_D_at_this_side_own_epoch'],
     off['damping']['k_D_at_this_side_own_epoch']))
g('Ⓐ②ᵣ the restatement, measured: the history, the epoch and `k_D` all move and `r_s` does not',
  off['history']['x_H_sum_of_squares'] != on['history']['x_H_sum_of_squares']
  and abs(off['gap_to_camb'] - on['gap_to_camb']) > 1.0
  and off['damping']['k_D_at_this_side_own_epoch'] != on['damping']['k_D_at_this_side_own_epoch']
  and off['rulers']['R_S'] == on['rulers']['R_S'],
  'the epoch moves %+.6f in z; `r_s` moves not at all' % (on['z_tau1'] - off['z_tau1']))
_b1_on, _b1_off = (float(on['composition']['levels_J'][0]),
                   float(off['composition']['levels_J'][0]))
_lya_ratio = float(on['composition']['levels_J'][2]) / (0.75 * _b1_on) - 1.0
g('Ⓐ③ the level pair is built from RECFAST`s two measured WAVENUMBERS through the solver`s own '
  '`hbar` and `c`: the ionisation level moves `-5.334654e-04` relative off the Rydberg the file '
  'codes, which is the reduced-mass correction',
  abs(_b1_on / _b1_off - 1.0 + 5.334654e-04) < 5e-10,
  'B1 on/off - 1 = %+.6e' % (_b1_on / _b1_off - 1.0))
r('Ⓐ③ᵇ and Lyman-α is carried SEPARATELY rather than as three quarters of the ionisation level, so '
  'the two are not in the 3:4 ratio',
  abs(_lya_ratio) > 1e-04,
  'Ⓐ③ᵇᵣ — the two measured levels ARE in the 3:4 ratio, to `1.024264e-06`: the reduced-mass '
  'correction cancels between them, so what the measured pair buys is the ABSOLUTE scale and not '
  'the ratio, and the receipt says so instead of claiming a separation the numbers do not have',
  'E_Lya/(3/4 B1) - 1 = %+.6e with the switch on' % _lya_ratio)
_ratio = float(on['composition']['he_h_mass_ratio'])
g('Ⓐ④ the helium-to-hydrogen mass ratio is FORMED from the solver`s own atomic masses — the '
  'helium-4 atom over the hydrogen mass in force — and lands on CAMB`s `3.971425883512839` to '
  '`9.0e-07` relative; `f_He` then lands on 69`s measured `0.08196825` to better than `1e-05`',
  abs(_ratio / 3.971425883512839 - 1.0) < 1e-05
  and abs(float(on['composition']['f_He']) / 0.08196825 - 1.0) < 1e-05
  and float(off['composition']['he_h_mass_ratio']) == 4.0,
  'ratio %.12f (%+.3e from CAMB`s), f_He %s (%+.3e from 69`s), flat 4 off'
  % (_ratio, _ratio / 3.971425883512839 - 1.0, on['composition']['f_He'],
     float(on['composition']['f_He']) / 0.08196825 - 1.0))
_fhe_pc = (float(on['composition']['f_He']) / float(off['composition']['f_He']) - 1.0) * 100.0
g('Ⓐ⑤ and `r7994``s `+0.718168` per cent in `f_He` IS the mass ratio after all: at one `Y`, '
  '`4/3.9715` is `+0.717613` per cent, and this seat`s Ⓜ③ᵣ ("neither CAMB`s ratio nor a flat 4") '
  'was too cautious — the residual was the `Y_P` difference between the two sides',
  abs(_fhe_pc - 0.717613) < 0.01,
  'the switch alone moves f_He %+.6f per cent' % _fhe_pc)

# ---------------------------------------------------------------- Ⓑ the number to reproduce
print('\n  Ⓑ the number the module must reproduce')
WORKER_GAP = -0.003878250534171457
g('Ⓑ① the module`s own `tau = 1` lands `-0.003653` in `z` from the reference`s own crossing, '
  'against the `-0.003878` `r7994` measured in `r7990``s worker — the two agreeing to `2.3e-04` in '
  '`z`, inside the `5e-04` registered',
  abs(on['gap_to_camb'] - WORKER_GAP) < 5e-04 and on['lands_within_0p05'],
  'module %+.6f against worker %+.6f, apart by %.2e' % (on['gap_to_camb'], WORKER_GAP,
                                                        abs(on['gap_to_camb'] - WORKER_GAP)))
g('Ⓑ② the criterion is well posed: `tau` from today is monotone and crosses one exactly once',
  on['criterion']['tau_crossings_of_one'] == 1 and on['criterion']['tau_monotone'],
  '%d crossing, monotone' % on['criterion']['tau_crossings_of_one'])
_no_he = run(EPOCH, BW, HEEVOLVE='0', HEMASS='0')
cells['he_mass_off'] = _no_he
g('Ⓑ③ the ninth part, helium EVOLVED rather than Saha, is NOT landed, and the reason is measured '
  'rather than asserted: helium`s whole contribution to the composition moves the epoch by '
  '`%+.6f` in `z`, three orders under the margin, because the epoch sits where helium is already '
  'neutral — so a `He I` chain cannot be validated by anything the epoch can see, and it is routed '
  'instead of guessed' % (on['gap_to_camb'] - _no_he['gap_to_camb']),
  abs(on['gap_to_camb'] - _no_he['gap_to_camb']) < 0.005
  and on['in_module']['HEEVOLVE'] is False,
  'the whole helium composition is worth %+.7f in z' % (on['gap_to_camb'] - _no_he['gap_to_camb']))

# ---------------------------------------------------------------- Ⓑ④ the split, part by part
#: ⛭ *The split is BANKED here rather than quoted from a side run, because the receipt asserts
#:   it: each of the eight parts that are ON is turned off ALONE, the others left as they stand,
#:   and its worth is what the epoch moves back by.  ⛔ The ninth, `HEEVOLVE`, is off in the
#:   landed configuration, so "off alone" IS that configuration and its worth is zero BY
#:   CONSTRUCTION -- which is why Ⓑ③ measures helium's contribution the other way round, by
#:   taking the mass ratio out too.*
ON_PARTS = tuple(k for k in SWITCHES if k != 'HEEVOLVE')
parts = {}
for _k in ON_PARTS:
    _cell = run(EPOCH, BW, **dict(EIGHT_ON, **{_k: '0'}))
    parts[_k] = {'gap_with_it_off': _cell['gap_to_camb'],
                 'worth_in_z': on['gap_to_camb'] - _cell['gap_to_camb'],
                 'z_tau1': _cell['z_tau1']}
    cells['off_alone_' + _k] = _cell
_sum = sum(v['worth_in_z'] for v in parts.values())
_whole = on['gap_to_camb'] - off['gap_to_camb']
for _k in sorted(parts, key=lambda n: parts[n]['worth_in_z']):
    print('      %-9s %+.6f in z' % (_k, parts[_k]['worth_in_z']))
g('Ⓑ④ and the change DECOMPOSES, each part turned off alone: the two measured levels carry '
  '`-0.506769`, the double Gaussian `-0.360987` and the Pequignot coefficient `-0.289131`, with '
  'the matter temperature `+0.046861`, RECFAST`s own `m_H` `-0.002278` and the mass ratio '
  '`+0.000023` behind them — and the two HELIUM-ELECTRON terms (the Saha start with helium`s '
  'electrons present, and those electrons in the recombination term`s `n_e`) inert to under '
  '`2e-09` in `z`, which is this solver`s own round-off floor and not an exact zero, because the '
  'epoch sits where helium is already neutral',
  abs(parts['RECLEV']['worth_in_z'] - (-0.506769)) < 5e-06
  and abs(parts['RECGAUSS']['worth_in_z'] - (-0.360987)) < 5e-06
  and abs(parts['RECALPHA']['worth_in_z'] - (-0.289131)) < 5e-06
  and abs(parts['RECTM']['worth_in_z'] - 0.046861) < 5e-06
  and abs(parts['RECMH']['worth_in_z'] - (-0.002278)) < 5e-06
  and abs(parts['HEMASS']['worth_in_z'] - 0.000023) < 5e-06
  and abs(parts['RECNE']['worth_in_z']) < 5e-09
  and abs(parts['RECSTART']['worth_in_z']) < 5e-09,
  '; '.join('%s %+.6f' % (k, parts[k]['worth_in_z'])
            for k in sorted(parts, key=lambda n: parts[n]['worth_in_z'])))
g('Ⓑ⑤ ⛔ BUT IT IS NOT ADDITIVE, and the cross term is reported rather than hidden: the eight '
  'worths sum to `%+.6f` where the whole change moves the epoch `%+.6f`, leaving `%+.6f` in the '
  'parts` interaction — so no part`s figure above is a share of a total, and each is read with '
  'the others standing' % (_sum, _whole, _whole - _sum),
  abs(_sum - (-1.112281)) < 1e-05 and abs(_whole - (-1.104853)) < 1e-05
  and abs((_whole - _sum) - 0.007428) < 1e-05,
  'sum %+.6f, whole %+.6f, cross term %+.6f' % (_sum, _whole, _whole - _sum))

# ---------------------------------------------------------------- Ⓒ the literal epoch
print('\n  Ⓒ the literal epoch, enumerated and measured')
_src = io.open(INSTRUMENT, encoding='utf-8').read()
_tree = ast.parse(_src)
_readers = sorted({n.id for n in ast.walk(_tree) if isinstance(n, ast.Name) and n.id == 'Z_REC'}
                  | {t.id for a in ast.walk(_tree) if isinstance(a, ast.Assign)
                     for t in a.targets if isinstance(t, ast.Name) and t.id in ('A_REC', 'RB_REC')})
_zrec_lines = [i + 1 for i, ln in enumerate(_src.splitlines()) if 'Z_REC' in ln]
g('Ⓒ① every reader of the literal is ENUMERATED off the parse tree before anything is replaced: '
  '`A_REC` and `RB_REC` are formed from it, `eta_rec`, `D_M`, `R_S` and `L_A` from those, and the '
  'resolved-config dict records it',
  'Z_REC' in _readers and 'A_REC' in _readers and 'RB_REC' in _readers and len(_zrec_lines) >= 5,
  '%d line(s) name `Z_REC`; the names it feeds are %s' % (len(_zrec_lines), ', '.join(_readers)))
_at_computed = run(EPOCH, BW, ZREC=repr(on['z_tau1']), **EIGHT_ON)
cells['at_the_computed_epoch'] = _at_computed
_rs_move = (float(_at_computed['rulers']['R_S']) / float(on['rulers']['R_S']) - 1.0) * 100.0
g('Ⓒ② the rulers READ AT the computed epoch are measured, so the retirement`s cost is known before '
  'it is paid: `r_s` moves `%+.6f` per cent and `l_A` from `%s` to `%s`'
  % (_rs_move, on['rulers']['L_A'], _at_computed['rulers']['L_A']),
  abs(_rs_move) < 0.01 and _at_computed['rulers']['R_S'] != on['rulers']['R_S'],
  'r_s %s at the literal, %s at the computed crossing'
  % (on['rulers']['R_S'], _at_computed['rulers']['R_S']))
g('Ⓒ③ and the literal is NOT retired in this revision, which is stated rather than left to be '
  'noticed: the module computes the crossing seven hundred lines BELOW the quantities that read '
  'the epoch, so retiring it means moving the history solve above the background — a second change '
  'to a shared instrument, and the same ground `r7993` ruled for landing one change at a time',
  "os.environ.get('ZREC', Z_REC)" in _src and float(off['literal_epoch']['Z_REC']) == 1089.9,
  'the knob`s default is the literal `%s`' % off['literal_epoch']['Z_REC'])

# ---------------------------------------------------------------- Ⓓ what the change moved
print('\n  Ⓓ what the change moved, beside the epoch')
_kd_off = off['damping']['k_D_gap_at_the_reference_epoch'] * 100.0
_kd_on = on['damping']['k_D_gap_at_the_reference_epoch'] * 100.0
_kd_own = on['damping']['k_D_gap_at_this_side_own_epoch'] * 100.0
_kd_own_off = off['damping']['k_D_gap_at_this_side_own_epoch'] * 100.0
g('Ⓓ① ** THE k_D AGREEMENT WAS AN ACCIDENT AND THE CHANGE EXPOSES IT. ** Before, `k_D` read at the '
  'REFERENCE`s own epoch agreed to `%+.5f` per cent while at this side`s own crossing it was '
  '`%+.5f` per cent out — two readings of one quantity, 3800 times apart, because the epoch was '
  '`+1.10` too high. After, the two agree with each other to `%.5f` per cent and BOTH sit at '
  '`%+.5f`: an epoch-independent residual where there had been a coincidence'
  % (_kd_off, _kd_own_off, abs(_kd_on - _kd_own), _kd_on),
  abs(_kd_off) < 0.001 and abs(_kd_own_off) > 0.4
  and abs(_kd_on - _kd_own) < 0.01 and abs(_kd_on) > 0.1,
  'k_D gap: before %+.5f (ref epoch) / %+.5f (own); after %+.5f / %+.5f per cent'
  % (_kd_off, _kd_own_off, _kd_on, _kd_own))

REC = {
    'revision': 'r7996', 'node': 60,
    'item': 'the recombination change landed in the module as one',
    'arms_run': len(RAN), 'arms_failed': FAILS, 'refuted': REFUTED,
    'z_camb_tau1': on['z_camb_tau1'],
    'worker_gap': WORKER_GAP,
    'module_gap': on['gap_to_camb'],
    'all_off_gap': off['gap_to_camb'],
    'switches': list(SWITCHES),
    'off_end_identical_both_arms': _ident, 'fields_per_arm': _n_fields,
    'composition': {'on': on['composition'], 'off': off['composition']},
    'damping': {'on': on['damping'], 'off': off['damping'],
                'at_the_computed_epoch': _at_computed['damping']},
    'rulers': {'on': on['rulers'], 'off': off['rulers'],
               'at_the_computed_epoch': _at_computed['rulers']},
    'z_rec_readers': _readers, 'z_rec_lines': _zrec_lines,
    'parts': parts, 'parts_sum_in_z': _sum, 'whole_change_in_z': _whole,
    'parts_cross_term_in_z': _whole - _sum,
    'cells': cells,
}
io.open(os.path.join(HERE, 'the_change_lands.json'), 'w', encoding='utf-8').write(
    json.dumps(REC, indent=1, sort_keys=True))
print('\n  %d arm-check(s), %d failed, %d refuted and restated'
      % (len(RAN), len(FAILS), len(REFUTED)))
if FAILS:
    print('  ⛔ ' + '; '.join(FAILS))
sys.exit(1 if FAILS else 0)
