# -*- coding: utf-8 -*-
"""r7999+cc66 (57) ① -- THE REFERENCE'S TWO HALVES, AND WHICH ONE SETS THE 33.98.

COMPUTES: nothing.  This receipt forms no profile, no crossing, no vertex and no split.  It reads
`r7999_cc66_*/halves.json`, which `read_halves.py` wrote from the sixteen banked nodes, and pins
every figure the INDEX row and `FOR_66.md` print by COMPARISON against that record.

SCOPE
  * does NOT solve a spectrum, re-minimise a node or re-profile anything;
  * does NOT move the limit of record (`213.48` meV, `r7997`) or the reference's own `33.980256`;
  * does NOT claim the two halves add: they double-count `chi2_tau + chi2_bao` BY CONSTRUCTION, as
    `PREDICTION.md` registered before the run, and the arm that compared each half's `d chi2` with
    the full profile's is recorded below as REFUTED, with the reason.

** THE ORDER'S QUESTION, ANSWERED. **  `69`'s (57) ① asked whether the reference's `33.98` is set by
its CMB half or by lensing.  The CMB half alone crosses at `41.44` meV -- `1.22` times the full
reference -- and lensing alone at `383.83` meV, `11.30` times it.  **The reference's limit is its CMB
half's limit**, which is the direction `60`'s `+80.0 / -9.0` instrument split predicted.

⛭ **AND THE LENSING HALF IS NOT A LIMIT AT ALL OVER THE RANGE THAT MATTERS.**  Its `d chi2` spans
`0.0737` across `0 -> 0.200` eV, its minimum node sits at `Sigma = 0.100` eV rather than at zero, and
its minima wander to a CMB `chi2` of `6892.66` -- which is exactly the freedom that dropping TT/TE/EE
from the objective buys.  Its `383.83` meV is where that flatness ends, not where a constraint bites.

⛔ **ONE REGISTERED READ IS REFUTED, AND IT IS MINE, NOT THE DATA'S.**  Read (h) registered that each
half's `d chi2` is at most the full profile's plus `0.05` at every common node.  It fails at ONE node:
the lensing half at `Sigma = 0` is `0.073701` against the full profile's `0.000000`.  The read
presumed a COMMON MINIMUM.  `d chi2` is measured from each profile's own minimum, and the lensing
half's is at `0.100` eV, so at zero it is above its own floor while the full profile is at its.  The
figure is right; the bar was wrong, and it is recorded as refuted rather than reinterpreted.

    python3 receipts/P15_CR_cosmology/P15_the_references_crossing_is_set_by_its_cmb_half_and_lensing_alone_is_eleven_times_looser_and_nearly_flat.py
"""
import glob
import io
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
D = glob.glob(os.path.join(BW, 'r7999_cc66_*'))[0]
J = json.load(io.open(os.path.join(D, 'halves.json'), encoding='utf-8'))

CMB, LENS = J['halves']['cmb'], J['halves']['lens']
FULL = dict(zip(J['full_profile']['nodes'], J['full_profile']['delta']))
REF = J['reference_crossing_meV']

#: ** `_failed`, not the name this receipt first used: a failure path the corpus's own rule
#: cannot SEE is one the ASSERTION CENSUS counts as absent.  `corpus/acting_check.py`'s
#: COLLECT reads `fail\w*\.append(` and its EXPLICIT reads a bare `SystemExit(1)`; this
#: receipt collected into a list named otherwise and exited on a conditional SystemExit, so
#: the census read it as 1-of-1373 carrying NO check -- CI's real finding about a real gap.
_ran, _failed = [], []


def arm(name, ok, got=None):
    """COUNT THE GATES THAT RAN; DO NOT TYPE THE NUMBER -- 60's own note, kept."""
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    _ran.append(name)
    if not ok:
        _failed.append(name)
    return bool(ok)


print(__doc__)
print('=' * 104)

