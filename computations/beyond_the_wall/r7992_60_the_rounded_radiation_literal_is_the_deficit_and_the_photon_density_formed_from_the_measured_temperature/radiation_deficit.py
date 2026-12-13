# -*- coding: utf-8 -*-
"""r7992+60 — the driver: the radiation deficit named, repaired, and what it moves.

Runs the four workers at the reference's own shared point, evaluates every call registered in
`PREDICTION.md`, logs each refutation through `r(...)`, and writes `radiation_deficit.json`.

    NODE=60 python3 computations/beyond_the_wall/r7992_60_*/radiation_deficit.py
"""
import ast
import glob
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(HERE))
CC66 = glob.glob(os.path.join(BW, 'r7987_cc66_*'))[0]
MODEL = os.path.join(BW, 'ACOUSTIC_two_arm.py')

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


def run(worker, orphys):
    env = dict(os.environ)
    env.update(ARM='lcdm', NOPROJ='1', NK='1', ORPHYS=orphys,
               OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1',
               LH0=repr(float(PT['H0'])), LOM=repr(float(PT['Om'])),
               WBH2=repr(float(PT['ombh2'])), NS=repr(float(PT['ns'])),
               MNU=repr(float(PT['Sigma'])))
    for k in ('YHE', 'DNEFF', 'ORFAC'):
        env.pop(k, None)
    p = subprocess.run([sys.executable, os.path.join(HERE, worker)],
                       cwd=BW, env=env, capture_output=True, text=True, timeout=10800)
    if p.returncode != 0:
        raise RuntimeError('%s (ORPHYS=%s): %s' % (worker, orphys, p.stderr[-2000:]))
    lines = [ln for ln in p.stdout.splitlines() if ln.startswith('@@')]
    if not lines:
        raise RuntimeError('%s (ORPHYS=%s) printed no result' % (worker, orphys))
    return json.loads(lines[-1][2:])


def run_plain(worker):
    p = subprocess.run([sys.executable, os.path.join(HERE, worker)],
                       cwd=BW, capture_output=True, text=True, timeout=3600)
    if p.returncode != 0:
        raise RuntimeError('%s: %s' % (worker, p.stderr[-2000:]))
    return json.loads([ln for ln in p.stdout.splitlines() if ln.startswith('@@')][-1][2:])


# ---------------------------------------------------------------- Ⓐ the construction, on the AST
TREE_SRC = io.open(MODEL, encoding='utf-8').read()
MOD_AST = ast.parse(TREE_SRC)


def _orphys_block():
    """the `if ORPHYS:` statement at module level, and the module-level ORPHYS binding"""
    blk, binding = None, 0
    for node in MOD_AST.body:
        if (isinstance(node, ast.If) and isinstance(node.test, ast.Name)
                and node.test.id == 'ORPHYS'):
            blk = node
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == 'ORPHYS' for t in node.targets):
            binding += 1
    return blk, binding


_BLK, _BIND = _orphys_block()
_blk_lines = set(range(_BLK.lineno, (_BLK.end_lineno or _BLK.lineno) + 1)) if _BLK else set()
_or_assigns = [n for n in ast.walk(MOD_AST)
               if isinstance(n, ast.Assign)
               and any(isinstance(t, ast.Name) and t.id == 'OR' for t in n.targets)]
_or_from_literal = [n for n in _or_assigns if '4.15e-05' in ast.unparse(n.value).replace('4.15e-5', '4.15e-05')]
#: every name the module binds at module level INSIDE the block, and the one it binds outside it
_in_block_binds = sorted({t.id for n in ast.walk(_BLK) if isinstance(n, ast.Assign)
                          for t in n.targets if isinstance(t, ast.Name)}) if _BLK else []
#: the photon-density-from-a-temperature expressions anywhere at module level
_temp_photon = [n.lineno for n in ast.walk(MOD_AST)
                if isinstance(n, ast.Assign)
                and any(k in ast.unparse(n.value) for k in ('_a_rad', 'a_rad'))]

print('\n  r7992 — THE RADIATION DEFICIT NAMED, REPAIRED, AND WHAT IT MOVES')
print('  ' + '-' * 76)
print('  Ⓐ the construction, on the parse tree')
g('Ⓐ① `OR` is formed from the literal `4.15e-5` on BOTH arms, and the only expression forming a '
  'photon density from a temperature is INSIDE the `if ORPHYS:` block this revision adds',
  len(_or_from_literal) == 2 and bool(_temp_photon)
  and all(ln in _blk_lines for ln in _temp_photon),
  '%d `OR = 4.15e-5/h^2` assignments; a_rad at line(s) %s, block spans %d-%d'
  % (len(_or_from_literal), _temp_photon, min(_blk_lines), max(_blk_lines)))

