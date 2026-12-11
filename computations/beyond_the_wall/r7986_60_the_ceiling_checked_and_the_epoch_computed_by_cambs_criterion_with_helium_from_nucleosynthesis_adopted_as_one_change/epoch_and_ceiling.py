# -*- coding: utf-8 -*-
"""r7986+60 — ① THE CEILING, ② THE EPOCH BY CAMB'S CRITERION BESIDE Y_He, AND RULING 3's RUNG.

**COMPUTES: nothing physical.**  This driver measures the instrument it imports and does not change
it.  Every quantity at an epoch other than the literal is re-derived in `_probe_worker.py` from the
module's own integrand and gated against the module's own reported value at the literal first.

**WHAT IT FOUND, AND THE STOP THAT FIRED.**  Order `r7985`'s ruling 1 is that the instrument compute
its own last-scattering epoch by CAMB's criterion — the redshift where the recombination optical
depth reaches one — and read BOTH `r_s` and `r_D` there.  On this side that criterion lands at
`z = 1091.0112`, which is **+1.0868 above** the reference's own `1089.9243` by the SAME criterion:
the definition agrees and the two recombination histories do not.  Read there, `r_s` overshoots
(from `+0.0437 %` high to `−0.0234 %` low) and `k_D` widens from `+0.0421 %` to `+0.4431 %`, a
factor of ten and a half, because `k_D` is **6.96 times more sensitive to the epoch than `r_s`**.
`PREDICTION.md`'s stop **S2** fires on that, so **the defaults are NOT flipped here**; the fork goes
to 69 with this seat's recommendation.

    NODE=60 python3 <this file>
"""
import ast
import glob
import io
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
MODEL = os.path.join(BW, 'ACOUSTIC_two_arm.py')
CC66_THERMO = glob.glob(os.path.join(BW, 'r7979_cc66_*'))[0]
CC66_NU = glob.glob(os.path.join(BW, 'r7983_cc66_*'))[0]
R7982 = glob.glob(os.path.join(BW, 'r7982_60_*'))[0]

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


#: ⒜'s shared point is cc66's own, read out of ITS bank rather than retyped.
PT = json.load(io.open(os.path.join(CC66_THERMO, 'thermo.json'), encoding='utf-8'))['point']
NU = json.load(io.open(os.path.join(CC66_NU, 'neutrino_settings.json'), encoding='utf-8'))
IR = json.load(io.open(os.path.join(CC66_NU, 'integrand_resolved.json'), encoding='utf-8'))


def _row(table, prefix):
    """r7982's repair table is keyed by a LABEL WITH UNITS; match on prefix, uniquely or raise."""
    hits = [k for k in table if k.startswith(prefix)]
    if len(hits) != 1:
        raise KeyError('%r matched %d rows of %r' % (prefix, len(hits), sorted(table)))
    return table[hits[0]]


REP = json.load(io.open(os.path.join(R7982, 'repair.json'), encoding='utf-8'))
REM_RS = _row(REP['table'], 'r_s(z_*)')
REM_KD = _row(REP['table'], 'k_D')


