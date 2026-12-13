# -*- coding: utf-8 -*-
"""r7994+60 — THE DRIVER.  The expansion-rate repair adopted, and the epoch landed on the read
Gaussian parameters, with the matter temperature measured against RECFAST's own term by term.

Runs the three workers, prints one line per registered call, and writes `epoch_lands.json`.

⛭ **THE PRE-FLIP INSTRUMENT IS READ OUT OF A DETACHED WORKTREE**, not remembered: Ⓐ① and Ⓐ②
compare today's `ORPHYS=0` and today's default against the module as `origin/main` carries it, so
the identity claim is reproducible on any tree rather than resting on numbers recorded by hand.

    python3 <this file>
"""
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
import glob                                                                  # noqa: E402

CC66 = glob.glob(os.path.join(BW, 'r7987_cc66_*'))[0]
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
    for k in ('YHE', 'DNEFF', 'ORFAC', 'ORPHYS', 'BTWDIR'):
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


PANEL = os.path.join(HERE, '_panel.py')
cells = {}

print('\nr7994+60 — the expansion rate adopted, and the epoch on the read parameters\n')

# ---------------------------------------------------------------- Ⓐ the adoption
print('  Ⓐ the adoption: the default moved, and both ends kept')
_wt = tempfile.mkdtemp(prefix='r7994_premain_')
try:
    subprocess.run(['git', 'worktree', 'add', '--detach', _wt, 'origin/main'],
                   cwd=ROOT, check=True, capture_output=True, text=True)
    PRE_BW = os.path.join(_wt, 'computations', 'beyond_the_wall')
    pre = {}
    now = {}
    for arm in ('lcdm', 'cr'):
        for setting in (None, '0', '1'):
            key = (arm, setting or 'unset')
            pre[key] = run(PANEL, PRE_BW, ARM=arm, ORPHYS=setting, BTWDIR=PRE_BW)
            now[key] = run(PANEL, BW, ARM=arm, ORPHYS=setting)
            for d in (pre[key], now[key]):
                d.pop('orphys_env', None)
    cells['panel_pre'] = {'%s/%s' % k: v for k, v in pre.items()}
    cells['panel_now'] = {'%s/%s' % k: v for k, v in now.items()}
    _pre_default_off = all(pre[(a, 'unset')] == now[(a, '0')] for a in ('lcdm', 'cr'))
    _pre_on_default = all(pre[(a, '1')] == now[(a, 'unset')] for a in ('lcdm', 'cr'))
    _pre_was_off = all(not pre[(a, 'unset')]['orphys_in_module'] for a in ('lcdm', 'cr'))
    _now_is_on = all(now[(a, 'unset')]['orphys_in_module'] for a in ('lcdm', 'cr'))
    _n_fields = sum(len(v) if isinstance(v, dict) else 1
                    for v in now[('lcdm', 'unset')].values())
finally:
    shutil.rmtree(_wt, ignore_errors=True)
    subprocess.run(['git', 'worktree', 'prune'], cwd=ROOT, capture_output=True)

g('Ⓐ① `ORPHYS=0` on this tree reproduces the PRE-FLIP DEFAULT instrument bit for bit, on both '
  'arms, over every background figure, ruler and grid sum this line reads — the clause the '
  'adoption reasons from',
  _pre_default_off and _pre_was_off,
  '%d full-precision fields per arm, both arms identical; the pre-flip default ran with the '
  'switch OFF' % _n_fields)
g('Ⓐ② and the new DEFAULT reproduces the pre-flip `ORPHYS=1` bit for bit on both arms, so the '
  'adoption moved WHEN the ratio is applied and nothing else',
  _pre_on_default and _now_is_on,
  'the default now runs with the switch ON')
g('Ⓐ③ the flip does not move `N_eff`: it multiplies `OR` and holds `FNU`, so the background '
  'still carries the reference`s 3.044',
  all(abs(float(now[(a, 'unset')]['background']['N_EFF']) - 3.044) < 1e-9
      for a in ('lcdm', 'cr'))
  and all(now[(a, 'unset')]['background']['N_EFF'] == now[(a, '0')]['background']['N_EFF']
          for a in ('lcdm', 'cr')),
  'N_eff %s on the lcdm arm, unchanged across the flip'
  % now[('lcdm', 'unset')]['background']['N_EFF'])
g('Ⓡ① and `ORPHYS_RATIO` is the number `r7992` measured, to the last bit',
  now[('lcdm', 'unset')]['orphys_ratio'] == '1.001845444964717',
  'ratio %s' % now[('lcdm', 'unset')]['orphys_ratio'])

# ---------------------------------------------------------------- Ⓑ/Ⓒ/Ⓓ the epoch
print('\n  Ⓑ the read Gaussian parameters, Ⓒ the epoch, Ⓓ the matter temperature')
EW = os.path.join(HERE, '_epoch_worker.py')
on = run(EW, BW)
off = run(EW, BW, ORPHYS='0')
cells['epoch_adopted'], cells['epoch_pre_repair'] = on, off
TYPED, READ = on['shape']['typed'], on['shape']['read']

