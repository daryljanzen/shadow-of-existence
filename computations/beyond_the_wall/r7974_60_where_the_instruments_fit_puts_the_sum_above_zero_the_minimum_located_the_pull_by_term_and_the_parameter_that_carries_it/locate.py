#!/usr/bin/env python3
"""r7974 (60) item ① — THE INSTRUMENT'S PROFILE MINIMUM, LOCATED ON AN ENRICHED NODE SET.

Order `r7973` ①: `r7972` put the instrument's minimum at `0.060` eV, which is EXACTLY A NODE, so its
location was known only to the mesh -- `0.03` below it and `0.04` above.  This adds nodes and reads
`Σ_min` and the two-sided curvature off the enriched profile.

** THE WIRING IS `r7966`'s `limit_live_refine.py`'s, IN ITS ORDER, BECAUSE THE PROFILE OF RECORD IS
ITS OUTPUT. **  `RUNG` before `envelope_closed`; `POL_DIR` and `PPGRID` after it and before `model6`;
the FOURPI halving on (`r7890`: *"as `r7862` ran it"*), which is the model every crossing is read on
and which `r7972` ③ measured the cost of leaving off; and the CALIBRATED column calibrated by
`L7864.attach`, which replaces `mod.cmb.chi2` so the `BAO` term is scored on this instrument's own
drag epoch.  ⌗ *`LIVELENS` is left at its default, which `r7968` made ON.*

⛭ THE NODES ADDED: `0.015`, `0.045`, `0.075` and `0.09` eV.  The order names five; `0.03` is already
a landed node and is not added twice.  The enriched mesh is `0.015` through the minimum's
neighbourhood against the old `0.03`/`0.04`.

⛔ ** THE STOP, AND HOW ITS REGISTERED WORDING IS READ. **  `PREDICTION.md` registered *"the enriched
profile must reproduce the four landed nodes it shares with the record (`0`, `0.03`, `0.06`, `0.1`)
to `1e-6` relative in `Δχ²`"*.  `Δχ²` is referenced to the profile's own minimum, so IF THE MINIMUM
MOVES -- which is the whole point of the item -- every `Δχ²` shifts by one common constant and the
test as literally worded would fail for the reason the item exists.  ⇒ It is implemented in the
reference-free form it was written to mean: **the absolute totals at the four shared nodes, and the
PAIRWISE `Δχ²` differences among them, both to `1e-6` relative.**  *Stated here rather than quietly
substituted, because a stop that is reinterpreted after the fact is not a stop.*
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
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R7940 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]
R7864 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7966 = glob.glob(os.path.join(BW, 'r7966_60_*'))[0]
R7972 = glob.glob(os.path.join(BW, 'r7972_60_*'))[0]

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R7870)
sys.path.insert(0, R7940)
import envelope_closed as EC                                                   # noqa: E402

os.environ['POL_DIR'] = os.path.join(R7884, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R7884, '_legs', 'pp_full')
sys.path.insert(0, R7846)
import model3 as M3                                                            # noqa: E402
import distances as DI                                                         # noqa: E402
import model6 as M6                                                            # noqa: E402

ADDED = (0.015, 0.045, 0.075, 0.09)
SHARED = (0.0, 0.03, 0.06, 0.1)        #: the landed nodes the STOP is taken on
BUDGET_S = 3000.0                      #: `Ⓑ⓶`, registered: over this it is NOT COMPLETED
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def three_point(xs, ys):
    """the parabola through three points: (curvature, vertex, value at the vertex)"""
    c2, c1, c0 = np.polyfit(np.asarray(xs, float), np.asarray(ys, float), 2)
    return float(2.0 * c2), float(-c1 / (2.0 * c2)), float(c0 - c1 * c1 / (4.0 * c2))


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec7966 = json.load(io.open(os.path.join(R7966, 'refine.json'), encoding='utf-8'))
    old = rec7966['refined']['calibrated']
    old_sums = [float(v) for v in old['sums']]
    old_tot = [float(v) for v in old['totals']]
    old_delta = [float(v) for v in old['delta']]
    loc72 = json.load(io.open(os.path.join(R7972, 'location.json'), encoding='utf-8'))

    landed = list(EC.SUMS)
    EC.SUMS = sorted(set(round(float(v), 6) for v in landed) | set(ADDED))
    print('\n  the landed mesh : %s' % landed)
    print('  the enriched one: %s' % EC.SUMS)
    print('  LIVELENS %s;  the FOURPI halving ON;  POL_DIR %s'
          % (bool(getattr(M3, 'LIVELENS', False)),
             os.path.basename(os.path.realpath(M3.POL_DIR))))

    mod = M6.Model6('lcdm')
    _raw = mod.amp_cmb
    mod.amp_cmb = lambda x4, s, _r=_raw: _r(x4, s) / 2.0
    ruler = EC.L7864.Ruler(os.path.join(R7864, 'rd_grid_nufd.npz'), 'r_drag',
                           "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                           'instrument')
    EC.L7864.attach(mod, ruler, M3, DI)

    t1 = time.time()
    out = EC.closed_envelope(mod, 'r7974 ① -- CALIBRATED, the enriched mesh')
    secs = time.time() - t1
    sums = [float(v) for v in out['sums']]
    tot = [float(v) for v in out['totals']]
    dd = [float(v) for v in out['delta']]
    rec = dict(revision='r7974', node=60, item=1, added=list(ADDED), landed=landed,
               sums=sums, totals=tot, delta=dd, min_at=float(out['min_at']),
               dips=out['dips'], passes=int(out['passes']),
               crossing_meV=(float(out['crossing_meV']) if out['crossing_meV'] else None),
               x_at_node=out['x_at_node'], seconds_for_the_envelope=secs,
               budget_s=BUDGET_S, over_budget=bool(secs > BUDGET_S))

    # ── Ⓢ  the STOP, in its reference-free form ──────────────────────────────────────────────────
    print('\n  Ⓢ  THE STOP -- THE SHARED LANDED NODES, ON TOTALS AND ON PAIRWISE DIFFERENCES')
    print('  ' + '-' * 102)
    worst_t, worst_p, rows = 0.0, 0.0, {}
    for s in SHARED:
        i, j = sums.index(s), old_sums.index(s)
        rt = abs(tot[i] - old_tot[j]) / abs(old_tot[j])
        worst_t = max(worst_t, rt)
        rows['%.3f' % s] = dict(total_now=tot[i], total_record=old_tot[j], rel_total=rt)
        print('    Sigma %.3f   total %14.8f   record %14.8f   relative %.3e'
              % (s, tot[i], old_tot[j], rt))
    for a in range(len(SHARED)):
        for b in range(a + 1, len(SHARED)):
            ia, ib = sums.index(SHARED[a]), sums.index(SHARED[b])
            ja, jb = old_sums.index(SHARED[a]), old_sums.index(SHARED[b])
            now = dd[ib] - dd[ia]
            was = old_delta[jb] - old_delta[ja]
            if abs(was) > 0:
                worst_p = max(worst_p, abs(now - was) / abs(was))
    rec['stop'] = dict(rows=rows, worst_relative_total=worst_t,
                       worst_relative_pairwise_delta=worst_p)
    print('    worst relative on totals %.3e;  worst relative on pairwise Dchi2 differences %.3e'
          % (worst_t, worst_p))
    if not g('Ⓢ⓵ THE STOP: the enriched profile reproduces the four landed nodes it shares with '
             '`r7966`s record -- on the absolute totals AND on the pairwise `Δχ²` differences among '
             'them, both to `1e-6` relative -- so the enrichment changed the MESH and not the '
             'instrument', worst_t < 1e-6 and worst_p < 1e-6,
             'totals %.3e, pairwise %.3e' % (worst_t, worst_p)):
        rec['ran'], rec['failed'] = RAN, FAILS
        rec['seconds'] = time.time() - t0
        with io.open(os.path.join(HERE, 'locate.json'), 'w', encoding='utf-8') as fh:
            fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
        print('\n  ⛔ THE STOP DID NOT PASS.  Nothing else in this revision runs.')
        return 1

    # ── Ⓜ⓵  the minimum and the curvature there ──────────────────────────────────────────────────
    print('\n  Ⓜ  THE MINIMUM ON THE ENRICHED MESH, AND THE CURVATURE THERE')
    print('  ' + '-' * 102)
    for s, t, d in zip(sums, tot, dd):
        print('    Sigma %.4f   total %14.8f   Dchi2 %10.6f%s'
              % (s, t, d, '   <- minimum' if abs(s - float(out['min_at'])) < 1e-12 else ''))
    i = int(np.argmin(dd))
    if i == 0 or i == len(dd) - 1:
        curv = vertex = float('nan')
        triple = []
    else:
        triple = sums[i - 1:i + 2]
        curv, vertex, _v = three_point(triple, dd[i - 1:i + 2])
    sig_q = float(np.sqrt(2.0 / curv)) if curv == curv and curv > 0 else float('nan')
    rec.update(min_node=float(sums[i]), triple=[float(v) for v in triple],
               curvature=curv, vertex_eV=vertex, sigma_from_curvature=sig_q,
               spacing_below=(float(sums[i] - sums[i - 1]) if i > 0 else None),
               spacing_above=(float(sums[i + 1] - sums[i]) if i < len(sums) - 1 else None))
    print('    minimum node %.4f eV on the triple %s;  curvature %12.4f per eV^2  -> sigma %.8f;  '
          'the parabola`s vertex %+.6f eV' % (sums[i], triple, curv, sig_q, vertex))
    print('    the mesh here: %s below, %s above'
          % (rec['spacing_below'], rec['spacing_above']))
    g('Ⓜ⓵ as registered: the calibrated column is re-read with the four new nodes, on the live '
      'operator and the FOURPI-halved model the crossing is read on, and `Σ_min` and the TWO-SIDED '
      'curvature are taken from the enriched set with its own spacing stated',
      len(sums) == len(landed) + len(ADDED) and all(a in sums for a in ADDED)
      and np.isfinite(curv),
      'minimum %.4f eV, curvature %.4f per eV^2, mesh %s / %s'
      % (sums[i], curv, rec['spacing_below'], rec['spacing_above']))

    moved = abs(sums[i] - 0.06) > 1e-12
    state = ('⒜ above 0.075' if sums[i] > 0.075 else
             '⒝ below 0.030' if sums[i] < 0.030 else 'inside [0.030, 0.075] as registered')
    rec['registered_state'] = state
    rec['minimum_moved'] = bool(moved)
    rec['dipped'] = bool(out['dips'])
    g('Ⓜ⓶ WEAK, as registered -- I expected the minimum to move DOWN but stay inside `[0.030, '
      '0.075]`.  Measured: it sits at `%.4f` eV (%s), and the profile %s'
      % (sums[i], state, 'DIPS -- more than one local minimum, so `Σ_min` is not a single number '
         'this revision may quote' if out['dips'] else 'has no dip above its minimum'),
      not out['dips'], 'min %.4f eV; dips %s' % (sums[i], out['dips'] or 'none'))

    ri = loc72['rows']['instrument']
    coarse_curv = float(ri['curvature'])
    coarse_sig = float(ri['sigma_from_curvature'])
    fisher_sig = float(loc72['sigma']['instrument'])
    rec['against'] = dict(coarse_curvature=coarse_curv, coarse_sigma=coarse_sig,
                          halved_fisher_sigma=fisher_sig,
                          ratio_to_coarse=float(sig_q / coarse_sig),
                          ratio_to_fisher=float(sig_q / fisher_sig))
    print('\n  Ⓜ⓷  AGAINST THE TWO ESTIMATES ALREADY OF RECORD')
    print('  ' + '-' * 102)
    print('    enriched sigma %.8f   coarse three-point %.8f (x%.4f)   halved Fisher %.8f (x%.4f)'
          % (sig_q, coarse_sig, sig_q / coarse_sig, fisher_sig, sig_q / fisher_sig))
    g('Ⓜ⓷ as registered: the curvature at the located minimum is reported beside BOTH estimates of '
      'record -- `r7972`s coarse three-point `%.4f` per eV² (`σ %.8f`) and the FOURPI-halved '
      'Fisher`s `%.8f` -- and the comparison is stated, not averaged'
      % (coarse_curv, coarse_sig, fisher_sig), np.isfinite(sig_q),
      'enriched/coarse %.4f, enriched/Fisher %.4f' % (sig_q / coarse_sig, sig_q / fisher_sig))

    print('\n  ⛭ the envelope took %.1f s against the registered %.0f s' % (secs, BUDGET_S))
    g('Ⓑ⓶ the one enriched run finished inside its registered budget, so nothing is reported as '
      'NOT COMPLETED and no long job is re-run', secs <= BUDGET_S,
      '%.1f s of %.0f' % (secs, BUDGET_S))

    rec['ran'], rec['failed'] = RAN, FAILS
    rec['seconds'] = time.time() - t0
    with io.open(os.path.join(HERE, 'locate.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed.   [%.1f s]   -> locate.json  (0 CAMB solves)'
          % (len(RAN), len(FAILS), rec['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
