# -*- coding: utf-8 -*-
"""THE HELIUM STATES CLOSE CAMB'S TOTAL ONLY WITH THE TWO CHANNELS RECFAST CARRIES BESIDE THE
PRESCRIBED ONE, AND THE NINTH PART'S WINDOW NEVER REACHES THE EPOCH.

COMPUTES: nothing.  Every figure below is READ from
`computations/beyond_the_wall/r7997_cc66_*/helium.json` and `helium_for_sixty.npz`, which
`helium.py` wrote, and each is pinned by a COMPARISON against the value this file names.  The
computation is not re-run here and no number is re-derived.

WHAT THE SENTENCE IN THE TITLE RESTS ON.  `r7997` (69) item (56) (1) asked for helium's two
ionisation states at 60's shared point over 1500 <= z <= 8000, for 60's ninth recombination part
(`HEEVOLVE`), to be read where CAMB exposes them and reproduced where it does not -- He III -> He II
by Saha, He II -> He I evolved with `RECFAST_fudge_He` -- with the sum checked against CAMB's own
`x_e` to 1e-06.  CAMB 2.0.4 exposes the total and nothing split by state, so the whole chain is a
reproduction, and the sum check is the only place the instrument can contradict it.

  * The prescribed singlet-only chain misses CAMB's total by `1.666e-02` relative at worst.
  * Adding the H continuum opacity on the He I 2^1P line takes that to `6.957e-03`.
  * Adding the 2^3P triplet takes it to `1.166e-03`, which is 93.0 per cent of the singlet-only
    miss accounted for by the two channels CAMB's own RECFAST carries beside the prescribed one.
  * So the 1e-06 bar is REFUTED, and the refutation is the finding: a ninth part built on the
    prescribed chain alone would differ from the instrument's own helium by a part in sixty.

AND THE WINDOW IS THE OTHER HALF OF IT.  The evolved and Saha He II differ by more than 1e-03 only
over `1746 <= z <= 2775`.  The epoch sits at z ~ 1090, which is 656 in z BELOW the lower edge, and
nothing of the window lies above z = 3000.  That is 60's "helium never reaches the epoch", measured:
the ninth part cannot be validated by the epoch, and this bank is what it can be validated by.

SCOPE -- what this receipt does NOT compute, and what it does not claim.
  * It does not claim the reproduction IS CAMB's chain.  The residual `1.166e-03` is smooth through
    the transition and is NOT attributed here; the matter temperature was carried and moves it by
    nothing (`6.445e-07` departure at z = 2000, which is `(54)`'s own figure), so what is left lives
    in RECFAST's own integrator, its 2046-point grid and any detail of the channel set this
    reproduction approximates.  Naming it would need CAMB's internals, not its interface.
  * It does not compute the ninth part's effect on any spectrum, on `k_D`, or on the damping
    residual 60 reported.  It hands over states; the validation is 60's.
  * It says nothing about the second fit of the repaired limit, which is item (56) (2) and carries
    its own arms in its own receipt section.
  * The two REFUTED reads are recorded as refuted with what was measured instead, not restated as
    if they had held.

rc=0 green, rc=1 red.
"""
import glob
import io
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7997 = glob.glob(os.path.join(BW, 'r7997_cc66_*'))
_bad = []
_ran = []


def arm(name, ok, got=None):
    #: COUNT THE ARMS THAT RAN; DO NOT TYPE THE NUMBER.  A typed count goes stale the moment an arm
    #: is added beside it, which is the same shape as a receipt pinning a figure it does not measure.
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    _ran.append(name)
    if not ok:
        _bad.append(name)
    return bool(ok)




print(__doc__)
print('=' * 104)

arm('A1 the pass directory is present exactly once', len(R7997) == 1, '%d' % len(R7997))
if len(R7997) != 1:
    raise SystemExit(1)
D = R7997[0]
JS = os.path.join(D, 'helium.json')
NPZ = os.path.join(D, 'helium_for_sixty.npz')
arm('A2 the record and the bank for 60 are both there',
    os.path.isfile(JS) and os.path.isfile(NPZ))
if _bad:
    raise SystemExit(1)
REC = json.load(io.open(JS, encoding='utf-8'))

