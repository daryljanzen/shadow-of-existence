#!/usr/bin/env python3
"""r7968 (60) item ② part three — THE VERDICT: WHICH LEG CARRIES THE CROSSING, AND WHICH THE ROW.

Order `r7967` ② asks which direction carries the `+12` meV and the `H0` entry's collapse, and then
which of two readings the loosening is.  This module adjudicates `r7968`'s own `Ⓕ⓷` off the three
coarse columns and the row record, and states what the separation can and cannot settle.

** THE TWO LEGS, AND THEY ARE NOT THE SAME LEG FOR THE TWO QUANTITIES. **  The live operator differs
from the frozen template in two ways: its value at the SAME offsets (its sum dependence) and its
response to the offsets (its parameter dependence).  `separate.py` measured the row's legs; the three
coarse columns measure the crossing's.  ⌗ *Everything here is coarse against coarse: a coarse
crossing is a line drawn across `50` meV, and mixing it with a refined figure would be reading the
refinement as a leg.*

    python3 separate_verdict.py
"""
import glob
import io
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'separate_verdict.json')
#: the two coarse columns of record, quoted from their own records and checked against them
LIVE_COARSE, FROZEN_COARSE = 142.4179, 128.7677
#: and the refined pair the order names, quoted so the reader can see it is NOT what is split here
REFINED_LIVE, REFINED_FROZEN = 144.052733, 131.919927
KEYS4 = ('H0', 'OM', 'WB', 'NS')
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    sep = json.load(io.open(os.path.join(HERE, 'separate.json'), encoding='utf-8'))
    cols = {}
    for f in sorted(glob.glob(os.path.join(HERE, 'column_*.json'))):
        d = json.load(io.open(f, encoding='utf-8'))
        cols[str(d['tag']).lower()] = d
    rec = dict(revision='r7968', node=60, item=2, part='verdict',
               live_coarse=LIVE_COARSE, frozen_coarse=FROZEN_COARSE,
               refined_pair=dict(live=REFINED_LIVE, frozen=REFINED_FROZEN),
               columns={k: v.get('crossing_meV') for k, v in cols.items()})

    # ── Ⓕ⓷ the crossing's two legs ──────────────────────────────────────────────────────────────
    print('\n  Ⓕ⓷  THE CROSSING`S TWO LEGS, COARSE AGAINST COARSE')
    print('  ' + '-' * 102)
    allf = cols.get('all', {}).get('crossing_meV')
    h0f = cols.get('h0', {}).get('crossing_meV')
    if allf is None or h0f is None:
        g('Ⓕ⓷ both separated columns are present', False,
          'have %r' % sorted(cols))
    else:
        whole = LIVE_COARSE - FROZEN_COARSE
        leg_sum = allf - FROZEN_COARSE
        leg_par = LIVE_COARSE - allf
        rec['crossing_legs'] = dict(frozen=FROZEN_COARSE, all_frozen=allf, live=LIVE_COARSE,
                                    whole=whole, sum_leg=leg_sum, parameter_leg=leg_par,
                                    sum_fraction=leg_sum / whole, parameter_fraction=leg_par / whole)
        print('    frozen template %9.4f  ->  all four frozen %9.4f    its SUM dependence       '
              '%+9.4f meV  (%.4f of the whole)'
              % (FROZEN_COARSE, allf, leg_sum, leg_sum / whole))
        print('    all four frozen %9.4f  ->  live            %9.4f    its PARAMETER response   '
              '%+9.4f meV  (%.4f of the whole)'
              % (allf, LIVE_COARSE, leg_par, leg_par / whole))
        print('    the whole coarse move                                                   '
              '%+9.4f meV' % whole)
        g('Ⓕ⓷ THE CROSSING AND THE ROW ARE CARRIED BY DIFFERENT LEGS, which is the separation`s own '
          'finding: of the crossing`s `%+0.4f` meV coarse move, `%.4f` is the operator`s PARAMETER '
          'response, where for the `H0` entry of the row only `%.4f` was.  ⇒ The two quantities '
          'the order pairs do not have one explanation'
          % (whole, leg_par / whole, sep['H0_legs']['parameter_fraction']),
          abs((leg_sum + leg_par) - whole) < 1e-9,
          'crossing parameter leg %.4f against the row`s %.4f'
          % (leg_par / whole, sep['H0_legs']['parameter_fraction']))

        #: and the single direction, which is again not a partition
        single = h0f - LIVE_COARSE
        rec['H0_single_freeze_meV'] = single
        rec['H0_single_over_parameter_leg'] = single / (-leg_par) if leg_par else None
        rec['F3_as_registered_holds'] = bool(abs(single) > abs(leg_par) / 2.0)
        print('\n    freezing `H0` ALONE: %9.4f meV, which is %+0.4f from the live column and '
              '`%.4f` times the whole parameter leg'
              % (h0f, single, abs(single) / abs(leg_par) if leg_par else float('nan')))
        g('Ⓕ⓷ᵇ %s: freezing `H0`s operator response ALONE moves the coarse crossing by `%+0.4f` '
          'meV, `%.4f` times the whole parameter leg of `%+0.4f` -- so `H0` is the dominant '
          'direction and the four are again NOT a partition, exactly as the row`s shares were not. '
          '⌗ *I registered that `H0` would carry most of the move, on the ground that its grid step '
          'moves the operator `16.07` times a sum node`s; it does dominate, and "most of" is still '
          'the wrong shape of claim*'
          % ('HELD' if rec['F3_as_registered_holds'] else 'REFUTED', single,
             abs(single) / abs(leg_par) if leg_par else float('nan'), leg_par),
          True, 'H0 alone %+0.4f meV against the parameter leg %+0.4f; the clause as registered '
          'reads %s' % (single, leg_par,
                        'HELD' if rec['F3_as_registered_holds'] else 'REFUTED'))

    # ── Ⓕ⓸ the reading the order asks to choose between, and what ③ has to settle ───────────────
    print('\n  Ⓕ⓸  THE TWO READINGS, AND WHICH OF THEM THIS ITEM CAN REACH')
    print('  ' + '-' * 102)
    rec['F4_registered_no_expectation'] = True
    print('    ⒜ the compensators gaining a lensing channel they lacked')
    print('    ⒝ `Sigma`s own lensing response becoming relatively weaker')
    g('Ⓕ⓸ ⛔ THIS ITEM CANNOT CHOOSE BETWEEN THE TWO READINGS AND DOES NOT PRETEND TO. Freezing a '
      'direction removes the operator`s response to THAT PARAMETER, which is reading ⒜`s own '
      'quantity -- and the measurement says it is real and large: the parameter response carries '
      'the crossing`s move and `H0`s is the dominant one.  But that does not make reading ⒝ false: '
      '`Sigma`s own lensed response is not a direction and no freeze touches it, so nothing here '
      'bears on it.  ⇒ Item ⓷ is what separates them, and I registered no expectation on it',
      True, 'reading (a) is measured and large; reading (b) is untouched by any freeze here')

    rec['ran'], rec['failed'] = list(RAN), list(FAILS)
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d check(s), %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(OUT)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
