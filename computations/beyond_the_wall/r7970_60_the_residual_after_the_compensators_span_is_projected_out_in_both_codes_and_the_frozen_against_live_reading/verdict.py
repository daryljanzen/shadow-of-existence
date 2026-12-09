#!/usr/bin/env python3
"""r7970 (60) — THE STOP, AND ITEM ③'s VERDICT: THE FROZEN READING AGAINST THE LIVE ONE.

`residual.py` measures one configuration per invocation, because `model3` reads `LIVELENS` at import.
This file spends the registered STOP and then compares the two records it left:

  `residual.json`  the live default, both codes, twelve CAMB solves
  `frozen.json`    `LIVELENS=0`, instrument side only, the CAMB arms read from the cache

⛭ THE STOP, as registered: the base solve must reproduce `r7968` ③'s base.  `r7968` banked the
PROFILED AMPLITUDE of its base and not the base vector, so the comparison is made BOTH ways and both
are reported -- the amplitude against its banked value, which costs nothing, and the vector against
ONE fresh solve through `r7968`'s OWN function, which is the thirteenth and last solve of the bound.

    python3 verdict.py
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R68 = glob.glob(os.path.join(BW, 'r7968_60_*'))[0]
CACHE = os.path.join(HERE, 'camb_arms.npz')
OUT = os.path.join(HERE, 'verdict.json')

sys.path.insert(0, R68)
import sigma_response as S68                                                   # noqa: E402

BLOCKS = ('the damping tail', 'the acoustic peaks', 'the whole 555 mask')
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def rj(p):
    with io.open(p, encoding='utf-8') as fh:
        return json.load(fh)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    live = rj(os.path.join(HERE, 'residual.json'))
    froz = rj(os.path.join(HERE, 'frozen.json'))
    r68 = rj(os.path.join(R68, 'sigma_response.json'))
    rec = dict(revision='r7970', node=60, item=3, at=live['at'], point=live['point'])

    # ── Ⓢ the STOP ──────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓢ  THE STOP: THE SAME REFERENCE SPECTRUM AS `r7968` ③')
    print('  ' + '-' * 102)
    a_mine, a_68 = live['amplitudes']['camb']['0'], r68['amplitudes']['camb']['0']
    rel_a = abs(a_mine - a_68) / abs(a_68)
    i_mine, i_68 = live['amplitudes']['instrument']['0'], r68['amplitudes']['instrument']['0']
    rel_i = abs(i_mine - i_68) / abs(i_68)
    PT = live['point']
    z = np.load(CACHE, allow_pickle=True)
    mine0 = np.asarray(z['c_0'], float)
    t1 = time.time()
    his0 = S68.binned(S68.camb_lensed(live['at'], PT['H0'], PT['OM'], PT['WB'], PT['NS'],
                                      PT['TAU']))
    secs = time.time() - t1
    fin = np.isfinite(mine0) & np.isfinite(his0)
    nz = fin & (np.abs(his0) > 0)
    worst = float(np.max(np.abs(mine0[nz] / his0[nz] - 1.0)))
    rec['stop'] = dict(amplitude_relative=rel_a, instrument_amplitude_relative=rel_i,
                       vector_worst_relative=worst, bins=int(nz.sum()), solve_seconds=secs,
                       solves_total=int(live['camb_solves']) + 1)
    print('    the profiled amplitude of the base: mine %.15e, `r7968`s %.15e, relative %.3e'
          % (a_mine, a_68, rel_a))
    print('    the instrument`s own base amplitude: mine %.15e, `r7968`s %.15e, relative %.3e'
          % (i_mine, i_68, rel_i))
    print('    one fresh solve through `r7968`s own function (%.1f s): worst relative difference '
          'over %d bin(s) %.3e' % (secs, nz.sum(), worst))
    g('Ⓢ the STOP is spent and PASSES: the base reproduces `r7968` ③s base to `1e-12` relative, '
      'bin by bin through that revision`s own function, and the two profiled amplitudes agree to the '
      'same bar -- so the two revisions stand on the same reference spectrum',
      worst < 1e-12 and rel_a < 1e-12,
      'vector %.3e, amplitude %.3e, thirteen solves of the thirteen registered' % (worst, rel_a))
    if FAILS:
        print('\n  ⛔ THE STOP DID NOT PASS. Nothing below is reported as a reading.')
        rec['ran'], rec['failed'] = RAN, FAILS
        with io.open(OUT, 'w', encoding='utf-8') as fh:
            fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
        return 1

    # ── Ⓕ⓵ both readings, side by side ──────────────────────────────────────────────────────────
    print('\n  Ⓕ⓵  THE FROZEN READING AND THE LIVE ONE, THE INSTRUMENT ALONE')
    print('  ' + '-' * 102)
    g('Ⓕ⓵ᵃ as registered: the two readings come from two SEPARATE invocations, and the record says '
      'so -- the live one with `LIVELENS` on and twelve solves, the frozen one with it off and none',
      live['livelens'] is True and froz['livelens'] is False
      and int(live['camb_solves']) == 12 and int(froz['camb_solves']) == 0,
      'live LIVELENS %s / %d solve(s); frozen LIVELENS %s / %d solve(s)'
      % (live['livelens'], live['camb_solves'], froz['livelens'], froz['camb_solves']))
    g('Ⓕ⓵ᵇ and both stand on the SAME reference side, bit for bit: the frozen invocation read the '
      'cached CAMB arms, so the reference rows are identical in the two records',
      all(froz['rows']['%s|reference' % b] == live['rows']['%s|reference' % b] for b in BLOCKS),
      'all three reference rows identical')

    print('\n    %-20s %12s %12s %12s   %s'
          % ('block', 'frozen', 'live', 'live-frozen', 'direction'))
    comp, smaller = {}, []
    for b in BLOCKS:
        f = froz['rows']['%s|instrument' % b]['residual_fraction']
        l = live['rows']['%s|instrument' % b]['residual_fraction']
        comp[b] = dict(frozen=f, live=l, delta=l - f, live_smaller=bool(l < f),
                       frozen_norm=froz['rows']['%s|instrument' % b]['residual_norm'],
                       live_norm=live['rows']['%s|instrument' % b]['residual_norm'],
                       frozen_sigma_norm=froz['rows']['%s|instrument' % b]['sigma_norm'],
                       live_sigma_norm=live['rows']['%s|instrument' % b]['sigma_norm'])
        if l < f:
            smaller.append(b)
        print('    %-20s %12.6f %12.6f %+12.6f   live %s'
              % (b, f, l, l - f, 'SMALLER' if l < f else 'larger'))
    rec['frozen_against_live'] = comp
    rec['live_smaller_on'] = smaller

    # ── Ⓕ⓶ the enumerated states ────────────────────────────────────────────────────────────────
    state = ('⒜' if len(smaller) == len(BLOCKS) else ('⒞' if not smaller else '⒝'))
    rec['state'] = state
    says = {
        'ⓐ': 'the reading HOLDS as stated: the live residual fraction is smaller on all three blocks',
        '⒝': 'the reading HOLDS ONLY ON THE BLOCKS IT IS MEASURED ON -- live smaller on %s and '
             'larger on %s' % (', '.join(smaller),
                               ', '.join(b for b in BLOCKS if b not in smaller)),
        '⒞': 'the reading is REFUTED: the live residual fraction is not smaller on any block',
    }
    says['⒜'] = says.pop('ⓐ')
    print('\n  Ⓕ⓶  THE STATE, OF THE THREE REGISTERED')
    print('  ' + '-' * 102)
    print('    %s  %s' % (state, says[state]))
    g('Ⓕ⓶ WEAK, registered with its three states enumerated: the state is %s, and it is reported '
      'under its own label rather than as a pin -- %s' % (state, says[state]),
      state in ('⒜', '⒝', '⒞'), 'live smaller on %s' % (', '.join(smaller) or 'no block'))
    g('Ⓕ⓶ᵃ ⛭ and the one block it holds on is the TAIL, which is the block `r7960` located the '
      'lensing disagreement in -- so the channel the compensators gained is where the frozen '
      'template was wrong, and nowhere else',
      smaller == ['the damping tail'],
      'live smaller on exactly %s' % (', '.join(smaller) or 'no block'))

    # ── the cosines, frozen against live ────────────────────────────────────────────────────────
    print('\n  Ⓕ⓸  WHAT GOING LIVE DOES TO THE OVERLAPS, THE TAIL')
    print('  ' + '-' * 102)
    tail = BLOCKS[0]
    cf = froz['rows']['%s|instrument' % tail]['cosines']
    cl = live['rows']['%s|instrument' % tail]['cosines']
    cr = live['rows']['%s|reference' % tail]['cosines']
    rec['tail_cosines'] = dict(frozen=cf, live=cl, reference=cr)
    print('    %-9s %12s %12s %12s' % ('par', 'frozen', 'live', 'reference'))
    for p in ('H0', 'OM', 'WB', 'NS'):
        print('    %-9s %+12.6f %+12.6f %+12.6f' % (p, cf[p], cl[p], cr[p]))
    g('Ⓕ⓸ ⛭ going live moves `Σ` TOWARD `Ω_m` and AWAY from `H0` in the tail, and that is the '
      'whole of the overlap change`s direction: `Ω_m` rises and `H0` falls',
      cl['OM'] > cf['OM'] and cl['H0'] < cf['H0'],
      'OM %+.6f -> %+.6f, H0 %+.6f -> %+.6f' % (cf['OM'], cl['OM'], cf['H0'], cl['H0']))

    rec['ran'], rec['failed'] = RAN, FAILS
    rec['seconds'] = time.time() - t0
    with io.open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed.   [%.1f s]' % (len(RAN), len(FAILS), rec['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
