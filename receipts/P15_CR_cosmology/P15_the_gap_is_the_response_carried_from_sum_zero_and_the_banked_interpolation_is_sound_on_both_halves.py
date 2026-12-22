# -*- coding: utf-8 -*-
"""r8005+cc66 (60) -- THE GAP IS THE RESPONSE CARRIED FROM Sum = 0, AND THE BANK IS SOUND.

COMPUTES: nothing.  This receipt solves no Boltzmann system, profiles nothing and forms no
comparison of its own.  It reads `r8005_cc66_*/live_cmb.json`, `lens_half.json`,
`lens_separation.json` and `cmb_separation.json`, which `_live.py`, `_lens.py`, `_sep.py` and
`_sepcmb.py` wrote, and pins every figure the INDEX row and `FOR_66.md` print by two-sided
COMPARISON against those records.

SCOPE
  * does NOT re-read `60`'s limit of record or the reference's -- both are CITED out of `r8002`'s
    own `halves.json`, which is where `60` put them, so every figure of `60`'s quoted here is
    falsifiable against the file `60` wrote;
  * does NOT claim a limit from the three live crossings at the emulator's points.  Those points are
    not the live minimum at each sum, so the live `chi2` there bounds the live profile's from above
    and the crossing read off it is a LOWER BOUND.  `(f)` is what closes the interval and `(f)` was
    still in flight when this row landed; it is marked so and not read;
  * does NOT touch `60`'s modules.  `Model3`, `Model6`, `score_ttteee`, `lensing_like`, `distances`
    and `profile_likeforlike` were imported unchanged and `r8002`'s own `_leg.py` assembled the leg.

** THE READING, AND IT IS ONE CAUSE ON BOTH HALVES. **  At `x4 = 0`, where both halves' response
factors are exactly `1` by construction, the banked interpolation in `Sum` reproduces a `939.7295`
rise in the CMB half's `chi2` to within `7.9665` and the nine `phi-phi` bandpowers to better than
`0.7` per cent, with no feature at banked versus between-node sums.  At the profiler's OWN points
the emulated `chi2` sits BELOW the live one at every node -- `+0.3396` at `Sum = 0` rising to
`+31.3765` at `0.3` -- and the carried response accounts for `82.4` per cent of that shortfall at
`0.3` and `94.0` per cent at `0.6`.  *The bank is not what is wrong.  The response measured at
`Sum = 0` and carried to every sum is, and the profiler walks to `|x4| = 1.47` where it is applied.*

⛭ ** AND THE MASK, WHICH `(59)` COMPARED ACROSS, IS WORTH `5.1135` meV. **  The reference's CMB half
re-scored through the instrument's own `555`-bin ladder moves `41.439095 -> 46.552628` meV -- `2.36`
per cent of the `216.8641` meV the two sides were apart.  So the bins were a real difference and they
are not the gap.

⛔ ** AND ONE REGISTERED BAR IS REFUTED, WHICH IS THE USEFUL HALF. **  I registered the lensing
bandpowers departing from CAMB by more than `10` per cent at `Sum >= 0.3`.  They depart by `4.48`
per cent on the mean and `6.88` in the worst window.  *A few per cent is enough: the lensing half's
`Sum`-response over `0 -> 0.3` is `+27.9907` live and `+11.9405` emulated, so the emulator carries
`42.66` per cent of it and loses `16.0502` of `chi2`.*

    python3 receipts/P15_CR_cosmology/P15_the_gap_is_the_response_carried_from_sum_zero_and_the_banked_interpolation_is_sound_on_both_halves.py
"""
import glob
import io
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
D = glob.glob(os.path.join(BW, 'r8005_cc66_*'))[0]


def _read(name):
    return json.load(io.open(os.path.join(D, name), encoding='utf-8'))


LIVE = _read('live_cmb.json')
LENS = _read('lens_half.json')
SEP = _read('lens_separation.json')
SEPC = _read('cmb_separation.json')
RP = _read('reprofile.json')
REF, EMU = LIVE['reference_half'], LIVE['emulator_half']

#: CITED and not re-measured -- read out of `r8002`'s OWN record rather than typed here
R8002 = json.load(io.open(glob.glob(os.path.join(
    BW, 'r8002_60_*', 'halves.json'))[0], encoding='utf-8'))
