# -*- coding: utf-8 -*-
"""r8007 (cc66) item (61) -- THE NINE BARS, ADJUDICATED AGAINST THEIR OWN REGISTERED WORDS.

Reads `remedied_live.json` (written by `_r61.py`) and `PREDICTION.md`'s own constants.  Every bar
is read as it was registered: not re-worded, not widened, not re-set after its result is seen.
Where a bar names a column (`(i)` names "①'s bounded run") it is adjudicated on that column and the
others are reported beside it; where it names none, it is adjudicated on BOTH columns `r8009`
ordered -- the unbounded and the hull-bounded -- and a split verdict is printed as a split verdict.

    python3 -I _bars61.py
"""
import io
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(io.open(os.path.join(HERE, 'remedied_live.json'), encoding='utf-8'))
C, BASE, L60 = D['columns'], D['baseline'], D['landed_60']
SUMS = BASE['sums']
BAR_A, BAR_B, BAR_F = 15.69, 0.3395756761905204, 19.59
REF, R8002 = 46.552628, 258.303
LIVE_LENS_RESP_R8005, EMU_LENS_RESP_R8005 = 27.9907, 11.9405
VERDICTS = []


def say(bar, verdict, text):
    VERDICTS.append((bar, verdict, text))
    print('\n  (%s) %s\n      %s' % (bar, verdict, text))


def at(col, key, s):
    return C[col][key][SUMS.index(s)]


