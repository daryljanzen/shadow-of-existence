#!/usr/bin/env python3
"""r7972 (60) item ③ — LOCATION AGAINST WIDTH, EACH CODE ON ITS OWN PROFILE.

Order `r7971` ③: each code's `Δχ²(Σ)` on its own nodes out to its own crossing, with `Σ` at the
minimum, the curvature there, and the departure from the quadratic reported as a ratio at the
crossing.

** NOT ONE SOLVE IS SPENT HERE.  BOTH PROFILES ARE OF RECORD AND ARE READ. **
  - the instrument: `r7966`'s refined `calibrated` column with the live operator -- the one `r7968`
    made the default -- `15` nodes, minimum at `0.06`, crossing `144.05273268` meV.
  - the reference: `cc66`'s `r7957` `channel_reread['free']` -- `4` nodes on `r7939`'s sums, minimum
    at `0.0`, crossing `33.98025606` meV, re-derived there from the record's own raw per-
    (configuration, sum) files to `0.000e+00` meV.

⛭ ** BOTH ARE THE FREE COLUMN, EACH ON ITS OWN CALIBRATED RULER, AND THE LABEL IS CHECKED AND NOT
TRUSTED. **  `r7966` writes the instrument's as `free|calibrated` and `cc66` writes the reference's
as `free`; nothing is held in either.  *Three other columns of each hold a parameter and are not
read here -- a crossing with `n_s` held is a crossing of a different function.*

⌗ `Δχ²` is referenced in both to the profile minimum over `Σ ≥ 0`, which is `r7903`'s ruling and is
the rule both records already carry.  ⛔ *And the two node grids are NOT alike: `15` nodes with a
`0.01` mesh through the crossing on the instrument, `4` nodes with a `0.02` mesh on the reference.
Every reference curvature below is a three-point estimate on `0 / 0.03 / 0.05` and is reported as
one, not as a converged second derivative.*

⛭⛭ ** AND THIS ITEM FOUND A CONVENTION DEFECT IN ITEM ② WHICH IT CORRECTS. **  The instrument's
profile curvature says `σ ≈ 0.0495` eV where item ②'s Fisher block said `0.0180` -- a factor of
`2.75` for the same code at the same point, which is not a thing a converged Fisher and a converged
profile may differ by.  The cause is in the profile's own source: `r7884`'s `limits_nuhier`,
`r7956`'s fixed point and `r7966`'s refined columns -- **every module that produces a CROSSING** --
wrap `amp_cmb` in `/ 2.0`, *"the FOURPI halving, as `r7862` ran it"* in `r7890`'s words, and
`r7924`'s Fisher block does NOT.  Re-taken with the halving on, the instrument's width is
`0.05133056` eV, which lands on its own profile curvature to `3.7` per cent and puts `Σmin + 1.645σ`
at `144.43` meV against the crossing of record `144.05`.  ⇒ **The width used below is the one taken
on the model the crossing is actually read on**, and item ②'s unhalved `0.0180` is reported beside it
as what it is: a width for a different model.

⌗ THE RUN ORDER, because the two modules read each other's records:
    python3 location.py                                   # the curvatures
    python3 fisher_live.py --halved --out fisher_halved.json
    python3 location.py                                   # again, now on the halved width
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
R7966 = glob.glob(os.path.join(BW, 'r7966_cc66_*')) or glob.glob(os.path.join(BW, 'r7966_60_*'))
R7966 = R7966[0]
R7957C = glob.glob(os.path.join(BW, 'r7957_cc66_*'))[0]
R7939C = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
R7923C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]

DCHI2 = 2.71                     #: the one-sided `95` per cent threshold both records read
Z95 = 1.6448536269514722
#: item ②'s own figures, read from this revision's own record rather than retyped
FISHER = os.path.join(HERE, 'fisher_live.json')
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def three_point(xs, ys):
    """the parabola through three points, returned as (curvature, vertex, gradient at xs[0])

    ⛔ Not a finite-difference formula on a uniform mesh: NEITHER grid is uniform here (the
    instrument's minimum sits between a `0.03` and a `0.04` gap, the reference's between `0.03` and
    `0.02`), and a uniform-mesh second difference on an uneven mesh is wrong at first order in the
    mesh ratio.  `polyfit` on the three points is exact for a parabola and does not care.
    """
    c2, c1, _c0 = np.polyfit(np.asarray(xs, float), np.asarray(ys, float), 2)
    curv = float(2.0 * c2)                       # d²(Δχ²)/dΣ²
    vertex = float(-c1 / (2.0 * c2))
    grad0 = float(2.0 * c2 * xs[0] + c1)         # the slope at the lowest of the three
    return curv, vertex, grad0


def quad_crossing(coef, floor):
    """where the fitted parabola reaches `floor` IN THE PROFILE'S OWN `Δχ²`, upper branch

    ⛔ NOT `vertex + sqrt(2 floor / curvature)`: that measures `floor` above the parabola's OWN
    vertex, and for a profile whose minimum is pinned at a physical boundary the vertex is not where
    the reading starts.  The reference's vertex sits BELOW zero, so `Δχ²` is already partway up the
    parabola at `Σ = 0` and the upcrossing is nearer than a vertex-referenced formula says.
    """
    c2, c1, c0 = [float(v) for v in coef]
    disc = c1 * c1 - 4.0 * c2 * (c0 - floor)
    if disc < 0.0 or c2 <= 0.0:
        return float('nan')
    return float((-c1 + np.sqrt(disc)) / (2.0 * c2))


def counterfactual_interior(curv, floor):
    """the rise an INTERIOR minimum of this curvature would need -- the boundary's counterfactual"""
    return float(np.sqrt(2.0 * floor / curv))


