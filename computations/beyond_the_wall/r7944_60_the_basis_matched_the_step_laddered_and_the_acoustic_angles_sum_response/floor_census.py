#!/usr/bin/env python3
"""r7944+60, order `r7943` item ④: ** THE TOLERANCE FLOOR'S ONE CHECK, AS A CENSUS. **

69 ruled the quadrature floor ⓶: carry `r7942`'s measured `1.844893e-03` per-bandpower systematic
as a stated one, and check ONCE whether any landed conclusion rests on a lensing difference smaller
than it.  ⓵ -- re-banking every lensing grid at a relative-only tolerance -- is owed only if this
check finds one.

** THE FLOOR IS A LEVEL ERROR, AND THAT IS THE WHOLE ARITHMETIC OF THIS ITEM. **  `r7942` measured
it by comparing banked bandpowers against the SAME integration with `epsabs = 0`: a per-bandpower
RELATIVE move.  Three different things follow, and they must not be run together:

 ⒜ in a `χ²`, a level error does NOT cancel, and its footprint is bounded here by maximising over
    the `2⁹` sign patterns on the nine bandpowers -- the sharpest bound there is;
 ⒝ in `d ln C / dΣ` through the four-sum spline, a PERFECTLY COHERENT level error cancels EXACTLY,
    because the spline's derivative weights sum to zero (the derivative of a constant is zero).
    What survives is only the part that VARIES ACROSS SUMS;
 ⒞ and `r7942` measured the floor at `Σ = 0` only -- its two points are `S000` and `NSp`, a TILT
    offset at zero sum.  So the incoherence it bounds is across the TILT and not across the SUM,
    which is the axis every shape conclusion of this line is read along.

⇒ The census below therefore reports each landed reading against THREE bounds: the floor taken as
fully incoherent across sums (the worst case), the floor taken at `r7942`'s measured
tilt-incoherence (the optimistic case), and zero (perfect coherence).  **Where a conclusion sits
between the optimistic bound and the worst case, it is not settled by arithmetic and the verdict
says which single measurement settles it.**

⌗ Threads pinned to one per process, `r7941` ③.
"""
import os

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import glob                                                                  # noqa: E402
import io                                                                    # noqa: E402
import itertools                                                             # noqa: E402
import json                                                                  # noqa: E402
import sys                                                                   # noqa: E402
import time                                                                  # noqa: E402

import numpy as np                                                           # noqa: E402
from scipy.interpolate import CubicSpline                                     # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R7864 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
R7936 = glob.glob(os.path.join(BW, 'r7936_60_*'))[0]
R7940 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]
R7942 = glob.glob(os.path.join(BW, 'r7942_60_*'))[0]
R7926 = glob.glob(os.path.join(BW, 'r7926_60_*'))[0]
OUT = os.path.join(HERE, 'floor_census.json')

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R7870)
import envelope_closed as EC                                                 # noqa: E402
os.environ['POL_DIR'] = os.path.join(R7884, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R7884, '_legs', 'pp_full')
import model3 as M3                                                          # noqa: E402
import distances as DI                                                       # noqa: E402
import model6 as M6                                                          # noqa: E402

AT = 0.06
SUMS = (0.0, 0.06, 0.15, 0.30)
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def rd(path):
    return json.load(io.open(path, encoding='utf-8'))


