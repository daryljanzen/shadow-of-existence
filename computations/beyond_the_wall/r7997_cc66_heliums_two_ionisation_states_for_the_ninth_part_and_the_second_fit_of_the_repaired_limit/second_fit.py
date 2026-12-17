# -*- coding: utf-8 -*-
"""r7997+cc66 (56) (2) -- THE SECOND FIT OF THE REPAIRED LIMIT, ON 60's FOUR COMMITTED BANKS.

Order `r7997` (69), item (56) (2).  Registered in `PREDICTION.md` at the commit before this file
existed: band `211.35 <= crossing <= 215.61` meV, `Sigma_min = 0.150` eV, and the profile's
curvature at the minimum against 60's marginalised width to 25 per cent.

`r7879` requires the limit on BOTH fitters.  60's is `r7884`'s `limits_nuhier.main()`; this is the
second one, and nothing here re-reads 60's record as a substitute for fitting.

WHAT IS SHARED AND WHAT IS MINE.  The ASSEMBLY is 60's -- `limits_nuhier.assemble()` with the four
bank directories re-pointed, so the points this fit reads are the points 60's leg read, validated by
60's own carry and lensing verdicts.  The per-node FIT is `envelope_closed._fit`, so the minimiser is
shared and cannot be a second implementation that disagrees quietly.  MINE are the driving (the
cross-seeding schedule and its convergence rule), the profile reader, the curvature and every
number this file concludes.

IDEMPOTENT BY NODE.  The record is written after every node and finished nodes are skipped on a
restart, so a reclaimed container resumes rather than starting the grid again.

    NODE=cc66 python3 second_fit.py
"""
import glob
import io
import json
import os
import sys
import time

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS',
           'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'                                   #: BEFORE numpy

import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R7940 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]
R7864 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R7956 = glob.glob(os.path.join(BW, 'r7956_60_*'))[0]
R7996 = glob.glob(os.path.join(BW, 'r7996_60_*'))[0]
#: ⛭ the leg is a parameter so the SPLIT 60 reports can be re-measured by this fitter rather than
#:   carried from 60's record -- `repaired` is the order's own item, and the other two are what
#:   `(2d)` of the registration needs.  The three bank sets are 60's `_leg_limit.BANKS`, read from
#:   that file below rather than retyped, so a divergence cannot hide here.
LEG = os.environ.get('LEG', 'repaired')
OUT = os.path.join(HERE, 'second_fit%s.json' % ('' if LEG == 'repaired' else '_' + LEG))
WORK = os.path.join(HERE, '_work', LEG)
#: REGISTERED, and not widened
BAND_MEV = (211.35, 215.61)
SIXTY_CROSSING_MEV = 213.48083060772296
SIXTY_SIGMA_EV = 0.016923399063360114
SIXTY_MIN_AT_EV = 0.150
CROSS = 2.71
MAX_PASSES = 6

#: 60's own bank sets, imported from its own leg runner -- not a second copy of the three
sys.path.insert(0, R7996)
import _leg_limit as LL                                                      # noqa: E402
BANKS = LL.BANKS[LEG]

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R7870)
sys.path.insert(0, R7940)
sys.path.insert(0, R7884)
import envelope_closed as EC                                                 # noqa: E402
import limits_nuhier as LN                                                   # noqa: E402


def repoint():
    """60's own re-point, by its own parameters -- the four banks and the work directory"""
    LN.CARRY_POL = os.path.join(LN.BANK, BANKS['carry_pol'])
    LN.CARRY_PP = os.path.join(LN.BANK, BANKS['carry_pp'])
    LN.NEW_POL = os.path.join(LN.BANK, BANKS['new_pol'])
    LN.NEW_PP = os.path.join(LN.BANK, BANKS['new_pp'])
    LN.WORK = WORK
    LN.OUT_POL = os.path.join(WORK, 'pol_full')
    LN.OUT_PP = os.path.join(WORK, 'pp_full')
    os.environ['POL_DIR'] = LN.OUT_POL
    os.environ['PPGRID'] = LN.OUT_PP
    return LN.OUT_POL, LN.OUT_PP