def read_curve():
    ref = json.load(io.open(os.path.join(R7966, 'refine.json'), encoding='utf-8'))
    inst = ref['refined']['calibrated']
    cc = json.load(io.open(os.path.join(R7957C, 'held_and_blocks.json'), encoding='utf-8'))
    free = cc['channel_reread']['free']
    ch = json.load(io.open(os.path.join(R7939C, 'channel_test.json'), encoding='utf-8'))
    return (dict(who='instrument', sums=[float(v) for v in inst['sums']],
                 delta=[float(v) for v in inst['delta']], min_at=float(inst['min_at']),
                 crossing=float(inst['crossing_meV']),
                 read_from='r7966 refine.json refined[calibrated] (live operator, r7968 default)'),
            dict(who='reference', sums=[float(v) for v in ch['sums']],
                 delta=[float(v) for v in free['delta']], min_at=float(free['min_at']),
                 crossing=float(free['crossing_meV']),
                 read_from='cc66 r7957 held_and_blocks.json channel_reread[free]'),
            cc)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    fis = json.load(io.open(FISHER, encoding='utf-8'))
    HAL = os.path.join(HERE, 'fisher_halved.json')
    hal = json.load(io.open(HAL, encoding='utf-8')) if os.path.isfile(HAL) else None
    #: ⛭ the instrument`s width ON THE MODEL ITS CROSSING IS READ ON, with the unhalved one kept
    #:   beside it and labelled.  ⛔ The reference`s width is `cc66`s and is NOT re-taken here: the
    #:   halving is `model6`s own FOURPI convention and there is no warrant to apply it to another
    #:   code -- whether `cc66`s reference Fisher and its reference crossing share one amplitude
    #:   convention is a question for that seat and is routed, not assumed.
    sig = dict(instrument=(float(hal['sigma_marginalised']) if hal
                           else float(fis['sigma_marginalised'])),
               reference=float(fis['reference']['sigma_marg_step']))
    rec = dict(revision='r7972', node=60, item=3, dchi2=DCHI2, sigma=sig,
               instrument_width_is=('the FOURPI-halved block, the model the crossing is read on'
                                    if hal else 'THE UNHALVED BLOCK -- fisher_halved.json absent'),
               instrument_sigma_unhalved=float(fis['sigma_marginalised']),
               reference_sigma_profile=float(fis['reference']['sigma_profile']))
    inst, refc, cc = read_curve()

    # ── Ⓟ⓿ the provenance, and the two labels checked ────────────────────────────────────────────
    print('\n  Ⓟ⓿  THE TWO CURVES, AND WHERE EACH COMES FROM')
    print('  ' + '-' * 102)
    for c in (inst, refc):
        print('    %-11s %2d nodes %s' % (c['who'], len(c['sums']), c['sums']))
        print('                Dchi2  %s' % ['%.4f' % v for v in c['delta']])
        print('                min at %.3f eV   crossing %.8f meV   <- %s'
              % (c['min_at'], c['crossing'], c['read_from']))
    same_len = all(len(c['sums']) == len(c['delta']) for c in (inst, refc))
    brack = cc['read_above_node']
    g('Ⓟ⓿ both curves are the FREE column of their own record ON THE CALIBRATED RULER -- the label '
      'is checked and not trusted: `r7966` writes `free` for both `calibrated` and `minimised` and '
      'the two differ by the RULER, the calibrated one attaching this instrument`s own drag epoch; '
      '`cc66`s `33.9803` supersedes its published `30.5579`, which is its `rd_camb` calibrated '
      'reading interpolated across the wide `0`-`0.05` gap.  Nothing is held in either, each `Δχ²` '
      'is referenced to its own minimum over `Σ ≥ 0`, and the reference`s own re-derivation arm '
      'says all four of its readings are upcrossings out of the SAME minimum node in the SAME '
      '`0.03`-`0.05` segment',
      same_len and bool(brack['all_min_at_zero']) and bool(brack['in_0p03_0p05_segment']['free']),
      'instrument %d nodes, reference %d nodes; reference all_min_at_zero %s'
      % (len(inst['sums']), len(refc['sums']), brack['all_min_at_zero']))

    # ── Ⓟ⓵ the minimum, the curvature there, and the departure from the parabola ─────────────────
    print('\n  Ⓟ⓵  THE MINIMUM, THE CURVATURE THERE, AND THE DEPARTURE FROM THE PARABOLA')
    print('  ' + '-' * 102)
    rows = {}
    for c in (inst, refc):
        ss, dd = c['sums'], c['delta']
        i = int(np.argmin(dd))
        j = 0 if i == 0 else i - 1                       # a one-sided triple at a boundary minimum
        xs, ys = ss[j:j + 3], dd[j:j + 3]
        curv, vertex, grad = three_point(xs, ys)
        coef = np.polyfit(np.asarray(xs, float), np.asarray(ys, float), 2)
        xq = quad_crossing(coef, DCHI2)
        at_cross = float(np.polyval(coef, c['crossing'] / 1000.0))
        rows[c['who']] = dict(
            min_at_eV=float(ss[i]), triple=[float(v) for v in xs],
            curvature=curv, vertex_eV=vertex, gradient_at_lowest=grad,
            sigma_from_curvature=float(np.sqrt(2.0 / curv)) if curv > 0 else float('nan'),
            parabola_crossing_meV=1000.0 * xq, crossing_meV=c['crossing'],
            crossing_over_parabola=float(c['crossing'] / (1000.0 * xq)),
            parabola_dchi2_at_the_crossing=at_cross,
            departure_ratio=float(DCHI2 / at_cross) if at_cross > 0 else float('inf'),
            dchi2_already_spent_at_the_minimum=float(
                0.5 * curv * (float(ss[i]) - vertex) ** 2),
            interior_counterfactual_meV=1000.0 * counterfactual_interior(curv, DCHI2),
            rise_meV=float(c['crossing'] - 1000.0 * ss[i]),
            gaussian_rise_meV=float(1000.0 * Z95 * sig[c['who']]))
        r = rows[c['who']]
        print('    %-11s min at %.3f eV on the triple %s' % (c['who'], r['min_at_eV'], r['triple']))
        print('                curvature %12.4f per eV^2  -> sigma %.8f eV   vertex %+.6f eV   '
              'slope at %.2f eV %+10.4f per eV'
              % (r['curvature'], r['sigma_from_curvature'], r['vertex_eV'], xs[0],
                 r['gradient_at_lowest']))
        print('                the fitted parabola reaches %.2f at %7.2f meV and the profile '
              'crosses at %7.2f meV (%.4fx); the parabola reads %.4f where the profile reads %.2f '
              '(departure %.4fx)'
              % (DCHI2, r['parabola_crossing_meV'], r['crossing_meV'],
                 r['crossing_over_parabola'], r['parabola_dchi2_at_the_crossing'], DCHI2,
                 r['departure_ratio']))
        print('                an INTERIOR minimum of this curvature would need %7.2f meV of rise; '
              'this one has %7.2f, and %.4f of the %.2f is already spent at the minimum node'
              % (r['interior_counterfactual_meV'], r['rise_meV'],
                 r['dchi2_already_spent_at_the_minimum'], DCHI2))
    rec['rows'] = rows
    g('Ⓟ⓵ as registered: each code`s `Δχ²` on its OWN nodes out to its own crossing, `Σ` at the '
      'minimum, the curvature there from the three nodes that straddle it, and the departure from '
      'the local parabola reported as a ratio AT the crossing',
      all(np.isfinite(r['curvature']) and r['curvature'] > 0 for r in rows.values()),
      '; '.join('%s min %.3f eV, curvature %.1f, departure %.4fx in `Δχ²` and %.4fx in location'
                % (k, rows[k]['min_at_eV'], rows[k]['curvature'], rows[k]['departure_ratio'],
                   rows[k]['crossing_over_parabola']) for k in rows))
    ri, rr = rows['instrument'], rows['reference']
    #: ⛭ WHICH RATIO.  `Ⓟ⓵` registered "the departure from the quadratic as a ratio at the
    #:   crossing" and there are two of them: the `Δχ²` the parabola reads where the profile reads
    #:   `2.71`, and the `Σ` the parabola crosses at against where the profile crosses.  Both are
    #:   printed above; THE LOCATION RATIO IS THE ONE THE LIMIT IS MADE OF, because a limit is a
    #:   place and not a height, and the `Δχ²` ratio inflates it by the local slope -- the
    #:   instrument reads `0.8950` in height and `1.0333` in place, the same departure twice.
    g('Ⓟ⓵ᵇ and NEITHER limit is a nonlinearity: each profile crosses within `5` per cent of where '
      'its own local parabola does -- instrument `%.4fx`, reference `%.4fx` -- so what separates '
      'them is where each parabola SITS and not a departure from one'
      % (ri['crossing_over_parabola'], rr['crossing_over_parabola']),
      all(abs(rows[k]['crossing_over_parabola'] - 1.0) < 0.05 for k in rows),
      'instrument %.2f meV against the parabola`s %.2f; reference %.2f against %.2f'
      % (ri['crossing_meV'], ri['parabola_crossing_meV'], rr['crossing_meV'],
         rr['parabola_crossing_meV']))
    g('Ⓟ⓵ᵃ ⛭⛭ FISHER AGAINST PROFILE, EACH ON ITS OWN SIDE, AND THE INSTRUMENT`S AGREE ONLY ON THE '
      'MODEL THE CROSSING IS READ ON: the halved block`s `%.8f` against the profile curvature`s '
      '`%.8f` is `%.4f`, where item ②`s unhalved `%.8f` is `%.4f` of it.  On the reference side '
      '`cc66`s own two readings already agree -- Fisher `%.8f` against its local profile `%.8f`, a '
      'ratio of `%.4f`'
      % (sig['instrument'], ri['sigma_from_curvature'],
         sig['instrument'] / ri['sigma_from_curvature'], rec['instrument_sigma_unhalved'],
         rec['instrument_sigma_unhalved'] / ri['sigma_from_curvature'],
         sig['reference'], rec['reference_sigma_profile'],
         sig['reference'] / rec['reference_sigma_profile']),
      (hal is not None) and abs(sig['instrument'] / ri['sigma_from_curvature'] - 1.0) < 0.25
      and abs(sig['reference'] / rec['reference_sigma_profile'] - 1.0) < 0.10,
      'instrument halved/profile %.4f, unhalved/profile %.4f; reference Fisher/profile %.4f'
      % (sig['instrument'] / ri['sigma_from_curvature'],
         rec['instrument_sigma_unhalved'] / ri['sigma_from_curvature'],
         sig['reference'] / rec['reference_sigma_profile']))

    # ── Ⓟ⓶ the decomposition: location, boundary, width, nonlinearity ────────────────────────────
    print('\n  Ⓟ⓶  THE GAP BETWEEN THE TWO CROSSINGS, DECOMPOSED EXACTLY')
    print('  ' + '-' * 102)
    gap = ri['crossing_meV'] - rr['crossing_meV']
    loc = 1000.0 * (ri['min_at_eV'] - rr['min_at_eV'])
    wid = ri['gaussian_rise_meV'] - rr['gaussian_rise_meV']
    bnd = rr['gaussian_rise_meV'] - rr['rise_meV']
    nln = ri['rise_meV'] - ri['gaussian_rise_meV']
    closes = abs((loc + wid + bnd + nln) - gap)
    rec['decomposition'] = dict(location_meV=loc, width_meV=wid, boundary_meV=bnd,
                                nonlinearity_meV=nln, gap_meV=gap, residual_meV=closes)
    print('    crossing_instrument - crossing_reference = %+8.2f meV' % gap)
    print('      LOCATION       each minimum`s own node                     %+8.2f meV   (%.3f eV '
          'against %.3f eV)' % (loc, ri['min_at_eV'], rr['min_at_eV']))
    print('      BOUNDARY       the reference`s rise is short of `1.645 s`  %+8.2f meV   (%.2f of '
          'rise against %.2f)' % (bnd, rr['rise_meV'], rr['gaussian_rise_meV']))
    print('      WIDTH          `1.645 s`, both on their own model          %+8.2f meV   (%.2f '
          'against %.2f meV)' % (wid, ri['gaussian_rise_meV'], rr['gaussian_rise_meV']))
    print('      NONLINEARITY   what the instrument`s rise has beyond it    %+8.2f meV   (%.2f of '
          'rise against %.2f)' % (nln, ri['rise_meV'], ri['gaussian_rise_meV']))
    print('      closes to %.3e meV' % closes)
    g('Ⓟ⓶ as registered, and ⒜ HOLDS once the width is taken on the model the crossing is read on: '
      'LOCATION carries `%+.2f` meV of the `%+.2f` meV gap and WIDTH `%+.2f`, a factor of `%.1f` '
      'apart, so location carries more of the gap than width does'
      % (loc, gap, wid, abs(loc / wid) if wid else float('inf')),
      closes < 1e-6 and abs(loc) > abs(wid),
      'location %+.2f, boundary %+.2f, width %+.2f, nonlinearity %+.2f, sum %+.2f against the gap '
      '%+.2f' % (loc, bnd, wid, nln, loc + bnd + wid + nln, gap))
    g('Ⓟ⓶ᵃ ⛔ AND MY ENUMERATION WAS STILL INCOMPLETE: the SECOND largest term is one I did not put '
      'in it -- the reference`s minimum is pinned at the physical boundary with its vertex below '
      'zero, which spends `%.4f` of the `%.2f` before `Σ` starts and shortens its rise by `%+.2f` '
      'meV.  ⒜ holds on the two terms I registered, but `%.0f` per cent of the gap sits in a term '
      'the enumeration did not name'
      % (rr['dchi2_already_spent_at_the_minimum'], DCHI2, bnd, 100 * abs(bnd) / abs(gap)),
      abs(bnd) > abs(wid) and abs(bnd) < abs(loc),
      'boundary %+.2f meV is %.1f per cent of the gap, above width`s %.1f per cent and below '
      'location`s %.1f' % (bnd, 100 * abs(bnd) / abs(gap), 100 * abs(wid) / abs(gap),
                           100 * abs(loc) / abs(gap)))

    # ── Ⓟ⓷ the physical boundary ─────────────────────────────────────────────────────────────────
    print('\n  Ⓟ⓷  THE PHYSICAL BOUNDARY')
    print('  ' + '-' * 102)
    below = {k: bool(rows[k]['vertex_eV'] < 0.0) for k in rows}
    at_zero = {k: bool(rows[k]['min_at_eV'] <= 0.0) for k in rows}
    rec['boundary'] = dict(vertex_below_zero=below, minimum_node_at_zero=at_zero,
                           reference_slope_at_zero=rr['gradient_at_lowest'])
    for k in rows:
        print('    %-11s minimum node %.3f eV   local parabola`s vertex %+.6f eV   %s'
              % (k, rows[k]['min_at_eV'], rows[k]['vertex_eV'],
                 'BELOW ZERO -- read from the boundary' if below[k] else 'interior'))
    g('Ⓟ⓷ as registered, and it bites on ONE side only: the reference`s minimum node IS `Σ = 0`, '
      'its `Δχ²` rises from there with slope `%+.2f` per eV, and its own local parabola puts the '
      'unconstrained vertex at `%+.6f` eV -- BELOW ZERO, outside the physical region -- so its '
      'limit is an upcrossing read FROM THE PHYSICAL BOUNDARY and not from a minimum the fit '
      'found, and it is said in those terms.  The instrument`s minimum is interior at `%.3f` eV '
      'and nothing there is read from a boundary.  ⌗ *The mechanism is an OFFSET and not a '
      'nonlinearity: the reference`s profile is its own parabola to `%.1f` per cent at the '
      'crossing, but it starts `%.4f` of the `%.2f` up that parabola, so the remaining climb costs '
      '`%.2f` meV where an interior minimum of the same curvature would have cost `%.2f`.*'
      % (rr['gradient_at_lowest'], rr['vertex_eV'], ri['min_at_eV'],
         100 * abs(rr['departure_ratio'] - 1.0), rr['dchi2_already_spent_at_the_minimum'], DCHI2,
         rr['rise_meV'], rr['interior_counterfactual_meV']),
      at_zero['reference'] and below['reference'] and not below['instrument']
      and rr['gradient_at_lowest'] > 0.0,
      'reference vertex %+.6f eV, slope at zero %+.2f per eV, rise %.2f against an interior %.2f; '
      'instrument minimum %.3f eV, vertex %+.6f eV'
      % (rr['vertex_eV'], rr['gradient_at_lowest'], rr['rise_meV'],
         rr['interior_counterfactual_meV'], ri['min_at_eV'], ri['vertex_eV']))

    rec['ran'], rec['failed'] = RAN, FAILS
    rec['seconds'] = time.time() - t0
    with io.open(os.path.join(HERE, 'location.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed.   [%.1f s]   -> location.json  (0 CAMB solves)'
          % (len(RAN), len(FAILS), rec['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
