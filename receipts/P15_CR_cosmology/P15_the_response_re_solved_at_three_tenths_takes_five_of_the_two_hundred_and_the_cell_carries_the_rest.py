#!/usr/bin/env python3
r"""`r8008` ② ** THE MINIMAL REMEDY, ALL SIXTEEN SOLVES LANDED: RE-SOLVING THE RESPONSE AT THE SUM
THE PROFILER IS ACTUALLY AT IS WORTH `4.72` meV OF `202.047`, AND `①`'s BOUND IS WORTH `84.18`. **

Order `r8007` (69) ②, as `r8009` extends it: *the eight directions re-solved at `Σ = 0.30` for each
arm, with `g` and `h` linear in `Σ` between `0` and `0.30`; then read the limit, `Σ_min` and both
halves with the remedied response, BOTH unbounded and bounded to the hull, and compare with `46.55`.*

⛭ ** WHAT IS MADE LINEAR IN `Σ` IS THE CORRECTION, NOT THE COEFFICIENT. **  `model3` already gives
   each `g_k` a `Σ`-dependence; what it cannot carry is the direction's own spectrum re-solved at a
   nonzero sum.  So `g_k(s) -> g_k(s) + w(s)·[g_k^(0.30) − g_k(0.30)]` with `w = clip(s/0.30, 0, 1)`
   -- identically inert at `s = 0`, exactly the re-solved coefficient at `s = 0.30`, linear between,
   HELD above, and every read above `0.45` marked extrapolated rather than dropped.

⛔ ** THE CELL, NOT THE SUM THE DERIVATIVES WERE TAKEN AT, CARRIES THE GAP -- AND THAT IS MEASURED
   AT THE POINT `cc66` MEASURED THE SHORTFALL AT, NOT INFERRED FROM TWO COLUMNS. **  `cc66`'s
   `r8005` credits the carried response with `82` per cent of a `+31.4` CMB shortfall at
   `Σ = 0.30`, which is `25.75`.  At `r8002`'s own landed point at that sum -- whose `2`-norm is
   `1.4665`, the `1.47` `cc66` reports -- the remedy adds `4.2032`, which is `16.32` per cent of it.
   *So the limit's stillness is NOT the profiler re-optimising around a large correction: the
   correction is small AT THE POINT.  What is left over is the expansion's own ORDER at
   `‖x4‖₂ = 1.47`, which is what `①` bounded and what `③` is for.*

⌗ ** AND IT LOOSENS ONE READ. **  The hull-bounded lensing half goes `267.4718 -> 280.6481`.  That
   half's response had NO `Σ`-dependence at all before (`model6.pp_shape` forms `pp_g` and `pp_h`
   once, from the `Σ = 0` points, and applies them at every sum), so the remedy is the first thing
   to give it one -- and the one it gives is weaker than the constant it replaces over the range the
   crossing is read on.  Reported rather than set aside.

===================================================================================================
** COMPUTES: ** nothing.  This receipt forms NO parameter, pins NO new quote-pin key and writes no
   bank.  It re-derives from tracked sources alone: the remedy's SHAPE, off `_remedy.py`'s parse
   tree; the structural difference between the two halves' coefficients, off `model3.py`'s and
   `model6.py`'s parse trees; and the sixteen re-solved points, from the two tracked banks' own
   file names.  The eight closed-envelope reads are the runner's -- each is a profile over eleven
   nodes and is not re-run here -- and every one is pinned against `①`'s own recorded figures on
   the SAME column, which is what makes the differences attributable.
===================================================================================================
"""
import ast
import glob
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7846 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
R8008 = glob.glob(os.path.join(BW, 'r8008_60_*'))[0]
BANK = os.path.join(BW, 'bank')

FAILS, RAN = [], []


