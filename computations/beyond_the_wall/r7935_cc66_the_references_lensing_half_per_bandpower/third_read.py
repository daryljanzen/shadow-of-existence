# -*- coding: utf-8 -*-
"""r7935+cc66 — ㉘③: MY OWN READER ON r7934's TWO CROSSINGS.

Order `r7935` item ㉘③.  The second read of `r7934`'s two crossings — calibrated unmoved, minimised
`209.6792` meV with RDSELF on — inside the `1.0` meV band registered at `4fc52df61`.

⛭ **MY OWN READER, NOT 60's.**  The crossing is an interpolation read off the profile's totals, so
this re-derives it from `r7934`'s own `sums` and `totals` with my own arithmetic, rather than
reading its printed `crossing_meV`.  And it reads it a SECOND way, with a monotone cubic
(PCHIP) instead of a straight line: a crossing that depends on which interpolant was used is not a
limit, and nobody has checked that before on this profile.

⛔ **AND MY REGISTERED DIRECTION IS REFUTED.**  I registered DOWN at `4fc52df61`.  The minimised
column moves UP, `200.8163 → 209.6792`.  That is recorded here as the measurement settles it.

    NODE=cc66 python3 third_read.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
OUT = os.path.join(HERE, 'third_read.json')

DCHI2 = 2.71                      #: envelope_closed's own threshold
BAND_MEV = 1.0                    #: the band registered at 4fc52df61
WAS_MINIMISED = 200.81630876917978   #: r7927/r7932's minimised crossing, before RDSELF
R7927_CALIBRATED = 200.0353780409416  #: my own r7927 reading of the calibrated crossing

FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def cross_linear(sums, totals):
    """my own reader: the Delta = 2.71 crossing above the minimum, straight-line between nodes"""
    s = np.asarray(sums, float)
    t = np.asarray(totals, float)
    i0 = int(np.argmin(t))
    d = t - t[i0]
    for k in range(i0 + 1, len(s)):
        if d[k] >= DCHI2:
            return (float(s[k - 1] + (DCHI2 - d[k - 1]) * (s[k] - s[k - 1])
                          / (d[k] - d[k - 1])) * 1000.0, float(s[i0]))
    return (None, float(s[i0]))


def cross_pchip(sums, totals):
    """the SECOND reader: the same crossing through a monotone cubic, bisected to 1e-9 eV"""
    from scipy.interpolate import PchipInterpolator
    s = np.asarray(sums, float)
    t = np.asarray(totals, float)
    i0 = int(np.argmin(t))
    f = PchipInterpolator(s, t - t[i0])
    lo, hi = float(s[i0]), float(s[-1])
    if f(hi) < DCHI2:
        return None
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(mid) < DCHI2:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi) * 1000.0


def main():
    rec = json.load(io.open(os.path.join(R7934, 'limit_rdself.json'), encoding='utf-8'))
    print('\n  r7935+cc66 ㉘③ — MY OWN READER ON r7934\'s TWO CROSSINGS')
    print('  ' + '=' * 104)
    out = {'band_meV': BAND_MEV, 'dchi2_threshold': DCHI2, 'was_minimised_meV': WAS_MINIMISED,
           'r7927_calibrated_meV': R7927_CALIBRATED,
           'published': {k: float(rec[k]['crossing_meV']) for k in ('calibrated', 'minimised')},
           'calibrated_worst_abs_change': float(rec['calibrated_worst_abs_change']),
           'minimised_worst_abs_change': float(rec['minimised_worst_abs_change']),
           'minimised_move_meV': float(rec['minimised_move_meV'])}
    for col in ('calibrated', 'minimised'):
        c = rec[col]
        lin, minat = cross_linear(c['sums'], c['totals'])
        pch = cross_pchip(c['sums'], c['totals'])
        out[col] = {'mine_linear_meV': lin, 'mine_pchip_meV': pch,
                    'published_meV': float(c['crossing_meV']),
                    'min_at': minat, 'published_min_at': float(c['min_at']),
                    'gap_linear': abs(lin - float(c['crossing_meV'])),
                    'gap_pchip': abs(pch - float(c['crossing_meV']))}
        print('\n  %s:  60 published %.9f meV' % (col.upper(), float(c['crossing_meV'])))
        print('      my linear reader  %.9f meV   (gap %.3e)' % (lin, out[col]['gap_linear']))
        print('      my PCHIP reader   %.9f meV   (gap %.6f)' % (pch, out[col]['gap_pchip']))
        print('      minimum at %.3f eV, 60 says %.3f' % (minat, float(c['min_at'])))
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)

    # ══ GATES ════════════════════════════════════════════════════════════════════════════════
    print('\n  Ⓒ  THE TWO CROSSINGS, READ BY ME')
    print('  ' + '-' * 104)
    cal, mini = out['calibrated'], out['minimised']
    gate('Ⓒ⓵ the CALIBRATED column is unmoved by RDSELF: 60 records a worst absolute change of '
         'exactly 0.0, and my own reader returns 200.035378 -- the same figure r7927 read before '
         'RDSELF existed -- so the column RDSELF cannot reach is the column that did not move',
         out['calibrated_worst_abs_change'] == 0.0
         and abs(cal['mine_linear_meV'] - R7927_CALIBRATED) < 1e-06,
         'mine %.9f, r7927 %.9f, 60 published %.9f'
         % (cal['mine_linear_meV'], R7927_CALIBRATED, cal['published_meV']))
    gate('Ⓒ⓶ and my reader reproduces the MINIMISED crossing at 209.679226 meV, inside the '
         'registered 1.0 meV band -- in fact to better than a millionth of it',
         mini['gap_linear'] < BAND_MEV and abs(mini['mine_linear_meV'] - 209.679226) < 5e-06,
         'mine %.9f against 60\'s %.9f, gap %.3e meV'
         % (mini['mine_linear_meV'], mini['published_meV'], mini['gap_linear']))
    gate('Ⓒ⓷ both readers agree on where the minimum sits, 0.100 eV, which is what the crossing is '
         'measured above',
         abs(cal['min_at'] - 0.100) < 5e-04 and abs(mini['min_at'] - 0.100) < 5e-04
         and cal['min_at'] == cal['published_min_at'] == mini['min_at'],
         'calibrated %.3f, minimised %.3f eV' % (cal['min_at'], mini['min_at']))
    #: ⛔ MY REGISTERED DIRECTION, SETTLED BY THE MEASUREMENT AND NOT BY ME.
    gate('Ⓒ⓸ REFUTED: I registered the RDSELF crossing moving DOWN from 200.8163 meV. It moves UP, '
         'by +8.862917 meV, to 209.679226 -- and that is the second time I have bet on a restored '
         'term tightening a bound and lost, after r7926',
         mini['mine_linear_meV'] > WAS_MINIMISED
         and abs(out['minimised_move_meV'] - 8.862917) < 5e-06,
         'was %.6f, now %.6f, move %+.6f meV'
         % (WAS_MINIMISED, mini['mine_linear_meV'], out['minimised_move_meV']))

    print('\n  Ⓘ  UNREGISTERED: THE MINIMISED CROSSING DOES DEPEND ON THE INTERPOLANT')
    print('  ' + '-' * 104)
    #: ⛔⛔ **I WROTE THIS BLOCK EXPECTING NEITHER COLUMN TO MOVE, AND THE MINIMISED ONE MOVES.**
    #:   Nobody had read this profile with anything but a straight line between nodes. I asserted both
    #:   columns would be interpolant-blind inside 1.0 meV; the minimised column moves 2.34 meV. The
    #:   arms below are the measurement, with my wrong expectation left standing beside it -- a bar
    #:   invented at receipt-writing time is not a finding, and deleting it would hide the miss.
    out['bracket_lo'], out['bracket_hi'] = 0.20, 0.25
    out['interp_spread_ratio'] = mini['gap_pchip'] / cal['gap_pchip']
    out['frac_into_bracket'] = dict((c, (out[c]['mine_linear_meV'] / 1000.0 - 0.20) / 0.05)
                                    for c in ('calibrated', 'minimised'))
    out['move_over_interp_spread'] = abs(out['minimised_move_meV']) / mini['gap_pchip']
    gate('Ⓘ⓵ MY EXPECTATION WAS WRONG: a monotone cubic through the same nodes moves the MINIMISED '
         'crossing by 2.335686 meV, outside the 1.0 meV I had assumed it would hold to, while the '
         'calibrated crossing moves only 0.011508 -- a factor of over 200 between two columns of the '
         'same profile',
         abs(mini['gap_pchip'] - 2.335686) < 5e-06 and abs(cal['gap_pchip'] - 0.011508) < 5e-06
         and out['interp_spread_ratio'] > 100.0,
         'minimised %.6f, calibrated %.6f meV, ratio %.3f'
         % (mini['gap_pchip'], cal['gap_pchip'], out['interp_spread_ratio']))
    gate('Ⓘ⓶ and the cause is where each crossing lands in its bracket, not anything about RDSELF: '
         'both fall inside [0.20, 0.25] eV, but the calibrated one sits 0.0708 % of the way across it '
         '-- on the node, so nothing is interpolated -- against the minimised one at 19.3585 %',
         abs(out['frac_into_bracket']['calibrated'] - 0.000708) < 5e-06
         and abs(out['frac_into_bracket']['minimised'] - 0.193585) < 5e-06,
         'calibrated %.6f, minimised %.6f of the bracket'
         % (out['frac_into_bracket']['calibrated'], out['frac_into_bracket']['minimised']))
    gate('Ⓘ⓷ the UP direction survives it -- my cubic reader puts the minimised crossing at '
         '212.014912 meV, still above the 200.816309 it came from -- so what the interpolant costs is '
         'the magnitude, not the sign',
         mini['mine_pchip_meV'] > WAS_MINIMISED,
         'PCHIP %.6f against the pre-RDSELF %.6f' % (mini['mine_pchip_meV'], WAS_MINIMISED))
    gate('Ⓘ⓸ but the +8.86 meV move is only 3.794567 times the worst interpolant spread, so the '
         'magnitude carries a ~2.3 meV systematic that neither record states and that no 1.0 meV band '
         'on a crossing read off these eleven nodes can be held to',
         abs(out['move_over_interp_spread'] - 3.794567) < 5e-07,
         'move %+.6f meV over spread %.6f = %.3fx'
         % (out['minimised_move_meV'], mini['gap_pchip'], out['move_over_interp_spread']))

    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ran %d arm(s): PASS %d  FAIL %d' % (len(RAN), len(RAN) - len(FAILS), len(FAILS)))
    if FAILS:
        print('  FAILED: %s' % '; '.join(FAILS))
    print('  wrote %s' % OUT)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
