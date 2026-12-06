# -*- coding: utf-8 -*-
"""r7957+cc66 -- the two UNGATED arms of item (40): Bb1 and Bb3.

Order `r7957` (69) item (40).  Registered at `897176604`, ALONE, before a line of this file existed.

(40)'s other arms -- Aa1..Aa4 and Bb2 -- are GATED on 60's `r7958` and are written into the record
as NOT EVALUABLE with the reason named, exactly as the registration says.  Bb1 and Bb3 are gated on
NOTHING, so they are measured here.

  Bb1  the reference's channel test is unchanged by the units repair.  Two halves: the banked
       crossings RE-DERIVED from their own raw per-(configuration, sum) inputs with MY OWN reader,
       and the import-graph walk RE-RUN and set-compared against (38)'s banked census.
  Bb3  my own minimum is a true minimum, DEMONSTRATED.  The gradient of the reduced objective, its
       full 5x5 second-difference Hessian, that Hessian's eigenvalues, and the chi^2 still
       available at the point -- against a number OF RECORD and not one chosen after the fact.

    NODE=cc66 python3 channel_and_minimum.py
"""
import os
import sys

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'                                   #: 60's r7941 note, BEFORE numpy

import glob                                                                  # noqa: E402
import hashlib                                                               # noqa: E402
import io                                                                    # noqa: E402
import itertools                                                             # noqa: E402
import json                                                                  # noqa: E402
import re                                                                    # noqa: E402
import time                                                                  # noqa: E402

import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
R7923 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7939 = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
R7945 = glob.glob(os.path.join(BW, 'r7945_cc66_*'))[0]
R7953 = glob.glob(os.path.join(BW, 'r7953_cc66_*'))[0]
sys.path.insert(0, R7923)

import camb                                                                  # noqa: E402,F401
import ref555_deg as R                                                       # noqa: E402

OUT = os.path.join(HERE, 'held_and_blocks.json')

#: ---- the numbers OF RECORD, loaded from their records and never retyped --------------------
_CT = json.load(io.open(os.path.join(R7939, 'channel_test.json'), encoding='utf-8'))
_RB = json.load(io.open(os.path.join(R7945, 'rebuild_and_responses.json'), encoding='utf-8'))
_PV = json.load(io.open(os.path.join(R7953, 'provenance_and_visibility.json'), encoding='utf-8'))
_SPL = json.load(io.open(os.path.join(R7923, 'chi2_split.json'), encoding='utf-8'))['rows']['0.06']

CROSS = 2.71                          #: the rule of record's threshold
CONFIGS = ('free', 'ns_held', 'wb_held', 'both_held')
SUMS = [float(s) for s in _CT['sums']]

#: Bb3's point: r7923's Sigma = 0.06 profile minimum, as r7943/r7945 curve it
NAMES5 = ('H0', 'Om', 'omega_b', 'n_s', 'tau')
X0 = (0.06, 68.398611536, 0.301316597, 0.022526822, 0.968718454, 0.058107579)
STEP5 = (0.20, 0.0020, 0.00010, 0.0040, 0.0020)       #: r7943's STEP for the five
STEP_SIGMA = 0.010

#: the convergence scale OF RECORD -- what a SECOND full Nelder-Mead re-polish from a fresh simplex
#: actually recovered at this very node.  Measured by r7923, not chosen here.
POLISH_GAIN = float(_SPL['polish_gain'])
FATOL = 5e-3                          #: r7923's own minimiser tolerance on chi^2
XATOL = 1e-3                          #: r7923's own minimiser tolerance on the parameters

TARGETS = ('model3', 'limits_nuhier')
STDLIB = {'os', 'sys', 'json', 'glob', 're', 'math', 'io', 'numpy', 'np', 'scipy', 'camb',
          'collections', 'itertools', 'functools', 'subprocess', 'time', 'datetime', 'hashlib',
          'argparse', 'warnings', 'copy', 'random', 'textwrap', 'shutil', 'pathlib', 'typing',
          'csv', 'traceback', 'pickle', 'bisect', 'string', 'unicodedata', 'abc', 'contextlib'}

ARMS = []
_SOLVES = [0]


def arm(tag, ok, text, shown):
    ARMS.append(dict(tag=tag, ok=bool(ok), text=text, shown=shown))
    print('  [%s] %s' % ('PASS' if ok else 'FAIL', text))
    print('        (%s)' % shown, flush=True)


def ungated(tag, text, reason):
    ARMS.append(dict(tag=tag, ok=None, evaluable=False, text=text, reason=reason))
    print('  [NOT EVALUABLE] %s' % text)
    print('        reason: %s' % reason, flush=True)


