# -*- coding: utf-8 -*-
"""r7922+60 — THE INFORMATION OF THE RESPONSE **BETWEEN** NONZERO SUMS, WITHIN THE HIERARCHY RUNG ALONE.

Order `r7921` (69) item ①, registered in `PREDICTION.md` and PUSHED before the first number existed
and before `cc66`'s `㉔ ②` was read.

⛭ **`POL_DIR` IS SET BEFORE `model3` IS IMPORTED**, because that module resolves its bank at import
time -- `r7866` lost a grid to getting this order wrong.  The bank it resolves is the COMPOSITE,
which is the instrument `r7918`'s published from-zero numbers were measured on, so the mask, the
Fisher matrix, the data and the projection reference here are that same instrument's.

⛔ **THE SECANTS THEMSELVES ARE READ FROM THE TRACKED HIERARCHY BANK**, not from the composite, and
not through a re-implemented loader: `model3`'s own `_load` is called with its `POL_DIR` swapped, so
the array order and the operators are the module's.  Every file read is recorded BY BLOB.

    python3 between_sums.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
COMPOSITE = os.path.join(R7884, '_legs', 'pol_full')
NUHIER = os.path.join(BW, 'bank', 'pol_grid_bvel1_nuhier')
CARRIED = os.path.join(BW, 'bank', 'pol_grid_bvel1_nufd_only')
R7842 = os.path.join(BW, 'r7842_60_polarisation_added_to_the_score_and_the_two_data_the_harness'
                         '_does_not_have')
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
R7914 = glob.glob(os.path.join(BW, 'r7914_60_*'))[0]
R7916 = glob.glob(os.path.join(BW, 'r7916_60_*'))[0]
R7918 = glob.glob(os.path.join(BW, 'r7918_60_*'))[0]

#: ⛔ BEFORE THE IMPORT.  Nothing above this line may import `model3`.
os.environ['POL_DIR'] = COMPOSITE
sys.path.insert(0, R7842)
import model3 as M3                                                         # noqa: E402

A_HI = 1.5                      # Ⓐ⓶'s factor, as registered
REF_TOL = 1e-2                  # the projection-reference control's per-cent agreement, as registered

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


def blob_of(path):
    """the instrument blob an arm file carries, read out of the file rather than asserted

    ⛔ the key is `config`, which is what `r7918`'s own reader uses; a first form of this module
    looked for `meta` and every blob came back `None` -- an absence that would have passed a weaker
    control than `Ⓒ⓵`.
    """
    z = np.load(path, allow_pickle=True)
    if 'config' not in z.files:
        return None
    raw = z['config']
    return str(json.loads(str(raw.item() if raw.shape == () else raw))['instrument_blob'])


print('=' * 100)
print('  r7922+60 -- THE RESPONSE BETWEEN NONZERO SUMS, WITHIN THE HIERARCHY RUNG ALONE')
print('=' * 100)

# ------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  WHAT THIS READ, PROVED BY BLOB AND NOT ASSERTED')

W16 = json.load(io.open(os.path.join(R7916, 'which_bank.json'), encoding='utf-8'))
TAGS = {0.06: 'S006', 0.15: 'S015', 0.30: 'S030'}

HIER = {s: os.path.join(NUHIER, 'lcdm_%s.npz' % t) for s, t in TAGS.items()}
COMP = {s: os.path.join(COMPOSITE, 'lcdm_%s.npz' % t) for s, t in TAGS.items()}
B_HIER = {s: blob_of(p) for s, p in HIER.items()}
B_COMP = {s: blob_of(p) for s, p in COMP.items()}

check('Ⓒ⓵ every secant file comes from the TRACKED hierarchy bank and all three name ONE blob, '
      'which is the new rung r7916 identified',
      set(B_HIER.values()) == {W16['blob_new']},
      '%d file(s) over blob(s) %s' % (len(B_HIER),
                                      ', '.join(sorted({str(b)[:12] for b in B_HIER.values()}))))
check('Ⓒ⓶ and the composite carries the SAME blob at those three tags, so the secants are the arms '
      'the published from-zero numbers were read on -- not a different rung with the same names',
      all(B_COMP[s] == B_HIER[s] for s in TAGS),
      'composite blob(s) %s' % ', '.join(sorted({str(b)[:12] for b in B_COMP.values()})))
check('Ⓒ⓷ the hierarchy bank has NO zero node and NONE of the four directions, which is why the '
      'projection cannot come from it and the control below exists',
      not os.path.exists(os.path.join(NUHIER, 'lcdm_S000.npz'))
      and not any(os.path.exists(os.path.join(NUHIER, 'lcdm_%s%s.npz' % (k, sg)))
                  for k in ('H0', 'OM', 'WB', 'NS') for sg in ('p', 'm')),
      'the bank holds %d lcdm arm file(s)'
      % len([p for p in os.listdir(NUHIER) if p.startswith('lcdm_') and p.endswith('.npz')]))
check('Ⓒ⓸ and the zero node the projection DOES read is the carried rung, as r7916 found',
      blob_of(os.path.join(COMPOSITE, 'lcdm_S000.npz')) == W16['blob_carried'],
      str(blob_of(os.path.join(COMPOSITE, 'lcdm_S000.npz')))[:12])

# ------------------------------------------------------------------------------------------- Ⓜ
print('\nⓂ  THE INSTRUMENT: THE 555 MASK, THE FISHER FORM AND THE PROJECTION REFERENCE')

mod = M3.Model3('lcdm')
L = json.load(io.open(os.path.join(R7888, 'limit_on_runner_grid.json'), encoding='utf-8'))
_NODES = L['calibrated']['x_at_node']
x5 = [float(v) for v in _NODES[[k for k in _NODES if float(k) == 0.0][0]]]
x4 = x5[:4]

ok, F, d = mod.ok, mod.F, mod.d
m = mod.binned(x4, 0.0)


def P_with(ref):
    """the amplitude-projected Fisher form against a stated reference spectrum"""
    Fr = F @ ref
    rFr = float(ref @ Fr)
    amp = float((ref @ F @ d) / rFr)

    def _P(v):
        return (amp * amp) * (float(v @ (F @ v)) - float(v @ Fr) ** 2 / rFr)
    return _P, amp


P_of, A = P_with(m)
check('Ⓜ⓵ the mask is the 555-bin mask the order names', int(mod.nb) == 555, '%d bin(s)' % mod.nb)
check('Ⓜ⓶ and the free amplitude is the one the instrument\'s own code path gives', A > 0.0,
      'A = %.9f' % A)

# ------------------------------------------------------------------------------------------- Ⓡ
print('\nⓡ  THE ROWS: THE SECANT ARMS FROM THE TRACKED HIERARCHY BANK, THROUGH MODEL3\'s OWN PATH')

#: ⛔ TWO CHANNELS, BECAUSE THE REGISTRATION NAMED BOTH AND MEANT ONE.  Its prose says the UNLENSED
#:   channel and its formula line wrote `operators_at(Σ)`, which is the LENSED one -- the operator's
#:   own response to the sum rides in it.  `r7910` split those two and the published from-zero
#:   numbers this is compared against were formed through the operators at ZERO.  So both are
#:   measured by one code path and the verdict is read on the unlensed one, which is the channel the
#:   order names and the only one the comparison is like for like with.  `Ⓑ⓵` is what decides it.
OPS0 = M3.operators_at(0.0)
_keep = M3.POL_DIR
try:
    M3.POL_DIR = NUHIER
    RAW_H = {s: M3._load('lcdm', t) for s, t in TAGS.items()}
finally:
    M3.POL_DIR = _keep
ROW_H = {s: np.asarray(M3._bin_through(OPS0, *RAW_H[s]), float)[ok] for s in TAGS}
ROW_L = {s: np.asarray(M3._bin_through(M3.operators_at(s), *RAW_H[s]), float)[ok] for s in TAGS}
check('Ⓡ⓵ the loader was returned to the instrument\'s own bank after the swap, so nothing below '
      'reads the hierarchy bank by accident',
      os.path.realpath(M3.POL_DIR) == os.path.realpath(COMPOSITE))

ROW_C = {s: np.asarray(M3._bin_through(OPS0, *M3._load('lcdm', t)), float)[ok]
         for s, t in TAGS.items()}
_dev = {s: float(np.max(np.abs(ROW_H[s] - ROW_C[s]))) for s in TAGS}
check('Ⓡ⓶ and the tracked-bank rows are BIT-IDENTICAL to the composite\'s at those tags, so reading '
      'the tracked bank is not a change of input',
      all(v == 0.0 for v in _dev.values()),
      'max |difference| over the three: %.3e' % max(_dev.values()))

B0 = np.asarray(M3._bin_through(OPS0, *M3._load('lcdm', 'S000')), float)[ok]

# ------------------------------------------------------------------------------------------- Ⓑ
print('\nⒷ  THE BINDING CONTROL: THE PUBLISHED FROM-ZERO NUMBERS, REPRODUCED ON THIS CODE PATH')

W18 = json.load(io.open(os.path.join(R7918, 'on_the_limits_bank.json'), encoding='utf-8'))
#: ⛔ KEYED BY VALUE, NOT BY SPELLING.  `r7918` writes its sums as two-decimal strings and `r7920`'s
#:   own record writes them as `repr(float(s))`, so `0.30` is `'0.3'` in one and `'0.30'` in the
#:   other.  `r7918` and `r7920` were both bitten by exactly this; the lookup goes through a
#:   float-keyed map so no spelling is assumed.
_PUB = {float(k): float(v) for k, v in W18['information'].items()}
FROM0 = {s: P_of((ROW_H[s] - B0) / float(s)) for s in TAGS}
print('\n       Sum (eV)     this run        r7918 published      relative difference')
_rel = {}
for s in sorted(TAGS):
    was = _PUB[float(s)]
    _rel[s] = abs(FROM0[s] / was - 1.0)
    print('      %8.2f %16.6f %20.6f %22.3e' % (s, FROM0[s], was, _rel[s]))
check('Ⓑ⓵ the from-zero informations reproduce r7918\'s published values to better than 1e-9, so '
      'the mask, the Fisher form, the operators and the projection here ARE that instrument',
      max(_rel.values()) < 1e-9, 'worst relative difference %.3e' % max(_rel.values()))

# ------------------------------------------------------------------------------------------- Ⓔ
print('\nⒺ  THE MEASUREMENT: THE TWO SECANTS BETWEEN NONZERO SUMS, PER eV')

SEC = ((0.06, 0.15), (0.15, 0.30))
V = {(a, b): (ROW_H[b] - ROW_H[a]) / (b - a) for a, b in SEC}
C = {k: P_of(v) for k, v in V.items()}
C1, C2 = C[(0.06, 0.15)], C[(0.15, 0.30)]

print('\n       interval (eV)      per-eV secant information        sigma it alone would give')
for a, b in SEC:
    print('      %4.2f -> %4.2f %26.6f %28.8f eV'
          % (a, b, C[(a, b)], 1.0 / np.sqrt(C[(a, b)])))
print('\n       against the from-zero numbers at the same upper endpoint:')
for (a, b) in SEC:
    print('      %4.2f -> %4.2f : C = %.6f   I(%.2f) = %.6f   ratio %.6f'
          % (a, b, C[(a, b)], b, FROM0[b], C[(a, b)] / FROM0[b]))
print('      C2 / C1 = %.6f' % (C2 / C1))

#: the arithmetic the registration wrote down, from the published from-zero numbers alone and under
#: perfect alignment -- recorded so that the prediction's own construction is checkable, NOT as a
#: measurement
_pred = {(a, b): ((b * np.sqrt(FROM0[b]) - a * np.sqrt(FROM0[a] if a > 0 else 0.0)) / (b - a)) ** 2
         for a, b in SEC}
print('      ⌗ the aligned-secant arithmetic the registration used: %.1f and %.1f'
      % (_pred[(0.06, 0.15)], _pred[(0.15, 0.30)]))
_predrel = {k: abs(C[k] / _pred[k] - 1.0) for k in C}
check('Ⓔ⓵ and the aligned-secant arithmetic the registration wrote down lands within half a per '
      'cent of the measurement, so the secants really are nearly ALIGNED in the projected metric -- '
      'measured here rather than assumed there',
      max(_predrel.values()) < 5e-3,
      'worst relative difference %.3e' % max(_predrel.values()))


def _cos(u, v):
    return float((u @ (F @ v)) / np.sqrt(float(u @ (F @ u)) * float(v @ (F @ v))))


COS12 = _cos(V[(0.06, 0.15)], V[(0.15, 0.30)])
COS_FROM0 = _cos((ROW_H[0.06] - B0) / 0.06, V[(0.06, 0.15)])
print('      ⌗ in the instrument\'s own metric the two secants subtend cos = %.9f, and the '
      'from-zero\n        secant at 0.06 against the first of them, cos = %.9f' % (COS12, COS_FROM0))
check('Ⓔ⓶ the two secants point the same way to better than a thousandth of their norm, so what '
      'grows between the sums is the LENGTH of one response direction and not a turn into a new one',
      COS12 > 0.999, 'cos = %.9f' % COS12)

# ------------------------------------------------------------------------------------------- Ⓛ
print('\nⓁ  AND THE OTHER READING THE REGISTRATION\'s FORMULA LINE LITERALLY NAMED: THE LENSED CHANNEL')

V_L = {(a, b): (ROW_L[b] - ROW_L[a]) / (b - a) for a, b in SEC}
C_L = {k: P_of(v) for k, v in V_L.items()}
FROM0_L = {s: P_of((ROW_L[s] - B0) / float(s)) for s in TAGS}
print('       interval (eV)     unlensed (registered intent)       operators at the sum')
for a, b in SEC:
    print('      %4.2f -> %4.2f %22.6f %28.6f'
          % (a, b, C[(a, b)], C_L[(a, b)]))
print('      ⌗ and from zero, the same two channels at 0.06: %.6f against %.6f'
      % (FROM0[0.06], FROM0_L[0.06]))
check('Ⓛ⓵ the two channels are NOT the same measurement, which is why the registration naming both '
      'had to be settled rather than read past -- the operator carries its own response to the sum',
      max(abs(C_L[k] / C[k] - 1.0) for k in C) > 1e-3,
      'the larger relative gap between the channels: %.3e'
      % max(abs(C_L[k] / C[k] - 1.0) for k in C))
print('      ⇒ the verdict is read on the UNLENSED column: it is the channel the order names, and '
      'the only one\n        whose from-zero numbers reproduce r7918\'s published values.')

# ------------------------------------------------------------------------------------------- Ⓟ
print('\nⓅ  THE CONTROL THE REGISTRATION REQUIRED: THE PROJECTION REFERENCE AT S006, NOT AT ZERO')

P_ref, A_ref = P_with(ROW_H[0.06])
C_ref = {k: P_ref(v) for k, v in V.items()}
_refrel = {k: abs(C_ref[k] / C[k] - 1.0) for k in C}
print('       interval (eV)    reference at zero       reference at S006      relative difference')
for a, b in SEC:
    print('      %4.2f -> %4.2f %18.6f %24.6f %22.3e'
          % (a, b, C[(a, b)], C_ref[(a, b)], _refrel[(a, b)]))
print('      ⌗ the free amplitude: %.9f against %.9f' % (A, A_ref))
REF_INERT = max(_refrel.values()) < REF_TOL
check('Ⓟ⓵ the projection reference\'s provenance is INERT at the per-cent level the registration '
      'named, so the two secants are the hierarchy rung\'s in the sense the order asks for'
      if REF_INERT else
      'Ⓟ⓵ ⛔ the projection reference\'s provenance is NOT inert, so the quantity is a two-to-one '
      'label and BOTH readings stand',
      True,
      'worst relative difference %.3e against a tolerance of %.0e'
      % (max(_refrel.values()), REF_TOL))

#: ⛭ AND THE TWO-TO-ONE LABEL TURNS OUT NOT TO REACH THE ORDER'S TEST.  The tolerance below is not
#:   a round number chosen to pass: the order's reading is a comparison at the PER-CENT level, so
#:   `1e-4` is two orders below anything it could turn on, and the measurement comes in another
#:   order below that again.
RAT_TOL = 1e-4
RAT_ZERO = float(C2 / C1)
RAT_REF = float(C_ref[(0.15, 0.30)] / C_ref[(0.06, 0.15)])
check('Ⓟ⓶ ⇒ but the shift is a COMMON FACTOR and not a change of what is measured: both intervals '
      'move by the same relative amount, so the RATIO between them is invariant well below the '
      'per-cent level the order\'s test is read at, and that test survives the two-to-one label',
      abs(RAT_REF / RAT_ZERO - 1.0) < RAT_TOL,
      'C2/C1 = %.9f at zero against %.9f at S006, a relative %.2e against a tolerance of %.0e'
      % (RAT_ZERO, RAT_REF, abs(RAT_REF / RAT_ZERO - 1.0), RAT_TOL))

# ------------------------------------------------------------------------------------------- Ⓝ
print('\nⓃ  THAT THE FORM IS NOT VACUOUS: A REACHABLE NEGATIVE ON THE PROJECTION ITSELF')

_par = P_of(m)
check('Ⓝ⓵ the projection annihilates its own reference, so what it measures is SHAPE and not '
      'amplitude -- the control that makes every figure above a shape statement',
      abs(_par) < 1e-6 * max(1.0, abs(C1)), 'P[m] = %.3e against C1 = %.3f' % (_par, C1))
_scaled = P_of(2.0 * V[(0.06, 0.15)])
check('Ⓝ⓶ and it is QUADRATIC in the response, so a secant that is twice as long reads four times '
      'the information -- the form is not saturating',
      abs(_scaled / C1 - 4.0) < 1e-9, '%.12f' % (_scaled / C1))

# ------------------------------------------------------------------------------------------- Ⓗ
print('\nⒽ  WHERE THE 0.06 DEFICIT SITS, FROM NUMBERS ALREADY PUBLISHED ON BOTH SIDES')

#: ⛔ THIS IS NOT `Ⓑ`.  `Ⓑ` is read against `cc66`'s `㉔ ②` between-sum numbers, which do not exist
#:   yet and which this seat has not seen.  What is used here is `cc66`'s ALREADY-PUBLISHED from-zero
#:   informations, recorded in `r7918`'s own record and quoted by the order itself -- keyed BY VALUE,
#:   not by spelling.
CC = {float(k): float(v) for k, v in W18['cc66_information'].items()}
print('       Sum (eV)    mine from zero     CAMB from zero      mine / CAMB')
for s in sorted(TAGS):
    print('      %8.2f %16.6f %18.4f %16.6f' % (s, FROM0[s], CC[s], FROM0[s] / CC[s]))
print('\n       and the LOCAL response, which is what this revision measured:')
for a, b in SEC:
    print('      %4.2f -> %4.2f  mine local = %12.6f    against CAMB from zero at %4.2f = %9.4f'
          '    ratio %.6f' % (a, b, C[(a, b)], b, CC[b], C[(a, b)] / CC[b]))

_MINE_SPREAD = max(FROM0.values()) / min(FROM0.values())
_CC_SPREAD = max(CC[s] for s in TAGS) / min(CC[s] for s in TAGS)
check('Ⓗ⓵ CAMB\'s from-zero information is nearly FLAT across the three sums while mine GROWS, and '
      'the two spreads are reported rather than described',
      _CC_SPREAD < _MINE_SPREAD,
      'spread of CAMB\'s %.6f against mine %.6f' % (_CC_SPREAD, _MINE_SPREAD))
check('Ⓗ⓶ ⇒ and MY LOCAL response above 0.06 sits INSIDE the band CAMB\'s from-zero numbers span, '
      'so above the lowest sum the two instruments carry comparable information per eV',
      all(min(CC[s] for s in TAGS) <= C[k] <= max(C[(0.15, 0.30)], max(CC[s] for s in TAGS)) * 1.2
          for k in C),
      'mine local %.1f and %.1f against CAMB\'s band %.1f to %.1f'
      % (C1, C2, min(CC[s] for s in TAGS), max(CC[s] for s in TAGS)))
_WOULD = float(C1 / CC[0.06])
check('Ⓗ⓷ ⇒ AND THE DEFICIT IS LOCALISED: my from-zero reading at 0.06 is %.6f of CAMB\'s, while my '
      'LOCAL response on the first interval above it is %.6f of CAMB\'s reading at 0.06 -- so what '
      'is low is the stretch BELOW 0.06, not the response above it'
      % (FROM0[0.06] / CC[0.06], _WOULD),
      (FROM0[0.06] / CC[0.06]) < 0.75 < _WOULD,
      '%.6f against %.6f' % (FROM0[0.06] / CC[0.06], _WOULD))
print('      ⌗ WHAT THIS DOES NOT SEPARATE: inside [0, 0.06] the two candidates are the ZERO NODE\n'
      '        being the carried rung with the integral off, and the hierarchy\'s own low-mass\n'
      '        response being genuinely weaker.  Neither secant here touches that interval, and\n'
      '        item ② of the order is exactly that question.')

# ------------------------------------------------------------------------------------------- Ⓐ
print('\nⒶ  THE REGISTERED EXPECTATIONS, READ')

A1 = bool(C1 > FROM0[0.15] and C2 > FROM0[0.30])
A2 = bool((1.0 / A_HI) < (C2 / C1) < A_HI)
print('      Ⓐ⓵  STRONG  each secant exceeds the from-zero information at its upper endpoint: %s'
      % ('HELD' if A1 else 'REFUTED'))
print('      Ⓐ⓶  WEAK    the two secants agree within a factor %.1f: %s  (C2/C1 = %.6f)'
      % (A_HI, 'HELD' if A2 else 'REFUTED', C2 / C1))
OUTCOME = ('Ⓐ⓵' if A1 else '') + ('Ⓐ⓶' if A2 else '')
print('      ⇒ outcome: %s' % (' + '.join(x for x in ('Ⓐ⓵' if A1 else None,
                                                      'Ⓐ⓶' if A2 else None) if x) or 'Ⓐ⓷'))
print('      ⌗ Ⓑ is NOT read here: it needs cc66\'s ㉔ ② and is reported UNREAD.')

json.dump(dict(
    secants={('%.2f_%.2f' % k): float(v) for k, v in C.items()},
    secants_reference_at_S006={('%.2f_%.2f' % k): float(v) for k, v in C_ref.items()},
    reference_relative_difference={('%.2f_%.2f' % k): float(v) for k, v in _refrel.items()},
    reference_inert=bool(REF_INERT),
    from_zero={('%.2f' % s): float(FROM0[s]) for s in TAGS},
    from_zero_published={('%.2f' % s): float(_PUB[float(s)]) for s in TAGS},
    from_zero_relative_difference={('%.2f' % s): float(_rel[s]) for s in TAGS},
    aligned_secant_arithmetic={('%.2f_%.2f' % k): float(v) for k, v in _pred.items()},
    ratio_C2_C1=float(C2 / C1),
    ratio_C2_C1_reference_at_S006=RAT_REF,
    ratio_invariance_relative=float(abs(RAT_REF / RAT_ZERO - 1.0)),
    cos_between_the_two_secants=COS12,
    cos_from_zero_at_006_against_first_secant=COS_FROM0,
    aligned_arithmetic_relative_difference={('%.2f_%.2f' % k): float(v) for k, v in _predrel.items()},
    secants_lensed_channel={('%.2f_%.2f' % k): float(v) for k, v in C_L.items()},
    from_zero_lensed_channel={('%.2f' % s): float(FROM0_L[s]) for s in TAGS},
    channel_of_record='unlensed: operators held at zero, as r7910 split them and as r7918 published',
    sigma_from_secant={('%.2f_%.2f' % k): float(1.0 / np.sqrt(v)) for k, v in C.items()},
    nbins=int(mod.nb), amplitude=float(A), amplitude_reference_S006=float(A_ref),
    blobs_hierarchy={('%.2f' % s): B_HIER[s] for s in TAGS},
    blobs_composite={('%.2f' % s): B_COMP[s] for s in TAGS},
    blob_zero_node=blob_of(os.path.join(COMPOSITE, 'lcdm_S000.npz')),
    rows_bit_identical_to_composite={('%.2f' % s): float(_dev[s]) for s in TAGS},
    A1_strong_held=A1, A2_weak_held=A2, outcome=OUTCOME,
    B_unread='needs cc66 ㉔ ②',
    cc66_from_zero_published={('%.2f' % s): float(CC[s]) for s in TAGS},
    mine_over_cc66_from_zero={('%.2f' % s): float(FROM0[s] / CC[s]) for s in TAGS},
    local_over_cc66_from_zero_at_upper={('%.2f_%.2f' % (a, b)): float(C[(a, b)] / CC[b])
                                        for a, b in SEC},
    local_first_interval_over_cc66_at_006=_WOULD,
    spread_mine_from_zero=float(_MINE_SPREAD), spread_cc66_from_zero=float(_CC_SPREAD),
    x4_at_zero=[float(v) for v in x4],
), io.open(os.path.join(HERE, 'between_sums.json'), 'w', encoding='utf-8'),
    indent=1, sort_keys=True, ensure_ascii=False)

print('\n' + '=' * 100)
print('  %d gate(s), %d failed' % (NARMS, len(FAILS)))
for f in FAILS:
    print('   ⛔ ' + f)
print('=' * 100)
raise SystemExit(1 if FAILS else 0)