# -- what was read, and that it is the reference's own object ------------------------------------
arm('A1 the record is this pass`s own, both halves present, every node converged on its tolerances',
    J['revision'] == 'r7999' and J['node'] == 'cc66'
    and len(CMB['nodes']) == 7 and len(LENS['nodes']) == 9
    and CMB['converged'] == 7 and LENS['converged'] == 9
    and not any(CMB['hit_maxfev']) and not any(LENS['hit_maxfev']),
    '%d + %d node(s), max nfev %d' % (len(CMB['nodes']), len(LENS['nodes']),
                                      max(max(CMB['nfev']), max(LENS['nfev']))))
arm('A2 each half keeps the terms registered before the run -- the tau prior and BAO in BOTH, which '
    'is why no arm here adds them',
    CMB['kept'] == ['chi2_cmb', 'chi2_tau', 'chi2_bao']
    and LENS['kept'] == ['chi2_lens', 'chi2_tau', 'chi2_bao'],
    '%s | %s' % ('+'.join(CMB['kept']), '+'.join(LENS['kept'])))
arm('A3 the reference being compared against is r7939`s banked 33.980256 meV, cited and not '
    're-measured here',
    math.isclose(REF, 33.980256063513636, rel_tol=1e-12, abs_tol=1e-12), '%.9f meV' % REF)
arm('A4 the crossing level is the 2.71 the whole record reads 95 per cent at',
    math.isclose(J['cross'], 2.71, rel_tol=1e-12, abs_tol=1e-12), '%.2f' % J['cross'])

# -- (a) the CMB half --------------------------------------------------------------------------
print()
arm('B1 the CMB half`s 95 per cent crossing is 41.439087 meV',
    math.isclose(CMB['crossing_meV'], 41.439087, rel_tol=1e-06, abs_tol=1e-06),
    '%.6f meV' % CMB['crossing_meV'])
arm('B2 which is ABOVE the reference`s own 33.980256 and inside the registered 34-250 meV band -- '
    'dropping the lensing bandpowers can only remove constraining power',
    CMB['crossing_meV'] > REF and 34.0 <= CMB['crossing_meV'] <= 250.0,
    '%.4f meV, %.4f times the reference' % (CMB['crossing_meV'], CMB['crossing_meV'] / REF))
arm('B3 and it is only 1.2195 times the full reference, so the CMB half carries nearly the whole '
    'limit on its own',
    math.isclose(CMB['crossing_meV'] / REF, 1.21951, rel_tol=1e-04, abs_tol=1e-04),
    '%.5f' % (CMB['crossing_meV'] / REF))
arm('B4 (d) its minimum node is at Sigma = 0 and every parabolic vertex is BELOW zero, as '
    'registered -- an extrapolation, reported with its sign and not clipped',
    math.isclose(CMB['min_at_eV'], 0.0, rel_tol=1e-12, abs_tol=1e-12)
    and all(v < 0.0 for v in CMB['vertices_meV'].values()),
    'min %.3f eV, vertices %s' % (CMB['min_at_eV'],
                                  ', '.join('%s:%+.4f' % (k, v)
                                            for k, v in sorted(CMB['vertices_meV'].items()))))
arm('B5 and the four-node vertex is -56.2493 meV',
    math.isclose(CMB['vertices_meV']['4'], -56.2493, rel_tol=1e-05, abs_tol=1e-04),
    '%+.4f meV' % CMB['vertices_meV']['4'])

# -- (b) the lensing half ------------------------------------------------------------------------
print()
arm('C1 the lensing half`s 95 per cent crossing is 383.826654 meV',
    math.isclose(LENS['crossing_meV'], 383.826654, rel_tol=1e-06, abs_tol=1e-06),
    '%.6f meV' % LENS['crossing_meV'])
arm('C2 (b) above the registered 100 meV, and 11.2956 times the reference -- lensing alone is the '
    'weaker half by an order of magnitude',
    LENS['crossing_meV'] > 100.0
    and math.isclose(LENS['crossing_meV'] / REF, 11.29560, rel_tol=1e-04, abs_tol=1e-04),
    '%.4f times' % (LENS['crossing_meV'] / REF))