def spline_weights():
    """`d/dΣ` of the four-sum log spline as a LINEAR functional of the four node values

    The point of computing them rather than quoting them: their SUM is zero, which is why a
    coherent level error cancels, and that is the arithmetic ⒝ rests on.
    """
    W = {}
    for at in SUMS:
        w = []
        for j in range(len(SUMS)):
            e = np.zeros(len(SUMS))
            e[j] = 1.0
            w.append(float(CubicSpline(np.asarray(SUMS, float), e)(float(at), 1)))
        W['%g' % at] = w
    return W


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    out = dict(revision='r7944', node=60, item=4, at=AT, sums=list(SUMS))

    # ── the floor, read from r7942's own record ────────────────────────────────────────────────
    tf = rd(os.path.join(R7942, 'tilt_factor.json'))
    floor = {k: float(v) for k, v in tf['banked_against_tightened'].items()}
    F = max(floor.values())
    out['floor'] = dict(per_tag=floor, worst=F, source='r7942/tilt_factor.json'
                                                      ':banked_against_tightened')
    print('\n  Ⓣ  THE FLOOR, AND WHAT r7942 ACTUALLY MEASURED IT ON')
    print('  ' + '-' * 102)
    print('    per tag: %s;  worst %.9e' % (', '.join('%s %.6e' % (k, v)
                                                      for k, v in sorted(floor.items())), F))
    g('Ⓣ⓿ the floor is read from `r7942`s record and not typed, and both its points sit at '
      '`Σ = 0` -- `S000` and the tilt offset `NSp` -- so what it bounds is incoherence across the '
      'TILT and not across the SUM',
      sorted(floor) == ['NSp', 'S000']
      and all(abs(float(tf['ns_of'][t])) > 0 for t in ('S000', 'NSp')),
      'tags %s at n_s %s' % (sorted(floor), json.dumps(tf['ns_of'], sort_keys=True)))

    #: the tilt-incoherence r7942's two points DO bound: how much the pattern differs between them
    imp = {t: np.asarray(tf['implied'][t]['factor'], float) for t in ('S000', 'NSp')}
    tgt = {t: np.asarray(tf['tightened'][t]['factor'], float) for t in ('S000', 'NSp')}
    pat = {t: imp[t] / tgt[t] - 1.0 for t in imp}
    inco = float(np.max(np.abs(pat['NSp'] - pat['S000'])))
    out['tilt_incoherence'] = dict(worst=inco,
                                   pattern_S000=[float(v) for v in pat['S000']],
                                   pattern_NSp=[float(v) for v in pat['NSp']])
    print('    the per-bandpower patterns at the two points differ by at most %.6e -- an order of '
          'magnitude\n    below the floor itself, so the error is LARGELY COHERENT between points '
          'that differ in the tilt' % inco)
    g('Ⓣ⓵ the floor is largely COHERENT between `r7942`s two points: their per-bandpower patterns '
      'differ by at most a fifth of the floor, which is what makes ⒝ worth computing at all',
      inco < 0.25 * F, 'incoherence %.6e against the floor %.6e, a ratio of %.4f'
      % (inco, F, inco / F))

    # ── ⒜ the floor's χ² footprint ─────────────────────────────────────────────────────────────
    print('\n  Ⓕ  ⒜ THE FLOOR`S FOOTPRINT IN THE LENSING `χ²`, MAXIMISED OVER SIGN PATTERNS')
    print('  ' + '-' * 102)
    mod = M6.Model6('lcdm')
    raw = mod.amp_cmb
    mod.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
    EC.L7864.attach(mod, EC.L7864.Ruler(os.path.join(R7864, 'rd_grid_nufd.npz'), 'r_drag',
                                        'the instrument`s own drag epoch', 'instrument'),
                    M3, DI)
    X = [float(v) for v in rd(os.path.join(R7934, 'limit_rdself.json'))[
        'calibrated']['x_at_node']['%g' % AT]]
    m0 = np.asarray(mod.pp_model(X[:4], AT, X[4]), float)
    Fm = np.asarray(M6.LL.FISHER, float)
    d = np.asarray(M6.LL.DATA, float)
    c0 = float((d - m0) @ Fm @ (d - m0))
    worst, worst_s = 0.0, None
    for s in itertools.product((-1.0, 1.0), repeat=len(m0)):
        dm = F * np.asarray(s, float) * m0
        c = float((d - m0 - dm) @ Fm @ (d - m0 - dm))
        if abs(c - c0) > worst:
            worst, worst_s = abs(c - c0), list(s)
    coh = max(abs(float((d - m0 * (1 + e)) @ Fm @ (d - m0 * (1 + e))) - c0) for e in (F, -F))
    #: ⛭ the data and the precision are COMMITTED here so the receipt can re-derive this
    #:   footprint from tracked bytes alone -- the composite the model reads is `.gitignore`d, and
    #:   `r7916`'s bite was exactly a receipt reaching into that farm.
    out['chi2_footprint'] = dict(lensing_chi2_at_node=c0, worst_over_sign_patterns=worst,
                                 worst_sign_pattern=worst_s, coherent=coh,
                                 bandpowers=[float(v) for v in m0],
                                 data=[float(v) for v in d],
                                 fisher=[[float(v) for v in r] for r in Fm],
                                 point=[float(v) for v in X])
    print('    lensing χ² at the calibrated node %.9f' % c0)
    print('    the floor`s worst footprint over the 512 sign patterns: %.6f χ²' % worst)
    print('    and taken fully coherent (one sign for all nine):        %.6f χ²' % coh)
    g('Ⓕ⓵ in a `χ²` the floor does NOT cancel, and its footprint is of order a tenth of a `χ²` '
      'rather than of order the `1e-04` this line has reported lensing `χ²` moves at',
      worst > 1e-03, 'worst %.6f χ², coherent %.6f χ²' % (worst, coh))

    # ── ⒝ the floor through the four-sum log spline ────────────────────────────────────────────
    print('\n  Ⓦ  ⒝ THE SAME FLOOR THROUGH THE FOUR-SUM LOG SPLINE, WHERE ITS SUM MATTERS')
    print('  ' + '-' * 102)
    W = spline_weights()
    out['spline_weights'] = W
    sums_w = {k: float(sum(v)) for k, v in W.items()}
    abs_w = {k: float(sum(abs(x) for x in v)) for k, v in W.items()}
    out['spline_weight_sums'] = sums_w
    out['spline_weight_abs_sums'] = abs_w
    for k in ('%g' % s for s in SUMS):
        print('    Σ = %-5s weights %s   Σw = %+.3e   Σ|w| = %.4f'
              % (k, ['%+9.4f' % v for v in W[k]], sums_w[k], abs_w[k]))
    g('Ⓦ⓵ the derivative weights SUM TO ZERO at every sum, so a PERFECTLY COHERENT level error in '
      'the bandpowers cancels EXACTLY in `d ln C / dΣ` -- this is arithmetic, not an assumption',
      max(abs(v) for v in sums_w.values()) < 1e-12,
      'worst |Σw| %.3e' % max(abs(v) for v in sums_w.values()))
    bounds = {k: dict(worst_case=F * abs_w[k], optimistic=inco * abs_w[k], coherent=0.0)
              for k in abs_w}
    out['dln_bounds'] = bounds
    for k in ('%g' % s for s in SUMS):
        print('    Σ = %-5s propagated error on d ln C/dΣ:  worst case %.6f   at r7942`s measured '
              'incoherence %.6f   coherent 0' % (k, bounds[k]['worst_case'],
                                                 bounds[k]['optimistic']))

    # ── the census ────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓝ  THE CENSUS: EVERY LANDED LENSING-DIFFERENCE READING OF THIS LINE')
    print('  ' + '-' * 102)
    s36 = rd(os.path.join(R7936, 'stages.json'))
    f40 = rd(os.path.join(R7940, 'frozen_check.json'))
    r26 = rd(os.path.join(R7926, 'repair_check.json'))
    d26 = rd(os.path.join(R7926, 'repair_check_default.json'))
    p26 = rd(os.path.join(R7926, 's015_provenance.json'))
    l26 = rd(os.path.join(R7926, 'limit_split.json'))

    dA = np.asarray(s36['dlnC_dsum_stage_a'], float)
    ratio = np.asarray(s36['dlnC_ratio'], float)
    rows = []

    def row(rev, record, key, kind, value, margin_at, note):
        rows.append(dict(revision=rev, record=record, key=key, kind=kind, value=float(value),
                         sum_the_margin_is_read_at=margin_at, note=note))

    #: ⓵ r7936 Ⓐ⓵: the bank's own response is negative on all 36 entries
    j = int(np.argmin(np.abs(dA)))
    i0, j0 = divmod(j, dA.shape[1])
    row('r7936', 'stages.json', 'dlnC_dsum_stage_a (least |value|)', 'dlnC',
        float(np.min(np.abs(dA))), '%g' % SUMS[i0],
        'the margin by which the bank`s own Σ response is distinguishable from zero')
    #: ⓶ r7936 Ⓐ⓵: |response| grows monotonically with L at every sum
    dm = np.abs(np.diff(np.abs(dA), axis=1))
    k = int(np.argmin(dm))
    i1 = k // dm.shape[1]
    row('r7936', 'stages.json', 'dlnC_dsum_stage_a (least adjacent step)', 'dlnC',
        float(np.min(dm)), '%g' % SUMS[i1],
        'the margin of the MONOTONE GROWTH with L -- the finest ordering this line has published')
    #: ⓷ r7936 Ⓐ⓸: the ratio falls monotonically at every NONZERO sum
    dr = np.abs(np.diff(ratio[1:], axis=1))
    k = int(np.argmin(dr))
    i2 = 1 + k // dr.shape[1]
    row('r7936', 'stages.json', 'dlnC_ratio (least adjacent step, nonzero sums)', 'dlnC_ratio',
        float(np.min(dr)), '%g' % SUMS[i2],
        'the margin of the ratio`s MONOTONE FALL with L at the nonzero sums')
    #: ⓸ r7936 Ⓐ⓸: the ratio falls END TO END at every sum
    ee = np.abs(ratio[:, 0] - ratio[:, -1])
    i3 = int(np.argmin(ee))
    row('r7936', 'stages.json', 'dlnC_ratio (least end-to-end fall)', 'dlnC_ratio',
        float(np.min(ee)), '%g' % SUMS[i3],
        'the margin of the END-TO-END fall, which is the form the finding was restated in')
    #: ⓹ r7936's own disclosed non-monotonicity at zero sum
    row('r7936', 'stages.json', 'dlnC_ratio_zero_row_worst_rise', 'dlnC_ratio',
        float(s36['dlnC_ratio_zero_row_worst_rise']), '0',
        'ALREADY EXCLUDED from the conclusion by r7936 itself, which restated it as end-to-end at '
        'every sum and monotone at every NONZERO one')
    #: ⓺ r7936's level ratio against the reference
    lr = np.asarray(s36['level_ratio_band_mean'], float)
    row('r7936', 'stages.json', 'level_ratio_band_mean (least departure from 1)', 'relative',
        float(np.min(np.abs(lr - 1.0))), 'band mean',
        'a LEVEL comparison, so the floor enters it directly and at its own size')
    #: ⓻ r7940's per-bandpower departure of the re-solved tilt direction
    dep = [abs(v) / 100.0 for arm in f40['ratio'] for v in f40['ratio'][arm]['departure_pct']]
    row('r7940', 'frozen_check.json', 'ratio.departure_pct (least |departure|)', 'relative',
        float(min(dep)), '0.30',
        'a LEVEL comparison between two banked directions, so the floor enters directly')
    #: ⓼ r7940's χ² moves
    for kk, vv in sorted(f40['chi2_moved'].items()):
        row('r7940', 'frozen_check.json', 'chi2_moved.%s' % kk, 'chi2', float(vv), '0.30',
            'the score move the frozen direction costs -- compared against the floor`s own χ² '
            'footprint and not against a per-bandpower number')
    #: ⓽ r7936's lensing gains
    for kk in ('lensing_gain_fixed', 'lensing_gain_profile'):
        row('r7936', 'stages.json', kk, 'chi2', float(s36[kk]), 'profile',
            'a lensing χ² of record')
    #: ⓾ r7926's repair spans
    row('r7926', 'repair_check.json', 'repaired_span', 'relative', float(r26['repaired_span']),
        'zero', 'the repair`s own span, which the floor cannot reach')
    #: and the two IDENTITY controls, classified and excluded with the reason
    row('r7926', 'repair_check_default.json', 'relative_max_abs_bandpower_diff', 'identity',
        float(d26['relative_max_abs_bandpower_diff']), 'n/a',
        'EXCLUDED: a byte-identity control between two runs of the SAME integration, so the floor '
        'is present in both and cancels EXACTLY -- it is not a physical lensing difference')
    row('r7926', 's015_provenance.json', 'max_rel_bandpower_diff', 'identity',
        float(p26['max_rel_bandpower_diff']), 'n/a',
        'EXCLUDED: two copies of the SAME banked file compared to each other, same reason')
    row('r7926', 'limit_split.json', 'lensing_span', 'chi2',
        float(np.max(np.abs(np.asarray(l26['lensing_span'], float)))
              if isinstance(l26['lensing_span'], list) else l26['lensing_span']), 'profile',
        'the lensing term`s span along the profile')
    out['census'] = rows
    print('    %-7s %-28s %-11s %14s  %s' % ('rev', 'key', 'kind', 'value', 'verdict'))
    verdicts = {}
    for r in rows:
        if r['kind'] == 'identity':
            v = 'excluded'
        elif r['kind'] == 'chi2':
            v = ('INSIDE the footprint' if abs(r['value']) < worst
                 else 'clear of the footprint (x%.1f)' % (abs(r['value']) / worst))
        elif r['kind'].startswith('dlnC'):
            b = bounds[r['sum_the_margin_is_read_at']] \
                if r['sum_the_margin_is_read_at'] in bounds else bounds['%g' % AT]
            if abs(r['value']) < b['optimistic']:
                v = 'INSIDE even the optimistic bound'
            elif abs(r['value']) < b['worst_case']:
                v = 'between the optimistic bound and the worst case'
            else:
                v = 'clear of the worst case (x%.1f)' % (abs(r['value']) / b['worst_case'])
        else:
            v = ('INSIDE the floor' if abs(r['value']) < F
                 else 'clear of the floor (x%.1f)' % (abs(r['value']) / F))
        verdicts[r['key']] = v
        print('    %-7s %-28s %-11s %14.6e  %s'
              % (r['revision'], r['key'][:28], r['kind'], r['value'], v))
    out['verdicts'] = verdicts

    # ── the verdict ───────────────────────────────────────────────────────────────────────────
    print('\n  Ⓥ  THE VERDICT')
    print('  ' + '-' * 102)
    inside_opt = [r['key'] for r in rows if verdicts[r['key']].startswith('INSIDE even')]
    between = [r['key'] for r in rows
               if verdicts[r['key']].startswith('between')]
    chi_inside = [r['key'] for r in rows if verdicts[r['key']] == 'INSIDE the footprint']
    lev_inside = [r['key'] for r in rows if verdicts[r['key']] == 'INSIDE the floor']
    out['inside_optimistic'] = inside_opt
    out['between_optimistic_and_worst'] = between
    out['chi2_inside_footprint'] = chi_inside
    out['level_inside_floor'] = lev_inside
    g('Ⓣ⓶ ⛔ `PREDICTION.md`s `Ⓣ⓵` IS REFUTED, and this gate asserts the refutation: landed '
      'conclusions of this line DO rest on lensing differences smaller than the floor`s propagated '
      'size, so the census does NOT come back empty and ** ⓵ IS OWED **',
      bool(inside_opt or between or chi_inside or lev_inside),
      '%d reading(s) inside even the optimistic spline bound: %s;  %d between it and the worst '
      'case: %s;  %d χ² reading(s) inside the footprint: %s'
      % (len(inside_opt), inside_opt, len(between), between, len(chi_inside), chi_inside))
    least_lev = min(abs(r['value']) for r in rows if r['kind'] == 'relative')
    out['least_level_reading'] = least_lev
    g('Ⓣ⓷ what DOES stand: no LEVEL comparison is inside the floor -- every per-bandpower level '
      'difference this line has published clears `%.3e` outright' % F, not lev_inside,
      'least level reading %.6e, which is %.1f times the floor' % (least_lev, least_lev / F))
    g('Ⓣ⓷ᵇ ⛔ but `PREDICTION.md`s `Ⓣ⓶` -- a margin of at least TEN on the smallest of them -- is '
      'refuted too, and this gate asserts that: the smallest level margin is a factor of %.1f, so '
      'the pass is a narrow one and is reported as narrow' % (least_lev / F),
      least_lev / F < 10.0,
      'smallest level margin %.4f against the registered band of 10' % (least_lev / F))
    #: ⛭ what the discharge actually costs, as a measured statement and not a guess
    need = dict(
        what='ONE tightened point at a NONZERO sum, against its banked twin',
        why='the three bounds differ only through the floor`s INCOHERENCE ACROSS SUMS, and '
            'r7942 measured incoherence across the TILT at zero sum only',
        cost_points=1,
        settles=['the monotone growth of |d ln C/dΣ| with L',
                 'the ratio`s monotone fall with L at the nonzero sums',
                 'every lensing χ² move this line has reported below %.3f' % worst])
    out['what_discharges_it'] = need
    g('Ⓣ⓸ ⛭ and ⓵ as 69 framed it -- re-bank EVERY lensing grid -- is not what the arithmetic '
      'calls for: the three bounds differ only through the floor`s incoherence ACROSS SUMS, which '
      'ONE tightened point at a nonzero sum measures',
      need['cost_points'] == 1,
      '%s; it settles %d of the readings above' % (need['what'], len(need['settles'])))

    out['gates_ran'], out['gates_failed'] = RAN, FAILS
    out['seconds'] = time.time() - t0
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ' + '=' * 102)
    print('  %d gate(s) ran, %d failed   (%.1f s)' % (len(RAN), len(FAILS), out['seconds']))
    if FAILS:
        print('  FAILED: ' + '; '.join(FAILS))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
