#!/usr/bin/env python3
"""r7946+60, order `r7945` item ①: ** THE FLOOR'S INCOHERENCE ACROSS SUMS, FROM TWO TIGHTENED POINTS.

69 ruled the quadrature floor ⓶ and set the one measurement that collapses `r7944`'s three bounds to
one: a tightened lensing point at `Σ = 0.06` against its banked twin, giving the floor's
INCOHERENCE ACROSS SUMS.  `r7944` ④ showed why only the incoherence matters: the four-sum log
spline's derivative weights SUM TO ZERO, so a perfectly coherent level error cancels exactly in
`d ln C / dΣ`, and what survives is only the part that varies across sums.

⚠ ** IT TAKES TWO RUNS AND NOT ONE, AND THE REASON IS A GAP IN `r7942`'s RECORD. **  The incoherence
is a comparison of two PATTERNS.  `r7942` banked only the SCALAR worst of its own
(`banked_against_tightened`), not the per-bandpower pattern, and the tightened bandpowers it would
be computed from were not banked either.  So the `Σ = 0` pattern is re-measured here beside the
`Σ = 0.06` one.  *One of the two sums has never been measured; the other was measured only as a
maximum.  That is a new measurement, not a re-run.*

** THE TIGHTENING IS `r7942`'s OWN, TAKEN OFF ITS PARSE TREE AND NOT RETYPED. **  `scipy.quad`'s
default `epsabs = 1.49e-8` is asked of an integral of order `1e-10`, so the absolute tolerance binds
and the answer is less accurate than the tolerance.  With `epsabs = 0` the relative tolerance binds.

⛔⛔ ** AND EACH POINT RUNS IN ITS OWN PROCESS, WHICH A FIRST FORM OF THIS MODULE GOT WRONG AND
   WHICH IS THE WHOLE DIFFERENCE BETWEEN A FLOOR AND AN ARTEFACT. **  *`ACOUSTIC_two_arm` builds its
   background AT IMPORT from `MNU`, so one process holds one sum's background.  `r7942` ran two
   points that both sit at `Σ = 0`, so a single process served them.  A first form of this module
   copied that shape and passed the sum only to `clpp` and to the growth -- which left the
   `Σ = 0.06` point on the MASSLESS background, with `ONU = 0` and the Fermi-Dirac treatment inert.
   It came back `1.879e-02` from its banked twin, ten times the floor at zero sum, and that figure
   was the mismatch and not the quadrature.  ⇒ One subprocess per point, with the banked point's own
   switches in its environment, and a gate that the `Σ = 0` subprocess reproduces the in-process
   number `r7942` published.*

⌗ Threads pinned to one per process.  Each point is written to the record as soon as it exists, so
a container reclaimed mid-run loses at most the point in flight.
"""
import os

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import ast                                                                   # noqa: E402
import glob                                                                  # noqa: E402
import hashlib                                                               # noqa: E402
import io                                                                    # noqa: E402
import json                                                                  # noqa: E402
import subprocess                                                            # noqa: E402
import sys                                                                   # noqa: E402
import time                                                                  # noqa: E402

import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
BANK = os.path.join(BW, 'bank')
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7936 = glob.glob(os.path.join(BW, 'r7936_60_*'))[0]
R7942 = glob.glob(os.path.join(BW, 'r7942_60_*'))[0]
R7944 = glob.glob(os.path.join(BW, 'r7944_60_*'))[0]
OUT = os.path.join(HERE, 'floor_point.json')

ABS_BANK = 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only'
A_S, K_P = 2.1e-9, 0.05
#: the two points: the sum the order names, and the zero sum its pattern is compared against
POINTS = (('S000', 0.00), ('S006', 0.06))
NS = 0.965
ETAREF = 4000.0
SUMS = (0.0, 0.06, 0.15, 0.30)
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def rj(path):
    return json.load(io.open(path, encoding='utf-8'))


def banked(tag):
    return rj(os.path.join(BANK, ABS_BANK, 'lcdm_%s.json' % tag))


def tighten_segment():
    """`r7942`'s own tightening, as the ONE assignment that makes it, off its parse tree

    ⛭ Reuse and not a copy: the segment is hashed into the record, so a drift in `r7942` shows up
      as a changed digest rather than as two implementations quietly disagreeing.
    """
    src = io.open(os.path.join(R7942, 'tilt_factor.py'), encoding='utf-8').read()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Attribute)
                and node.targets[0].attr == 'quad'
                and getattr(node.targets[0].value, 'id', None) == 'PP'):
            return ast.get_source_segment(src, node)
    raise RuntimeError('r7942/tilt_factor.py has no `PP.quad = ...` assignment')


