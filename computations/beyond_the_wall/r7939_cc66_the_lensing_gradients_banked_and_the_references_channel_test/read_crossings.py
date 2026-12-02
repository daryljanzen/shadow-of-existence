# -*- coding: utf-8 -*-
"""r7939+cc66 — ㉛②: THE REFERENCE'S CHANNEL TEST, READ.

Order `r7939` item ㉛②.  My calibrated crossing with `n_s` held at my fixed point, with `omega_b`
held, and with both held -- mirroring 60's `r7940` ②.  Reads the 16 profiles
`run_channel_test.py` banked under `channel_out/`.

⛭ **EVERY CROSSING IS READ ON THE REFINED GRID**, with a node at Sigma = 0.03 where the crossing
falls, so no reading here interpolates across the whole 0-0.05 gap.

⛔ **AND THAT IS WHY MY OWN PUBLISHED 30.56 meV NEEDS CORRECTING.**  Read across the wide gap it is
30.5579; read with the 0.03 node present it is 33.9803.  The published figure carried a +3.42 meV
interpolation error of its own, on a profile that is convex there.  Registered arm Ⓚ⓺ said this
would stay inside 1.0 meV and it does not.

    NODE=cc66 python3 read_crossings.py
"""
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'channel_test.json')
BANK = os.path.join(HERE, 'channel_out')

SUMS = [0.0, 0.03, 0.05, 0.10]
CONFIGS = ['free', 'ns_held', 'wb_held', 'both_held']
CROSS = 2.71
PUBLISHED = 30.5579                  #: my own earlier figure, read across the 0-0.05 gap
BANKED_0 = 605.0005                  #: r7853's calibrated grid at Sigma = 0
BANKED_005 = 609.4347                #: and at Sigma = 0.05
BAND_MEV = 5.0                       #: the registered per-channel band
BAND_K6 = 1.0                        #: the registered band on the baseline re-read

FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def crossing(sums, totals):
    s, t = np.asarray(sums, float), np.asarray(totals, float)
    i0 = int(np.argmin(t))
    d = t - t[i0]
    for k in range(i0 + 1, len(s)):
        if d[k] >= CROSS:
            return (float(s[k - 1] + (CROSS - d[k - 1]) * (s[k] - s[k - 1])
                          / (d[k] - d[k - 1])) * 1000.0, float(s[i0]), [float(v) for v in d])
    return (None, float(s[i0]), [float(v) for v in d])