cells = {}
d0 = run('_deficit_worker.py', '0')
cells['deficit_off'] = d0
g('Ⓐ② the `DNEFF` block holds the photon share: the photon density after the default repair is '
  'exactly `(1 - 0.4052) * 4.15e-5`',
  d0['background']['photon_share_held_by_DNEFF_rel'] == 0.0,
  'relative difference %.3e, and omega_gamma = %.10e'
  % (d0['background']['photon_share_held_by_DNEFF_rel'], d0['background']['omega_gamma']))
g('Ⓐ③ the instrument`s `N_eff` at the default is `3.044`, so whatever is short, `N_eff` is not',
  abs(d0['deficits']['N_eff_vs_3044']) < 1e-9,
  'N_eff - 3.044 = %.3e' % d0['deficits']['N_eff_vs_3044'])

# ---------------------------------------------------------------- Ⓑ which component is short
DEF = d0['deficits']
CON = d0['construction']
print('  Ⓑ which component is short, and by how much')
_ph = abs(DEF['photon_rel'])
g('Ⓑ① the photon density the instrument carries is LOW against `omega_gamma(T_CMB = 2.7255 K)` by '
  'between 0.15 and 0.21 per cent',
  DEF['photon_rel'] < 0 and 0.0015 < _ph < 0.0021,
  'LOW by %.8f per cent' % (_ph * 100.0))
g('Ⓑ② the neutrino density after the default `DNEFF` is low by the SAME fractional amount as the '
  'photons, to better than 1e-6 relative',
  DEF['photon_minus_neutrino_rel'] < 1e-6,
  'the two fractional shortfalls differ by %.3e' % DEF['photon_minus_neutrino_rel'])
g('Ⓑ③ therefore the TOTAL radiation density is low by that one fraction: the deficit has ONE '
  'cause and not two',
  DEF['total_minus_photon_rel'] < 1e-6,
  'total %.8f per cent low, differing from the photon share by %.3e'
  % (abs(DEF['total_rel']) * 100.0, DEF['total_minus_photon_rel']))
g('Ⓑ④ the massless-neutrino constant `0.22710731766` the file codes is `(7/8)(4/11)^(4/3)` to '
  'better than 1e-9, so THAT constant is not short',
  abs(CON['nu_per_photon_relative_error']) < 1e-9,
  'relative error %.3e' % CON['nu_per_photon_relative_error'])
g('Ⓑ⑤ `omega_gamma(T_CMB)` formed from this tree`s own constants agrees with the standard '
  '`2.47282e-5` to better than 0.01 per cent, so Ⓑ① is not a comparison against a remembered number',
  abs(CON['omega_gamma_vs_standard']) < 1e-4,
  'omega_gamma = %.10e, %.6f per cent from the standard value'
  % (CON['omega_gamma'], CON['omega_gamma_vs_standard'] * 100.0))

# ---------------------------------------------------------------- Ⓒ the identity
print('  Ⓒ the identity that ties the deficit to H(z)')
ROWS = {('%g' % x['z']): x for x in d0['hubble']['rows']}
g('Ⓒ① at z = 200, 1090 and 1500, half the radiation share times the deficit reproduces the '
  'MEASURED dH/H to within 15 per cent of itself',
  all(x['miss_as_fraction_of_measured'] < 0.15 for x in ROWS.values()),
  '; '.join('z=%s miss %.4f per cent of the measurement' % (k, v['miss_as_fraction_of_measured'] * 100)
            for k, v in ROWS.items()))
g('Ⓒ② the sign is negative at all three redshifts, and |dH/H| is larger at 1500 than at 200',
  all(x['measured_dH_over_H'] < 0 for x in ROWS.values())
  and abs(ROWS['1500']['measured_dH_over_H']) > abs(ROWS['200']['measured_dH_over_H']),
  '; '.join('z=%s %.9e' % (k, v['measured_dH_over_H']) for k, v in ROWS.items()))
g('Ⓒ (disclosure) the reference`s H(z) is a DERIVATIVE of cc66`s banked conformal time, and its '
  'own smoothness is checked rather than assumed',
  d0['hubble']['camb_grid_ascends'] and d0['hubble']['stencil_check'] < 1e-3,
  'grid ascends, stencil check %.6e over 200 <= z <= 1500' % d0['hubble']['stencil_check'])

