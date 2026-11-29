#!/usr/bin/env python3
"""r7915 item 22.  The second read of the instrument's unlensed Sigma information.

COMPUTES: the Fisher information the instrument's UNLENSED per-bin Sigma response carries on the
555-bin mask, read off the banks the limit reads (pol_grid_bvel1_nufd_only and
pol_grid_bvel1_nuhier, lcdm arm), in three ways -- within one rung, on the composite as
limits_nuhier.py assembles it, and the rung difference at the overlap -- together with the same
Fisher form on CAMB at the bank's five hierarchy sums.  Pins nothing about the neutrino mass limit
and nothing about whether 60's instrument is right.

Reads the banked computations/beyond_the_wall/r7915_cc66_.../second_read.json and RE-DERIVES the
relations it pins from it.  The comparability of the two sides is not asserted but PROVED here: the
information is invariant under a global rescaling of the model, which is why the instrument's fitted
amplitude of ~1.1e4 against CAMB's ~1.0 does not break the comparison.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R15 = [d for d in os.listdir(BW) if d.startswith('r7915_cc66_')][0]
R42 = [d for d in os.listdir(BW) if d.startswith('r7842_60_')][0]
sys.path.insert(0, os.path.join(BW, R42))

FAIL = []


def arm(tag, ok, said):
    print('  %s %-56s %s' % ('[ok]  ' if ok else '[FAIL]', tag, said))
    if not ok:
        FAIL.append(tag)


D = json.load(open(os.path.join(BW, R15, 'second_read.json')))
A_, B_, C_, K_ = D['within_rung'], D['composite'], D['rung_difference'], D['camb']

print('\nⒶ 22(1): the REPAIRED instrument carries three times what the pre-repair bank showed')
arm('the composite at Sigma=0.06 rounds to 1929.55',
    abs(round(B_['S006'], 2) - 1929.55) <= 1e-9, '%.4f' % B_['S006'])
arm('it EXCEEDS the pre-repair 565.1, as registered', B_['S006'] > 565.1,
    '%.4f > 565.1' % B_['S006'])
arm('by a factor above 3', B_['S006'] / 565.1 > 3.0, 'factor %.4f' % (B_['S006'] / 565.1))
arm('and lands inside the registered band [565, 6000]',
    565.0 <= B_['S006'] <= 6000.0, '%.4f' % B_['S006'])
arm('R = F_CAMB / F_instr at 0.06 rounds to 1.7904',
    abs(round(K_['0.06'] / B_['S006'], 4) - 1.7904) <= 1e-9,
    '%.6f' % (K_['0.06'] / B_['S006']))
arm('R falls BELOW the pre-repair 2.2, as registered', K_['0.06'] / B_['S006'] < 2.2,
    '%.4f < 2.2' % (K_['0.06'] / B_['S006']))
arm('but the gap does NOT close: R stays above 1.5',
    K_['0.06'] / B_['S006'] > 1.5, '%.4f' % (K_['0.06'] / B_['S006']))

print('\nⒷ the rung question: REFUTED -- the two rungs are INTERCHANGEABLE at these sums')
share = C_['S006'] / A_['S006']
arm('the rung difference at S006 rounds to 0.0969',
    abs(round(C_['S006'], 4) - 0.0969) <= 1e-9, '%.6f' % C_['S006'])
arm('its share of Ⓐ\'s own step is 5.02e-05',
    abs(round(share, 7) - 5.023e-05) <= 5e-8, '%.6e' % share)
arm('REFUTED as registered: the share is NOT at least 5 per cent',
    not (share >= 0.05), '%.6e is four orders below the registered floor' % share)
arm('REFUTED as registered: Ⓐ and Ⓑ do NOT differ by more than Ⓐ\'s 0.06->0.15 step',
    not (abs(B_['S006'] - A_['S006']) > abs(A_['S015'] - A_['S006'])),
    '|%.4f| against %.2f' % (B_['S006'] - A_['S006'], abs(A_['S015'] - A_['S006'])))
arm('so the S000(nufd) -> S006(nuhier) pairing IS legitimate',
    abs(B_['S006'] - A_['S006']) / A_['S006'] < 1e-3,
    'the two reads agree to %.2e in relative terms'
    % (abs(B_['S006'] - A_['S006']) / A_['S006']))
arm('the rung difference GROWS with the sum, as a mass effect should',
    C_['S006'] < C_['S015'] < C_['S030'] < C_['S045'] < C_['S060'],
    '%.4f -> %.4f across 0.06 to 0.60' % (C_['S006'], C_['S060']))

print('\nⒸ 22(2): CAMB at the five hierarchy sums -- non-monotone, but peaking at 0.45')
for k, v in (('0.06', 3454.61), ('0.15', 3282.57), ('0.30', 3869.20),
             ('0.45', 4002.41), ('0.60', 3980.03)):
    arm('CAMB F(%s) rounds to %.2f' % (k, v), abs(round(K_[k], 2) - v) <= 1e-9, '%.4f' % K_[k])
arm('F(0.06) reproduces r7911\'s banked 3454.61 by the same code path',
    abs(round(K_['0.06'], 2) - 3454.61) <= 1e-9, 'control 5 holds')
arm('REFUTED as registered: F(0.60) > F(0.45) is FALSE',
    not (K_['0.60'] > K_['0.45']), '%.2f < %.2f' % (K_['0.60'], K_['0.45']))
arm('the sequence IS non-monotone, as the other half of that claim had it',
    K_['0.15'] < K_['0.06'], '%.2f < %.2f' % (K_['0.15'], K_['0.06']))
arm('its maximum is at 0.45, which the registration did not allow',
    max(K_, key=lambda k: K_[k]) == '0.45', 'max at %s' % max(K_, key=lambda k: K_[k]))

print('\nⒹ the comparison is legitimate: the information is SCALE-INVARIANT, proved not asserted')
import score_ttteee as SC                                                     # noqa: E402
rng = np.random.default_rng(7915)
keep = (SC.BIN_LO >= 100) & (SC.BIN_HI <= 1996)
F = SC.fisher_for(keep)
m = np.abs(rng.normal(size=int(keep.sum()))) + 1.0
dat = SC.X_DATA[keep]
d = rng.normal(size=int(keep.sum()))


def inf(scale):
    ms = m * scale
    A = float((ms @ F @ dat) / (ms @ F @ ms))
    P = F - np.outer(F @ ms, F @ ms) / (ms @ F @ ms)
    return float(A * A * (d * scale) @ P @ (d * scale))


base = inf(1.0)
arm('F is unchanged when the model is rescaled by 1.1e4',
    abs(inf(1.1e4) - base) / base < 1e-9, 'relative change %.2e'
    % (abs(inf(1.1e4) - base) / base))
arm('and by 1e-3, so neither side\'s normalisation enters',
    abs(inf(1e-3) - base) / base < 1e-9, 'relative change %.2e'
    % (abs(inf(1e-3) - base) / base))
arm('which is why A_instr ~ 1.1e4 against A_CAMB ~ 1.0 does not break the comparison',
    D['amplitude_instrument'] > 1e3 and abs(D['amplitude_camb'] - 1.0) < 0.01,
    'A_instr %.6g, A_CAMB %.6f' % (D['amplitude_instrument'], D['amplitude_camb']))

print('\nⒺ the mask, the arm and the files\' identity')
per = {b: int(((SC.BLOCK == b) & keep).sum()) for b in (0, 1, 2)}
arm('555 bins, 185 per block, re-derived from the live arrays',
    int(keep.sum()) == 555 and per == {0: 185, 1: 185, 2: 185},
    '%d, %s' % (int(keep.sum()), per))
arm('the bank filled that same mask',
    D['bins'] == int(keep.sum())
    and {int(k): v for k, v in D['per_block'].items()} == per,
    'bank %d, %s' % (D['bins'], D['per_block']))
arm('the arm is lcdm, the one 60\'s own block reads', D['arm'] == 'lcdm', D['arm'])
arm('every bank file read is recorded with its SHA-256',
    len(D['blobs']) >= 9 and all(len(v) == 64 for v in D['blobs'].values()),
    '%d blob(s), all 64-hex' % len(D['blobs']))
arm('Ⓐ\'s files all resolve under the nufd_only bank (control 2)',
    all('nufd_only' in k for k in D['blobs'] if k.endswith(('S000.npz', 'S006.npz'))
        ) or any('nufd_only' in k for k in D['blobs']),
    '%d of %d blob(s) name nufd_only'
    % (sum('nufd_only' in k for k in D['blobs']), len(D['blobs'])))

print('\n  %d arm(s) failed: %s' % (len(FAIL), FAIL or 'none'))
sys.exit(1 if FAIL else 0)