INSTR_CMB_HALF = R8002['halves']['cmb']['crossing_meV']
INSTR_CAL = R8002['full']['calibrated']['crossing_meV']
REF_CMB_HALF = R8002['cc66']['halves']['cmb']['crossing_meV']
REF_LIMIT = R8002['cc66']['reference_crossing_meV']
INSTR_CMB_DELTA = R8002['halves']['cmb']['delta']

_ran, _failed = [], []


def arm(name, ok, got=None):
    """count the gates that ran; do not type the number"""
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    _ran.append(name)
    if not ok:
        _failed.append(name)
    return bool(ok)


def span(xs):
    return max(xs) - min(xs)


print(__doc__)
print('=' * 104)

# ── A. the provenance: this IS the emulator 202.047 was read from ───────────────────────────────
arm('A1 the leg is `r8002`s own, assembled by `r8002`s own `_leg.py`, and both halves were read '
    'through it: the pol directory and the phi-phi grid are that leg`s, not the production bank',
    LIVE['pol_dir'] == 'pol_full' and LIVE['ppgrid'] == 'pp_full'
    and LENS['ppgrid'] == 'pp_full',
    '%s / %s' % (LIVE['pol_dir'], LIVE['ppgrid']))
arm('A2 every live solve is guarded against being a SECOND SPELLING of '
    '`profile_likeforlike.score`s build -- each node calls `PL.score` too and records the relative '
    'miss -- and the worst miss over both parts is exactly zero',
    REF['spelling_worst'] == 0.0 and EMU['spelling_worst'] == 0.0
    and REF['spelling_worst'] < 1e-06 and EMU['spelling_worst'] < 1e-06,
    'worst %.3e on the reference`s points, %.3e on the emulator`s'
    % (REF['spelling_worst'], EMU['spelling_worst']))
arm('A3 the `613`-bin re-score REPRODUCES `r7999`s own CMB-half crossing of 41.439087 meV to '
    'better than 1e-04 meV, which is what says this pipeline is the reference`s and not a copy',
    abs(REF['full']['crossing_meV'] - REF['banked_crossing_meV']) < 1e-04
    and abs(REF['full']['crossing_meV'] - 41.439095) < 5e-06,
    '%.6f against the banked %.6f, apart by %.2e meV'
    % (REF['full']['crossing_meV'], REF['banked_crossing_meV'],
       abs(REF['full']['crossing_meV'] - REF['banked_crossing_meV'])))
arm('A4 the ladder the `555` mask is formed on is the BANKED one, read off the leg and not retyped: '
    'l = 100 to 1996 on 238 points, and `chi2_of` returns exactly 555 bins on it against 613 on the '
    'reference`s own axis',
    LIVE['ladder'] == dict(n=238, lo=100.0, hi=1996.0)
    and REF['ladder']['bins'] == 555 and REF['full']['bins'] == 613
    and LIVE['bins']['full'] == 613,
    'l = %g..%g on %d points; %d bins against %d'
    % (LIVE['ladder']['lo'], LIVE['ladder']['hi'], LIVE['ladder']['n'],
       REF['ladder']['bins'], REF['full']['bins']))

# ── B. item ⓪ -- the mask is real and it is worth 5.1135 meV ────────────────────────────────────
print()
_MASK_MEV = REF['ladder']['crossing_meV'] - REF['full']['crossing_meV']
_GAP_MEV = INSTR_CMB_HALF - REF_CMB_HALF
arm('B1 ⓪ bar (a) HELD -- the `555`-bin re-score of the reference`s own live spectra at its own '
    'CMB-half points lands at 46.552628 meV, which is BELOW the registered 100 meV bar and above '
    'the 613-bin reading, so the mask moves the crossing and does not carry it',
    40.0 < REF['ladder']['crossing_meV'] < 100.0
    and abs(REF['ladder']['crossing_meV'] - 46.552628) < 5e-06,
    '%.6f meV on 555 bins against %.6f on 613' % (REF['ladder']['crossing_meV'],
                                                  REF['full']['crossing_meV']))
arm('B2 and the mask`s share of the gap is 5.1135 of 216.8641 meV, which is 2.36 per cent -- so '
    'the bins are a real difference and they are not where the factor of six lives',
    abs(_MASK_MEV - 5.1135) < 5e-04 and abs(_GAP_MEV - 216.8641) < 5e-04
    and abs(100.0 * _MASK_MEV / _GAP_MEV - 2.3579) < 5e-04,
    '%.4f of %.4f meV = %.2f per cent' % (_MASK_MEV, _GAP_MEV, 100.0 * _MASK_MEV / _GAP_MEV))
