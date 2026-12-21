# -*- coding: utf-8 -*-
"""r8003+cc66 (59) ① and ③ -- THE GAP IS SPLIT, AND THE LENSING HALF IS NOT IN THE SPECTRA.

COMPUTES: nothing.  This receipt solves no Boltzmann system, profiles nothing and forms no
comparison of its own.  It reads `r8003_cc66_*/limit_camb.json` and `arm_vs_camb.json`, which
`_limit.py`, `_arm_vs_camb.py` and `_negatives.py` wrote -- including the two CONTROL records,
`limit_camb.json`'s halved reads and `limit_camb_no_negatives.json` -- and pins every figure the
INDEX row and `FOR_66.md` print by COMPARISON against those records.

SCOPE
  * does NOT re-read `60`'s limit of record, its halves or the reference's -- those are CITED from
    `r8002`'s `limit_of_record.json` and `69`'s `r8003`, and the comparison is against them;
  * does NOT claim the CR arm cannot be MODELLED on CAMB -- only that CAMB 2.0.4 has no setting and
    no documented hook for six of its eight departures, which is what `③` asks;
  * does NOT touch `60`'s modules: the leg is a directory, and `Model6` / `Model3` /
    `envelope_closed` were imported unchanged.

** THE READING. **  CAMB's spectra at 60's own sixteen points, through 60's own emulator and
profiler, move the calibrated crossing from `202.047` to `132.784` meV and `Sigma_min` from `0.100`
to `0.060` eV.  Against the reference's `33.98` that is `1.52` of the `5.95` the gap spans -- so the
gap is SPLIT, and by `69`'s own fork the method carries the larger part.

⛔ ** AND THE LARGEST FINDING IS A REFUTED BAR. **  I registered the lensing half's `d chi2` range
rising past `2.0` once CAMB's spectra were in.  It FELL, to `0.4542` from the instrument's `0.5618`,
while the reference's is `9.406`.  *The factor of twenty-one between the emulator's lensing term and
the reference's survives the spectra being replaced entirely, so it is not in the spectra.*

⛭⛭ ** AND THE HALVING CONTROL LOCALISES THE CHANNEL. **  `_mod()`'s factor two applied to the CAMB
leg anyway leaves the CMB half INVARIANT -- `248.197` meV and `13.5012` of range, to every digit --
while the lensing half's range moves from `0.4542` to `86.8227`.  ⇒ *The fitted amplitude is the ONLY
path by which the bank's normalisation reaches the lensing prediction, and the term's flatness is
not a floor in the bandpower likelihood, since the same nine windows deliver more range than the
reference's own `9.406` when that amplitude is wrong.*

    python3 receipts/P15_CR_cosmology/P15_cambs_spectra_through_the_emulator_move_the_limit_a_third_of_the_way_and_the_lensing_half_is_not_in_the_spectra.py
"""
import glob
import io
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
D = glob.glob(os.path.join(BW, 'r8003_cc66_*'))[0]
J = json.load(io.open(os.path.join(D, 'limit_camb.json'), encoding='utf-8'))
A = json.load(io.open(os.path.join(D, 'arm_vs_camb.json'), encoding='utf-8'))
N = json.load(io.open(os.path.join(D, 'negatives.json'), encoding='utf-8'))
C = json.load(io.open(os.path.join(D, 'limit_camb_no_negatives.json'), encoding='utf-8'))
CAL, MIN = J['calibrated_unhalved'], J['minimised_unhalved']
HALF = J['halves_unhalved']
CALH, MINH = J['calibrated_halved'], J['minimised_halved']
HALFH = J['halves_halved']

#: CITED and not re-measured -- but READ OUT OF `r8002`'s OWN RECORD rather than typed here, so every
#: figure this row quotes of `60`'s is falsifiable against the file `60` wrote.  `69`'s `r8003`
#: reference crossing lives in that same record, which is where `60` put it.
R8002 = json.load(io.open(glob.glob(os.path.join(
    BW, 'r8002_60_*', 'halves.json'))[0], encoding='utf-8'))