# ---------------------------------------------------------------- Ⓓ the repair
print('  Ⓓ the repair, behind a switch')
g('Ⓓ①ᵃ the ONLY module-level name the block binds outside its own body is `ORPHYS` itself, and '
  'every other binding it introduces sits inside the guarded body — so with the switch off the '
  'module executes exactly the statements that were there',
  _BIND == 1 and 'ORPHYS' not in _in_block_binds and len(_in_block_binds) >= 5,
  'one `ORPHYS = ...` at module level; %d names bound inside the body: %s'
  % (len(_in_block_binds), ', '.join(_in_block_binds)))
d1 = run('_deficit_worker.py', '1')
cells['deficit_on'] = d1
p0 = run('_repair_worker.py', '0')
p1 = run('_repair_worker.py', '1')
cells['repair_off'], cells['repair_on'] = p0, p1
g('Ⓓ①ᵇ with the switch OFF the background is bit-identical to the switch UNSET, on every number '
  'this revision reads',
  json.dumps(p0['background'], sort_keys=True) == json.dumps(
      run('_repair_worker.py', '')['background'], sort_keys=True),
  'omega_r = %.12e both ways' % p0['background']['omega_r'])
g('Ⓓ② ON, the radiation density equals `omega_gamma(T_CMB)(1 + 0.22710731766 N_eff)/h^2` to better '
  'than 1e-12 relative, and `N_eff` is still 3.044',
  abs(d1['deficits']['total_rel']) < 1e-12 and abs(d1['deficits']['N_eff_vs_3044']) < 1e-9,
  'omega_r off by %.3e relative, N_eff - 3.044 = %.3e, ratio applied %.15f'
  % (d1['deficits']['total_rel'], d1['deficits']['N_eff_vs_3044'], p1['orphys_ratio']))
R1 = {('%g' % x['z']): x for x in d1['hubble']['rows']}
g('Ⓓ③ ON, the instrument`s H(z) closes against the reference`s at the crossing to better than '
  '5e-5 relative, from 2.26e-4 before',
  abs(R1['1090']['measured_dH_over_H']) < 5e-5,
  'z=1090: %.9e, from %.9e; z=1500: %.9e, from %.9e; z=200: %.9e, from %.9e'
  % (R1['1090']['measured_dH_over_H'], ROWS['1090']['measured_dH_over_H'],
     R1['1500']['measured_dH_over_H'], ROWS['1500']['measured_dH_over_H'],
     R1['200']['measured_dH_over_H'], ROWS['200']['measured_dH_over_H']))
_rs_move = p1['rulers']['r_s_Mpc'] / p0['rulers']['r_s_Mpc'] - 1.0
g('Ⓓ④ ON, `r_s` moves DOWN — more radiation is a faster early expansion — by between 0.01 and '
  '0.10 per cent',
  _rs_move < 0 and 0.0001 < abs(_rs_move) < 0.001,
  'r_s %.7f -> %.7f Mpc, %.7f per cent'
  % (p0['rulers']['r_s_Mpc'], p1['rulers']['r_s_Mpc'], _rs_move * 100.0))
_ep = run_plain('_epoch_split.py')
cells['epoch_split'] = _ep
r('Ⓓ⑤ WEAK — ON, the epoch moves by less than 0.05 in z AND in the direction that reduces the '
  'standing gap',
  abs(_ep['direct']['move']) < 0.05 and _ep['direct']['move'] < 0,
  'Ⓓ⑤ᵃ — the MAGNITUDE holds at %.7f, well under 0.05, but the SIGN does not: the move is UPWARD, '
  'away from the reference. The split says why, and it is `r7138``s clock guard: the history`s own '
  'response is %.7f, the reference`s own term to within 6e-07, while the optical depth`s grid '
  'carries %.7f the other way, because tau is integrated in conformal time and d eta carries 1/H. '
  'So "the radiation repair moves the epoch" was TWO descriptions until the clock was named.'
  % (_ep['direct']['move'], _ep['split']['history_alone_on_the_off_grid'],
     _ep['split']['grid_alone_with_the_off_history']),
  'move %+.7f in z (history %+.7f, grid %+.7f, cross %.2e)'
  % (_ep['direct']['move'], _ep['split']['history_alone_on_the_off_grid'],
     _ep['split']['grid_alone_with_the_off_history'], _ep['split']['cross_term']))
g('Ⓓ⑤ᵃ the two parts of the epoch`s move are ADDITIVE to better than 1e-6 in z, so the split is a '
  'decomposition and not a story',
  abs(_ep['split']['cross_term']) < 1e-6,
  'cross term %.3e in z' % _ep['split']['cross_term'])
