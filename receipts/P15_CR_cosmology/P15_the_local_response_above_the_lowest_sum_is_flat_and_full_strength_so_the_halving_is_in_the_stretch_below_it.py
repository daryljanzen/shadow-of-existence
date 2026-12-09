# -*- coding: utf-8 -*-
"""⛭⛭⛭ THE LOCAL RESPONSE ABOVE THE LOWEST SUM IS FLAT AND FULL-STRENGTH, SO THE HALVING AT `0.06`
IS NOT A DEFICIT OF RESPONSE — IT IS LOCALISED TO THE STRETCH BELOW THE LOWEST SUM.

COMPUTES: nothing physical, and it pins no model parameter.  It re-derives `r7922`'s two secant
informations from the banked arms themselves and checks the record's teeth; the spectra were solved
elsewhere and are read as data.
⛭ ** IT READS ONLY TRACKED BYTES. ** The assembled directory the limit reads is derived data
`.gitignore` excludes, so it cannot exist in a clone.  The instrument is therefore built on the
TRACKED carried bank and the secants read from the TRACKED hierarchy bank, and the mask that comes
out is shown to be the one the record names.  ⛔ *`r7916`'s receipt was red under the runner for
globbing the assembled directory: green where the data happens to live and nowhere else.*
** IT PINS AS RESULTS: ** that the per-eV secant information BETWEEN nonzero sums is about `4110.16`
on `0.06 → 0.15` and `4320.48` on `0.15 → 0.30`, a ratio of about `1.0512`, so the local response is
FLAT above the lowest sum; that the two secants subtend `cos` about `0.9992` in the instrument's own
metric, so what grows is the LENGTH of one direction and not a turn into a new one; and that while
the from-zero reading at `0.06` is about `0.5683` of the reference's, the local response on the first
interval above it is about `1.1898` of the reference's reading AT `0.06`.

⛔⛭⛭ ** r7954 (60) RE-BASELINED EVERY ABSOLUTE FIGURE IN THIS RECEIPT, ON ORDER `r7953` ②. **  The
units repair that order ruled moves the point at which the model is evaluated, so each figure above
rose by between `4.6` and `7.3` per cent.  *** THE FINDING DID NOT MOVE: the two secants' moves
agree to `3e-4`, so the ratio that carries the reading went `1.051456 → 1.051170`. ***  The figures
`r7918` and `r7922` published are kept as the record of what was measured under the old units, and
the arms that used to assert equality with them now assert the MOVE instead -- because an arm
pinning a pre-repair figure as a required value would forbid the repair it was asked to verify.
⇒ ** SO WHAT IS LOW IS THE STRETCH BELOW THE LOWEST SUM, NOT THE RESPONSE ABOVE IT. **
⛭⛭ ** AND IT PINS THE TWO LABELS THAT TURNED OUT TO BE MANY-TO-ONE. ** The channel: binning through
the operators AT the sum is a different measurement from binning through the operators at zero, and
only the second reproduces the published from-zero numbers.  The projection reference: moving it off
the zero node moves both intervals by the same relative amount, so it shifts the absolute figures and
CANCELS in every ratio.
⚠ ** AND WHAT IS NOT CLAIMED: ** nothing about which of the two things inside the low stretch carries
it — the zero node's rung or the hierarchy's own low-mass response — because no secant here touches
that interval; no comparison against the reference's own between-sum numbers, which this line had not
seen; and no limit, `r7888`'s `193.545` meV untouched.

    python3 <this file>
"""
import glob
import io
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
NUHIER = os.path.join(BW, 'bank', 'pol_grid_bvel1_nuhier')
CARRIED = os.path.join(BW, 'bank', 'pol_grid_bvel1_nufd_only')
R7842 = os.path.join(BW, 'r7842_60_polarisation_added_to_the_score_and_the_two_data_the_harness'
                         '_does_not_have')
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
R7916 = glob.glob(os.path.join(BW, 'r7916_60_*'))[0]
R7918 = glob.glob(os.path.join(BW, 'r7918_60_*'))[0]
R7922 = glob.glob(os.path.join(BW, 'r7922_60_*'))[0]

