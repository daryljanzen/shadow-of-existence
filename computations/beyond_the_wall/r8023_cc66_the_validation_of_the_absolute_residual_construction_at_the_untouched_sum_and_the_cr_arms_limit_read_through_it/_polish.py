# -*- coding: utf-8 -*-
"""r8023 — the THIRD pass, for a node the backward pass left under-converged.

WHY THIS FILE EXISTS.  `_reseed.py` walks a finished ladder downward and re-seeds
each node from the node ABOVE it, and that repaired fourteen of the sixteen
variants into monotonicity.  Two did not come out monotone:

    crerr_cmb_hull    a -9.6074 chi2 dip at Sigma = 0.3750
    crerr_joint_hull  a -4.4885 chi2 dip at Sigma = 0.2000

Both are the error arm under the hull, and in both the dip says the SAME thing
the dips `_reseed.py` was written for said: a chi2 that must rise with Sigma does
not, so some node below the dip is sitting above its own minimum.  But the
backward pass has ALREADY tried the node above as a start there and it was not
enough, so a fourth repetition of the same seed is not the answer -- what those
nodes are short of is BUDGET, not a better simplex.  On the hull every node sits
exactly on the face, where Nelder-Mead's fatol test fires on a collapsed simplex,
and 300 evaluations per pass is what it fires inside.

WHICH NODES IT TOUCHES.  Not every node above the minimum -- only the ones the
dip actually accuses.  A dip at Sigma_d says that some node BELOW Sigma_d reads
HIGHER than Sigma_d does, and since chi2 cannot fall as Sigma rises, every such
node is above its own minimum by at least that much.  Those are the accused, and
they are found by the test itself: node i is accused when its total exceeds the
total of ANY node above it.  In `crerr_cmb_hull` that is Sigma = 0.2500 (702.1763)
and Sigma = 0.3000 (706.7318), both above Sigma = 0.3750's 697.1244; in
`crerr_joint_hull` it is Sigma = 0.1500 (733.1738) above Sigma = 0.2000's 728.6853.
Three nodes, not twenty-two.  Polishing a node no dip accuses would cost the same
three profiles and could only confirm a reading already consistent with its
neighbours, and `--all` is there for when that confirmation is what is wanted.

WHAT THIS FILE DOES.  For each accused node it re-runs the profile from THREE
starts -- the node's own committed x, the node below, and
the node above -- at a budget this script is given rather than the module default,
and keeps the lowest of the four readings (the three new ones and the committed
one).  Keeping the lowest is not a choice between answers: a profile is a minimum,
so a lower chi2 at the same Sigma, same bound, same construction and same data is
strictly the better estimate of the same quantity.  Nothing but the starting
simplex and the evaluation budget differs.

It rewrites a per-node JSON only where a start WON, records what it replaced in
`polish_replaced` (leaving `reseed_replaced` from the earlier pass intact), marks
the node `polish_done` so the script is resumable, and re-reads the crossing.  The
summary gains `polished: true` and `polish_wins`.  As with `reseed_wins`, that
count is PER PASS and under-reports across relaunches -- the authoritative count
is the number of nodes carrying `polish_replaced`.

Usage:  LIMFEV_POLISH=900 python3 -u _polish.py crerr_cmb_hull crerr_joint_hull
        add --all to re-profile every node above the minimum, not only the accused
"""
import io
import json
import os
import sys
import time

import _limit as L

BUDGET = int(os.environ.get('LIMFEV_POLISH', '900'))


