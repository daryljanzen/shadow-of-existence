# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE LIMIT OF RECORD ON `nuhier`, ON THE FIRST SINGLE-INSTRUMENT ASSEMBLY THIS LINE HAS READ
ONE ON -- AND IT MOVES OUTWARD BY MORE THAN ITS OWN FISHER WIDTH, BECAUSE THE MINIMUM ITSELF WALKS
FROM `0.060` TO `0.150` eV.

COMPUTES: nothing physical.  It reads `r7996` item ②'s record -- three legs of the SAME limit read,
each `r7884`'s own module with its four bank directories re-pointed, each width `r7972`'s own Fisher
block with its assembly re-pointed -- and it checks their teeth.  No spectrum, no reference solve,
and no arithmetic of its own beyond binding a difference to a local before pinning it.

** THE THREE LEGS AND WHAT SEPARATES THEM. **  `control` is `r7884`'s four banks; `repaired` is this
revision's re-solve of all four with the nine recombination switches at their defaults; and
`lensonly` holds the CONTROL's CMB pair with the REPAIRED lensing pair, so that `repaired` minus
`lensonly` is the CMB half's contribution and `lensonly` minus `control` is the lensing half's.  The
two halves ADD to the whole move exactly, which is what makes the split a partition rather than two
estimates of one thing.

** IT PINS AS RESULTS: ** the calibrated crossing at `142.41785401`, `133.46655052` and
`213.48083061` meV; `Σ_min` at `0.060`, `0.060` and `0.150` eV; the minimised column, which is an
ENVELOPE crossing and never a limit, at `123.72486139`, `115.18519921` and `202.15325473`; the
halved Fisher width at `0.051330540817`, `0.051656536058` and `0.016923399063` eV; `r7972`'s four
terms on each leg, each closing on the gap to zero; and the move's split into `+80.01428009` meV of
CMB half and `-8.95130349` of lensing half.

