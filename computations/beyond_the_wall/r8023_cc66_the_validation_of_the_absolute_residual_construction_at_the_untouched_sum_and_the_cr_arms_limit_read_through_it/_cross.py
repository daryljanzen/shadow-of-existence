# -*- coding: utf-8 -*-
"""r8023 — the ALL-PAIRS far-start sweep, because the best point is NOT the best donor.

WHY THIS FILE EXISTS, AND WHY `_broadcast.py` DOES NOT.  `_broadcast.py` broadcast the
ladder's LOWEST-READING node's x to every other node, on the assumption that the best
point is the best donor.  Run on `crerr_cmb_hull` it chose Sigma = 0.1000 (677.0875) as
donor, lowered NOTHING, and reported `converged` after one round.  That is a FALSE
convergence and the assumption behind it is refuted by the probe that motivated the
whole pass: at Sigma = 0.3000 the winning donor was Sigma = 0.5000, which READS 735.0442
-- one of the HIGHEST nodes on the ladder, 58 chi2 above the donor `_broadcast.py`
picked.  It won because a high-sum node sits in a DIFFERENT BASIN, and transplanted down
the ladder that basin is the deeper one; its own reading at its own sum says nothing
about that.  So donor quality is not readability, and any rule that ranks donors by
their chi2 is wrong at exactly the nodes this pass exists to fix.

The honest donor set is therefore EVERY node, and this file sweeps all of them: for each
node, the profile is restarted from every other node's committed x and the lowest of all
readings is kept.  169 profiles a ladder.  Donors are tried FARTHEST-FIRST (by index
distance), because every win observed so far came from four to seven steps away and a
run cut short at the two-hour cap should have spent its time where the wins are.

WHAT IT STILL CANNOT DO.  Its donors are all nodes of this ladder, so a basin no node
sits in stays unreachable.  A finished sweep is the best this construction's own points
can reach and is NOT a proof of global optimality; the module says so because
`_broadcast.py` has already shown how readily a pass of this kind reports completion.

Bookkeeping: a lowered node records `cross_replaced` and `cross_from_sum` and keeps its
earlier `reseed_replaced`/`polish_replaced`/`broadcast_replaced`.  Each node records
`cross_donors_done`, the sums already tried, so a relaunch resumes mid-node and loses at
most one profile.  A node is finished when every donor has been tried; the summary gains
`cross_complete` only when every node is.  `cross_wins_total` is counted FROM THE NODES,
so it survives relaunches.

Usage:  LIMFEV_X=900 python3 -u _cross.py crerr_cmb_hull
"""
import io
import json
import os
import sys
import time

import _limit as L

BUDGET = int(os.environ.get('LIMFEV_X', '900'))


def sweep(name, maxfev=BUDGET):
    v = L.VARIANTS[name]
    con = L.Construction(v['arm'], zero_delta=v.get('zero_delta', False))
    err = con.worst_validation_error() if v['with_error'] else None
    paths = [os.path.join(L.OUT, name, '%.4f.json' % float(s)) for s in L.SUMS]
    rows = [json.load(io.open(p, encoding='utf-8')) for p in paths]
    n = len(rows)
    donor_x = [list(r['x']) for r in rows]          # frozen at the start of the sweep
    donor_sum = [float(r['sum']) for r in rows]
    print('\n  %s: the all-pairs far-start sweep, budget %d, %d profiles to do'
          % (name, maxfev, n * (n - 1)))
    t0, did = time.time(), 0
    for i in range(n):
        s = float(L.SUMS[i])
        done = set(float(x) for x in rows[i].get('cross_donors_done', []))
        order = sorted([j for j in range(n) if j != i], key=lambda j: -abs(j - i))
        for j in order:
            if donor_sum[j] in done:
                continue
            det = L.profile_node(con, s, donor_x[j], v['lensing'], v['bound'], err, maxfev)
            old = float(rows[i]['total'])
            did += 1
            if det['total'] < old - 1e-9:
                det.update(variant=name, arm=v['arm'], bound=v['bound'], lensing=v['lensing'],
                           with_error=bool(err is not None),
                           error_point=(err['point'] if err else None),
                           start_from='Sum = %.4f (all-pairs far-start, budget %d)'
                                      % (donor_sum[j], maxfev),
                           reseed_replaced=rows[i].get('reseed_replaced'),
                           polish_replaced=rows[i].get('polish_replaced'),
                           broadcast_replaced=rows[i].get('broadcast_replaced'),
                           reseed_done=True, polish_done=rows[i].get('polish_done', False),
                           cross_replaced=old, cross_from_sum=donor_sum[j],
                           cross_donors_done=sorted(done | {donor_sum[j]}))
                rows[i] = det
                flag = '  <== WINS by %.4f' % (old - det['total'])
            else:
                flag = ''
            done.add(donor_sum[j])
            rows[i]['cross_donors_done'] = sorted(done)
            json.dump(rows[i], io.open(paths[i], 'w', encoding='utf-8'), indent=1, sort_keys=True)
            print('    Sum = %.4f  from %.4f (%+d steps)  ->  %12.4f  best %12.4f  nfev %4d%s'
                  '  [%.0f s, %d done]%s'
                  % (s, donor_sum[j], j - i, det['total'], rows[i]['total'], det['nfev'],
                     ' MAXFEV' if det['hit_maxfev'] else '', time.time() - t0, did, flag),
                  flush=True)
        print('    Sum = %.4f FINISHED all %d donors: %.4f' % (s, n - 1, rows[i]['total']),
              flush=True)
        out = L.read_profile([r['sum'] for r in rows], [r['total'] for r in rows])
        out.update(variant=name, arm=v['arm'], bound=v['bound'], lensing=v['lensing'],
                   zero_delta=bool(con.zero_delta), with_error=bool(err is not None),
                   error_point=(err['point'] if err else None),
                   error_max_sigma=(float(err['max_sigma']) if err else None),
                   base_ladder=[float(x) for x in con.node_sums],
                   new_nodes_in_base=[float(x) for x in con.extends],
                   tau_built=con.tau_built, nodes=rows, reseeded=True, cross_budget=maxfev,
                   cross_complete=all(len(r.get('cross_donors_done', [])) >= n - 1
                                      for r in rows),
                   cross_wins_total=sum(1 for r in rows if 'cross_replaced' in r))
        json.dump(out, io.open(os.path.join(L.OUT, '%s.json' % name), 'w', encoding='utf-8'),
                  indent=1, sort_keys=True)
        print('      ladder now: Sigma_min = %.4f, the %.2f crossing = %s, monotone %s, '
              'complete %s' % (out['min_at'], L.CROSS,
                               ('%.3f meV' % out['crossing_meV'])
                               if out['crossing_meV'] is not None else 'NOT REACHED',
                               out['monotonic_above_min'], out['cross_complete']), flush=True)
    return out


if __name__ == '__main__':
    for nm in [a for a in sys.argv[1:] if not a.startswith('--')]:
        sweep(nm)