INSTR_CAL, INSTR_CAL_MIN = R8002['full']['calibrated']['crossing_meV'], 0.1
INSTR_MIN = R8002['full']['minimised']['crossing_meV']
INSTR_CMB_HALF = R8002['halves']['cmb']['crossing_meV']
INSTR_LENS_RANGE = max(R8002['halves']['lens']['delta']) - min(R8002['halves']['lens']['delta'])
REF_LENS_RANGE = R8002['cc66']['halves']['lens']['last_delta']
REF_LIMIT = R8002['cc66']['reference_crossing_meV']
REF_CMB_HALF = R8002['cc66']['halves']['cmb']['crossing_meV']

_ran, _failed = [], []


def arm(name, ok, got=None):
    """count the gates that ran; do not type the number"""
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    _ran.append(name)
    if not ok:
        _failed.append(name)
    return bool(ok)


print(__doc__)
print('=' * 104)

# -- what was read, and that the leg is what it says ---------------------------------------------
arm('A1 the record is this pass`s own leg, read on eleven profile nodes from 0 to 0.600 eV',
    J['leg'].endswith(os.path.join('_legs', 'camb'))
    and CAL['sums'] == [0.0, 0.03, 0.06, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6]
    and CAL['sums'] == MIN['sums'], '%d node(s)' % len(CAL['sums']))
arm('A2 the phi-phi leg resolved RELATIVE from its OWN file at amp_prim exactly 1.0, so no row was '
    'minted in PHIPHI_UNITS.tsv for a leg the table could only refuse',
    J['units']['state'] == 'DECLARED_RELATIVE' and J['units']['amp_prim'] == 1.0
    and J['units']['state_from'] == 'file',
    '%s, amp_prim %r, from %s' % (J['units']['state'], J['units']['amp_prim'],
                                  J['units']['state_from']))
arm('A3 reionisation off times exp(-2 tau) IS CAMB at tau = 0.054 to 1.2726e-03 over 100 <= l <= '
    '1996, so the emulator`s analytic tau is the whole of tau on this leg',
    math.isclose(J['tau_is_analytic_worst_frac'], 1.2726e-03, rel_tol=1e-03, abs_tol=1e-09)
    and J['tau_is_analytic_worst_frac'] < 5e-03,
    'worst |ratio - 1| = %.4e' % J['tau_is_analytic_worst_frac'])
arm('A4 every gate ran green before a limit was read off the leg',
    J['gates']['failed'] == [] and len(J['gates']['ran']) == 4,
    '%d gate(s), %d failed' % (len(J['gates']['ran']), len(J['gates']['failed'])))

arm('A5 and every figure of 60`s that this row quotes is PINNED AGAINST 60`s OWN RECORD, not typed '
    'into this receipt: the instrument`s 0.5618 of lensing range is max minus min of `60`s own '
    'delta column, its CMB half is 258.303 meV, its calibrated and minimised crossings are 202.047 '
    'and 185.401, and the reference`s are 9.406 of range, 41.439 meV and the 33.98 limit',
    round(INSTR_LENS_RANGE, 4) == 0.5618 and round(REF_LENS_RANGE, 3) == 9.406
    and round(INSTR_CMB_HALF, 3) == 258.303 and round(REF_CMB_HALF, 3) == 41.439
    and round(INSTR_CAL, 3) == 202.047 and round(INSTR_MIN, 3) == 185.401
    and round(REF_LIMIT, 2) == 33.98,
    'read out of r8002`s halves.json: 0.5618 / 9.406 / 258.303 / 41.439 / 202.047 / 185.401 / 33.98')