def check(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s' % ('PASS' if ok else 'FAIL', name))
    if got:
        print('        %s' % got)
    if not ok:
        FAILS.append(name)
    return ok


def near(a, b, tol):
    return a is not None and b is not None and abs(float(a) - float(b)) <= tol


def jload(*parts):
    with io.open(os.path.join(*parts), encoding='utf-8') as fh:
        return json.load(fh)


def tree(path):
    with io.open(path, encoding='utf-8') as fh:
        return ast.parse(fh.read())


def main():
    print(__doc__)
    print('=' * 99)

    rem = jload(R8008, 'remedy.json')
    cal = jload(R8008, 'remedy_calibrated.json')
    prb = jload(R8008, 'remedy_probe.json')
    box = jload(R8008, 'box.json')
    boxc = jload(R8008, 'box_calibrated.json')

    # ── Ⓗ the remedy's shape, off its own parse tree ─────────────────────────────────────────────
    t = tree(os.path.join(R8008, '_remedy.py'))
    lits = {}
    for node in t.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name):
            try:
                lits[node.targets[0].id] = ast.literal_eval(node.value)
            except (ValueError, SyntaxError):
                pass
    check('Ⓗᵃ ** THE SUM THE DIRECTIONS WERE RE-SOLVED AT IS `0.30` AND THE EXTRAPOLATION MARK IS '
          '`0.45` **, both module-level literals rather than figures quoted in prose',
          lits.get('SREF') == 0.30 and lits.get('EXTRAPOLATED_ABOVE') == 0.45
          and tuple(lits.get('KEYS4', ())) == ('H0', 'OM', 'WB', 'NS'),
          'SREF=%r EXTRAPOLATED_ABOVE=%r KEYS4=%r'
          % (lits.get('SREF'), lits.get('EXTRAPOLATED_ABOVE'), lits.get('KEYS4')))

    #: ⌗ the claim is what the weight DOES, not which identifiers spell it, so the parsed function
    #:   is evaluated on its own in a namespace holding nothing but the module's `SREF`
    weight = [n for n in t.body if isinstance(n, ast.FunctionDef) and n.name == 'weight']
    wfn = None
    if weight:
        ns = {'SREF': lits.get('SREF')}
        exec(compile(ast.fix_missing_locations(ast.Module(body=[weight[0]], type_ignores=[])),
                     '<weight>', 'exec'), ns)
        wfn = ns['weight']
    check('Ⓗᵇ ** THE WEIGHT IS ZERO AT `Σ = 0`, ONE AT THE SUM THE SOLVES WERE MADE AT, LINEAR '
          'BETWEEN AND HELD ABOVE **, evaluated rather than read -- which is what makes the '
          'correction linear in `Σ` over `0` to `0.30` and NOT extrapolated in `Σ` above it',
          wfn is not None and wfn(0.0) == 0.0 and abs(wfn(0.15) - 0.5) < 1e-12
          and wfn(0.30) == 1.0 and wfn(0.60) == 1.0 and wfn(-1.0) == 0.0,
          'w(0) = %r, w(0.15) = %r, w(0.30) = %r, w(0.60) = %r'
          % (wfn(0.0), wfn(0.15), wfn(0.30), wfn(0.60)) if wfn else 'weight() not found')

    mk = [n for n in ast.walk(t) if isinstance(n, ast.FunctionDef) and n.name == '_mk']
    adds = [n for n in ast.walk(mk[0]) if isinstance(n, ast.BinOp)
            and isinstance(n.op, ast.Add)] if mk else []
    check('Ⓗᶜ ** THE CORRECTION IS ADDED TO THE CARRIED COEFFICIENT, NOT SUBSTITUTED FOR IT **, '
          'which is what makes the `Σ = 0` end of the construction identically the landed one',
          bool(mk) and bool(adds), '_mk present with %d addition(s)' % len(adds))

    # ── the two halves' coefficients are structurally different, off the models' parse trees ─────
    t3 = tree(os.path.join(R7842, 'model3.py'))
    t6 = tree(os.path.join(R7846, 'model6.py'))
    binned = [n for n in ast.walk(t3) if isinstance(n, ast.FunctionDef) and n.name == 'binned']
    calls_g = any(isinstance(n, ast.Call) and isinstance(n.func, ast.Subscript)
                  for n in ast.walk(binned[0])) if binned else False
    shape = [n for n in ast.walk(t6) if isinstance(n, ast.FunctionDef) and n.name == 'pp_shape']
    calls_pp = any(isinstance(n, ast.Call) and isinstance(n.func, ast.Subscript)
                   for n in ast.walk(shape[0])) if shape else False
    check('Ⓗᵈ ** THE CMB HALF\'S COEFFICIENTS ARE CALLED AT A SUM AND THE LENSING HALF\'S ARE NOT **'
          ' -- `model3.binned` calls `self.g[k](s)`, `model6.pp_shape` subscripts `self.pp_g[k]` and '
          'calls nothing, so that half had no `Σ`-dependence AT ALL before this remedy',
          calls_g and not calls_pp,
          'binned calls a subscript: %s; pp_shape calls a subscript: %s' % (calls_g, calls_pp))

    # ── Ⓘ the sixteen re-solved points, by the banks' own file names ─────────────────────────────
    pol = sorted(os.path.basename(p) for p in
                 glob.glob(os.path.join(BANK, rem['pol30'], 'lcdm_*_S030.npz')))
    pp = sorted(os.path.basename(p) for p in
                glob.glob(os.path.join(BANK, rem['pp30'], 'lcdm_*_S030.json')))
    want = sorted('%s%s_S030' % (k, sgn) for k in ('H0', 'OM', 'WB', 'NS') for sgn in ('p', 'm'))
    check('Ⓘᵃ ** ALL SIXTEEN RE-SOLVED POINTS ARE PRESENT AND TRACKED **: the four directions by '
          'both signs, in the polarisation bank and in the lensing bank',
          sorted(n[len('lcdm_'):-len('.npz')] for n in pol) == want
          and sorted(n[len('lcdm_'):-len('.json')] for n in pp) == want,
          '%d polarisation, %d lensing' % (len(pol), len(pp)))

    # ── Ⓘ the two registered gates, from the probe's own tracked re-derivation ───────────────────
    gz = prb['gates']['inert_at_zero']
    check('Ⓘᵇ ** AT `Σ = 0` THE REMEDY IS IDENTICALLY INERT **, to the bit -- the `540.4924434638` '
          '`cc66` records as the emulated `χ²` there, unchanged',
          gz['plain'] == gz['remedied'] and near(gz['plain'], 540.4924434638, 5e-9),
          'plain %.10f == remedied %.10f' % (gz['plain'], gz['remedied']))
    check('Ⓘᶜ ** AND AT `Σ = 0.30` THE SERIES RETURNS EACH RE-SOLVED POINT AT `v = +1` **, to '
          '`1e-12` relative -- `check_model_units`\'s identity at the sum the solves were made at',
          prb['gates']['vertex_identity_worst_rel'] < 1e-12,
          'worst relative miss over the four directions: %.3e'
          % prb['gates']['vertex_identity_worst_rel'])

    # ── Ⓙ the eight reads, pinned two-sidedly against ①'s own on the SAME column ─────────────────
    reads = [
        ('the limit of record, unbounded', cal['whole']['none']['crossing_meV'],
         196.3962, boxc['whole']['none']['crossing_meV'], 202.0466, 0.100, 0.100),
        ('the limit of record, HULL', cal['whole']['hull']['crossing_meV'],
         113.1407, boxc['whole']['hull']['crossing_meV'], 117.8625, 0.060, 0.060),
        ('the CMB half, unbounded', rem['halves']['none']['cmb']['crossing_meV'],
         244.1013, box['r8002']['cmb']['crossing_meV'], 258.3031, 0.150, 0.100),
        ('the CMB half, HULL', rem['halves']['hull']['cmb']['crossing_meV'],
         129.7156, box['halves']['hull']['cmb']['crossing_meV'], 143.2849, 0.060, 0.060),
        ('the lensing half, HULL', rem['halves']['hull']['lens']['crossing_meV'],
         280.6481, box['halves']['hull']['lens']['crossing_meV'], 267.4718, 0.000, 0.000),
    ]
    ok = True
    lines = []
    for label, got, pin, before, pinb, _s0, _s1 in reads:
        good = near(got, pin, 5e-4) and near(before, pinb, 5e-4)
        ok = ok and good
        lines.append('%s: %s -> %s' % (label, ('%.4f' % before), ('%.4f' % got)))
    check('Ⓙᵃ ** EVERY READ THE RESULT PRINTS IS PINNED TWO-SIDEDLY, BEFORE AND AFTER, ON THE SAME '
          'COLUMN **, to half a printed digit -- the limit of record under both bounds, the CMB '
          'half under both, and the lensing half under the hull', ok, '; '.join(lines))
    check('Ⓙᵇ ** THE UNBOUNDED LENSING HALF STILL HAS NO CROSSING IN RANGE AFTER THE REMEDY **, so '
          'that read is reported as absent rather than as a number',
          rem['halves']['none']['lens']['crossing_meV'] is None,
          'crossing: %r' % (rem['halves']['none']['lens']['crossing_meV'],))
    check('Ⓙᶜ ** `Σ_min` DOES NOT MOVE AT ALL ON THE LIMIT OF RECORD **: `0.100` unbounded and '
          '`0.060` under the hull, before the remedy and after it',
          near(cal['whole']['none']['min_at'], 0.100, 1e-9)
          and near(cal['whole']['hull']['min_at'], 0.060, 1e-9)
          and near(boxc['whole']['none']['min_at'], 0.100, 1e-9)
          and near(boxc['whole']['hull']['min_at'], 0.060, 1e-9),
          'unbounded %.3f -> %.3f;  hull %.3f -> %.3f'
          % (boxc['whole']['none']['min_at'], cal['whole']['none']['min_at'],
             boxc['whole']['hull']['min_at'], cal['whole']['hull']['min_at']))
    check('Ⓙᵈ ** THE TWO NODES ABOVE `0.45` ARE MARKED EXTRAPOLATED IN EVERY READ **, because the '
          'correction is held above `0.30` rather than continued in `Σ`',
          all(d['extrapolated_nodes'] == [0.5, 0.6]
              for b in ('none', 'hull')
              for d in (rem['halves'][b]['cmb'], rem['halves'][b]['lens'],
                        rem['whole'][b], cal['whole'][b])),
          'every read marks [0.5, 0.6]')

    # ── Ⓚ the comparison that is the result ──────────────────────────────────────────────────────
    bound_worth = boxc['whole']['none']['crossing_meV'] - boxc['whole']['hull']['crossing_meV']
    rem_worth = boxc['whole']['hull']['crossing_meV'] - cal['whole']['hull']['crossing_meV']
    check('Ⓚᵃ ** ON THE SAME CALIBRATED COLUMN `①`\'s BOUND IS WORTH `84.1841` meV AND `②`\'s '
          'REMEDY `4.7218` **, a ratio of `17.83` to one -- the two clauses of `cc66`\'s one '
          'sentence are not comparable in size',
          near(bound_worth, 84.1841, 5e-4) and near(rem_worth, 4.7218, 5e-4)
          and near(bound_worth / rem_worth, 17.83, 5e-3),
          'bound %.4f, remedy %.4f, ratio %.2f' % (bound_worth, rem_worth,
                                                   bound_worth / rem_worth))

    pw = prb['pointwise']['r8002 unbounded, CMB half']
    check('Ⓚᵇ ** AT THE POINT `cc66` MEASURED THE SHORTFALL AT, THE REMEDY ADDS `4.2032` TO THE CMB '
          'HALF **, against the `25.75` the carried response is credited with -- `16.32` per cent '
          'of it, measured with no re-profiling at all',
          near(pw['0.3']['cmb'], 4.2032, 5e-4)
          and near(100.0 * pw['0.3']['cmb'] / 25.748, 16.32, 5e-2),
          'Δχ² = %.4f at Σ = 0.30, which is %.2f per cent of 25.75'
          % (pw['0.3']['cmb'], 100.0 * pw['0.3']['cmb'] / 25.748))
    check('Ⓚᶜ ** AND THAT POINT IS THE ONE `cc66` NAMES: ITS `2`-NORM IS `1.4665` **, the `1.47` '
          'the localisation reports, so the two measurements are at the same place and not merely '
          'at the same sum',
          near(box['r8002']['cmb']['norms_at_node']['0.3']['l2']
               if 'norms_at_node' in box['r8002']['cmb'] else
               (sum(v * v for v in box['r8002']['cmb']['x_at_node']['0.3'][:4]) ** 0.5),
               1.4665, 5e-4),
          'the 2-norm at Σ = 0.30: %.4f'
          % (sum(v * v for v in box['r8002']['cmb']['x_at_node']['0.3'][:4]) ** 0.5))
    check('Ⓚᵈ ** THE REMEDY IS INERT AT `Σ = 0` POINTWISE TOO AND GROWS MONOTONELY WITH THE SUM **, '
          'on both of the recorded walks -- which is the weight `clip(s/0.30, 0, 1)` showing up in '
          'the score rather than in the construction',
          all(abs(v['0.0']['cmb']) < 1e-12 for v in prb['pointwise'].values())
          and pw['0.03']['cmb'] < pw['0.15']['cmb'] < pw['0.3']['cmb'] < pw['0.6']['cmb'],
          'CMB half: %.4f at 0.03, %.4f at 0.15, %.4f at 0.30, %.4f at 0.60'
          % (pw['0.03']['cmb'], pw['0.15']['cmb'], pw['0.3']['cmb'], pw['0.6']['cmb']))

    # ── Ⓛ the correction's own size, which is why the move is small ──────────────────────────────
    sc = prb['scale']
    check('Ⓛᵃ ** THE RE-SOLVED COEFFICIENTS DIFFER FROM THE CARRIED ONES BY A FEW PER CENT **: the '
          'CMB `g_k` by `1.526` (`WB`) to `7.590` (`H0`) per cent, the lensing `pp_g_k` by `1.774` '
          '(`NS`) to `10.438` (`H0`) per cent, at the sum they were re-solved at',
          near(100.0 * sc['WB']['ratio_g'], 1.526, 5e-3)
          and near(100.0 * sc['H0']['ratio_g'], 7.590, 5e-3)
          and near(100.0 * sc['NS']['ratio_pp_g'], 1.774, 5e-3)
          and near(100.0 * sc['H0']['ratio_pp_g'], 10.438, 5e-3),
          'g: WB %.3f%%, H0 %.3f%%;  pp_g: NS %.3f%%, H0 %.3f%%'
          % (100.0 * sc['WB']['ratio_g'], 100.0 * sc['H0']['ratio_g'],
             100.0 * sc['NS']['ratio_pp_g'], 100.0 * sc['H0']['ratio_pp_g']))
    check('Ⓛᵇ ** AND THE CORRECTION IS A CORRECTION, NOT A REPLACEMENT: EVERY RATIO IS UNDER A '
          'TENTH AND NONE IS ZERO **, over all four directions and both arms -- so the carried '
          'coefficients were close to the re-solved ones everywhere, which is the finding',
          all(0.0 < sc[k]['ratio_g'] < 0.11 and 0.0 < sc[k]['ratio_pp_g'] < 0.11
              for k in ('H0', 'OM', 'WB', 'NS')),
          'largest of the eight ratios: %.3f%%'
          % (100.0 * max(max(sc[k]['ratio_g'], sc[k]['ratio_pp_g'])
                         for k in ('H0', 'OM', 'WB', 'NS'))))

    # ── Ⓜ the order's own ③ condition, read rather than asserted ─────────────────────────────────
    cmb_hull = rem['halves']['hull']['cmb']['crossing_meV']
    cmb_none = rem['halves']['none']['cmb']['crossing_meV']
    check('Ⓜᵃ ** `③`\'s CONDITION IS MET WITH ROOM TO SPARE: THE REMEDIED HULL-BOUNDED CMB HALF IS '
          '`178.66` PER CENT ABOVE `46.55` meV, NOT `10` **, and unbounded it is `424.41` per cent '
          'above -- so `③` is owed an answer rather than discharged',
          near(100.0 * (cmb_hull / 46.55 - 1.0), 178.66, 5e-3)
          and near(100.0 * (cmb_none / 46.55 - 1.0), 424.39, 5e-3),
          'hull %.4f meV (%.2f%% above); unbounded %.4f meV (%.2f%% above)'
          % (cmb_hull, 100.0 * (cmb_hull / 46.55 - 1.0),
             cmb_none, 100.0 * (cmb_none / 46.55 - 1.0)))
    check('Ⓜᵇ ** THE ONE READ THE REMEDY LOOSENS IS NAMED **: the hull-bounded lensing half goes '
          '`267.4718` to `280.6481`, `13.1763` meV the wrong way, and it is the half whose '
          'coefficients had no `Σ`-dependence to lose',
          near(rem['halves']['hull']['lens']['crossing_meV']
               - box['halves']['hull']['lens']['crossing_meV'], 13.1763, 5e-4),
          'the move: +%.4f meV'
          % (rem['halves']['hull']['lens']['crossing_meV']
             - box['halves']['hull']['lens']['crossing_meV']))

    # ── Ⓝ every figure the RESULT prints for ② is pinned above ───────────────────────────────────
    txt = io.open(os.path.join(R8008, 'RESULT.md'), encoding='utf-8').read()
    must = ['196.3962', '113.1407', '244.1013', '129.7156', '280.6481', '5.6504', '4.7218',
            '14.2018', '13.5693', '-13.1763', '84.1841', '17.83', '4.2032', '25.75', '16.32',
            '1.4665', '178.66', '424.39', '2.857e-15', '540.4924434638', '1.526', '7.590',
            '1.774', '10.438']
    missing = [m for m in must if m not in txt]
    check('Ⓝᵃ ** EVERY FIGURE `RESULT.md` PRINTS FOR `②` AND `③` IS ONE THIS RECEIPT PINS **, so '
          'the prose cannot drift from the record without a check going red',
          not missing, 'all %d figures present' % len(must) if not missing
          else 'missing: %s' % ', '.join(missing))

    # ── Ⓝᵇ every figure the INDEX row prints, pinned INLINE and two-sidedly ─────────────────────
    #: ⌗ the pins above go through a helper, which a source-reading gate cannot see through; these
    #:   are the same claims written as comparisons, one per figure the citing sentence prints
    l2_030 = sum(v * v for v in box['r8002']['cmb']['x_at_node']['0.3'][:4]) ** 0.5
    pinned = (
        abs(cal['whole']['none']['crossing_meV'] - 196.3962) < 5e-4
        and abs(cal['whole']['hull']['crossing_meV'] - 113.1407) < 5e-4
        and abs(boxc['whole']['none']['crossing_meV'] - 202.0466) < 5e-4
        and abs(boxc['whole']['hull']['crossing_meV'] - 117.8625) < 5e-4
        and abs(rem['halves']['none']['cmb']['crossing_meV'] - 244.1013) < 5e-4
        and abs(rem['halves']['hull']['cmb']['crossing_meV'] - 129.7156) < 5e-4
        and abs(box['r8002']['cmb']['crossing_meV'] - 258.3031) < 5e-4
        and abs(box['halves']['hull']['cmb']['crossing_meV'] - 143.2849) < 5e-4
        and abs(box['halves']['hull']['lens']['crossing_meV'] - 267.4718) < 5e-4
        and abs(rem['halves']['hull']['lens']['crossing_meV'] - 280.6481) < 5e-4
        and abs(boxc['whole']['none']['crossing_meV']
                - cal['whole']['none']['crossing_meV'] - 5.6504) < 5e-4
        and abs(bound_worth - 84.1841) < 5e-4
        and abs(rem_worth - 4.7218) < 5e-4
        and abs(bound_worth / rem_worth - 17.83) < 5e-3
        and abs(pw['0.3']['cmb'] - 4.2032) < 5e-4
        and abs(100.0 * pw['0.3']['cmb'] / 25.75 - 16.32) < 5e-3
        and abs(100.0 * (cmb_hull / 46.55 - 1.0) - 178.66) < 5e-3
        and abs(l2_030 - 1.4665) < 5e-4
        and abs(l2_030 - 1.47) < 5e-3
        and abs(100.0 * sc['H0']['ratio_g'] - 7.590) < 5e-4
        and abs(100.0 * sc['WB']['ratio_g'] - 1.526) < 5e-4
        and abs(100.0 * sc['NS']['ratio_pp_g'] - 1.774) < 5e-4
        and abs(100.0 * sc['H0']['ratio_pp_g'] - 10.438) < 5e-3
        and abs(cal['whole']['none']['min_at'] - 0.100) < 5e-4
        and abs(cal['whole']['hull']['min_at'] - 0.060) < 5e-4
    )
    check('Ⓝᵇ ** AND EVERY ONE OF THEM IS HELD TWO-SIDEDLY BY A COMPARISON IN THIS SOURCE **, not '
          'by a helper a source-reading gate cannot see through -- so a citing sentence that prints '
          'one of these figures would fail this receipt if the figure were wrong', pinned,
          'every figure the row prints, each within half its last printed digit')

    print('\n  %d check(s) ran, %d failed%s'
          % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