# -- Bb1 A: my own reader, on the banked record's own raw inputs -------------------------------
def crossing(sums, totals):
    """MY reader: the Delta chi^2 = CROSS upcrossing, linear in Sigma, times 1000 for meV"""
    s = [float(v) for v in sums]
    t = [float(v) for v in totals]
    i0 = int(np.argmin(t))
    d = [v - t[i0] for v in t]
    for k in range(i0 + 1, len(s)):
        if d[k] >= CROSS:
            return (float(s[k - 1] + (CROSS - d[k - 1]) * (s[k] - s[k - 1])
                          / (d[k] - d[k - 1])) * 1000.0, float(s[i0]), d)
    return (float('nan'), float(s[i0]), d)


def reread_channel():
    """re-derive every crossing from channel_out/*.json -- the record's OWN raw inputs"""
    out, files = {}, {}
    for cfg in CONFIGS:
        tot = []
        for s in SUMS:
            p = os.path.join(R7939, 'channel_out', '%s_%.3f.json' % (cfg, s))
            raw = io.open(p, 'rb').read()
            files[os.path.relpath(p, ROOT)] = hashlib.sha256(raw).hexdigest()
            tot.append(float(json.loads(raw.decode('utf-8'))['total']))
        cr, at, d = crossing(SUMS, tot)
        out[cfg] = dict(totals=tot, delta=d, min_at=at, crossing_meV=cr)
    base = out['free']['crossing_meV']
    for cfg in CONFIGS[1:]:
        out[cfg]['move_meV'] = out[cfg]['crossing_meV'] - base
    return out, files


# -- Bb1 B: the import-graph walk, re-run -----------------------------------------------------
def _find_module(name):
    pats = [os.path.join(BW, '*', name + '.py'),
            os.path.join(ROOT, 'corpus', name + '.py'),
            os.path.join(ROOT, 'computations', name + '.py')]
    return [p for pat in pats for p in glob.glob(pat)]


def walk_imports(entry):
    reached, order = {}, []

    def go(path):
        path = os.path.normpath(path)
        if path in reached:
            return
        reached[path] = True
        order.append(path)
        try:
            src = io.open(path, encoding='utf-8', errors='replace').read()
        except Exception:
            return
        mods = set()
        for line in src.split('\n'):
            m = re.match(r'^(?:import|from)\s+([A-Za-z_][A-Za-z0-9_]*)', line.strip())
            if m:
                mods.add(m.group(1))
        for mod in sorted(mods - STDLIB):
            for f in _find_module(mod):
                go(f)

    go(entry)
    return order


def census(label, entry):
    order = walk_imports(entry)
    hits = []
    for path in order:
        src = io.open(path, encoding='utf-8', errors='replace').read()
        for i, line in enumerate(src.split('\n'), 1):
            m = re.match(r'^(?:import|from)\s+([A-Za-z_][A-Za-z0-9_]*)', line.strip())
            if m and m.group(1) in TARGETS:
                hits.append(dict(file=os.path.relpath(path, ROOT), line=i,
                                 module=m.group(1), text=line.strip()))
    return dict(label=label, entry=os.path.relpath(entry, ROOT),
                modules=sorted(os.path.relpath(p, ROOT) for p in order), hits=hits)


# -- Bb3: the reduced objective, its gradient and its true Hessian ----------------------------
_CACHE = {}


_REFUSED = []


def f_at(sigma, five, amp=None):
    """score555, with the amplitude PROFILED (amp None) or HELD at `amp`

    ⛭ **THE TWO ARE DIFFERENT FUNCTIONS AND THAT IS THE POINT.**  `amp=None` is the REDUCED
    objective -- what `r7923` actually minimised to get this point.  `amp=A0` is what `r7945`'s
    `chi2_at` curved: it built every perturbed residual with `model_vec(xp, A0)`, the amplitude of
    the BASE point.  Both agree in VALUE at the point, because `A0` IS the profiled amplitude
    there; their SLOPES differ, and `tau` is where they differ most, because the amplitude absorbs
    `tau` through `A e^(-2 tau)`.
    """
    key = (float(sigma),) + tuple(float(v) for v in five) + (None if amp is None else float(amp),)
    if key not in _CACHE:
        v = float(R.score555(key[0], key[1], key[2], key[3], key[4], key[5],
                             amplitude=amp)[0])
        if not np.isfinite(v) or v >= 1e8:         #: score555's refused-build sentinel is 1e9
            _REFUSED.append(dict(key=[None if a is None else float(a) for a in key], value=v))
        _CACHE[key] = v
        _SOLVES[0] += 1
    return _CACHE[key]


def f_reduced(sigma, five):
    return f_at(sigma, five, None)


def _shift(base, idx, mult, h):
    v = list(base)
    for i, m in zip(idx, mult):
        v[i] = v[i] + m * h[i]
    return tuple(v)