WORKER = """
import json, os, sys
import numpy as np
sys.path.insert(0, %(r7846)r)
import phiphi as PP
import growth_kdep as GK
from scipy.integrate import quad as _quad
%(seg)s
lb, cov, wins = PP.bandpowers()
Lg = np.unique(np.concatenate([L for L, _ in wins]))
ls = np.unique(np.round(np.logspace(np.log10(max(2, Lg.min())), np.log10(Lg.max()), 36)).astype(int))
a_ref = float(PP.A.a_of_eta(%(etaref)r))
kk = np.logspace(np.log10(PP.KMIN), np.log10(PP.KMAX), 48)
PP.NS = %(ns)r
PP.PRIMNORM = %(prim)r
gr = GK.GrowthKDep(%(mnu)r, kk=kk, a_start=a_ref)
cl = PP.clpp(ls, %(mnu)r, etaref=%(etaref)r, growth=gr)
bp = [float(v) for v in PP.bin_through(ls, cl, wins)]
print("@@" + json.dumps(dict(bandpowers=bp, mnu=%(mnu)r, prim=%(prim)r,
                             A_ONU=float(PP.A.ONU), A_OCDM=float(PP.A.OCDM),
                             A_MNU=float(PP.A.MNU), f_nu=float(gr.f_nu))))
"""


def run_point(seg, tag, mnu, prim, switches):
    """ONE tightened run, in its OWN process, with the banked point`s own switches

    ⛔ The subprocess is not tidiness: `ACOUSTIC_two_arm` reads `MNU` at import, so the sum has to
    be in the ENVIRONMENT and not only in the call.  The worker reports the background`s own
    `ONU`, `OCDM` and `MNU` back, and the caller gates them against the sum it asked for.
    """
    env = dict(os.environ)
    env.update(NOPROJ='1', NK='4', ETAREF=repr(ETAREF), BVEL='1', NUFD='1')
    env.update({k: str(v) for k, v in switches.items()})
    env['MNU'] = repr(float(mnu))
    code = WORKER % dict(r7846=R7846, seg=seg, etaref=ETAREF, ns=float(switches.get('NS', NS)),
                         prim=bool(prim), mnu=float(mnu))
    p = subprocess.run([sys.executable, '-c', code], cwd=R7846, env=env,
                       capture_output=True, text=True, timeout=7200)
    if p.returncode != 0:
        raise RuntimeError('run_point(%r, %r): %s' % (tag, prim, p.stderr[-3000:]))
    return json.loads([l for l in p.stdout.splitlines() if l.startswith('@@')][-1][2:])