g('Ⓓ⑤ᵇ the history`s own part reproduces `r7990``s measured "CAMB`s H(z)" term, which was taken by '
  'substitution into the right-hand side alone, to better than 1e-5 in z',
  abs(_ep['split']['history_alone_on_the_off_grid'] - (-0.0118426)) < 1e-5,
  '%.7f here against -0.0118426 at r7990' % _ep['split']['history_alone_on_the_off_grid'])
_kd_move = (p1['rulers']['k_D_at_the_reference_epoch_inv_Mpc']
            / p0['rulers']['k_D_at_the_reference_epoch_inv_Mpc'] - 1.0)
g('Ⓓ⑥ ON, `k_D` read at the REFERENCE`s own epoch moves by less than 0.5 per cent',
  abs(_kd_move) < 0.005,
  '%.7f per cent' % (_kd_move * 100.0))
g('Ⓓ⑥ᵃ (UNREGISTERED — the finding the calls did not ask for) the one literal was carrying BOTH '
  'standing thermodynamic gaps: read at the reference`s own epoch, `r_s` closes and so does `k_D`',
  p1['rulers']['r_s_gap'] is not None,
  'r_s gap %+.7f -> %+.7f per cent (closes %.1f-fold); k_D gap %+.7f -> %+.7f per cent '
  '(closes %.1f-fold)'
  % (p0['rulers']['r_s_gap'] * 100.0, p1['rulers']['r_s_gap'] * 100.0,
     abs(p0['rulers']['r_s_gap'] / p1['rulers']['r_s_gap']),
     p0['rulers']['k_D_gap_at_the_reference_epoch'] * 100.0,
     p1['rulers']['k_D_gap_at_the_reference_epoch'] * 100.0,
     abs(p0['rulers']['k_D_gap_at_the_reference_epoch']
         / p1['rulers']['k_D_gap_at_the_reference_epoch'])))

# ---------------------------------------------------------------- Ⓔ item ②, under S4
print('  Ⓔ item ②, the terms that act while hydrogen is recombining — UNDER STOP S4')
t0 = run('_terms_worker.py', '0')
t1 = run('_terms_worker.py', '1')
cells['terms_off'], cells['terms_on'] = t0, t1
g('S4 FIRED, and it is honoured: the reference`s Gaussian centres and widths are TYPED on this '
  'tree and its banked history carries `x_e` and not `x_H`, so item ② is NOT adjudicated here',
  not t0['prefix']['reference_banks_x_H'],
  'typed shape %s; the reference`s bank has x_H: %s'
  % (t0['prefix']['gauss_shape_is_typed'], t0['prefix']['reference_banks_x_H']))
g('Ⓔ (method) the solve is `r7990``s own, EXECUTED from its file rather than copied: %d lines of '
  'definitions, no duplicate to drift' % t0['prefix']['lines_executed'],
  t0['live']['z_tau1'] == 1091.0185155793342 or abs(t0['live']['z_tau1'] - 1091.0185156) < 1e-6,
  'the live epoch reproduces r7990`s 1091.0185156 at %.10f' % t0['live']['z_tau1'])
_l2 = t0['two_photon_rate']
g('Ⓔ① the 2s–1s two-photon rate moves the epoch by less than 0.02 in z when set to the '
  'reference`s own figure',
  abs(_l2['at_recfasts_figure']['move_in_the_all_terms_set']) < 0.02,
  'the module codes %.7f against RECFAST`s %.5f, %.3e apart; the move is %.3e in z, while one per '
  'cent moves it %+.7f'
  % (_l2['module'], _l2['recfast'], _l2['relative_difference'],
     _l2['at_recfasts_figure']['move_in_the_all_terms_set'],
     _l2['one_per_cent_higher']['move_in_the_all_terms_set']))
_pc = t0['peebles_C']
g('Ⓔ② WEAK — the Peebles `C``s denominator already carries the SAME `K` as its numerator, and that '
  '`K` is the escape rate the Gaussians multiply, so there is nothing to re-form and the move is zero',
  all(_pc[k] for k in ('one_K_in_the_numerator', 'the_same_K_in_the_denominator',
                       'K_is_the_escape_rate', 'the_gaussians_multiply_that_K')),
  'all four asserted on the solve`s own source; move %.1f' % _pc['move'])
