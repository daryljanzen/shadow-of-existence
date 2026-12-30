# -*- coding: utf-8 -*-
"""r8023 — the BACKWARD pass over a finished limit ladder.

WHY THIS FILE EXISTS.  `_limit.py` walks Σ upward and starts each node from the
better of {the emulator's own optimum, the PREVIOUS node's optimum}.  That is
r8005's restart discipline and it is not enough on the hull.  In `cr_joint_hull`
every node's optimum sits exactly ON the hull face (Σ_k |x_k| = 1.000 at all
thirteen), and on a face Nelder-Mead's `fatol` test fires on a collapsed simplex:
at Σ = 0.200 it stopped after 185 evaluations at 782.1369, while Σ = 0.250 —
reached only after 483 evaluations and a restart that dropped it 12.7 χ² — came
in at 780.0895.  A CMB-plus-lensing χ² cannot fall as Σ rises, so the Σ = 0.200
node was under-converged by at least 2.047 χ², which is 76 per cent of the 2.71
threshold the crossing is read at.  A ladder with a dip that large does not
support a limit, however many nodes of it are monotone.

WHAT THIS FILE DOES.  It walks the SAME ladder DOWNWARD and re-profiles each node
from the node ABOVE it, keeping whichever of the two reads lower.  A profile is a
minimum, so a lower χ² at the same Σ is never a worse answer and never a free
parameter: the construction, the bound, the data and the threshold are untouched,
and the only thing that changes is which starting simplex the optimiser was given.
It is the mirror of the forward warm start and costs one extra profile per node.

It rewrites the per-node JSON only where the backward start WON, records the
forward value it replaced in `reseed_replaced`, and re-reads the crossing off the
repaired ladder.  Run it after a variant finishes; `monotonic_above_min` is the
thing to watch.
"""
import io
import json
import os
import sys
import time

import _limit as L


def reseed(name, maxfev=None):
    maxfev = L.MAXFEV if maxfev is None else maxfev
    v = L.VARIANTS[name]
    con = L.Construction(v['arm'], zero_delta=v.get('zero_delta', False))
    err = con.worst_validation_error() if v['with_error'] else None
    print('\n  %s: the backward pass, budget %d per Nelder-Mead pass' % (name, maxfev))
    paths = [os.path.join(L.OUT, name, '%.4f.json' % float(s)) for s in L.SUMS]
    if not all(os.path.exists(p) for p in paths):
        print('    the forward ladder is not finished; nothing to re-seed')
        return None
    rows = [json.load(io.open(p, encoding='utf-8')) for p in paths]
    t0, won = time.time(), 0
    for i in range(len(L.SUMS) - 2, -1, -1):
        s, above = float(L.SUMS[i]), rows[i + 1]
        if rows[i].get('reseed_done'):
            print('    [skip] Sum = %.4f  total %12.4f' % (s, rows[i]['total']), flush=True)
            continue
        det = L.profile_node(con, s, list(above['x']), v['lensing'], v['bound'], err, maxfev)
        old = float(rows[i]['total'])
        if det['total'] < old - 1e-9:
            det.update(variant=name, arm=v['arm'], bound=v['bound'], lensing=v['lensing'],
                       with_error=bool(err is not None),
                       error_point=(err['point'] if err else None),
                       start_from='the node above (backward pass)',
                       reseed_replaced=old, reseed_done=True)
            rows[i] = det
            won += 1
            flag = '  ⇐ BACKWARD START WINS by %.4f' % (old - det['total'])
        else:
            rows[i]['reseed_done'] = True
            rows[i]['reseed_backward_chi2'] = float(det['total'])
            flag = ''
        json.dump(rows[i], io.open(paths[i], 'w', encoding='utf-8'), indent=1, sort_keys=True)
        print('    Sum = %.4f  total %12.4f  (forward %12.4f)  nfev %4d%s  [%.0f s]%s'
              % (s, rows[i]['total'], old, det['nfev'],
                 ' MAXFEV' if det['hit_maxfev'] else '', time.time() - t0, flag), flush=True)
    out = L.read_profile([r['sum'] for r in rows], [r['total'] for r in rows])
    out.update(variant=name, arm=v['arm'], bound=v['bound'], lensing=v['lensing'],
               zero_delta=bool(con.zero_delta), with_error=bool(err is not None),
               error_point=(err['point'] if err else None),
               error_max_sigma=(float(err['max_sigma']) if err else None),
               base_ladder=[float(x) for x in con.node_sums],
               new_nodes_in_base=[float(x) for x in con.extends],
               tau_built=con.tau_built, nodes=rows, reseeded=True, reseed_wins=won)
    json.dump(out, io.open(os.path.join(L.OUT, '%s.json' % name), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    print('    ⇒ %s after the backward pass: Σ_min = %.4f eV, the %.2f crossing = %s, '
          'monotone %s, %d node(s) lowered'
          % (name, out['min_at'], L.CROSS,
             ('%.3f meV' % out['crossing_meV']) if out['crossing_meV'] is not None
             else 'NOT REACHED on this grid', out['monotonic_above_min'], won))
    return out


if __name__ == '__main__':
    for n in [a for a in sys.argv[1:] if not a.startswith('--')]:
        reseed(n)