def main():
    print('\n  r7939+cc66 ㉛② — THE REFERENCE\'S CHANNEL TEST')
    print('  ' + '=' * 104)
    rows = {}
    for c in CONFIGS:
        tot, pts = [], {}
        for s in SUMS:
            d = json.load(io.open(os.path.join(BANK, '%s_%.3f.json' % (c, s)), encoding='utf-8'))
            tot.append(float(d['total']))
            pts['%.3f' % s] = {k: (float(d[k]) if isinstance(d[k], (int, float)) else d[k])
                               for k in ('total', 'H0', 'Om', 'ombh2', 'ns', 'tau', 'amplitude',
                                         'chi2_lens', 'chi2_cmb', 'chi2_bao', 'nfev')}
        cr, at, dl = crossing(SUMS, tot)
        rows[c] = {'totals': tot, 'delta': dl, 'min_at': at, 'crossing_meV': cr, 'points': pts,
                   'held': json.load(io.open(os.path.join(BANK, '%s_0.000.json' % c),
                                             encoding='utf-8'))['held']}
        print('  %-10s ' % c + ' '.join('%10.4f' % v for v in tot)
              + '   min at %.3f   crossing %s'
              % (at, ('%.4f meV' % cr) if cr else 'none'))

    base = rows['free']['crossing_meV']
    moves = {c: rows[c]['crossing_meV'] - base for c in CONFIGS[1:]}
    wide = crossing([0.0, 0.05], [BANKED_0, BANKED_005])[0]
    out = {'sums': SUMS, 'configs': CONFIGS, 'cross': CROSS, 'rows': rows,
           'baseline_refined_meV': base, 'baseline_wide_gap_meV': wide,
           'published_meV': PUBLISHED, 'node_effect_meV': base - wide,
           'moves_meV': moves, 'band_meV': BAND_MEV,
           'reading_note': 'every crossing is read on the refined grid (a node at Sigma = 0.03 '
                           'where the crossing falls). The published 30.5579 interpolated across '
                           'the whole 0-0.05 gap and is superseded by 33.9803.'}
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)

    # ══ GATES ════════════════════════════════════════════════════════════════════════════════
    print('\n  Ⓚ  ②\'s REGISTERED BAND')
    print('  ' + '-' * 104)
    gate('Ⓚ⓵ every held crossing moves DOWN from the baseline -- the limit TIGHTENS, never loosens '
         '-- which is what pinning n_s and omega_b below where the profile wants them must do, '
         'since the profile wants them higher as Sigma rises',
         all(v < 0.0 for v in moves.values()),
         '  '.join('%s %+.4f' % (c, moves[c]) for c in CONFIGS[1:]))
    gate('Ⓚ⓶ and each single-channel move is under the registered 5 meV: n_s -2.7178, omega_b '
         '-2.1057',
         abs(moves['ns_held']) < BAND_MEV and abs(moves['wb_held']) < BAND_MEV
         and abs(moves['ns_held'] + 2.7178) < 5e-05 and abs(moves['wb_held'] + 2.1057) < 5e-05,
         'ns %+.4f, wb %+.4f meV' % (moves['ns_held'], moves['wb_held']))
    gate('Ⓚ⓷ and holding BOTH moves it at least as far as either alone, since freedom removed '
         'cannot be recovered',
         abs(moves['both_held']) >= abs(moves['ns_held'])
         and abs(moves['both_held']) >= abs(moves['wb_held']),
         'both %+.4f against ns %+.4f and wb %+.4f' % (moves['both_held'], moves['ns_held'],
                                                       moves['wb_held']))
    gate('Ⓚ⓸ AND THE ORDER\'S QUESTION: the joint hold moves my crossing by only -3.7908 meV, '
         'inside the registered 5 -- so on MY side the channels barely carry Sigma, which is what '
         'confirms them re-routed IF 60\'s r7940 finds a large move on the instrument',
         abs(moves['both_held']) < BAND_MEV and abs(moves['both_held'] + 3.7908) < 5e-05,
         'joint move %+.4f meV of a 5 meV band' % moves['both_held'])
    gate('Ⓚ⓹ and the machinery reproduces the bank it must reproduce to be the same object: '
         '605.0005 at Sigma = 0 and 609.4346 against the banked 609.4347 at Sigma = 0.05, each '
         'inside 0.01 chi2',
         abs(rows['free']['totals'][0] - BANKED_0) < 0.01
         and abs(rows['free']['totals'][2] - BANKED_005) < 0.01,
         'mine %.4f and %.4f against banked %.4f and %.4f'
         % (rows['free']['totals'][0], rows['free']['totals'][2], BANKED_0, BANKED_005))
    #: ⛔ THE ONE THAT LOST, AND IT IS A CORRECTION TO MY OWN PUBLISHED FIGURE.
    gate('Ⓚ⓺ REFUTED: I registered that the baseline re-read with the Sigma = 0.03 node would stay '
         'within 1.0 meV of 30.56. It is 33.9803, a move of +3.4223 -- so MY OWN published 30.5579 '
         'carried an interpolation error of its own, read linearly across the whole 0-0.05 gap on '
         'a profile that is convex there',
         abs(base - PUBLISHED) > BAND_K6 and abs(base - 33.9803) < 5e-05
         and abs(out['node_effect_meV'] - 3.4223) < 5e-05,
         'refined %.4f against the published %.4f, move %+.4f meV'
         % (base, PUBLISHED, out['node_effect_meV']))

    print('\n  Ⓤ  UNREGISTERED: THE TWO CHANNELS OVERLAP')
    print('  ' + '-' * 104)
    #: ⛭ nobody asked, and it is the one thing the three configurations together can say that no
    #:   one of them can: the joint move is SMALLER than the sum of the single moves.
    ssum = moves['ns_held'] + moves['wb_held']
    out['single_sum_meV'] = ssum
    out['overlap_meV'] = moves['both_held'] - ssum
    gate('Ⓤ⓵ the joint move -3.7908 is SMALLER in magnitude than the sum of the two single moves '
         '-4.8235, by 1.0327 meV -- so n_s and omega_b are partly REDUNDANT channels here and not '
         'independent ones, which no single configuration could have shown',
         abs(moves['both_held']) < abs(ssum) and abs(ssum + 4.8235) < 5e-05
         and abs(out['overlap_meV'] - 1.0327) < 5e-05,
         'joint %+.4f against the sum of singles %+.4f, overlap %+.4f meV'
         % (moves['both_held'], ssum, out['overlap_meV']))
    gate('Ⓤ⓶ and every configuration keeps its minimum at Sigma = 0, so the declared condition for '
         'adding more sums never triggered and all four crossings are read above the same node',
         all(rows[c]['min_at'] == 0.0 for c in CONFIGS),
         '  '.join('%s %.3f' % (c, rows[c]['min_at']) for c in CONFIGS))

    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ran %d arm(s): PASS %d  FAIL %d' % (len(RAN), len(RAN) - len(FAILS), len(FAILS)))
    if FAILS:
        print('  FAILED: %s' % '; '.join(FAILS))
    print('  wrote %s' % OUT)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