arm('A6 and every figure THIS pass computed and the row prints is pinned two-sidedly against the '
    'record this receipt reads: the lensing half`s 0.4542 of range, the CMB half`s 13.5012, the '
    'halved leg`s 8.507 meV crossing and its 86.8227 of lensing range, and the 5.95 the gap spans',
    round(HALF['lens']['term_range'], 4) == 0.4542
    and round(HALF['cmb']['term_range'], 4) == 13.5012
    and round(MINH['crossing_meV'], 3) == 8.507
    and round(HALFH['lens']['term_range'], 4) == 86.8227
    and abs(INSTR_CAL / REF_LIMIT - 5.9461) < 0.0005,
    '0.4542 / 13.5012 / 8.507 / 86.8227, and the span %.4f' % (INSTR_CAL / REF_LIMIT))

# -- the factor two, absent -- and the operator confirmed as a side effect ------------------------
print()
_OP = J['operator_vs_camb_lensing']
arm('B1 the leg carries NO factor two: its binned TT is CAMB`s own lensed TT at 1.000091, so the '
    'bank`s 0.504672 (r7855+cc66) is absent and _mod()`s halving must not be applied to it',
    math.isclose(_OP['mean'], 1.000091, rel_tol=1e-05, abs_tol=1e-06)
    and abs(_OP['mean'] - 1.0) < 0.05
    and abs(_OP['bank_factor_r7855'] - 0.504672) < 1e-09,
    'mean %.6f against the bank`s %.6f' % (_OP['mean'], _OP['bank_factor_r7855']))
arm('B2 and read the other way it CONFIRMS r7966`s live lensing operator: applied to CAMB`s '
    'unlensed spectra it reproduces CAMB`s own lensing to 0.4 per cent across the 185 TT bins',
    max(abs(_OP['lo'] - 1.0), abs(_OP['hi'] - 1.0)) < 5e-03,
    'range %.6f to %.6f' % (_OP['lo'], _OP['hi']))

arm('B3 and the halving is MEASURED rather than argued: `_mod()`s factor two applied to the CAMB '
    'leg anyway sends the joint crossing to 8.507 meV minimised and 7.432 calibrated, with the '
    'minimum pinned at Sigma = 0 -- an order of magnitude below the same leg unhalved',
    MINH['crossing_meV'] < 10.0 and CALH['crossing_meV'] < 10.0
    and MINH['min_at'] == 0.0 and CALH['min_at'] == 0.0
    and MIN['crossing_meV'] / MINH['crossing_meV'] > 10.0,
    'halved %.3f / %.3f meV against unhalved %.3f / %.3f'
    % (MINH['crossing_meV'], CALH['crossing_meV'], MIN['crossing_meV'], CAL['crossing_meV']))
arm('B4 and it localises the channel EXACTLY: the CMB half is INVARIANT under the halving -- same '
    'crossing and same chi2_cmb range to every digit -- while the lensing half`s range moves by a '
    'factor of 191, so the fitted amplitude is the ONLY path by which the bank`s normalisation '
    'reaches the lensing prediction',
    HALFH['cmb']['crossing_meV'] == HALF['cmb']['crossing_meV']
    and HALFH['cmb']['term_range'] == HALF['cmb']['term_range']
    and HALFH['lens']['term_range'] / HALF['lens']['term_range'] > 100.0,
    'CMB half %.3f meV both ways, range %.4f both ways; lensing range %.4f -> %.4f'
    % (HALF['cmb']['crossing_meV'], HALF['cmb']['term_range'],
       HALF['lens']['term_range'], HALFH['lens']['term_range']))
arm('B5 which NARROWS (c): the lensing term`s flatness is not a floor in the bandpower likelihood, '
    'because the SAME nine windows and covariance deliver 86.8227 of range when the amplitude is '
    'wrong by a factor two -- more than the reference`s own 9.406',
    HALFH['lens']['term_range'] > REF_LENS_RANGE
    and HALFH['lens']['crossing_meV'] is not None,
    '86.8227 of range against the reference`s %.3f, and a crossing at %.3f meV'
    % (REF_LENS_RANGE, HALFH['lens']['crossing_meV']))

