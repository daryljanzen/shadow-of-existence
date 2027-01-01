# -*- coding: utf-8 -*-
"""P15 — r7986+60.  THE CEILING IS A TWENTY-FOURTH OF THE REMAINDER; THE CRITERION LANDS A WHOLE
REDSHIFT TOO HIGH; AND ONE EPOCH CANNOT SERVE A RULER SEVEN TIMES LESS SENSITIVE THAN THE DAMPING
SCALE.

**COMPUTES: nothing physical.**  This receipt pins no parameter.  It asserts what `r7986`'s driver
measured about the instrument it imports, and it reads that from `epoch_and_ceiling.json` and from
`ACOUSTIC_two_arm.py`'s parse tree — never from prose.

Order `r7985` (69) item ① asked where `rs_from` starts and what a finite ceiling loses; item ② asked
for the epoch by CAMB's criterion and `Y_He` from nucleosynthesis to be tested against cc66's bank
and then adopted; ruling 3 asked which rung is built as CAMB builds the neutrino split.

**What `r7986` found.**  The ceiling is finite at `z = 1e8` and loses `0.00184487 %` against the
converged integral — one twenty-fourth of the `+0.04365380 %` remainder, so it is not the remainder.
The criterion is well defined here (no reionisation; `tau` monotonic; one unity crossing) and lands
at `z = 1091.0111666572`, **+1.0868190793 above** the same criterion on CAMB's own history.  Read
there, `r_s` overshoots to `-0.02341749 %` and `k_D` widens from `+0.04209979 %` to `+0.44306437 %`,
a factor of `10.52`, because `k_D` is `6.9612` times more sensitive to the epoch than `r_s`.
`PREDICTION.md`'s stop **S2** fired and **no default was flipped**.  Both rungs match CAMB's split on
both legs, so ruling 3's criterion does not pick one.

    python3 <this file>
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
R7986 = glob.glob(os.path.join(BW, 'r7986_60_*'))[0]
CC66_NU = glob.glob(os.path.join(BW, 'r7983_cc66_*'))[0]
MODEL = os.path.join(BW, 'ACOUSTIC_two_arm.py')

W = json.load(io.open(os.path.join(R7986, 'epoch_and_ceiling.json'), encoding='utf-8'))
IR = json.load(io.open(os.path.join(CC66_NU, 'integrand_resolved.json'), encoding='utf-8'))
SRC = io.open(MODEL, encoding='utf-8').read()
TREE = ast.parse(SRC)
U, B = W['probe_unset'], W['probe_bbn']
TAB = W['four_epoch_table']
MV = U['moves_per_cent']['tau_one']
DEC = W['kD_decomposition']
SENS = U['sensitivity_per_unit_z']
WANT = W['epoch_each_remainder_wants']
CONV = W['conversion']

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

    # ---------------------------------------------------------------- Ⓐ the instrument, as coded
    print('\nⓐ WHAT THE INSTRUMENT DOES, OFF ITS OWN PARSE TREE')
    _calls = sorted({ast.unparse(n) for n in ast.walk(TREE)
                     if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                     and n.func.id == 'rs_from'})
    g('Ⓐ① `rs_from` is called at exactly three sites and the control arm`s default passes a FINITE '
      'ceiling of 1e8',
      _calls == ['rs_from(100000000.0)', 'rs_from(Z_START)', 'rs_from(z)']
      and W['rs_from_calls'] == _calls, '%s' % _calls)
    _f = [n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef) and n.name == 'rs_from']
    g('Ⓐ② and its UPPER limit is `A_REC`, so the epoch enters `rs_from` only as that limit',
      len(_f) == 1 and ast.unparse(_f[0]).rstrip().endswith('A_REC, limit=250)[0]'),
      'one definition, upper limit A_REC')
    g('Ⓐ③ the CR arm`s own lower limit is `Z_START`, solved from `LATARG` by `brentq`, so the '
      'ceiling question does not transfer to it',
      any(isinstance(n, ast.Assign) and len(n.targets) == 1
          and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'Z_START'
          and 'brentq' in ast.unparse(n.value) and 'rs_from' in ast.unparse(n.value)
          for n in ast.walk(TREE)), 'Z_START = brentq(... rs_from(z) ...)')
    g('Ⓐ④ `D_M` is built from the epoch too — `eta_rec` interpolates `A_REC` and `D_M = eta_0 - '
      'eta_rec` — so moving the epoch moves numerator AND denominator of `theta_*`',
      any(isinstance(n, ast.Assign) and ast.unparse(n).strip() == 'D_M = eta_0 - eta_rec'
          for n in ast.walk(TREE))
      and any(isinstance(n, ast.Assign) and n.targets and isinstance(n.targets[0], ast.Name)
              and n.targets[0].id == 'eta_rec' and 'A_REC' in ast.unparse(n.value)
              for n in ast.walk(TREE)), 'both assignments present')
    g('Ⓐ⑤ `_rD` is read at `_gi`, the argmax of the visibility, and NOT at the literal epoch — '
      'which is the two-epoch split itself',
      any(isinstance(n, ast.Assign) and n.targets and isinstance(n.targets[0], ast.Name)
          and n.targets[0].id == '_rD' and '_kD2inv[_gi]' in ast.unparse(n.value)
          for n in ast.walk(TREE)), '_rD = float(np.sqrt(_kD2inv[_gi]))')
    g('Ⓐ⑥ the instrument carries NO reionisation — the substring occurs zero times in it and zero '
      'times in its ionisation module, so CAMB`s criterion reduces here to tau = 1',
      SRC.lower().count('reion') == 0
      and U['reion_mentions'] == {'instrument': 0, 'ionisation_module': 0},
      'counts %s' % json.dumps(U['reion_mentions']))
    g('Ⓐ⑦ and the instrument is UNCHANGED by this revision — the record says so and the parse tree '
      'carries no epoch-mode binding',
      W['adoption']['instrument_unchanged_this_revision'] is True
      and W['adoption']['taken'] is False
      and not any(isinstance(n, ast.Assign) and n.targets
                  and isinstance(n.targets[0], ast.Name)
                  and n.targets[0].id in ('ZSTAR', 'Z_STAR_MODE') for n in ast.walk(TREE)),
      'stop %s' % W['adoption']['stop'])

    # ---------------------------------------------------------------- Ⓒ the ceiling
    print('\nⓒ THE CEILING (item ①)')
    L = U['ceiling_deficit_per_cent']
    g('Ⓒ① the re-closure is EXACT before anything else is read: the module`s own `R_S` comes back '
      'out of the re-integrated integrand at the module`s own default ceiling',
      U['rs_reclosure_rel'] == 0.0, 'relative difference %.3e' % U['rs_reclosure_rel'])
    g('Ⓒ② the ladder is monotone in the ceiling and the deficit at 1e6 is the largest',
      L['1e+06'] > L['1e+07'] > L['1e+08'] > L['1e+09'] >= 0.0 > L['1e+10'] > L['1e+12'],
      json.dumps({k: round(v, 9) for k, v in L.items()}))
    g('Ⓒ③ the default`s deficit against 1e9 is 0.00166055 per cent',
      abs(float(U['ceiling_default_deficit_per_cent']) - (0.00166055)) < (5e-8),
      '%.8f per cent' % U['ceiling_default_deficit_per_cent'])
    g('Ⓒ④ and against the CONVERGED integral it is 0.00184487 per cent — a twenty-fourth of the '
      '+0.04365380 per cent remainder',
      abs(float(W['ceiling_fully_converged_deficit_per_cent']) - (0.00184487)) < (5e-8)
      and 20.0 < W['remainders']['r_s'] / W['ceiling_fully_converged_deficit_per_cent'] < 28.0,
      'ratio %.4f' % (W['remainders']['r_s'] / W['ceiling_fully_converged_deficit_per_cent']))
    g('Ⓒ⑤ the deficit scales as 1/z_c: the ratio at 1e7 to 1e8 is 10.99900 and the integrand is '
      'flat to 2.0e-06 over a in [1e-11, 1e-9]',
      abs(float(U['ceiling_deficit_ratio_1e7_over_1e8']) - (10.999002)) < (5e-6)
      and U['integrand_tiny_spread_rel'] < 1e-4,
      'ratio %.6f, spread %.3e'
      % (U['ceiling_deficit_ratio_1e7_over_1e8'], U['integrand_tiny_spread_rel']))
    g('Ⓒ⑥ and the 1e7 ceiling costs 0.01826438 per cent here against cc66`s 0.01605782 per cent — '
      'two codes` quadratures of one truncation, the same order',
      abs(float(L['1e+07']) - (0.01826438)) < (5e-8) and abs(L['1e+07'] - 0.01605782) < 0.01,
      '%.8f against %.8f per cent' % (L['1e+07'], 0.01605782))

    # ---------------------------------------------------------------- Ⓔ the epoch
    print('\nⓔ THE EPOCH BY CAMB`S CRITERION (item ②)')
    g('Ⓔ① the criterion is well posed here: tau strictly decreasing in eta on 40 000 nodes, '
      'exactly ONE unity crossing, tau today zero to 3.7e-27',
      U['tau_strictly_decreasing_in_eta'] and U['tau_unity_crossings_on_grid'] == 1
      and abs(U['tau_today']) < 1e-20,
      'crossings %d' % U['tau_unity_crossings_on_grid'])
    g('Ⓔ② and it lands at z = 1091.0111667, above the literal 1089.9',
      abs(float(U['z_tau1']) - (1091.0111667)) < (5e-7) and U['z_tau1'] > U['Z_REC'],
      'z = %.10f' % U['z_tau1'])
    g('Ⓔ③ the DEFINITION agrees with the reference and the RECOMBINATION HISTORIES do not: the same '
      'criterion gives 1089.9243476 there, a gap of +1.0868191 in z',
      abs(float(U['vs_cc66']['z_tau1_minus_camb_tau1']) - (1.0868191)) < (5e-7),
      'gap %+.10f' % U['vs_cc66']['z_tau1_minus_camb_tau1'])
    g('Ⓔ④ the literal sits -0.0237372 from the reference`s own z_*, CLOSER than anything this '
      'instrument computes for itself — its visibility peak is +0.1207226 away and its tau = 1 is '
      '+1.0874295 away',
      abs(float(U['vs_cc66']['z_literal_minus_camb_zstar']) - (-0.0237372)) < (5e-7)
      and abs(float(U['vs_cc66']['z_peak_minus_camb_zstar']) - (0.1207226)) < (5e-7)
      and abs(float(U['vs_cc66']['z_tau1_minus_camb_zstar']) - (1.0874295)) < (5e-7),
      'three gaps in z')
    g('Ⓔ⑤ read at that epoch `r_s` OVERSHOOTS: the move is -0.06704203 per cent, 153.58 per cent '
      'of the remainder, taking r_s from +0.04365380 per cent high to -0.02341749 per cent low',
      abs(float(MV['r_s']) - (-0.06704203)) < (5e-8)
      and abs(float(W['epoch_share_of_rs_remainder_per_cent']) - (153.58)) < (0.01)
      and abs(float(TAB['tau_one']['r_s']) - (-0.02341749)) < (5e-8),
      'share %.2f per cent' % W['epoch_share_of_rs_remainder_per_cent'])
    g('Ⓔ⑥ `theta_*` moves by MORE than `r_s`, by the ratio 1.0228990, because `D_M` LENGTHENS '
      '(+0.00153625 per cent) as the epoch rises while `r_s` shortens',
      MV['D_M'] > 0.0 > MV['r_s'] and abs(float(MV['D_M']) - (0.00153625)) < (5e-8)
      and abs(float(abs(MV['theta_star']) / abs(MV['r_s'])) - (1.0228990)) < (5e-7),
      'ratio %.7f' % (abs(MV['theta_star']) / abs(MV['r_s'])))
    g('Ⓔ⑦ and `k_D` WIDENS, from +0.04209979 per cent to +0.44306437 per cent with helium in — a '
      'factor of 10.5241',
      abs(float(TAB['visibility_peak']['k_D_unset']) - (0.04209979)) < (5e-8)
      and abs(float(TAB['tau_one']['k_D_bbn']) - (0.44306437)) < (5e-8)
      and abs(float(W['adoption']['widening_factor']) - (10.5241)) < (5e-4),
      'factor %.4f' % W['adoption']['widening_factor'])
    g('Ⓔ⑧ the two moves are NOT additive on `k_D`: helium -0.00828100, epoch +0.40612012, both '
      '+0.40096458 against a sum of +0.39783912 — a non-additivity of 37.7 per cent of the smaller',
      abs(float(DEC['helium_alone']) - (-0.00828100)) < (5e-8)
      and abs(float(DEC['epoch_alone']) - (0.40612012)) < (5e-8)
      and abs(float(DEC['both']) - (0.40096458)) < (5e-8)
      and abs(float(100.0 * DEC['non_additivity_as_fraction_of_smaller']) - (37.7)) < (0.05),
      'non-additivity %.8f' % DEC['non_additivity'])
    g('Ⓔ⑨ because `k_D` is 6.9612 times more sensitive to the epoch than `r_s` is: +0.4203101 '
      'against -0.0603788 per cent per unit redshift',
      abs(float(SENS['k_D']) - (0.4203101)) < (5e-7) and abs(float(SENS['r_s']) - (-0.0603788)) < (5e-7)
      and abs(float(abs(U['sensitivity_ratio_kD_over_rs'])) - (6.9612)) < (5e-4),
      'ratio %.4f' % abs(U['sensitivity_ratio_kD_over_rs']))
    g('Ⓔ⑩ so the two remainders pull the epoch in OPPOSITE directions: `r_s` wants z = 1090.622999 '
      'and `k_D` wants z = 1089.944296, 0.678703 apart',
      abs(float(WANT['r_s_target_z']) - (1090.622999)) < (5e-6)
      and abs(float(WANT['k_D_target_z']) - (1089.944296)) < (5e-6)
      and WANT['r_s_wants_delta_z_from_literal'] > 0.0
      > WANT['k_D_wants_delta_z_from_peak'],
      'separation %.6f in z' % (WANT['r_s_target_z'] - WANT['k_D_target_z']))
    g('Ⓔ⑪ and the locus where this instrument`s own cumulative diffusion scale equals the '
      'reference`s `r_D` is z = 1089.9442806 — 0.1001792 below the visibility peak and 1.0668861 '
      'below tau = 1, which is where `k_D``s whole remainder lives',
      abs(float(U['z_matching_camb_rD']) - (1089.9442806)) < (5e-7)
      and abs(float(U['z_visibility_peak'] - U['z_matching_camb_rD']) - (0.1001792)) < (5e-7)
      and abs(float(U['z_tau1'] - U['z_matching_camb_rD']) - (1.0668861)) < (5e-7),
      'matching z %.10f' % U['z_matching_camb_rD'])
    _div = U['kD2inv_divergence']
    g('Ⓔ⑫ a visibility-WEIGHTED diffusion scale is not a well-defined object here: 1/k_D^2 runs '
      '51.01 at the peak, 408.01 one FWHM later, 9.531e+05 at ten FWHM and 4.088e+12 today, and a '
      'mean over the visibility`s own support gives r_D = 16.9839 Mpc, a k_D 57.93 per cent below '
      'the reference`s.  The point reading is the only form the object admits.',
      abs(float(_div['at_peak']) - (51.01)) < (5e-3) and abs(float(_div['at_peak_plus_FWHM']) - (408.01)) < (5e-3)
      and abs(float(_div['at_peak_plus_10FWHM']) - (9.531e5)) < (5e2)
      and abs(float(_div['at_eta_0']) - (4.088e12)) < (5e9)
      and abs(float(U['rD_weighted_on_support']) - (16.9839)) < (5e-4)
      and abs(float(U['kD_weighted_on_support_per_cent_vs_camb']) - (-57.93)) < (5e-3),
      'support carries %.2f per cent of the visibility`s weight'
      % (100.0 * U['support_fraction_of_visibility']))
    g('Ⓔ⑬ and the reference`s own `k_D` is not the integral to its own z_* on either side: cc66`s '
      'quadrature misses it by -0.4592466 per cent, this instrument`s integral to the SAME epoch '
      'by -0.0086323 per cent',
      abs(float(U['kD_cc66_quad_vs_camb_per_cent']) - (-0.4592466)) < (5e-7)
      and abs(float(TAB['camb']['k_D_unset']) - (-0.0086323)) < (5e-7),
      'the clause the ruling reasons from is not one the reference satisfies')
    g('Ⓔ⑭ the best SINGLE epoch in the measured table is the reference`s own z_* with YHE=bbn: '
      'r_s +0.04221998 and k_D -0.01690633 per cent, closing 59.8 per cent of k_D and 3.3 per cent '
      'of r_s — and it is NOT the epoch the criterion computes here',
      abs(float(TAB['camb']['r_s']) - (0.04221998)) < (5e-8)
      and abs(float(TAB['camb']['k_D_bbn']) - (-0.01690633)) < (5e-8)
      and abs(TAB['camb']['k_D_bbn']) < abs(TAB['visibility_peak']['k_D_unset'])
      and abs(TAB['camb']['r_s']) < abs(TAB['literal']['r_s'])
      and not abs(float(TAB['camb']['z']) - (U['z_tau1'])) < (1.0),
      'k_D closes %.1f per cent' % (100.0 * (1.0 - abs(TAB['camb']['k_D_bbn'])
                                             / abs(TAB['visibility_peak']['k_D_unset']))))

    # ---------------------------------------------------------------- Ⓖ the stop
    print('\nⓖ THE STOP (item ② NOT TAKEN)')
    g('Ⓖ① the record carries the stop by name, its clause, and the number that fired it',
      W['adoption']['taken'] is False and W['adoption']['stop'] == 'S2'
      and 'widening on k_D' in W['adoption']['stop_clause']
      and W['adoption']['widening_factor'] > 10.0,
      'S2: status quo %+.8f -> both repairs %+.8f per cent'
      % (W['adoption']['kD_status_quo_per_cent'],
         W['adoption']['kD_with_both_repairs_per_cent']))
    g('Ⓖ② and the half of the order that stands on its own is unchanged from r7984: YHE=bbn moves '
      'k_D by -0.00828100 per cent and r_s by EXACTLY nothing',
      abs(float(DEC['helium_alone']) - (-0.00828100)) < (5e-8)
      and U['epochs']['literal']['r_s'] == B['epochs']['literal']['r_s'],
      'r_s identical to the last bit at both helium settings')
    g('Ⓖ③ six registered calls were REFUTED and each carries its restatement on the record',
      W['refuted_count'] == 6 and len(W['refuted']) == 6
      and all(v for v in W['refuted'].values()),
      '%d refuted' % W['refuted_count'])

    # ---------------------------------------------------------------- Ⓚ the rung
    print('\nⓚ RULING 3 — THE RUNG')
    g('Ⓚ① both legs of CAMB`s construction are matched HERE: all N_eff massless at Sigma = 0, and '
      'ONE mass eigenstate at nonzero sums',
      W['camb_split_legs'] == {'massless_at_zero': True, 'one_eigenstate_at_nonzero': True},
      json.dumps(W['camb_split_legs']))
    _Z, _A, _H = W['rungs']['zero'], W['rungs']['s006_nufd'], W['rungs']['s006_hier']
    g('Ⓚ② so the criterion does not PICK a rung: both carry the same split, read off the parse tree '
      '(`MNU / 3.0 * np.exp(_nu_la) / _T_NU0_EV`, one weight pair) and the same live bindings',
      _A['nu_y_expression'] == _H['nu_y_expression'] == 'MNU / 3.0 * np.exp(_nu_la) / _T_NU0_EV'
      and _A['weight_functions'] == _H['weight_functions'] == ['NUF_of', 'NUW_of']
      and _A['omnuh2'] == _H['omnuh2'],
      'the two rungs differ in the PERTURBATION treatment, not in the split')
    g('Ⓚ③ there is only ONE zero node: NUHIER=1 with MNU=0 is REFUSED by the instrument itself, so '
      'the seam at zero is not a join of two rungs',
      'refused' in W['rungs']['zero_hier']
      and 'NUHIER=1 needs NUFD=1' in W['rungs']['zero_hier']['refused']
      and (not _Z['NUFD_live']) and _Z['ONU'] == 0.0,
      'N_eff at zero = %.3f, all massless, ONU = 0' % _Z['N_EFF'])
    #: ⚠ ** CORRECTED AT `r8028+60`, ON `r8027` (69)'s RULING: `92.98510750` IS NOT THE REFERENCE'S
    #:   CONVERSION. **  *It is `r7983`'s reciprocal mean of `omega_nu/Sigma` over four rungs of a
    #:   `'degenerate'` build; under the build the comparison runs the reference returns `93.035377`
    #:   to `93.042077`, drifting with the sum.  The banked `CONV` values are NOT edited -- they are
    #:   what this revision read and a revision directory is a record -- so the pins below stand and
    #:   the SENTENCE is what moves.*
    g('Ⓚ④ one difference from CAMB`s split remains and it is the conversion: 93.14000 eV per '
      'omega_nu h^2 here against the 92.98510750 this revision read, a +0.16657775 per cent gap '
      'on that figure, realising as -0.15037036 per cent in omega_nu h^2 at Sigma = 0.06 -- '
      '`r8028` re-measures the reference at 93.035 to 93.042, which makes the gap +0.105 to '
      '+0.112 per cent instead, and the figure read here a ladder statistic rather than the '
      'reference`s own',
      abs(float(CONV['eV_per_omnuh2_here']) - (93.14000)) < (5e-6)
      and abs(float(CONV['eV_per_omnuh2_camb']) - (92.98510750)) < (5e-8)
      and abs(float(CONV['gap_per_cent']) - (0.16657775)) < (5e-8)
      and abs(float(CONV['omnuh2_gap_per_cent']) - (-0.15037036)) < (5e-8)
      and _A['conversion_literal_in_source'] is True,
      'omega_nu h^2 here %.16f against %.16f'
      % (CONV['omnuh2_here_at_0p06'], CONV['omnuh2_cc66_at_0p06']))

    # ---------------------------------------------------------------- Ⓟ every printed figure pinned
    print('\nⓟ EVERY FIGURE THIS RECEIPT AND ITS INDEX ROW PRINT, PINNED')
    g('Ⓟ① the ceiling figures: 0.00166055, 0.00184487 and 0.01826438 per cent, the ratio '
      '10.99900, and cc66`s own 0.01605782 per cent read out of ITS record',
      abs(float(100.0 * IR['r_s_relative_gap']) - (0.01605782)) < (8.0e-6) and
      abs(float(U['ceiling_default_deficit_per_cent']) - (0.00166055)) < (5e-8)
      and abs(float(W['ceiling_fully_converged_deficit_per_cent']) - (0.00184487)) < (5e-8)
      and abs(float(L['1e+07']) - (0.01826438)) < (5e-8)
      and abs(float(U['ceiling_deficit_ratio_1e7_over_1e8']) - (10.99900)) < (5e-6), 'five pins')
    g('Ⓟ② the epoch figures: 1091.0111667, 1089.9243476, +1.0868191, 1089.9442806 and 1090.0444597',
      abs(float(U['z_tau1']) - (1091.0111667)) < (5e-7)
      and abs(float(U['z_tau1'] - U['vs_cc66']['z_tau1_minus_camb_tau1']) - (1089.9243476)) < (5e-7)
      and abs(float(U['vs_cc66']['z_tau1_minus_camb_tau1']) - (1.0868191)) < (5e-7)
      and abs(float(U['z_matching_camb_rD']) - (1089.9442806)) < (5e-7)
      and abs(float(U['z_visibility_peak']) - (1090.0444597)) < (5e-7), 'five pins')
    g('Ⓟ③ the four-epoch table`s eight figures, each to half a unit in its last printed digit, '
      'and the 59.8 per cent of k_D the best single epoch closes',
      abs(float(100.0 * (1.0 - abs(TAB['camb']['k_D_bbn'])
                         / abs(TAB['visibility_peak']['k_D_unset']))) - (59.8)) < (0.05) and
      all(abs(float(TAB[n][k]) - (c)) < (5e-8) for n, k, c in (
          ('literal', 'r_s', 0.04365380), ('literal', 'k_D_unset', -0.01860647),
          ('camb', 'r_s', 0.04221998), ('camb', 'k_D_bbn', -0.01690633),
          ('visibility_peak', 'r_s', 0.03492851),
          ('visibility_peak', 'k_D_unset', 0.04209979),
          ('tau_one', 'r_s', -0.02341749), ('tau_one', 'k_D_bbn', 0.44306437))),
      'nine pins')
    g('Ⓟ④ the move and decomposition figures: -0.06704203, +0.00153625, 1.0228990, 153.58, '
      '-0.00828100, +0.40612012, +0.40096458, 37.7 and 10.5241',
      abs(float(MV['r_s']) - (-0.06704203)) < (5e-8) and abs(float(MV['D_M']) - (0.00153625)) < (5e-8)
      and abs(float(abs(MV['theta_star']) / abs(MV['r_s'])) - (1.0228990)) < (5e-7)
      and abs(float(W['epoch_share_of_rs_remainder_per_cent']) - (153.58)) < (5e-3)
      and abs(float(DEC['helium_alone']) - (-0.00828100)) < (5e-8)
      and abs(float(DEC['epoch_alone']) - (0.40612012)) < (5e-8)
      and abs(float(DEC['both']) - (0.40096458)) < (5e-8)
      and abs(float(100.0 * DEC['non_additivity_as_fraction_of_smaller']) - (37.7)) < (5e-2)
      and abs(float(W['adoption']['widening_factor']) - (10.5241)) < (5e-4), 'nine pins')
    g('Ⓟ⑤ the sensitivity and target figures: +0.4203101, -0.0603788, 6.9612, 1090.622999, '
      '1089.944296 and 0.678703',
      abs(float(SENS['k_D']) - (0.4203101)) < (5e-7) and abs(float(SENS['r_s']) - (-0.0603788)) < (5e-7)
      and abs(float(abs(U['sensitivity_ratio_kD_over_rs'])) - (6.9612)) < (5e-4)
      and abs(float(WANT['r_s_target_z']) - (1090.622999)) < (5e-6)
      and abs(float(WANT['k_D_target_z']) - (1089.944296)) < (5e-6)
      and abs(float(WANT['r_s_target_z'] - WANT['k_D_target_z']) - (0.678703)) < (5e-6), 'six pins')
    g('Ⓟ⑥ the divergence and weighted-mean figures: 51.01, 408.01, 9.531e+05, 4.088e+12, 16.9839, '
      '57.93 and 97.93',
      abs(float(_div['at_peak']) - (51.01)) < (5e-3) and abs(float(_div['at_peak_plus_FWHM']) - (408.01)) < (5e-3)
      and abs(float(_div['at_peak_plus_10FWHM']) - (9.531e5)) < (5e2)
      and abs(float(_div['at_eta_0']) - (4.088e12)) < (5e9)
      and abs(float(U['rD_weighted_on_support']) - (16.9839)) < (5e-4)
      and abs(float(-U['kD_weighted_on_support_per_cent_vs_camb']) - (57.93)) < (5e-3)
      and abs(float(100.0 * U['support_fraction_of_visibility']) - (97.93)) < (5e-3), 'seven pins')
    g('Ⓟ⑦ the rung and conversion figures AS THIS REVISION READ THEM: 3.044, 93.14000, '
      '92.98510750, +0.16657775, -0.15037036, -0.4592466 and -0.0086323 -- the middle three '
      'superseded for the LIVE reference by `r8028`, pinned here as the record',
      abs(float(_Z['N_EFF']) - (3.044)) < (5e-4) and abs(float(CONV['eV_per_omnuh2_here']) - (93.14000)) < (5e-6)
      and abs(float(CONV['eV_per_omnuh2_camb']) - (92.98510750)) < (5e-8)
      and abs(float(CONV['gap_per_cent']) - (0.16657775)) < (5e-8)
      and abs(float(CONV['omnuh2_gap_per_cent']) - (-0.15037036)) < (5e-8)
      and abs(float(U['kD_cc66_quad_vs_camb_per_cent']) - (-0.4592466)) < (5e-7)
      and abs(float(TAB['camb']['k_D_unset']) - (-0.0086323)) < (5e-7), 'seven pins')
    g('Ⓟ⑧ and the two remainders this revision is read against, 0.04365380 and 0.04209979 per cent',
      abs(float(W['remainders']['r_s']) - (0.04365380)) < (5e-8)
      and abs(float(W['remainders']['k_D']) - (0.04209979)) < (5e-8), 'two pins')

    # ---------------------------------------------------------------- Ⓡ the record
    print('\nⓡ THE RECORD')
    g('Ⓡ① the driver ran 39 arms with none failing and no CAMB solve',
      W['arms_run'] == 39 and W['arms_failed'] == [] and W['camb_solves'] == 0,
      '%d arms, %d failed' % (W['arms_run'], len(W['arms_failed'])))
    g('Ⓡ② the point is cc66`s own shared point, not r7946`s physical point',
      abs(float(W['point']['ombh2']) - 0.0224) > 1e-5
      and abs(float(float(W['point']['H0'])) - (68.0372665)) < (5e-7),
      'ombh2 %.18f' % float(W['point']['ombh2']))
    g('Ⓡ③ the owed redshift-by-redshift comparison is unblocked on both sides and is declared as '
      'the NEXT revision`s, not claimed here',
      W['owed']['reference_grid_landed'] and W['owed']['this_sides_grid_banked']
      and W['owed']['is_item_3_of_r7985_and_next_revisions'] is True,
      json.dumps(W['owed'], ensure_ascii=False))

    print('\n' + '=' * 104)
    print('  %d arm-checks, %d failed' % (len(RAN), len(FAILS)))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