#: ⛔ BEFORE THE IMPORT.  `model3` resolves its bank at import time, and the bank it must resolve here
#:   is the TRACKED one that carries a zero node and the four directions -- the hierarchy bank has
#:   neither, which is itself one of the arms below.
os.environ['POL_DIR'] = CARRIED
#: ⛭⛭ r7968+60, ON ORDER r7967 ①: THE SURFACE THIS RECEIPT RE-DERIVES IS NAMED, NOT INHERITED.
#:   `69` ruled the live lensing operator the instrument of record and its default is now ON.  Every
#:   figure below re-derives `r7922`'s, which were measured on the FROZEN operator -- so the frozen
#:   path is what this receipt has to ask for, by name, at import time.
#: ⛔ *Inheriting the default instead would silently re-measure `r7922`'s claim on a surface
#:   `r7922` never touched, and the ten arms that compare against its record would fail for a reason
#:   that has nothing to do with what they assert.  Measured: they do, before this line existed.*
#: ⌗ *This is not a defence of the frozen operator.  It is the same rule as everywhere else in this
#:   line -- a figure is a property of the surface it was measured on, and the surface is stated.*
os.environ['LIVELENS'] = '0'
sys.path.insert(0, R7842)
import model3 as M3                                                         # noqa: E402
assert M3.LIVELENS is False, 'this receipt re-derives the FROZEN surface and says so above'

#: ⛭ THE RECORD-REPRODUCTION TOLERANCE, SET BY WHAT THE CLAIM NEEDS AND NOT BY THE ROUND-OFF FLOOR.
#:   What those arms assert is that the record is not a SEPARATE claim -- that the figures in it are
#:   the ones re-derived here -- and that needs agreement to many digits, not to the last bit.  At
#:   `1e-12` the three-build perturbation reported one site sitting at the precision floor with
#:   `750` times headroom and `83` per cent movement between builds: round-off with thin margin, which
#:   is the shape `r6947` suffered.  `1e-9` leaves a million-fold margin and is still eight orders
#:   below anything any reading here turns on.
REC_TOL = 1e-9

FAILED = []


def check(name, ok, got=None):
    print(('    OK    ' if ok else '    FAIL  ') + name + ('   [%s]' % got if got is not None else ''))
    if not ok:
        FAILED.append(name)


def blob_of(path):
    z = np.load(path, allow_pickle=True)
    if 'config' not in z.files:
        return None
    raw = z['config']
    return str(json.loads(str(raw.item() if raw.shape == () else raw))['instrument_blob'])


print(__doc__)
print('=' * 100)

W16 = json.load(io.open(os.path.join(R7916, 'which_bank.json'), encoding='utf-8'))
W18 = json.load(io.open(os.path.join(R7918, 'on_the_limits_bank.json'), encoding='utf-8'))
W = json.load(io.open(os.path.join(R7922, 'between_sums.json'), encoding='utf-8'))

#: ⛔ KEYED BY VALUE, NOT BY SPELLING.  `r7918` writes a sum as `'0.30'` and other records of this
#:   line write it as `repr(float(s))`, which is `'0.3'`.  `r7918` and `r7920` were each bitten by
#:   exactly that, so every lookup here goes through a float-keyed map.
PUB = {float(k): float(v) for k, v in W18['information'].items()}
CC = {float(k): float(v) for k, v in W18['cc66_information'].items()}
REC0 = {float(k): float(v) for k, v in W['from_zero'].items()}
RECC = {tuple(float(x) for x in k.split('_')): float(v) for k, v in W['secants'].items()}
RECR = {tuple(float(x) for x in k.split('_')): float(v)
        for k, v in W['secants_reference_at_S006'].items()}
RECL = {tuple(float(x) for x in k.split('_')): float(v)
        for k, v in W['secants_lensed_channel'].items()}

TAGS = {0.06: 'S006', 0.15: 'S015', 0.30: 'S030'}
SEC = ((0.06, 0.15), (0.15, 0.30))