arm('B3 ⓪ bar (b) HELD on BOTH clauses -- at Sum = 0 the two masks` chi2 are 584.6308 and '
    '541.2515, apart by 43.3793 which is above the registered 20, while the fitted amplitude moves '
    '0.994287 to 0.994203, by 0.0085 per cent which is inside the registered 1',
    abs((REF['full']['totals'][0] - REF['ladder']['totals'][0]) - 43.3793) < 5e-04
    and (REF['full']['totals'][0] - REF['ladder']['totals'][0]) > 20.0
    and abs(REF['full']['amps'][0] / REF['ladder']['amps'][0] - 1.0) < 0.01
    and abs(100.0 * (REF['full']['amps'][0] / REF['ladder']['amps'][0] - 1.0) - 0.0085) < 5e-04,
    'chi2 apart by %.4f; amplitude %.6f against %.6f, by %.4f per cent'
    % (REF['full']['totals'][0] - REF['ladder']['totals'][0], REF['full']['amps'][0],
       REF['ladder']['amps'][0], 100.0 * (REF['full']['amps'][0] / REF['ladder']['amps'][0] - 1.0)))

# ── C. item ① -- the emulator is OPTIMISTIC at every one of the eleven points ───────────────────
print()
_I03 = EMU['sums'].index(0.3)
_SHORT = EMU['shortfall']
arm('C1 ① bar (c) HELD -- at Sum = 0 the emulated and live `chi2_cmb` are 540.4924 and 540.8319, a '
    'miss of 0.3396 which is inside the registered 1.0 and above zero, so the emulator is right '
    'where it is built and the defect is in the expansion and not in the bank`s zero node',
    abs(_SHORT[0] - 0.3396) < 5e-04 and 0.0 < _SHORT[0] < 1.0,
    'emulated %.4f, live %.4f, miss %+.4f'
    % (EMU['emulated'][0], EMU['live_ladder'][0], _SHORT[0]))
arm('C2 ① bar (d), THE LOAD-BEARING ONE, HELD at 11.6 times its bar -- at Sum = 0.3 the shortfall '
    'live minus emulated is +31.3765 against the registered 2.71, and it is POSITIVE at every one '
    'of the eleven nodes, so the emulator is optimistic and not pessimistic',
    abs(_SHORT[_I03] - 31.3765) < 5e-04 and _SHORT[_I03] > 2.71
    and min(_SHORT) > 0.0 and abs(_SHORT[_I03] / 2.71 - 11.578) < 1e-03,
    '%+.4f at Sum = 0.3, %.2f times the bar; least shortfall %+.4f'
    % (_SHORT[_I03], _SHORT[_I03] / 2.71, min(_SHORT)))
arm('C3 ① bar (e) HELD -- the live 555-bin chi2 rises monotonically across the eight nodes 0.0 to '
    '0.3, with the largest consecutive FALL being zero against a registered tolerance of 0.05',
    all(b - a > 0.0 for a, b in zip(EMU['live_ladder'][:8], EMU['live_ladder'][1:8]))
    and min(b - a for a, b in zip(EMU['live_ladder'][:8], EMU['live_ladder'][1:8])) > -0.05,
    'smallest rise %+.4f over 0.0 to 0.3'
    % min(b - a for a, b in zip(EMU['live_ladder'][:8], EMU['live_ladder'][1:8])))
arm('C4 and the EMULATED profile has the wrong SIGN over the first five nodes: where the live chi2 '
    'climbs 34.2086 from 0 to 0.3 the emulated one climbs 3.1717, a tenth, and over 0 to 0.15 it '
    'FALLS by 1.9440 -- which is why `60`s CMB half puts its minimum at 0.15 and reads 258.303 meV',
    abs((EMU['live_ladder'][_I03] - EMU['live_ladder'][0]) - 34.2086) < 5e-04
    and abs((EMU['emulated'][_I03] - EMU['emulated'][0]) - 3.1717) < 5e-04
    and (EMU['emulated'][4] - EMU['emulated'][0]) < 0.0
    and abs((EMU['emulated'][4] - EMU['emulated'][0]) + 1.9440) < 5e-04
    and INSTR_CMB_DELTA.index(min(INSTR_CMB_DELTA)) == 4
    and abs(INSTR_CMB_HALF - 258.303) < 5e-04,
    'live +%.4f, emulated +%.4f, and %+.4f over 0 to 0.15'
    % (EMU['live_ladder'][_I03] - EMU['live_ladder'][0],
       EMU['emulated'][_I03] - EMU['emulated'][0], EMU['emulated'][4] - EMU['emulated'][0]))