def my_crossing(sums, totals):
    """MY reader: the Delta chi^2 = 2.71 upcrossing above the minimum, linear in Sigma, in meV"""
    s = [float(v) for v in sums]
    t = [float(v) for v in totals]
    i0 = int(np.argmin(t))
    d = [v - t[i0] for v in t]
    for k in range(i0 + 1, len(s)):
        if d[k] >= CROSS:
            return float(s[k - 1] + (CROSS - d[k - 1]) * (s[k] - s[k - 1])
                         / (d[k] - d[k - 1])) * 1000.0, (s[k - 1], s[k])
    return None, (None, None)


def my_curvature(sums, totals):
    """MY curvature: a parabola through the minimum node and its two neighbours, and a five-node
    least-squares parabola beside it, so the number is not one difference's rounding."""
    s = np.asarray([float(v) for v in sums], float)
    t = np.asarray([float(v) for v in totals], float)
    i0 = int(np.argmin(t))
    out = {'min_index': i0, 'min_at_eV': float(s[i0])}
    if 0 < i0 < len(s) - 1:
        a = np.polyfit(s[i0 - 1:i0 + 2], t[i0 - 1:i0 + 2], 2)
        out['three_node'] = {'curvature_per_eV2': float(2.0 * a[0]),
                             'sigma_eV': (float(1.0 / np.sqrt(2.0 * a[0] / 2.0))
                                          if a[0] > 0 else None)}
    lo, hi = max(0, i0 - 2), min(len(s), i0 + 3)
    if hi - lo >= 4:
        a5 = np.polyfit(s[lo:hi], t[lo:hi], 2)
        out['five_node'] = {'nodes': [float(v) for v in s[lo:hi]],
                            'curvature_per_eV2': float(2.0 * a5[0]),
                            'sigma_eV': (float(1.0 / np.sqrt(a5[0])) if a5[0] > 0 else None)}
    return out


def load():
    if os.path.isfile(OUT):
        return json.load(io.open(OUT, encoding='utf-8'))
    return dict(revision='r7997', node='cc66', item='(56) (2) the second fit',
                leg=LEG, banks=BANKS, band_registered_meV=list(BAND_MEV), dchi2=CROSS,
                sixty={'crossing_meV': SIXTY_CROSSING_MEV, 'min_at_eV': SIXTY_MIN_AT_EV,
                       'sigma_marginalised_eV': SIXTY_SIGMA_EV},
                cold={}, passes=[], totals={}, done=False)


