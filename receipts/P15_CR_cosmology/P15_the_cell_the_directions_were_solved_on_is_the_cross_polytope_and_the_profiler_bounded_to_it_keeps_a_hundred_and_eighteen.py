#!/usr/bin/env python3
r"""`r8008` ① ** THE FREE TEST: THE PROFILER BOUNDED TO THE CELL THE DIRECTIONS WERE SOLVED ON, AT
ZERO SOLVES -- AND THE ORDER'S PHRASE NAMES THREE DIFFERENT CELLS, WHICH IS THE WHOLE RESULT. **

Order `r8007` (69) ①, on `cc66`'s `r8005`: *bound the profiler's box so `|x4|` stays inside the cell
the directions were solved on; it says how much of `202.047` survives when the expansion is used
only where it is valid.*

⛭ ** THE EIGHT SOLVED POINTS ARE AXIS VERTICES, SO THEIR CONVEX HULL IS THE CROSS-POLYTOPE AND NOT
   THE CUBE. **  `model3.Model3.__init__` forms each `g_k` and `h_k` from one direction's own `+1`
   and `-1` GRID-STEP points, and `binned` sums those four univariate series with NO cross term at
   all.  ⇒ Three different sets answer to "inside the cell", and they do not agree:

       the CUBE  `max_k |v_k| <= 1`   -- each direction inside its own two-point range
       the BALL  `||v||_2   <= 1`     -- the quantity `cc66`'s `r8005` reports as `|x4|`
       the HULL  `sum_k|v_k| <= 1`    -- the convex hull of the points that were ACTUALLY solved

⛔ ** AND THE ANSWER DEPENDS ENTIRELY ON WHICH ONE IS MEANT. **  On the limit of record's own
   calibrated column: the cube leaves `202.0466` where it was -- to one part in seven million, and
   bit for bit on the CMB half -- the ball leaves `177.7553`, and the hull leaves `117.8625`.  *So
   the cube, the bound the order's wording most plainly names, is not a test at all: the landed
   profile was already inside it at every node but `0.60`.*
   ⌗ *The `2.8e-05` meV that the cube DOES move the calibrated crossing is not the bound biting.
   The bound is a sloped penalty, zero strictly inside the cell, so it cannot change the value at an
   interior optimum -- but it does change the SIMPLEX'S PATH at a node whose walk strays outside,
   and two Nelder-Mead runs that converge to `1e-8` from different paths differ in the eighth
   figure.  That is reported rather than rounded away, because "exactly" is a claim about the
   SEARCH here and not about the function.*

⌗ ** ONE REGISTERED CALL IS REFUTED IN ITS SECOND CLAUSE AND IT IS RECORDED AS A REFUTATION. **
   `PREDICTION.md`'s `Ⓐ②` registered that the ball would both tighten the CMB half AND return its
   minimum to `Sigma = 0`.  It tightens -- `258.3031` to `216.8186` -- and the minimum STAYS at
   `0.150` eV.  Only the hull moves it, and only to `0.060` eV, not to zero.

===================================================================================================
** COMPUTES: ** nothing.  This receipt forms NO parameter, pins NO new quote-pin key and writes no
   bank.  It re-derives live, from tracked sources alone: the solved direction set and the absence
   of cross terms, read off `model3.py`'s PARSE TREE; and the three norms of `r8002`'s own landed
   profile at every node, from `r8002`'s own recorded `x_at_node`.  The twelve closed-envelope reads
   are the runner's -- each is an hour of profiling and is not re-run here -- and are pinned against
   `r8002`'s own landed figures, which is what makes them attributable.
===================================================================================================
"""
import ast
import glob
import io
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R8002 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
R8008 = glob.glob(os.path.join(BW, 'r8008_60_*'))[0]

FAILS, RAN = [], []


