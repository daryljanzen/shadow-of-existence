# -*- coding: utf-8 -*-
"""r7933+cc66 — ㉘②: THE SECOND READ OF 60's OWN DRAG RULER.

Order `r7933` item ㉘②.  `r_d` at my four sums, **anchored and unanchored**, and the three
elasticities, against `r7929`'s ③ table, inside the band registered in `PREDICTION.md`.

⛭ **60's MODULE IS RUN AS COMMITTED, not read.**  `ruler.py` was executed and reproduced its own
`ruler.json` at `0.000e+00` on every series, so the record is live and the module deterministic.

⛔ **THE ANCHORED SERIES DOES NOT EXIST IN 60's RECORD** — 69's anchoring ruling came after `r7932`.
So it is formed here, and the rule is declared: `anchored(Σ) = unanchored(Σ) · mine(0.06) /
unanchored(0.06)`, a single multiplicative factor that fixes the level at the control's point and
touches no response.

⛔ **AND MY FULL-PRECISION TABLE IS USED, NOT 60's COPY OF IT.**  `ruler.json` carries my values
rounded to three decimals (`145.646`, `145.808`, …) and my elasticities to three
(`-0.519`, `-0.26`, `-0.129`), *"read as the order states them"*.  A second read that compared
against those would be checking 69's relay, not my measurement.

    NODE=cc66 python3 second_read.py
"""
import glob
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7929 = glob.glob(os.path.join(BW, 'r7929_cc66_*'))[0]
R7932 = glob.glob(os.path.join(BW, 'r7932_60_*'))[0]
OUT = os.path.join(HERE, 'second_read.json')

SUMS = ('0.0', '0.06', '0.15', '0.3')
ANCHOR = '0.06'
#: the three figures 69's relay quotes, which Ⓡ tests the module against
RELAY_ELAST = {'H0': -0.529, 'Om': -0.264, 'ombh2': -0.131}
RELAY_TREND = 0.00526
KEYMAP = {'H0': 'H0', 'Om': 'Ω_m', 'ombh2': 'ω_b'}

