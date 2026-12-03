#!/usr/bin/env python3
"""r7940+60, order `r7939` item ②: ** THE CHANNEL TEST ON THE CALIBRATED COLUMN. **

The closed envelope is re-read with a direction HELD at the fixed point's value through the whole
minimisation -- `n_s` held, `omega_b` held, both held -- and the crossing compared with the free
column's.  `r7939`'s own reading rule: *if holding them tightens the limit toward the reference's,
those are the channels.*

** NOTHING HERE IS RETYPED FROM THE LIMIT. **  `envelope_closed.closed_envelope` runs UNCHANGED:
the sum nodes, the cold starts, the cross-seeding, `MAX_PASSES` and `DCHI2` are the landed ones, and
the hold is applied by a PROXY that overwrites the held components of `x6` before `Model6.chi2` sees
them.  So a difference between a held column and the free one is the HOLD and not a second
minimiser.

⛔ A HOLD THAT DID NOTHING WOULD LOOK EXACTLY LIKE A DIRECTION THAT CARRIES NOTHING, so the hold is
   not assumed to have bitten: `Ⓝ⓸`..`Ⓝ⓺` assert that the held totals never fall below the free
   column's at the same node, that the minimiser DID try to move the held component and was
   overridden, and that the un-held components move away from the fixed point.

⚑ THE WIRING IS `r7934`'s, line for line -- `RUNG = nufd_only`, the composite `pol_full` and
  `pp_full` under `r7884/_legs`, `RDSELF` OFF here because `r7934`'s `Ⓜ⓵` established the calibrated
  column cannot see it (`attach` ASSIGNS `chi2` on the instance).  ⚠ `_legs` is DERIVED and
  `.gitignore`d; that is disclosed in `RESULT.md` and the receipt reads this module's RECORD, never
  the farm.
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
R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R70 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R64 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R34 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
OUT = os.path.join(HERE, 'channel_test.json')

#: the reference's two numbers, quoted from `r7934` rather than re-derived
REF_MEV = (30.56, 54.00)
#: the fixed point and the `Sigma = 0.30` profile point, BOTH from the calibrated column's own
#: `x_at_node` -- read at run time off the landed record, not pasted
FIXED_NODE, TOP_NODE = '0.06', '0.3'
#: the indices of the two held directions in `x6 = (H0, OM, WB, NS, Sigma, tau)`
I_WB, I_NS = 2, 3

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R70)
import envelope_closed as EC                                                   # noqa: E402

#: ⛔ AFTER the import and BEFORE `model6` is imported -- `r7884`'s own ordering rule
os.environ['POL_DIR'] = os.path.join(R84, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R84, '_legs', 'pp_full')

FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return ok


class Held(object):
    """`Model6` with named components of `x6` PINNED before the model sees them

    ⛭ The proxy carries `cmb` because `closed_envelope` reads `mod.cmb.s_lo`/`s_hi` to choose its
    nodes, and it records every vector the minimiser offered so that `Ⓝ⓹` can show the hold bit.
    """

    def __init__(self, mod, hold):
        self._m = mod
        self._h = {int(k): float(v) for k, v in dict(hold).items()}
        self.cmb = mod.cmb
        self.offered_moved = 0
        self.offered = 0

    def project(self, x):
        y = [float(v) for v in np.asarray(x, float)]
        for i, v in self._h.items():
            if abs(y[i] - v) > 1e-12:
                self.offered_moved += 1
            y[i] = v
        self.offered += 1
        return y

    def chi2(self, x6, **kw):
        return self._m.chi2(self.project(x6), **kw)


def main():
    t_start = time.time()
    print(__doc__)
    print('=' * 104)

    rec34 = json.load(io.open(os.path.join(R34, 'limit_rdself.json'), encoding='utf-8'))
    cal34 = rec34['calibrated']
    x_fix = [float(v) for v in cal34['x_at_node'][FIXED_NODE]]
    x_top = [float(v) for v in cal34['x_at_node'][TOP_NODE]]
    free_crossing = float(cal34['crossing_meV'])

    out = dict(revision='r7940', node=60, item=2,
               record_read=os.path.relpath(os.path.join(R34, 'limit_rdself.json'), BW),
               reference_meV=list(REF_MEV), fixed_node=FIXED_NODE, top_node=TOP_NODE,
               x_fixed=x_fix, x_top=x_top, free_crossing_banked=free_crossing,
               held_values=dict(NS=x_fix[I_NS], WB=x_fix[I_WB]))

    print('\n  Ⓛ  THE LOCUS, AND THAT THERE IS ONE OF IT')
    print('  ' + '-' * 102)
    sbr = json.load(io.open(os.path.join(R34, 'split_by_ruler.json'), encoding='utf-8'))
    row = [float(v) for v in sbr['rows']['0.3']['point']]
    g('Ⓛ⓵ the two landed records name the SAME `Σ = 0.30` profile point, so the gradient this '
      'revision reads is at ONE locus and not across two',
      max(abs(a - b) for a, b in zip(row, x_top)) < 1e-12,
      'worst component difference %.3e' % max(abs(a - b) for a, b in zip(row, x_top)))
    print('    fixed point  x4 = %s  tau = %.9f' % (['%.9f' % v for v in x_fix[:4]], x_fix[4]))
    print('    0.30 profile x4 = %s  tau = %.9f' % (['%.9f' % v for v in x_top[:4]], x_top[4]))

    import model3 as M3                                                        # noqa: E402
    import distances as DI                                                     # noqa: E402
    import model6 as M6                                                        # noqa: E402

    def _mod():
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        return m

    r_bank = EC.L7864.Ruler(os.path.join(R64, 'rd_grid_nufd.npz'), 'r_drag',
                            "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                            'instrument')

    def calibrated(hold, label):
        m = _mod()
        EC.L7864.attach(m, r_bank, M3, DI)
        if not hold:
            t0 = time.time()
            r = EC.closed_envelope(m, label)
            r['seconds'] = time.time() - t0
            r['offered'] = None
            r['offered_moved'] = None
            return r
        p = Held(m, hold)
        t0 = time.time()
        r = EC.closed_envelope(p, label)
        r['seconds'] = time.time() - t0
        r['offered'] = int(p.offered)
        r['offered_moved'] = int(p.offered_moved)
        #: the EFFECTIVE vector at each node: what the model actually scored, not what the
        #: minimiser happened to be holding in the components it was not allowed to use
        r['x_effective'] = {k: p.project(list(v[:4]) + [float(k), v[4]])
                            for k, v in r['x_at_node'].items()}
        return r

    print('\n  Ⓕ  THE FREE CALIBRATED COLUMN, RE-RUN HERE SO THE COMPARISON IS LIKE FOR LIKE')
    print('  ' + '-' * 102)
    free = calibrated(None, 'CALIBRATED, FREE -- r7934`s column re-run in this module')
    out['free'] = free
    d = [abs(a - b) for a, b in zip(free['totals'], cal34['totals'])]
    g('Ⓕ⓵ the free column reproduces the landed calibrated column NODE FOR NODE, so a held column`s '
      'difference is the hold and not this module`s wiring',
      max(d) < 1e-6 and abs(free['crossing_meV'] - free_crossing) < 1e-6,
      'worst node %.3e, crossing %.9f against the banked %.9f meV'
      % (max(d), free['crossing_meV'], free_crossing))

    print('\n  Ⓝ  THE THREE HELD COLUMNS')
    print('  ' + '-' * 102)
    jobs = (('ns_held', {I_NS: x_fix[I_NS]}, 'CALIBRATED with `n_s` HELD at the fixed point'),
            ('wb_held', {I_WB: x_fix[I_WB]}, 'CALIBRATED with `omega_b` HELD at the fixed point'),
            ('both_held', {I_NS: x_fix[I_NS], I_WB: x_fix[I_WB]},
             'CALIBRATED with `n_s` AND `omega_b` HELD at the fixed point'))
    for key, hold, label in jobs:
        out[key] = calibrated(hold, label)

    print('\n  Ⓗ  THE CROSSINGS, AGAINST `r7939`s READING RULE')
    print('  ' + '-' * 102)
    print('    %-12s %14s %14s %12s' % ('column', 'crossing meV', 'move meV', 'min at eV'))
    rows = []
    for key in ('free', 'ns_held', 'wb_held', 'both_held'):
        c = out[key]['crossing_meV']
        mv = (float(c) - float(free['crossing_meV'])) if c is not None else None
        rows.append((key, c, mv))
        print('    %-12s %14s %14s %12.3f'
              % (key, ('%.4f' % c) if c is not None else 'not reached',
                 ('%+.4f' % mv) if mv is not None else '--', out[key]['min_at']))
    out['crossings'] = {k: (float(c) if c is not None else None) for k, c, _ in rows}
    out['moves_meV'] = {k: (float(m) if m is not None else None) for k, _, m in rows}

    cN = out['ns_held']['crossing_meV']
    cW = out['wb_held']['crossing_meV']
    cB = out['both_held']['crossing_meV']
    c0 = float(free['crossing_meV'])

    #: ⛭ THE REGISTERED CALL Ⓝ⓵, read on the rule the order fixed: TIGHTENS means BELOW the free
    #:   crossing, because the reference's band sits far below it.
    g('Ⓝ⓵ holding `n_s` TIGHTENS the calibrated crossing toward the reference`s band by more than '
      'one meV',
      cN is not None and (c0 - float(cN)) > 1.0,
      'free %.4f, `n_s` held %s meV, a move of %s; the reference`s band is %.2f to %.2f'
      % (c0, ('%.4f' % cN) if cN is not None else 'not reached',
         ('%+.4f' % (float(cN) - c0)) if cN is not None else '--', REF_MEV[0], REF_MEV[1]))

    if cN is not None and cW is not None and cB is not None:
        gains = dict(ns=c0 - float(cN), wb=c0 - float(cW), both=c0 - float(cB))
        out['tightening_meV'] = gains
        g('Ⓝ⓶ holding BOTH tightens by more than holding either alone',
          gains['both'] > max(gains['ns'], gains['wb']) + 1e-9,
          '`n_s` %+.4f, `omega_b` %+.4f, both %+.4f meV of tightening'
          % (gains['ns'], gains['wb'], gains['both']))

    print('\n  Ⓝ  THE CONTROLS ON THE HOLD ITSELF')
    print('  ' + '-' * 102)
    worst_rise = {}
    for key in ('ns_held', 'wb_held', 'both_held'):
        h = out[key]
        worst_rise[key] = min(float(a) - float(b) for a, b in zip(h['totals'], free['totals']))
    out['worst_total_below_free'] = worst_rise
    g('Ⓝ⓸ no held column`s total falls BELOW the free column`s at any node, which a hold cannot do '
      'and a non-converged free column could',
      min(worst_rise.values()) > -1e-6,
      '; '.join('%s %+.6f' % (k, v) for k, v in sorted(worst_rise.items())))
    g('Ⓝ⓹ the minimiser DID offer moves in the held direction and was overridden, so each hold bit',
      all(out[k]['offered_moved'] > 0 for k, _, _ in jobs),
      '; '.join('%s %d of %d offers overridden'
                % (k, out[k]['offered_moved'], out[k]['offered']) for k, _, _ in jobs))
    #: ⛔ the records are in TWO layouts and they must not be indexed as one: the landed
    #:   `x_at_node` is `(H0, OM, WB, NS, tau)` and `x6` is `(H0, OM, WB, NS, Sigma, tau)`, so
    #:   `tau` is index 4 in the one and index 5 in the other.  `CMP` is that map, written once.
    CMP = {0: x_fix[0], 1: x_fix[1], 2: x_fix[2], 3: x_fix[3], 5: x_fix[4]}
    freed = {}
    for key, hold, _ in jobs:
        eff = out[key]['x_effective']
        mov = []
        for i, v in sorted(CMP.items()):
            if i in hold:
                continue
            mov.append(max(abs(float(eff[n][i]) - v) for n in eff))
        freed[key] = float(min(mov))
    out['least_unheld_excursion'] = freed
    g('Ⓝ⓺ in every held column EVERY un-held component moves away from the fixed point, so the hold '
      'pinned what it names and nothing else',
      min(freed.values()) > 1e-6,
      '; '.join('%s least excursion %.3e' % (k, v) for k, v in sorted(freed.items())))
    for key, hold, _ in jobs:
        eff = out[key]['x_effective']
        ok = all(abs(float(eff[n][i]) - v) < 1e-12 for n in eff for i, v in hold.items())
        g('Ⓝ⓻%s the held component is the fixed point`s value at EVERY node of the %s column'
          % ('abc'[[k for k, _, _ in jobs].index(key)], key), ok,
          'nodes checked %d, held components %d' % (len(eff), len(hold)))

    out['gates_ran'] = len(RAN)
    out['gates_failed'] = list(FAILS)
    out['seconds'] = time.time() - t_start
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  %d gate(s) ran, %d failed%s' % (len(RAN), len(FAILS),
                                               (': ' + '; '.join(FAILS)) if FAILS else ''))
    print('  record: %s   (%.1f s)' % (os.path.relpath(OUT, BW), out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