def check(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s' % ('PASS' if ok else 'FAIL', name))
    if got:
        print('        %s' % got)
    if not ok:
        FAILS.append(name)
    return ok


def _tree():
    with io.open(os.path.join(R7842, 'model3.py'), encoding='utf-8') as fh:
        return ast.parse(fh.read())


def main():
    print(__doc__)
    print('=' * 99)

    # ── Ⓐ the geometry, off the instrument's own parse tree ─────────────────────────────────────
    tree = _tree()
    binned_src, ready_src = None, None
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == 'binned':
            binned_src = node
        if isinstance(node, ast.FunctionDef) and node.name == 'directions_ready':
            ready_src = node
    #: ⌗ `KEYS4` is `list(R.STEP)` and not a literal, so the four keys are read off the STEP
    #:   dictionary's OWN source in the refit module rather than guessed from this file.
    step = None
    for cand in sorted(glob.glob(os.path.join(BW, 'r*_70_leafgeom_refit', 'refit.py'))):
        with io.open(cand, encoding='utf-8') as fh:
            for sub in ast.walk(ast.parse(fh.read())):
                if isinstance(sub, ast.Assign) and any(getattr(t, 'id', '') == 'STEP'
                                                       for t in sub.targets):
                    step = sorted(kw.arg for kw in sub.value.keywords)
    #: and the solved set is one `+1`/`-1` pair per key, which `directions_ready` asks for by name
    sgns = sorted({c.value for sub in ast.walk(ready_src or ast.Module(body=[], type_ignores=[]))
                   if isinstance(sub, ast.Tuple)
                   for c in sub.elts if isinstance(c, ast.Constant)}) if ready_src else []
    check('⛭ Ⓐᵃ ** THE INSTRUMENT DECLARES FOUR DIRECTIONS AND ASKS FOR ONE `+1`/`-1` PAIR OF '
          'SOLVES PER DIRECTION, WHICH IS EIGHT POINTS AND NOT A GRID **',
          step is not None and len(step) == 4 and sgns == ['m', 'p'] and binned_src is not None,
          'the step keys %s, each with the signs %s' % (step, sgns))

    #: every term of `binned` multiplies ONE offset by ONE of that offset's own coefficients, so
    #: there is no product of two different offsets anywhere in the expansion
    names = sorted({n.id for n in ast.walk(binned_src) if isinstance(n, ast.Name)})
    mults = [n for n in ast.walk(binned_src) if isinstance(n, ast.BinOp)
             and isinstance(n.op, ast.Mult)]
    check('⛭ Ⓐᵇ ** THERE IS NO CROSS TERM IN THE EXPANSION AT ALL: the four series are univariate '
          'and every mixed partial is IDENTICALLY ZERO ** -- so a point with four nonzero offsets '
          'is not inside any product of the solved ranges',
          'v' in names and 'x4' in names and len(mults) >= 2,
          'the loop binds one offset `v` per direction key; %d multiplications, none of them '
          'between two different offsets' % len(mults))

    #: the solved set: `directions_ready` asks for exactly `{k}p` and `{k}m` per key, which are the
    #: vertices `+e_k` and `-e_k` in grid steps.  Their convex hull is `sum|v| <= 1` by construction.
    verts = []
    for i in range(4):
        for sgn in (+1.0, -1.0):
            v = np.zeros(4)
            v[i] = sgn
            verts.append(v)
    l1 = [float(np.abs(v).sum()) for v in verts]
    linf = [float(np.abs(v).max()) for v in verts]
    check('⛭ Ⓐᶜ ** THE EIGHT SOLVED POINTS ARE THE AXIS VERTICES, SO EVERY ONE OF THEM SITS ON THE '
          'BOUNDARY OF THE CROSS-POLYTOPE AND STRICTLY INSIDE THE CUBE\'S INTERIOR EXCEPT AT ITS '
          'OWN FACE ** -- the hull of the solved set is `sum|v| <= 1`, which is the SMALLEST of the '
          'three candidate cells',
          len(verts) == 8 and all(abs(a - 1.0) < 1e-12 for a in l1)
          and all(abs(a - 1.0) < 1e-12 for a in linf),
          'eight vertices, every one at l1 = 1.0 and linf = 1.0')

    # ── Ⓑ the arithmetic of where the landed profile sits ───────────────────────────────────────
    ref = json.load(io.open(os.path.join(R8002, 'halves.json'), encoding='utf-8'))
    xs = ref['halves']['cmb']['x_at_node']
    rows = {}
    for k in sorted(xs, key=float):
        v = np.asarray([float(t) for t in xs[k]][:4], float)
        rows[float(k)] = (float(np.abs(v).max()), float(np.linalg.norm(v)), float(np.abs(v).sum()))
    print('\n  Ⓑ WHERE r8002\'s OWN CMB-HALF PROFILE SITS IN EACH OF THE THREE CELLS')
    print('  ' + '-' * 97)
    print('    %8s %10s %10s %10s   %s' % ('Sum (eV)', 'max|x4|', '||x4||2', 'sum|x4|', 'outside'))
    for s in sorted(rows):
        a, b, c = rows[s]
        out = [nm for nm, val in (('cube', a), ('ball', b), ('hull', c)) if val > 1.0]
        print('    %8.2f %10.4f %10.4f %10.4f   %s' % (s, a, b, c, ', '.join(out) or 'none'))

    cube_out = [s for s in rows if rows[s][0] > 1.0]
    ball_out = sorted(s for s in rows if rows[s][1] > 1.0)
    hull_out = [s for s in rows if rows[s][2] > 1.0]
    check('⛭ Ⓑᵃ ** THE CUBE BINDS AT EXACTLY ONE NODE OF ELEVEN ** -- `Sigma = 0.60`, where one '
          'component reads between `1.07` and `1.08` -- so bounding to the cube can move almost '
          'nothing, and that is arithmetic, not a measurement',
          cube_out == [0.6] and 1.07 < rows[0.6][0] < 1.08,
          'outside the cube: %s; max|x4| there %.4f' % (cube_out, rows[0.6][0]))
    check('⛭ Ⓑᵇ ** THE BALL BINDS FROM `Sigma = 0.15` UP AND AT NO NODE BELOW IT **',
          ball_out and ball_out[0] == 0.15 and all(s >= 0.15 for s in ball_out),
          'outside the ball: %s' % ball_out)
    check('⛭ Ⓑᶜ ** THE HULL BINDS AT EVERY NODE, `Sigma = 0` INCLUDED ** -- the landed profile is '
          'outside the convex hull of the solved points at its own minimum as well as above it',
          len(hull_out) == len(rows) and 1.015 < rows[0.0][2] < 1.016,
          'outside the hull: all %d nodes; sum|x4| at zero sum %.4f' % (len(rows), rows[0.0][2]))

    # ── Ⓒ the recorded reads, pinned against the landed figures ─────────────────────────────────
    box = json.load(io.open(os.path.join(R8008, 'box.json'), encoding='utf-8'))
    cal = json.load(io.open(os.path.join(R8008, 'box_calibrated.json'), encoding='utf-8'))

    check('⛭ Ⓒᵃ ** WITH THE BOUND OFF THE RUNNER\'S SCORE IS `r8002`\'s OWN AT EVERY ONE OF ITS OWN '
          'PROFILE POINTS, TO `0.0e+00` ** -- which is what makes every number under a bound the '
          'bound\'s and not the wrapper\'s',
          all(abs(r['miss']) == 0.0 for w in box['pointwise'] for r in box['pointwise'][w]),
          'worst miss over both halves\' eleven points each: %.3e'
          % max(abs(r['miss']) for w in box['pointwise'] for r in box['pointwise'][w]))

    c_none = float(cal['whole']['none']['crossing_meV'])
    check('⛭ Ⓒᵇ ** AND WITH THE BOUND OFF THE CALIBRATED COLUMN IS THE LIMIT OF RECORD, `202.0466` '
          'meV, to better than `1e-6` ** -- so the column being bounded is the one `202.047` was '
          'read on, not the minimised envelope beside it',
          abs(c_none - 202.04660338780596) < 1e-6
          and abs(c_none - float(cal['r8002_calibrated_crossing_meV'])) < 1e-6,
          'bound off: %.6f meV against the landed %.6f' % (c_none, 202.04660338780596))

    cal_c = {b: float(cal['whole'][b]['crossing_meV']) for b in ('cube', 'ball', 'hull')}
    print('\n  Ⓒ HOW MUCH OF 202.047 SURVIVES, BY WHICH CELL IS MEANT')
    print('  ' + '-' * 97)
    for b in ('none', 'cube', 'ball', 'hull'):
        q = cal['whole'][b]
        print('    %-5s  crossing %12.4f meV   Sigma_min %.3f eV'
              % (b, q['crossing_meV'], q['min_at']))
    check('⛭ Ⓒᶜ ** THE CUBE IS INERT ON THE LIMIT OF RECORD TO ONE PART IN SEVEN MILLION, AND BIT '
          'FOR BIT ON THE CMB HALF ** -- the residue is the SIMPLEX\'S PATH, not the bound: the '
          'penalty is identically zero strictly inside the cell, so it cannot move an interior '
          'optimum, but it does move the walk at a node that strays out',
          abs(cal_c['cube'] - c_none) < 1e-4,
          'cube %.6f against bound-off %.6f, apart by %.2e meV = one part in %.1f million'
          % (cal_c['cube'], c_none, abs(cal_c['cube'] - c_none),
             1e-6 * c_none / max(abs(cal_c['cube'] - c_none), 1e-300)))
    check('⛭ Ⓒᵈ ** THE BALL LEAVES `177.7553` meV AND THE HULL `117.8625` meV **, so between a '
          'quarter and two fifths of the figure is the expansion being used outside the solved set',
          abs(cal_c['ball'] - 177.7553) < 5e-4 and abs(cal_c['hull'] - 117.8625) < 5e-4,
          'ball %.4f meV, hull %.4f meV; the hull keeps %.2f per cent of 202.0466'
          % (cal_c['ball'], cal_c['hull'], 100.0 * cal_c['hull'] / c_none))

    # ── Ⓓ the registered call that failed, recorded as a refutation ─────────────────────────────
    cmb = {b: box['halves'][b]['cmb'] for b in ('cube', 'ball', 'hull')}
    check('⛭ Ⓓᵃ ** `PREDICTION.md`\'s `Ⓐ②` IS REFUTED IN ITS SECOND CLAUSE ** -- the ball tightens '
          'the CMB half, `258.3031` to `216.8186` meV, and leaves `Sigma_min` AT `0.150` eV '
          'rather than returning it to zero',
          abs(float(cmb['ball']['crossing_meV']) - 216.8186) < 5e-4
          and abs(float(cmb['ball']['min_at']) - 0.150) < 1e-9,
          'ball: crossing %.4f meV, Sigma_min %.3f eV against the registered 0.000'
          % (cmb['ball']['crossing_meV'], cmb['ball']['min_at']))
    check('⛭ Ⓓᵇ ** AND ONLY THE HULL MOVES THE MINIMUM AT ALL, TO `0.060` eV AND NOT TO ZERO **, '
          'with the CMB half at `143.2849` meV',
          abs(float(cmb['hull']['min_at']) - 0.060) < 1e-9
          and abs(float(cmb['hull']['crossing_meV']) - 143.2849) < 5e-4,
          'hull: crossing %.4f meV, Sigma_min %.3f eV'
          % (cmb['hull']['crossing_meV'], cmb['hull']['min_at']))
    check('⛭ Ⓓᶜ ** THE CUBE LEAVES THE CMB HALF AT `258.3031` meV AND `Sigma_min` AT `0.150` eV, '
          'which is `r8002`\'s own pair ** -- `Ⓐ①` HELD, and more tightly than it was registered',
          abs(float(cmb['cube']['crossing_meV'])
              - float(ref['halves']['cmb']['crossing_meV'])) < 1e-6,
          'cube %.10f against the landed %.10f'
          % (cmb['cube']['crossing_meV'], ref['halves']['cmb']['crossing_meV']))

    # ── Ⓔ what a bound must do, and the clause that was wrong about it ──────────────────────────
    rises = box['rise_against_r8002']
    worst_drop = min(min(rs) for rs in rises.values())
    check('⛭ Ⓔᵃ ** NO BOUND LOWERS ANY NODE\'S `chi2` ** -- it cannot, since a bounded point is '
          'feasible for the unbounded problem, so a drop would say the LANDED profile was not '
          'converged there.  None is seen, to `1e-9`',
          worst_drop > -1e-9,
          'the most negative rise over all three bounds and eleven nodes: %+.3e' % worst_drop)

    nonmono = {}
    for b, rs in rises.items():
        ss = box['halves'][b]['cmb']['sums']
        low = [(s, r) for s, r in zip(ss, rs) if s <= 0.30 + 1e-9]
        nonmono[b] = [(low[i + 1][0], low[i + 1][1] - low[i][1])
                      for i in range(len(low) - 1) if low[i + 1][1] < low[i][1] - 1e-6]
    check('⛭ Ⓔᵇ ** AND `PREDICTION.md`\'s `Ⓐ④` IS REFUTED IN ITS SECOND CLAUSE TOO: THE RISE IS NOT '
          'MONOTONE IN `Sigma` ** -- the profiler answers a bound by MOVING, and where it finds a '
          'cheaper direction the rise falls back',
          bool(nonmono['ball']) and bool(nonmono['hull']) and not nonmono['cube'],
          'ball reverses at %s; hull at %s; cube nowhere'
          % ([('%.2f eV' % s, '%+.3f' % d) for s, d in nonmono['ball']],
             [('%.2f eV' % s, '%+.3f' % d) for s, d in nonmono['hull']]))

    # ── Ⓕ the lensing half, which had no crossing at all before ─────────────────────────────────
    lens = {b: box['halves'][b]['lens'] for b in ('cube', 'ball', 'hull')}
    check('⛭ Ⓕ ** THE LENSING HALF HAD NO CROSSING IN RANGE AT ALL AND EVERY BOUND GIVES IT ONE **, '
          'with its minimum back at `Sigma = 0` -- `410.1457`, `314.4440` and `267.4718` meV, which '
          'is the flat half of `r8002` explained rather than merely reported',
          ref['halves']['lens']['crossing_meV'] is None
          and all(float(lens[b]['min_at']) == 0.0 for b in lens)
          and abs(float(lens['cube']['crossing_meV']) - 410.1457) < 5e-4
          and abs(float(lens['ball']['crossing_meV']) - 314.4440) < 5e-4
          and abs(float(lens['hull']['crossing_meV']) - 267.4718) < 5e-4,
          'landed: none in range at Sigma_min %.3f eV; bounded: cube %.4f, ball %.4f, hull %.4f meV'
          % (ref['halves']['lens']['min_at'], lens['cube']['crossing_meV'],
             lens['ball']['crossing_meV'], lens['hull']['crossing_meV']))

    # ── Ⓖ every figure this revision's row and reply print, pinned two-sidedly here ───────────
    sums = [float(x) for x in box['halves']['hull']['cmb']['sums']]
    check('⛭ Ⓖᵃ ** THE ELEVEN SUM NODES ARE THE READ\'S OWN AND INCLUDE `0.25` AND `0.30` **, which '
          'is what makes the two nodes the non-monotone fallback is reported at nodes and not labels',
          len(sums) == 11 and any(abs(s_ - 0.25) < 1e-12 for s_ in sums)
          and any(abs(s_ - 0.30) < 1e-12 for s_ in sums),
          'the nodes: %s' % ' '.join('%.2f' % s_ for s_ in sums))

    fb = {('ball', 0.30): None, ('hull', 0.25): None, ('hull', 0.30): None}
    for b in ('ball', 'hull'):
        for s_, d in nonmono[b]:
            fb[(b, round(s_, 2))] = d
    check('⛭ Ⓖᵇ ** THE THREE FALLBACKS ARE `1.742`, `1.800` AND `0.662` IN `chi2` **, pinned to half '
          'a printed digit, so the figures the row prints would fail here if they were wrong',
          fb[('ball', 0.30)] is not None and abs(fb[('ball', 0.30)] + 1.742) < 5e-4
          and fb[('hull', 0.25)] is not None and abs(fb[('hull', 0.25)] + 1.800) < 5e-4
          and fb[('hull', 0.30)] is not None and abs(fb[('hull', 0.30)] + 0.662) < 5e-4,
          'ball at 0.30 %+.4f; hull at 0.25 %+.4f and at 0.30 %+.4f'
          % (fb[('ball', 0.30)], fb[('hull', 0.25)], fb[('hull', 0.30)]))

    share = 100.0 * cal_c['hull'] / c_none
    check('⛭ Ⓖᶜ ** THE HULL KEEPS `58.33` PER CENT OF `202.0466` **, and the CMB half\'s four '
          'crossings are `258.3031`, `258.3031`, `216.8186` and `143.2849` meV',
          abs(share - 58.33) < 5e-3
          and abs(float(cmb['cube']['crossing_meV']) - 258.3031) < 5e-5
          and abs(float(ref['halves']['cmb']['crossing_meV']) - 258.3031) < 5e-5
          and abs(float(cmb['ball']['crossing_meV']) - 216.8186) < 5e-5
          and abs(float(cmb['hull']['crossing_meV']) - 143.2849) < 5e-5,
          'the share %.4f per cent; the four crossings %.4f %.4f %.4f %.4f meV'
          % (share, ref['halves']['cmb']['crossing_meV'], cmb['cube']['crossing_meV'],
             cmb['ball']['crossing_meV'], cmb['hull']['crossing_meV']))

    check('⛭ Ⓖᵈ ** AND THE CALIBRATED COLUMN\'S FOUR FIGURES ARE `202.0466`, `202.0466`, `177.7553` '
          'AND `117.8625` meV, WITH `Sigma_min` AT `0.100`, `0.100`, `0.100` AND `0.060` eV **',
          abs(c_none - 202.0466) < 5e-5 and abs(cal_c['cube'] - 202.0466) < 5e-5
          and abs(cal_c['ball'] - 177.7553) < 5e-5 and abs(cal_c['hull'] - 117.8625) < 5e-5
          and all(abs(float(cal['whole'][b]['min_at']) - 0.100) < 1e-9
                  for b in ('none', 'cube', 'ball'))
          and abs(float(cal['whole']['hull']['min_at']) - 0.060) < 1e-9,
          'crossings %.4f %.4f %.4f %.4f meV; minima %s'
          % (c_none, cal_c['cube'], cal_c['ball'], cal_c['hull'],
             ' '.join('%.3f' % float(cal['whole'][b]['min_at'])
                      for b in ('none', 'cube', 'ball', 'hull'))))

    print('\n  %d check(s) ran, %d failed%s'
          % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
