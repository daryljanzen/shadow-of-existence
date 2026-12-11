#!/usr/bin/env python3
"""r7982 (60) item ③ — THE LIMIT OF RECORD ON THE REPAIRED INSTRUMENT, AND THE GAP DECOMPOSED.

Order `r7981` ③: *"The limit of record on the repaired instrument, calibrated and minimised, beside
the reference's `33.98` meV, with the gap decomposed as in `r7972` (location, boundary, width,
nonlinearity).  Your `r7980` ③ says the `r_s` template carries almost none of the pull, so register
whether you expect the limit to move.  Either answer is a finding."*

⛭⛭ ** TWO ENVELOPES, NOT ONE, AND THE BOUND SAID ONE. **  `Ⓑ⓷` registered ONE calibration and ONE
minimisation.  TWO were spent, and the reason is `Ⓢ⓺`, which this revision could not have known when
it registered: the bank `r7974` and `r7968` read is a COMPOSITE of two rungs, and the repaired bank
is pure, so `r7968`'s `142.4179` meV is NOT the control for a pure-bank repaired crossing.  ⇒ The
overrun is declared here rather than hidden, and the second run is the control the comparison needs
and not reassurance.  *Both legs are the same eleven-node coarse set, so `Ⓛ⓷`'s node-for-node
reading holds.*

⛭ ** AND TWO OF THE FOUR TERMS CANNOT MOVE, WHICH IS WHAT MAKES THE REST READABLE. **  `r7972`'s
decomposition is exact: `gap = location + boundary + width + nonlinearity`, with
`location = 1000(Σ_min,i - Σ_min,r)`, `boundary` the reference's shortfall alone, and
`width + nonlinearity = rise_i - gaussian_rise_r` IDENTICALLY -- an identity this module checks
against `r7972`'s own record before using it.  The minimum does not move and the reference does not
change, so the WHOLE of what the repair does lands in `width + nonlinearity`.  ⛔ *Their internal
split needs the instrument's Fisher `σ` on EACH bank, which is a block this revision did not spend,
so it is reported as OWED and not estimated.*

    python3 limit.py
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
R7972 = glob.glob(os.path.join(BW, 'r7972_60_*'))[0]
R7974 = glob.glob(os.path.join(BW, 'r7974_60_*'))[0]
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
REF_CROSSING = 33.980256063513636     #: `cc66`'s, through `r7972`'s record
COMPOSITE_CROSSING = 142.4177877099788   #: `r7974`'s, on the COMPOSITE bank
DCHI2 = 2.71
FAILS, RAN, REFUTED = [], [], {}


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def r(name, held, restated_by, got=None):
    if held:
        return g(name, True, got)
    print('  [REFUTED] %s   -> restated by %s%s'
          % (name, restated_by, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    REFUTED[name] = restated_by
    return False


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    L = {k: json.load(io.open(os.path.join(HERE, 'env_%s.json' % k), encoding='utf-8'))
         for k in ('control', 'repaired')}
    loc72 = json.load(io.open(os.path.join(R7972, 'location.json'), encoding='utf-8'))
    rr = loc72['rows']['reference']
    dec72 = loc72['decomposition']
    out = dict(revision='r7982', item='(3) the limit of record on the repaired instrument',
               blind=True, reference_crossing_meV=REF_CROSSING, dchi2=DCHI2,
               envelopes_spent=2, bound_registered=1,
               legs={k: {kk: v[kk] for kk in ('leg', 'pol_dir', 'asked_pol', 'pp_dir', 'min_at',
                                              'crossing_meV', 'passes', 'seconds', 'livelens')}
                     for k, v in L.items()})

    # ── Ⓢ the stops ─────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓢ  THE STOPS, AND THE BOUND THIS ITEM OVERRAN')
    print('  ' + '-' * 102)
    g('Ⓢ⓼ each leg read the bank it was ASKED for, both on the SAME eleven-node coarse set, with '
      'the live lensing operator on in both',
      all(L[k]['pol_dir'] == L[k]['asked_pol'] for k in L)
      and L['control']['sums'] == L['repaired']['sums']
      and all(L[k]['livelens'] for k in L),
      'control %s (%d passes, %.1f s); repaired %s (%d passes, %.1f s); %d nodes'
      % (L['control']['pol_dir'], L['control']['passes'], L['control']['seconds'],
         L['repaired']['pol_dir'], L['repaired']['passes'], L['repaired']['seconds'],
         len(L['control']['sums'])))
    g('Ⓑ⓷ ⛔ THE BOUND IS OVERRUN AND SAYS SO: `1` envelope was registered and `2` were spent, '
      'because `Ⓢ⓺` established that the composite bank`s `%.4f` meV is not the control for a pure '
      'bank. ⇒ The second run is the control the comparison needs, not reassurance, and `69` is '
      'asked to rule on the overrun rather than told it did not happen' % COMPOSITE_CROSSING,
      out['envelopes_spent'] == 2 and out['bound_registered'] == 1,
      'the two legs took %.1f s and %.1f s, both inside the per-item wall clock'
      % (L['control']['seconds'], L['repaired']['seconds']))

    #: the identity the decomposition rests on, checked against `r7972`'s own record first
    ident = abs((dec72['width_meV'] + dec72['nonlinearity_meV'])
                - (loc72['rows']['instrument']['rise_meV'] - rr['gaussian_rise_meV']))
    g('Ⓢ⓽ the decomposition`s identity is CHECKED on `r7972`s own record before it is used: '
      '`width + nonlinearity = rise_instrument - gaussian_rise_reference` to `%.3e` meV, so the '
      'pair can be read from a profile alone' % ident, ident < 1e-09,
      'r7972 had width %+.6f and nonlinearity %+.6f, summing to %+.6f'
      % (dec72['width_meV'], dec72['nonlinearity_meV'],
         dec72['width_meV'] + dec72['nonlinearity_meV']))

    # ── the crossings ───────────────────────────────────────────────────────────────────────────
    print('\n  Ⓛ  THE CROSSING, AND WHAT THE REPAIR DOES TO THE GAP')
    print('  ' + '-' * 102)
    rows = {}
    for k in ('control', 'repaired'):
        c = float(L[k]['crossing_meV'])
        m = float(L[k]['min_at'])
        rise = c - 1000.0 * m
        wn = rise - rr['gaussian_rise_meV']
        gap = c - REF_CROSSING
        loc = 1000.0 * (m - rr['min_at_eV'])
        bnd = rr['gaussian_rise_meV'] - rr['rise_meV']
        rows[k] = dict(crossing_meV=c, min_at=m, rise_meV=rise, gap_meV=gap,
                       location_meV=loc, boundary_meV=bnd, width_plus_nonlinearity_meV=wn,
                       closes_meV=abs((loc + bnd + wn) - gap))
    out['rows'] = rows
    print('      %-28s %16s %16s %12s' % ('', 'control', 'repaired', 'moved'))
    for q, lab in (('crossing_meV', 'the crossing [meV]'), ('min_at', 'Sigma_min [eV]'),
                   ('rise_meV', 'the rise [meV]'), ('gap_meV', 'the gap to the reference'),
                   ('location_meV', '  LOCATION'), ('boundary_meV', '  BOUNDARY'),
                   ('width_plus_nonlinearity_meV', '  WIDTH + NONLINEARITY'),
                   ('closes_meV', '  (closes to)')):
        a, b = rows['control'][q], rows['repaired'][q]
        print('      %-28s %16.8f %16.8f %+12.8f' % (lab, a, b, b - a))
    moved = rows['repaired']['crossing_meV'] - rows['control']['crossing_meV']
    out['crossing_moved_meV'] = moved
    sums = [float(v) for v in L['control']['sums']]
    near = [1000.0 * (sums[i + 1] - sums[i]) for i in range(len(sums) - 1)
            if 1000.0 * sums[i] <= max(rows['control']['crossing_meV'],
                                       rows['repaired']['crossing_meV'])
            and 1000.0 * sums[i + 1] >= min(rows['control']['crossing_meV'],
                                            rows['repaired']['crossing_meV'])]
    node = min(near) if near else float('nan')
    out.update(node_spacing_meV=node, moved_in_nodes=abs(moved) / node if node else None)
    print('\n      the coarse node spacing across that stretch is %.1f meV, so the move is %.3f of '
          'a node' % (node, abs(moved) / node))

    r('Ⓛ⓵ the coarse calibrated crossing does NOT move by a whole node of the coarse set',
      abs(moved) < node, 'Ⓛ⓵ᵃ',
      'it moves %+.8f meV against a node of %.1f meV -- %.3f of one'
      % (moved, node, abs(moved) / node))
    g('Ⓛ⓵ᵇ ⛔ BUT THE REASONING BEHIND IT DOES NOT SURVIVE, AND THAT IS THE FINDING: the crossing '
      'moves `%+.4f` meV, `%.2f` per cent of itself and `%.3f` of a node. `r7980` ③`s `1.9014e-05` '
      'said the `r_s` direction carries almost none of the pull, and the limit is NOT nearly '
      'orthogonal to the radiation content -- so the call held on its letter and its basis is '
      'refuted' % (moved, 100.0 * abs(moved) / rows['control']['crossing_meV'],
                   abs(moved) / node),
      abs(moved) / rows['control']['crossing_meV'] > 0.05,
      'half a node is not "it barely moves"')
    g('Ⓛ⓵ᶜ ⛔ AND IT MOVES THE WRONG WAY: the gap to the reference`s `%.5f` meV WIDENS from '
      '`%.5f` to `%.5f` meV, by `%.2f` per cent. ⇒ The fidelity repair, which `69` ruled on least '
      'arbitrariness and which closes the sound horizon from `0.196` to `0.044` per cent, leaves '
      'the two limits FURTHER apart, not nearer'
      % (REF_CROSSING, rows['control']['gap_meV'], rows['repaired']['gap_meV'],
         100.0 * (rows['repaired']['gap_meV'] / rows['control']['gap_meV'] - 1.0)),
      rows['repaired']['gap_meV'] > rows['control']['gap_meV'] and moved > 0.0)

    # ── the decomposition ───────────────────────────────────────────────────────────────────────
    print('\n  Ⓛ⓶  THE GAP DECOMPOSED, AND WHY THE WHOLE MOVE LANDS IN ONE PAIR')
    print('  ' + '-' * 102)
    g('Ⓛ⓶ⁱ the decomposition CLOSES on both legs -- `location + boundary + (width + '
      'nonlinearity) = gap` to `%.3e` and `%.3e` meV -- so the four terms are a partition and not '
      'a ranking' % (rows['control']['closes_meV'], rows['repaired']['closes_meV']),
      max(rows[k]['closes_meV'] for k in rows) < 1e-09)
    g('Ⓛ⓶ⁱⁱ and TWO of the four cannot move: `LOCATION` is `%.1f` meV on both legs because `Σ_min` '
      'stays at `%.3f` eV, and `BOUNDARY` is `%.5f` meV on both because it is the reference`s '
      'shortfall alone. ⇒ So the whole `%+.5f` meV of the repair lands in `WIDTH + NONLINEARITY`, '
      'which goes `%+.5f` -> `%+.5f`'
      % (rows['control']['location_meV'], rows['control']['min_at'],
         rows['control']['boundary_meV'], moved,
         rows['control']['width_plus_nonlinearity_meV'],
         rows['repaired']['width_plus_nonlinearity_meV']),
      rows['control']['location_meV'] == rows['repaired']['location_meV']
      and rows['control']['boundary_meV'] == rows['repaired']['boundary_meV']
      and abs((rows['repaired']['width_plus_nonlinearity_meV']
               - rows['control']['width_plus_nonlinearity_meV']) - moved) < 1e-09)
    big = {k: max((abs(rows[k]['location_meV']), 'location'),
                  (abs(rows[k]['boundary_meV']), 'boundary'),
                  (abs(rows[k]['width_plus_nonlinearity_meV']), 'width+nonlinearity'))[1]
           for k in rows}
    out['largest_term'] = big
    r('Ⓛ⓶ the gap stays decomposable as `r7972` decomposed it, with LOCATION still the largest '
      'term', all(v == 'location' for v in big.values()), 'Ⓛ⓶ᵃ',
      'control: %s; repaired: %s -- location %.1f against boundary %.5f and the pair %+.5f'
      % (big['control'], big['repaired'], rows['repaired']['location_meV'],
         rows['repaired']['boundary_meV'],
         rows['repaired']['width_plus_nonlinearity_meV']))
    g('Ⓛ⓶ᵒ ⛔ AND THE PAIR`S INTERNAL SPLIT IS OWED, NOT ESTIMATED: separating `WIDTH` from '
      '`NONLINEARITY` needs the instrument`s Fisher `σ` on EACH bank -- `r7972` read it from a '
      'block this revision did not spend -- so the pair is reported together and the split is '
      'carried as owed', True,
      'r7972 had width %+.4f and nonlinearity %+.4f on the composite; neither is re-read here'
      % (dec72['width_meV'], dec72['nonlinearity_meV']))

    # ── Ⓛ⓷ and Ⓔ⓹ ──────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓛ⓷ / Ⓔ⓹  THE RESOLUTION, AND THE MINIMUM')
    print('  ' + '-' * 102)
    g('Ⓛ⓷ the comparison is node-for-node: both legs ran the SAME `%d`-node set, so the crossing '
      'is read at one coarseness and the `%.3f`-of-a-node move is a move of the interpolated '
      'crossing WITHIN a node and not a jump between nodes -- readable, but near what this mesh '
      'supports, and a finer set is what would sharpen it'
      % (len(sums), abs(moved) / node),
      L['control']['sums'] == L['repaired']['sums'] and abs(moved) < node,
      'the stretch`s nodes are %s eV' % ', '.join('%.3f' % v for v in sums[:6]))
    r('Ⓔ⓹ `Σ_min` stays at `0.060` on `r7974`s own node set', 
      abs(rows['repaired']['min_at'] - 0.060) < 1e-12
      and abs(rows['control']['min_at'] - 0.060) < 1e-12, 'Ⓔ⓹ᵃ',
      'control %.4f, repaired %.4f' % (rows['control']['min_at'], rows['repaired']['min_at']))

    ok = [a for a in RAN if a not in FAILS]
    miss = [n for n, by in REFUTED.items() if not any(a.startswith(by) for a in ok)]
    g('Ⓛ⓿ every refuted registered call has a restatement that ran and passed', not miss,
      ('%d refuted' % len(REFUTED)) if not miss else ('unasserted: %s' % ', '.join(miss)))
    out['refuted'] = dict(REFUTED)
    out['seconds'] = float(time.time() - t0)
    out['ran'], out['failed'] = RAN, FAILS
    io.open(os.path.join(HERE, 'limit.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d arm(s), %d failed, %d refuted, %.1f s'
          % (len(RAN), len(FAILS), len(REFUTED), out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
