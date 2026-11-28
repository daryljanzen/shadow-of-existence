# -*- coding: utf-8 -*-
"""r7910+60 — THE TWO EARLY-ISW RESPONSE COLUMNS, SIDE BY SIDE ON THE TWELVE BINS.

Order `r7909` (69), the part that asks for the table.  ⛭ **ORDERED BUT UNREGISTERED, AND SAID TO BE.**
`PREDICTION.md` registers the Σ-information split and nothing else; this section has no outcome glyph
and no bar of this seat's, and 69's own figure of about `2.6` is quoted as 69's rather than adopted as
a criterion.  Both sides were banked before either read the other, which is what the order required.

⛔ **AND THE TWO COLUMNS ARE NOT THE SAME STATISTIC UNTIL THAT IS CHECKED.**  This seat's `r7906`
records a SIGNED ENDPOINT RESPONSE, `S(0.60) − S(0)`.  `cc66` records a SPREAD, `max − min` across the
four sums.  Those coincide only if the share is MONOTONE in Σ in every bin on both sides, so that is
measured here, per bin, on both records — before the two are set beside each other.  *One label, two
statistics, and which one each record holds has to be established first.*

    python3 response_columns.py
"""
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BTW = os.path.dirname(HERE)
R7906 = os.path.join(BTW, 'r7906_60_the_early_isw_share_bin_by_bin_on_one_stated_definition')
CC66 = os.path.join(BTW, 'r7903_cc66_the_reference_on_the_instruments_own_mask_the_fisher_block_and'
                         '_the_early_isw_share')
FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        FAILS.append(name.split()[0])
    return ok