# -- the point and the interface, which are inputs and are pinned as inputs -------------------
P = REC['point']
arm('B1 the states were built at 60`s shared zero-mass point, parameter by parameter',
    math.isclose(P['H0'], 68.0372665001669, rel_tol=1e-12, abs_tol=1e-12) and math.isclose(P['ombh2'], 0.022206733902436996, rel_tol=1e-12, abs_tol=1e-12)
    and math.isclose(P['Om'], 0.30267205000051683, rel_tol=1e-12, abs_tol=1e-12) and math.isclose(P['Y_He'], 0.245585254151, rel_tol=1e-12, abs_tol=1e-12)
    and math.isclose(P['N_eff'], 3.044, rel_tol=1e-12, abs_tol=1e-12) and math.isclose(P['T_CMB'], 2.7255, rel_tol=1e-12, abs_tol=1e-12),
    'H0 %.10f, ombh2 %.12f, Y_He %.12f' % (P['H0'], P['ombh2'], P['Y_He']))
IN = REC['inputs']
arm('B2 CAMB exposes the TOTAL electron fraction and no split by state, which is why the chain is '
    'a reproduction', 'x_e' in IN['background_names']
    and not any('He' in n for n in IN['background_names']),
    '%d name(s), none of them helium: %s' % (len(IN['background_names']),
                                             ', '.join(IN['background_names'])))
arm('B3 the helium fraction and the correction the chain used are the ones `(53)` and `(55)` read',
    math.isclose(IN['f_He'], 0.0819682487, rel_tol=1e-09, abs_tol=1e-09) and math.isclose(IN['RECFAST_fudge_He'], 0.8472367977, rel_tol=1e-12, abs_tol=1e-12)
    and math.isclose(IN['mass_ratio_He_H'], 3.971425883512839, rel_tol=1e-12, abs_tol=1e-12),
    'f_He %.10f, fudge_He %.10f, mass ratio %.12f'
    % (IN['f_He'], IN['RECFAST_fudge_He'], IN['mass_ratio_He_H']))

# -- the sum check, refuted at its registered bar, and its decomposition ----------------------
SC, CS = REC['sum_check'], REC['channel_sets']
arm('C1 the registered 1e-06 bar is REFUTED, and the record says so rather than widening it: the '
    'worst miss is 1.166e-03 relative at z = 1953',
    math.isclose(SC['worst_rel'], 1.165759100342001e-03, rel_tol=1e-09, abs_tol=1e-09) and SC['worst_rel'] > SC['bar']
    and math.isclose(SC['worst_at_z'], 1953.0, rel_tol=1e-12, abs_tol=1e-12),
    '%.6e at z = %.0f against a bar of %.0e' % (SC['worst_rel'], SC['worst_at_z'], SC['bar']))
arm('C2 and the decomposition is the finding: singlet 1.666e-02, plus the H continuum opacity '
    '6.957e-03, plus the 2^3P triplet 1.166e-03',
    math.isclose(CS['singlet']['worst_rel'], 1.6660251138950866e-02, rel_tol=1e-09, abs_tol=1e-09)
    and math.isclose(CS['continuum']['worst_rel'], 6.956842849117795e-03, rel_tol=1e-09, abs_tol=1e-09)
    and math.isclose(CS['full']['worst_rel'], 1.165759100342001e-03, rel_tol=1e-09, abs_tol=1e-09),
    '%.6e -> %.6e -> %.6e' % (CS['singlet']['worst_rel'], CS['continuum']['worst_rel'],
                              CS['full']['worst_rel']))
_share = 1.0 - CS['full']['worst_rel'] / CS['singlet']['worst_rel']
arm('C3 so 93.0 per cent of the prescribed chain`s miss is the two channels RECFAST carries beside '
    'it -- which is what the ninth part has to carry too',
    math.isclose(_share, 0.930027, rel_tol=1e-05, abs_tol=1e-05)
    and math.isclose(100.0 * _share, 93.00275, rel_tol=1e-06, abs_tol=1e-06),
    '%.4f of the singlet-only miss' % _share)

# -- the two transitions, and the one registered read that failed at its edge -----------------
T, H3 = REC['transitions'], REC['he3_thousandth']
arm('D1 the He III -> He II transition sits at z = 5898.9721, inside the registered 5500-7000',
    math.isclose(T['he3_to_he2_z'], 5898.972072782814, rel_tol=1e-09, abs_tol=1e-09)
    and 5500.0 <= T['he3_to_he2_z'] <= 7000.0, '%.4f' % T['he3_to_he2_z'])
