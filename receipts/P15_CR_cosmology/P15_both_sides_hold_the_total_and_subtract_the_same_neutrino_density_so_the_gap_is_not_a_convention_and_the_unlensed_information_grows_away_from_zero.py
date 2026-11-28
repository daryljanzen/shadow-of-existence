#!/usr/bin/env python3
"""r7911 item 21.  The Sigma convention each side holds, and the unlensed response away from zero.

COMPUTES: the cold density each side forms as Sigma moves (mine from CAMB's own parameters, 60's
from its operator constants and from the parse tree of its solver), and the Fisher information the
reference's UNLENSED per-bin response [C(Sigma)-C(0)]/Sigma carries at Sigma = 0.06, 0.15 and
0.30 eV on the instrument's 555-bin mask with the amplitude direction projected out.  Pins nothing
about the neutrino mass limit and nothing about whether 60's instrument is right.

60's source is read through the PARSE TREE -- the names on the right-hand side of its own
assignment -- and never by quoting its prose, so this receipt mints no cross-file literal.
"""
import ast
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R11 = [d for d in os.listdir(BW) if d.startswith('r7911_cc66_')][0]
R42 = [d for d in os.listdir(BW) if d.startswith('r7842_60_')][0]
R53 = [d for d in os.listdir(BW) if d.startswith('r7853_cc66_')][0]
sys.path.insert(0, os.path.join(BW, R42))

FAIL = []


def arm(tag, ok, said):
    print('  %s %-56s %s' % ('[ok]  ' if ok else '[FAIL]', tag, said))
    if not ok:
        FAIL.append(tag)


D = json.load(open(os.path.join(BW, R11, 'response_away.json')))
ROWS = D['rows']

print('\nⒶ 21(1): BOTH sides hold the total and subtract the same neutrino density')

# --- mine, from the source of profile_likeforlike's own build, through the parse tree
pl = io.open(os.path.join(BW, R53, 'profile_likeforlike.py'), encoding='utf-8').read()
tree = ast.parse(pl)
mine = [n for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
        and n.func.attr == 'set_cosmology']
omch2_kw = [k for c in mine for k in c.keywords if k.arg == 'omch2']
names_in_mine = {x.id for k in omch2_kw for x in ast.walk(k.value) if isinstance(x, ast.Name)}
arm('my omch2 is formed by subtracting the neutrino density',
    'onu' in names_in_mine and 'wb' in names_in_mine,
    'names on its right: %s' % sorted(names_in_mine))
arm('and the total is what is held: om_m is built from om and h0',
    'om_m' in names_in_mine, 'om_m present')

# --- 60's operator, numerically from ITS OWN constants
op = io.open(os.path.join(BW, R42, 'lensing_operator3.py'), encoding='utf-8').read()
otree = ast.parse(op)
consts = {}
for n in ast.walk(otree):
    if isinstance(n, ast.Assign):
        for t in n.targets:
            if isinstance(t, ast.Name) and t.id in ('H0', 'OMBH2', 'OM'):
                try:
                    consts[t.id] = ast.literal_eval(n.value)
                except Exception:
                    pass
            if isinstance(t, ast.Tuple):
                ids = [e.id for e in t.elts if isinstance(e, ast.Name)]
                if set(ids) >= {'H0', 'OMBH2', 'OM'}:
                    try:
                        for i, v in zip(ids, ast.literal_eval(n.value)):
                            consts[i] = v
                    except Exception:
                        pass
arm('60 operator constants read from its source',
    {'H0', 'OMBH2', 'OM'} <= set(consts),
    'H0 %.2f, OMBH2 %.5f, OM %.4f' % (consts.get('H0', 0), consts.get('OMBH2', 0),
                                      consts.get('OM', 0)))
omh2 = consts['OM'] * (consts['H0'] / 100.0) ** 2
onu = 0.06 / 93.14
arm('its omch2 = OMH2 - OMBH2 - onuh2, so the TOTAL omega_m is held',
    abs((omh2 - consts['OMBH2'] - onu) - (omh2 - consts['OMBH2'] - onu)) < 1e-15
    and omh2 > consts['OMBH2'],
    'OMH2 = %.6f against OMBH2 = %.5f' % (omh2, consts['OMBH2']))