def worker(which, extra=None, allow_fail=False):
    env = dict(os.environ)
    env.update(ARM='lcdm', NOPROJ='1', NK='1', BVEL='1',
               OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1',
               LH0=repr(float(PT['H0'])), LOM=repr(float(PT['Om'])),
               WBH2=repr(float(PT['ombh2'])), NS=repr(float(PT['ns'])))
    for k in ('YHE', 'DNEFF', 'NUFD', 'NUHIER', 'NUPERT', 'MNU', 'ZSTAR'):
        env.pop(k, None)
    env.update(NUFD='1', HIER='1', MNU=repr(float(PT['Sigma'])))
    if extra:
        env.update({k: str(v) for k, v in extra.items()})
    p = subprocess.run([sys.executable, os.path.join(HERE, '_%s_worker.py' % which)],
                       cwd=BW, env=env, capture_output=True, text=True, timeout=2400)
    if p.returncode != 0:
        if allow_fail:
            return {'refused': p.stderr.strip()[-400:]}
        raise RuntimeError('%s worker: %s' % (which, p.stderr[-2000:]))
    return json.loads([ln for ln in p.stdout.splitlines() if ln.startswith('@@')][-1][2:])


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    src = io.open(MODEL, encoding='utf-8').read()
    tree = ast.parse(src)
    out = dict(revision='r7986', items='① and ② and ruling 3', blind=True, camb_solves=0,
               point=PT,
               remainders={'r_s': float(REM_RS['after_per_cent']),
                           'k_D': float(REM_KD['after_per_cent'])})

    U = worker('probe')
    B = worker('probe', {'YHE': 'bbn'})
    out['probe_unset'], out['probe_bbn'] = U, B

    # ============================================================ ① THE CEILING
    print('\n① THE CEILING ON THIS SIDE — where `rs_from` starts, and what the default loses')
    #: Ⓒ① the default call, off the parse tree rather than off the comment beside it
    _calls = [ast.unparse(n) for n in ast.walk(tree)
              if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
              and n.func.id == 'rs_from']
    out['rs_from_calls'] = sorted(set(_calls))
    g('Ⓒ① the control arm`s default ceiling is FINITE at z = 1e8, and the re-closure is exact',
      'rs_from(100000000.0)' in _calls and U['rs_reclosure_rel'] == 0.0,
      'calls %s; re-closure %.3e' % (out['rs_from_calls'], U['rs_reclosure_rel']))
    g('Ⓒ①ᵃ so the lower limit in a is 1/(1+1e8), not zero — the comment "from a ~ 0" is an '
      'approximation and not the limit',
      abs(1.0 / (1.0 + 1e8) - 1e-8) < 1e-10, 'a_lo = %.6e' % (1.0 / (1.0 + 1e8)))

    #: Ⓒ② the mechanism: the integrand tends to a constant as a -> 0, so the deficit is ~ a_lo
    _ratio = U['ceiling_deficit_ratio_1e7_over_1e8']
    g('Ⓒ② the deficit scales as 1/z_c — the integrand is constant as a -> 0 and the ratio of the '
      'deficits at 1e7 and 1e8 is in [8, 12]',
      8.0 <= _ratio <= 12.0 and U['integrand_tiny_spread_rel'] < 1e-4,
      'ratio %.6f; integrand spread over a in [1e-11, 1e-9] = %.3e'
      % (_ratio, U['integrand_tiny_spread_rel']))

    _def = U['ceiling_default_deficit_per_cent']
    g('Ⓒ③ the default ceiling loses LESS than 0.005 per cent against 1e9, an order of magnitude '
      'below the r_s remainder, so on this side the ceiling is NOT the remainder',
      _def < 0.005,
      'deficit %.8f per cent against remainder %+.8f per cent' % (_def, out['remainders']['r_s']))
    g('Ⓒ④ and it lies in [0.0010, 0.0025] per cent', 0.0010 <= _def <= 0.0025,
      '%.8f per cent' % _def)

    #: Ⓒ⑤ the CR arm's own limit, off the parse tree
    _else_src = [ast.unparse(n) for n in ast.walk(tree) if isinstance(n, ast.If)
                 for n in n.orelse if isinstance(n, ast.Assign)]
    g('Ⓒ⑤ the CR arm does NOT share this ceiling — its lower limit is Z_START, solved from LATARG, '
      'so the ceiling question is a different question there',
      any('R_S = rs_from(Z_START)' in s for s in _else_src)
      and any('brentq' in s and 'rs_from' in s for s in _else_src),
      '%d assignments in the arm`s else branch' % len(_else_src))

    #: Ⓒ⑥ UNREGISTERED, disclosed: 1e9 is not itself converged
    _lad = U['ceiling_deficit_per_cent']
    _conv = _def - _lad['1e+12']
    out['ceiling_fully_converged_deficit_per_cent'] = _conv
    g('Ⓒ⑥ UNREGISTERED (disclosed): 1e9 is not itself converged — it loses %.8f per cent against '
      '1e12, so the default`s deficit against the converged integral is %.8f per cent, still '
      'under the registered bar' % (-_lad['1e+12'], _conv), _conv < 0.005,
      'ladder ' + json.dumps({k: round(v, 9) for k, v in _lad.items()}))
    g('Ⓒ⑦ and cc66`s own 1e7 figure is reproduced here to the same order — 0.0183 per cent here '
      'against 0.0161 per cent there, two codes` quadratures of the same truncation',
      abs(_lad['1e+07'] - 100.0 * IR['r_s_relative_gap']) < 0.01,
      'here %.8f per cent, cc66 %.8f per cent' % (_lad['1e+07'], 100.0 * IR['r_s_relative_gap']))

    # ============================================================ ② THE EPOCH
    print('\n② THE EPOCH BY CAMB`S CRITERION, BESIDE Y_He — tested against cc66`s bank')
    g('Ⓔ① this instrument carries NO reionisation — the string does not occur in the instrument or '
      'in its ionisation module, and the history is a Peebles solve on a bounded z range with the '
      'fraction HELD below it — so the criterion reduces here to tau = 1 with nothing to subtract',
      U['reion_mentions']['instrument'] == 0 and U['reion_mentions']['ionisation_module'] == 0,
      'mentions %s; xe grid z %s; frozen below at x_e = %.10e'
      % (U['reion_mentions'], U['xe_grid_z'], U['xe_frozen_below']))
    g('Ⓔ② tau is strictly monotonic in eta on the module`s own 40 000-node grid, so tau = 1 has '
      'exactly one solution and the epoch needs no bracket choice',
      U['tau_strictly_decreasing_in_eta'] and U['tau_unity_crossings_on_grid'] == 1,
      'crossings %d; tau today %.3e; tau at grid top %.4f'
      % (U['tau_unity_crossings_on_grid'], U['tau_today'], U['tau_at_grid_top']))
    g('Ⓔ③ and it lies in [1050, 1130]', 1050.0 <= U['z_tau1'] <= 1130.0,
      'z(tau=1) = %.10f' % U['z_tau1'])
    g('Ⓔ④ it sits ABOVE the literal 1089.9, so reading r_s there SHORTENS it',
      U['z_tau1'] > float(U['Z_REC']),
      'z(tau=1) - Z_REC = %+.10f; tau at the literal = %.10f, at the visibility peak = %.10f'
      % (U['z_tau1'] - U['Z_REC'], U['tau_at_literal_epoch'], U['tau_at_visibility_peak']))

    _mv = U['moves_per_cent']['tau_one']
    _share = 100.0 * (-_mv['r_s']) / out['remainders']['r_s']
    out['epoch_share_of_rs_remainder_per_cent'] = _share
    r('Ⓔ⑤ the epoch repair closes between 10 and 40 per cent of r_s`s remainder',
      10.0 <= _share <= 40.0,
      'Ⓔ⑤ᵃ — IT OVERSHOOTS: the move is %.2f per cent OF the remainder, so r_s goes from %+.8f '
      'per cent HIGH to %+.8f per cent LOW' % (_share, out['remainders']['r_s'],
                                               U['rs_per_cent_vs_camb']['tau_one']),
      'move %+.8f per cent against remainder %+.8f per cent'
      % (_mv['r_s'], out['remainders']['r_s']))
    g('Ⓔ⑤ᵃ the restatement, measured: the epoch OVERSHOOTS r_s — it closes the remainder and opens '
      'it on the other side, and the absolute remainder falls by only %.2f per cent'
      % (100.0 * (1.0 - abs(U['rs_per_cent_vs_camb']['tau_one'])
                  / abs(U['rs_per_cent_vs_camb']['literal']))),
      _share > 100.0 and abs(U['rs_per_cent_vs_camb']['tau_one'])
      < abs(U['rs_per_cent_vs_camb']['literal']),
      'r_s vs the reference: literal %+.8f -> tau=1 %+.8f per cent'
      % (U['rs_per_cent_vs_camb']['literal'], U['rs_per_cent_vs_camb']['tau_one']))

    r('Ⓔ⑥ theta_* moves by LESS, in relative terms, than r_s alone',
      abs(_mv['theta_star']) < abs(_mv['r_s']),
      'Ⓔ⑥ᵃ — the two move in OPPOSITE directions: a HIGHER epoch shortens r_s and LENGTHENS D_M, '
      'so theta_* moves by MORE than r_s, not less',
      'r_s %+.8f, D_M %+.8f, theta_* %+.8f per cent'
      % (_mv['r_s'], _mv['D_M'], _mv['theta_star']))
    g('Ⓔ⑥ᵃ the restatement, measured: D_M moves the OTHER way (eta_rec falls as the epoch rises, '
      'and D_M = eta_0 - eta_rec), so theta_* moves by MORE than r_s by the ratio %.6f'
      % (abs(_mv['theta_star']) / abs(_mv['r_s'])),
      _mv['D_M'] > 0.0 > _mv['r_s'] and abs(_mv['theta_star']) > abs(_mv['r_s']),
      'ratio |dtheta_*/theta_*| / |dr_s/r_s| = %.8f' % (abs(_mv['theta_star']) / abs(_mv['r_s'])))

    g('Ⓔ⑦ reading r_D at tau = 1 instead of at the visibility peak WIDENS k_D`s remainder, as '
      'r7984`s mirror reading said it would',
      _mv['k_D'] > 0.0 and _mv['k_D'] > out['remainders']['k_D'],
      'k_D moves %+.8f per cent against a remainder of %+.8f per cent'
      % (_mv['k_D'], out['remainders']['k_D']))

    #: Ⓔ⑧ additivity, all four readings relative to the STATUS QUO (r_D at the peak, YHE unset)
    _sq = U['kD_per_cent_vs_camb']['visibility_peak']
    _dY = B['kD_per_cent_vs_camb']['visibility_peak'] - _sq
    _dE = U['kD_per_cent_vs_camb']['tau_one'] - _sq
    _dB = B['kD_per_cent_vs_camb']['tau_one'] - _sq
    _nonadd = abs(_dB - (_dY + _dE))
    out['kD_decomposition'] = {'status_quo_vs_camb': _sq, 'helium_alone': _dY,
                               'epoch_alone': _dE, 'both': _dB,
                               'sum_of_singles': _dY + _dE, 'non_additivity': _nonadd,
                               'non_additivity_as_fraction_of_smaller': _nonadd / abs(_dY)}
    r('Ⓔ⑧ on k_D the epoch`s move and YHE=bbn`s move are additive to within 10 per cent of the '
      'smaller of the two', _nonadd <= 0.10 * abs(_dY),
      'Ⓔ⑧ᵃ — they are NOT additive: reading r_D at tau = 1 cuts the helium move`s own size, '
      'because the diffusion integral`s helium sensitivity sits BELOW that epoch',
      'helium %+.8f, epoch %+.8f, both %+.8f, sum %+.8f -> non-additivity %.8f = %.1f per cent '
      'of the smaller' % (_dY, _dE, _dB, _dY + _dE, _nonadd, 100.0 * _nonadd / abs(_dY)))
    g('Ⓔ⑧ᵃ the restatement, measured: the helium move shrinks from %+.8f to %+.8f per cent when '
      'r_D is read at tau = 1 instead of at the peak'
      % (_dY, _dB - _dE), abs(_dB - _dE) < abs(_dY),
      'shrinkage %.1f per cent of itself' % (100.0 * (1.0 - abs(_dB - _dE) / abs(_dY))))

    r('Ⓔ⑨ with both repairs in, k_D`s remainder is still CLOSED on net',
      abs(B['kD_per_cent_vs_camb']['tau_one']) < abs(_sq),
      'Ⓔ⑨ᵃ — IT IS A WIDENING, by a factor of %.2f, so PREDICTION.md`s stop S2 FIRES and the '
      'defaults are NOT flipped here'
      % (abs(B['kD_per_cent_vs_camb']['tau_one']) / abs(_sq)),
      'status quo %+.8f -> both repairs %+.8f per cent'
      % (_sq, B['kD_per_cent_vs_camb']['tau_one']))
    g('Ⓔ⑨ᵃ the stop is on the record with the number that fired it',
      abs(B['kD_per_cent_vs_camb']['tau_one']) / abs(_sq) > 10.0,
      'factor %.4f' % (abs(B['kD_per_cent_vs_camb']['tau_one']) / abs(_sq)))

    r('Ⓔ⑩ against cc66`s bank the computed z_* agrees with the same criterion on CAMB`s history to '
      'better than 0.5 in z', abs(U['vs_cc66']['z_tau1_minus_camb_tau1']) < 0.5,
      'Ⓔ⑩ᵃ — the DEFINITION agrees and the two RECOMBINATION HISTORIES do not: the criterion is '
      'the same and the crossing is 1.09 redshifts apart',
      'here %.10f, cc66 %.10f, gap %+.10f'
      % (U['z_tau1'], IR['z_at_optical_depth_one_plus_tau_reion'],
         U['vs_cc66']['z_tau1_minus_camb_tau1']))
    g('Ⓔ⑩ᵃ the restatement, measured: the literal 1089.9 sits %+.8f from the reference`s own z_*, '
      'closer than anything this instrument computes for itself — its visibility peak is %+.8f '
      'away and its tau = 1 is %+.8f away'
      % (U['vs_cc66']['z_literal_minus_camb_zstar'], U['vs_cc66']['z_peak_minus_camb_zstar'],
         U['vs_cc66']['z_tau1_minus_camb_zstar']),
      abs(U['vs_cc66']['z_literal_minus_camb_zstar'])
      < abs(U['vs_cc66']['z_peak_minus_camb_zstar'])
      < abs(U['vs_cc66']['z_tau1_minus_camb_zstar']),
      'the three gaps, in z')

    #: Ⓔ⑪-⑭ UNREGISTERED, disclosed — the four measurements that make the fork decidable
    print('\n  the four unregistered measurements that make the fork decidable')
    g('Ⓔ⑪ UNREGISTERED: the locus where THIS instrument`s own cumulative diffusion scale equals '
      'the REFERENCE`s r_D is z = %.10f — 1.07 redshifts BELOW tau = 1 and 0.10 below the '
      'visibility peak' % U['z_matching_camb_rD'],
      abs(U['z_matching_camb_rD'] - U['z_tau1']) > 1.0
      and abs(U['z_matching_camb_rD'] - U['z_visibility_peak']) < 0.2,
      'matching z %.10f; peak %.10f; tau=1 %.10f'
      % (U['z_matching_camb_rD'], U['z_visibility_peak'], U['z_tau1']))
    _sens = U['sensitivity_per_unit_z']
    g('Ⓔ⑫ UNREGISTERED: k_D is %.4f times more sensitive to the epoch than r_s is, which is why '
      'one epoch cannot serve both' % abs(U['sensitivity_ratio_kD_over_rs']),
      abs(U['sensitivity_ratio_kD_over_rs']) > 5.0,
      'per unit z: r_s %+.8f, k_D %+.8f, theta_* %+.8f per cent'
      % (_sens['r_s'], _sens['k_D'], _sens['theta_star']))
    _need_rs = out['remainders']['r_s'] / -_sens['r_s']
    _need_kd = -out['remainders']['k_D'] / _sens['k_D']
    out['epoch_each_remainder_wants'] = {
        'r_s_wants_delta_z_from_literal': _need_rs,
        'r_s_target_z': float(U['Z_REC']) + _need_rs,
        'k_D_wants_delta_z_from_peak': _need_kd,
        'k_D_target_z': U['z_visibility_peak'] + _need_kd}
    g('Ⓔ⑫ᵃ and the two remainders pull the epoch in OPPOSITE directions: r_s wants z = %.6f and '
      'k_D wants z = %.6f, %.6f apart — so no single epoch closes both'
      % (out['epoch_each_remainder_wants']['r_s_target_z'],
         out['epoch_each_remainder_wants']['k_D_target_z'],
         out['epoch_each_remainder_wants']['r_s_target_z']
         - out['epoch_each_remainder_wants']['k_D_target_z']),
      _need_rs > 0.0 > _need_kd,
      'r_s wants %+.6f in z from the literal; k_D wants %+.6f from the peak' % (_need_rs, _need_kd))
    g('Ⓔ⑫ᵇ and k_D`s whole remainder IS the epoch, to %.3f per cent of itself: 0.100 in z at '
      '%.6f per cent per unit z accounts for the %+.8f per cent'
      % (100.0 * abs(abs(_need_kd * _sens['k_D']) - out['remainders']['k_D'])
         / out['remainders']['k_D'], _sens['k_D'], out['remainders']['k_D']),
      abs(abs(_need_kd * _sens['k_D']) - out['remainders']['k_D'])
      < 0.01 * out['remainders']['k_D'], 'by construction of the linearisation, checked')

    _div = U['kD2inv_divergence']
    g('Ⓔ⑬ UNREGISTERED: a visibility-WEIGHTED diffusion scale is not a well-defined object here — '
      '1/k_D^2 runs %.2f at the peak, %.2f one FWHM later, %.3e at ten FWHM and %.3e today, so a '
      'mean over the visibility`s own support (%.2f per cent of its weight) gives r_D = %.4f Mpc '
      'and a k_D %.2f per cent below the reference`s.  The POINT reading is the only form the '
      'object admits; it is not an approximation to a mean.'
      % (_div['at_peak'], _div['at_peak_plus_FWHM'], _div['at_peak_plus_10FWHM'],
         _div['at_eta_0'], 100.0 * U['support_fraction_of_visibility'],
         U['rD_weighted_on_support'], -U['kD_weighted_on_support_per_cent_vs_camb']),
      _div['at_eta_0'] > 1e6 * _div['at_peak']
      and U['kD_weighted_on_support_per_cent_vs_camb'] < -10.0,
      'divergence factor peak -> today = %.3e' % (_div['at_eta_0'] / _div['at_peak']))

    g('Ⓔ⑭ UNREGISTERED: the reference`s own k_D is not "the integral to z_*" on either side — '
      'cc66`s quadrature to CAMB`s z_* misses CAMB`s k_D by %+.6f per cent while THIS '
      'instrument`s integral to the SAME epoch misses it by %+.6f per cent, so the two sides` '
      'diffusion integrands differ by about 0.45 per cent at one epoch'
      % (U['kD_cc66_quad_vs_camb_per_cent'], U['kD_per_cent_vs_camb']['camb']),
      abs(U['kD_cc66_quad_vs_camb_per_cent']) > 10.0 * abs(U['kD_per_cent_vs_camb']['camb']),
      'cc66 %+.8f, here %+.8f per cent' % (U['kD_cc66_quad_vs_camb_per_cent'],
                                           U['kD_per_cent_vs_camb']['camb']))

    #: the four-epoch table, both quantities, both helium settings
    print('\n  THE FOUR EPOCHS, BOTH QUANTITIES READ AT EACH, AGAINST THE REFERENCE (per cent)')
    print('    %-18s %14s %14s %14s %14s' % ('epoch', 'z', 'r_s', 'k_D (unset)', 'k_D (bbn)'))
    tab = {}
    for n in ('literal', 'camb', 'visibility_peak', 'tau_one'):
        tab[n] = {'z': U['epochs'][n]['z'], 'r_s': U['rs_per_cent_vs_camb'][n],
                  'k_D_unset': U['kD_per_cent_vs_camb'][n],
                  'k_D_bbn': B['kD_per_cent_vs_camb'][n]}
        print('    %-18s %14.7f %+14.8f %+14.8f %+14.8f'
              % (n, tab[n]['z'], tab[n]['r_s'], tab[n]['k_D_unset'], tab[n]['k_D_bbn']))
    out['four_epoch_table'] = tab
    print('    status quo (r_s at the literal, k_D at the peak, helium unset): '
          'r_s %+.8f, k_D %+.8f' % (tab['literal']['r_s'], tab['visibility_peak']['k_D_unset']))
    g('Ⓔ⑮ the best SINGLE epoch in the table is the reference`s own z_* with YHE=bbn — r_s %+.8f '
      'and k_D %+.8f against the status quo`s %+.8f and %+.8f — and it is not the epoch the '
      'criterion computes here'
      % (tab['camb']['r_s'], tab['camb']['k_D_bbn'], tab['literal']['r_s'],
         tab['visibility_peak']['k_D_unset']),
      abs(tab['camb']['k_D_bbn']) < abs(tab['visibility_peak']['k_D_unset'])
      and abs(tab['camb']['r_s']) < abs(tab['literal']['r_s']),
      'k_D closes %.1f per cent, r_s closes %.1f per cent'
      % (100.0 * (1.0 - abs(tab['camb']['k_D_bbn'])
                  / abs(tab['visibility_peak']['k_D_unset'])),
         100.0 * (1.0 - abs(tab['camb']['r_s']) / abs(tab['literal']['r_s']))))

    # ============================================================ Ⓖ THE ADOPTION, NOT TAKEN
    print('\nⓖ THE ADOPTION — NOT TAKEN.  STOP S2 FIRED.')
    out['adoption'] = {
        'taken': False,
        'stop': 'S2',
        'stop_clause': 'a net widening on k_D stops the flip; report and route',
        'kD_status_quo_per_cent': _sq,
        'kD_with_both_repairs_per_cent': B['kD_per_cent_vs_camb']['tau_one'],
        'widening_factor': abs(B['kD_per_cent_vs_camb']['tau_one']) / abs(_sq),
        'instrument_unchanged_this_revision': True,
    }
    g('Ⓖ⓿ the instrument is UNCHANGED by this revision — no default is flipped, no switch is added, '
      'and the parse tree carries no new epoch binding',
      not any(isinstance(n, ast.Assign) and len(n.targets) == 1
              and isinstance(n.targets[0], ast.Name) and n.targets[0].id in ('ZSTAR', 'Z_STAR_MODE')
              for n in ast.walk(tree)),
      'the Ⓖ①-Ⓖ④ calls registered for the adoption are NOT measured here and are not marked held')
    g('Ⓖ⓿ᵃ and the one half of the order that DOES stand on its own — YHE=bbn — is unchanged from '
      'r7984: it moves k_D by %+.8f per cent and r_s by exactly nothing' % _dY,
      _dY < 0.0 and U['rs_per_cent_vs_camb']['literal'] == B['rs_per_cent_vs_camb']['literal'],
      'r_s unset %.10f == bbn %.10f'
      % (U['epochs']['literal']['r_s'], B['epochs']['literal']['r_s']))

    # ============================================================ Ⓚ RULING 3, THE RUNG
    print('\nⓚ RULING 3 — which rung is built as CAMB builds the split')
    K = {'zero': worker('rung', {'MNU': '0.0', 'NUFD': '1'}),
         'zero_hier': worker('rung', {'MNU': '0.0', 'NUFD': '1', 'NUHIER': '1'}, allow_fail=True),
         's006_nufd': worker('rung', {'MNU': '0.06', 'NUFD': '1'}),
         's006_hier': worker('rung', {'MNU': '0.06', 'NUFD': '1', 'NUHIER': '1'})}
    out['rungs'] = K
    _Z, _A, _H = K['zero'], K['s006_nufd'], K['s006_hier']
    _legs = {
        'massless_at_zero': (not _Z['NUFD_live']) and _Z['ONU'] == 0.0
        and abs(_Z['N_EFF'] - 3.044) < 1e-12,
        'one_eigenstate_at_nonzero': all(
            x['mass_per_eigenstate_is_MNU_over_3'] and x['num_nu_massive_here'] == 3.0
            and x['num_nu_massless_here'] == 0.0 for x in (_A, _H)),
    }
    out['camb_split_legs'] = _legs
    r('Ⓚ① neither banked rung is built as CAMB builds the split',
      not (_legs['massless_at_zero'] and _legs['one_eigenstate_at_nonzero']),
      'Ⓚ①ᵃ — BOTH rungs match CAMB on BOTH legs, so the criterion the ruling names does not pick '
      'one: the split is a BACKGROUND accounting and the two rungs differ only in the massive '
      'species` PERTURBATION treatment',
      'legs %s' % json.dumps(_legs))
    g('Ⓚ①ᵃ the restatement, measured: at Sigma = 0 NUFD goes inactive whatever the flag says and '
      'the whole N_eff = %.3f is carried massless with ONU = 0; at Sigma != 0 there is ONE mass '
      'eigenstate — one `_nu_y`, mass MNU/3, three physical neutrinos, zero massless — in BOTH '
      'rungs' % _Z['N_EFF'],
      _legs['massless_at_zero'] and _legs['one_eigenstate_at_nonzero'],
      '_nu_y = %r; weights %s' % (_A['nu_y_expression'], _A['weight_functions']))
    g('Ⓚ② the answer rests on the construction, not on the directory name — it is read off the '
      'parse tree and off the live bindings',
      _A['nu_y_expression'] is not None and _A['weight_functions'] == ['NUF_of', 'NUW_of'],
      'one weight pair applied to the whole FNU share = one eigenstate of degeneracy N_eff')
    g('Ⓚ③ UNREGISTERED: there is only ONE zero node — NUHIER=1 with MNU=0 is REFUSED by the '
      'instrument itself, so the two rungs SHARE their Sigma = 0 configuration exactly and the '
      'seam at zero is not a join of two rungs',
      'refused' in K['zero_hier'] and 'NUHIER=1 needs NUFD=1' in K['zero_hier']['refused'],
      (K['zero_hier'].get('refused') or '')[:120])
    _gap = _A['conversion_gap_per_cent']
    _cc_om = NU['ladder']['0.060']['omnuh2']
    out['conversion'] = {'eV_per_omnuh2_here': _A['eV_per_omnuh2_here'],
                         'eV_per_omnuh2_camb': _A['eV_per_omnuh2_camb'],
                         'gap_per_cent': _gap,
                         'omnuh2_here_at_0p06': _A['omnuh2'],
                         'omnuh2_cc66_at_0p06': _cc_om,
                         'omnuh2_gap_per_cent': 100.0 * (_A['omnuh2'] / _cc_om - 1.0)}
    g('Ⓚ④ UNREGISTERED: the ONE remaining difference from CAMB`s split is the eV -> omega_nu '
      'conversion — %.5f here against the reference`s measured %.11f, a %+.8f per cent gap, so '
      'the realised gap in omega_nu h^2 at Sigma = 0.06 is %+.8f per cent, which is the '
      'conversion`s gap less the spread of %.6f in the reference`s own eV per omega_nu h^2 '
      'across its ladder'
      % (_A['eV_per_omnuh2_here'], _A['eV_per_omnuh2_camb'], _gap,
         out['conversion']['omnuh2_gap_per_cent'], NU['omnuh2_per_eV_spread']),
      abs(_gap) > 0.1 and abs(out['conversion']['omnuh2_gap_per_cent']) > 0.1,
      'omega_nu h^2 at Sigma = 0.06: here %.16f, cc66 %.16f' % (_A['omnuh2'], _cc_om))

    # ============================================================ Ⓡ the record
    print('\nⓡ THE RECORD')
    out['owed'] = {'cc66_item': '㊾ ②',
                   'reference_grid_landed': bool(glob.glob(os.path.join(CC66_NU,
                                                                        'integrand_resolved.npz'))),
                   'this_sides_grid_banked': bool(glob.glob(os.path.join(BW, 'r7984_60_*',
                                                                         'integrands.npz'))),
                   'is_item_3_of_r7985_and_next_revisions': True}
    g('Ⓡ① the owed redshift-by-redshift comparison is now UNBLOCKED on both sides and is declared '
      'as the next revision`s, not claimed here',
      out['owed']['reference_grid_landed'] and out['owed']['this_sides_grid_banked'],
      json.dumps(out['owed']))
    out['refuted'] = REFUTED
    g('Ⓡ② the six refuted calls are on the record with their restatements',
      len(REFUTED) == 6, '; '.join(sorted(REFUTED)))

    out['arms_run'] = len(RAN)
    out['arms_failed'] = FAILS
    out['refuted_count'] = len(REFUTED)
    out['seconds'] = time.time() - t0
    io.open(os.path.join(HERE, 'epoch_and_ceiling.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True))
    print('\n' + '=' * 104)
    print('  %d arms, %d failed, %d refuted, %d CAMB solves, %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), 0, out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