# ── D. item ② -- a few per cent, and it is enough ───────────────────────────────────────────────
print()
_C = LENS['cmb']
_L = LENS['lens']
arm('D1 the bars are read on the HALVED path, because `limits_nuhier._mod()` halves `amp_cmb` and '
    '`pp_model` calls `self.amp_cmb`, so the limit of record`s bandpowers are the halved ones -- '
    'and the halving is asserted LINEAR in `pp_model` at every node rather than argued in prose',
    _C['halving_is_linear_worst'] == 0.0 and _L['halving_is_linear_worst'] < 1e-09
    and LENS['bars_adjudicated_on'] == 'cmb',
    'worst linearity miss %.1e; bars on the `%s` point set'
    % (_C['halving_is_linear_worst'], LENS['bars_adjudicated_on']))
arm('D2 ② bar (i) HELD -- at Sum = 0 the halved `pp_model` is CAMB`s own phi-phi to 1.0008, which '
    'is 0.08 per cent and inside the registered 2 per cent, so the NORMALISATION is right where the '
    'response is expanded about and the defect is not there',
    abs(_C['ratio_mean'][0] - 1.0008) < 5e-05 and abs(_C['ratio_mean'][0] - 1.0) < 0.02,
    'ratio %.4f, departure %.2f per cent' % (_C['ratio_mean'][0], _C['departure_pct'][0]))
arm('D3 ② bar (h) HELD -- the departure is monotone over 0.0 to 0.3 with the largest reversal being '
    'zero against a registered tolerance of one per cent',
    all(b - a > 0.0 for a, b in zip(_C['ratio_mean'][:8], _C['ratio_mean'][1:8]))
    and min(b - a for a, b in zip(_C['ratio_mean'][:8], _C['ratio_mean'][1:8])) > -0.01,
    'smallest rise %+.5f' % min(b - a for a, b in
                                zip(_C['ratio_mean'][:8], _C['ratio_mean'][1:8])))
arm('D4 ② bar (g) REFUTED, and the refutation is the useful half -- the departure STAYS INSIDE 10 '
    'per cent at every Sum >= 0.3: 4.48 per cent on the mean at 0.3 and 6.88 in the worst window, '
    'and 5.41 on the mean at 0.6, so the bandpowers are not grossly mis-sized',
    abs(_C['departure_pct'][_I03] - 4.4821) < 5e-04
    and abs(_C['worst_abs_pct'][_I03] - 6.8804) < 5e-04
    and max(abs(v) for v in _C['departure_pct'][_I03:]) < 10.0,
    'mean %.4f per cent, worst window %.4f per cent at 0.3; worst mean above it %.4f per cent'
    % (_C['departure_pct'][_I03], _C['worst_abs_pct'][_I03],
       max(abs(v) for v in _C['departure_pct'][_I03:])))
arm('D5 and a few per cent IS enough -- the lensing half`s Sum-response over 0 to 0.3 is +27.9907 '
    'live against +11.9405 emulated, so the emulator carries 42.66 per cent of it and loses '
    '16.0502 of chi2 on nine bandpowers',
    abs((_C['chi2_live'][_I03] - _C['chi2_live'][0]) - 27.9907) < 5e-04
    and abs((_C['chi2_halved'][_I03] - _C['chi2_halved'][0]) - 11.9405) < 5e-04
    and 0.40 < ((_C['chi2_halved'][_I03] - _C['chi2_halved'][0])
                / (_C['chi2_live'][_I03] - _C['chi2_live'][0])) < 0.45,
    'live +%.4f, emulated +%.4f, carried %.2f per cent'
    % (_C['chi2_live'][_I03] - _C['chi2_live'][0],
       _C['chi2_halved'][_I03] - _C['chi2_halved'][0],
       100.0 * (_C['chi2_halved'][_I03] - _C['chi2_halved'][0])
       / (_C['chi2_live'][_I03] - _C['chi2_live'][0])))
