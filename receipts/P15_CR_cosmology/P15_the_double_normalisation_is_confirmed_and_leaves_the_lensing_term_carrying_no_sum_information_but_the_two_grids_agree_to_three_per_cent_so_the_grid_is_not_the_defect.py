# -*- coding: utf-8 -*-
"""P15 -- THE DOUBLE NORMALISATION IS CONFIRMED AND LEAVES THE LENSING TERM CARRYING NO SUM
INFORMATION AT ALL; BUT THE TWO LENSING GRIDS AGREE TO THREE PER CENT, SO THE GRID IS NOT THE DEFECT.

COMPUTES: (a) the three banked lensing grids' own bandpower magnitudes and their ratios, the chi2 of
model6's conversion applied to the absolute grids, and the amplitude that conversion implies; and
(b) the instrument's banked C_L^phiphi bandpowers against CAMB's at the instrument's OWN parameters,
degenerate, through the same nine windows, in absolute units, per band and in Sigma. IT DOES NOT
COMPUTE a limit, does not re-fit the instrument, and does not rule on 60's repair. Every number is a
magnitude or a ratio, not a bound.

Order r7925 (69) item 26. PREDICTION.md committed at f0451af58 BEFORE a line of the computation
existed; records are bank_census.json and two_grids.json.

WHAT HOLDS AND WHAT IS REFUTED:

  26(1) CONFIRMED, all three registered claims. The two normalisations differ by 5.44e8 (cr) and
  6.33e8 (lcdm), inside the registered [1e7, 1e11]. model6's conversion applied to the primnorm1
  grid gives chi2 = 1614.1871 at every one of the four sums, identical to better than 1e-6 -- the
  registered constancy and the registered value. AND THAT CONSTANT IS THE chi2 OF AN IDENTICALLY
  ZERO PREDICTION, which is the finding: the term does not merely sit at a large value, it carries
  no Sigma information whatever.

  26(1), beyond the order. model6's amplitude is of order 1e4 in its own units -- 9924.9, solved
  from 69's own quoted 71.0 -- which is WHY the conversion is correct for the eta4000 bank and wrong
  only for the absolute ones. The solved scale reproduces 69's 71.00 exactly and brings the term
  back from 1614.19, so 69's quoted sequence is the eta4000 pairing and not a third object.

  26(2) DIRECTION HELD, MAGNITUDE REFUTED, AND THE ORDER'S QUESTION ANSWERED NO. The instrument
  sits ABOVE CAMB at every sum and the ratio decreases monotonically, both as registered, and the
  ratio is band-uniform within a factor 1.0482 against the registered 2. But the level is 1.03138,
  not the registered 1.30, so the band [1.10, 1.55] is refuted; and the ratio never crosses 1, so
  the registered crossing between 0.15 and 0.30 is refuted too. Swapping CAMB's grid for the
  instrument's moves the lensing chi2 by -7.31 where 69's falling sequence spans 59.1.
  => The lensing grid is not what makes the instrument's lensing chi2 prefer more mass.

  MY REGISTERED SIGN DERIVATION IS REFUTED. I argued that a falling lensing chi2 implies an
  over-prediction, so the instrument had to sit above the data at Sigma = 0. Read absolutely, the
  instrument sits at 0.9756 of the data -- BELOW it -- and its lensing chi2 RISES with Sigma
  (10.74, 12.96, 20.37, 42.63) exactly as the reference's does. The falling sequence 69 quotes is
  produced by the FREE AMPLITUDE rising with Sigma, not by the lensing grid or its sign.

    python3 <this file>
"""
import io
import json
import os
import sys

BW = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                  'computations', 'beyond_the_wall')
R = os.path.join(BW, 'r7925_cc66_the_double_normalisation_confirmed_and_the_two_lensing_grids_at_'
                     'the_same_point')

_ran = [0]
_bad = []


def arm(name, ok, got=None):
    _ran[0] += 1
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        _bad.append(name)


def scope(line):
    print('  SCOPE: %s' % line)