def save(rec):
    io.open(OUT, 'w', encoding='utf-8').write(
        json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False, default=float))


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104, flush=True)
    pol, pp = repoint()
    print('  leg        : %s' % LEG)
    print('  banks      : %s' % '  '.join('%s=%s' % (k, v) for k, v in sorted(BANKS.items())))
    print('  work       : %s' % os.path.relpath(WORK, ROOT))
    rec = load()

    #: 60's assembly, by 60's own function, with its own carry and lensing verdicts
    if not os.path.isdir(pol) or not glob.glob(os.path.join(pol, '*.npz')):
        print('\n  ASSEMBLING (60`s own assemble(), four banks re-pointed)', flush=True)
        rec['manifest'] = LN.assemble()
        save(rec)
    n_pol = len([f for f in os.listdir(pol) if f.endswith('.npz') and not f.endswith('_tt.npz')])
    n_pp = len([f for f in os.listdir(pp) if f.endswith('.json')])
    print('  assembled  : %d CMB point(s), %d lensing point(s)' % (n_pol, n_pp), flush=True)
    rec['assembled'] = {'cmb': n_pol, 'lensing': n_pp}

    #: every assembled point's OWN recorded instrument blob -- `r7864`'s rule, applied here too
    blobs = {}
    for f in sorted(glob.glob(os.path.join(pol, '*.npz'))):
        if f.endswith('_tt.npz'):
            continue
        with np.load(f, allow_pickle=True) as z:
            c = json.loads(str(z['config']))
        blobs.setdefault(str(c.get('instrument_blob')), []).append(os.path.basename(f)[:-4])
    rec['instrument_blob_counts'] = {k: len(v) for k, v in blobs.items()}
    rec['pure_instrument'] = len(blobs) == 1
    print('  instrument : %s' % ', '.join('%s x%d' % (k[:12], len(v))
                                          for k, v in sorted(blobs.items())), flush=True)
    save(rec)

    import model3 as M3                                                      # noqa: E402
    import distances as DI                                                   # noqa: E402
    import model6 as M6                                                      # noqa: E402
    assert os.path.abspath(M3.POL_DIR) == os.path.abspath(pol), M3.POL_DIR
    assert os.path.abspath(M6.GRID) == os.path.abspath(pp), M6.GRID

    def model():
        """60's calibrated column's model: the four-pi halving ON, this instrument's own ruler"""
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        r_inst = EC.L7864.Ruler(os.path.join(EC.R7864, 'rd_grid_nufd.npz'), 'r_drag',
                                "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                                'instrument')
        EC.L7864.attach(m, r_inst, M3, DI)
        return m

    mod = model()
    ss = [s for s in EC.SUMS if mod.cmb.s_lo - 1e-9 <= s <= mod.cmb.s_hi + 1e-9]
    rec['sums'] = [float(v) for v in ss]
    print('\n  MY OWN CLOSURE: %d node(s) %s' % (len(ss), ' '.join('%.2f' % s for s in ss)),
          flush=True)

    #: ── cold starts, idempotent by node ─────────────────────────────────────────────────────
    cold = EC._cold()
    best = {str(s): None for s in ss}
    bx = {}
    for s in ss:
        k = str(s)
        if k in rec['cold'] and rec['cold'][k].get('x') is not None:
            best[k] = float(rec['cold'][k]['chi2']); bx[k] = list(rec['cold'][k]['x'])
            print('    cold  Sum %.2f  (resumed)  chi2 %12.4f' % (s, best[k]), flush=True)
            continue
        b, x = EC._fit(mod, s, cold)
        best[k] = float(b); bx[k] = [float(v) for v in x] if x is not None else None
        rec['cold'][k] = {'chi2': best[k], 'x': bx[k]}
        save(rec)
        print('    cold  Sum %.2f  chi2 %12.4f  (%.0f s)' % (s, b, time.time() - t0), flush=True)

    #: ── MY cross-seeding schedule: every node restarted from every node's best, until none
    #:    improves by more than 1e-7, capped at `MAX_PASSES`.  The rule and the cap are mine.
    for p in range(1, MAX_PASSES + 1):
        pool = [list(bx[str(s)]) for s in ss if bx.get(str(s))]
        improved = 0
        for s in ss:
            k = str(s)
            b, x = EC._fit(mod, s, pool)
            if b < best[k] - 1e-7:
                best[k] = float(b); bx[k] = [float(v) for v in x]
                improved += 1
        rec['passes'].append({'pass': p, 'improved': improved,
                             'totals': {str(s): best[str(s)] for s in ss}})
        save(rec)
        print('    pass %d: %d node(s) improved  (%.0f s)' % (p, improved, time.time() - t0),
              flush=True)
        if improved == 0:
            break

    tot = [best[str(s)] for s in ss]
    rec['totals'] = {str(s): float(best[str(s)]) for s in ss}
    cross, brack = my_crossing(ss, tot)
    curv = my_curvature(ss, tot)
    i0 = int(np.argmin(tot))
    dips = [[float(ss[k]), float(tot[k] - tot[k - 1])]
            for k in range(i0 + 1, len(ss)) if tot[k] < tot[k - 1] - 1e-6]
    rec['read'] = {'crossing_meV': cross, 'bracket_eV': list(brack), 'min_at_eV': float(ss[i0]),
                   'dips': dips, 'monotonic_above_min': not dips, 'curvature': curv}
    rec['seconds'] = float(time.time() - t0)
    rec['done'] = True
    save(rec)

    print('\n  THE PROFILE')
    print('  ' + '-' * 102)
    for s, v in zip(ss, tot):
        print('    Sum = %.3f eV   total chi2 %14.6f   delta %10.6f' % (s, v, v - tot[i0]))
    print('\n  crossing  : %.8f meV   (bracket %.3f - %.3f eV)' % (cross, brack[0], brack[1]))
    print('  Sigma_min : %.3f eV' % ss[i0])
    print('  curvature : %s' % json.dumps(curv, sort_keys=True, default=float))
    print('  60`s      : %.8f meV at Sigma_min %.3f eV, sigma %.9f eV'
          % (SIXTY_CROSSING_MEV, SIXTY_MIN_AT_EV, SIXTY_SIGMA_EV))
    print('  %.1f s' % rec['seconds'])
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