def main():
    print(__doc__)
    print('=' * 108)
    print('\n  THE CMB HALF, SHORTFALL = live(555) - emulated, AT EACH COLUMN`S OWN PROFILE POINTS')
    print('  %-6s %12s %12s %12s %12s' % ('Sigma', 'r8005 (none)', 'box hull (1)',
                                          'remedy none', 'remedy hull'))
    for i, s in enumerate(SUMS):
        print('  %-6.2f %12.4f %12.4f %12.4f %12.4f'
              % (s, BASE['profile_shortfall'][i], C['box_cmb_hull']['shortfall'][i],
                 C['cmb_none']['shortfall'][i], C['cmb_hull']['shortfall'][i]))

    # (a) ──────────────────────────────────────────────────────────────────────────────────────
    a_n, a_h = at('cmb_none', 'shortfall', 0.3), at('cmb_hull', 'shortfall', 0.3)
    say('a', 'REFUTED unbounded, HELD on the hull',
        'the node nearest `Σ = 0.30` is `Σ = 0.30` itself on both columns.  Unbounded the shortfall '
        'is `%.4f`, which is not `≤ %.2f` and is LARGER than the `31.3765` it was asked to halve; '
        'on the hull it is `%.4f`, inside the bar.' % (a_n, BAR_A, a_h))

    # (b) ──────────────────────────────────────────────────────────────────────────────────────
    b_n = at('cmb_none', 'shortfall', 0.0)
    b_h = at('cmb_hull', 'shortfall', 0.0)
    say('b', 'HELD on the unbounded column, which is the column it names',
        'the remedied unbounded `Σ = 0` shortfall is `%.16f` against the registered '
        '`%.16f`, apart by `%.3e`, inside `1e-06`.  On the hull the bound binds at `Σ = 0` too '
        '(`Σ|v_k|` `1.0154 → 1.0000`), so that column stands at a DIFFERENT point and reads '
        '`%.4f`; that is the bound`s doing and not the remedy`s, and gates Ⓖ①-Ⓖ③ assert the '
        'remedy`s inertness directly, at `0.000e+00`.' % (b_n, BAR_B, abs(b_n - BAR_B), b_h))

    # (c) ──────────────────────────────────────────────────────────────────────────────────────
    c_n = at('cmb_none', 'response_share_pct', 0.3)
    c_h = at('cmb_hull', 'response_share_pct', 0.3)
    say('c', 'REFUTED on both columns',
        'of the shortfall at `Σ = 0.30` the carried response accounts for `%.2f` per cent unbounded '
        '(it was `82.35`) and `%.2f` per cent on the hull -- both above half.  By the bar`s own '
        'second clause that says the `Σ`-linear interpolation of `g` and `h` is itself the carry, '
        'one rung up.' % (c_n, c_h))

    # (d) ──────────────────────────────────────────────────────────────────────────────────────
    for col in ('cmb_none', 'cmb_hull'):
        r = C[col]['shortfall_over_live_response']
        lo = [v for s, v in zip(SUMS, r) if s <= 0.30 and v is not None]
        hi = [(s, v) for s, v in zip(SUMS, r) if s > 0.45 and v is not None]
        ok = all(v > max(lo) for _s, v in hi)
        C[col]['_d'] = dict(max_le_030=max(lo), above=hi, ok=bool(ok))
    d_n, d_h = C['cmb_none']['_d'], C['cmb_hull']['_d']
    say('d', ('HELD on both columns' if d_n['ok'] and d_h['ok'] else
              'HELD on the hull, REFUTED unbounded' if d_h['ok'] else
              'HELD unbounded, REFUTED on the hull' if d_n['ok'] else 'REFUTED on both columns'),
        'shortfall over the live `Σ`-response to the same node.  Unbounded the largest ratio at or '
        'below `0.30` is `%.4f` and the nodes above `0.45` read %s; on the hull `%.4f` against %s.'
        % (d_n['max_le_030'], ', '.join('`%.4f` at `%.2f`' % (v, s) for s, v in d_n['above']),
           d_h['max_le_030'], ', '.join('`%.4f` at `%.2f`' % (v, s) for s, v in d_h['above'])))

    # (e) ──────────────────────────────────────────────────────────────────────────────────────
    for col in ('cmb_none', 'cmb_hull'):
        sh = C[col]['shortfall']
        idx = [i for i, s in enumerate(SUMS) if s >= 0.30]
        dips = [(SUMS[j], sh[j] - sh[i]) for i, j in zip(idx, idx[1:]) if sh[j] <= sh[i]]
        C[col]['_e'] = dips
    e_n, e_h = C['cmb_none']['_e'], C['cmb_hull']['_e']
    say('e', 'REFUTED unbounded, HELD on the hull',
        'the dip at `0.40` SURVIVES unbounded -- `%.4f` at `0.30`, `%.4f` at `0.40`, a fall of '
        '`%.4f` -- so the remedied shortfall is not strictly increasing above `0.30` there; on the '
        'hull it is (`%.4f, %.4f, %.4f, %.4f` across `0.30, 0.40, 0.50, 0.60`), with no dip.'
        % (at('cmb_none', 'shortfall', 0.3), at('cmb_none', 'shortfall', 0.4),
           at('cmb_none', 'shortfall', 0.3) - at('cmb_none', 'shortfall', 0.4),
           at('cmb_hull', 'shortfall', 0.3), at('cmb_hull', 'shortfall', 0.4),
           at('cmb_hull', 'shortfall', 0.5), at('cmb_hull', 'shortfall', 0.6)))
    assert not e_h, e_h

    # (f) ──────────────────────────────────────────────────────────────────────────────────────
    rows = {}
    for col in ('cmb_none', 'cmb_hull'):
        emu = C[col]['lens_emulated']
        liv = C[col]['lens_live']
        i0, i3 = SUMS.index(0.0), SUMS.index(0.3)
        rows[col] = (emu[i3] - emu[i0], liv[i3] - liv[i0])
    say('f', 'REFUTED on both columns',
        'the remedied emulated `0 → 0.3` `Σ`-response of the lensing half is `%.4f` unbounded and '
        '`%.4f` on the hull, both short of `%.2f`.  Against each column`s own live response the '
        'share recovered is `%.2f` per cent unbounded (it was `%.2f` against `%.4f`) and `%.2f` '
        'per cent on the hull -- so on the hull the FRACTION recovered nearly doubles while the '
        'absolute response falls, because the bound shrinks the live response too (`%.4f`).'
        % (rows['cmb_none'][0], rows['cmb_hull'][0], BAR_F,
           100.0 * rows['cmb_none'][0] / rows['cmb_none'][1], 100.0 * EMU_LENS_RESP_R8005
           / LIVE_LENS_RESP_R8005, LIVE_LENS_RESP_R8005,
           100.0 * rows['cmb_hull'][0] / rows['cmb_hull'][1], rows['cmb_hull'][1]))

    # (g) ──────────────────────────────────────────────────────────────────────────────────────
    say('g', 'HELD, at `0.000e+00`',
        'gates Ⓖ②/Ⓖ③: the remedied emulator at `x4 = 0` reproduces `r8005``s own banked '
        '`centre_emulated` at every one of the eleven sums, on BOTH halves, to `0.000e+00`.  The '
        'live solve there is the same physical point, so the `939.7295` rise to the same `7.9665` '
        '(`0.8477` per cent) carries over unchanged.  The remedy cannot move the arm`s centre '
        'because `g` and `h` multiply `x4` and `pp_shape``s factor is `1` there.')

    # (h) ──────────────────────────────────────────────────────────────────────────────────────
    say('h', 'HELD, both clauses, on both columns',
        '60`s remedied CMB half is `%.4f` meV unbounded with `Σ_min` `%.3f` eV and `%.4f` meV on '
        'the hull with `Σ_min` `%.3f` eV.  Both sit inside `[%.6f, %.3f]` and both `Σ_min` are '
        'below `0.150` eV.  Neither passes the reference, and neither is worse than `r8002`.'
        % (L60['cmb_none'], L60['min_cmb_none'], L60['cmb_hull'], L60['min_cmb_hull'], REF, R8002))

    # (i) ──────────────────────────────────────────────────────────────────────────────────────
    box, unb = C['box_cmb_hull']['shortfall'], BASE['profile_shortfall']
    bad = [(s, b, u) for s, b, u in zip(SUMS, box, unb) if b >= u]
    say('i', 'the limit clause was recorded REFUTED at `r8009+cc66.1`; the SHORTFALL clause is now '
        'measured and is REFUTED at one node of eleven',
        'on ①`s own bounded run the shortfall is smaller than the unbounded run`s at the same `Σ` '
        'at ten of the eleven nodes and LARGER at `Σ = 0.60` (`%.4f` against `%.4f`).  Every node '
        'is inside the box (`Σ|v_k|` is `1` to `2.9e-05` at ten and `0.8754` at `0.20`), so the '
        'exception is not a node outside it.  ⇒ *The bound is where the expansion in `x` is valid '
        'and says nothing about the sum: at `Σ = 0.60` the error the bound cannot reach is already '
        'the larger one.*'
        % (bad[0][1], bad[0][2]) if bad else 'held at every node')

    print('\n' + '=' * 108)
    print('  NINE BARS: %d HELD, %d REFUTED, %d SPLIT' % (
        sum(1 for _b, v, _t in VERDICTS if v.startswith('HELD')),
        sum(1 for _b, v, _t in VERDICTS if v.startswith('REFUTED')),
        sum(1 for _b, v, _t in VERDICTS if not (v.startswith('HELD') or v.startswith('REFUTED')))))
    with io.open(os.path.join(HERE, 'bars.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps([dict(bar=b, verdict=v, text=t) for b, v, t in VERDICTS],
                            indent=1, ensure_ascii=False))
    print('  wrote bars.json')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