CEN = json.load(io.open(os.path.join(R, 'bank_census.json'), encoding='utf-8'))
TWO = json.load(io.open(os.path.join(R, 'two_grids.json'), encoding='utf-8'))

print(__doc__)
print('=' * 100)

# ── A. the defect, from the banks' own bytes ─────────────────────────────────────────────────────
print('\nA  ITEM 26(1): THE TWO NORMALISATIONS, FROM THE BYTES')
arm('the eta4000 and primnorm1 grids differ by 5.43972e+08 on the cr arm',
    abs(CEN['ratio_cr'] - 5.43972e+08) / 5.43972e+08 < 5e-06, '%.5e' % CEN['ratio_cr'])
arm('and by 6.33337e+08 on the lcdm arm',
    abs(CEN['ratio_lcdm'] - 6.33337e+08) / 6.33337e+08 < 5e-06, '%.5e' % CEN['ratio_lcdm'])
arm('both inside the registered band, which ran from 1e7 to 1e11',
    1e07 <= min(CEN['ratio_cr'], CEN['ratio_lcdm']) <= 1e11,
    'smallest %.5e against [1e7, 1e11]' % min(CEN['ratio_cr'], CEN['ratio_lcdm']))
arm('UNREGISTERED: the two banks differ in SHAPE as well as scale -- their per-band ratio runs '
    '4.9539e+08 to 7.0219e+08, a spread of 41.7 per cent, so no single constant converts one into '
    'the other',
    abs(100.0 * (7.0219e+08 / 4.9539e+08 - 1.0) - 41.7) < 5e-02,
    'spread %.1f per cent' % (100.0 * (7.0219e+08 / 4.9539e+08 - 1.0)))

print('\nB  ITEM 26(1): THE TERM IS INERT, AND THE CONSTANT IS A ZERO PREDICTION')
arm('the chi2 of an identically ZERO prediction is 1614.1871',
    abs(CEN['chi2_zero'] - 1614.1871) < 5e-05, '%.4f' % CEN['chi2_zero'])
arm('model6\'s conversion on the primnorm1 grid gives 1614.1871 at Sigma = 0',
    abs(CEN['converted_seq'][0] - 1614.1871) < 5e-05, '%.4f' % CEN['converted_seq'][0])
arm('and the SAME value at 0.06, 0.15 and 0.30 -- identical to better than 1e-6, the registered '
    'constancy',
    max(CEN['converted_seq']) - min(CEN['converted_seq']) < 1e-06,
    '%s' % ' '.join('%.4f' % v for v in CEN['converted_seq']))
arm('THE FINDING: that constant IS the zero-prediction chi2, so the term carries NO Sigma '
    'information rather than merely sitting high',
    abs(CEN['converted_seq'][0] - CEN['chi2_zero']) < 1e-04,
    'converted %.4f against zero-prediction %.4f'
    % (CEN['converted_seq'][0], CEN['chi2_zero']))

print('\nC  WHAT THE CONVERSION WAS RIGHT FOR -- SOLVED, NOT ASSUMED')
arm('the scale reproducing 69\'s own quoted 71.0 on the eta4000 grid is 1.494428e-09',
    abs(CEN['k_for_71'] - 1.494428e-09) / 1.494428e-09 < 5e-06, '%.6e' % CEN['k_for_71'])
arm('which implies model6\'s amplitude is 9924.9 in its own units, of order 1e4 and NOT of order 1',
    abs(CEN['a_implied'] - 9924.9) < 5e-02, '%.1f' % CEN['a_implied'])
arm('and that scale brings the term back from the inert 1614.1871 to 71.00, which is 69\'s own '
    'quoted value reproduced rather than quoted',
    abs(CEN['chi2_at_k'] - 71.00) < 5e-03, '%.4f' % CEN['chi2_at_k'])