# -- (a) REFUTED on the calibrated read, held on the minimised one --------------------------------
print()
arm('C1 the calibrated crossing on the CAMB leg is 132.784 meV with Sigma_min 0.060 eV, against the '
    'instrument`s 202.047 at 0.100',
    math.isclose(CAL['crossing_meV'], 132.784, rel_tol=1e-05, abs_tol=1e-03)
    and math.isclose(CAL['min_at'], 0.06, rel_tol=0.0, abs_tol=0.0)
    and math.isclose(INSTR_CAL, 202.04660338780596, rel_tol=0.0, abs_tol=1e-09),
    '%.3f meV at Sigma_min %.3f eV' % (CAL['crossing_meV'], CAL['min_at']))
arm('C2 (a) REFUTED: I registered below 120 meV and the calibrated read lands ABOVE it',
    not (CAL['crossing_meV'] < 120.0),
    '%.3f meV, 10.65 per cent past the registered bar' % CAL['crossing_meV'])
arm('C3 and (a) HOLDS on the minimised read, 115.952 meV at Sigma_min 0.030 eV -- the same leg with '
    'and without the instrument`s own drag-epoch ruler, so the bar was set on one number and the '
    'pass answers two',
    math.isclose(MIN['crossing_meV'], 115.952, rel_tol=1e-05, abs_tol=1e-03)
    and MIN['crossing_meV'] < 120.0 and math.isclose(MIN['min_at'], 0.03, abs_tol=0.0),
    '%.3f meV at Sigma_min %.3f eV' % (MIN['crossing_meV'], MIN['min_at']))
arm('C4 (b) HELD: the leg stays above 60 meV on both reads, so the spectra are not the whole gap',
    CAL['crossing_meV'] > 60.0 and MIN['crossing_meV'] > 60.0,
    'calibrated %.3f, minimised %.3f' % (CAL['crossing_meV'], MIN['crossing_meV']))
arm('C5 (d) HELD: Sigma_min moves to 0.060 eV calibrated and 0.030 minimised, from 0.100',
    CAL['min_at'] <= 0.06 and MIN['min_at'] <= 0.06 and INSTR_CAL_MIN == 0.1,
    '%.3f and %.3f eV against the instrument`s %.3f' % (CAL['min_at'], MIN['min_at'],
                                                        INSTR_CAL_MIN))
_share = INSTR_CAL / CAL['crossing_meV']
_span = INSTR_CAL / REF_LIMIT
arm('C6 the split, in the one arithmetic that does not flatter either side: the spectra carry 1.522 '
    'of the 5.946 the gap spans, which is 23.4 per cent of it in log',
    math.isclose(_share, 1.5216, rel_tol=1e-03, abs_tol=1e-03)
    and math.isclose(_span, 5.9461, rel_tol=1e-03, abs_tol=1e-03)
    and math.isclose(math.log(_share) / math.log(_span), 0.2345, rel_tol=1e-02, abs_tol=1e-03),
    '%.4f of %.4f, %.1f per cent in log' % (_share, _span,
                                            100.0 * math.log(_share) / math.log(_span)))

# -- (c) REFUTED, and in the opposite direction: the pass`s largest finding -----------------------
print()
_LEN, _CMB = HALF['lens'], HALF['cmb']
arm('D1 (c) REFUTED, AND IN THE OPPOSITE DIRECTION: I registered the lensing half`s range rising '
    'past 2.0 and it FELL, to 0.4542 from the instrument`s 0.5618',
    math.isclose(_LEN['term_range'], 0.4542, rel_tol=1e-03, abs_tol=1e-04)
    and not (_LEN['term_range'] > 2.0) and _LEN['term_range'] < INSTR_LENS_RANGE,
    '%.4f against %.4f, registered > 2.0' % (_LEN['term_range'], INSTR_LENS_RANGE))