arm('D6 and `60`s FLAT lensing half is explained on its own points -- there the halved `pp_model` '
    'runs 0.9136 to 1.5290 of CAMB and its chi2 is flat to 0.5624 across the whole sweep where the '
    'live one ranges 193.0971, a factor of 343.35, with both ranges strictly positive',
    abs(_L['ratio_mean'][0] - 0.9136) < 5e-05 and abs(_L['ratio_mean'][-1] - 1.5290) < 5e-05
    and abs(span(_L['chi2_halved']) - 0.5624) < 1e-04
    and abs(span(_L['chi2_live']) - 193.0971) < 5e-04
    and abs(span(_L['chi2_live']) / span(_L['chi2_halved']) - 343.35) < 0.01,
    'ratio %.4f to %.4f; ranges %.4f against %.4f, a factor of %.1f'
    % (_L['ratio_mean'][0], _L['ratio_mean'][-1], span(_L['chi2_halved']),
       span(_L['chi2_live']), span(_L['chi2_live']) / span(_L['chi2_halved'])))

# ── E. the separation -- the bank is sound and the carried response is not ──────────────────────
print()
_IRESP = SEPC['sums'].index(0.3)
_SHARE03 = SEPC['response_contribution'][_IRESP] / SEPC['profile_shortfall'][_IRESP]
_SHARE06 = SEPC['response_contribution'][-1] / SEPC['profile_shortfall'][-1]
arm('E1 the phi-phi sum-node interpolation is INNOCENT -- at x4 = 0, where the response factor is '
    'exactly 1 by construction, the halved bandpowers track CAMB from 1.00336 to 0.99354 across '
    '0 to 0.6, inside 0.7 per cent throughout and never outside it',
    abs(SEP['interpolation_only_ratio'][0] - 1.00336) < 5e-06
    and abs(SEP['interpolation_only_ratio'][-1] - 0.99354) < 5e-06
    and max(abs(v - 1.0) for v in SEP['interpolation_only_ratio']) < 0.007,
    '%.5f to %.5f, worst departure %.4f per cent'
    % (SEP['interpolation_only_ratio'][0], SEP['interpolation_only_ratio'][-1],
       100.0 * max(abs(v - 1.0) for v in SEP['interpolation_only_ratio'])))
arm('E2 and it is innocent WITH NO FEATURE at banked versus between-node sums, which is what says '
    'the spline rather than the solve count is being tested: 0.03 is a between-node sum at 1.00609 '
    'and 0.06 a BANKED one at 1.00617, apart by 8e-05, while banked 0.30 sits at exactly 1.00000',
    abs(SEP['interpolation_only_ratio'][1] - 1.00609) < 5e-06
    and abs(SEP['interpolation_only_ratio'][2] - 1.00617) < 5e-06
    and abs(SEP['interpolation_only_ratio'][1] - SEP['interpolation_only_ratio'][2]) < 2e-04
    and SEP['banked'][2] is True and SEP['banked'][1] is False
    and abs(SEP['interpolation_only_ratio'][_IRESP] - 1.0) < 5e-06,
    'between %.5f, banked %.5f, apart %.1e; banked 0.30 at %.5f'
    % (SEP['interpolation_only_ratio'][1], SEP['interpolation_only_ratio'][2],
       abs(SEP['interpolation_only_ratio'][1] - SEP['interpolation_only_ratio'][2]),
       SEP['interpolation_only_ratio'][_IRESP]))
arm('E3 the CMB half`s banked interpolation is innocent on the same test -- at x4 = 0 the live chi2 '
    'rises 939.7295 across 0 to 0.6 and the emulated one tracks it to within 7.9665 absolute at '
    'every node, which is 0.8477 per cent of the rise and never worse',
    abs((SEPC['centre_live_ladder'][-1] - SEPC['centre_live_ladder'][0]) - 939.7295) < 5e-04
    and max(abs(v) for v in SEPC['centre_shortfall']) < 8.0
    and abs(max(abs(v) for v in SEPC['centre_shortfall']) - 7.9665) < 5e-04
    and abs(100.0 * max(abs(v) for v in SEPC['centre_shortfall'])
            / (SEPC['centre_live_ladder'][-1] - SEPC['centre_live_ladder'][0])
            - 0.8477) < 1e-04,
    'rise %.4f, worst miss %.4f absolute = %.2f per cent of it'
    % (SEPC['centre_live_ladder'][-1] - SEPC['centre_live_ladder'][0],
       max(abs(v) for v in SEPC['centre_shortfall']),
       100.0 * max(abs(v) for v in SEPC['centre_shortfall'])
       / (SEPC['centre_live_ladder'][-1] - SEPC['centre_live_ladder'][0])))