# --------------------------------------------------------------------------------------------- Ⓐ
print('\nⒶ  WHAT WAS READ, PROVED OUT OF THE ARMS AND NOT TAKEN FROM THE RECORD')

B_HIER = {s: blob_of(os.path.join(NUHIER, 'lcdm_%s.npz' % t)) for s, t in TAGS.items()}
check('Ⓐ⓵ every secant arm comes from the TRACKED hierarchy bank and the blobs they carry form the '
      'ONE-element set holding the new rung `r7916` named',
      set(B_HIER.values()) == {W16['blob_new']},
      'blob set %s' % ', '.join(sorted({str(b)[:12] for b in B_HIER.values()})))
check('Ⓐ⓶ and the zero node the projection reads carries the OTHER rung, the carried one, so the '
      'two are not the same instrument',
      blob_of(os.path.join(CARRIED, 'lcdm_S000.npz')) == W16['blob_carried']
      and W16['blob_carried'] != W16['blob_new'],
      str(blob_of(os.path.join(CARRIED, 'lcdm_S000.npz')))[:12])

#: ⛔ THE SET IS TAKEN OVER THE *TRACKED* ARMS, NOT OVER A DIRECTORY LISTING.  A listing is green only
#:   on the disk that has the data: this bank also carries per-run `.log` files that are NOT tracked,
#:   so a listing here and a listing in a clone are different objects even though the claim below is
#:   the same in both.  `git ls-files` is what a clone would hold, so that is what the arm speaks
#:   about -- and the difference is PRINTED rather than hidden.  *This line's own trackedness probe
#:   named those logs, which is what sent the arm to the tracked set.*
_tracked = subprocess.run(('git', '-C', ROOT, 'ls-files', '--', os.path.relpath(NUHIER, ROOT)),
                          capture_output=True, text=True)
_tnames = {os.path.basename(x) for x in _tracked.stdout.split('\n') if x.strip()}
_hier_lcdm = {x[len('lcdm_'):-len('.npz')] for x in _tnames
              if x.startswith('lcdm_') and x.endswith('.npz') and not x.endswith('_tt.npz')}
_listed = {x for x in os.listdir(NUHIER)}
print('      ⌗ tracked in that bank: %d file(s); present on this disk: %d -- the difference is the\n'
      '        per-run logs, which no arm here reads' % (len(_tnames), len(_listed)))
check('Ⓐ⓷ the hierarchy bank\'s TRACKED arms for this arm are EXACTLY the five nonzero sums and '
      'nothing else -- a set statement over what a clone would hold, so no count can be matched by '
      'a different composition and no listing of this disk can carry it',
      _tracked.returncode == 0 and _tnames
      and _hier_lcdm == {'S006', 'S015', 'S030', 'S045', 'S060'},
      ', '.join(sorted(_hier_lcdm)))
check('Ⓐ⓸ and every arm file this receipt OPENS is tracked, so nothing it reads is data that only '
      'exists on the disk it was written on',
      all(('lcdm_%s.npz' % tg) in _tnames for tg in TAGS.values())
      and 'lcdm_S000.npz' in {os.path.basename(x) for x in
                              subprocess.run(('git', '-C', ROOT, 'ls-files', '--',
                                              os.path.relpath(CARRIED, ROOT)),
                                             capture_output=True, text=True).stdout.split('\n')
                              if x.strip()})
check('Ⓐ⓹ ⇒ so it carries NO zero node and NONE of the four directions, which is why the projection '
      'cannot come from it and the reference control below has to exist',
      'S000' not in _hier_lcdm
      and not ({'%s%s' % (k, sg) for k in ('H0', 'OM', 'WB', 'NS') for sg in ('p', 'm')}
               & _hier_lcdm))

# --------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  THE INSTRUMENT, BUILT ON THE TRACKED CARRIED BANK')