=> ** Ⓓ① HELD AND IT WAS THE STRONG CALL: ** `LOCATION` moves, by `+90.0` meV -- the profile's own
minimum walking from `0.060` to `0.150` eV, registered in `PREDICTION.md` and pushed before any of
these numbers existed.
=> ** Ⓓ② IS REFUTED AND SO IS THE REASONING UNDER IT: ** the crossing moves `+71.06297660` meV
against the control's own width of `51.33054` -- `1.384` of one.  `Ⓓ②` argued that sub-per-cent
repairs on the RULERS cannot shift a limit whose width the DATA sets.  The move does not come
through the rulers at all: it is the minimum relocating.
⌗ *And the lensing half is NOT negligible -- `-8.951` meV, `12.60` per cent of the move, against a
one-point probe that had measured the nine moving a lensing bandpower by `3.09e-04` relative.  A
third leg was run precisely so that this number exists instead of an assumption.*
⚠ ** THE WHOLE READ IS CONDITIONAL, as the module says in every run: ** `r7879` requires the
validation on BOTH fitters and `r7882` is one of them.  Until `cc66`'s second fit returns, nothing
here is settled -- and this receipt pins the FIGURES and their arithmetic, not their standing.
"""
import glob
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7996 = glob.glob(os.path.join(BW, 'r7996_60_*'))[0]
R7972 = glob.glob(os.path.join(BW, 'r7972_60_*'))[0]

RAN, FAILS = [], []


def check(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


REC = json.load(io.open(os.path.join(R7996, 'limit_of_record.json'), encoding='utf-8'))
PROBE = json.load(io.open(os.path.join(R7996, 'pp_probe.json'), encoding='utf-8'))
LOC72 = json.load(io.open(os.path.join(R7972, 'location.json'), encoding='utf-8'))
DEC = REC['decomposition']
COL = REC['columns']
SPL = REC['split']

print('\n  ' + '=' * 96)
print('  P15 — the limit of record on nuhier: 213.48 meV, and the minimum walks to 0.150 eV')
print('  ' + '=' * 96 + '\n')

# ------------------------------------------------------------------- Ⓒ the binding control first
print('  Ⓒ the binding control: three legs of ONE read, differing in banks and nothing else')
check('Ⓒ① the record carries exactly three legs and the driver ran them as one comparison: '
      '`control`, `lensonly` and `repaired`, on one module, one eleven-node coarse set, one '
      'closure and one set of lensing units — so a difference between them is the banks',
      sorted(REC['legs']) == ['control', 'lensonly', 'repaired']
      and len({REC['legs'][k]['lensing_units'] for k in REC['legs']}) == 1,
      'units %s on all three' % REC['legs']['control']['lensing_units'])
_cm = set(REC['legs']['control']['asked_banks'].values())
_rp = set(REC['legs']['repaired']['asked_banks'].values())
_lo = set(REC['legs']['lensonly']['asked_banks'].values())
check('Ⓒ② and the THIRD leg is what makes the split a partition: `control` and `repaired` share NO '
      'bank, while `lensonly` takes its CMB pair from `control` and its lensing pair from '
      '`repaired`. ⌗ *Without that overlap the two differences would be two readings of the move '
      'and not two parts of it*',
      (_cm & _rp) == set()
      and all(REC['legs']['lensonly']['asked_banks'][k]
              == REC['legs']['control']['asked_banks'][k] for k in ('carry_pol', 'new_pol'))
      and all(REC['legs']['lensonly']['asked_banks'][k]
              == REC['legs']['repaired']['asked_banks'][k] for k in ('carry_pp', 'new_pp')),
      'control∩repaired %d bank(s); lensonly takes its CMB pair from control and its lensing pair '
      'from repaired, by name' % len(_cm & _rp))
check('Ⓒ③ the REPAIRED assembly is pure on ONE instrument where the control is a COMPOSITE of two '
      '— the first single-instrument assembly this line has read a limit on, read off each point`s '
      'own recorded blob and not off the directory it sits in',
      REC['legs']['repaired']['pure_instrument'] is True
      and REC['legs']['control']['pure_instrument'] is False
      and len(REC['legs']['repaired']['instrument_blob_counts']) == 1
      and len(REC['legs']['control']['instrument_blob_counts']) > 1,
      'repaired %d blob(s), control %d, lensonly %d'
      % (len(REC['legs']['repaired']['instrument_blob_counts']),
         len(REC['legs']['control']['instrument_blob_counts']),
         len(REC['legs']['lensonly']['instrument_blob_counts'])))

# ------------------------------------------------------------------------------ Ⓛ the two columns
print('\n  Ⓛ the crossings, both treatments named, neither quoted alone')
_cal_c = float(COL['calibrated']['control']['crossing_meV'])
_cal_l = float(COL['calibrated']['lensonly']['crossing_meV'])
_cal_r = float(COL['calibrated']['repaired']['crossing_meV'])
check('Ⓛ① the CALIBRATED crossing is `142.41785401` meV on the control leg',
      abs(_cal_c - 142.41785401) < 5e-06, '%.8f' % _cal_c)
check('Ⓛ② and `133.46655052` meV on the lensonly leg', abs(_cal_l - 133.46655052) < 5e-06,
      '%.8f' % _cal_l)
check('Ⓛ③ and `213.48083061` meV on the repaired leg — the limit of record this item was ordered '
      'to read', abs(_cal_r - 213.48083061) < 5e-06, '%.8f' % _cal_r)
_min_c = float(COL['calibrated']['control']['min_at'])
_min_r = float(COL['calibrated']['repaired']['min_at'])
check('Ⓛ④ `Σ_min` sits at `0.060` eV on the control and at `0.150` on the repaired leg',
      abs(_min_c - 0.060) < 1e-09 and abs(_min_r - 0.150) < 1e-09,
      '%.3f -> %.3f eV' % (_min_c, _min_r))
_mini_c = float(COL['minimised']['control']['crossing_meV'])
_mini_l = float(COL['minimised']['lensonly']['crossing_meV'])
_mini_r = float(COL['minimised']['repaired']['crossing_meV'])
check('Ⓛ⑤ the MINIMISED column is carried beside it and never alone — `123.72486139`, '
      '`115.18519921` and `202.15325473` meV — and it is an ENVELOPE crossing and never a limit, '
      'which is `r7870``s own rule for the file this read imports',
      abs(_mini_c - 123.72486139) < 5e-06 and abs(_mini_l - 115.18519921) < 5e-06
      and abs(_mini_r - 202.15325473) < 5e-06,
      '%.8f / %.8f / %.8f' % (_mini_c, _mini_l, _mini_r))
_mono = REC['closure_health']['monotonic_above_min_everywhere']
check('Ⓛ⑥ and every leg and column reached the closure`s FIXED POINT inside the passes allowed, '
      'with no profile dipping anywhere above its minimum — so each crossing is read on a monotone '
      'rise', _mono is True
      and all(max(v) < REC['closure_health']['max_passes_allowed']
              for v in REC['closure_health']['passes_calibrated_minimised'].values()),
      'passes %s' % REC['closure_health']['passes_calibrated_minimised'])

# -------------------------------------------------------------------------- Ⓖ the decomposition
print('\n  Ⓖ the gap to the reference`s 33.98026 meV, decomposed as `r7972` decomposed it')
_ident = abs((LOC72['decomposition']['width_meV'] + LOC72['decomposition']['nonlinearity_meV'])
             - (LOC72['rows']['instrument']['rise_meV']
                - LOC72['rows']['reference']['gaussian_rise_meV']))
check('Ⓖ⓪ the decomposition`s identity is checked on `r7972``s OWN record before it is used — '
      '`width + nonlinearity = rise_instrument - gaussian_rise_reference` — so the pair can be read '
      'off a profile at all', _ident < 1e-09, 'to %.3e meV' % _ident)
_loc_c = float(DEC['control']['location_meV'])
_loc_r = float(DEC['repaired']['location_meV'])
check('Ⓖ① LOCATION is `60.0` meV on the control and `150.0` on the repaired leg',
      abs(_loc_c - 60.0) < 1e-09 and abs(_loc_r - 150.0) < 1e-09,
      '%.1f -> %.1f meV' % (_loc_c, _loc_r))
_bnd = float(DEC['control']['boundary_meV'])
check('Ⓖ② BOUNDARY is `41.24678846` meV on EVERY leg, because it is the reference`s own shortfall '
      'alone and this revision changed nothing on the reference side',
      abs(_bnd - 41.24678846) < 5e-06
      and len({round(float(DEC[k]['boundary_meV']), 9) for k in DEC}) == 1,
      '%.8f on all %d' % (_bnd, len(DEC)))
_wid_c = float(DEC['control']['width_meV'])
_wid_r = float(DEC['repaired']['width_meV'])
check('Ⓖ③ WIDTH goes `9.20418171` -> `-47.39053020` meV, changing SIGN, because the repaired '
      'assembly`s Fisher width is narrower than the reference`s own',
      abs(_wid_c - 9.20418171) < 5e-06 and abs(_wid_r - (-47.39053020)) < 5e-06,
      '%.8f -> %.8f' % (_wid_c, _wid_r))
_nln_c = float(DEC['control']['nonlinearity_meV'])
_nln_r = float(DEC['repaired']['nonlinearity_meV'])
check('Ⓖ④ and NONLINEARITY goes `-2.01337223` -> `35.64431628` meV, also changing sign — the '
      'repaired profile rising far above the Gaussian its own curvature would draw',
      abs(_nln_c - (-2.01337223)) < 5e-06 and abs(_nln_r - 35.64431628) < 5e-06,
      '%.8f -> %.8f' % (_nln_c, _nln_r))
_closes = max(float(DEC[k]['closes_meV']) for k in DEC)
check('Ⓖ⑤ and the four terms CLOSE on the gap on every leg, to under `1e-09` meV, so they are a '
      'partition of it and not a ranking of causes', _closes < 1e-09, 'worst %.3e meV' % _closes)
_gap_r = float(DEC['repaired']['gap_meV'])
check('Ⓖ⑥ the repaired leg`s gap to the reference is `179.50057454` meV',
      abs(_gap_r - 179.50057454) < 5e-06, '%.8f' % _gap_r)

# ------------------------------------------------------------------------------ Ⓗ the split
print('\n  Ⓗ which half of the instrument carries the move')
_tot = float(SPL['total_meV'])
_cmb = float(SPL['cmb_half_meV'])
_len = float(SPL['lensing_half_meV'])
check('Ⓗ① the whole move is `+71.06297660` meV', abs(_tot - 71.06297660) < 5e-06, '%+.8f' % _tot)
check('Ⓗ② the CMB half is `+80.01428009` meV and the lensing half `-8.95130349`, and they ADD to '
      'the whole move to under `1e-09` — a partition, because the third leg shares one pair with '
      'each of the others',
      abs(_cmb - 80.01428009) < 5e-06 and abs(_len - (-8.95130349)) < 5e-06
      and float(SPL['closes_meV']) < 1e-09,
      '%+.8f + %+.8f, closing to %.3e' % (_cmb, _len, float(SPL['closes_meV'])))
_pp = PROBE['nine_on_against_nine_off']['bandpowers']['max_rel']
check('Ⓗ③ and the lensing half was NOT assumed small: one point solved twice on one tree, nine '
      'switches on and nine off, moved its bandpowers by `3.0937e-04` relative, which is why the '
      'third leg was run at all', abs(_pp - 3.0937e-04) < 5e-08, '%.6e' % _pp)

# --------------------------------------------------------------- Ⓓ the registered calls as they fell
print('\n  Ⓓ the registered calls, as they fell')
_dloc = _loc_r - _loc_c
check('Ⓓ① HELD: location DOES move, by `+90.0` meV — registered in `PREDICTION.md` and pushed '
      'before the number existed, with the negative stated as location holding at `0.060` to '
      'within `0.002`', abs(_dloc - 90.0) < 1e-09, '%+.1f meV' % _dloc)
_sig_c = float(REC['legs']['control']['sigma_marginalised_eV'])
_sig_r = float(REC['legs']['repaired']['sigma_marginalised_eV'])
check('Ⓓ② REFUTED, and the record says so in its own `refuted` map: the crossing moves by MORE '
      'than the control`s own halved Fisher width, `0.051330540817` eV, and the repaired leg`s is '
      '`0.016923399063` — narrower by three — so the premise that the width is set by the data '
      'while the repairs touch only the rulers does not survive either',
      'Ⓓ②' in ' '.join(REC['refuted'].keys())
      and abs(_sig_c - 0.051330540817) < 1e-09 and abs(_sig_r - 0.016923399063) < 1e-09,
      '%.12f -> %.12f eV, a factor %.2f' % (_sig_c, _sig_r, _sig_c / _sig_r))
_sig_meV = 1000.0 * _sig_c
_ratio = abs(_tot) / _sig_meV
check('Ⓓ②ᵇ and the size of that refusal is pinned, not merely stated: the move is `1.3844` of the '
      'control`s own halved Fisher width — `71.06297660` meV against `51.33054082` — so the bound '
      '`Ⓓ②` registered is missed by nearly half as much again, and the figure every citing sentence '
      'prints is the one this arm would fail on',
      abs(_ratio - 1.3844) < 5e-05 and abs(_sig_meV - 51.33054082) < 5e-06,
      '%.8f / %.8f = %.6f' % (abs(_tot), _sig_meV, _ratio))
check('Ⓓ④ REFUTED as registered and restated on the statistic the object HAS: it asked for the '
      'chains` convergence and there are no chains — this limit is a profile over a closed '
      'envelope — so the closure`s own health is what is reported',
      any(k.startswith('Ⓓ④') for k in REC['refuted']),
      'refuted in the record: %s' % ' '.join(sorted(k.split(' ')[0] for k in REC['refuted'])))
_resc = abs(float(REC['axis_note']['legs']['repaired']['rescale_meV']))
check('Ⓓ⑤ the `93.14`/`92.985` axis note is carried beside every figure: the rescale is `0.35502` '
      'meV on the repaired crossing, which against a `71.06` meV move is the SMALLER of the two '
      'corrections by a factor of two hundred — where on the control leg alone it would have been '
      'the larger', abs(_resc - 0.35502) < 5e-06,
      '%.5f meV against %.5f' % (_resc, abs(_tot)))
_here = float(REC['axis_note']['ev_per_omnuh2_here'])
_camb = float(REC['axis_note']['ev_per_omnuh2_reference'])
#: ⚠ ** `92.98510750` IS NO LONGER CALLED THE REFERENCE'S OWN -- CORRECTED AT `r8028+60`, ON
#:   `r8027` (69)'s RULING. **  *It is `r7983`'s LADDER STATISTIC (the reciprocal mean of
#:   `ω_ν/Σ` over four rungs of a `'degenerate'` build), and the reference's actual conversion
#:   under the build this limit's comparison runs is `93.035377` to `93.042077`, drifting with Σ.
#:   The banked value below is NOT edited: it is what this revision read, and a revision
#:   directory is a record.  What is corrected is the SENTENCE, which called a ladder statistic
#:   the reference's own figure -- and the axis note it carries is now an INTERVAL.*
check('Ⓓ⑤ᵇ and the two axes are named, not implied: `93.14000` eV per `ω_ν h²` on this side '
      'against the `92.98510750` this revision read -- `r8028` corrects what that figure IS '
      '(`r7983``s ladder statistic, not the reference`s conversion, which is `93.035` to '
      '`93.042` and drifts) and the banked value stays as the record of what was read',
      abs(_here - 93.14) < 5e-06 and abs(_camb - 92.98510750) < 5e-07,
      '%.5f against %.8f' % (_here, _camb))

# ------------------------------------------------------------ Ⓕ what the width`s own module said
print('\n  Ⓕ the width`s own module, leg by leg')
_fg = REC['fisher_gates']
check('Ⓕ① the copy control and the PLATEAU gate pass on all three legs, so the width itself is '
      'sound wherever it is read',
      all(not (set(('Ⓕ⓿', 'Ⓛ⓵')) & set(_fg[k]['failed'])) for k in _fg),
      '; '.join('%s %s' % (k, _fg[k]['failed'] or 'clean') for k in sorted(_fg)))
check('Ⓕ② and the two gates that FAIL on the repaired leg fail by construction and are reported '
      'rather than repaired away: they compare the halved width against the profile curvature and '
      'the crossing of the bank `r7972` read, and this assembly`s minimum has walked. ⌗ *Making '
      'them pass would mean re-pinning them to the data they are there to test*',
      set(_fg['repaired']['failed']) == {'Ⓗ⓵', 'Ⓗ⓶'}
      and not _fg['control']['failed'] and not _fg['lensonly']['failed'],
      'repaired fails %s' % ' '.join(_fg['repaired']['failed']))

# ------------------------------------------------------------------------- Ⓩ the driver`s own state
print('\n  Ⓩ the record`s own state')
_ref = sorted(k.split(' ')[0] for k in REC['refuted'])
check('Ⓩ① the driver ran with nothing failed, and the calls it refuted are the TWO this receipt '
      'names — `Ⓓ②` and `Ⓓ④` — each restated by an arm that ran and passed. ⌗ *Named rather than '
      'counted: a count would pass on any two refusals, including two this receipt says nothing '
      'about*',
      REC['failed'] == [] and _ref == ['Ⓓ②', 'Ⓓ④'],
      '%d arm(s), %d failed, %d refuted'
      % (len(REC['ran']), len(REC['failed']), len(REC['refuted'])))
check('Ⓩ② and the reference`s crossing is the one of record, `33.980256063513636` meV, read '
      'through `r7972``s own row and not retyped here',
      abs(float(REC['reference_crossing_meV']) - 33.980256063513636) < 1e-09
      and abs(float(LOC72['rows']['reference']['crossing_meV'])
              - float(REC['reference_crossing_meV'])) < 1e-12,
      '%.12f' % float(REC['reference_crossing_meV']))

print('\n  ' + '=' * 96)
print('  %d arm(s); %d failed' % (len(RAN), len(FAILS)))
print('  ' + '=' * 96)
sys.exit(1 if FAILS else 0)