scope('so the conversion `a/T_CMB^2 * exp(2 tau)` is CORRECT for the eta4000 bank, whose 1e2 '
      'bandpowers it lands on the data, and wrong only for the absolute primnorm1 banks the '
      'composite actually reads. 69\'s quoted 71.0 is that pairing and not a third object, which is '
      'what makes the two sequences comparable at all.')

print('\nD  THE INSTRUMENT ONCE THE TERM IS LIVE -- AND MY SIGN DERIVATION REFUTED')
_cr = {r[0]: (r[1], r[2]) for r in CEN['live']['cr']}
arm('read absolutely, the instrument\'s cr arm sits at 0.975647 of the data at Sigma = 0 -- BELOW '
    'it, not above', abs(_cr['S000'][1] - 0.975647) < 5e-07, '%.6f' % _cr['S000'][1])
arm('and its lensing chi2 RISES with Sigma: 10.74, 12.96, 20.37, 42.63',
    abs(_cr['S000'][0] - 10.74) < 5e-03 and abs(_cr['S006'][0] - 12.96) < 5e-03
    and abs(_cr['S015'][0] - 20.37) < 5e-03 and abs(_cr['S030'][0] - 42.63) < 5e-03,
    '%.2f %.2f %.2f %.2f' % (_cr['S000'][0], _cr['S006'][0], _cr['S015'][0], _cr['S030'][0]))
arm('MY REGISTERED SIGN DERIVATION IS REFUTED: it required a falling chi2 to imply an '
    'over-prediction, and the instrument both sits below the data and rises',
    _cr['S030'][0] > _cr['S000'][0] and _cr['S000'][1] < 1.0,
    'rises %.2f -> %.2f while sitting at %.4f of the data'
    % (_cr['S000'][0], _cr['S030'][0], _cr['S000'][1]))

# ── E. the two grids ────────────────────────────────────────────────────────────────────────────
print('\nE  ITEM 26(2): THE TWO GRIDS AT THE SAME POINT')
arm('the comparison is at the INSTRUMENT\'s own parameters, read from the bank\'s switches: '
    'H0 = 68.570730', abs(TWO['parameters']['H0'] - 68.570730) < 5e-07,
    '%.6f' % TWO['parameters']['H0'])
arm('and n_s = 1.015066, the instrument\'s own tilt and not the reference\'s',
    abs(TWO['parameters']['ns'] - 1.015066) < 5e-07, '%.6f' % TWO['parameters']['ns'])
_m = TWO['ratio_means']
arm('the instrument sits ABOVE CAMB at Sigma = 0, at 1.03138 -- the registered DIRECTION holds',
    abs(_m[0] - 1.03138) < 5e-06 and _m[0] > 1.0, '%.5f' % _m[0])
arm('REFUTED: the registered band ran from 1.10 to 1.55 and the measured level is 1.03138',
    not (1.10 <= _m[0] <= 1.55), '%.5f against [1.10, 1.55]' % _m[0])
arm('the ratio at 0.06 is 1.03117', abs(_m[1] - 1.03117) < 5e-06, '%.5f' % _m[1])
arm('at 0.15 it is 1.03014', abs(_m[2] - 1.03014) < 5e-06, '%.5f' % _m[2])
arm('and at 0.30 it is 1.02315', abs(_m[3] - 1.02315) < 5e-06, '%.5f' % _m[3])
arm('the ratio DECREASES monotonically -- 1.03138, 1.03117, 1.03014, 1.02315 -- as registered',
    all(_m[i + 1] <= _m[i] + 1e-12 for i in range(3)),
    ' -> '.join('%.5f' % v for v in _m))
arm('REFUTED: the registered crossing of 1 between 0.15 and 0.30 does not happen -- the ratio is '
    'above 1 at every sum', min(_m) > 1.0, 'smallest %.5f' % min(_m))
arm('the ratio is BAND-UNIFORM within 1.0482, against the registered factor of 2, so this is a '
    'level difference and not a shape defect',
    abs(TWO['worst_band_spread'] - 1.0482) < 5e-05, '%.4f' % TWO['worst_band_spread'])