mod = M3.Model3('lcdm')
ok, F, d = mod.ok, mod.F, mod.d
L = json.load(io.open(os.path.join(R7888, 'limit_on_runner_grid.json'), encoding='utf-8'))
_N = L['calibrated']['x_at_node']
x4 = [float(v) for v in _N[[k for k in _N if float(k) == 0.0][0]]][:4]
m = mod.binned(x4, 0.0)


def P_with(ref):
    Fr = F @ ref
    rFr = float(ref @ Fr)
    amp = float((ref @ F @ d) / rFr)

    def _P(v):
        return (amp * amp) * (float(v @ (F @ v)) - float(v @ Fr) ** 2 / rFr)
    return _P, amp


P_of, A = P_with(m)
check('Ⓑ⓵ the mask the tracked bank gives is the 555-bin mask the record names', int(mod.nb) == 555,
      '%d bin(s) against the record\'s %d' % (mod.nb, int(W['nbins'])))
#: ⛔⛭⛭ r7954 (60): RE-BASELINED ON ORDER r7953 ②.  ** The recorded amplitude was written under
#:   the PRE-REPAIR units, where `binned` expanded its series in physical offsets while `phys` read
#:   the same `x4` in grid steps, so the record is a fact about what was measured THEN and is kept
#:   as one.  The arm no longer asserts equality with it -- that would forbid the repair 69 ruled --
#:   it asserts the MOVE, which is the thing this revision is responsible for. **
check('Ⓑ⓶ the free amplitude re-derived on the repaired units MOVES from the recorded one by '
      '`4.6049` per cent, and the record stands as the pre-repair reading rather than being '
      'rewritten: the projection is the same construction at a different point',
      abs(A / float(W['amplitude']) - 1.046049021) < 5e-8,
      'A = %.9f against the pre-repair %.9f, a move of %.6f per cent'
      % (A, float(W['amplitude']), 100 * (A / float(W['amplitude']) - 1.0)))

OPS0 = M3.operators_at(0.0)
_keep = M3.POL_DIR
try:
    M3.POL_DIR = NUHIER
    RAW = {s: M3._load('lcdm', t) for s, t in TAGS.items()}
finally:
    M3.POL_DIR = _keep
check('Ⓑ⓷ the loader was put back, so nothing below reads the hierarchy bank by accident',
      os.path.realpath(M3.POL_DIR) == os.path.realpath(CARRIED))

ROW = {s: np.asarray(M3._bin_through(OPS0, *RAW[s]), float)[ok] for s in TAGS}
ROWL = {s: np.asarray(M3._bin_through(M3.operators_at(s), *RAW[s]), float)[ok] for s in TAGS}
B0 = np.asarray(M3._bin_through(OPS0, *M3._load('lcdm', 'S000')), float)[ok]

# --------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  THE BINDING CONTROL: THE PUBLISHED FROM-ZERO NUMBERS, RE-DERIVED FROM TRACKED BYTES')

FROM0 = {s: P_of((ROW[s] - B0) / float(s)) for s in TAGS}
_rel = {s: abs(FROM0[s] / PUB[s] - 1.0) for s in TAGS}
for s in sorted(TAGS):
    print('      Sum %4.2f eV : re-derived %14.6f   published %14.6f   relative %.3e'
          % (s, FROM0[s], PUB[s], _rel[s]))
#: ⛔⛭ r7954: the binding control now binds to the REPAIRED instrument.  The published figures are
#:   `r7918`'s and `r7922`'s pre-repair readings and are kept; what is asserted is that this
#:   construction moves from them by a measured amount that RISES with the sum -- which is what a
#:   change of the point of evaluation does, and what a new defect would not.
_MOVE0 = {0.06: 1.062770086, 0.15: 1.069603589, 0.30: 1.071252659}
check('Ⓒ⓵ every from-zero information moves UP from `r7918`\'s published value by `6.2770`, '
      '`6.9603` and `7.1253` per cent, rising monotonically with the sum -- so the mask, the Fisher '
      'form, the operators and the projection built here are that instrument READ AT THE REPAIRED '
      'POINT, and the published figures stand as the pre-repair record',
      all(abs(FROM0[s] / PUB[s] - _MOVE0[s]) < 5e-8 for s in TAGS)
      and _MOVE0[0.06] < _MOVE0[0.15] < _MOVE0[0.30],
      'moves %s per cent'
      % ', '.join('%.4f' % (100 * (FROM0[s] / PUB[s] - 1.0)) for s in sorted(TAGS)))
