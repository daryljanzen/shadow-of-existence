# -*- coding: utf-8 -*-
"""THE SECOND FITTER LANDS ON THE REPAIRED LIMIT TO A PART IN FIVE MILLION, AND THE CMB HALF CARRIES
MORE THAN THE WHOLE MOVE.

COMPUTES: nothing.  Every figure is READ from `computations/beyond_the_wall/r7997_cc66_*/
second_fit*.json`, which `second_fit.py` wrote on three legs, and from 60's own
`r7996_60_*/limit_of_record.json`, and each is pinned by a COMPARISON against the value named here.
No crossing, no width and no split is re-derived by this file.

WHAT `r7879` ASKED FOR AND WHAT THIS IS.  `r7879` requires the limit on BOTH fitters; 60's is
`r7884`'s `limits_nuhier.main()` and this is the second.  The ASSEMBLY is 60's own `assemble()` with
the four bank directories re-pointed, so the points are the points 60's leg read; the per-node fit
is `envelope_closed._fit`, so the minimiser is shared and cannot be a second implementation that
disagrees quietly.  The cross-seeding schedule, its convergence rule, the profile reader, the
curvature and the split are this seat's own.

  * On the repaired banks the second fitter reads `213.48087717` meV against 60's `213.48083061`,
    which is `2.2e-07` relative -- a part in five million -- at the same `Sigma_min = 0.150` eV.
  * The split is re-measured here rather than carried: the CMB half moves the crossing by
    `+80.01` meV and the lensing half by `-8.95`, against a whole move of `+71.06`.  So the CMB half
    carries `112.6` per cent of it and the lensing half pulls the other way.
  * The profile's curvature at the minimum is positive and finite, and the width it implies is
    `0.0520` eV -- three times 60's marginalised `0.016923` eV.  The registered 25-per-cent bar
    against that width is REFUTED, and the refutation is the convention 60 itself flagged: the ratio
    measured here, `0.3255`, reproduces 60's own `0.3417` to `4.7` per cent.

SCOPE -- what this receipt does NOT compute.
  * It does not re-solve one spectrum.  Both fitters read the same committed banks; what is
    independent is the driving and the reading, not the physics underneath.
  * It does not form a limit of record, revise one, or carry the `93.14`/`92.985` axis question.
  * It says nothing about helium's ionisation states, which are item (56) (1) and have their own
    receipt.
  * The Fisher width is 60's and is read, never re-derived; this file pins the RATIO it reports and
    does not claim which convention is right.

rc=0 green, rc=1 red.
"""
import glob
import io
import json
import math
import os

_bad = []
_ran = []


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    _ran.append(name)
    if not ok:
        _bad.append(name)
    return bool(ok)




def rel(a, b):
    """⛭ a TRUE relative difference.  This receipt first held the per-cent bars with an
    absolute-floored helper -- `abs(a - b) <= tol * max(1.0, abs(b))` -- which is right for pinning a
    figure and WRONG for a per-cent bar on a quantity below one: 0.052 against 0.0169 is inside a
    0.25 tolerance floored at 1.0 and a factor of three apart, so the arm PASSED where the read had
    in fact been refuted.  The registered bar on the curvature is a per-cent bar, so it is measured
    here; the figure pins are `math.isclose`, whose literal the corpus`s own figure gate can read."""
    return abs(float(a) / float(b) - 1.0)


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
D = glob.glob(os.path.join(BW, 'r7997_cc66_*'))
S60 = glob.glob(os.path.join(BW, 'r7996_60_*'))

print(__doc__)
print('=' * 104)
arm('A1 both pass directories are present exactly once', len(D) == 1 and len(S60) == 1,
    '%d and %d' % (len(D), len(S60)))
if _bad:
    raise SystemExit(1)
D, S60 = D[0], S60[0]
LEGS = {}
for leg, fn in (('repaired', 'second_fit.json'), ('control', 'second_fit_control.json'),
                ('lensonly', 'second_fit_lensonly.json')):
    p = os.path.join(D, fn)
    arm('A2.%s the %s leg`s record is there' % (leg, leg), os.path.isfile(p), fn)
    if os.path.isfile(p):
        LEGS[leg] = json.load(io.open(p, encoding='utf-8'))
if _bad:
    raise SystemExit(1)
SIXTY = json.load(io.open(os.path.join(S60, 'limit_of_record.json'), encoding='utf-8'))

arm('A3 all three legs finished rather than being read mid-flight',
    all(L.get('done') for L in LEGS.values()),
    ', '.join('%s %s' % (k, bool(v.get('done'))) for k, v in sorted(LEGS.items())))