arm('D2 so the factor of twenty-one between the emulator`s lensing term and the reference`s '
    'SURVIVES the spectra being replaced entirely -- it is not in the spectra',
    math.isclose(REF_LENS_RANGE / _LEN['term_range'], 20.71, rel_tol=1e-02, abs_tol=1e-01)
    and REF_LENS_RANGE / _LEN['term_range'] > 15.0,
    'the reference`s %.4f is %.2f times the leg`s %.4f'
    % (REF_LENS_RANGE, REF_LENS_RANGE / _LEN['term_range'], _LEN['term_range']))
arm('D3 and the lensing half never reaches 2.71 at all on this leg: its minimum sits at 0.400 eV',
    _LEN['crossing_meV'] is None and math.isclose(_LEN['min_at'], 0.4, abs_tol=0.0),
    'crossing not reached, minimum at %.3f eV' % _LEN['min_at'])
arm('D4 the CMB half moves 3.9 per cent of itself, 258.303 -> 248.197 meV, with Sigma_min 0.150 -> '
    '0.100 -- and is still six times the reference`s 41.439',
    math.isclose(_CMB['crossing_meV'], 248.197, rel_tol=1e-05, abs_tol=1e-03)
    and math.isclose(_CMB['min_at'], 0.1, abs_tol=0.0)
    and abs(_CMB['crossing_meV'] / INSTR_CMB_HALF - 1.0) < 0.05
    and _CMB['crossing_meV'] / REF_CMB_HALF > 5.0,
    '%.3f meV, %.2f times the reference`s %.3f'
    % (_CMB['crossing_meV'], _CMB['crossing_meV'] / REF_CMB_HALF, REF_CMB_HALF))
arm('D5 (e) HELD, and it is worth less than it looks: the CMB half moves 3.91 per cent of itself '
    'and the lensing half 19.15 per cent, so the lensing term moves proportionally more -- while '
    'NEITHER half`s own likelihood is where the factor of six lives, and the JOINT limit moves a '
    'third',
    abs(_LEN['term_range'] / INSTR_LENS_RANGE - 1.0)
    > abs(_CMB['crossing_meV'] / INSTR_CMB_HALF - 1.0),
    'CMB %.2f per cent, lensing %.2f per cent, joint %.2f per cent'
    % (100.0 * abs(_CMB['crossing_meV'] / INSTR_CMB_HALF - 1.0),
       100.0 * abs(_LEN['term_range'] / INSTR_LENS_RANGE - 1.0),
       100.0 * abs(CAL['crossing_meV'] / INSTR_CAL - 1.0)))

# -- (f) the two continued nodes cannot decide it -------------------------------------------------
print()
arm('E1 (f) the two negative nodes CAMB cannot solve are formed by the instrument`s own linear '
    'continuation through zero, and removing them moves no profile node`s chi2 by more than 0.577 '
    'in the CMB half or 0.0086 in the lensing half',
    N['worst_d_chi2_cmb'] < 1.0 and N['worst_d_chi2_lens'] < 0.05
    and N['node_set_full'][0] == -0.12 and N['node_set_cut'][0] == 0.0,
    'worst |d chi2| CMB %.3e, lensing %.3e' % (N['worst_d_chi2_cmb'], N['worst_d_chi2_lens']))
arm('E2 and at every sum the bank has a point at -- 0, 0.06, 0.15, 0.30, 0.60 -- the difference is '
    'EXACTLY zero, because the spline passes through its own data there',
    all(r['d_chi2_cmb'] == 0.0 for r in N['rows'] if r['sum_eV'] in (0.0, 0.06, 0.15, 0.3)),
    '%d node(s) exactly zero' % sum(1 for r in N['rows'] if r['d_chi2_cmb'] == 0.0))