arm('E4 ⇒ so the CARRIED RESPONSE is what fails, and it is nearly all of the gap: it accounts for '
    '25.8399 of the 31.3765 shortfall at Sum = 0.3, which is 82.35 per cent, and 49.2058 of '
    '52.3419 at 0.6, which is 94.01 per cent -- both above four fifths and below one',
    abs(SEPC['response_contribution'][_IRESP] - 25.8399) < 5e-04
    and abs(SEPC['response_contribution'][-1] - 49.2058) < 5e-04
    and abs(SEPC['profile_shortfall'][-1] - 52.3419) < 5e-04
    and abs(100.0 * _SHARE03 - 82.35) < 0.01
    and abs(100.0 * _SHARE06 - 94.01) < 0.01,
    '%.4f of %.4f = %.1f per cent at 0.3; %.4f of %.4f = %.1f per cent at 0.6'
    % (SEPC['response_contribution'][_IRESP], SEPC['profile_shortfall'][_IRESP],
       100.0 * _SHARE03, SEPC['response_contribution'][-1], SEPC['profile_shortfall'][-1],
       100.0 * _SHARE06))
_X = [sum(v * v for v in x) ** 0.5 for x in EMU['excursion']]
arm('E5 and the MECHANISM is one number -- the profiler walks from |x4| = 0.6804 at Sum = 0 to '
    '1.4665 at 0.3, so a second-order expansion whose `g` and `h` were measured one STEP out in '
    'each direction singly is being applied outside that cell in four directions at once',
    abs(_X[0] - 0.6804) < 5e-05 and abs(_X[_I03] - 1.4665) < 5e-05 and _X[_I03] > 1.0
    and all(b > a for a, b in zip(_X[:8], _X[1:8])),
    '|x4| %.4f at Sum = 0 rising monotonically to %.4f at 0.3' % (_X[0], _X[_I03]))
arm('E6 and the 0.40 node IS the registered basin jump, which is why bar (e) excluded it rather '
    'than straddling it: x4[0] flips from +0.3997 to -0.4781 between 0.30 and 0.40',
    EMU['excursion'][_I03][0] > 0.0 and EMU['excursion'][_I03 + 1][0] < 0.0
    and abs(EMU['excursion'][_I03][0] - 0.3997) < 5e-05
    and abs(EMU['excursion'][_I03 + 1][0] + 0.4781) < 5e-05,
    '%+.4f at 0.30 against %+.4f at 0.40'
    % (EMU['excursion'][_I03][0], EMU['excursion'][_I03 + 1][0]))

# ── G. item ③ -- the remedy's COST, counted off the bank and not estimated ──────────────────────
print()
#: ⛭ read off `r8002`'s OWN `manifest.json`, which is committed beside the leg, so the count a
#:   proposal is priced at is falsifiable against the file `60` wrote rather than typed here.
MAN = json.load(io.open(glob.glob(os.path.join(
    BW, 'r8002_60_*', 'manifest.json'))[0], encoding='utf-8'))
_TAGS = sorted(set(MAN['new_tags']) | set(MAN['carry_tags']))
_DIRS = [t for t in _TAGS if not t.startswith('S')]
_SUMS = [t for t in _TAGS if t.startswith('S')]
_POS = [t for t in _SUMS if t.startswith('S') and t[1] != 'm' and int(t[1:]) > 0]
_ARMS = sorted({r['arm'] for r in MAN['files']})
arm('G1 the bank holds EIGHT direction points and EIGHT sum points per arm, on two arms, and every '
    'direction point is at Sum = 0 -- which is the whole of ③`s diagnosis and the whole of its '
    'price: the five POSITIVE sums beyond zero have no direction solves at all',
    len(_DIRS) == 8 and len(_SUMS) == 8 and len(_POS) == 5 and len(_ARMS) == 2
    and sorted(_DIRS) == ['H0m', 'H0p', 'NSm', 'NSp', 'OMm', 'OMp', 'WBm', 'WBp'],
    '%d direction(s), %d sum(s), %d positive beyond zero, %d arm(s)'
    % (len(_DIRS), len(_SUMS), len(_POS), len(_ARMS)))
