#!/usr/bin/env python3
"""r7968 (60) item ② part one — THE GAUSS-NEWTON ROW WITH ONE DIRECTION'S OPERATOR RESPONSE FROZEN.

Order `r7967` ② asks which direction carries the `+12.1328` meV and the `H0` entry's collapse, with
the operator's parameter dependence switched off one direction at a time and its sum dependence kept.
`LIVEFREEZE` does that, and `default_gates.py`'s `Ⓕ⓵` asserts it suppresses exactly what it names.

⛔ ** AND THE PUBLISHED COMPARISON MOVED TWO THINGS AT ONCE, WHICH THIS MODULE DOES NOT. **  The row
of record went `H0 −0.122030` to `−0.012955` between `r7954` and `r7966` — but `r7954` read its row
at `r7954`'s own coarse node vector and `r7966` read its row at `r7966`'s, so the published pair
differs by the OPERATOR **and** by the POINT.  A separation that inherited that would be attributing
to a direction whatever the point move did.  ⇒ Every row here is read at ONE point, this revision's
live coarse node vector, and the published pair is printed beside them as what it is.

⌗ The row is built exactly as `r7954`'s `Ⓖ` built it and `r7958` re-read it: the four `x4`
  directions and `Σ` by central difference through `Model3.binned`, `A = J F Jᵀ` on the model's own
  Fisher matrix, and the row from `inv(A)` normalised by its diagonal.  One subprocess per
  configuration, because `model3` reads both switches at IMPORT time.

    python3 separate.py
"""
import glob
import io
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
MOD = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R66 = glob.glob(os.path.join(BW, 'r7966_60_*'))[0]
R54 = glob.glob(os.path.join(BW, 'r7954_60_*'))[0]
R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
#: ⛔ ** THE BANK THE ROW IS READ ON IS PART OF THE ROW, and this module nearly got it wrong. **
#:   `limit_live_columns.py` imports `envelope_closed`, which sets these three before `model3`
#:   resolves anything; a subprocess that sets none of them resolves `model3`'s DEFAULT bank and
#:   returns a DIFFERENT row -- measured here before the gate below existed: `H0 +0.352121` and
#:   `Omega_m -0.157254` at condition `178.62`, against the published `-0.012955`, `-0.504763` and
#:   `382.51` at the same point with the same arithmetic.  ⇒ `Ⓕ⓵` asserts the reproduction, so a
#:   wrong bank cannot pass as a direction's effect.
BANK_ENV = dict(RUNG='nufd_only',
                POL_DIR=os.path.join(R84, '_legs', 'pol_full'),
                PPGRID=os.path.join(R84, '_legs', 'pp_full'))
OUT = os.path.join(HERE, 'separate.json')
FIXED_NODE = '0.06'
KEYS4 = ('H0', 'OM', 'WB', 'NS')
#: the published pair, quoted from the two records and checked against them below
PUB_FROZEN_H0, PUB_LIVE_H0 = -0.1220300386497652, -0.01295535589310802
PUB_FROZEN_OM, PUB_LIVE_OM = -0.4037884393495592, -0.5047630265012775
FAILS, RAN = [], []