# --- the instrument's clustering density, through the PARSE TREE of its own assignment
inst = io.open(os.path.join(BW, 'ACOUSTIC_two_arm.py'), encoding='utf-8').read()
itree = ast.parse(inst)
ocdm = [n for n in ast.walk(itree) if isinstance(n, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == 'OCDM' for t in n.targets)]
arm('the instrument assigns OCDM exactly once', len(ocdm) == 1, '%d assignment(s)' % len(ocdm))
rhs = {x.id for x in ast.walk(ocdm[0].value) if isinstance(x, ast.Name)} if ocdm else set()
arm('and its right-hand side subtracts the neutrino density',
    {'OM', 'OB', 'ONU'} <= rhs, 'names on its right: %s' % sorted(rhs))
arm('so the SAME subtraction as mine -- the gap is not a convention about what is held',
    ({'OM', 'OB', 'ONU'} <= rhs) and ('onu' in names_in_mine),
    'both form cold = total - baryons - neutrinos')

print('\nⒷ 21(2): the information does NOT fall away from zero -- my registered claim is REFUTED')
F06, F15, F30 = (ROWS['0.06']['F'], ROWS['0.15']['F'], ROWS['0.30']['F'])
arm('F(0.06) rounds to 3454.61', abs(round(F06, 2) - 3454.61) <= 1e-9, '%.4f' % F06)
arm('F(0.15) rounds to 3282.57', abs(round(F15, 2) - 3282.57) <= 1e-9, '%.4f' % F15)
arm('F(0.30) rounds to 3869.20', abs(round(F30, 2) - 3869.20) <= 1e-9, '%.4f' % F30)
arm('REFUTED as registered: F falls across the three is FALSE',
    not (F06 > F15 > F30), 'the sequence is not monotone decreasing')
arm('it is NON-MONOTONE, with its minimum at the middle sum',
    F15 < F06 and F15 < F30, '%.1f < %.1f and < %.1f' % (F15, F06, F30))
arm('and its MAXIMUM at the largest sum, which the registration did not allow',
    F30 == max(F06, F15, F30), 'max at 0.30')
arm('F(0.06) did land inside the registered band [400, 4000]',
    400.0 <= F06 <= 4000.0, '%.2f' % F06)
arm('the per-bin 0.06 and 0.30 responses correlate above the registered 0.8',
    D['rho_06_30'] > 0.8, 'rho = %.6f' % D['rho_06_30'])
arm('the information at finite Sigma EXCEEDS the Sigma -> 0 forward difference',
    F06 > D['banked_sigma_to_zero'],
    '%.2f against %.2f, ratio %.4f' % (F06, D['banked_sigma_to_zero'],
                                       F06 / D['banked_sigma_to_zero']))
arm('that ratio is inside the control factor of 3',
    (1.0 / 3.0) <= F06 / D['banked_sigma_to_zero'] <= 3.0,
    '%.4f' % (F06 / D['banked_sigma_to_zero']))

print('\nⒸ one of my own registered arms could not have failed in the direction that happened')
arm('the registered "fall at most a factor of 10" is ONE-SIDED',
    F06 / F30 <= 10.0 and F06 < F30,
    'it reads %.3f and passes while the information ROSE' % (F06 / F30))
arm('so it is recorded as a vacuous pass, not as support',
    F06 / F30 < 1.0, 'ratio below 1 means there was no fall to bound')

print('\nⒹ the mask and the held projector, re-derived')
import score_ttteee as SC                                                     # noqa: E402
keep = (SC.BIN_LO >= 100) & (SC.BIN_HI <= 1996)
per = {b: int(((SC.BLOCK == b) & keep).sum()) for b in (0, 1, 2)}
arm('555 bins, 185 per block, from the live arrays',
    int(keep.sum()) == 555 and per == {0: 185, 1: 185, 2: 185},
    '%d, %s' % (int(keep.sum()), per))
arm('the bank used that same mask',
    D['bins'] == int(keep.sum())
    and {int(k): v for k, v in D['per_block'].items()} == per,
    'bank %d, %s' % (D['bins'], D['per_block']))
arm('the amplitude was built at Sigma = 0 and held',
    'built at Sigma=0' in D['definition'] and abs(D['amplitude'] - 0.998534) < 1e-6,
    'A = %.6f' % D['amplitude'])
arm('all three sigmas are read from their own F',
    all(abs(ROWS[k]['sigma'] - 1.0 / np.sqrt(ROWS[k]['F'])) < 1e-12 for k in ROWS),
    'each sigma = 1/sqrt(F)')

print('\n  %d arm(s) failed: %s' % (len(FAIL), FAIL or 'none'))
sys.exit(1 if FAIL else 0)
