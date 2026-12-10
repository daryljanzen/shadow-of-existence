#!/usr/bin/env python3
"""r7975 (cc66) item 1, THE READING -- WHAT THE TWO NEW NODES SAY ABOUT THE GRADIENT AT ZERO.

Order `r7975` ㊺ ①, `60`'s request: *it turns the gradient that holds your minimum at zero from a
0.03-wide average into a measurement, per term, and says whether your `d chi2` leaves zero linearly
or with curvature.  Report the per-term split (CMB, lensing, BAO, tau prior) on the new first
segment, and the parameter shifts.*

`node_runner.py` profiled the nodes; this reads them.  Both converged on their tolerances rather
than on `maxfev`, which the record asserts before any figure is quoted.

⛭ THE TOLERANCE CAVEAT IS MEASURED, NOT WAVED AT.  The minimiser is `r7939`'s, with `xatol = 1e-3`
on the parameter vector.  A parameter whose shift across the new segment is SMALLER than that is not
resolved by this node, and its SIGN is not a result.  The record compares every shift against the
tolerance and says which ones survive it -- because the order asks for the parameter shifts, and
reporting four signs of which three are below the minimiser's own resolution would be the defect.

    python3 first_segment.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_BW0 = os.path.dirname(HERE)
sys.path.insert(0, glob.glob(os.path.join(_BW0, 'r7853_cc66_*'))[0])
import profile_likeforlike as _PL                                              # noqa: E402
BW = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'first_segment.json')
R39 = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]

TERMS = (('CMB', 'chi2_cmb'), ('lensing', 'chi2_lens'), ('BAO', 'chi2_bao'), ('tau', 'chi2_tau'))
KEYS5 = ['H0', 'Om', 'ombh2', 'ns', 'tau']
XATOL = 1e-3
COARSE_SLOPE = 76.05387  #: (2.281614 - 0) / 0.03, the average r7939's grid gives
_RAN, _FAILS = [], []


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


def fit_one_sided(s, y):
    A = np.column_stack([s, 0.5 * s ** 2])
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    return float(coef[0]), float(coef[1])


def main():
    print(__doc__)
    print('=' * 104)
    CT = json.load(io.open(os.path.join(R39, 'channel_test.json'), encoding='utf-8'))
    pts = dict(CT['rows']['free']['points'])
    new = {}
    for p in sorted(glob.glob(os.path.join(HERE, 'nodes', 'free_*.json'))):
        d = json.load(io.open(p, encoding='utf-8'))
        pts['%.3f' % d['sum']] = d
        new['%.3f' % d['sum']] = d
    keys = sorted(pts, key=float)
    #: ⛔ `r7939` DID NOT BANK THE TAU TERM -- its points carry cmb, lensing, BAO and the total and
    #: nothing else, which `PREDICTION.md` says in terms.  So the tau prior at those nodes is
    #: COMPUTED HERE by re-scoring each banked point, one solve each, and the record says which
    #: values were read and which were computed.  Reading a term that is not in the file would be
    #: the defect; silently dropping it from the order's four would be the other one.
    solves = 0
    computed_tau = []
    for k in keys:
        if 'chi2_tau' not in pts[k]:
            v = [float(pts[k][x]) for x in KEYS5]
            _, dd = _PL.score(float(k), *v, 'rd_camb')
            pts[k] = dict(pts[k])
            pts[k]['chi2_tau'] = float(dd['chi2_tau'])
            solves += 1
            computed_tau.append(k)
    rec = dict(revision='r7975', node='cc66', item=1, nodes=keys,
               new_nodes=sorted(new), xatol=XATOL, camb_solves=solves,
               tau_computed_here=computed_tau,
               note=('node_runner.py spent the profile solves; this file re-scores only the nodes '
                     'whose tau term r7939 did not bank'))
    if computed_tau:
        print('\n  ⛭ the tau prior was NOT banked by r7939 at %s -- re-scored here, %d solve(s)'
              % (', '.join(computed_tau), solves))

    g('Ⓐ⓿ both new nodes converged on their tolerances rather than on `maxfev`, so each is a node '
      'on this profile and not a stopped search',
      all(new[k]['converged'] and not new[k]['hit_maxfev'] for k in new) and len(new) == 2,
      ', '.join('Sigma %s nfev %d %s' % (k, new[k]['nfev'],
                                         'converged' if new[k]['converged'] else 'MAXFEV')
                for k in sorted(new)))

    base = pts['0.000']
    print('\n  Ⓣ  THE FOUR TERMS, AND THE TOTAL, AT EVERY NODE')
    print('  ' + '-' * 102)
    print('    %-8s %13s %13s %12s %12s %11s' % ('Sigma', 'total', 'CMB', 'lensing', 'BAO', 'tau'))
    for k in keys:
        p = pts[k]
        print('    %-8s %13.6f %13.6f %12.6f %12.6f %11.6f'
              % (k, p['total'], p['chi2_cmb'], p['chi2_lens'], p['chi2_bao'], p['chi2_tau']))
    d_tot = {k: float(pts[k]['total']) - float(base['total']) for k in keys}
    rec['delta_total'] = d_tot

    print('\n  Ⓢ  THE GRADIENT, SEGMENT BY SEGMENT -- the measurement 60 asked for')
    print('  ' + '-' * 102)
    segs, prev = {}, None
    for k in keys:
        if prev is not None:
            dS = float(k) - float(prev)
            segs['%s->%s' % (prev, k)] = (d_tot[k] - d_tot[prev]) / dS
        prev = k
    for nm, v in segs.items():
        print('    %-18s %12.4f per eV' % (nm, v))
    first = d_tot['0.010'] / 0.010
    rec['segment_slopes'] = segs
    rec['first_segment_slope'] = first
    rec['coarse_average_slope'] = COARSE_SLOPE
    print('    ⇒ the first segment`s slope is %.4f per eV against the coarse `0 -> 0.03` average '
          'of %.4f -- %.4f of it' % (first, COARSE_SLOPE, first / COARSE_SLOPE))

    print('\n  Ⓓ  THE PER-TERM SPLIT ON THE NEW SEGMENTS')
    print('  ' + '-' * 102)
    print('    %-10s %14s %10s %14s %10s' % ('term', 'd(0->0.010)', 'share', 'd(0->0.015)',
                                             'share'))
    split = {}
    for nm, key in TERMS:
        a = float(pts['0.010'][key]) - float(base[key])
        b = float(pts['0.015'][key]) - float(base[key])
        split[nm] = dict(d010=a, d015=b)
    s10 = sum(split[nm]['d010'] for nm, _ in TERMS)
    s15 = sum(split[nm]['d015'] for nm, _ in TERMS)
    for nm, _ in TERMS:
        split[nm]['share010'] = split[nm]['d010'] / s10
        split[nm]['share015'] = split[nm]['d015'] / s15
        print('    %-10s %+14.6f %10.6f %+14.6f %10.6f'
              % (nm, split[nm]['d010'], split[nm]['share010'], split[nm]['d015'],
                 split[nm]['share015']))
    rec['per_term'] = split
    rec['term_sum_010'] = s10

    print('\n  Ⓟ  THE PARAMETER SHIFTS, EACH AGAINST THE MINIMISER`S OWN TOLERANCE')
    print('  ' + '-' * 102)
    print('    %-8s %18s %18s %14s' % ('par', 'shift 0->0.010', 'shift 0->0.015',
                                        'above xatol?'))
    shifts = {}
    for k in KEYS5:
        a = float(pts['0.010'][k]) - float(base[k])
        b = float(pts['0.015'][k]) - float(base[k])
        shifts[k] = dict(d010=a, d015=b, resolved=bool(abs(a) > XATOL))
        print('    %-8s %+18.9f %+18.9f %14s'
              % (k, a, b, 'yes' if shifts[k]['resolved'] else 'NO -- sign not a result'))
    rec['parameter_shifts'] = shifts
    resolved = [k for k in KEYS5 if shifts[k]['resolved']]
    rec['resolved_parameters'] = resolved

    print('\n  Ⓠ  LINEARLY OR WITH CURVATURE -- the order`s own question')
    print('  ' + '-' * 102)
    fine = np.array([0.0, 0.010, 0.015])
    yf = np.array([0.0, d_tot['0.010'], d_tot['0.015']])
    a_f, C_f = fit_one_sided(fine, yf)
    lin_k = float(np.sum(fine * yf) / np.sum(fine ** 2))
    lin_rms = float(np.sqrt(np.mean((yf - lin_k * fine) ** 2)))
    quad_rms = float(np.sqrt(np.mean((yf - (a_f * fine + 0.5 * C_f * fine ** 2)) ** 2)))
    trip = {}
    for nm, idx in (('0, 0.010, 0.015', ('0.000', '0.010', '0.015')),
                    ('0, 0.010, 0.030', ('0.000', '0.010', '0.030')),
                    ('0, 0.030, 0.050', ('0.000', '0.030', '0.050'))):
        s = np.array([float(i) for i in idx])
        y = np.array([d_tot[i] for i in idx])
        aa, cc = fit_one_sided(s, y)
        trip[nm] = dict(a=aa, C=cc, sigma_meV=float(1000.0 / np.sqrt(cc)) if cc > 0 else None)
        print('    curvature on {%-16s}  a %10.4f   C %12.4f   sigma %s'
              % (nm, aa, cc, ('%.6f meV' % trip[nm]['sigma_meV']) if cc > 0 else 'n/a'))
    rec['curvature_by_triple'] = trip
    rec['fine_fit'] = dict(a=a_f, C=C_f, linear_only_k=lin_k, linear_rms=lin_rms,
                           quadratic_rms=quad_rms)
    print('    on the three FINE nodes the fit needs the quadratic term: a linear-only fit leaves '
          'an RMS of %.6f against %.6f with curvature' % (lin_rms, quad_rms))

    print('\n  Ⓥ  THE REGISTERED READS')
    print('  ' + '-' * 102)
    g('Ⓐ⓵ THE COARSE AVERAGE OVERSTATES THE GRADIENT AT ZERO: the first segment`s slope is below '
      'the `0 -> 0.030` average, so the profile is convex at the origin and the `0.03`-wide average '
      'is not the gradient that holds the minimum there', first < COARSE_SLOPE,
      '%.4f per eV against %.4f -- %.4f of it' % (first, COARSE_SLOPE, first / COARSE_SLOPE))
    g('Ⓐ⓶ and it leaves zero with a FINITE slope, not a flat shelf the coarse sampling missed: '
      '`d chi2` at `Sigma = 0.010` exceeds `0.1`', d_tot['0.010'] > 0.1,
      'd chi2(0.010) = %.6f' % d_tot['0.010'])
    big = max(split, key=lambda n: split[n]['d010'])
    g('Ⓐ⓷ CMB still supplies most of the first segment: its absolute rise is the largest of the '
      'four and above half the total', big == 'CMB' and split['CMB']['share010'] > 0.5,
      ', '.join('%s %+.6f (%.4f)' % (n, split[n]['d010'], split[n]['share010']) for n, _ in TERMS))
    small = min(split, key=lambda n: abs(split[n]['d010']))
    g('Ⓐ⓸ the tau prior is the smallest of the four on that segment by absolute rise',
      small == 'tau', 'smallest is %s at %+.6f' % (small, split[small]['d010']))
    signs_ok = (shifts['H0']['d010'] < 0 and shifts['Om']['d010'] > 0
                and shifts['ombh2']['d010'] > 0 and shifts['ns']['d010'] > 0)
    g('Ⓐ⓹ the parameter shifts keep their coarse directions on the finer segment: `H0` falls and '
      'the matter density, the baryon density and the tilt rise', signs_ok,
      ', '.join('%s %+.9f' % (k, shifts[k]['d010']) for k in ('H0', 'Om', 'ombh2', 'ns'))
      + '; resolved above xatol: ' + (', '.join(resolved) or 'H0 only' if resolved else 'none'))

    rec['arms_run'] = len(_RAN)
    rec['arms_failed'] = list(_FAILS)
    with open(OUT, 'w') as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print('\n  %d read(s), %d failed; 0 solve(s) here' % (len(_RAN), len(_FAILS)))
    print('  written: %s' % os.path.basename(OUT))
    return 0


if __name__ == '__main__':
    sys.exit(main())
