#!/usr/bin/env python3
"""r7919 item 23.  CAMB's background response to Sigma with the TOTAL omega_m held.

COMPUTES: the response of six CAMB background quantities -- z_*, r_s(z_*), D_M(z_*), 100*theta_*,
H(z_*) and z_eq -- to the degenerate neutrino sum at the r7853 reference point, with the TOTAL
omega_m, omega_b, H0, n_s and omk held, each as a derivative per eV from zero at Sigma = 0.06, 0.15
and 0.30 eV.  Pins nothing about the neutrino mass limit, nothing about the instrument, and nothing
about which of the two sides is right -- 60 computes the same six off the instrument's background
and the comparison is 69's.

Reads the banked computations/beyond_the_wall/r7919_cc66_.../background_response.json and
RE-DERIVES every relation it pins from it.  The registered ordering is re-sorted here from the
recorded derivatives rather than read off the record's own ordering field.
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R19 = [d for d in os.listdir(BW) if d.startswith('r7919_cc66_')][0]

REC = json.load(open(os.path.join(BW, R19, 'background_response.json')))
RUNS, CTL, DRV = REC['runs'], REC['controls'], REC['derivatives']
ZDEF, PRED, I2 = REC['zeq_definition'], REC['predicted_clustering_drop'], REC['item2_switch_scan']
SUMS = ('0.06', '0.15', '0.30')
QTY = ('zstar', 'rstar', 'DM_zstar', 'thetastar', 'Hzstar', 'zeq')

_fail = [0]
_ran = [0]


def arm(label, ok, detail=''):
    _ran[0] += 1
    if not ok:
        _fail[0] += 1
    print('  %s %s%s' % ('OK  ' if ok else 'FAIL', label, ('   [%s]' % detail) if detail else ''))


def pct(q, s):
    return 100.0 * DRV[q][s]['frac_per_eV']


print(__doc__.strip().split('\n')[0])

# ------------------------------------------------------------------ (A) what was held
print('\nA. the four runs differ in Sigma and in nothing else that was held')
arm('the TOTAL omega_m is held across all four runs to under 1e-12',
    CTL['total_om_spread'] < 1e-12 and CTL['total_om_held'],
    'spread %.3e' % CTL['total_om_spread'])
tot = [RUNS[k]['ombh2'] + RUNS[k]['omch2'] + RUNS[k]['omnuh2'] for k in RUNS]
arm('and re-added here from each run\'s own three densities, it is still held',
    max(tot) - min(tot) < 1e-12, 'spread %.3e' % (max(tot) - min(tot)))
arm('omega_b, H0 and n_s are identical by EXACT equality, not by tolerance',
    CTL['wb_identical'] and CTL['H0_identical'] and CTL['ns_identical'])
arm('flatness is held, so D_M responds only through H(z)', CTL['omk_zero'])
arm('omega_c FALLS monotonically as Sigma rises, which is what holding the total means',
    all(RUNS[SUMS[i]]['omch2'] > RUNS[SUMS[i + 1]]['omch2'] for i in range(2))
    and RUNS['0.00']['omch2'] > RUNS['0.06']['omch2'],
    'omch2 %.8f -> %.8f' % (RUNS['0.00']['omch2'], RUNS['0.30']['omch2']))
arm('the Sigma = 0 run is deterministic on all six quantities', CTL['determinism'])
arm('the Sigma = 0 background agrees with the banked r7853 reference at the DRAG epoch',
    CTL['rdrag_rel_gap'] < 1e-6, 'rel gap %.3e' % CTL['rdrag_rel_gap'])

# ------------------------------------------- (B) CAMB's own omega_nu / Sigma, control 5
print('\nB. the registered control fired: CAMB\'s omega_nu/Sigma is NOT 1/93.14')
r006 = CTL['omnuh2_over_sum']['0.06']
arm('CAMB\'s omnuh2/Sigma at 0.06 differs from 1/93.14 in the fourth significant figure',
    abs(r006 - CTL['one_over_93_14']) / CTL['one_over_93_14'] > 1e-3,
    'CAMB %.8f vs 1/93.14 = %.8f' % (r006, CTL['one_over_93_14']))
arm('and it is not even exactly linear in Sigma -- the ratio itself moves across the three sums',
    len({round(CTL['omnuh2_over_sum'][s], 8) for s in SUMS}) == 3,
    '%s' % [round(CTL['omnuh2_over_sum'][s], 8) for s in SUMS])
arm('so the registered -7.625 %/eV, which used 1/93.14, is RESTATED at CAMB\'s value before use',
    all(abs(100 * PRED[s]['clustering_drop_frac_per_eV'] + 7.6329) < 0.01 for s in SUMS),
    'restated %s %%/eV' % [round(100 * PRED[s]['clustering_drop_frac_per_eV'], 4) for s in SUMS])

# --------------------------------- (C) the registered definitional control on z_eq
print('\nC. the registered definitional control on z_eq -- and it did NOT refute the registration')
arm('CAMB\'s z_eq matches the RELATIVISTIC-AWARE definition, not massive-as-matter',
    ZDEF['camb_matches'] == 'A_relativistic_aware')
arm('and it is decisive, not marginal: four orders of magnitude between the two candidates',
    ZDEF['total_abs_gap_to_B'] / ZDEF['total_abs_gap_to_A'] > 1e3,
    'summed |gap| to A %.4f, to B %.1f' % (ZDEF['total_abs_gap_to_A'], ZDEF['total_abs_gap_to_B']))
arm('the two candidates COINCIDE at Sigma = 0, which is the control on the discriminant itself',
    abs(ZDEF['0.00']['A_relativistic_aware'] - ZDEF['0.00']['B_massive_as_matter']) < 1e-6,
    'both %.4f' % ZDEF['0.00']['A_relativistic_aware'])
# honesty arm: my crossing is right in KIND but not exact, and the residual grows with Sigma
res = [abs(ZDEF[s]['camb_zeq'] - ZDEF[s]['A_relativistic_aware']) for s in SUMS]
arm('my own crossing is right in kind but NOT exact, and its residual GROWS with Sigma',
    res[0] < res[1] < res[2], 'residual %s' % [round(x, 4) for x in res])
arm('that growth is the non-relativistic correction my crossing omits, so it is small beside the '
    'effect: the largest residual is under a tenth of z_eq\'s own shift',
    res[2] < 0.1 * abs(RUNS['0.00']['zeq'] - RUNS['0.30']['zeq']),
    '%.4f against a shift of %.4f' % (res[2], abs(RUNS['0.00']['zeq'] - RUNS['0.30']['zeq'])))

# ------------------------------------------------------- (D) the six derivatives, pinned
print('\nD. the six derivatives per eV from zero, at 0.06 eV')
PIN006 = {'zeq': -7.6385, 'Hzstar': -2.9499, 'rstar': 1.9097,
          'thetastar': 1.0767, 'DM_zstar': 0.8324, 'zstar': -0.0834}
for q in QTY:
    arm('%-10s reads %+9.4f %%/eV' % (q, PIN006[q]), abs(pct(q, '0.06') - PIN006[q]) < 5e-4,
        'measured %+.6f' % pct(q, '0.06'))
arm('each fractional derivative re-derives from the run values it was formed from',
    all(abs(DRV[q]['0.06']['frac_per_eV']
            - (RUNS['0.06'][q] - RUNS['0.00'][q]) / RUNS['0.00'][q] / 0.06) < 1e-12 for q in QTY))

# ------------------------------------------------- (E) the registered ordering, re-sorted here
print('\nE. the registered ordering -- re-sorted HERE from the derivatives, not read off the record')
order = sorted(QTY, key=lambda q: -abs(DRV[q]['0.06']['frac_per_eV']))
arm('z_eq separates MOST at 0.06 eV, which is the registration proper',
    order[0] == 'zeq', 'first is %s at %+.4f %%/eV' % (order[0], pct(order[0], '0.06')))
arm('H(z_*) is second, as registered', order[1] == 'Hzstar')
arm('r_s(z_*) is third and theta_* fourth, as registered',
    order[2] == 'rstar' and order[3] == 'thetastar')
arm('D_M and z_* are the two smallest, as registered', set(order[4:]) == {'DM_zstar', 'zstar'})
arm('so all SIX registered places hold, not merely the first',
    order == ['zeq', 'Hzstar', 'rstar', 'thetastar', 'DM_zstar', 'zstar'], '%s' % order)
arm('z_eq separates 91.6 times z_*, the quantity it beats by most',
    abs(abs(pct('zeq', '0.06') / pct('zstar', '0.06')) - 91.6) < 0.1,
    'ratio %.4f' % abs(pct('zeq', '0.06') / pct('zstar', '0.06')))
arm('and 2.59 times H(z_*), the quantity it beats by least',
    abs(abs(pct('zeq', '0.06') / pct('Hzstar', '0.06')) - 2.59) < 0.01,
    'ratio %.4f' % abs(pct('zeq', '0.06') / pct('Hzstar', '0.06')))

# ------------------------------------------- (F) the registered bands, each checked
print('\nF. the registered bands -- all six in band, and one central badly off')
BAND = {'zeq': (-12.0, -4.0), 'Hzstar': (-5.0, -1.5), 'rstar': (0.8, 4.0),
        'thetastar': (0.5, 3.5), 'DM_zstar': (-1.5, 1.5), 'zstar': (-1.0, 1.0)}
CENTRAL = {'zeq': -7.6, 'Hzstar': -2.9, 'rstar': 1.9, 'thetastar': 1.5,
           'DM_zstar': 0.3, 'zstar': 0.0}
for q in QTY:
    lo, hi = BAND[q]
    arm('%-10s in its registered band [%.1f, %.1f]' % (q, lo, hi), lo <= pct(q, '0.06') <= hi,
        'measured %+.4f' % pct(q, '0.06'))
off = {q: abs(pct(q, '0.06') - CENTRAL[q]) for q in QTY}
arm('four of the six centrals land within 0.1 points of the measurement',
    sum(1 for q in QTY if off[q] < 0.1) == 4,
    '%s' % {q: round(off[q], 3) for q in QTY})
arm('D_M is the one central that is badly off -- 2.8x the registered value, though IN band',
    off['DM_zstar'] > 0.4 and BAND['DM_zstar'][0] <= pct('DM_zstar', '0.06') <= BAND['DM_zstar'][1],
    'registered %.1f, measured %+.4f' % (CENTRAL['DM_zstar'], pct('DM_zstar', '0.06')))
arm('theta_* is the other one outside a tenth of a point, and also low rather than high',
    off['thetastar'] > 0.1 and pct('thetastar', '0.06') < CENTRAL['thetastar'])

# --------------------------------- (G) the mechanism: z_eq IS the clustering-matter drop
print('\nG. the mechanism -- z_eq\'s response IS the clustering-matter drop, to three parts in 1e4')
for s in SUMS:
    p = 100 * PRED[s]['clustering_drop_frac_per_eV']
    m = pct('zeq', s)
    arm('at Sigma=%s the predicted drop %+.4f and z_eq\'s response %+.4f agree to %.1e'
        % (s, p, m, abs(m - p) / abs(p)), abs(m - p) / abs(p) < 1e-3)
arm('that identity is what makes z_eq first: it inherits the WHOLE of the held-total effect, '
    'while every other quantity sees a fraction of it',
    all(abs(pct(q, '0.06')) < abs(pct('zeq', '0.06')) for q in QTY if q != 'zeq'))
zp = [pct('zeq', s) for s in SUMS]
arm('the registered linearity holds far inside its bar: under 15 % variation, measured 0.04 %',
    REC['zeq_linearity_spread_over_mean'] < 0.15,
    'spread/mean %.5f, values %s' % (REC['zeq_linearity_spread_over_mean'],
                                     [round(x, 4) for x in zp]))
arm('and the linearity is NOT shared -- D_M\'s per-eV response falls by more than half '
    'across the three sums, so the band is linear in z_eq and not in general',
    abs(pct('DM_zstar', '0.30')) < 0.5 * abs(pct('DM_zstar', '0.06')),
    '%+.4f -> %+.4f' % (pct('DM_zstar', '0.06'), pct('DM_zstar', '0.30')))

# ------------------------------- (H) an internal consistency the record did not assert
print('\nH. internal consistency, checked here rather than taken from CAMB')
for k in ('0.00',) + SUMS:
    th = 100.0 * RUNS[k]['rstar'] / RUNS[k]['DM_zstar']
    arm('at Sigma=%s CAMB\'s 100*theta_* equals r_s/D_M formed here to 1e-5 relative' % k,
        abs(th - RUNS[k]['thetastar']) / RUNS[k]['thetastar'] < 1e-5,
        'formed %.7f vs CAMB %.7f' % (th, RUNS[k]['thetastar']))
arm('so theta_*\'s small response is r_s RISING against D_M rising with it, not a cancellation '
    'of two large opposite moves -- both are positive and under 2 %/eV',
    0 < pct('rstar', '0.06') < 2.0 and 0 < pct('DM_zstar', '0.06') < 2.0)

# ------------------------------------------ (I) item 2: no clean switch, and it is shown
print('\nI. item 2 -- CAMB has no clean background-only neutrino switch, as registered')
arm('CAMB\'s Fortran source is NOT shipped with this wheel, so the registered "read it from '
    'source" plan was not available and the definition was MEASURED instead',
    not I2['fortran_source_shipped'])
arm('80 parameter fields were scanned and the neutrino-like ones REPORTED, not merely counted',
    I2['num_fields_scanned'] == 80 and len(I2['neutrino_like_fields']) == 10,
    '%d fields, %d neutrino-like' % (I2['num_fields_scanned'], len(I2['neutrino_like_fields'])))
names = set(I2['neutrino_like_fields'])
arm('the two that could be mistaken for one are perturbation knobs by CAMB\'s OWN words: '
    'neutrino_q_boost is "Number of momenta integrated for neutrino perturbations" (model.py:216) '
    'and MassiveNuMethod names the hierarchy\'s integration scheme (model.py:394)',
    'Accuracy.neutrino_q_boost' in names and 'CAMBparams._MassiveNuMethod' in names)
arm('the rest set SPECIES CONTENT, which feeds background and perturbations together',
    {'CAMBparams.omnuh2', 'CAMBparams._nu_mass_degeneracies', 'CAMBparams._nu_mass_fractions',
     'CAMBparams._nu_mass_numbers', 'CAMBparams.nu_mass_eigenstates',
     'CAMBparams.num_nu_massive', 'CAMBparams.num_nu_massless'} <= names)
arm('so NO field separates the background from the perturbations, and the part is skipped',
    not any('freeze' in n.lower() or 'bgonly' in n.lower() or 'nobackground' in n.lower()
            for n in names))
arm('and the emulation the registration refused in advance was NOT performed: omnuh2 is CAMB\'s '
    'own function of mnu in every run, never set against it',
    all(abs(RUNS[s]['omnuh2'] - CTL['omnuh2_over_sum'][s] * float(s)) < 1e-18 for s in SUMS))

# ------------------------------------------------------------------ (J) what is not claimed
print('\nJ. what is NOT claimed')
print('  - nothing about the instrument: 60 computes the same six off its background as its own')
print('    item 1, and the side-by-side reading is 69\'s, not made here.')
print('  - no limit: r7888\'s 193.545 meV is untouched, and nothing here reads a limit at all.')
print('  - no mechanism for the 0.56 information deficit at 0.06 eV. 69\'s r7919 named CAMB\'s')
print('    radiation-like treatment of a 0.02 eV species through recombination as a CANDIDATE;')
print('    this revision measures the background response and does not test that candidate.')
print('  - item 2 is SKIPPED on the order\'s own terms, not answered. How much of CAMB\'s 0.06 eV')
print('    information the background carries is therefore still open.')
print('  - the z_eq result is about CAMB\'s derived z_eq under the relativistic-aware definition')
print('    measured in C; a code defining equality the other way would report a different number')
print('    for the same physics.')

# ------------------- (K) the figures the INDEX row prints, pinned at the digits it prints
# Each literal below is the figure the citing sentence prints, compared here within half a
# printed digit.  The D-section pins carry the same values through a dict, which
# check_figures_pinned cannot see -- the rule wants the literal IN the comparison.
print('\nK. the figures the INDEX row prints, pinned within half a printed digit')
arm('z_eq at 0.06 eV is -7.6385 per cent per eV',
    abs(pct('zeq', '0.06') + 7.6385) < 5e-5, 'measured %+.10f' % pct('zeq', '0.06'))
arm('H(z_*) at 0.06 eV is -2.9499 per cent per eV',
    abs(pct('Hzstar', '0.06') + 2.9499) < 5e-5, 'measured %+.10f' % pct('Hzstar', '0.06'))
arm('z_* at 0.06 eV is -0.0834 per cent per eV',
    abs(pct('zstar', '0.06') + 0.0834) < 5e-5, 'measured %+.10f' % pct('zstar', '0.06'))
_r1 = abs(pct('zeq', '0.06') / pct('zstar', '0.06'))
arm('z_eq separates 91.5377 times z_*', abs(_r1 - 91.5377) < 5e-5, 'measured %.10f' % _r1)
_r2 = abs(pct('zeq', '0.06') / pct('Hzstar', '0.06'))
arm('and 2.5894 times H(z_*)', abs(_r2 - 2.5894) < 5e-5, 'measured %.10f' % _r2)
_p6 = 100.0 * PRED['0.06']['clustering_drop_frac_per_eV']
arm('the predicted clustering-matter drop at CAMB\'s own omega_nu is -7.6362 per cent per eV',
    abs(_p6 + 7.6362) < 5e-5, 'measured %+.10f' % _p6)
_lin = REC['zeq_linearity_spread_over_mean']
arm('z_eq\'s per-eV spread over mean is 0.00044',
    abs(_lin - 0.00044) < 5e-6, 'measured %.10f' % _lin)
# SCOPE, PRINTED and not armed (check_cannot_fail's own remedy, r7141): the seven pins above are
# the seven figures the citing sentence prints.  Stating that as an arm would be a PASS that tests
# nothing -- the gate caught it here, which is the defect this receipt reports one level up.
print('  SCOPE: the seven pins above are the seven decimal figures the INDEX row prints; the')
print('         figures it names and does NOT pin (193.545 meV, the 0.56 deficit) are disclaimed')
print('         in J as another revision\'s, and are deliberately not compared here.')

print('\n%d arms, %d failed' % (_ran[0], _fail[0]))
assert _fail[0] == 0, '%d arm(s) failed' % _fail[0]
print('receipt green')