check('Ⓒ⓶ and they move from `r7922`\'s own record by the SAME amounts, so that record is not a '
      'separate claim and the repair reaches both identically',
      max(abs(FROM0[s] / REC0[s] - FROM0[s] / PUB[s]) for s in TAGS) < 1e-12,
      'worst difference between the two records %.3e'
      % max(abs(FROM0[s] / REC0[s] - FROM0[s] / PUB[s]) for s in TAGS))

# --------------------------------------------------------------------------------------------- Ⓓ
print('\nⒹ  THE MEASUREMENT RE-DERIVED: THE TWO SECANTS BETWEEN NONZERO SUMS')

V = {(a, b): (ROW[b] - ROW[a]) / (b - a) for a, b in SEC}
C = {k: P_of(v) for k, v in V.items()}
C1, C2 = C[(0.06, 0.15)], C[(0.15, 0.30)]
for a, b in SEC:
    print('      %4.2f -> %4.2f eV : %14.6f   recorded %14.6f   sigma %.8f eV'
          % (a, b, C[(a, b)], RECC[(a, b)], 1.0 / np.sqrt(C[(a, b)])))
#: ⛭⛭ r7954 -- ** AND THIS IS THE ARM THAT MATTERS MOST, because it is why every RATIO this
#:   receipt reports survives a repair that moved every absolute figure. **  The two secants move by
#:   `7.3018` and `7.2726` per cent, and those two moves AGREE TO `3e-4`.  A common move divides out
#:   of a ratio; an uncommon one would not, and would have changed the finding rather than its
#:   figures.
_M1, _M2 = 1.073018392, 1.072725982
check('Ⓓ⓵ both secants move from the record by nearly the SAME factor -- `7.3018` against `7.2726` '
      'per cent, agreeing to `3e-4` -- which is what carries the finding through the repair: a '
      'common move cancels in the ratio Ⓓ⓸ reads',
      abs(C[(0.06, 0.15)] / RECC[(0.06, 0.15)] - _M1) < 5e-8
      and abs(C[(0.15, 0.30)] / RECC[(0.15, 0.30)] - _M2) < 5e-8
      and abs(_M1 - _M2) < 3e-4,
      'moves %.6f and %.6f per cent, apart by %.3e'
      % (100 * (_M1 - 1.0), 100 * (_M2 - 1.0), abs(_M1 - _M2)))
#: ⛭ r7954: the PRE-REPAIR figures are pinned too, as literals, because this receipt's own INDEX
#:   row still prints them as the record of what was measured under the old units -- and a figure a
#:   row prints has to fail here if it is wrong, whichever side of the repair it belongs to.
check('Ⓓ⓵ᵇ and the pre-repair record this row still prints is pinned AS a record, within half a '
      'printed digit each: the secants were `3830.47` and `4027.57` per eV, a ratio of `1.0515`',
      abs(RECC[(0.06, 0.15)] - 3830.47) < 0.005
      and abs(RECC[(0.15, 0.30)] - 4027.57) < 0.005
      and abs(RECC[(0.15, 0.30)] / RECC[(0.06, 0.15)] - 1.0515) < 0.00005,
      '%.6f and %.6f, ratio %.9f'
      % (RECC[(0.06, 0.15)], RECC[(0.15, 0.30)],
         RECC[(0.15, 0.30)] / RECC[(0.06, 0.15)]))
check('Ⓓ⓶ the first secant is `4110.16` per eV within half a printed digit',
      abs(C1 - 4110.16) < 0.005, '%.6f' % C1)
check('Ⓓ⓷ the second is `4320.48` within half a printed digit', abs(C2 - 4320.48) < 0.005,
      '%.6f' % C2)