FAILS, RAN = [], []


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    g = json.load(io.open(os.path.join(R7929, 'drag_ruler.json'), encoding='utf-8'))
    r = json.load(io.open(os.path.join(R7932, 'ruler.json'), encoding='utf-8'))

    mine = {s: float(g['nodes'][('%.2f' % float(s))]['rdrag']) for s in SUMS}
    unanch = {s: float(r['r_d'][s]) for s in SUMS}
    mine_el = {k: float(g['elasticity_rdrag'][k]) for k in ('H0', 'Om', 'ombh2')}
    sixty_el = {k: float(r['elasticities'][KEYMAP[k]]) for k in mine_el}

    print('\n  r7933+cc66 ㉘② — THE SECOND READ OF 60\'s OWN DRAG RULER')
    print('  ' + '=' * 104)

    #: the anchor, declared
    fac = mine[ANCHOR] / unanch[ANCHOR]
    anch = {s: unanch[s] * fac for s in SUMS}
    resid = {s: anch[s] - mine[s] for s in SUMS}
    ratio = {s: unanch[s] / mine[s] for s in SUMS}
    rel = {k: abs(sixty_el[k] - mine_el[k]) / abs(mine_el[k]) for k in mine_el}

    print('\n  %6s %16s %16s %16s %14s %12s'
          % ('Sum', 'mine (r7929)', '60 unanchored', '60 anchored', 'anch resid', 'unanch/mine'))
    for s in SUMS:
        print('  %6s %16.9f %16.9f %16.9f %+14.6f %12.6f'
              % (s, mine[s], unanch[s], anch[s], resid[s], ratio[s]))
    print('\n  anchor factor %.12f, from mine(%s) / unanchored(%s)' % (fac, ANCHOR, ANCHOR))
    print('  elasticities:  ' + '   '.join(
        '%s 60 %+.6f mine %+.6f (%.3f%%)' % (k, sixty_el[k], mine_el[k], 100.0 * rel[k])
        for k in ('H0', 'Om', 'ombh2')))

    out = {'mine': mine, 'unanchored': unanch, 'anchored': anch, 'anchored_residual': resid,
           'unanchored_over_mine': ratio, 'anchor_factor': fac,
           'anchor_rule': 'anchored(S) = unanchored(S) * mine(0.06) / unanchored(0.06)',
           'elasticity_mine': mine_el, 'elasticity_60': sixty_el,
           'elasticity_relative_on_full_precision': rel,
           'elasticity_relative_60_published': {k: float(r['elasticity_relative'][KEYMAP[k]])
                                                for k in mine_el},
           'reference_rounded_in_60s_record': {s: float(r['reference_r_d'][s]) for s in SUMS},
           'trend_60': float(r['trend']['r_d']), 'trend_mine': float(r['trend']['reference']),
           'level_spread_60': float(r['level_departure_spread']),
           'level_departure_60': {s: float(r['level_departure'][s]) for s in SUMS},
           'zdrag_60': float(r['drag_epoch']['z_drag']),
           'zrec_60': float(r['drag_epoch']['z_rec']),
           'zdrag_mine': float(g['at_the_point']['zdrag'])}
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)

    # ══ GATES ════════════════════════════════════════════════════════════════════════════════
    print('\n  Ⓡ  THE REPRODUCTION TEST -- 69\'s RELAY AGAINST THE MODULE')
    print('  ' + '-' * 104)
    gate('Ⓡ⓵ the committed module returns the three elasticities the order quotes -- H0 -0.529, '
         'Om -0.264, wb -0.131 -- each to within half a printed digit',
         all(abs(sixty_el[k] - RELAY_ELAST[k]) < 5e-04 for k in sixty_el),
         '  '.join('%s %+.6f vs relayed %+.3f' % (k, sixty_el[k], RELAY_ELAST[k])
                   for k in ('H0', 'Om', 'ombh2')))
    gate('Ⓡ⓶ and its Sigma trend is +0.526 per cent to the same precision, against my 0.530872',
         abs(out['trend_60'] - RELAY_TREND) < 5e-06,
         'module %.6f per cent, relayed %.3f, mine %.6f'
         % (100.0 * out['trend_60'], 100.0 * RELAY_TREND, 100.0 * out['trend_mine']))

    print('\n  Ⓐ  THE ANCHORED RULER')
    print('  ' + '-' * 104)
    gate('Ⓐ⓵ at Sigma = 0.06 the anchored r_d equals my 145.807988 Mpc to < 1e-06 Mpc -- which is '
         'what an anchor MEANS, and the one place the two rulers cannot differ',
         abs(resid[ANCHOR]) < 1e-06 and abs(anch[ANCHOR] - 145.807988) < 5e-06,
         'anchored %.9f against mine %.9f, residual %.3e' % (anch[ANCHOR], mine[ANCHOR],
                                                            resid[ANCHOR]))
    worst = max(abs(resid[s]) for s in SUMS if s != ANCHOR)
    gate('Ⓐ⓶ at the other three sums the anchored ruler differs from my table by under 0.05 Mpc, '
         'as registered',
         worst < 0.05, 'worst %+.6f Mpc, at Sigma = %s'
         % (resid[max((s for s in SUMS if s != ANCHOR), key=lambda s: abs(resid[s]))],
            max((s for s in SUMS if s != ANCHOR), key=lambda s: abs(resid[s]))))
    up = [abs(resid[s]) for s in ('0.06', '0.15', '0.3')]
    gate('Ⓐ⓷ and the residuals grow monotonically with Sigma ABOVE the anchor, over '
         '0.06 -> 0.15 -> 0.30, because a trend difference integrates',
         all(up[i] < up[i + 1] for i in range(len(up) - 1)),
         '  '.join('%s %.6f' % (s, abs(resid[s])) for s in ('0.06', '0.15', '0.3')))
    #: ⛔ MY FIRST FORM OF THIS ARM WAS A GUESS AND IT IS REFUTED, in the direction that flatters
    #:   the derivation rather than me. *I asked whether the worst residual sat at the ZERO node,
    #:   on a hunch that the two rulers differ in the SHAPE of the rise and not only in its total.
    #:   They do not, materially: the zero node is the SMALLEST residual above zero (`+0.001720`)
    #:   and the worst is at `0.30` (`-0.005769`) -- which is what the `0 -> 0.30` trend difference
    #:   alone predicted, `0.006` Mpc. ⇒ The arm is replaced by the claim the numbers support: the
    #:   derivation behind Ⓐ⓶ was ACCURATE, to four per cent, and the band's order of magnitude of
    #:   headroom was never needed.*
    derived = 0.005 / 100.0 * mine[ANCHOR] * (0.30 - 0.06) / 0.30
    out['derived_residual_estimate'] = derived
    gate('Ⓐ⓸ UNREGISTERED: my DERIVATION of Ⓐ⓶\'s band was accurate, not merely safe -- it '
         'predicted 0.0058 Mpc from the trend difference alone and the worst residual is '
         '0.005769, inside ten per cent of it, so the two rulers differ in the TOTAL of the rise '
         'and not in its shape',
         abs(abs(resid['0.3']) - derived) / derived < 0.10,
         'derived %.6f Mpc, worst measured %+.6f at 0.30; zero node only %+.6f'
         % (derived, resid['0.3'], resid['0.0']))
    gate('Ⓐ⓹ UNREGISTERED: and the residual CHANGES SIGN across the anchor -- above mine below it, '
         'below mine above it -- which is what a shallower rise anchored in the middle must do',
         resid['0.0'] > 0.0 > resid['0.15'] and resid['0.15'] > resid['0.3']
         and out['trend_60'] < out['trend_mine'],
         '%+.6f at 0, %+.6f at 0.15, %+.6f at 0.30; trends %.6f vs mine %.6f per cent'
         % (resid['0.0'], resid['0.15'], resid['0.3'],
            100.0 * out['trend_60'], 100.0 * out['trend_mine']))

    print('\n  Ⓤ  THE UNANCHORED RULER, AND 69\'s "PURE OFFSET" RULING')
    print('  ' + '-' * 104)
    gate('Ⓤ⓵ the unanchored-over-mine ratio lies in 1.020-1.035 at every one of the four sums',
         all(1.020 <= ratio[s] <= 1.035 for s in SUMS),
         '  '.join('%s %.6f' % (s, ratio[s]) for s in SUMS))
    spread_pts = 100.0 * (max(ratio.values()) - min(ratio.values()))
    gate('Ⓤ⓶ and it is FLAT to under 0.2 percentage points across the four, so 69\'s "pure offset" '
         'ruling HOLDS -- anchoring moves the level and not the responsiveness',
         spread_pts < 0.2, 'spread %.6f percentage points, which is %.0f times inside the band'
         % (spread_pts, 0.2 / spread_pts if spread_pts > 0 else float('inf')))

    print('\n  Ⓥ  UNREGISTERED: WHAT THE SECOND READ SEES THAT 60\'s OWN READ COULD NOT')
    print('  ' + '-' * 104)
    pub = out['elasticity_relative_60_published']
    big_full = max(rel, key=lambda k: rel[k])
    big_pub = max(pub, key=lambda k: pub[k])
    gate('Ⓥ⓵ 60\'s record compares against my values ROUNDED to three decimals, and on my full '
         'precision the largest relative elasticity departure is wb and not H0 -- so which '
         'parameter the two rulers agree least about changes with the rounding',
         big_full == 'ombh2' and big_pub == 'H0',
         'full precision %s   ||   60 published %s'
         % ('  '.join('%s %.3f%%' % (k, 100.0 * rel[k]) for k in ('H0', 'Om', 'ombh2')),
            '  '.join('%s %.3f%%' % (k, 100.0 * pub[k]) for k in ('H0', 'Om', 'ombh2'))))
    gate('Ⓥ⓶ and all three still agree to under three per cent on full precision, so the '
         'conclusion 60 drew survives the correction even though its ordering does not',
         max(rel.values()) < 0.03, 'worst %.3f per cent' % (100.0 * max(rel.values())))
    gate('Ⓥ⓷ the borrowed drag epoch is the whole of the level: 60\'s z_drag is 1021.177885 '
         'against the instrument\'s literal z_rec 1089.9, and my own z_drag at the point is '
         '1060.343598 -- between the two, which is why its ruler is LONGER than mine',
         abs(out['zdrag_60'] - 1021.177885) < 5e-06 and abs(out['zrec_60'] - 1089.9) < 5e-06
         and out['zdrag_60'] < out['zdrag_mine'] < out['zrec_60'],
         '60 %.6f < mine %.6f < z_rec %.1f'
         % (out['zdrag_60'], out['zdrag_mine'], out['zrec_60']))

    #: ⛭ RE-DUMPED AFTER THE GATES, and this is the THIRD pass to need it: `r7927` came back for
    #:   `tightening_order`, `r7931` for `band_monotone_down`, and this one for
    #:   `derived_residual_estimate`. The rule, now written down: a key computed in the gate block
    #:   is NOT in the record unless the record is written after the gates.
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ' + '=' * 104)
    print('  ran %d arm(s): PASS %d  FAIL %d' % (len(RAN), len(RAN) - len(FAILS), len(FAILS)))
    if FAILS:
        print('  FAILED: %s' % '; '.join(FAILS))
    print('  wrote %s' % OUT)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