def polish(name, maxfev=BUDGET, do_all=False):
    v = L.VARIANTS[name]
    con = L.Construction(v['arm'], zero_delta=v.get('zero_delta', False))
    err = con.worst_validation_error() if v['with_error'] else None
    print('\n  %s: the third pass, budget %d per Nelder-Mead pass, three starts a node'
          % (name, maxfev))
    paths = [os.path.join(L.OUT, name, '%.4f.json' % float(s)) for s in L.SUMS]
    if not all(os.path.exists(p) for p in paths):
        print('    the ladder is not finished; nothing to polish')
        return None
    rows = [json.load(io.open(p, encoding='utf-8')) for p in paths]
    totals = [float(r['total']) for r in rows]
    i0 = totals.index(min(totals))
    if do_all:
        accused = list(range(i0, len(L.SUMS)))
    else:
        accused = [i for i in range(i0, len(L.SUMS))
                   if any(totals[j] < totals[i] - 1e-9 for j in range(i + 1, len(totals)))]
    print('    minimum at Sum = %.4f; %d node(s) accused by a dip above them: %s'
          % (L.SUMS[i0], len(accused), ', '.join('%.4f' % L.SUMS[i] for i in accused) or 'none'))
    t0, won = time.time(), 0
    for i in accused:
        s = float(L.SUMS[i])
        if rows[i].get('polish_done'):
            print('    [skip] Sum = %.4f  total %12.4f' % (s, rows[i]['total']), flush=True)
            continue
        starts = [('its own committed x', list(rows[i]['x']))]
        if i > 0:
            starts.append(('the node below', list(rows[i - 1]['x'])))
        if i + 1 < len(rows):
            starts.append(('the node above', list(rows[i + 1]['x'])))
        old = float(rows[i]['total'])
        best, best_from = None, None
        for label, x0 in starts:
            det = L.profile_node(con, s, x0, v['lensing'], v['bound'], err, maxfev)
            print('        from %-22s -> %12.4f  nfev %4d%s'
                  % (label, det['total'], det['nfev'],
                     ' MAXFEV' if det['hit_maxfev'] else ''), flush=True)
            if best is None or det['total'] < best['total']:
                best, best_from = det, label
        if best['total'] < old - 1e-9:
            best.update(variant=name, arm=v['arm'], bound=v['bound'], lensing=v['lensing'],
                        with_error=bool(err is not None),
                        error_point=(err['point'] if err else None),
                        start_from='%s (third pass, budget %d)' % (best_from, maxfev),
                        reseed_replaced=rows[i].get('reseed_replaced'),
                        reseed_done=True,
                        polish_replaced=old, polish_done=True)
            rows[i] = best
            won += 1
            flag = '  <== THIRD PASS WINS by %.4f from %s' % (old - best['total'], best_from)
        else:
            rows[i]['polish_done'] = True
            rows[i]['polish_best_chi2'] = float(best['total'])
            flag = ''
        json.dump(rows[i], io.open(paths[i], 'w', encoding='utf-8'), indent=1, sort_keys=True)
        print('    Sum = %.4f  total %12.4f  (was %12.4f)  [%.0f s]%s'
              % (s, rows[i]['total'], old, time.time() - t0, flag), flush=True)
    out = L.read_profile([r['sum'] for r in rows], [r['total'] for r in rows])
    out.update(variant=name, arm=v['arm'], bound=v['bound'], lensing=v['lensing'],
               zero_delta=bool(con.zero_delta), with_error=bool(err is not None),
               error_point=(err['point'] if err else None),
               error_max_sigma=(float(err['max_sigma']) if err else None),
               base_ladder=[float(x) for x in con.node_sums],
               new_nodes_in_base=[float(x) for x in con.extends],
               tau_built=con.tau_built, nodes=rows, reseeded=True,
               polished=True, polish_wins=won, polish_budget=maxfev)
    json.dump(out, io.open(os.path.join(L.OUT, '%s.json' % name), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    print('    => %s after the third pass: Sigma_min = %.4f eV, the %.2f crossing = %s, '
          'monotone %s, %d node(s) lowered'
          % (name, out['min_at'], L.CROSS,
             ('%.3f meV' % out['crossing_meV']) if out['crossing_meV'] is not None
             else 'NOT REACHED on this grid', out['monotonic_above_min'], won))
    return out


if __name__ == '__main__':
    every = '--all' in sys.argv[1:]
    for n in [a for a in sys.argv[1:] if not a.startswith('--')]:
        polish(n, do_all=every)