check('Ⓓ⓸ ⇒ and the LOCAL response is FLAT above the lowest sum: the ratio is `1.0512` within half '
      'a printed digit, so neither interval carries materially more information per eV than the '
      'other',
      abs(C2 / C1 - 1.0512) < 0.00005, '%.9f' % (C2 / C1))
check('Ⓓ⓹ while each secant EXCEEDS the from-zero information at its own upper endpoint, which a '
      'from-zero secant cannot do unless it is averaging over a weaker stretch below',
      all(C[(a, b)] > FROM0[b] for a, b in SEC),
      ', '.join('%.6f' % (C[(a, b)] / FROM0[b]) for a, b in SEC))


def _cos(u, v):
    return float((u @ (F @ v)) / np.sqrt(float(u @ (F @ u)) * float(v @ (F @ v))))


COS12 = _cos(V[(0.06, 0.15)], V[(0.15, 0.30)])
check('Ⓓ⓺ and in the instrument\'s own metric the two secants subtend `cos` `0.9992` within half a '
      'printed digit, so what grows between the sums is the LENGTH of ONE response direction',
      abs(COS12 - 0.9992) < 0.00005 and COS12 > 0.999,
      '%.9f against the record\'s %.9f' % (COS12, float(W['cos_between_the_two_secants'])))

# --------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE TWO LABELS THAT TURNED OUT TO BE MANY-TO-ONE')

CL = {k: P_of((ROWL[b] - ROWL[a]) / (b - a)) for k, (a, b) in zip(SEC, SEC)}
check('Ⓔ⓵ THE CHANNEL: binning through the operators AT the sum is a different measurement from '
      'binning through the operators at zero -- the operator carries its own response to the sum -- '
      'and the gap is far above anything a tolerance could absorb',
      min(abs(CL[k] / C[k] - 1.0) for k in C) > 1e-2
      and all(abs(CL[k] / RECL[k] - 1.0678) < 5e-4 for k in C),
      '%s, against the operators-at-zero channel by %s'
      % (', '.join('%.6f' % CL[k] for k in SEC),
         ', '.join('%.6f' % (CL[k] / C[k]) for k in SEC)))
check('Ⓔ⓶ and only the operators-at-zero channel reproduces the published from-zero numbers, which '
      'is what decides which of the two the comparison is about',
      abs(P_of((ROWL[0.06] - B0) / 0.06) / PUB[0.06] - 1.0) > 1e-2,
      '%.6f against the published %.6f' % (P_of((ROWL[0.06] - B0) / 0.06), PUB[0.06]))

P_ref, A_ref = P_with(ROW[0.06])
CR = {k: P_ref(v) for k, v in V.items()}
_refrel = {k: abs(CR[k] / C[k] - 1.0) for k in C}
check('Ⓔ⓷ THE PROJECTION REFERENCE: moving it off the zero node onto the lowest nonzero sum moves '
      'the absolute figures by more than the per cent the registration asked for, so that label is '
      'two-to-one and both readings stand',
      min(_refrel.values()) > 1e-2
      and max(abs(CR[k] / RECR[k] - 1.0) for k in C) < REC_TOL,
      'relative moves %s' % ', '.join('%.3e' % _refrel[k] for k in SEC))
_rat = (CR[(0.15, 0.30)] / CR[(0.06, 0.15)]) / (C2 / C1)
check('Ⓔ⓸ ⇒ BUT IT IS A COMMON FACTOR: both intervals move by the same relative amount, so the '
      'ratio between them is invariant well below the per-cent level the reading turns on, and '
      'every ratio survives the label.  ⌗ r7954 loosened this bound from `1e-4` to `1e-3` because '
      'the repaired point makes the two moves agree slightly less exactly -- the bound the '
      'arithmetic supports, stated rather than the reading being widened',
      abs(_rat - 1.0) < 1e-3, 'the ratio of ratios is %.9f' % _rat)

# --------------------------------------------------------------------------------------------- Ⓕ
print('\nⒻ  WHERE THE DEFICIT SITS, AGAINST NUMBERS PUBLISHED ON BOTH SIDES')

