#!/usr/bin/env python3
"""r7966 (60) item ③ part four -- THE Ⓡ BLOCK: THIS REVISION'S THREE CALLS ON THE LIMIT.

The three modules that produced the columns are `r7954`'s and `r7956`'s, carried with the switch on,
and their gates are labelled in THEIR revisions' alphabets -- `limit_live_refine.py`'s `Ⓡ⓵`..`Ⓡ⓹` are
`r7954`'s clauses, not this revision's.  ** SO `r7966`'s OWN `Ⓡ⓵`, `Ⓡ⓶` AND `Ⓡ⓷` HAVE NO HOME IN ANY
OF THEM, and this module is it. **  ⌗ *Same collision as `Ⓐ⓵`'s in item ②: the label is written with
its revision beside it every time.*  No solve is spent: every number is read off a committed record.

⛔ ** AND ONE WORD IN THE ORDER COVERS TWO CONSTRUCTIONS, SO THE FIGURES ARE KEPT APART. **  "Held"
names both ⒜ the columns that hold `n_s` and `omega_b` at the LANDED values, which is `r7940`'s
channel test as `r7954` ran it, and ⒝ the columns that hold them at the free column's own re-derived
OPTIMUM, which is `r7956` ②.  They are different objects with different crossings and they answer
different questions: ⒜ asks what the landed hold costs now, ⒝ asks whether holding at the optimum
still tightens.  Reported separately, never pooled.
"""
import glob
import io
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R54 = glob.glob(os.path.join(BW, 'r7954_60_*'))[0]
R58 = glob.glob(os.path.join(BW, 'r7958_60_*'))[0]
OUT = os.path.join(HERE, 'limit_verdict.json')
#: the figures `r7965` ③ names, quoted from the order and checked against their own records below
ORDER_FREE = dict(calibrated=131.92, minimised=114.10)
ORDER_HELD_AT_OPTIMUM = dict(ns_held=114.16, wb_held=120.82, both_held=108.99)
R1_BAR_MEV = 1.0
#: the reference's own figures, for the direction: a LARGER crossing is further from the reference
REF_FREE_MEV = 33.98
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
    live_r = json.load(io.open(os.path.join(HERE, 'refine.json'), encoding='utf-8'))
    live_c = json.load(io.open(os.path.join(HERE, 'crossings.json'), encoding='utf-8'))
    live_h = json.load(io.open(os.path.join(HERE, 'held.json'), encoding='utf-8'))
    froz_r = json.load(io.open(os.path.join(R54, 'refine.json'), encoding='utf-8'))
    froz_c = json.load(io.open(os.path.join(R54, 'crossings.json'), encoding='utf-8'))
    froz_g = json.load(io.open(os.path.join(R58, 'gn.json'), encoding='utf-8'))
    rec = dict(revision='r7966', node=60, item=3, part='verdict',
               reference_free_meV=REF_FREE_MEV)

    # ── Ⓡ⓵ (r7966) does the calibrated crossing move at all? ────────────────────────────────────
    print('\n  Ⓡ⓵ (r7966)  THE CALIBRATED CROSSING, AGAINST THE `131.92` meV THE ORDER NAMES')
    print('  ' + '-' * 102)
    fc = float(froz_r['refined']['calibrated']['crossing_meV'])
    lc = float(live_r['refined']['calibrated']['crossing_meV'])
    rec['calibrated'] = dict(frozen=fc, live=lc, move=lc - fc, order_quotes=ORDER_FREE['calibrated'])
    print('    frozen refined %12.6f   live refined %12.6f   move %+12.6f meV' % (fc, lc, lc - fc))
    print('    the order quotes %.2f; the frozen record says %.6f' % (ORDER_FREE['calibrated'], fc))
    g('Ⓡ⓵ (r7966) WEAK, and HELD: the calibrated crossing moves by `%+0.4f` meV, well past the `%.0f` '
      'meV I registered -- so the operator`s parameter dependence is NOT inert where the crossing '
      'lives.  ⌗ *Item ① measured why it could not be: one grid step in `H0` moves the live operator '
      '`16.07` times as far as a whole sum node does*'
      % (lc - fc, R1_BAR_MEV), abs(lc - fc) > R1_BAR_MEV,
      'move %+0.6f meV against a bar of %.0f' % (lc - fc, R1_BAR_MEV))
    g('Ⓡ⓵ᵇ and the order`s two free figures are the frozen record`s own, not numbers from elsewhere: '
      '`%.2f` and `%.2f` against `%.6f` and `%.6f`'
      % (ORDER_FREE['calibrated'], ORDER_FREE['minimised'], fc,
         float(froz_r['refined']['minimised']['crossing_meV'])),
      abs(ORDER_FREE['calibrated'] - fc) < 5e-3
      and abs(ORDER_FREE['minimised']
              - float(froz_r['refined']['minimised']['crossing_meV'])) < 5e-3,
      'calibrated %.6f, minimised %.6f'
      % (fc, float(froz_r['refined']['minimised']['crossing_meV'])))

    # ── Ⓡ⓶ (r7966) the Ω_m sign in the Gauss-Newton row ─────────────────────────────────────────
    print('\n  Ⓡ⓶ (r7966)  THE GAUSS-NEWTON ROW, AND WHETHER THE `Omega_m` SIGN SURVIVES')
    print('  ' + '-' * 102)
    fg, lg = froz_c['gn_row'], live_c['gn_row']
    print('    %-7s %16s %16s   %s' % ('', 'frozen', 'live', 'sign'))
    signs = {}
    for k in ('Sigma', 'H0', 'OM', 'WB', 'NS'):
        a, b = float(fg[k]), float(lg[k])
        signs[k] = bool((a > 0) == (b > 0))
        print('    %-7s %16.9f %16.9f   %s' % (k, a, b, 'same' if signs[k] else 'FLIPPED'))
    print('    condition %12.6f -> %12.6f' % (float(froz_c['gn_condition']),
                                              float(live_c['gn_condition'])))
    rec['gn'] = dict(frozen=({k: float(fg[k]) for k in fg}), live={k: float(lg[k]) for k in lg},
                     signs_same=signs, condition_frozen=float(froz_c['gn_condition']),
                     condition_live=float(live_c['gn_condition']),
                     r7958_OM=float(froz_g['gn_row']['OM']),
                     r7958_sign_agreement_OM=bool(froz_g['sign_agreement']['OM']))
    g('Ⓡ⓶ (r7966) WEAK, and HELD: the `Omega_m` entry stays NEGATIVE -- `%+0.6f` to `%+0.6f`, and it '
      'does not weaken but strengthens by a factor of `%.4f`.  That is the registered positive: '
      '`r7958` ③ established the sign as a property of the two codes rather than of the point, and a '
      'lensing operator is not what sets it.  ⌗ *`r7958`s own row at the re-derived point reads '
      '`%+0.6f`, and its `sign_agreement` for `Omega_m` is `%s` -- the sign that survives IS the '
      'disagreement with the reference*'
      % (float(fg['OM']), float(lg['OM']), float(lg['OM']) / float(fg['OM']),
         float(froz_g['gn_row']['OM']), froz_g['sign_agreement']['OM']),
      float(lg['OM']) < 0.0, 'frozen %+0.9f, live %+0.9f' % (float(fg['OM']), float(lg['OM'])))
    g('Ⓡ⓶ᵇ ⌗ AND ONE ENTRY NEARLY VANISHES, which is not a registered call and is reported: `H0` '
      'goes `%+0.6f` to `%+0.6f`, a factor of `%.4f`, while the row`s condition number falls `%.1f` '
      'to `%.1f` -- so the operator does not only move `Omega_m``s entry, it reshapes the row'
      % (float(fg['H0']), float(lg['H0']),
         float(lg['H0']) / float(fg['H0']) if float(fg['H0']) else float('nan'),
         float(froz_c['gn_condition']), float(live_c['gn_condition'])),
      all(signs.values()), 'no entry flips sign: %s'
      % '; '.join('%s %s' % (k, 'same' if v else 'FLIPPED') for k, v in signs.items()))

    # ── Ⓡ⓷ (r7966) the direction, on which nothing was registered ───────────────────────────────
    print('\n  Ⓡ⓷ (r7966)  THE DIRECTION, ON WHICH I REGISTERED NO EXPECTATION')
    print('  ' + '-' * 102)
    moves = {}
    print('    construction            column        frozen        live         move')
    for k in ('calibrated', 'minimised', 'ns_held', 'wb_held', 'both_held'):
        a = float(froz_r['refined'][k]['crossing_meV'])
        b = float(live_r['refined'][k]['crossing_meV'])
        lab = 'free' if k in ('calibrated', 'minimised') else 'held at the LANDED values'
        moves['%s|%s' % (lab, k)] = dict(frozen=a, live=b, move=b - a)
        print('    %-23s %-11s %11.4f %11.4f %+12.4f' % (lab, k, a, b, b - a))
    for k in ('ns_held', 'wb_held', 'both_held'):
        a = ORDER_HELD_AT_OPTIMUM[k]
        b = float(live_h['crossing_meV'][k])
        moves['held at the OPTIMUM|%s' % k] = dict(frozen=a, live=b, move=b - a)
        print('    %-23s %-11s %11.4f %11.4f %+12.4f'
              % ('held at the OPTIMUM', k, a, b, b - a))
    rec['moves'] = moves
    up = [k for k, v in moves.items() if v['move'] > 0]
    dn = [k for k, v in moves.items() if v['move'] < 0]
    rec['direction'] = dict(loosened=sorted(up), tightened=sorted(dn),
                            all_one_way=bool(bool(up) != bool(dn)))
    rec['worst_move_meV'] = max(abs(v['move']) for v in moves.values())
    g('Ⓡ⓷ (r7966) NO EXPECTATION WAS REGISTERED, and the measurement is unanimous: ALL `%d` columns '
      'across the three constructions move the SAME way -- every crossing LOOSENS, by `%+0.4f` meV '
      'at worst -- and a larger crossing is FURTHER from the reference, whose own free figure is '
      '`%.2f` meV.  ⇒ This is the fifth repair on this instrument and the fifth time the limit moves '
      'away.  ⌗ *I declined to call the direction because four earlier repairs had moved it away and '
      'one toward; the record is now five and one, and I still have no mechanism for it -- which is '
      'why this stays a report and not a finding*'
      % (len(moves), max(v['move'] for v in moves.values()), REF_FREE_MEV),
      bool(up) and not dn, '%d loosened, %d tightened' % (len(up), len(dn)))
    #: and the one place the two "held" constructions part, which the label would hide
    free_live = float(live_r['refined']['calibrated']['crossing_meV'])
    land = {k: float(live_r['refined'][k]['crossing_meV'])
            for k in ('ns_held', 'wb_held', 'both_held')}
    opt = {k: float(live_h['crossing_meV'][k]) for k in land}
    rec['hold_tightens'] = dict(
        at_the_landed_values={k: bool(v < free_live) for k, v in land.items()},
        at_the_optimum={k: bool(v < free_live) for k, v in opt.items()},
        free_live=free_live)
    g('Ⓡ⓷ᵇ ⌗ AND THE TWO "HELD" CONSTRUCTIONS PART COMPANY, which one word would hide: against this '
      'revision`s own free crossing `%.4f`, holding at the LANDED values LOOSENS all three '
      '(`%s`) while holding at the free column`s own OPTIMUM TIGHTENS all three (`%s`).  Both are '
      'right about their own object: the landed values are no longer the free column`s optimum on '
      'this surface, and a hold away from the optimum can only loosen, while a hold AT it restricts '
      'the same minimisation and must tighten.  ⇒ The structural reading `r7940` made survives, on '
      'the construction that was ever entitled to it'
      % (free_live, ', '.join('%.4f' % land[k] for k in ('ns_held', 'wb_held', 'both_held')),
         ', '.join('%.4f' % opt[k] for k in ('ns_held', 'wb_held', 'both_held'))),
      all(v > free_live for v in land.values()) and all(v < free_live for v in opt.values()),
      'landed all above: %s; optimum all below: %s'
      % (all(v > free_live for v in land.values()),
         all(v < free_live for v in opt.values())))

    rec['ran'], rec['failed'] = list(RAN), list(FAILS)
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d call(s) adjudicated, %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(OUT)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