arm('C3 (c) THE ORDER`S QUESTION: the CMB half lands 7.4588 meV from the reference and the lensing '
    'half 349.8464 -- the reference`s 33.98 is set by its CMB half, not by lensing',
    abs(CMB['crossing_meV'] - REF) < abs(LENS['crossing_meV'] - REF)
    and math.isclose(abs(CMB['crossing_meV'] - REF), 7.45883, rel_tol=1e-04, abs_tol=1e-04)
    and math.isclose(abs(LENS['crossing_meV'] - REF), 349.84640, rel_tol=1e-04, abs_tol=1e-04),
    '%.4f vs %.4f meV away' % (abs(CMB['crossing_meV'] - REF), abs(LENS['crossing_meV'] - REF)))
_flat = max(d for n, d in zip(LENS['nodes'], LENS['delta']) if float(n) <= 0.200)
arm('C4 and over 0 -> 0.200 eV the lensing half`s whole d chi2 range is 0.073701 -- flat against a '
    '2.71 bar, so its crossing is where the flatness ends and not where a constraint bites',
    math.isclose(_flat, 0.073701, rel_tol=1e-05, abs_tol=1e-06) and _flat < 0.1
    and math.isclose(float(LENS['nodes'][5]), 0.200, rel_tol=1e-12, abs_tol=1e-12),
    'range %.6f over the first five nodes' % _flat)
_worst_cmb = max(r for r in LENS['full_total_at_each'])
arm('C5 and the lensing half`s minima wander to a FULL total of 6920.1643 -- the freedom that '
    'dropping TT/TE/EE from the objective buys, recorded rather than hidden',
    math.isclose(_worst_cmb, 6920.164307, rel_tol=1e-06, abs_tol=1e-04),
    'worst full total %.4f' % _worst_cmb)

# -- (e) the registered read on the lensing half`s minimum, REFUTED AT ITS OWN EDGE ----------------
print()
arm('D1 (e) REFUTED AT ITS OWN EDGE: the registered band was "Sigma = 0 or interior BELOW 0.10 eV" '
    'and the minimum node is AT 0.100 eV -- the edge, not below it',
    math.isclose(LENS['min_at_eV'], 0.100, rel_tol=1e-12, abs_tol=1e-12)
    and not (LENS['min_at_eV'] < 0.100),
    'min at %.3f eV, the registered edge exactly' % LENS['min_at_eV'])
arm('D2 (e) and its positive vertices are ABOVE the registered 0.10 eV too, so that clause is '
    'refuted as well: +138.7626 and +147.4587 meV on five and six nodes',
    all(v > 100.0 for k, v in LENS['vertices_meV'].items() if v > 0)
    and math.isclose(LENS['vertices_meV']['5'], 138.7626, rel_tol=1e-05, abs_tol=1e-04)
    and math.isclose(LENS['vertices_meV']['6'], 147.4587, rel_tol=1e-05, abs_tol=1e-04),
    'vertices %s' % ', '.join('%s:%+.4f' % (k, v) for k, v in sorted(LENS['vertices_meV'].items())))

# -- (f), (g), (i) the first segment ---------------------------------------------------------------
print()
_c = CMB['first_segment']
arm('E1 (f) first segment of the CMB half: the CMB term supplies +0.392257 of the rise, the largest '
    'of the three in absolute value, and 0.8423 of the summed rise -- above the registered 0.50',
    math.isclose(_c['CMB']['rise'], 0.392257, rel_tol=1e-05, abs_tol=1e-06)
    and math.isclose(_c['CMB']['share'], 0.842332, rel_tol=1e-04, abs_tol=1e-05)
    and _c['CMB']['share'] >= 0.50
    and abs(_c['CMB']['rise']) > max(abs(_c['BAO']['rise']), abs(_c['tau']['rise'])),
    '%+.6f (%.4f of the rise)' % (_c['CMB']['rise'], _c['CMB']['share']))
arm('E2 and BAO supplies +0.073543 of it, the second of the three',
    math.isclose(_c['BAO']['rise'], 0.073543, rel_tol=1e-05, abs_tol=1e-06),
    '%+.6f' % _c['BAO']['rise'])