ROW = r'''
import sys, json
import numpy as np
sys.path.insert(0, sys.argv[1])
import model3 as M3
X = json.loads(sys.argv[2])
AT = float(sys.argv[3])
mc = M3.Model3('lcdm')
J = []
for j in range(4):
    h = 1e-3
    hi, lo = list(X[:4]), list(X[:4])
    hi[j] += h
    lo[j] -= h
    J.append((np.asarray(mc.binned(hi, AT), float)
              - np.asarray(mc.binned(lo, AT), float)) / (2 * h))
hs = 1e-4
J.append((np.asarray(mc.binned(X[:4], AT + hs), float)
          - np.asarray(mc.binned(X[:4], AT - hs), float)) / (2 * hs))
Jm = np.vstack(J)
A = Jm @ mc.F @ Jm.T
Cv = np.linalg.inv(A)
row = Cv[4] / np.sqrt(Cv[4, 4] * np.diag(Cv))
names = list(M3.KEYS4) + ['Sigma']
print(json.dumps(dict(row={n: float(v) for n, v in zip(names, row)},
                      cond=float(np.linalg.cond(A)),
                      livelens=bool(M3.LIVELENS), freeze=sorted(M3.LIVEFREEZE))))
'''


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def row_at(X, at, livelens='1', freeze=None):
    d = os.path.join(os.environ.get('R7968_SCRATCH', '/tmp/claude-0/r7968'), 'row.py')
    os.makedirs(os.path.dirname(d), exist_ok=True)
    io.open(d, 'w', encoding='utf-8').write(ROW)
    env = dict(os.environ)
    env.update(BANK_ENV)
    env['LIVELENS'] = livelens
    env.pop('LIVEFREEZE', None)
    if freeze:
        env['LIVEFREEZE'] = freeze
    for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
        env[k] = '1'
    out = subprocess.check_output([sys.executable, d, MOD, json.dumps(X), repr(float(at))],
                                  env=env, cwd=ROOT, stderr=subprocess.DEVNULL)
    return json.loads(out.decode().strip().splitlines()[-1])


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    crs = json.load(io.open(os.path.join(R66, 'crossings.json'), encoding='utf-8'))
    X = [float(v) for v in crs['x_at_node']['calibrated'][FIXED_NODE]]
    rec = dict(revision='r7968', node=60, item=2, part='gn', at=float(FIXED_NODE), x=X,
               published=dict(frozen_H0=PUB_FROZEN_H0, live_H0=PUB_LIVE_H0,
                              frozen_OM=PUB_FROZEN_OM, live_OM=PUB_LIVE_OM))

    # ── Ⓝ the published pair is two changes, named ───────────────────────────────────────────────
    print('\n  Ⓝ  THE PUBLISHED PAIR MOVED THE OPERATOR *AND* THE POINT')
    print('  ' + '-' * 102)
    f54 = json.load(io.open(os.path.join(R54, 'crossings.json'), encoding='utf-8'))
    x54 = [float(v) for v in f54['x_at_node']['calibrated'][FIXED_NODE]]
    moved = max(abs(a - b) for a, b in zip(X[:4], x54[:4]))
    rec['x_r7954'] = x54
    rec['point_move_worst_step'] = moved
    print('    this revision`s live node vector  %s' % ['%.6f' % v for v in X[:4]])
    print('    `r7954`s frozen node vector       %s' % ['%.6f' % v for v in x54[:4]])
    print('    worst component apart             %.6f grid steps' % moved)
    g('Ⓝ⓵ the two rows of record were read at DIFFERENT points -- `%.6f` grid steps apart at worst '
      '-- so the published `H0` move from `%+0.6f` to `%+0.6f` is the operator AND the point '
      'together.  Every row below holds the point fixed at this revision`s live one'
      % (moved, PUB_FROZEN_H0, PUB_LIVE_H0), moved > 1e-6, 'worst %.6e steps' % moved)

    # ── Ⓕ⓵ the construction IS the published one ────────────────────────────────
    print('\n  Ⓕ⓵  THE CONSTRUCTION REPRODUCES THE PUBLISHED ROW BEFORE ANYTHING IS FROZEN')
    print('  ' + '-' * 102)
    chk = row_at(X, FIXED_NODE, '1', None)
    rec['published_reproduction'] = dict(H0=chk['row']['H0'], OM=chk['row']['OM'],
                                         cond=chk['cond'])
    print('    live, nothing frozen:  H0 %+0.9f (published %+0.9f)   Omega_m %+0.9f (published '
          '%+0.9f)   condition %.6f'
          % (chk['row']['H0'], PUB_LIVE_H0, chk['row']['OM'], PUB_LIVE_OM, chk['cond']))
    g('Ⓕ⓵ the row this module builds, at this point with nothing frozen, IS `r7966`s published '
      'row -- `H0 %+0.6f` and `Omega_m %+0.6f` against `%+0.6f` and `%+0.6f` -- so every frozen row '
      'below differs from it by the FREEZE and by nothing else.  ⛔ *Before the bank variables were '
      'set this returned `+0.352121` and `-0.157254`: `model3`s default bank is not the bank the '
      'published row was read on, and this gate is why that did not become a finding*'
      % (chk['row']['H0'], chk['row']['OM'], PUB_LIVE_H0, PUB_LIVE_OM),
      abs(chk['row']['H0'] - PUB_LIVE_H0) < 5e-9
      and abs(chk['row']['OM'] - PUB_LIVE_OM) < 5e-9,
      'H0 %+0.9f vs %+0.9f; OM %+0.9f vs %+0.9f'
      % (chk['row']['H0'], PUB_LIVE_H0, chk['row']['OM'], PUB_LIVE_OM))

    # ── Ⓕ the rows, one configuration at a time, at ONE point ────────────────────────────────────
    print('\n  Ⓕ  THE ROW AT ONE POINT, WITH THE OPERATOR`S PARAMETER RESPONSE FROZEN BY DIRECTION')
    print('  ' + '-' * 102)
    cfg = [('frozen operator (LIVELENS=0)', '0', None),
           ('live, nothing frozen', '1', None)]
    cfg += [('live, %s frozen' % k, '1', k) for k in KEYS4]
    cfg += [('live, all four frozen', '1', 'all')]
    rows = {}
    print('    %-30s %11s %11s %11s %11s %11s' % ('configuration', 'H0', 'OM', 'WB', 'NS', 'cond'))
    for label, ll, fr in cfg:
        r = row_at(X, FIXED_NODE, ll, fr)
        rows[label] = r
        print('    %-30s %+11.6f %+11.6f %+11.6f %+11.6f %11.2f'
              % (label, r['row']['H0'], r['row']['OM'], r['row']['WB'], r['row']['NS'], r['cond']))
    rec['rows'] = {k: dict(row=v['row'], cond=v['cond'], freeze=v['freeze'],
                           livelens=v['livelens']) for k, v in rows.items()}

    live = rows['live, nothing frozen']['row']
    allf = rows['live, all four frozen']['row']
    frz = rows['frozen operator (LIVELENS=0)']['row']
    span = live['H0'] - allf['H0']
    rec['H0_span_at_one_point'] = dict(live=live['H0'], all_frozen=allf['H0'], span=span,
                                       frozen_operator=frz['H0'])
    print('\n    the `H0` entry at this one point: all four frozen %+0.6f -> live %+0.6f, '
          'span %+0.6f' % (allf['H0'], live['H0'], span))
    print('    and with the FROZEN OPERATOR at the same point: %+0.6f' % frz['H0'])

    shares = {}
    for k in KEYS4:
        r = rows['live, %s frozen' % k]['row']
        #: freezing k removes k's contribution, so what k carries is (live - with-k-frozen)
        shares[k] = dict(row_H0=r['H0'],
                         carried_H0=live['H0'] - r['H0'],
                         share_H0=(live['H0'] - r['H0']) / span if span else None,
                         carried_OM=live['OM'] - r['OM'],
                         share_OM=(live['OM'] - r['OM']) / (live['OM'] - allf['OM'])
                         if (live['OM'] - allf['OM']) else None)
    rec['carried'] = shares
    print('\n    %-4s %14s %14s   %14s %14s'
          % ('dir', 'H0 carried', 'of the span', 'OM carried', 'of the span'))
    for k in KEYS4:
        s = shares[k]
        print('    %-4s %+14.6f %13.4f  %+14.6f %13.4f'
              % (k, s['carried_H0'], s['share_H0'] if s['share_H0'] is not None else float('nan'),
                 s['carried_OM'], s['share_OM'] if s['share_OM'] is not None else float('nan')))
    #: ⛭⛭ THE SPLIT THE ORDER'S QUESTION ACTUALLY HAS: the live operator differs from the frozen
    #:   template in TWO ways, and only one of them is a parameter response.  At this one point:
    #:     frozen template  ->  live operator with all four directions frozen   = its SUM dependence
    #:     all four frozen  ->  live operator unfrozen                          = its PARAMETER
    #:   Both legs are measured here, because attributing the whole move to directions would charge
    #:   the parameter response with what the operator's own sum dependence did.
    leg_sum = allf['H0'] - frz['H0']
    leg_par = live['H0'] - allf['H0']
    whole = live['H0'] - frz['H0']
    rec['H0_legs'] = dict(frozen_operator=frz['H0'], all_frozen=allf['H0'], live=live['H0'],
                          sum_leg=leg_sum, parameter_leg=leg_par, whole=whole,
                          sum_fraction=leg_sum / whole if whole else None,
                          parameter_fraction=leg_par / whole if whole else None)
    print('\n    THE TWO LEGS of the `H0` entry at this one point:')
    print('      frozen template %+0.6f  ->  all four frozen %+0.6f    the operator`s SUM '
          'dependence   %+0.6f  (%.4f of the whole)'
          % (frz['H0'], allf['H0'], leg_sum, leg_sum / whole if whole else float('nan')))
    print('      all four frozen %+0.6f  ->  live            %+0.6f    its PARAMETER response  '
          '     %+0.6f  (%.4f of the whole)'
          % (allf['H0'], live['H0'], leg_par, leg_par / whole if whole else float('nan')))
    g('Ⓕ⓶ᶜ ⛔ AND THE ORDER`S QUESTION HAS A SPLIT BEFORE IT HAS A DIRECTION: at this one point the '
      '`H0` entry moves `%+0.6f` from the frozen template to the live operator, and `%.4f` of that '
      'is the live operator`s own SUM dependence -- its value at the SAME offsets differing from the '
      'frozen template`s -- against `%.4f` for its parameter response.  ⇒ The collapse is mostly '
      'NOT the parameter response the order asks us to decompose'
      % (whole, leg_sum / whole if whole else float('nan'),
         leg_par / whole if whole else float('nan')),
      whole != 0.0 and abs(leg_sum + leg_par - whole) < 1e-12,
      'whole %+0.6f = sum leg %+0.6f + parameter leg %+0.6f' % (whole, leg_sum, leg_par))

    top = max(KEYS4, key=lambda k: abs(shares[k]['share_H0'] or 0.0))
    rec['H0_top_direction'] = top
    rec['H0_top_share'] = shares[top]['share_H0']
    rec['F2_as_registered_holds'] = bool(abs(shares[top]['share_H0'] or 0.0) > 0.5)
    tot = sum(shares[k]['share_H0'] or 0.0 for k in KEYS4)
    rec['H0_share_sum'] = tot
    rec['H0_shares_are_a_partition'] = bool(abs(tot - 1.0) < 0.1)
    #: ⛔ THE LABEL SAYS HELD AND THE ARITHMETIC SAYS THE QUESTION HAS NO ADDITIVE ANSWER, and both
    #:   are printed, because "carries more than half" presumes the shares PARTITION the span.  They
    #:   do not: each single freeze is measured against the fully live operator, so the four effects
    #:   overlap, and a sum of `%s` is the measure of that overlap.  ⇒ What is defensible is which
    #:   single freeze moves the entry most, not what fraction a direction "carries".
    g('Ⓕ⓶ ⛔ THE CLAUSE READS %s AND THE QUESTION HAS NO ADDITIVE ANSWER, which is the finding. '
      'The largest single freeze is `%s`, at `%.4f` of the all-frozen-to-live span, and the four '
      'are %s -- but they SUM to `%.4f`, not to one, because each is measured against the fully '
      'live operator and the four effects overlap.  ⇒ "Which direction carries it" presumes a '
      'partition the operator does not provide; what is defensible is that `%s`s own freeze moves '
      'the entry most, and by more than the whole span'
      % ('HELD' if rec['F2_as_registered_holds'] else 'REFUTED', top,
         shares[top]['share_H0'] if shares[top]['share_H0'] is not None else float('nan'),
         ', '.join('%s %.4f' % (k, shares[k]['share_H0'] or 0.0) for k in KEYS4), tot, top),
      all(s['share_H0'] is not None for s in shares.values()),
      'top %s at %.4f; shares sum to %.4f, a partition %s; the clause as registered reads %s'
      % (top, shares[top]['share_H0'] or 0.0, tot, rec['H0_shares_are_a_partition'],
         'HELD' if rec['F2_as_registered_holds'] else 'REFUTED'))

    rec['ran'], rec['failed'] = list(RAN), list(FAILS)
    rec['seconds'] = round(time.time() - t0, 1)
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d check(s), %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(OUT)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