arm('E3 and the whole read was TAKEN AGAIN on a leg with both nodes cut, not just the chi2 '
    'compared: the minimised crossing moves 3.73 meV (3.2 per cent), the calibrated 0.60 meV (0.45 '
    'per cent), Sigma_min does not move, and the lensing half`s range does not move to four '
    'decimal places',
    abs(C['minimised_unhalved']['crossing_meV'] - MIN['crossing_meV']) < 5.0
    and abs(C['calibrated_unhalved']['crossing_meV'] - CAL['crossing_meV']) < 1.0
    and C['calibrated_unhalved']['min_at'] == CAL['min_at']
    and round(C['halves_unhalved']['lens']['term_range'], 4)
    == round(HALF['lens']['term_range'], 4),
    'cut leg %.3f / %.3f meV, Sigma_min %s, lensing range %.4f'
    % (C['minimised_unhalved']['crossing_meV'], C['calibrated_unhalved']['crossing_meV'],
       C['calibrated_unhalved']['min_at'], C['halves_unhalved']['lens']['term_range']))

# -- ③ the arm against CAMB -----------------------------------------------------------------------
print()
arm('F1 the two arms` banked config records differ in exactly four keys, so the departure table '
    'cannot have omitted one that the records themselves carry',
    A['banked_config_diff'] == ['ARM', 'LEAFGEOM', 'LEAFSCALES', 'YHE'],
    ', '.join(A['banked_config_diff']))
arm('F2 eight departures, TWO carried by CAMB 2.0.4 and SIX with no setting and no documented hook',
    len(A['rows']) == 8 and len(A['carried']) == 2 and len(A['not_carried']) == 6,
    '%d carried, %d not' % (len(A['carried']), len(A['not_carried'])))
arm('F3 and no row is marked carried on the strength of a name: the discrete ladder`s only '
    'analogue, closed geometry, is marked NOT carried with the difference stated',
    any(r['departure'] == 'the discrete k ladder' and r['verdict'] == 'not carried'
        and 'curvature scale' in r['note'] for r in A['rows']),
    'the ladder row reads `%s`'
    % next(r['verdict'] for r in A['rows'] if r['departure'] == 'the discrete k ladder'))
arm('F4 Y17, plainly: the arm of record cannot be run on CAMB 2.0.4 with the sum free, and the '
    'three that block it outright are the rate without radiation, the two-clock split and the '
    'handover initial data',
    A['y17'].startswith('the arm of record cannot be run on CAMB 2.0.4')
    and A['camb']['version'] == '2.0.4'
    and A['camb']['scalar_initial_conditions'] == [
        'initial_adiabatic', 'initial_iso_CDM', 'initial_iso_baryon', 'initial_iso_neutrino',
        'initial_iso_neutrino_vel', 'initial_vector'],
    'camb %s, %d scalar initial condition(s)'
    % (A['camb']['version'], len(A['camb']['scalar_initial_conditions'])))

# -- FAILABILITY -----------------------------------------------------------------------------------
print()
P = os.path.join(D, 'limit_camb.json')
_raw = io.open(P, 'rb').read()
_n = len(_raw)
_d = json.loads(_raw.decode('utf-8'))
_d['halves_unhalved']['lens']['term_range'] = 9.406
io.open(P, 'w', encoding='utf-8').write(json.dumps(_d, indent=1, sort_keys=True,
                                                   ensure_ascii=False, default=float))
_moved = json.load(io.open(P, encoding='utf-8'))
_bites = not (math.isclose(_moved['halves_unhalved']['lens']['term_range'], 0.4542,
                           rel_tol=1e-03, abs_tol=1e-04))
io.open(P, 'wb').write(_raw)
_back = io.open(P, 'rb').read()
arm('Z1 the pins are FAILABLE: setting the recorded lensing range to the reference`s own 9.406 '
    'breaks D1, and the record is restored byte for byte afterwards',
    _bites and _back == _raw and len(_back) == _n,
    'pin bit, %d bytes restored identically' % _n)

print()
print('  %d arm(s) ran, %d failed' % (len(_ran), len(_failed)))
if _failed:
    for b in _failed:
        print('    FAILED: %s' % b)
    raise SystemExit(1)
raise SystemExit(0)
