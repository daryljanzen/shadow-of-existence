#!/usr/bin/env python3
"""r7999 (cc66) item (57) ① -- THE READING: each half's crossing, Sigma_min and first-segment split.

Order `r7999` (69) item (57) ①.  This reads what `halves_runner.py` banked and nothing else: it
solves no spectrum, re-minimises no node and forms no new profile.

** EVERY CONVENTION IS THE ONE THE RECORD ALREADY USES, CITED AND NOT RE-INVENTED: **
  * the crossing -- `r7939`'s `crossing()`: `d chi2` measured from the profile's OWN minimum node,
    the first upcrossing of `2.71`, linear in Sigma between the bracketing nodes, in meV.
  * the vertex -- `r7853`'s: `np.polyfit(s[:n], dchi2[:n], 2)` on the lowest 4, 5 and 6 nodes, vertex
    `-b/(2a)`.  **It is an EXTRAPOLATION, not a solve below zero**, and a negative one is reported
    with its sign and never clipped.
  * the first segment -- `r7975`'s: each term's rise from `Sigma = 0` to the first node (`0.010` eV)
    in absolute `d chi2` and as a share of the summed rise.

⛭ **THE TWO HALVES DOUBLE-COUNT `chi2_tau + chi2_bao`** -- registered in `PREDICTION.md` before the
run -- so no arm here adds them and claims the whole.  The `no_bao` figures are a RE-SCORE of the
lensing half's own banked minima, which is what they are called.

    python3 read_halves.py
"""
import glob
import io
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R39 = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
R75 = glob.glob(os.path.join(BW, 'r7975_cc66_*'))[0]
OUT = os.path.join(HERE, 'halves.json')

CROSS = 2.71                 #: the 95 per cent level the record reads every crossing at
REFERENCE_MEV = 33.980256063513636            #: `r7939`'s `baseline_refined_meV`, CITED
FIRST = '0.010'
TERMS_CMB = (('CMB', 'chi2_cmb'), ('BAO', 'chi2_bao'), ('tau', 'chi2_tau'))
TERMS_LENS = (('lensing', 'chi2_lens'), ('BAO', 'chi2_bao'), ('tau', 'chi2_tau'))

_ran, _bad = [], []


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    _ran.append(name)
    if not ok:
        _bad.append(name)
    return bool(ok)


def crossing(sums, totals):
    """r7939's own reading, copied: the first 2.71 upcrossing above the minimum node, in meV"""
    s, t = np.asarray(sums, float), np.asarray(totals, float)
    i0 = int(np.argmin(t))
    d = t - t[i0]
    for k in range(i0 + 1, len(s)):
        if d[k] >= CROSS:
            return (float(s[k - 1] + (CROSS - d[k - 1]) * (s[k] - s[k - 1])
                          / (d[k] - d[k - 1])) * 1000.0, float(s[i0]), [float(v) for v in d])
    return (None, float(s[i0]), [float(v) for v in d])


def vertices(sums, d):
    """r7853's own reading, copied: the parabolic vertex on the lowest 4, 5 and 6 nodes, in meV"""
    out = {}
    for n in (4, 5, 6):
        if len(sums) >= n:
            a, b, _c = np.polyfit(np.asarray(sums[:n], float), np.asarray(d[:n], float), 2)
            out[str(n)] = float(-b / (2 * a) * 1000.0) if a != 0 else None
    return out


def load_half(half):
    rows = sorted((json.load(io.open(p, encoding='utf-8'))
                   for p in glob.glob(os.path.join(HERE, 'halves', '%s_*.json' % half))),
                  key=lambda d: d['sum'])
    return rows


def load_full():
    """the FULL profile's own nodes, cited from where they were banked -- not recomputed here"""
    CT = json.load(io.open(os.path.join(R39, 'channel_test.json'), encoding='utf-8'))
    pts = dict(CT['rows']['free']['points'])
    for p in sorted(glob.glob(os.path.join(R75, 'nodes', 'free_*.json'))):
        d = json.load(io.open(p, encoding='utf-8'))
        pts['%.3f' % d['sum']] = d
    return pts


def main():
    print(__doc__)
    print('=' * 104)
    rec = dict(revision='r7999', node='cc66', item='(57) 1', cross=CROSS,
               reference_crossing_meV=REFERENCE_MEV, halves={})

    full = load_full()
    fk = sorted(full, key=float)
    f_tot = np.array([float(full[k]['total']) for k in fk])
    f_d = {k: float(full[k]['total']) - f_tot.min() for k in fk}
    rec['full_profile'] = dict(nodes=fk, delta=[f_d[k] for k in fk])

    for half, terms in (('cmb', TERMS_CMB), ('lens', TERMS_LENS)):
        rows = load_half(half)
        if not rows:
            print('\n  %s: NO NODES BANKED YET' % half)
            continue
        sums = [float(r['sum']) for r in rows]
        tot = [float(r['half_total']) for r in rows]
        cr, at, d = crossing(sums, tot)
        vx = vertices(sums, d)
        by = {'%.3f' % r['sum']: r for r in rows}
        seg = {}
        if '0.000' in by and FIRST in by:
            a0, a1 = by['0.000'], by[FIRST]
            rises = {nm: float(a1[k]) - float(a0[k]) for nm, k in terms}
            s_all = sum(rises.values())
            seg = {nm: dict(rise=rises[nm], share=(rises[nm] / s_all if s_all else None))
                   for nm in rises}
            seg['_summed_rise'] = s_all
        rec['halves'][half] = dict(
            nodes=['%.3f' % s for s in sums], kept=rows[0]['kept'],
            totals=tot, delta=d, min_at_eV=at, crossing_meV=cr, vertices_meV=vx,
            first_segment=seg, last_node_eV=sums[-1], last_delta=d[-1],
            nfev=[int(r['nfev']) for r in rows],
            hit_maxfev=[bool(r['hit_maxfev']) for r in rows],
            converged=int(sum(1 for r in rows if not r['hit_maxfev'])),
            full_total_at_each=[float(r['total_full']) for r in rows])

        print('\n  %s HALF -- keeping %s' % (half.upper(), ' + '.join(rows[0]['kept'])))
        print('  ' + '-' * 102)
        print('    %-8s %14s %12s %12s %12s %10s %8s' % ('Sigma', 'half total', 'd chi2', 'CMB',
                                                         'lensing', 'BAO', 'nfev'))
        for r, dd in zip(rows, d):
            print('    %-8.3f %14.6f %12.6f %12.4f %12.4f %10.4f %8d%s'
                  % (r['sum'], r['half_total'], dd, r['chi2_cmb'], r['chi2_lens'], r['chi2_bao'],
                     r['nfev'], '  MAXFEV' if r['hit_maxfev'] else ''))
        print('    min at Sigma = %.3f eV;  crossing %s;  vertices (4/5/6) %s'
              % (at, ('%.6f meV' % cr) if cr is not None else
                 'NONE below %.3f eV (d chi2 %.4f there)' % (sums[-1], d[-1]),
                 ', '.join('%s: %+.4f' % (n, v) for n, v in sorted(vx.items()))))
        if seg:
            print('    first segment 0 -> %s eV:  %s' % (FIRST, ',  '.join(
                '%s %+.6f (%.4f)' % (nm, seg[nm]['rise'], seg[nm]['share'])
                for nm, _ in terms)))

    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True,
              ensure_ascii=False, default=float)
    print('\n  wrote %s' % os.path.basename(OUT))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