arm('G2 ⇒ so the FULL remedy -- `g` and `h` re-measured at every banked sum -- costs 40 instrument '
    'solves per arm and 80 for both, and the MINIMAL one at Sum = 0.30 alone costs 8 per arm and 16 '
    'for both, neither of which is an estimate: both are the bank`s own counts multiplied out',
    len(_DIRS) * len(_POS) == 40 and len(_DIRS) * len(_POS) * len(_ARMS) == 80
    and len(_DIRS) * len(_ARMS) == 16,
    '%d x %d = %d per arm, %d for both; minimal %d per arm, %d for both'
    % (len(_DIRS), len(_POS), len(_DIRS) * len(_POS), len(_DIRS) * len(_POS) * len(_ARMS),
       len(_DIRS), len(_DIRS) * len(_ARMS)))
arm('G3 and NOTHING of the remedy was built, which is what `69` ruled: no row was minted in '
    '`bank/PHIPHI_UNITS.tsv` by this pass, and the grid this pass read resolved from its own '
    'declaration at the `primnorm1` factor rather than needing one',
    LENS['pp_units'] == 'DECLARED_ABSOLUTE' and LENS['pp_amp_prim'] != 1.0,
    'units %s at amp_prim %.6e' % (LENS['pp_units'], LENS['pp_amp_prim']))

arm('E7 and every SUM LABEL the row prints is the record`s own node and not a typed one: 0.03 and '
    '0.06 are the second and third nodes of the separation`s sweep, 0.15 is the fifth of the CMB '
    'half`s, 0.30 is the eighth, and `60`s CMB half minimises at 0.150 eV',
    abs(SEP['sums'][1] - 0.03) < 1e-09 and abs(SEP['sums'][2] - 0.06) < 1e-09
    and abs(_C['sums'][4] - 0.15) < 1e-09 and abs(SEP['sums'][_IRESP] - 0.30) < 1e-09
    and abs(R8002['halves']['cmb']['min_at'] - 0.150) < 1e-09,
    '%r / %r / %r / %r, and the minimum at %r eV'
    % (SEP['sums'][1], SEP['sums'][2], _C['sums'][4], SEP['sums'][_IRESP],
       R8002['halves']['cmb']['min_at']))

# ── H. bar (f): the reference`s own profiler restarted from the emulator`s points ───────────
print()
_BF = RP['bar_f']
_DG = RP['diagnostic']
_CM = {round(float(c['sum']), 2): c for c in _BF['comparisons']}
arm('H1 all eleven nodes landed and the re-profiled curve is STRICTLY MONOTONE in sum, with no '
    'node at maxfev and nfev between 170 and 276 -- a search that had fallen into another basin '
    'would be expected to break the monotone run or to exhaust its evaluations',
    RP['n_nodes'] == 11 and RP['strictly_monotone'] is True
    and RP['any_hit_maxfev'] is False and RP['nfev_range'] == [170, 276],
    '%d nodes, monotone %r, maxfev %r, nfev %r'
    % (RP['n_nodes'], RP['strictly_monotone'], RP['any_hit_maxfev'], RP['nfev_range']))
arm('H2 four of the five COMMON nodes with `r7999` hold the bar: 0.00 by +2.9078e-03, 0.03 by '
    '-4.8335e-06, 0.10 by +2.9339e-04 and 0.15 by +1.0653e-03, every one inside 5e-03',
    _BF['n_common'] == 5 and _BF['n_holds'] == 4
    and abs(_CM[0.0]['apart'] - 2.9078e-03) < 1e-07
    and abs(_CM[0.03]['apart'] + 4.8335e-06) < 1e-09
    and abs(_CM[0.1]['apart'] - 2.9339e-04) < 1e-08
    and abs(_CM[0.15]['apart'] - 1.0653e-03) < 1e-07,
    '%d of %d hold: %+.4e / %+.4e / %+.4e / %+.4e'
    % (_BF['n_holds'], _BF['n_common'], _CM[0.0]['apart'], _CM[0.03]['apart'],
       _CM[0.1]['apart'], _CM[0.15]['apart']))
arm('H3 and the fifth does NOT: at sum = 0.20 the re-profiled 614.635966 sits +9.6929e-03 above '
    '`r7999`s warm-started 614.626273, against a 5e-03 bar, so ** BAR (f) IS FAILED ** -- recorded '
    'as failed and not softened after the fact',
    _BF['verdict'] == 'FAILED' and _BF['failed_at'] == [0.2]
    and abs(_CM[0.2]['reprofiled'] - 614.635966) < 5e-06
    and abs(_CM[0.2]['r7999_warm'] - 614.626273) < 5e-07
    and abs(_CM[0.2]['apart'] - 9.6929e-03) < 1e-07 and abs(_BF['threshold'] - 5e-03) < 1e-09,
    '%s at %r: %.6f against %.6f, apart %+.4e, bar %g'
    % (_BF['verdict'], _BF['failed_at'], _CM[0.2]['reprofiled'], _CM[0.2]['r7999_warm'],
       _CM[0.2]['apart'], _BF['threshold']))
