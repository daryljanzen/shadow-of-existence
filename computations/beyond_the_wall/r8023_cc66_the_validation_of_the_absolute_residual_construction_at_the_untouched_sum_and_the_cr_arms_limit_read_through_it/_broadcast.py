# -*- coding: utf-8 -*-
"""r8023 — the FAR-START pass: broadcast the ladder's best point to every node.

WHY THIS FILE EXISTS.  `_limit.py` seeds each node from the PREVIOUS node and
`_reseed.py` from the node ABOVE.  Both move exactly ONE STEP, and the thirteen-start
probes showed that the basins that matter are four to seven steps away:

    crerr_joint_hull  Sigma = 0.1500  incumbent 733.1674  ->  713.4440 from Sigma = 0.3000
    crerr_cmb_hull    Sigma = 0.3000  incumbent 706.7318  ->  667.5476 from Sigma = 0.5000

A one-step pass cannot reach those in one move: to arrive it would have to win at
every intermediate node, and at the intermediate nodes the near start wins.  So the
one-step discipline is not merely slow to converge here, it is BLOCKED, and no number
of repetitions of it will do.  667.5476 is 9.5399 chi2 below `crerr_cmb_hull`'s
committed GLOBAL MINIMUM, so what this misses is not a refinement -- it is Sigma_min,
and with it every Delta chi2 and the crossing itself.

WHAT THIS FILE DOES.  One round takes the ladder's lowest-reading node, and profiles
EVERY OTHER node from that node's x.  A node keeps its own reading unless the
broadcast beats it.  Because a round can move the lowest reading, rounds repeat until
a whole round improves nothing; convergence is therefore the stopping rule rather
than a count, and a run that stops is a run that has nothing left to find by this
means.  Thirteen profiles a round, against the 169 of an all-pairs sweep, and the
probes show the global best is exactly the donor that wins.

It is NOT a cure for the one-step blockage in general -- a basin that no node of the
ladder currently sits in stays unreachable -- and it says so here so that nobody reads
a converged run as a proof of global optimality.  It is the cheapest pass that can
cross the ladder at all.

Bookkeeping: a node that the broadcast lowers records `broadcast_replaced` and
`broadcast_from_sum`, keeps whatever `reseed_replaced`/`polish_replaced` it already
carried, and is marked `broadcast_round`.  The summary gains `broadcast_rounds` and
`broadcast_wins_total`, and -- unlike `reseed_wins` -- the total is accumulated from
the nodes themselves, so it survives relaunches.  Per-node JSON is written as each
node finishes, so a kill at the two-hour cap loses at most one profile.

Usage:  LIMFEV_BC=900 python3 -u _broadcast.py crerr_cmb_hull
"""
import io
import json
import os
import sys
import time

import _limit as L

BUDGET = int(os.environ.get('LIMFEV_BC', '900'))
MAX_ROUNDS = int(os.environ.get('BC_ROUNDS', '6'))


def rewrite_summary(name, rows, con, v, err, rounds):
    out = L.read_profile([r['sum'] for r in rows], [r['total'] for r in rows])
    out.update(variant=name, arm=v['arm'], bound=v['bound'], lensing=v['lensing'],
               zero_delta=bool(con.zero_delta), with_error=bool(err is not None),
               error_point=(err['point'] if err else None),
               error_max_sigma=(float(err['max_sigma']) if err else None),
               base_ladder=[float(x) for x in con.node_sums],
               new_nodes_in_base=[float(x) for x in con.extends],
               tau_built=con.tau_built, nodes=rows, reseeded=True,
               broadcast=True, broadcast_rounds=rounds, broadcast_budget=BUDGET,
               broadcast_wins_total=sum(1 for r in rows if 'broadcast_replaced' in r))
    json.dump(out, io.open(os.path.join(L.OUT, '%s.json' % name), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    return out


def broadcast(name, maxfev=BUDGET):
    v = L.VARIANTS[name]
    con = L.Construction(v['arm'], zero_delta=v.get('zero_delta', False))
    err = con.worst_validation_error() if v['with_error'] else None
    paths = [os.path.join(L.OUT, name, '%.4f.json' % float(s)) for s in L.SUMS]
    rows = [json.load(io.open(p, encoding='utf-8')) for p in paths]
    print('\n  %s: the far-start broadcast, budget %d, up to %d round(s)'
          % (name, maxfev, MAX_ROUNDS))
    t0 = time.time()
    done_rounds = max([r.get('broadcast_round', 0) for r in rows] + [0])
    for rnd in range(done_rounds + 1, MAX_ROUNDS + 1):
        totals = [float(r['total']) for r in rows]
        d = totals.index(min(totals))
        donor, donor_sum = list(rows[d]['x']), float(rows[d]['sum'])
        print('    round %d: donor is Sum = %.4f at %.4f' % (rnd, donor_sum, totals[d]))
        won = 0
        for i in range(len(rows)):
            if i == d or rows[i].get('broadcast_round', 0) >= rnd:
                continue
            s = float(L.SUMS[i])
            det = L.profile_node(con, s, donor, v['lensing'], v['bound'], err, maxfev)
            old = float(rows[i]['total'])
            if det['total'] < old - 1e-9:
                det.update(variant=name, arm=v['arm'], bound=v['bound'], lensing=v['lensing'],
                           with_error=bool(err is not None),
                           error_point=(err['point'] if err else None),
                           start_from='Sum = %.4f (far-start broadcast, round %d, budget %d)'
                                      % (donor_sum, rnd, maxfev),
                           reseed_replaced=rows[i].get('reseed_replaced'),
                           polish_replaced=rows[i].get('polish_replaced'),
                           reseed_done=True, polish_done=rows[i].get('polish_done', False),
                           broadcast_replaced=old, broadcast_from_sum=donor_sum,
                           broadcast_round=rnd)
                rows[i] = det
                won += 1
                flag = '  <== BROADCAST WINS by %.4f' % (old - det['total'])
            else:
                rows[i]['broadcast_round'] = rnd
                flag = ''
            json.dump(rows[i], io.open(paths[i], 'w', encoding='utf-8'), indent=1, sort_keys=True)
            print('      Sum = %.4f  total %12.4f  (was %12.4f)  nfev %4d%s  [%.0f s]%s'
                  % (s, rows[i]['total'], old, det['nfev'],
                     ' MAXFEV' if det['hit_maxfev'] else '', time.time() - t0, flag), flush=True)
        rows[d]['broadcast_round'] = rnd
        json.dump(rows[d], io.open(paths[d], 'w', encoding='utf-8'), indent=1, sort_keys=True)
        out = rewrite_summary(name, rows, con, v, err, rnd)
        print('    round %d done: %d node(s) lowered; Sigma_min = %.4f, the %.2f crossing = %s, '
              'monotone %s' % (rnd, won, out['min_at'], L.CROSS,
                               ('%.3f meV' % out['crossing_meV'])
                               if out['crossing_meV'] is not None else 'NOT REACHED',
                               out['monotonic_above_min']), flush=True)
        if won == 0:
            print('    => converged: a whole round lowered nothing')
            return out
    print('    => stopped at the round cap with the last round still winning; rerun to continue')
    return rewrite_summary(name, rows, con, v, err, MAX_ROUNDS)


if __name__ == '__main__':
    for n in [a for a in sys.argv[1:] if not a.startswith('--')]:
        broadcast(n)