_l = LENS['first_segment']
arm('E3 (g) first segment of the lensing half: the lensing term is the largest of the three in '
    'absolute value at 0.006337 and 0.6787 of the summed change -- BUT THE SEGMENT IS A FALL, NOT A '
    'RISE, because this half`s minimum is at 0.100 and not at zero',
    abs(_l['lensing']['rise']) > max(abs(_l['BAO']['rise']), abs(_l['tau']['rise']))
    and _l['lensing']['share'] >= 0.50
    and _l['lensing']['rise'] < 0.0
    and math.isclose(_l['lensing']['rise'], -0.006337, rel_tol=1e-04, abs_tol=1e-06)
    and math.isclose(_l['lensing']['share'], 0.678662, rel_tol=1e-05, abs_tol=1e-06),
    '%+.6f (%.4f), the half FALLS across it' % (_l['lensing']['rise'], _l['lensing']['share']))
arm('E4 (i) the tau prior is the smallest of the three by absolute change on the first segment in '
    'BOTH halves, as it was on the full profile at r7975',
    abs(_c['tau']['rise']) < min(abs(_c['CMB']['rise']), abs(_c['BAO']['rise']))
    and abs(_l['tau']['rise']) < min(abs(_l['lensing']['rise']), abs(_l['BAO']['rise'])),
    'CMB half %+.6f, lensing half %+.6f' % (_c['tau']['rise'], _l['tau']['rise']))

# -- (h) the read that is refuted, and why ---------------------------------------------------------
print()
_over = [(n, d, FULL[n]) for n, d in zip(LENS['nodes'], LENS['delta'])
         if n in FULL and d > FULL[n] + 0.05]
_cmb_ok = all(d <= FULL[n] + 0.05 for n, d in zip(CMB['nodes'], CMB['delta']) if n in FULL)
arm('F1 (h) REFUTED, AT EXACTLY ONE NODE, AND THE BAR WAS MINE: the lensing half at Sigma = 0 reads '
    '0.073701 against the full profile`s 0.000000. The read presumed a COMMON MINIMUM; d chi2 is '
    'measured from each profile`s own, and this half`s is at 0.100 eV',
    len(_over) == 1 and _over[0][0] == '0.000'
    and math.isclose(_over[0][1], 0.073701, rel_tol=1e-05, abs_tol=1e-06),
    '%d node(s) over, at Sigma %s by %+.6f' % (len(_over), _over[0][0],
                                               _over[0][1] - _over[0][2] - 0.05))
arm('F2 and the CMB half, whose minimum IS the full profile`s, satisfies that same bar at every '
    'common node -- which is what shows the refutation is the bar`s and not the halves`',
    _cmb_ok, 'largest excess %+.6f'
    % max(d - FULL[n] for n, d in zip(CMB['nodes'], CMB['delta']) if n in FULL))
arm('F3 and the full profile`s nodes are r7939`s and r7975`s own, cited and not recomputed here',
    math.isclose(FULL['0.030'], 2.281614, rel_tol=1e-06, abs_tol=1e-06)
    and math.isclose(FULL['0.100'], 9.711180, rel_tol=1e-06, abs_tol=1e-06),
    '0.030 -> %.6f, 0.100 -> %.6f' % (FULL['0.030'], FULL['0.100']))

# -- FAILABILITY ------------------------------------------------------------------------------
print()
P = os.path.join(D, 'halves.json')
_raw = io.open(P, 'rb').read()
_n = len(_raw)
_d = json.loads(_raw.decode('utf-8'))
_d['halves']['cmb']['crossing_meV'] = 999.0
io.open(P, 'w', encoding='utf-8').write(json.dumps(_d, indent=1, sort_keys=True,
                                                   ensure_ascii=False, default=float))
_moved = json.load(io.open(P, encoding='utf-8'))
_bites = not math.isclose(_moved['halves']['cmb']['crossing_meV'], 41.439087,
                          rel_tol=1e-06, abs_tol=1e-06)
io.open(P, 'wb').write(_raw)
_back = io.open(P, 'rb').read()
arm('Z1 the pins are FAILABLE: moving the recorded CMB-half crossing breaks B1, and the record is '
    'restored byte for byte afterwards',
    _bites and _back == _raw and len(_back) == _n,
    'pin bit, %d bytes restored identically' % _n)

print()
print('  %d arm(s) ran, %d failed' % (len(_ran), len(_failed)))
if _failed:
    for b in _failed:
        print('    FAILED: %s' % b)
    raise SystemExit(1)
raise SystemExit(0)