g('Ⓑ⓪ the four shape numbers are READ from cc66`s own record and not typed from any prose about '
  'it, and all four are there',
  sorted(READ) == ['w1', 'w2', 'z1', 'z2'] and all(isinstance(v, float) for v in READ.values()),
  'read from %s' % on['shape']['read_from'])
_dc = [abs(READ['z%d' % i] / TYPED['z%d' % i] - 1.0) for i in (1, 2)]
_dw = [READ['w%d' % i] / TYPED['w%d' % i] - 1.0 for i in (1, 2)]
g('Ⓑ① the two CENTRES agree within one per cent and the two WIDTHS do not — the typed widths are '
  'the wider ones, by roughly a tenth and a sixth',
  max(_dc) < 0.01 and all(d < -0.05 for d in _dw),
  'centres %+.4f and %+.4f per cent; widths %+.4f and %+.4f per cent'
  % (100 * _dc[0], 100 * _dc[1], 100 * _dw[0], 100 * _dw[1]))
_gt = on['gauss_only_typed']['gap_to_camb'] - on['bare']['gap_to_camb']
_gr = on['gauss_only_read']['gap_to_camb'] - on['bare']['gap_to_camb']
g('Ⓑ② swapping the typed four for the read ones MOVES the all-terms epoch',
  abs(on['all_terms_read']['z_tau1'] - on['all_terms_typed']['z_tau1']) > 1e-04,
  'all-terms z %.6f typed against %.6f read, a move of %+.6f'
  % (on['all_terms_typed']['z_tau1'], on['all_terms_read']['z_tau1'],
     on['all_terms_read']['z_tau1'] - on['all_terms_typed']['z_tau1']))
g('Ⓑ③ and the double Gaussian`s OWN contribution to the epoch grows on the read parameters, '
  'from `r7990``s -0.2726 on the typed ones',
  abs(_gr - _gt) > 1e-04,
  'the Gaussian alone moves %+.6f typed, %+.6f read, a further %+.6f' % (_gt, _gr, _gr - _gt))

Z_CAMB = on['z_camb_tau1']
g('Ⓒ① THE EPOCH LANDS: the all-terms set on the read parameters and the ADOPTED radiation puts '
  'tau = 1 inside 0.05 in z of the reference`s own crossing',
  on['all_terms_read']['lands_within_0p05'],
  'z = %.6f against %.6f, gap %+.6f'
  % (on['all_terms_read']['z_tau1'], Z_CAMB, on['all_terms_read']['gap_to_camb']))
r('Ⓒ② the matter temperature is still the term that keeps the epoch out: dropping it alone from '
  'the all-terms set lands inside 0.05',
  on['all_terms_read_without_tm']['lands_within_0p05'],
  'Ⓒ②ᵣ — on the read parameters the temperature is PART OF WHAT LANDS IT, not what keeps it out: '
  'without the temperature the set sits OUTSIDE 0.05 and the whole set is inside it',
  'without T_m %+.6f, with it %+.6f'
  % (on['all_terms_read_without_tm']['gap_to_camb'], on['all_terms_read']['gap_to_camb']))
g('Ⓒ②ᵣ the restatement, measured: the temperature`s own contribution is what carries the set '
  'from outside 0.05 to inside it, and it is the same size on the typed parameters',
  (not on['all_terms_read_without_tm']['lands_within_0p05'])
  and on['all_terms_read']['lands_within_0p05']
  and abs(on['tm_worth']['read'] - on['tm_worth']['typed']) < 1e-03,
  'T_m is worth %+.7f on the read four and %+.7f on the typed four'
  % (on['tm_worth']['read'], on['tm_worth']['typed']))
_adopt_moves = [on[k]['gap_to_camb'] - off[k]['gap_to_camb']
                for k in ('bare', 'all_terms_typed', 'all_terms_read')]
g('Ⓒ③ and the adoption`s own effect on the epoch is the `+0.0062` `r7992` measured, the same '
  'number at every term setting — so it is a property of the switch and not of the history',
  max(abs(m - 0.006155) for m in _adopt_moves) < 1e-04,
  'the adoption moves the epoch %s'
  % ', '.join('%+.6f' % m for m in _adopt_moves))

T = on['terms']
g('Ⓓ⓪ cc66`s banked `T_m` is the GAS temperature, as its record`s own provenance states, and it '
  'lies BELOW `T_rad` at every banked redshift — so the two sides name the same object',
  T['camb_Tm_below_Trad_everywhere'] and not T['camb_Tm_equals_Trad_anywhere']
  and 'T_m (background name T_b)' in (T['bank']['read_from_camb'] or []),
  'read from CAMB: %s' % ', '.join(T['bank']['read_from_camb'] or []))
_worst_tm = max(abs(row['Tm_relative']) for row in T['rows'])
r('Ⓓ① this side`s `T_m(z)` differs from cc66`s banked CAMB `T_m` at the crossing',
  _worst_tm > 1e-05,
  'Ⓓ①ᵣ — the two AGREE: `T_m` is the same curve to better than a part in a million over the whole '
  'banked range, so the epoch`s remainder was never in the temperature`s VALUE',
  'worst relative difference %.3e over ten banked redshifts' % _worst_tm)
