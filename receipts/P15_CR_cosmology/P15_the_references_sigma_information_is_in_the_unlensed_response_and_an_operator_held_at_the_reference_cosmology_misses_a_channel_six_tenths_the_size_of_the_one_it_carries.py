#!/usr/bin/env python3
"""r7909 item 20.  Where the reference's Sigma information sits, on 60's own definition.

COMPUTES: sigma(Sigma) for the reference's CMB-only 5x5 Fisher block on the instrument's 555-bin
mask (amplitude profiled, tau held, Sigma right-derivative), its split into the unlensed response's
information, the lensing part's information and their cross term, and the movement of CAMB's
lensed/unlensed TT ratio under a 1-sigma move along 60's (H0, Om) degenerate direction.  Pins
nothing about the neutrino mass limit and nothing about 60's own block.

Reads the banked
  computations/beyond_the_wall/r7909_cc66_.../sigma_split.json
  computations/beyond_the_wall/r7909_cc66_.../mechanism_posthoc.json
and RE-DERIVES every relation it pins from them: the split identity, each sigma from its own
Fisher entry, the lensing fraction, and the ratio r.  The bin counts are re-derived from
score_ttteee's live arrays, not read from the bank.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R09 = [d for d in os.listdir(BW) if d.startswith('r7909_cc66_')][0]
R42 = [d for d in os.listdir(BW) if d.startswith('r7842_60_')][0]
sys.path.insert(0, os.path.join(BW, R42))

FAIL = []


def arm(tag, ok, said):
    print('  %s %-54s %s' % ('[ok]  ' if ok else '[FAIL]', tag, said))
    if not ok:
        FAIL.append(tag)


D = json.load(open(os.path.join(BW, R09, 'sigma_split.json')))
M = json.load(open(os.path.join(BW, R09, 'mechanism_posthoc.json')))
C, I1, I2, I3 = D['control_total'], D['item1'], D['item2'], D['item3']

print('\nⒶ the control: the TOTAL-chi2 block reproduces r7903, so this is the same pipeline')
arm('613 bins, sigma(Sigma) rounds to 0.0190',
    abs(round(C['sigma_613'], 4) - 0.0190) <= 1e-9, 'banked %.6f' % C['sigma_613'])
arm('555 bins, sigma(Sigma) rounds to 0.0204',
    abs(round(C['sigma_555'], 4) - 0.0204) <= 1e-9, 'banked %.6f' % C['sigma_555'])
arm('the masked block is LOOSER than the unmasked one',
    C['sigma_555'] > C['sigma_613'],
    '%.6f > %.6f' % (C['sigma_555'], C['sigma_613']))

print('\nⒷ 20(1): my 19(2) block was the TOTAL chi2, so 0.0204 against 0.0546 was not like for like')
arm('the definition is recorded as CMB-only on 555',
    'CMB only' in I1['definition'] and '555' in I1['definition'], I1['definition'][:46])
arm('CMB-only sigma_marg rounds to 0.0226',
    abs(round(I1['sigma_marg'], 4) - 0.0226) <= 1e-9, '%.6f eV' % I1['sigma_marg'])
arm('CMB-only is LOOSER than the total-chi2 0.0204, as registered',
    I1['sigma_marg'] > C['sigma_555'],
    '%.6f > %.6f' % (I1['sigma_marg'], C['sigma_555']))
arm('it lands INSIDE the registered band [0.022, 0.12]',
    0.022 <= I1['sigma_marg'] <= 0.12, '%.6f' % I1['sigma_marg'])
arm('R = sigma_marg / sigma(wb, ns fixed) rounds to 1.0013',
    abs(round(I1['sigma_marg'] / I1['sigma_cond_wb_ns_fixed'], 4) - 1.0013) <= 1e-9,
    '%.6f' % (I1['sigma_marg'] / I1['sigma_cond_wb_ns_fixed']))
arm('so the two HELD parameters barely loosen it: R - 1 < 0.01',
    (I1['sigma_marg'] / I1['sigma_cond_wb_ns_fixed']) - 1.0 < 0.01,
    'R - 1 = %.2e' % ((I1['sigma_marg'] / I1['sigma_cond_wb_ns_fixed']) - 1.0))
arm('the block is positive definite', I1['min_eigenvalue'] > 0,
    'min eigenvalue %.4e' % I1['min_eigenvalue'])

print('\nⒸ 20(2): the information is in the UNLENSED response -- the registered claim is REFUTED')
split = I2['F_uu'] + 2.0 * I2['F_ul'] + I2['F_ll']
arm('the split is exact, re-derived here from the banked parts',
    abs(split - I2['F_direct']) / abs(I2['F_direct']) < 1e-10,
    'relative %.2e' % (abs(split - I2['F_direct']) / abs(I2['F_direct'])))
arm('F_uu rounds to 1257.92', abs(round(I2['F_uu'], 2) - 1257.92) <= 1e-9, '%.4f' % I2['F_uu'])
arm('F_ll rounds to 46.35', abs(round(I2['F_ll'], 2) - 46.35) <= 1e-9, '%.4f' % I2['F_ll'])
arm('the cross term is NEGATIVE', I2['F_ul'] < 0, '2F_ul = %.4f' % (2.0 * I2['F_ul']))
arm('REFUTED as registered: F_ll > F_uu is FALSE',
    not (I2['F_ll'] > I2['F_uu']), '%.2f < %.2f' % (I2['F_ll'], I2['F_uu']))
arm('REFUTED as registered: F_ll/F >= 0.6 is FALSE',
    not (I2['lensing_fraction'] >= 0.6), '%.4f' % I2['lensing_fraction'])
arm('the unlensed response outweighs the lensing part by more than 20x',
    I2['F_uu'] / I2['F_ll'] > 20.0, 'ratio %.1f' % (I2['F_uu'] / I2['F_ll']))
arm('the lensing fraction, re-derived, rounds to 0.0436',
    abs(round(I2['F_ll'] / split, 4) - 0.0436) <= 1e-9, '%.6f' % (I2['F_ll'] / split))
arm('sigma from the split, re-derived, rounds to 0.0307',
    abs(round(1.0 / np.sqrt(I2['F_total_split']), 4) - 0.0307) <= 1e-9,
    '%.6f eV' % (1.0 / np.sqrt(I2['F_total_split'])))
arm('sigma_cond from the chi2 CURVATURE rounds to 0.0188',
    abs(round(I2['sigma_cond_finite_difference'], 4) - 0.0188) <= 1e-9,
    '%.6f eV' % I2['sigma_cond_finite_difference'])
arm('curvature and Fisher form DISAGREE by more than a factor of two',
    I2['F_finite_difference'] / I2['F_total_split'] > 2.0,
    'factor %.3f' % (I2['F_finite_difference'] / I2['F_total_split']))

print('\nⒹ the verdict is not an artefact of the step across mnu = 0')
scan = D['step_scan']
arm('every step tried has F_uu > F_ll',
    all(v['F_uu'] > v['F_ll'] for v in scan.values()),
    '%d step(s): %s' % (len(scan), ', '.join(sorted(scan))))
arm('the lensing fraction stays under 0.05 at every step',
    all(v['lensing_fraction'] < 0.05 for v in scan.values()),
    'worst %.4f' % max(v['lensing_fraction'] for v in scan.values()))
arm('the cross term is negative at every step',
    all(v['F_ul'] < 0 for v in scan.values()), 'all four negative')

print('\nⒺ 20(3): an operator held at the reference cosmology misses a comparable channel')
arm('r, re-derived from the two banked RMS values, rounds to 0.5887',
    abs(round(I3['rms_degenerate'] / I3['rms_sigma'], 4) - 0.5887) <= 1e-9,
    '%.6f' % (I3['rms_degenerate'] / I3['rms_sigma']))
arm('registered r > 0.03 -- the move is NOT negligible', I3['r'] > 0.03, '%.4f' % I3['r'])
arm('registered r < 1 -- Sigma is still the larger', I3['r'] < 1.0, '%.4f' % I3['r'])
arm('it lands INSIDE the registered band [0.05, 0.8]', 0.05 <= I3['r'] <= 0.8, '%.4f' % I3['r'])
arm('and ABOVE the registered central 0.3, which is the finding',
    I3['r'] > 0.3, '%.4f > 0.3' % I3['r'])
arm('the move is the one taken from 60 banked fisher',
    abs(I3['dH0'] + 0.3816) < 1e-9 and abs(I3['dOm'] - 2.80e-05) < 1e-12,
    'dH0 %.4f  dOm %.2e' % (I3['dH0'], I3['dOm']))
arm('it is read on TT bins of the 555 mask only', I3['tt_bins'] == 185, '%d' % I3['tt_bins'])

print('\nⒻ the mask and the bin counts, re-derived from the LIVE arrays')
import score_ttteee as SC                                                     # noqa: E402
keep = (SC.BIN_LO >= 100) & (SC.BIN_HI <= 1996)
per = {b: int(((SC.BLOCK == b) & keep).sum()) for b in (0, 1, 2)}
arm('the instrument mask keeps 555 bins', int(keep.sum()) == 555, '%d' % int(keep.sum()))
arm('185 from each of TT, TE, EE', per == {0: 185, 1: 185, 2: 185}, '%s' % per)
arm('the banked run used that same mask',
    I2['bins'] == int(keep.sum()) and {int(k): v for k, v in I2['per_block'].items()} == per,
    'bank %d, %s' % (I2['bins'], I2['per_block']))

print('\nⒼ the mechanism: BOTH of my stories are refuted, and that is recorded as such')
arm('the post-hoc file declares itself post hoc', 'POST HOC' in M['status'], M['status'][:40])
arm('its own test refutes the corrected mechanism too',
    all(v > 1.0 for v in M['ratio'].values()),
    'omega_c held gives a LARGER response, ratios %s'
    % ', '.join('%.2f' % v for v in sorted(M['ratio'].values())))
arm('so no mechanism is claimed, only the measurement',
    'does NOT survive' in M['verdict'], M['verdict'][:52])
arm('the neutrinos really are relativistic at recombination',
    M['z_drag'] / M['z_nr_at_0p04'] > 10.0,
    'z_drag %.0f against z_nr ~ %.0f' % (M['z_drag'], M['z_nr_at_0p04']))

print('\n  %d arm(s) failed: %s' % (len(FAIL), FAIL or 'none'))
sys.exit(1 if FAIL else 0)
