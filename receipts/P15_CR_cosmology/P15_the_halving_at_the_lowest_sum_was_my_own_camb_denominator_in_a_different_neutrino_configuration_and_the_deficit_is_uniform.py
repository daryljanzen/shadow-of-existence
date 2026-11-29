#!/usr/bin/env python3
"""r7921 item 24, and a control that overturns my own banked figure.

COMPUTES: (1) CAMB's continuity at Sigma -> 0 -- max|C(s)-C(0)|/C per bin at s = 1e-4 and 1e-3,
unlensed, on the 555 mask, with the RATIO of the two as the registered discriminator between a
physical response and a configuration step; (2) the Fisher information of the unlensed response
BETWEEN nonzero sums, [C(0.15)-C(0.06)]/0.09 and [C(0.30)-C(0.15)]/0.15, amplitude projected on
the 555 mask; and (3) UNREGISTERED, the same Fisher form at the bank's five sums under CAMB's
DEGENERATE build, which overturns my own banked figure at 0.06.

Pins nothing about the neutrino mass limit and nothing about whether the instrument is right.
The instrument's five informations are 60's, quoted as 60's and not recomputed here.

Reads the two banked records in computations/beyond_the_wall/r7921_cc66_.../ and RE-DERIVES every
relation it pins.  The registered calls are read off the recorded numbers against the bands in
PREDICTION.md, not off either record's own verdict list.
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R21 = [d for d in os.listdir(BW) if d.startswith('r7921_cc66_')][0]

CB = json.load(open(os.path.join(BW, R21, 'continuity_and_between.json')))
DG = json.load(open(os.path.join(BW, R21, 'degenerate_control.json')))

# 60's five instrument informations, quoted as 60's (r7916/r7918, merged at r7919).
INSTR = {'0.06': 1929.5479, '0.15': 3077.2737, '0.30': 3618.4862,
         '0.45': 3733.0388, '0.60': 3710.0490}
SUMS5 = ('0.06', '0.15', '0.30', '0.45', '0.60')

_fail, _ran = [0], [0]


def arm(label, ok, detail=''):
    _ran[0] += 1
    if not ok:
        _fail[0] += 1
    print('  %s %s%s' % ('OK  ' if ok else 'FAIL', label, ('   [%s]' % detail) if detail else ''))


print('r7921 item 24 -- continuity at zero, the between-sums information, and the '
      'configuration that was carrying my 0.06 figure')

# ----------------------------------------------------------------- (A) the controls
print('\nA. the controls both records carry')
arm('the total omega_m is held across all six builds to under 1e-12',
    max(CB['configuration'][k]['omega_m_total'] for k in CB['configuration'])
    - min(CB['configuration'][k]['omega_m_total'] for k in CB['configuration']) < 1e-12)
arm('omega_b and H0 are identical across the builds by exact equality',
    len({CB['configuration'][k]['ombh2'] for k in CB['configuration']}) == 1
    and len({CB['configuration'][k]['H0'] for k in CB['configuration']}) == 1)
arm('the 555 mask is re-derived in both records, 185 per block',
    CB['bins'] == 555 and DG['bins'] == 555
    and CB['per_block'] == {'0': 185, '1': 185, '2': 185})
arm('both records build A at Sigma = 0 from the lensed model and hold it, at the same value',
    abs(CB['amplitude'] - DG['amplitude']) < 1e-12,
    'A = %.6f in both' % CB['amplitude'])
arm('and no arm of this receipt recomputes the instrument: its five figures are quoted as 60\'s',
    set(INSTR) == set(SUMS5))

# --------------------------------------------- (B) the configuration census, the binding reading
print('\nB. which neutrino configuration CAMB builds at each sum -- the binding reading')
cfg = CB['configuration']
arm('at Sigma = 0 CAMB builds ZERO massive species and 3.044 massless',
    cfg['0']['num_nu_massive'] == 0 and abs(cfg['0']['num_nu_massless'] - 3.044) < 1e-3)
arm('at Sigma = 1e-4 it builds ONE massive species -- so the count CHANGES across zero',
    cfg['0.0001']['num_nu_massive'] == 1 and CB['massive_count_changes_at_zero'])
arm('at Sigma = 0.06 it still builds ONE massive eigenstate and 2.0293 MASSLESS species',
    cfg['0.06']['num_nu_massive'] == 1 and cfg['0.06']['nu_mass_eigenstates'] == 1
    and abs(cfg['0.06']['num_nu_massless'] - 2.0293) < 1e-3)
arm('at 0.15 and 0.30 it builds THREE massive in TWO eigenstates and NONE massless',
    all(cfg[k]['num_nu_massive'] == 3 and cfg[k]['nu_mass_eigenstates'] == 2
        and cfg[k]['num_nu_massless'] == 0.0 for k in ('0.15', '0.3')))
arm('so 0.06 is on one side of a configuration boundary and every higher sum on the other',
    cfg['0.06']['nu_mass_eigenstates'] != cfg['0.15']['nu_mass_eigenstates'])
arm('while omega_nu/Sigma is the SAME at 0.06 and above, so the BACKGROUND density is not what '
    'differs -- it is the species decomposition',
    abs(cfg['0.06']['omnuh2'] / 0.06 - cfg['0.15']['omnuh2'] / 0.15) < 1e-6,
    '%.8f vs %.8f' % (cfg['0.06']['omnuh2'] / 0.06, cfg['0.15']['omnuh2'] / 0.15))

# ------------------------------------------------- (C) 24(1): the registration is REFUTED
print('\nC. 24(1) the continuity at zero -- my registration is REFUTED, as a step and not a scaling')
r4 = CB['continuity']['0.0001']['rel_max_all_blocks']
r3 = CB['continuity']['0.001']['rel_max_all_blocks']
arm('max|C(1e-4)-C(0)|/C is 3.139e-03, ABOVE my registered band [1e-7, 1e-3]',
    abs(r4 - 3.139e-3) < 5e-7 and r4 > 1e-3, '%.6e' % r4)
arm('max|C(1e-3)-C(0)|/C is 3.021e-03, also above the registered [1e-6, 3e-3]',
    abs(r3 - 3.021e-3) < 5e-7 and r3 > 3e-3, '%.6e' % r3)
arm('the registered discriminator FAILS: the ratio is 0.9624, not the >= 3 I registered',
    abs(CB['ratio_relative'] - 0.9624) < 5e-5 and CB['ratio_relative'] < 3.0,
    'ratio %.6f' % CB['ratio_relative'])
arm('and the RMS-normalised measure, which needs no small-denominator guard, agrees at 0.9792',
    abs(CB['ratio_rms_normalised'] - 0.9792) < 5e-5 and CB['ratio_rms_normalised'] < 3.0,
    'ratio %.6f' % CB['ratio_rms_normalised'])
arm('a ratio near 1 is a STEP independent of Sigma, which is what the order\'s candidate predicts '
    'and what my registration denied',
    0.5 < CB['ratio_relative'] < 2.0)
arm('the guard is reported rather than hidden: TE drops 97 of its 185 bins on |C0| > 0.1*RMS, '
    'which is why the RMS-normalised measure is carried beside it',
    CB['continuity']['0.0001']['TE']['bins_guarded_out'] == 97)
arm('and the step is not a numerical floor: it is ~3e-3, two orders above the 1e-5 the order '
    'named as the continuous case',
    r4 > 100 * 1e-5)

# ------------------------------------------------------- (D) 24(2): the registration HOLDS
print('\nD. 24(2) the information between nonzero sums -- the registration HOLDS')
Fa = CB['between']['0.06->0.15']['F']
Fb = CB['between']['0.15->0.30']['F']
fz = CB['from_zero_recomputed']
arm('F([C(0.15)-C(0.06)]/0.09) is 3173.37, inside the registered [1500, 8000]',
    abs(Fa - 3173.37) < 5e-3 and 1500 <= Fa <= 8000, '%.2f' % Fa)
arm('F([C(0.30)-C(0.15)]/0.15) is 4510.45, inside the registered [1500, 8000]',
    abs(Fb - 4510.45) < 5e-3 and 1500 <= Fb <= 8000, '%.2f' % Fb)
arm('the two agree within the registered factor of two, at 0.7036',
    0.5 <= Fa / Fb <= 2.0 and abs(Fa / Fb - 0.7036) < 5e-5,
    'ratio %.8f' % (Fa / Fb))
arm('each is within the registered 25 % of the from-zero figure at its own upper sum',
    abs(Fa / fz['0.15'] - 1) <= 0.25 and abs(Fb / fz['0.30'] - 1) <= 0.25,
    '%.4f and %.4f' % (Fa / fz['0.15'], Fb / fz['0.30']))
# the three literals are written INLINE in each comparison, not carried through a tuple:
# a loop variable hides the figure from check_figures_pinned exactly as a dict does.
arm('the from-zero figure at 0.06 is RECOMPUTED in that record, not quoted: 3454.61',
    abs(fz['0.06'] - 3454.61) < 5e-3, '%.6f' % fz['0.06'])
arm('at 0.15 it is 3282.57', abs(fz['0.15'] - 3282.57) < 5e-3, '%.6f' % fz['0.15'])
arm('at 0.30 it is 3869.20', abs(fz['0.30'] - 3869.20) < 5e-3, '%.6f' % fz['0.30'])
# SCOPE, printed and not armed: the three pins above are what make E's degenerate
# comparison like-for-like -- the normal-hierarchy side is reproduced before it is replaced.
print('  SCOPE: the three pins above reproduce the normal-hierarchy side, which is what')
print('         makes the degenerate comparison in E a like-for-like one.')

# ------------------------- (E) the unregistered control: the 0.06 figure was configuration-bound
print('\nE. UNREGISTERED control -- the same Fisher form under CAMB\'s DEGENERATE build')
arm('the degenerate build\'s configuration is UNIFORM across all five sums: one eigenstate, '
    'no massless component',
    len({DG['configurations'][k]['nu_mass_eigenstates'] for k in DG['configurations']}) == 1
    and len({DG['configurations'][k]['num_nu_massless'] for k in DG['configurations']}) == 1)
rows = DG['rows']
arm('at 0.06 the information falls from 3454.61 to 2057.10 -- a ratio of 0.5955',
    abs(rows['0.06']['F_degenerate'] - 2057.10) < 0.01
    and abs(rows['0.06']['ratio'] - 0.59547) < 5e-5,
    'F %.2f, ratio %.5f' % (rows['0.06']['F_degenerate'], rows['0.06']['ratio']))
arm('while the four higher sums are unchanged to better than 1 part in 700',
    all(abs(rows[k]['ratio'] - 1.0) < 0.0015 for k in ('0.15', '0.30', '0.45', '0.60')),
    '%s' % [round(rows[k]['ratio'], 5) for k in ('0.15', '0.30', '0.45', '0.60')])
arm('so the build choice moves ONE of the five figures and leaves the others alone, which is '
    'exactly the sum that sits on the other side of the configuration boundary in B',
    abs(rows['0.06']['ratio'] - 1.0) > 100 * max(abs(rows[k]['ratio'] - 1.0)
                                                 for k in ('0.15', '0.30', '0.45', '0.60')))

# --------------------------------------- (F) the consequence: the halving does not exist
print('\nF. the consequence -- the reported halving at the lowest sum is not a physical effect')
rn = [INSTR[s] / DG['rows'][s]['F_normal_banked'] for s in SUMS5]
rd = [INSTR[s] / DG['rows'][s]['F_degenerate'] for s in SUMS5]
arm('against my banked normal-hierarchy denominators the five ratios spread by 0.3789',
    abs((max(rn) - min(rn)) - 0.3789) < 5e-5, 'spread %.6f' % (max(rn) - min(rn)))
arm('against like-for-like degenerate denominators they spread by 0.0062',
    abs((max(rd) - min(rd)) - 0.0062) < 5e-5, 'spread %.6f' % (max(rd) - min(rd)))
arm('the 0.06 ratio moves from 0.5585 to 0.9380, into line with every other sum',
    abs(rn[0] - 0.5585) < 5e-5 and abs(rd[0] - 0.9380) < 5e-5,
    '%.4f -> %.4f' % (rn[0], rd[0]))
arm('and all five like-for-like ratios lie between 0.932 and 0.939',
    all(0.932 <= x <= 0.939 for x in rd), '%s' % [round(x, 4) for x in rd])
arm('so the instrument\'s deficit is UNIFORM across the band, not a halving at the bottom',
    (max(rd) - min(rd)) < 0.01)
arm('the lowest of the five like-for-like ratios is 0.9321',
    abs(min(rd) - 0.9321) < 5e-5, '%.8f' % min(rd))
arm('and the highest is 0.9383',
    abs(max(rd) - 0.9383) < 5e-5, '%.8f' % max(rd))
arm('and the degenerate build is the like-for-like one, because the bank carries THREE '
    'DEGENERATE species -- which is why the normal-hierarchy denominator was the wrong comparison',
    DG['configurations']['0.06']['num_nu_massive'] == 3)
print('     normal-hierarchy denominators:     %s' % [round(x, 4) for x in rn])
print('     degenerate denominators:           %s' % [round(x, 4) for x in rd])

# ------------------------------------------------------------------ (G) what is not claimed
print('\nG. what is NOT claimed')
print('  - the instrument is not recomputed here. Its five informations are 60\'s (r7916/r7918),')
print('    quoted as 60\'s, and the corrected ratios inherit whatever they carry.')
print('  - no limit. r7888\'s 193.545 meV is untouched and nothing here reads a limit.')
print('  - 24(1) establishes a STEP at zero and says nothing about its size in information terms;')
print('    the step is in the spectra, and whether it matters for a Fisher difference from zero')
print('    is a separate measurement nobody has made.')
print('  - 24(2) cannot speak to the zero-node candidate at all, as the registration said in')
print('    advance: it never uses the zero node. It is reported as its own result only.')
print('  - E and F are UNREGISTERED. They are a control on my own banked numbers, prompted by')
print('    the configuration read 24(1) required, and the configuration census they rest on is a')
print('    determinate fact about which species a run built rather than a prediction.')
print('  - which of the two builds the CORPUS should standardise on is 69\'s to rule, not mine.')
print('    I report that they differ at one sum and why, and that the bank is degenerate.')

print('\n%d arms, %d failed' % (_ran[0], _fail[0]))
assert _fail[0] == 0, '%d arm(s) failed' % _fail[0]
print('receipt green')