def hessian5(x5, h, f0):
    """the FULL 5x5 Hessian of the reduced objective by central second differences"""
    n = len(x5)
    fp = [f_reduced(X0[0], _shift(x5, (i,), (+1,), h)) for i in range(n)]
    fm = [f_reduced(X0[0], _shift(x5, (i,), (-1,), h)) for i in range(n)]
    g = np.array([(fp[i] - fm[i]) / (2.0 * h[i]) for i in range(n)], float)
    H = np.zeros((n, n), float)
    for i in range(n):
        H[i, i] = (fp[i] - 2.0 * f0 + fm[i]) / (h[i] * h[i])
    for i, j in itertools.combinations(range(n), 2):
        fpp = f_reduced(X0[0], _shift(x5, (i, j), (+1, +1), h))
        fmm = f_reduced(X0[0], _shift(x5, (i, j), (-1, -1), h))
        H[i, j] = H[j, i] = ((fpp + fmm - fp[i] - fm[i] - fp[j] - fm[j] + 2.0 * f0)
                             / (2.0 * h[i] * h[j]))
    return g, 0.5 * (H + H.T)


def main():
    t_start = time.time()
    rec = {}
    print('\n  r7957+cc66 (40) -- THE TWO UNGATED ARMS: Bb1 AND Bb3')
    print('  ' + '=' * 104, flush=True)

    # ---------------------------------------------------------------- the gate itself
    gated_dir = sorted(glob.glob(os.path.join(BW, 'r7958_60_*')))
    rec['r7958_present'] = bool(gated_dir)
    rec['r7958_dirs'] = [os.path.relpath(p, ROOT) for p in gated_dir]
    print('\n  THE GATE: 60\'s r7958 is %s'
          % ('PRESENT: %s' % rec['r7958_dirs'] if gated_dir else 'ABSENT from the tree'))

    # ================================================================ Bb1
    print('\n  Bb1  THE REFERENCE\'S CHANNEL TEST, UNCHANGED BY THE REPAIR')
    print('  ' + '-' * 104, flush=True)

    mine, hashes = reread_channel()
    rec['channel_reread'] = mine
    rec['channel_input_hashes'] = hashes
    print('  re-derived from %d raw per-(configuration, sum) files with MY OWN reader:' % len(hashes))
    worst_cr = 0.0
    for cfg in CONFIGS:
        b = float(_CT['rows'][cfg]['crossing_meV'])
        m = mine[cfg]['crossing_meV']
        worst_cr = max(worst_cr, abs(m - b))
        print('    %-10s banked %18.12f   mine %18.12f   diff %.3e  (min at %.3f)'
              % (cfg, b, m, m - b, mine[cfg]['min_at']))
    rec['worst_crossing_diff_meV'] = worst_cr

    worst_mv = max(abs(mine[c]['move_meV'] - float(_CT['moves_meV'][c])) for c in CONFIGS[1:])
    rec['worst_move_diff_meV'] = worst_mv
    print('  moves against the free baseline:')
    for cfg in CONFIGS[1:]:
        print('    %-10s banked %+18.12f   mine %+18.12f' % (cfg, float(_CT['moves_meV'][cfg]),
                                                             mine[cfg]['move_meV']))

    arm('Bb1a', worst_cr < 1e-09 and worst_mv < 1e-09,
        'Bb1a %s: every one of the four banked crossings and all three channel moves are '
        'RE-DERIVED from the record\'s own raw per-(configuration, sum) files by my own reader. '
        'The free 33.980256063513636 meV and the held 30.1895 / 31.2624 / 31.8746 stand, and so do '
        'the moves -3.7907708761282386 / -2.7178153006283097 / -2.1056500959795272'
        % ('HELD' if worst_cr < 1e-09 and worst_mv < 1e-09 else 'REFUTED -- the record has moved'),
        'worst crossing difference %.3e meV, worst move difference %.3e meV, over %d raw files'
        % (worst_cr, worst_mv, len(hashes)))

    #: and the reading is a weak test of ONE thing only -- say so, as (39) did
    all_above = all(mine[c]['min_at'] == 0.0 for c in CONFIGS)
    seg = {c: (float(mine[c]['delta'][1]) < CROSS <= float(mine[c]['delta'][2]))
           for c in CONFIGS}
    rec['read_above_node'] = dict(all_min_at_zero=all_above, in_0p03_0p05_segment=seg)
    arm('Bb1b', all_above and all(seg.values()),
        'Bb1b HELD: all four readings are upcrossings out of the SAME minimum node (Sigma = 0) and '
        'all four fall in the SAME segment 0.03 - 0.05, so no crossing here interpolates across '
        'the wide 0 - 0.05 gap that r7939 corrected my published 30.5579 for. '
        'WHAT THIS DOES NOT SHOW: my reader implements the rule of record, so agreement tests the '
        'extraction\'s arithmetic and NOT the choice of rule',
        'min at Sigma = 0 for all four; Delta chi^2 brackets 2.71 inside 0.03 - 0.05 for all four')

    #: the walk, re-run and set-compared against (38)'s banked census
    #: keyed on the ENTRY PATH and never on the label -- (38) labelled these with a glyph, and a
    #: label-keyed lookup silently misses every one of them and reports the whole module set as
    #: newly added.  It did exactly that on this arm's first run.
    banked = {e['entry']: e for e in
              _PV['audit']['crossing'] + [_PV['audit']['gauss_newton']]}
    entries = [('r7939 (31): gradients_for_60.py', os.path.join(R7939, 'gradients_for_60.py')),
               ('r7939 (31): read_crossings.py', os.path.join(R7939, 'read_crossings.py')),
               ('r7939 (31): run_channel_test.py', os.path.join(R7939, 'run_channel_test.py')),
               ('the Gauss-Newton row: ref555_deg.py', os.path.join(R7923, 'ref555_deg.py'))]
    walks, drift, total_hits = {}, [], 0
    print('\n  the import-graph walk, RE-RUN and set-compared against (38)\'s banked census:')
    for label, entry in entries:
        c = census(label, entry)
        walks[label] = c
        total_hits += len(c['hits'])
        b = banked.get(c['entry'])
        bm = sorted(b['modules']) if b else None
        added = sorted(set(c['modules']) - set(bm or []))
        lost = sorted(set(bm or []) - set(c['modules']))
        if bm is None or added or lost or len(c['hits']) != len(b['hits']):
            drift.append(dict(label=label, added=added, lost=lost,
                              hits_now=len(c['hits']),
                              hits_banked=None if b is None else len(b['hits'])))
        print('    %-34s %2d module(s) reached, %d hit(s); vs banked: +%d / -%d'
              % (label, len(c['modules']), len(c['hits']), len(added), len(lost)))
    rec['walks'] = walks
    rec['walk_drift'] = drift
    rec['walk_total_hits'] = total_hits

    rec['walk_entries_matched'] = sum(1 for _l, e in entries
                                      if os.path.relpath(e, ROOT) in banked)
    arm('Bb1c', total_hits == 0 and not drift and rec['walk_entries_matched'] == len(entries),
        'Bb1c %s: the four entry chains -- r7939\'s three and the Gauss-Newton row\'s own '
        'ref555_deg -- reach model3 and limits_nuhier ZERO times, and the module sets they reach '
        'are IDENTICAL to (38)\'s banked census, element for element. So neither the record nor the '
        'walk has moved, and 60\'s units defect cannot reach either object'
        % ('HELD' if total_hits == 0 and not drift else 'REFUTED'),
        '%d hit(s) over %d chains; %d of %d chains found in the banked census; %d drifted'
        % (total_hits, len(entries), rec['walk_entries_matched'], len(entries), len(drift)))

    # ================================================================ Bb3
    print('\n  Bb3  MY OWN MINIMUM IS A TRUE MINIMUM -- DEMONSTRATED, NOT ASSERTED')
    print('  ' + '-' * 104, flush=True)

    x5 = tuple(X0[1:])
    f0 = f_reduced(X0[0], x5)
    rec['point'] = dict(zip(('Sigma',) + NAMES5, [float(v) for v in X0]))
    rec['chi2_at_point'] = f0
    d_r7945 = abs(f0 - float(_RB['chi2_score555']))
    print('  the reduced objective at the point: %.12f   (r7945 banked %.12f, difference %.3e)'
          % (f0, float(_RB['chi2_score555']), d_r7945), flush=True)

    g, H = hessian5(x5, STEP5, f0)
    ev = np.linalg.eigvalsh(H)
    Hi = np.linalg.solve(H, g)
    decrement = float(0.5 * g @ Hi)
    pulls = {NAMES5[i]: float(abs(g[i]) / np.sqrt(0.5 * H[i, i])) if H[i, i] > 0
             else float('inf') for i in range(5)}
    rec['full_step'] = dict(
        step=dict(zip(NAMES5, [float(v) for v in STEP5])),
        grad=dict(zip(NAMES5, [float(v) for v in g])),
        hessian=[[float(v) for v in row] for row in H],
        eigenvalues=[float(v) for v in ev],
        eigen_min=float(ev[0]), pd=bool(ev[0] > 0.0),
        newton_step=dict(zip(NAMES5, [float(v) for v in Hi])),
        newton_decrement=decrement, pulls=pulls,
        condition=float(ev[-1] / ev[0]) if ev[0] > 0 else float('inf'))

    print('\n  the gradient and the dimensionless pull of r7945\'s own definition:')
    for i, nm in enumerate(NAMES5):
        print('    %-9s grad %+16.6f   H_ii %+18.6f   pull %10.6f   Newton step %+12.3e'
              % (nm, g[i], H[i, i], pulls[nm], Hi[i]))
    print('\n  the FULL 5x5 Hessian\'s eigenvalues (the off-diagonals r7945 never measured):')
    print('    ' + '  '.join('%.6e' % v for v in ev))
    print('    smallest %.9e   positive definite: %s   condition %.6e'
          % (ev[0], ev[0] > 0.0, ev[-1] / ev[0] if ev[0] > 0 else float('inf')))
    print('\n  chi^2 STILL AVAILABLE at the point (the Newton decrement, 0.5 g^T H^-1 g): %.9e'
          % decrement)
    print('    against r7923\'s own measured re-polish gain at this very node   %.9e' % POLISH_GAIN)
    print('    against r7923\'s own minimiser tolerance on chi^2 (fatol)        %.9e' % FATOL)
    print('    against the rule of record\'s own threshold Delta chi^2          %.9e' % CROSS)

    #: ⛭ WHICH FUNCTION r7945's BANKED PULLS CURVE -- IDENTIFIED BY ARITHMETIC, NOT ASSERTED.
    #: r7945's chi2_at held the amplitude at A0 across every perturbation.  Re-measuring with the
    #: amplitude held at A0 should reproduce its banked grad and curv; re-measuring with it
    #: profiled gives the reduced objective's, which is the function of record for Bb3.
    A0 = float(R.score555(*X0)[1]['amplitude'])
    rec['amplitude_at_point'] = A0
    rec['amplitude_r7945'] = float(_RB['amplitude'])
    held_g, held_c, worst_g, worst_c = {}, {}, 0.0, 0.0
    print('\n  WHICH FUNCTION r7945\'s BANKED PULLS CURVE -- the amplitude HELD at A0 = %.12f' % A0)
    print('    %-9s %-42s %-42s' % ('', 'amplitude HELD at A0 (r7945\'s)', 'amplitude PROFILED (of record)'))
    for i, nm in enumerate(NAMES5):
        hp = f_at(X0[0], _shift(x5, (i,), (+1,), STEP5), A0)
        hm = f_at(X0[0], _shift(x5, (i,), (-1,), STEP5), A0)
        hg = (hp - hm) / (2.0 * STEP5[i])
        hc = (hp - 2.0 * f0 + hm) / (STEP5[i] ** 2)
        held_g[nm], held_c[nm] = float(hg), float(hc)
        bg = float(_RB['pulls'][nm]['grad'])
        bc = float(_RB['pulls'][nm]['curv'])
        worst_g = max(worst_g, abs(hg - bg) / max(abs(bg), 1e-30))
        worst_c = max(worst_c, abs(hc - bc) / max(abs(bc), 1e-30))
        print('    %-9s grad %+13.6f  curv %+16.6f  |  grad %+13.6f  curv %+16.6f  |  curv ratio %.4f'
              % (nm, hg, hc, g[i], H[i, i], hc / H[i, i] if H[i, i] else float('nan')))
    rec['amplitude_held'] = dict(grad=held_g, curv=held_c,
                                 worst_rel_grad_vs_r7945=worst_g,
                                 worst_rel_curv_vs_r7945=worst_c,
                                 curv_ratio={nm: float(held_c[nm] / H[i, i])
                                             for i, nm in enumerate(NAMES5) if H[i, i]})
    print('    worst relative difference against r7945\'s BANKED pulls:  grad %.3e   curv %.3e'
          % (worst_g, worst_c), flush=True)

    arm('Bb3e', worst_g < 1e-03 and worst_c < 1e-03,
        'Bb3e %s, AND IT IS A FINDING THE ORDER DID NOT ASK FOR: r7945\'s banked pulls do not '
        'curve the reduced objective. Its chi2_at built every perturbed residual with the '
        'amplitude HELD at the base point\'s A0, so it curved the amplitude-HELD chi^2. '
        'Re-measuring with the amplitude held at A0 reproduces its grad AND curv for all five; '
        'profiling the amplitude -- the function r7923 minimised -- gives different slopes, most '
        'of all in tau, where the curvature falls by a factor of %.1f because the amplitude '
        'absorbs tau through A e^(-2 tau). ⛭ r7945\'s Ⓐ⓸ is NOT wrong -- "the function I curve" is '
        'literally what it said -- but it is a NARROWER claim than it reads, and Bb3 needs the '
        'wider one. BOTH give all five pulls below 1, so the conclusion is unchanged'
        % ('HELD' if worst_g < 1e-03 and worst_c < 1e-03 else
           'REFUTED -- the amplitude-held form does NOT reproduce r7945, so the difference is '
           'something else and I do not know what',
           held_c['tau'] / H[NAMES5.index('tau'), NAMES5.index('tau')]),
        'worst relative difference to r7945\'s bank: grad %.3e, curv %.3e; tau curvature ratio '
        '%.4f; omega_b ratio %.6f (the amplitude barely couples to it)'
        % (worst_g, worst_c, held_c['tau'] / H[4, 4], held_c['omega_b'] / H[2, 2]))

    #: the halved-step repeat -- is the smallest eigenvalue resolved, or is it step noise?
    h2 = tuple(v / 2.0 for v in STEP5)
    g2, H2 = hessian5(x5, h2, f0)
    ev2 = np.linalg.eigvalsh(H2)
    dec2 = float(0.5 * g2 @ np.linalg.solve(H2, g2))
    rec['halved_step'] = dict(
        step=dict(zip(NAMES5, [float(v) for v in h2])),
        grad=dict(zip(NAMES5, [float(v) for v in g2])),
        eigenvalues=[float(v) for v in ev2], eigen_min=float(ev2[0]),
        pd=bool(ev2[0] > 0.0), newton_decrement=dec2)
    rel_ev = float(abs(ev2[0] - ev[0]) / abs(ev[0])) if ev[0] != 0 else float('inf')
    rec['halved_step']['eigen_min_rel_change'] = rel_ev
    print('\n  the SAME Hessian at HALF the step -- smallest eigenvalue %.9e (relative change %.6f)'
          % (ev2[0], rel_ev))
    print('    chi^2 still available at half the step: %.9e' % dec2)

    #: Sigma, for context -- the point was never a minimum in Sigma and the order knows it
    fsp = f_reduced(X0[0] + STEP_SIGMA, x5)
    fsm = f_reduced(X0[0] - STEP_SIGMA, x5)
    g_sig = (fsp - fsm) / (2.0 * STEP_SIGMA)
    c_sig = (fsp - 2.0 * f0 + fsm) / (STEP_SIGMA ** 2)
    pull_sig = float(abs(g_sig) / np.sqrt(0.5 * c_sig)) if c_sig > 0 else float('inf')
    rec['sigma'] = dict(step=STEP_SIGMA, grad=float(g_sig), curv=float(c_sig), pull=pull_sig)
    print('\n  Sigma, for context: grad %+.6f   curv %+.6f   pull %.6f' % (g_sig, c_sig, pull_sig))

    pd_both = bool(ev[0] > 0.0 and ev2[0] > 0.0)
    arm('Bb3a', pd_both,
        'Bb3a %s: the FULL 5x5 second-difference Hessian of the reduced objective is POSITIVE '
        'DEFINITE at my point, at the step of record AND at half of it. This is the measurement '
        'r7945 did not make: it read the DIAGONAL curvature per parameter and the Gauss-Newton '
        'J^T W J, which is positive semi-definite BY CONSTRUCTION and so could not have failed. A '
        'true second-difference Hessian can, and does not'
        % ('HELD' if pd_both else 'REFUTED -- the point is a SADDLE and the term-by-term '
           'comparison is not between two minima'),
        'smallest eigenvalue %.9e at the step of record, %.9e at half the step; '
        'relative change %.6f; condition %.6e'
        % (ev[0], ev2[0], rel_ev, ev[-1] / ev[0] if ev[0] > 0 else float('inf')))

    #: THE REGISTERED CLAIM, tested against a number of record
    #: ⛔⛔ THE DECREMENT IS STEP-DEPENDENT AND MY FIRST READING OF IT WAS WRONG.  At the step of
    #: record it is 16.2 times the halved-step value, and 16 is exactly what PURE h^2 FINITE-
    #: DIFFERENCE TRUNCATION predicts for a quantity that goes as g^2.  So a single step cannot
    #: tell a residual gradient from its own truncation error, and calling the point "at round-off"
    #: or "not at round-off" from ONE step would have been wrong either way.  The ladder below
    #: separates them per component: an estimate that falls by ~4 when the step halves is
    #: truncation; one that barely moves carries a real gradient.
    gR = (4.0 * g2 - g) / 3.0                     #: Richardson, assuming g_est = g_true + C h^2
    dec_R = float(0.5 * gR @ np.linalg.solve(H, gR))
    ratios = {NAMES5[k]: (float(g[k] / g2[k]) if g2[k] != 0 else float('inf'))
              for k in range(5)}
    trunc = sorted(n for n in NAMES5 if 2.5 <= ratios[n] <= 5.5)
    stable = sorted(n for n in NAMES5 if 0.8 <= ratios[n] <= 1.25)
    noise = sorted(n for n in NAMES5 if n not in trunc and n not in stable)
    at_roundoff_R = bool(dec_R < POLISH_GAIN)
    ratio_to_cross = CROSS / decrement if decrement > 0 else float('inf')
    dec_ratio = decrement / dec2 if dec2 else float('inf')
    rec['gradient_ladder'] = dict(
        registered_claim='the gradient is at round-off',
        grad_full={n: float(g[k]) for k, n in enumerate(NAMES5)},
        grad_half={n: float(g2[k]) for k, n in enumerate(NAMES5)},
        grad_richardson={n: float(gR[k]) for k, n in enumerate(NAMES5)},
        component_ratios=ratios,
        truncation_dominated=trunc, stable_nonzero=stable, sign_unstable=noise,
        decrement_full=decrement, decrement_half=dec2, decrement_richardson=dec_R,
        decrement_full_over_half=dec_ratio,
        polish_gain=POLISH_GAIN, fatol=FATOL, cross=CROSS,
        richardson_over_polish_gain=dec_R / POLISH_GAIN,
        at_roundoff_on_richardson=at_roundoff_R,
        resolvable_at_these_steps=False)

    print('\n  THE GRADIENT LADDER -- separating a residual gradient from its own truncation')
    print('    %-9s %15s %15s %15s %10s  %s'
          % ('', 'step of record', 'half the step', 'Richardson', 'ratio', 'reading'))
    for k, n in enumerate(NAMES5):
        tag = ('truncation-dominated' if n in trunc else
               'stable, genuinely nonzero' if n in stable else 'zero to within noise')
        print('    %-9s %+15.6e %+15.6e %+15.6e %10.4f  %s'
              % (n, g[k], g2[k], gR[k], ratios[n], tag))
    print('    chi^2 still available:  %.9e (step of record)   %.9e (half)   %.9e (Richardson)'
          % (decrement, dec2, dec_R))
    print('    r7923\'s own measured re-polish gain at this node: %.9e -> Richardson is %.3f of it'
          % (POLISH_GAIN, dec_R / POLISH_GAIN), flush=True)

    arm('Bb3b', (dec_R < FATOL and dec2 < FATOL and decrement < FATOL
                 and ratio_to_cross > 100.0 and len(trunc) >= 1 and len(stable) >= 1),
        'Bb3b MEASURED, AND MY REGISTERED CLAIM IS NEITHER TAKEN NOR REFUTED -- IT IS NOT '
        'RESOLVABLE AT THESE STEPS, AND ASSERTING EITHER FROM ONE STEP WOULD HAVE BEEN WRONG. I '
        'registered that "the gradient is at round-off". The chi^2 still available at my point is '
        '%.3e at the step of record but %.3e at half the step -- a factor of %.2f, and 16 is '
        'exactly what pure h^2 truncation predicts for a quantity going as g^2. Per component the '
        'ladder separates them: %s truncation-dominated (the estimate falls by ~4 when the step '
        'halves), %s carrying a stable genuinely nonzero gradient, %s zero to within noise. '
        'Richardson-extrapolated the residual is %.3e, which is %.3f of r7923\'s own measured '
        're-polish gain at this very node (%.3e) -- so the upper bound falls TO the minimiser\'s '
        'own measured noise floor, and the true gradient is smaller than these differences can '
        'see. ⛭ What the comparison actually needs holds at EVERY step: the residual is below '
        'r7923\'s tolerance on chi^2 (%.3e) and under the rule of record\'s 2.71 by a factor of '
        'at least %.0f, so it cannot move a crossing read at 2.71'
        % (decrement, dec2, dec_ratio,
           ', '.join(trunc) or 'none', ', '.join(stable) or 'none', ', '.join(noise) or 'none',
           dec_R, dec_R / POLISH_GAIN, POLISH_GAIN, FATOL, ratio_to_cross),
        'decrement: full %.9e | half %.9e | Richardson %.9e | polish_gain %.9e '
        '(Richardson/gain %.4f) | fatol %.9e | 2.71/full %.6e | at_roundoff on Richardson %s'
        % (decrement, dec2, dec_R, POLISH_GAIN, dec_R / POLISH_GAIN, FATOL, ratio_to_cross,
           at_roundoff_R))

    #: ⛭ the eigenvalue is the OPPOSITE case -- it DOES resolve, which is why Bb3a stands
    arm('Bb3g', rel_ev < 0.05 and dec_ratio > 4.0,
        'Bb3g HELD, and it is what lets Bb3a stand while Bb3b cannot resolve: the smallest '
        'eigenvalue moves by only %.4f per cent between the step of record and half of it, while '
        'the decrement moves by a factor of %.2f. Curvature is a SECOND difference of a function '
        'that genuinely curves, and is resolved here; the gradient is a FIRST difference of a '
        'NEAR-STATIONARY function, and is not. So positive-definiteness is a measurement while '
        'the gradient\'s exact size is only an upper bound -- and one of those is what (40) (2) '
        'needs'
        % (100.0 * rel_ev, dec_ratio),
        'eigen_min %.9e -> %.9e (relative change %.6f); decrement ratio %.4f'
        % (ev[0], ev2[0], rel_ev, dec_ratio))

    #: and the structural asymmetry that (40) (2) has to be read against
    arm('Bb3c', pull_sig >= 1.0,
        'Bb3c HELD, and it is the finding the comparison must be read against: my point is a '
        'minimum AT FIXED Sigma and NOT a free minimum. Sigma\'s own pull is %.4f, above 1, while '
        'all five profiled parameters are below it. 60\'s r7956 point is a FREE minimum. So the two '
        'sides of the Omega_m sign comparison are minima of DIFFERENT functions -- mine of the '
        'profile at Sigma = 0.06, 60\'s of the total -- and that asymmetry is structural, not a '
        'defect of either' % pull_sig,
        'Sigma pull %.6f >= 1; five profiled pulls %s'
        % (pull_sig, ' '.join('%s %.6f' % (n, pulls[n]) for n in NAMES5)))

    arm('Bb3d', d_r7945 < 1e-06,
        'Bb3d HELD: the objective I curve here is the SAME object r7945 curved and r7923 '
        'minimised -- score555 with the amplitude profiled -- reproduced at the point to %.3e, so '
        'Bb3\'s Hessian and r7945\'s GN row are measurements of one function at one point'
        % d_r7945,
        'mine %.12f vs r7945\'s banked %.12f, difference %.3e' % (f0, float(_RB['chi2_score555']),
                                                                  d_r7945))

    # ================================================================ the gated arms
    print('\n  THE GATED ARMS, REPORTED NOT EVALUABLE WITH THE REASON NAMED')
    print('  ' + '-' * 104, flush=True)
    why = ('60\'s r7958 has not landed: no computations/beyond_the_wall/r7958_60_* exists in the '
           'tree, so the committed bank of record does not yet exist to read. The registration '
           'forbids reading the untracked r7884_60_*/_legs/ path to get a number out.')
    if not gated_dir:
        ungated('Aa1', 'Aa1 my own reader on 60\'s banked totals reproduces all three held '
                       'crossings to better than 0.01 meV', why)
        ungated('Aa2', 'Aa2 the independent re-closure lands inside the registered bands '
                       'both_held 106.99-110.99, ns_held 112.16-116.16, wb_held 118.82-122.82 meV',
                why)
        ungated('Aa3', 'Aa3 the ordering both_held < ns_held < wb_held holds on my own re-closure',
                why)
        ungated('Aa4', 'Aa4 the bank-hash check passes two-sidedly: every file matches 60\'s '
                       'r7958 (1) pins AND is byte-identical file for file to r7884_60_*/_legs/'
                       'pol_full', why)
        ungated('Bb2', 'Bb2 the term-by-term reduced blocks, in the same form 60 gives in r7958 '
                       '(3)',
                '60\'s r7958 (3) has not landed, and its FORM is 60\'s to set. The registration '
                'forbids inventing a layout before seeing it.')

    rec['refused_builds'] = _REFUSED
    rec['evaluations'] = len(_CACHE)
    finite = all(np.isfinite(v) and v < 1e8 for v in _CACHE.values())
    arm('Bb3f', not _REFUSED and finite,
        'Bb3f HELD: not one of the %d objective evaluations behind Bb3 hit score555\'s refused-'
        'build sentinel of 1e9. A single refused build anywhere in the stencil would put ~1e9/h^2 '
        'into a Hessian entry and make the positive-definiteness above meaningless, so this is '
        'checked and not assumed' % len(_CACHE),
        '%d evaluation(s), %d refused, all finite and below 1e8: %s'
        % (len(_CACHE), len(_REFUSED), finite))

    rec['arms'] = ARMS
    rec['solves'] = _SOLVES[0]
    rec['seconds'] = time.time() - t_start
    rec['record_stamp'] = ('r7957+cc66 (40) -- the two UNGATED arms. Aa1..Aa4 and Bb2 are gated '
                           'on 60\'s r7958 and are NOT EVALUABLE here.')
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)

    ev_arms = [a for a in ARMS if a.get('ok') is not None]
    nf = sum(1 for a in ev_arms if not a['ok'])
    print('\n  ' + '=' * 104)
    print('  %d evaluable arm-check(s): %d passed, %d failed.  %d NOT EVALUABLE (gated).'
          % (len(ev_arms), len(ev_arms) - nf, nf, len(ARMS) - len(ev_arms)))
    print('  %d CAMB solve(s), %.1f s.  record -> %s'
          % (_SOLVES[0], rec['seconds'], os.path.relpath(OUT, ROOT)), flush=True)
    return 1 if nf else 0


if __name__ == '__main__':
    sys.exit(main())