arm('D2 the He II -> He I transition sits at z = 2019.590 on the evolved chain, inside the '
    'registered 1800-2600',
    math.isclose(T['he2_to_he1_z'], 2019.590094909957, rel_tol=1e-09, abs_tol=1e-09)
    and 1800.0 <= T['he2_to_he1_z'] <= 2600.0, '%.3f' % T['he2_to_he1_z'])
arm('D3 the registered "He III below a thousandth at z <= 5000" is REFUTED at its own edge: the '
    'crossing is z = 4985.26, so at 5000 it is still 1.1415e-03',
    math.isclose(H3['z_at_1e_3'], 4985.259706761564, rel_tol=1e-09, abs_tol=1e-09)
    and math.isclose(H3['f3_at_5000'], 1.1415426662842486e-03, rel_tol=1e-09, abs_tol=1e-09)
    and H3['f3_at_5000'] > 1e-3,
    'through 1e-03 at z = %.2f; f3(5000) = %.6e' % (H3['z_at_1e_3'], H3['f3_at_5000']))

# -- the lag, which is 60's "too early" measured ----------------------------------------------
S = REC['saha']
arm('E1 the evolved chain lags Saha everywhere, with no negative excursion beyond rounding',
    S['lag_min'] >= -1e-09, 'min %+.4e' % S['lag_min'])
arm('E2 and the lag reaches 0.7425 of helium at z = 2302, far above the registered 0.02',
    math.isclose(S['lag_max'], 0.7424588242712442, rel_tol=1e-09, abs_tol=1e-09) and math.isclose(S['lag_max_at_z'], 2302.0, rel_tol=1e-12, abs_tol=1e-12)
    and S['lag_max'] >= 0.02, '%.4f at z = %.0f' % (S['lag_max'], S['lag_max_at_z']))
arm('E3 Saha`s own midpoint is z = 2489.982, which is 470.39 HIGHER in z than the evolved one -- '
    '60`s "He II recombining too early under Saha", in z',
    math.isclose(S['midpoint_z'], 2489.982413093798, rel_tol=1e-09, abs_tol=1e-09)
    and math.isclose(S['earlier_by_z'], 470.3923181838411, rel_tol=1e-09, abs_tol=1e-09),
    '%.3f, higher by %.2f' % (S['midpoint_z'], S['earlier_by_z']))

# -- the fudge, and the window ------------------------------------------------------------------
F, W = REC['fudge'], REC['ninth_part_window']
arm('F1 the helium fudge moves the He II midpoint by 59.68 in z when it is replaced by one, inside '
    'the registered 1-200 bracket',
    math.isclose(F['moved_in_z'], 59.67977124754157, rel_tol=1e-09, abs_tol=1e-09) and 1.0 < F['moved_in_z'] < 200.0,
    '%.4f -> %.4f, moved %.4f' % (F['midpoint_at_read'], F['midpoint_at_one'], F['moved_in_z']))
arm('G1 the ninth part`s window is 1746 <= z <= 2775 and none of it lies above z = 3000',
    math.isclose(W['z_lo'], 1746.0, rel_tol=1e-12, abs_tol=1e-12) and math.isclose(W['z_hi'], 2775.0, rel_tol=1e-12, abs_tol=1e-12)
    and math.isclose(W['share_above_3000'], 0.0, rel_tol=1e-12, abs_tol=1e-12),
    '[%.0f, %.0f], share above 3000 = %.4f' % (W['z_lo'], W['z_hi'], W['share_above_3000']))
arm('G2 and the epoch sits 656 in z BELOW its lower edge, so the epoch cannot validate the part',
    math.isclose(W['epoch_below_by_z'], 656.0, rel_tol=1e-12, abs_tol=1e-12), '%.0f in z' % W['epoch_below_by_z'])

# -- the cross-checks that do not go through the reproduction at all --------------------------
X = REC['cross_checks']
arm('H1 CAMB`s own total sits at exactly 1 + f_He where helium is singly ionised and hydrogen is '
    'not yet recombining', math.isclose(X['xe_at_4000'], X['one_plus_fHe'], rel_tol=1e-12, abs_tol=1e-12),
    '%.10f against %.10f' % (X['xe_at_4000'], X['one_plus_fHe']))