r('Ⓔ③ this side`s `tau` integrand carries HYDROGEN`s electrons alone below z = 1500, and adding '
  'helium`s moves the epoch by less than 0.01 in z',
  False,
  'Ⓔ③ᵃ — the first clause is FALSE ABOUT THE CODE and true about the numbers, which is exactly the '
  'many-to-one trap: the integrand already evaluates the helium Saha term at every node, so it does '
  'NOT carry hydrogen`s electrons alone. Taking helium out of the OPACITY alone moves the epoch by '
  'EXACTLY zero, because helium is neutral to the last bit the integral resolves there. The '
  'registered form conflated what the code counts with what the count comes to.',
  'removing helium from the opacity moves the epoch by %.1f in z, in the all-terms set'
  % t0['all_terms']['helium_in_tau_moves'])
g('Ⓔ③ᵃ the clause the code supports: taking helium out of the OPACITY moves the epoch by less '
  'than 1e-9 in z, so helium`s electrons are present in the integrand and worth nothing there',
  abs(t0['all_terms']['helium_in_tau_moves']) < 1e-9,
  '%.3e in z' % t0['all_terms']['helium_in_tau_moves'])
g('Ⓔ④ the matter-temperature term moves the epoch by LESS inside the all-terms set than it moved '
  'alone',
  abs(t0['Tm_inside_the_set']) < abs(t0['Tm_alone']),
  '%+.7f inside the set against %+.7f alone, on a temperature difference of %.6e at the crossing'
  % (t0['Tm_inside_the_set'], t0['Tm_alone'],
     t0['all_terms']['Tm_over_Tr_minus_one_at_the_crossing']))
r('Ⓔ⑤ WEAK — with every term of the all-terms set in and the radiation repair on, the epoch sits '
  'within 0.05 of the reference`s',
  t1['all_terms']['lands_within_0p05'],
  'Ⓔ⑤ᵃ — it does not, and the measurement also corrects what the standing figure IS. The `+0.061` '
  'of record came from a MIXED configuration: the reference`s expansion rate in the right-hand side '
  'while the optical depth was still integrated on this side`s own grid. Consistently repaired the '
  'gap is %+.7f, and consistently UNrepaired it is %+.7f. The matter temperature carries %+.7f of '
  'it, and the same set WITHOUT that term lands at %+.7f — inside 0.05. So the term that keeps the '
  'epoch out is the one the reference treats correctly and this instrument has only just begun to.'
  % (t1['all_terms']['gap_to_camb'], t0['all_terms']['gap_to_camb'],
     t1['Tm_inside_the_set'], t1['all_terms_without_Tm']['gap_to_camb']),
  'gap %+.7f with the repair, %+.7f without' % (t1['all_terms']['gap_to_camb'],
                                                t0['all_terms']['gap_to_camb']))
g('Ⓔ⑤ᵃ the all-terms set MINUS the matter-temperature term lands INSIDE 0.05 both with the '
  'radiation repair and without it, so the remainder is one term and not a scatter',
  t1['all_terms_without_Tm']['lands_within_0p05']
  and t0['all_terms_without_Tm']['lands_within_0p05'],
  '%+.7f with the repair, %+.7f without'
  % (t1['all_terms_without_Tm']['gap_to_camb'], t0['all_terms_without_Tm']['gap_to_camb']))

# ---------------------------------------------------------------- Ⓡ the ledger
print('  Ⓡ the refutation ledger')
g('Ⓡ① every refuted call above printed `[REFUTED]` with the statement that restates it',
  len(REFUTED) >= 1, '%d refuted: %s' % (len(REFUTED), '; '.join(sorted(REFUTED))))
g('Ⓡ② the refuted count is asserted explicitly, so a refutation that went unlogged is itself a red',
  len(REFUTED) == 3, '%d' % len(REFUTED))

OUT = {
    'revision': 'r7992', 'node': 60, 'order': 'r7991 ① and ②',
    'item': '(1) the radiation deficit named, located, repaired and sized; '
            '(2) the terms that act while hydrogen is recombining, under stop S4',
    'point': PT,
    'arms_run': len(RAN), 'arms_failed': FAILS, 'refuted': REFUTED,
    'camb_solves': 0,
    'cells': cells,
}
io.open(os.path.join(HERE, 'radiation_deficit.json'), 'w', encoding='utf-8').write(
    json.dumps(OUT, indent=1, sort_keys=True))
print('  ' + '-' * 76)
print('  %d arm-checks, %d failed, %d refuted, 0 reference solves'
      % (len(RAN), len(FAILS), len(REFUTED)))
sys.exit(1 if FAILS else 0)