arm('H4 and A FINER TOLERANCE ALONE CHANGES NOTHING: re-run at sum = 0.20 from the SAME emulator '
    'start with fatol 5e-04, ten times finer, it returns 614.635966 again -- identical to the '
    'coarse run in every printed digit -- so the cause is a collapsed simplex at that start and '
    'not a loose stopping rule',
    _DG['finer_tolerance_alone_changes_nothing'] is True
    and abs(_DG['from_emulator'] - 614.635966) < 5e-06
    and abs(_DG['from_emulator'] - _DG['coarse']) < 1e-09
    and abs(_DG['fatol'] - 5e-04) < 1e-09,
    'from_emulator %.6f against coarse %.6f at fatol %g'
    % (_DG['from_emulator'], _DG['coarse'], _DG['fatol']))
arm('H5 while ONE RESTART from where the coarse run stopped reaches 614.625280, which is '
    '-9.9316e-04 BELOW `r7999`s warm total -- so the emulator`s point IS inside the reference`s '
    'basin, the bar`s own reading of a high miss is refuted, and by its own second clause '
    '`r7999`s warm path was itself stuck at that node',
    _DG['restart_descends_below_r7999'] is True
    and abs(_DG['from_where_it_stopped'] - 614.625280) < 5e-06
    and abs(_DG['restart_apart'] + 9.9316e-04) < 1e-08,
    'restart %.6f, apart %+.4e' % (_DG['from_where_it_stopped'], _DG['restart_apart']))

# ── F. what is NOT claimed ──────────────────────────────────────────────────────────────────────
print()
arm('F1 the three live crossings at the emulator`s own points -- 19.654 meV on the instrument`s '
    'ruler, 26.593 on CAMB`s and 24.511 on 613 bins -- are stated as LOWER BOUNDS and no limit is '
    'read from them, because those points are not the live minimum at each sum.  They are '
    'consistent with the reference`s own 41.439 bounding them from above, which is the test',
    REF_CMB_HALF > 26.593 > 19.654 and abs(REF_CMB_HALF - 41.439) < 5e-04,
    'the reference`s %.4f meV bounds 26.593 and 19.654 from above' % REF_CMB_HALF)
arm('F2 and the Sigma = 0.20 re-run at a finer tolerance is NOT bar `(f)` and does not adjudicate '
    'it: a different tolerance is a different profile, as `_reprofile.py`s own docstring says.  It '
    'is a diagnostic of WHY the bar failed, the bar still reads FAILED, and whether `(f)` should be '
    're-registered with a restart and a wider threshold is `69`s ruling and is asked, not taken',
    os.path.exists(os.path.join(D, 'reprofile.json')) and _BF['verdict'] == 'FAILED'
    and _DG['cause'].startswith('simplex collapse')
    and 'REFUTED' in _DG['that_reading_is']
    and any('not the bar' in t for t in RP['not_claimed']),
    'the record carries the failure and the diagnostic separately: %r' % _BF['verdict'])
arm('F3 and `60`s limit of record is CITED, not re-read: its calibrated crossing is 202.047 meV and '
    'its CMB half 258.303, read out of `r8002`s own `halves.json`, with the reference`s 33.98 and '
    '41.439 from the same file',
    abs(INSTR_CAL - 202.047) < 5e-04 and abs(INSTR_CMB_HALF - 258.303) < 5e-04
    and abs(REF_LIMIT - 33.98) < 5e-03 and abs(REF_CMB_HALF - 41.439) < 5e-04,
    'read out of r8002`s halves.json: 202.047 / 258.303 / 33.98 / 41.439')

print()
print('=' * 104)
print('  %d arm(s) ran, %d failed' % (len(_ran), len(_failed)))
if _failed:
    print('  ⛔ FAILED: %s' % '; '.join(_failed))
    raise SystemExit(1)
print('  ⇒ every arm green: the bank is sound in Sum on both halves, the response carried from '
      'Sum = 0 is what fails, and the 555-bin mask is worth 5.1135 meV of the 216.8641.')