def main():
    t0all = time.time()
    print(__doc__)
    print('=' * 104)
    out = dict(revision='r7946', node=60, item=1, abs_bank=ABS_BANK,
               points=[list(p) for p in POINTS], sums=list(SUMS))

    seg = tighten_segment()
    out['tightening'] = dict(source='r7942/tilt_factor.py', segment=seg,
                             sha256_16=hashlib.sha256(seg.encode('utf-8')).hexdigest()[:16])
    print('\n  Ⓡ  THE TIGHTENING, TAKEN OFF `r7942`s PARSE TREE')
    print('  ' + '-' * 102)
    print('    %s' % ' '.join(seg.split()))
    g('Ⓡ⓵ the tightening is `r7942`s own `PP.quad` assignment, taken off its source and executed '
      'here, and it removes the ABSOLUTE tolerance while setting a relative one',
      'epsabs=0.0' in seg.replace(' ', '') and 'epsrel' in seg,
      'digest %s' % out['tightening']['sha256_16'])

    # ── the two tightened runs ────────────────────────────────────────────────────────────────
    print('\n  Ⓣ  THE TWO TIGHTENED RUNS, AT THE BANKED POINTS` OWN SWITCHES')
    print('  ' + '-' * 102)
    out['quad_default'] = dict(epsabs=1.49e-8, note='scipy.integrate.quad default')
    #: ⛭ RESUME: a point already in the record is NOT re-run.  Each tightened run costs about eight
    #:   minutes, this container is reclaimed when the session idles, and re-running a point whose
    #:   bytes are already banked would be re-running a long job on an unchanged tree.
    prev = {}
    if os.path.exists(OUT):
        try:
            prev = rj(OUT)
        except Exception:                                        # pragma: no cover
            prev = {}
    have = prev.get('tightened', {}) if isinstance(prev.get('tightened'), dict) else {}
    runs, patt, bg = {}, {}, dict(prev.get('backgrounds', {}))
    for tag, mnu in POINTS:
        sw = dict(banked(tag)['switches'])
        row = {}
        done = have.get(tag) or {}
        if all(k in done for k in ('abs', 'rel')) and len(done.get('abs', [])) == 9:
            for mode in ('abs', 'rel'):
                row[mode] = np.asarray(done[mode], float)
            print('    %-5s Σ = %.2f  [resumed from the record]   %.6e .. %.6e'
                  % (tag, mnu, row['abs'][0], row['abs'][-1]))
        else:
            for mode, prim in (('abs', True), ('rel', False)):
                t0 = time.time()
                r = run_point(seg, tag, mnu, prim, sw)
                row[mode] = np.asarray(r['bandpowers'], float)
                bg['%s|%s' % (tag, mode)] = {k: r[k] for k in
                                             ('A_MNU', 'A_ONU', 'A_OCDM', 'f_nu')}
                print('    %-5s Σ = %.2f  %-3s  %6.1f s   %.6e .. %.6e   (background MNU %.2f, '
                      'Ω_ν %.6e)' % (tag, mnu, mode, time.time() - t0, row[mode][0],
                                     row[mode][-1], r['A_MNU'], r['A_ONU']))
        runs[tag] = row
        out['backgrounds'] = bg
        bk = np.asarray(banked(tag)['bandpowers'], float)
        patt[tag] = row['abs'] / bk - 1.0
        #: ⛔ written as soon as it exists -- the container is reclaimed when the session idles
        out.setdefault('tightened', {})[tag] = dict(
            mnu=float(mnu), abs=[float(v) for v in row['abs']],
            rel=[float(v) for v in row['rel']], banked=[float(v) for v in bk],
            pattern=[float(v) for v in patt[tag]],
            worst=float(np.max(np.abs(patt[tag]))),
            implied_factor=[float(v) for v in (row['abs'] / row['rel'])],
            implied_spread=float((row['abs'] / row['rel']).max()
                                 / (row['abs'] / row['rel']).min() - 1.0))
        json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
        print('      pattern %s' % ' '.join('%+.3e' % v for v in patt[tag]))

    # ── Ⓕ⓸ the control: the relative tolerance binds in both runs ─────────────────────────────
    print('\n  Ⓕ  THE FLOOR, ITS INCOHERENCE ACROSS SUMS, AND WHAT IT SETTLES')
    print('  ' + '-' * 102)
    g('Ⓡ⓶ ⛔ each run`s BACKGROUND carries the sum it was asked for -- the mistake a first form of '
      'this module made, now gated: `A.MNU` equals the point`s own sum and `Ω_ν` is zero only at '
      'zero sum',
      all(abs(bg['%s|%s' % (t, m)]['A_MNU'] - float(s_)) < 1e-12
          and ((bg['%s|%s' % (t, m)]['A_ONU'] > 0.0) == (float(s_) > 0.0))
          for t, s_ in POINTS for m in ('abs', 'rel')),
      '; '.join('%s %s MNU %.2f Ω_ν %.6e' % (k.split('|')[0], k.split('|')[1], v['A_MNU'],
                                             v['A_ONU']) for k, v in sorted(bg.items())))
    spreads = {t: out['tightened'][t]['implied_spread'] for t, _ in POINTS}
    g('Ⓕ⓸ the control: in BOTH tightened runs the relative tolerance binds -- the implied '
      'primordial factor is flat to machine level, not to `1e-03`',
      max(abs(v) for v in spreads.values()) < 1e-10,
      '; '.join('%s %.3e' % (k, v) for k, v in sorted(spreads.items())))

    tf = rj(os.path.join(R7942, 'tilt_factor.json'))
    ref0 = float(tf['banked_against_tightened']['S000'])
    w0, w6 = out['tightened']['S000']['worst'], out['tightened']['S006']['worst']
    out['r7942_S000_worst'] = ref0
    g('Ⓕ⓵ the floor at `Σ = 0.06` is the same SIZE as at `Σ = 0`: the worst relative move is within '
      'a factor of three of `r7942`s `1.801864e-03`',
      (1.0 / 3.0) * ref0 <= w6 <= 3.0 * ref0,
      'Σ = 0.06 worst %.6e; Σ = 0 worst %.6e here against `r7942`s %.6e (ratio to it %.4f)'
      % (w6, w0, ref0, w6 / ref0))
    g('Ⓕ⓵ᵇ and this module`s own `Σ = 0` run reproduces `r7942`s scalar, so the two measurements '
      'are of the same object',
      abs(w0 / ref0 - 1.0) < 0.05, 'here %.9e against `r7942` %.9e, %.4f per cent apart'
      % (w0, ref0, 100 * abs(w0 / ref0 - 1.0)))

    inco = float(np.max(np.abs(patt['S006'] - patt['S000'])))
    tilt = float(rj(os.path.join(R7944, 'floor_census.json'))['tilt_incoherence']['worst'])
    out['incoherence_across_sums'] = inco
    out['tilt_incoherence_r7944'] = tilt
    print('    incoherence ACROSS SUMS %.6e   against `r7944`s TILT incoherence %.6e   (ratio '
          '%.4f)' % (inco, tilt, inco / tilt))
    g('Ⓕ⓶ the incoherence ACROSS SUMS is at or below the tilt incoherence within a factor of three',
      inco <= 3.0 * tilt, 'across sums %.6e against `3 x %.6e = %.6e`' % (inco, tilt, 3.0 * tilt))

    #: the bound at every sum, from `r7944`'s own committed `Σ|w|`
    absw = {k: float(v) for k, v in
            rj(os.path.join(R7944, 'floor_census.json'))['spline_weight_abs_sums'].items()}
    bound = {k: inco * v for k, v in absw.items()}
    out['bound_from_measured_incoherence'] = bound
    for k in ('%g' % s for s in SUMS):
        print('    Σ = %-5s bound on d ln C/dΣ %.6f   (Σ|w| = %.4f)' % (k, bound[k], absw[k]))

    s36 = rj(os.path.join(R7936, 'stages.json'))
    ratio = np.asarray(s36['dlnC_ratio'], float)
    dA = np.abs(np.asarray(s36['dlnC_dsum_stage_a'], float))
    dr = np.abs(np.diff(ratio[1:], axis=1))
    adj_ratio = float(np.min(dr))
    k = int(np.argmin(dr))
    at_sum = '%g' % SUMS[1 + k // dr.shape[1]]
    dm = np.abs(np.diff(dA, axis=1))
    adj_dA = float(np.min(dm))
    at_sum_dA = '%g' % SUMS[int(np.argmin(dm)) // dm.shape[1]]
    ee = float(np.min(np.abs(ratio[:, 0] - ratio[:, -1])))
    at_sum_ee = '%g' % SUMS[int(np.argmin(np.abs(ratio[:, 0] - ratio[:, -1])))]
    out['r7936_margins'] = dict(adjacent_ratio=adj_ratio, adjacent_ratio_at=at_sum,
                                adjacent_dlnC=adj_dA, adjacent_dlnC_at=at_sum_dA,
                                end_to_end=ee, end_to_end_at=at_sum_ee)
    inside = {k_: v for k_, v in
              dict(adjacent_ratio=adj_ratio < bound[at_sum],
                   adjacent_dlnC=adj_dA < bound[at_sum_dA],
                   end_to_end=ee < bound[at_sum_ee]).items() if v}
    out['r7936_inside_the_measured_bound'] = sorted(inside)
    print('    `r7936`s margins against the bound at their OWN sums:')
    for nm, val, at in (('adjacent step in the ratio', adj_ratio, at_sum),
                        ('adjacent step in |d ln C/dΣ|', adj_dA, at_sum_dA),
                        ('end-to-end fall', ee, at_sum_ee)):
        print('      %-30s %.6e at Σ = %-5s against the bound %.6f  -> %s'
              % (nm, val, at, bound[at], 'INSIDE' if val < bound[at] else 'clear'))
    g('Ⓕ⓷ the propagated bound at `Σ = 0.06` is BELOW `r7936`s finest adjacent margin, so that '
      'ordering STANDS and nothing is withdrawn',
      adj_ratio >= bound[at_sum],
      'margin %.6e at Σ = %s against the bound %.6f there' % (adj_ratio, at_sum, bound[at_sum]))

    #: ⛔⛭ ** AND THE VERDICT IS READ PER SUM, BECAUSE THE BOUND IS PER SUM. **  *`Σ|w|` runs from
    #:   `17.0` at `Σ = 0.06` to `97.8` at `Σ = 0.30`, so one ordering can stand at one sum and
    #:   fall at another.  A global verdict would withdraw more than the measurement supports or
    #:   less; 69's ruling is applied where it bites and nowhere else.*
    per_sum = {}
    for i, s_ in enumerate(SUMS):
        k_ = '%g' % s_
        row_dA = float(np.min(np.abs(np.diff(dA[i])))) if dA.shape[1] > 1 else float('inf')
        row_r = (float(np.min(np.abs(np.diff(ratio[i])))) if i > 0 else None)
        per_sum[k_] = dict(
            bound=bound[k_],
            dlnC_adjacent=row_dA, dlnC_stands=bool(row_dA >= bound[k_]),
            ratio_adjacent=row_r,
            ratio_stands=(None if row_r is None else bool(row_r >= bound[k_])),
            end_to_end=float(abs(ratio[i, 0] - ratio[i, -1])),
            end_to_end_stands=bool(abs(ratio[i, 0] - ratio[i, -1]) >= bound[k_]))
    out['per_sum_verdict'] = per_sum
    print('\n    the verdict PER SUM, because the bound is per sum:')
    print('      %-6s %-10s %-24s %-24s %-14s' % ('Σ', 'bound', '|d ln C/dΣ| adjacent',
                                                  'ratio adjacent', 'end to end'))
    for k_ in ('%g' % v for v in SUMS):
        r_ = per_sum[k_]
        print('      %-6s %-10.6f %-10.4e %-13s %-10s %-13s %-10.4e %s'
              % (k_, r_['bound'], r_['dlnC_adjacent'],
                 'STANDS' if r_['dlnC_stands'] else 'WITHDRAWN',
                 ('%.4e' % r_['ratio_adjacent']) if r_['ratio_adjacent'] is not None else '-',
                 ('STANDS' if r_['ratio_stands'] else 'WITHDRAWN')
                 if r_['ratio_stands'] is not None else '-',
                 r_['end_to_end'], 'STANDS' if r_['end_to_end_stands'] else 'WITHDRAWN'))
    withdrawn = sorted(k_ for k_ in per_sum if not per_sum[k_]['dlnC_stands'])
    wr = sorted(k_ for k_ in per_sum
                if per_sum[k_]['ratio_stands'] is False)
    out['withdrawn_dlnC_adjacent_at'] = withdrawn
    out['withdrawn_ratio_adjacent_at'] = wr
    g('Ⓕ⓺ ⛭ 69s RULING APPLIED, AND IT BITES AT ONE SUM AND NOT THE OTHERS: `r7936`s adjacent '
      'ordering of `|d ln C/dΣ|` is inside the bound at `Σ = 0` alone and clear at every nonzero '
      'sum, so it is withdrawn THERE and stands elsewhere',
      withdrawn == ['0'],
      'inside at %s; the ratio`s own adjacent ordering is inside at %s'
      % (withdrawn or 'no sum', wr or 'no sum'))
    g('Ⓕ⓻ and EVERY end-to-end fall stands, at every sum, by at least a factor of twenty -- the '
      'form `r7936` restated its finding in is untouched',
      all(per_sum[k_]['end_to_end_stands'] for k_ in per_sum)
      and min(per_sum[k_]['end_to_end'] / per_sum[k_]['bound'] for k_ in per_sum) > 20.0,
      'worst margin a factor of %.2f'
      % min(per_sum[k_]['end_to_end'] / per_sum[k_]['bound'] for k_ in per_sum))
    g('Ⓕ⓹ and the end-to-end fall -- the form `r7936` restated its finding in -- is clear of the '
      'bound at its own sum whatever the adjacent steps do',
      ee >= bound[at_sum_ee],
      'end-to-end %.6e at Σ = %s against the bound %.6f (a factor of %.2f)'
      % (ee, at_sum_ee, bound[at_sum_ee], ee / bound[at_sum_ee]))

    out['gates_ran'], out['gates_failed'] = RAN, FAILS
    out['seconds'] = time.time() - t0all
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ' + '=' * 102)
    print('  %d gate(s) ran, %d failed   (%.1f s)' % (len(RAN), len(FAILS), out['seconds']))
    if FAILS:
        print('  FAILED: ' + '; '.join(FAILS))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