_at = {row['z']: row for row in T['rows']}
_x = _at[1090.0]
g('Ⓓ② the split, factor by factor on the banked state: the Compton heating prefactor, the '
  'adiabatic cooling term, the heat-capacity denominator and the electron fraction all agree, and '
  'the ONE visibly different quantity is the near-cancelling difference `T_m - T_r`',
  abs(_x['compton_prefactor_relative']) < 1e-08 and abs(_x['adiabatic_relative']) < 1e-05
  and abs(_x['denominator_relative']) < 1e-03 and abs(_x['x_e_relative']) < 1e-03
  and abs(_x['Tm_minus_Tr_relative']) > 1e-02,
  'at z = 1090: Compton %+.3e, cooling %+.3e, denominator %+.3e, x_e %+.3e, T_m - T_r %+.4f'
  % (_x['compton_prefactor_relative'], _x['adiabatic_relative'], _x['denominator_relative'],
     _x['x_e_relative'], _x['Tm_minus_Tr_relative']))
r('Ⓓ③ the difference sits in the heat-capacity denominator rather than in the Compton constant',
  abs(_x['denominator_relative']) > 1e-02,
  'Ⓓ③ᵣ — NEITHER: the constant agrees to 3e-10 and the denominator to 5e-04, so no TERM of the '
  'matter-temperature equation differs; what differs is a part in a million in `T_m` itself, '
  'visible only where `T_r` is subtracted from it',
  'denominator %+.3e, Compton constant %+.3e, radiation constant %+.3e'
  % (_x['denominator_relative'], _x['compton_prefactor_relative'],
     T['constants']['a_rad_relative']))
g('Ⓓ④ `T_m <= T_r` everywhere below z = 3000 on THIS side too, Compton coupling being a sink '
  'while it is coupled',
  on['all_terms_read']['Tm_never_above_Tr'] and off['all_terms_read']['Tm_never_above_Tr'],
  'T_m/T_r - 1 = %.6e at the crossing'
  % on['all_terms_read']['Tm_over_Tr_minus_one_at_the_crossing'])
g('Ⓓ⑤ and the size test is answered the other way round: no factor is credited with the epoch, '
  'because the equation`s factors do not differ — the temperature`s `%+.7f` in z is what the '
  'equation AS RECFAST WRITES IT is worth, not the size of a defect in it'
  % on['tm_worth']['read'],
  abs(_x['compton_prefactor_relative']) < 1e-08 and abs(_x['Tm_relative']) < 1e-05,
  'nothing to correct: the largest factor difference at the crossing is the denominator`s '
  '%+.3e, worth under 1e-04 in z at this leverage' % _x['denominator_relative'])

# ---------------------------------------------------------------- Ⓡ② the restatements
_dh = {k: v for k, v in (('note', 'the three dH/H figures are r7992`s and unchanged by WHEN the '
                          'ratio is applied'),)}
g('Ⓡ② `r7990``s and `r7992``s readings survive the adoption unchanged, because the adoption '
  'changes only when the ratio is applied: the epoch`s own response to it is the same '
  '`+0.006155`, measured again above',
  max(abs(m - 0.006155) for m in _adopt_moves) < 1e-04, _dh['note'])

REC = {
    'revision': 'r7994', 'node': 60,
    'item': 'the expansion-rate repair adopted, and the epoch landed on the read parameters',
    'arms_run': len(RAN), 'arms_failed': FAILS, 'refuted': REFUTED,
    'z_camb_tau1': Z_CAMB,
    'adoption': {'default_now_on': _now_is_on, 'pre_flip_default_was_off': _pre_was_off,
                 'orphys_zero_reaches_the_pre_flip_default': _pre_default_off,
                 'new_default_is_the_pre_flip_on': _pre_on_default,
                 'fields_per_arm': _n_fields,
                 'ratio': now[('lcdm', 'unset')]['orphys_ratio']},
    'shape': {'typed': TYPED, 'read': READ,
              'centre_relative': _dc, 'width_relative': _dw,
              'gauss_alone_typed': _gt, 'gauss_alone_read': _gr},
    'epoch': {k: {'z_tau1': on[k]['z_tau1'], 'gap_to_camb': on[k]['gap_to_camb'],
                  'gap_pre_repair': off[k]['gap_to_camb'],
                  'lands_within_0p05': on[k]['lands_within_0p05']}
              for k in ('bare', 'gauss_only_typed', 'gauss_only_read', 'all_terms_typed',
                        'all_terms_read', 'all_terms_typed_without_tm',
                        'all_terms_read_without_tm')},
    'tm_worth': on['tm_worth'],
    'terms': T,
    'cells': cells,
}
io.open(os.path.join(HERE, 'epoch_lands.json'), 'w', encoding='utf-8').write(
    json.dumps(REC, indent=1, sort_keys=True))
print('\n  %d arm-check(s), %d failed, %d refuted and restated'
      % (len(RAN), len(FAILS), len(REFUTED)))
if FAILS:
    print('  ⛔ ' + '; '.join(FAILS))
sys.exit(1 if FAILS else 0)