arm('H2 and it is within 9.4e-07 of 1 + 2 f_He at z = 8000, so the He III stage is complete there',
    abs(X['xe_at_8000'] / X['one_plus_two_fHe'] - 1.0) < 1e-05,
    '%.10f against %.10f, %.3e relative'
    % (X['xe_at_8000'], X['one_plus_two_fHe'],
       abs(X['xe_at_8000'] / X['one_plus_two_fHe'] - 1.0)))
arm('H3 the matter temperature the chain carried departs from the radiation temperature by '
    '6.445e-07 at z = 2000, which is the same object `(54)` measured at 6.036e-07 at z = 1600',
    math.isclose(X['Tm_departure_at_2000'], 6.445435490887164e-07, rel_tol=1e-06, abs_tol=1e-06)
    and 0.0 < X['Tm_departure_at_2000'] < 1e-05,
    '%.6e' % X['Tm_departure_at_2000'])

# -- the bank 60 is handed, read from the file itself -------------------------------------------
with np.load(NPZ, allow_pickle=True) as Z:
    keys = sorted(Z.files)
    z = np.asarray(Z['z'], float)
    xH = np.asarray(Z['x_H'], float)
    x2 = np.asarray(Z['x_HeII'], float)
    x3 = np.asarray(Z['x_HeIII'], float)
    xe = np.asarray(Z['x_e'], float)
    xec = np.asarray(Z['x_e_camb'], float)
arm('I1 the bank covers 1500 <= z <= 8000 on a unit grid, 6501 points, descending',
    len(z) == 6501 and math.isclose(z[0], 8000.0, rel_tol=1e-12, abs_tol=1e-12) and math.isclose(z[-1], 1500.0, rel_tol=1e-12, abs_tol=1e-12)
    and bool(np.all(np.diff(z) < 0)), '%d point(s), %.0f down to %.0f' % (len(z), z[0], z[-1]))
arm('I2 it carries both states separably, with hydrogen and both totals beside them',
    {'z', 'x_H', 'x_HeII', 'x_HeIII', 'x_e', 'x_e_camb', 'T_m', 'x_HeII_saha',
     'x_HeII_singlet'} <= set(keys), ', '.join(keys))
_sum = xH + x2 + 2.0 * x3
arm('I3 and the banked total IS the banked states, electron for electron, with the second stage '
    'counted twice -- so the file cannot disagree with itself',
    float(np.max(np.abs(_sum - xe))) < 1e-12,
    'worst %.3e' % float(np.max(np.abs(_sum - xe))))
arm('I4 the banked miss against CAMB`s own column reproduces the figure the record reports',
    math.isclose(float(np.max(np.abs(xe / xec - 1.0))), REC['sum_check']['worst_rel'], rel_tol=1e-09, abs_tol=1e-09),
    '%.6e' % float(np.max(np.abs(xe / xec - 1.0))))
arm('I5 the states are bounded as states must be: 0 <= x_HeII, x_HeIII and their sum never exceeds '
    'f_He by more than rounding',
    bool(np.all(x2 >= -1e-15) and np.all(x3 >= -1e-15)
         and np.max(x2 + x3) <= IN['f_He'] * (1.0 + 1e-09)),
    'max (x_HeII + x_HeIII) = %.10f against f_He = %.10f' % (np.max(x2 + x3), IN['f_He']))

# -- FAILABILITY: perturb the record, watch a pin go red, restore it byte for byte ------------
_raw = io.open(JS, 'rb').read()
_n = len(_raw)
_d = json.loads(_raw.decode('utf-8'))
_d['sum_check']['worst_rel'] = 1e-09
io.open(JS, 'w', encoding='utf-8').write(json.dumps(_d, indent=1, sort_keys=True,
                                                    ensure_ascii=False, default=float))
_moved = json.load(io.open(JS, encoding='utf-8'))
_pin_bites = not math.isclose(_moved['sum_check']['worst_rel'], 1.165759100342001e-03, rel_tol=1e-09, abs_tol=1e-09)
io.open(JS, 'wb').write(_raw)
_back = io.open(JS, 'rb').read()
arm('Z1 the pins are FAILABLE: moving the record`s worst miss breaks C1, and the record is restored '
    'byte for byte afterwards',
    _pin_bites and len(_back) == _n and _back == _raw,
    'pin bit, %d bytes restored identically' % len(_back))

print('\n  %d arm(s) ran, %d failed' % (len(_ran), len(_bad)))
assert len(_bad) == 0, _bad