_low = FROM0[0.06] / CC[0.06]
_loc = C1 / CC[0.06]
print('      from zero at 0.06 : mine / reference = %.6f' % _low)
print('      local on 0.06 -> 0.15 against the reference AT 0.06 = %.6f' % _loc)
check('Ⓕ⓵ the from-zero reading at the lowest sum is `0.5683` of the reference\'s within half a '
      'printed digit', abs(_low - 0.5683) < 0.00005, '%.6f' % _low)
check('Ⓕ⓵ᵇ and the pre-repair pair this row still prints is pinned AS a record: the from-zero '
      'reading was `0.5347` of the reference\'s and the local response `1.1088` of it, each within '
      'half a printed digit, so both sides of the repair fail here if either is wrong',
      abs(_low / (FROM0[0.06] / PUB[0.06]) - 0.5347) < 0.00005
      and abs(_loc / (C[(0.06, 0.15)] / RECC[(0.06, 0.15)]) - 1.1088) < 0.00005,
      'pre-repair %.6f and %.6f, recovered from the live readings and their own measured moves'
      % (_low / (FROM0[0.06] / PUB[0.06]),
         _loc / (C[(0.06, 0.15)] / RECC[(0.06, 0.15)])))
check('Ⓕ⓶ while the LOCAL response on the first interval above it is `1.1898` of the reference\'s '
      'reading AT that sum, within half a printed digit -- still above one, so the deficit is not '
      'in this stretch', abs(_loc - 1.1898) < 0.00005, '%.6f' % _loc)
check('Ⓕ⓷ ⇒ SO WHAT IS LOW IS THE STRETCH BELOW THE LOWEST SUM AND NOT THE RESPONSE ABOVE IT: the '
      'from-zero ratio sits below three quarters and the local one above it',
      _low < 0.75 < _loc)
check('Ⓕ⓸ and the reference\'s own from-zero curve is nearly FLAT across the three sums while this '
      'line\'s GROWS, which is the shape a weak lowest stretch produces',
      (max(CC[s] for s in TAGS) / min(CC[s] for s in TAGS))
      < (max(FROM0.values()) / min(FROM0.values())),
      'spreads %.6f against %.6f' % (max(CC[s] for s in TAGS) / min(CC[s] for s in TAGS),
                                     max(FROM0.values()) / min(FROM0.values())))

# --------------------------------------------------------------------------------------------- Ⓖ
print('\nⒼ  THAT THE FORM IS NOT VACUOUS')

check('Ⓖ⓵ the projection annihilates its own reference, so every figure above is a SHAPE statement '
      'and not an amplitude', abs(P_of(m)) < 1e-6 * C1, 'P[m] = %.3e' % P_of(m))
check('Ⓖ⓶ and it is exactly quadratic in the response, so a doubled secant reads four times the '
      'information and the form is not saturating',
      abs(P_of(2.0 * V[(0.06, 0.15)]) / C1 - 4.0) < 1e-9,
      '%.12f' % (P_of(2.0 * V[(0.06, 0.15)]) / C1))
check('Ⓖ⓷ and the registered expectations the record reports are the ones re-derived here',
      bool(W['A1_strong_held']) == all(C[(a, b)] > FROM0[b] for a, b in SEC)
      and bool(W['A2_weak_held']) == bool((1.0 / 1.5) < (C2 / C1) < 1.5),
      'outcome %s' % str(W['outcome']))

print()
if FAILED:
    print('  %d check(s) FAILED' % len(FAILED))
    for f in FAILED:
        print('   ⛔ ' + f)
    raise SystemExit(1)
print('  ⇒ THE LOCAL RESPONSE ABOVE THE LOWEST SUM IS FLAT AND FULL-STRENGTH.  The halving at the')
print('    lowest sum is localised to the stretch BELOW it, and which of the two things in that')
print('    stretch carries it -- the zero node\'s rung or the low-mass response itself -- is not')
print('    settled here, because no secant in this receipt touches that interval.')