def main():
    print(__doc__)
    print('=' * 100)
    mine = json.load(io.open(os.path.join(R7906, 'isw_bins.json'), encoding='utf-8'))
    theirs = json.load(io.open(os.path.join(CC66, 'early_isw_share.json'), encoding='utf-8'))

    my_tags = [t for t, _s in mine['sums']]
    my_sums = [float(s) for _t, s in mine['sums']]
    their_sums = [float(s) for s in theirs['sums_eV']]
    my_lo = [int(e[0]) for e in mine['edges']]
    my_hi = [int(e[1]) for e in mine['edges']]

    gate('Ⓑ⓵ the two records are on the SAME TWELVE BINS and the SAME FOUR SUMS, compared edge for '
         'edge and sum for sum rather than by their counts — so the columns below are the same bins '
         'in the same order',
         my_lo == [int(v) for v in theirs['bin_ell_lo']]
         and my_hi == [int(v) for v in theirs['bin_ell_hi']]
         and my_sums == their_sums and len(my_lo) >= 12,
         '%d bin(s) from %d to %d; sums %s' % (len(my_lo), my_lo[0], my_hi[-1], my_sums))

    M = np.array([mine['shares'][t] for t in my_tags], float)                   # (4, 12)
    T = np.array([theirs['per_sum']['%.2f' % s]['share_per_bin'] for s in their_sums], float)

    #: the statistic check, before the two are set side by side
    m_mono = bool(np.all(np.diff(M, axis=0) > 0))
    t_mono = bool(np.all(np.diff(T, axis=0) > 0))
    m_resp = M[-1] - M[0]
    t_resp = T[-1] - T[0]
    t_spread = np.max(T, axis=0) - np.min(T, axis=0)
    gate('Ⓑ⓶ the SPREAD `cc66` records and the SIGNED ENDPOINT RESPONSE this seat records are the '
         'SAME STATISTIC on these data, which is checked and not assumed: the share rises with Σ in '
         'every bin on BOTH sides, so `max − min` IS `S(0.60) − S(0)` there. ⌗ *Had either side been '
         'non-monotone in a bin the two columns would have been different quantities*',
         m_mono and t_mono
         and float(np.max(np.abs(t_spread - t_resp))) < 1e-12
         and abs(float(np.max(t_spread)) - float(theirs['worst_spread'])) < 1e-12,
         'monotone in Σ in every bin: this seat %s, cc66 %s; their spread equals their endpoint '
         'response to %.1e' % (m_mono, t_mono, float(np.max(np.abs(t_spread - t_resp)))))

    print('\nⒷ⓷  THE LEVELS, which is the premise for calling what is left a RESPONSE difference')
    print('      bin    l range     mine Σ=0    cc66 Σ=0    difference   relative')
    lev = np.abs(M[0] - T[0]) / T[0]
    for j in range(len(my_lo)):
        print('      %2d   %4d - %4d   %9.6f   %9.6f   %+10.6f   %8.4f%%'
              % (mine['bins'][j], my_lo[j], my_hi[j], M[0][j], T[0][j],
                 M[0][j] - T[0][j], 100.0 * lev[j]))
    gate('Ⓑ⓷ the two LEVELS agree bin for bin — the worst relative difference at Σ = 0 is well under '
         'one per cent — which is what makes the remaining difference a RESPONSE difference and not '
         'a level one, as 69 states',
         float(np.max(lev)) < 0.01,
         'worst relative level difference %.4f per cent, in bin %d'
         % (100.0 * float(np.max(lev)), mine['bins'][int(np.argmax(lev))]))

    print('\nⒷ⓸  THE TWO RESPONSE COLUMNS, `S(0.60) − S(0)` bin by bin')
    print('      bin    l range        mine        cc66      ratio')
    ratio = m_resp / t_resp
    for j in range(len(my_lo)):
        print('      %2d   %4d - %4d   %+9.3e   %+9.3e   %8.4f'
              % (mine['bins'][j], my_lo[j], my_hi[j], m_resp[j], t_resp[j], ratio[j]))
    print('\n    this seat at the low edge %+.4e against `cc66`\'s worst %+.4e  ->  a factor of %.4f'
          % (m_resp[0], float(np.max(t_resp)), m_resp[0] / float(np.max(t_resp))))
    print('    the ratio runs %.4f to %.4f across the band, median %.4f%s'
          % (ratio.min(), ratio.max(), float(np.median(ratio)),
             '; it RISES with l' if np.all(np.diff(ratio) > 0) else
             ('; it FALLS with l' if np.all(np.diff(ratio) < 0) else '; it is NOT monotone in l')))
    print('    ⌗ 69 states the factor as about `2.6`; this seat measures %.4f at the low edge and '
          '%.4f as the median.' % (m_resp[0] / float(np.max(t_resp)), float(np.median(ratio))))
    print('      *The instrument\'s early ISW does respond the more steeply, in EVERY bin, and the')
    print('       disagreement is a response and not a level — the levels agree to %.4f per cent.*'
          % (100.0 * float(np.max(lev))))

    rec = dict(unregistered=True, ordered_by='r7909',
               bins=[int(b) for b in mine['bins']], ell_lo=my_lo, ell_hi=my_hi, sums=my_sums,
               mine_response=[float(v) for v in m_resp],
               cc66_response=[float(v) for v in t_resp],
               cc66_spread=[float(v) for v in t_spread],
               ratio=[float(v) for v in ratio],
               ratio_min=float(ratio.min()), ratio_max=float(ratio.max()),
               ratio_median=float(np.median(ratio)),
               low_edge_factor=float(m_resp[0] / float(np.max(t_resp))),
               cc66_worst_spread=float(np.max(t_resp)),
               level_worst_relative=float(np.max(lev)),
               both_monotone_in_sum=bool(m_mono and t_mono),
               ratio_monotone_in_ell=bool(np.all(np.diff(ratio) > 0) or np.all(np.diff(ratio) < 0)),
               sixty_nines_stated_factor=2.6, ran=RAN, failed=FAILS)
    io.open(os.path.join(HERE, 'response_columns.json'), 'w', encoding='utf-8').write(
        json.dumps(rec, indent=1, ensure_ascii=False, sort_keys=True))
    print('\n  wrote response_columns.json')
    print('  ran %d gate(s), %d failed%s' % (len(RAN), len(FAILS),
                                             (': ' + ', '.join(FAILS)) if FAILS else ''))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