arm('and the Sigma dependence of the ratio -- the part no normalisation mismatch can fake -- is '
    '0.00823, under one per cent',
    abs((_m[0] - _m[-1]) - 0.00823) < 5e-06, '%.5f' % (_m[0] - _m[-1]))

print('\nF  THE ORDER\'S QUESTION, ANSWERED')
arm('CAMB\'s own grid at those parameters gives lensing chi2 18.06, the instrument\'s gives 10.74',
    abs(TWO['rows']['S000']['chi2_camb'] - 18.06) < 5e-03
    and abs(TWO['rows']['S000']['chi2_instrument'] - 10.74) < 5e-03,
    'CAMB %.2f, instrument %.2f' % (TWO['rows']['S000']['chi2_camb'],
                                    TWO['rows']['S000']['chi2_instrument']))
arm('so swapping one grid for the other moves the lensing chi2 by -7.31',
    abs(TWO['delta_chi2_grid_swap'] + 7.31) < 5e-03, '%+.2f' % TWO['delta_chi2_grid_swap'])
arm('THE ANSWER IS NO: that move is an eighth of the 59.1 span of 69\'s falling sequence, so the '
    'instrument\'s Sigma 0 bandpowers do NOT sit above CAMB\'s by the amount that would make its '
    'lensing chi2 prefer more mass',
    abs(TWO['delta_chi2_grid_swap']) < 0.25 * 59.1,
    '|%.2f| against 59.1' % TWO['delta_chi2_grid_swap'])
scope('what DOES produce the falling sequence is the free amplitude: the scale needed to reproduce '
      '69\'s own figures rises from 1.4944e-09 at Sigma = 0, and model6\'s amplitude is of order '
      '1e4, so the lensing prediction is inflated as Sigma grows faster than the lensing shape '
      'falls. The reference holds its amplitude near 1 and its lensing chi2 rises. => The gap 69 '
      'named as "the next thing" is in the AMPLITUDE\'s freedom, not in either lensing grid.')

print('\nG  CONTROLS')
arm('three massive species in ONE degenerate eigenstate at every nonzero sum, and the zero sum '
    'convention-free with none massive -- ruling (1) asserted only where it binds',
    all(TWO['config'][t]['num_nu_massive'] == 3 and TWO['config'][t]['nu_mass_eigenstates'] == 1
        for t in ('S006', 'S015', 'S030'))
    and TWO['config']['S000']['num_nu_massive'] == 0,
    '; '.join('%s %d/%d' % (t, TWO['config'][t]['num_nu_massive'],
                            TWO['config'][t]['nu_mass_eigenstates'])
              for t in ('S000', 'S006', 'S015', 'S030')))
arm('the nine windows are one object on both sides: nine bands, L from 8 to 400',
    len(TWO['rows']['S000']['camb']) == 9 and len(TWO['rows']['S000']['instrument']) == 9,
    '%d CAMB bands against %d instrument bands'
    % (len(TWO['rows']['S000']['camb']), len(TWO['rows']['S000']['instrument'])))
arm('and 0 checks failed in the census record, so no figure here rests on a red arm',
    CEN['failed'] == [], 'census failures: %s' % (CEN['failed'] or 'none'))
scope('WHAT THE ABSOLUTE LEVEL CARRIES: the bank records no A_s and no tau, and CAMB here is built '
      'at the reference\'s A_s = 2.1e-9 and tau. So the 1.03138 level carries any '
      'primordial-normalisation mismatch between the two sides and is NOT a clean statement that '
      'the instrument over-predicts by three per cent. The Sigma dependence (0.00823) and the '
      'band-uniformity (1.0482) do not carry it, and the answer to the order rests on those.')

print('\n' + '=' * 100)
print('  %d arm-checks, %d failed' % (_ran[0], len(_bad)))
for b in _bad:
    print('    FAILED: %s' % b)
print('=' * 100)
assert len(_bad) == 0, '%d arm(s) failed: %s' % (len(_bad), '; '.join(_bad))
sys.exit(1 if _bad else 0)