# -- what each leg read, by the bank names and the blobs the points themselves record ----------
REP = LEGS['repaired']
arm('B1 the repaired leg read 60`s four committed r7996 banks, by name',
    REP['banks'] == {'carry_pol': 'pol_grid_bvel1_nufd_only_r7996',
                     'carry_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only_r7996',
                     'new_pol': 'pol_grid_bvel1_nuhier_r7996',
                     'new_pp': 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_r7996'},
    ', '.join(sorted(REP['banks'].values())))
arm('B2 and its assembled points are PURE on one instrument blob, the same `a20fb12` 60`s own '
    'repaired leg recorded, on the same 32 points',
    REP['pure_instrument'] and list(REP['instrument_blob_counts']) == list(
        SIXTY['legs']['repaired']['instrument_blob_counts'])
    and REP['instrument_blob_counts'] == SIXTY['legs']['repaired']['instrument_blob_counts'],
    '%s' % ', '.join('%s x%d' % (k[:12], v)
                     for k, v in sorted(REP['instrument_blob_counts'].items())))
arm('B3 the control leg is the COMPOSITE of two instruments, as 60 reported it -- the legs differ '
    'in their banks and the record says what each READ rather than what it asked for',
    (not LEGS['control']['pure_instrument'])
    and LEGS['control']['instrument_blob_counts']
    == SIXTY['legs']['control']['instrument_blob_counts'],
    ', '.join('%s x%d' % (k[:12], v)
              for k, v in sorted(LEGS['control']['instrument_blob_counts'].items())))
arm('B4 every leg assembled 32 CMB and 32 lensing points on the same eleven-node coarse set',
    all(L['assembled'] == {'cmb': 32, 'lensing': 32} for L in LEGS.values())
    and all(len(L['sums']) == 11 for L in LEGS.values()),
    '%d node(s)' % len(REP['sums']))

# -- the crossing: the whole point of the second fit --------------------------------------------
X = REP['read']
arm('C1 the second fitter`s calibrated crossing on the repaired banks is 213.48087717 meV',
    math.isclose(X['crossing_meV'], 213.48087717, rel_tol=1e-09, abs_tol=1e-09), '%.8f meV' % X['crossing_meV'])
_rel = abs(X['crossing_meV'] / SIXTY['columns']['calibrated']['repaired']['crossing_meV'] - 1.0)
arm('C2 which is 60`s 213.48083061 to 2.2e-07 relative -- the two fitters agree to a part in five '
    'million, so the limit of record is not resting on one fitter',
    _rel < 5e-07, '%.3e relative, %.3e meV apart'
    % (_rel, abs(X['crossing_meV']
                 - SIXTY['columns']['calibrated']['repaired']['crossing_meV'])))
arm('C3 and it lands inside the band registered before the fit ran, which was not widened',
    REP['band_registered_meV'] == [211.35, 215.61]
    and REP['band_registered_meV'][0] <= X['crossing_meV'] <= REP['band_registered_meV'][1],
    'registered %.2f - %.2f' % tuple(REP['band_registered_meV']))
arm('C4 at the same Sigma_min = 0.150 eV, on the same grid node 60`s calibrated column reports',
    math.isclose(X['min_at_eV'], 0.150, rel_tol=1e-12, abs_tol=1e-12)
    and math.isclose(SIXTY['columns']['calibrated']['repaired']['min_at'], 0.150, rel_tol=1e-12, abs_tol=1e-12),
    'mine %.3f, 60`s %.3f' % (X['min_at_eV'],
                              SIXTY['columns']['calibrated']['repaired']['min_at']))
arm('C5 the profile is monotonic above its minimum with no dips, so the upcrossing is the only one',
    X['monotonic_above_min'] and not X['dips'], '%d dip(s)' % len(X['dips']))
arm('C6 and the crossing is bracketed by two committed nodes rather than extrapolated',
    X['bracket_eV'] == [0.2, 0.25], '%.3f - %.3f eV' % tuple(X['bracket_eV']))

# -- the curvature, and the registered bar that it refutes ---------------------------------------
CV = X['curvature']
arm('D1 the curvature at the minimum is positive and finite on both readings of it',
    CV['three_node']['curvature_per_eV2'] > 0 and CV['five_node']['curvature_per_eV2'] > 0,
    'three-node %.4f, five-node %.4f per eV^2'
    % (CV['three_node']['curvature_per_eV2'], CV['five_node']['curvature_per_eV2']))
arm('D2 and the two readings agree to 2.2 per cent, so the number is not one difference`s rounding',
    rel(CV['five_node']['sigma_eV'], CV['three_node']['sigma_eV']) < 0.03
    and math.isclose(CV['five_node']['sigma_eV'], 0.051989264, rel_tol=1e-06, abs_tol=1e-09)
    and math.isclose(CV['three_node']['sigma_eV'], 0.052561674, rel_tol=1e-06, abs_tol=1e-09),
    '%.6f against %.6f eV' % (CV['five_node']['sigma_eV'], CV['three_node']['sigma_eV']))
_ratio = REP['sixty']['sigma_marginalised_eV'] / CV['five_node']['sigma_eV']
arm('D3 the registered 25-per-cent bar against 60`s marginalised width is REFUTED and recorded as '
    'refuted: the profile`s width is 0.0520 eV against 0.016923, a factor of three',
    rel(CV['five_node']['sigma_eV'], REP['sixty']['sigma_marginalised_eV']) > 0.25
    and math.isclose(REP['sixty']['sigma_marginalised_eV'], 0.016923399,
                     rel_tol=1e-06, abs_tol=1e-09),
    '%.6f against %.9f eV' % (CV['five_node']['sigma_eV'],
                              REP['sixty']['sigma_marginalised_eV']))
arm('D4 and the refutation is the convention 60 itself flagged, not a disagreement between the '
    'fitters: the ratio measured here reproduces 60`s own 0.3417 to 4.7 per cent',
    rel(_ratio, SIXTY['legs']['repaired']['sigma_ratio_to_profile']) < 0.05
    and math.isclose(_ratio, 0.325517186, rel_tol=1e-06, abs_tol=1e-09)
    and math.isclose(SIXTY['legs']['repaired']['sigma_ratio_to_profile'], 0.341728755,
                     rel_tol=1e-06, abs_tol=1e-09),
    'mine %.4f, 60`s %.4f, %.1f per cent apart'
    % (_ratio, SIXTY['legs']['repaired']['sigma_ratio_to_profile'],
       100.0 * rel(_ratio, SIXTY['legs']['repaired']['sigma_ratio_to_profile'])))

# -- the split, re-measured on this fitter rather than carried -----------------------------------
c = LEGS['control']['read']['crossing_meV']
lo = LEGS['lensonly']['read']['crossing_meV']
rp = X['crossing_meV']
whole = rp - c
cmb_half = rp - lo
lens_half = lo - c
arm('E1 the three legs` crossings are read off three profiles this fitter closed itself',
    all(L['read']['crossing_meV'] for L in LEGS.values()),
    'control %.6f, lensonly %.6f, repaired %.6f meV' % (c, lo, rp))
arm('E2 the whole move is +71.06 meV, which reproduces 60`s own calibrated move to 0.1 per cent',
    rel(whole, SIXTY['calibrated_moved_meV']) < 1e-03,
    '%+.6f against 60`s %+.6f meV' % (whole, SIXTY['calibrated_moved_meV']))
arm('E3 and the split is the registered expectation HELD: the CMB half carries +80.01 meV, more '
    'than the whole move, while the lensing half pulls back by -8.95',
    cmb_half > 0.5 * whole and lens_half < 0.0
    and math.isclose(cmb_half, 80.014327, rel_tol=1e-06, abs_tol=1e-06)
    and math.isclose(lens_half, -8.951303, rel_tol=1e-06, abs_tol=1e-06)
    and math.isclose(100.0 * cmb_half / whole, 112.596289, rel_tol=1e-06, abs_tol=1e-06),
    'CMB %+.4f meV (%.1f per cent of the move), lensing %+.4f meV'
    % (cmb_half, 100.0 * cmb_half / whole, lens_half))
arm('E4 the two halves close on the whole move exactly, so the split is a decomposition and not '
    'two readings of it', abs((cmb_half + lens_half) - whole) < 1e-09,
    'residual %.3e meV' % abs((cmb_half + lens_half) - whole))

# -- FAILABILITY -----------------------------------------------------------------------------
P = os.path.join(D, 'second_fit.json')
_raw = io.open(P, 'rb').read()
_n = len(_raw)
_d = json.loads(_raw.decode('utf-8'))
_d['read']['crossing_meV'] = 999.0
io.open(P, 'w', encoding='utf-8').write(json.dumps(_d, indent=1, sort_keys=True,
                                                   ensure_ascii=False, default=float))
_moved = json.load(io.open(P, encoding='utf-8'))
_bites = not math.isclose(_moved['read']['crossing_meV'], 213.48087717, rel_tol=1e-09, abs_tol=1e-09)
io.open(P, 'wb').write(_raw)
_back = io.open(P, 'rb').read()
arm('Z1 the pins are FAILABLE: moving the recorded crossing breaks C1, and the record is restored '
    'byte for byte afterwards', _bites and len(_back) == _n and _back == _raw,
    'pin bit, %d bytes restored identically' % len(_back))

print('\n  %d arm(s) ran, %d failed' % (len(_ran), len(_bad)))
assert len(_bad) == 0, _bad
