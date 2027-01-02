#!/usr/bin/env python3
# COMPUTES: nothing
r"""r8023 (cc66) — the absolute residual construction VALIDATES eight of eight at the untouched sum,
and the limit read through it shows that a MONOTONE ladder is not a CONVERGED one.

** THE CLAIM, IN ONE SENTENCE. **  Order `r8023` (69) asked for `(66)` `①` the validation as
registered and then, only if it passes, `②` the CR arm's 95 per cent limit with the `lcdm` control
beside it: `①` passes at all eight out-of-sample points on all four registered thresholds, and `②`
returns all sixteen ladders -- but on the two whose crossings a thirteen-start probe voided, an
all-pairs sweep that restarts every node from every other node's committed point displaced
**thirteen of thirteen nodes on each**, and the donor the one-step backward pass can reach is the
best donor at **none of the twenty-six**.

⛔ ** THIS RECEIPT PINS NO PARAMETER. **  `COMPUTES: nothing`.  Every arm below asserts a fact about
a SOURCE TREE or an internal consistency of the JSON this revision wrote.  It reads no limit off the
instrument and re-profiles nothing.

⚠ ** WHAT THIS RECEIPT DELIBERATELY DOES NOT IMPORT. **  `_limit`, `model3`, `model6` and `_live`
all require `POL_DIR` / `PPGRID` to point at `r8002_60_*/_legs/repaired`, a DERIVED assembly farm
excluded by `.gitignore` -- the class that reddened `r7916`'s receipt at CI where the data is present
locally.  So the arms read the tracked banks, two parse trees, and this revision's committed JSON.

⚠ ** THE QUALIFICATION IS AN ARM, NOT A SENTENCE. **  `Ⓔ` asserts that the fourteen unswept ladders
carry NO all-pairs pass, so a later sweep of any of them turns this receipt red rather than quietly
promoting its figures.  `Ⓓ` asserts the two swept ones are complete at twelve donors on every node.

⚠ ** WHAT THE RECORD CANNOT SAY, STATED SO NO ARM PRETENDS OTHERWISE. **  Donors are tried
farthest-first and a node can be taken several times, so `cross_from_sum` and `cross_replaced` hold
the LAST win, not the pre-sweep reading.  The two void crossings are therefore NOT pinned here and
are not printed in the INDEX row: they live in this revision's commit history and in `RESULT.md ⑧`.
`Ⓕ③` pins what the record does support -- that `+1`, the one-step pass's only donor, wins nowhere.
"""
import ast
import glob
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
R23 = glob.glob(os.path.join(BW, 'r8023_cc66_*'))
R26RCPT = os.path.join(
    HERE, 'P15_four_fifths_of_the_lcdm_controls_miss_is_a_sum_independent_offset_'
          'and_the_rest_is_the_mass_split_camb_calls_normal.py')

ARMS = ('camb', 'cr', 'crerr', 'lcdm')
HALVES = ('cmb', 'joint')
BOUNDS = ('free', 'hull')
VARIANTS = tuple('%s_%s_%s' % (a, h, b) for a in ARMS for h in HALVES for b in BOUNDS)
SWEPT = ('crerr_cmb_hull', 'crerr_joint_hull')


def top_const(path, name):
    """the value of a module-level `name = <number>`, read off the parse tree and not retyped"""
    for node in ast.parse(src(path)).body:
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return float(ast.literal_eval(node.value))
    return None


# ** The collector is named `fails`, not `_FAILED`: `corpus/acting_check.py` recognises
#   `fail\w*\.append\(` with a non-constant exit, and a leading underscore kills the word boundary.
fails = []
_RAN = []


def arm(name, ok, detail=''):
    print('  %s %s%s' % ('PASS' if ok else 'FAIL', name, ('   [%s]' % detail) if detail else ''))
    _RAN.append(name)
    if not ok:
        fails.append(name)


def src(path):
    return io.open(path, encoding='utf-8', errors='replace').read()


def jload(path):
    return json.load(io.open(path, encoding='utf-8'))


def main():
    print('r8023 (cc66): the validation passes, and a monotone ladder is not a converged one')
    if not R23:
        arm('Ⓩ the revision this receipt reads is present', False, 'r8023 %d' % len(R23))
        return 1
    r23 = R23[0]
    #: ⛭ the three constants this receipt reads against are taken off the SOURCE TREES that define
    #:   them -- `_limit.py` for the reference's CMB half and the mask, `r8005/_live.py` for the
    #:   crossing threshold -- so a change to any of them reddens the pins below instead of passing.
    LIMPY = os.path.join(r23, '_limit.py')
    LIVEPY = (glob.glob(os.path.join(BW, 'r8005_cc66_*', '_live.py')) + [None])[0]
    REF_CMB_HALF = top_const(LIMPY, 'REF_CMB_HALF')
    MASK_MEV = top_const(LIMPY, 'MASK_MEV')
    CROSS = top_const(LIVEPY, 'CROSS') if LIVEPY else None
    arm('Ⓩ the three constants are readable off the trees that define them',
        None not in (REF_CMB_HALF, MASK_MEV, CROSS),
        'REF_CMB_HALF %s, MASK_MEV %s, CROSS %s' % (REF_CMB_HALF, MASK_MEV, CROSS))
    if None in (REF_CMB_HALF, MASK_MEV, CROSS):
        return 1
    LIM = os.path.join(r23, '_lim')
    L = dict((v, jload(os.path.join(LIM, '%s.json' % v))) for v in VARIANTS
             if os.path.exists(os.path.join(LIM, '%s.json' % v)))
    arm('Ⓩ all sixteen variants of ② exist', len(L) == 16, '%d of 16' % len(L))
    if len(L) != 16:
        return 1

    # ------------------------------------------------------------------ Ⓐ ① the validation
    val = jload(os.path.join(r23, 'validation_cr.json'))
    pp = val['per_point']
    arm('Ⓐ① the validation is eight out-of-sample points and every one of them PASSES',
        len(pp) == 8 and all(p['passes'] for p in pp) and val['points_passing'] == 8,
        '%d point(s), %d passing, verdict %s' % (len(pp), val['points_passing'], val['verdict']))
    #: ⇒ `②` is only unlocked because of this arm: `r8023` (69) says *"only if it passes"*.
    arm('Ⓐ② no point misses any of the four registered thresholds',
        val['thresholds_missed'] == [] and all(p['T1'] and p['T2'] and p['T3'] and p['T4']
                                               for p in pp),
        '%d threshold(s) missed' % len(val['thresholds_missed']))
    bar = val['bar']
    arm('Ⓐ③ the four thresholds are the register`s own numbers and not this revision`s',
        (bar['T1_sigma'] == 0.3 and bar['T2_chi2'] == 3.84 and bar['T3_bp'] == 0.3
         and bar['T4_factor_sigma'] == 2.0),
        'T1 %.2f sigma, T2 %.2f chi2, T3 %.2f bp, T4 %.1f' % (
            bar['T1_sigma'], bar['T2_chi2'], bar['T3_bp'], bar['T4_factor_sigma']))
    #: ⚠ `T2`'s threshold is `3.84`, the TWO-sided one-parameter line; `②`'s CROSSING is read at
    #:   `2.71`, the one-sided one.  They are different objects and this receipt carries both.
    arm('Ⓐ④ the validation bank is 60`s Sigma = 0.15 set and NOT the bank the coefficients were fitted on',
        val['bank'].endswith('crdirs_S015_r8022') and val['fitting_bank'].endswith('crdirs_S030_r8014'),
        '%s against %s' % (val['bank'], val['fitting_bank']))
    wv = val['worst']['validation']['absolute']
    wf = val['worst']['fitting']['absolute']
    arm('Ⓐ⑤ the out-of-sample worst chi2 is no worse than twice the in-sample worst, as (x) registered',
        float(wv['chi2']) <= 2.0 * float(wf['chi2']),
        '%.4f out of sample against 2 x %.4f = %.4f' % (
            float(wv['chi2']), float(wf['chi2']), 2.0 * float(wf['chi2'])))

    # ------------------------------------------------- Ⓑ the stencil carries no Sigma of its own
    #: ⚠ THE FIRST FORM OF THIS ARM WAS WRONG AND THE RECORD SAID SO.  It asked whether EVERY `off`
    #:   point of `delta_cr.json` sits at Σ = 0 and read `24`, because that file carries three
    #:   direction sets -- the STENCIL at Σ = 0 with untagged keys, and the `_S015` and `_S030`
    #:   comparison sets at `0.15` and `0.30` that `①` reads.  `delta_lcdm.json` carries one set, so
    #:   the arm passed there and hid the difference.  It now names the stencil by its untagged keys
    #:   and asserts the other sixteen sit where `①` needs them.
    for tag, fn, nsets in (('cr', 'delta_cr.json', 3), ('lcdm', 'delta_lcdm.json', 1)):
        dj = jload(os.path.join(r23, fn))
        dirs = [k for k, v in dj['points'].items() if v['off']]
        sten = [k for k in dirs if '_S' not in k]
        arm('Ⓑ① the %s STENCIL is the eight untagged direction points and every one sits at Sigma = 0'
            % tag,
            len(sten) == 8 and all(float(dj['points'][k]['sum']) == 0.0 for k in sten),
            '%d stencil point(s) of %d direction point(s)' % (len(sten), len(dirs)))
        arm('Ⓑ② and the %s file carries exactly %d direction set(s), tagged by their own sums'
            % (tag, nsets),
            len(set(round(float(dj['points'][k]['sum']), 4) for k in dirs)) == nsets
            and len(dirs) == 8 * nsets,
            'sums %s' % sorted(set(round(float(dj['points'][k]['sum']), 4) for k in dirs)))
    #: ⇒ the coefficients carry no Σ, which is why δ's Σ-dependence is the base ladder's alone.

    # ------------------------------------------------------- Ⓒ the sixteen ladders are one object
    grids = set(tuple(round(n['sum'], 4) for n in d['nodes']) for d in L.values())
    arm('Ⓒ① all sixteen ladders carry the same thirteen sums, so every comparison below is like for like',
        len(grids) == 1 and len(list(grids)[0]) == 13,
        '%d distinct grid(s), %d node(s)' % (len(grids), len(list(grids)[0])))
    arm('Ⓒ② every ladder is monotone above its own minimum and records no dip',
        all(d['monotonic_above_min'] and not d.get('dips') for d in L.values()),
        '%d monotone, %d with dips' % (sum(1 for d in L.values() if d['monotonic_above_min']),
                                       sum(1 for d in L.values() if d.get('dips'))))
    #: ⛔ AND THAT IS NOT CONVERGENCE, which is the whole finding: every one of the sixteen read
    #:   monotone BEFORE the sweep too, and the sweep still moved 13 of 13 on both it reached.
    arm('Ⓒ③ every crossing is read strictly above its own ladder`s minimum',
        all(d['crossing_meV'] / 1000.0 > d['min_at'] for d in L.values()),
        'worst margin %.4f eV' % min(d['crossing_meV'] / 1000.0 - d['min_at'] for d in L.values()))
    arm('Ⓒ④ the arms are labelled as built: only camb carries zero_delta, only crerr carries the error',
        (all(L['camb_%s_%s' % (h, b)]['zero_delta'] for h in HALVES for b in BOUNDS)
         and not any(L['%s_%s_%s' % (a, h, b)]['zero_delta']
                     for a in ('cr', 'crerr', 'lcdm') for h in HALVES for b in BOUNDS)
         and all(L['crerr_%s_%s' % (h, b)]['with_error'] for h in HALVES for b in BOUNDS)
         and not any(L['%s_%s_%s' % (a, h, b)]['with_error']
                     for a in ('camb', 'cr', 'lcdm') for h in HALVES for b in BOUNDS)),
        'four zero_delta, four with_error')

    # ------------------------------------------------------- Ⓓ the two swept ladders are complete
    for v in SWEPT:
        d = L[v]
        donors = [len(n.get('cross_donors_done') or []) for n in d['nodes']]
        arm('Ⓓ %s is swept all-pairs: twelve donors tried at every one of the thirteen nodes' % v,
            bool(d.get('cross_complete')) and min(donors) == 12 and max(donors) == 12,
            'complete %s, donors %d..%d, wins %s' % (d.get('cross_complete'), min(donors),
                                                    max(donors), d.get('cross_wins_total')))
        arm('Ⓓ %s had every one of its thirteen nodes displaced by a far start' % v,
            d.get('cross_wins_total') == 13
            and sum(1 for n in d['nodes'] if n.get('cross_from_sum') is not None) == 13,
            '%s win(s) over 13 node(s)' % d.get('cross_wins_total'))

    # --------------------------------------- Ⓔ the fourteen others carry NO all-pairs pass at all
    unswept = [v for v in VARIANTS if v not in SWEPT]
    bad = [v for v in unswept if L[v].get('cross_complete')
           or any(n.get('cross_donors_done') for n in L[v]['nodes'])]
    arm('Ⓔ the other fourteen ladders carry NO all-pairs pass, so no figure from them is quoted as converged',
        len(unswept) == 14 and not bad,
        '%d unswept, %d carrying a sweep%s' % (len(unswept), len(bad),
                                               (': ' + ', '.join(bad)) if bad else ''))
    #: ⇒ this arm is the qualification.  Sweep any of the fourteen and it goes RED, which is what
    #:   forces the row to be rewritten rather than left standing over a changed measurement.

    # ------------------------------------------------------------------- Ⓕ the bound and the donor
    hullmax = dict((v, max(sum(abs(x) for x in n['x'][:4]) for n in L[v]['nodes']))
                   for v in VARIANTS)
    arm('Ⓕ① every hull ladder honours Sigma|x_k| <= 1 over x[0:4] at every node',
        all(hullmax[v] <= 1.0 + 1e-6 for v in VARIANTS if v.endswith('_hull')),
        'worst %.8f' % max(hullmax[v] for v in VARIANTS if v.endswith('_hull')))
    #: ⚠ the sum is over `x[0:4]` ONLY.  `x[4]` is τ and is not in it, which is why `Ⓕ②` reads τ
    #:   against its own box instead.
    tbad = [v for v in VARIANTS if not all(0.02 - 1e-9 <= n['tau'] <= 0.12 + 1e-9
                                           for n in L[v]['nodes'])]
    arm('Ⓕ② tau stays inside _limit.py`s own (0.02, 0.12) box on every node of all sixteen',
        not tbad, '%d ladder(s) outside' % len(tbad))
    steps = {}
    for v in SWEPT:
        sums = [round(n['sum'], 4) for n in L[v]['nodes']]
        steps[v] = [None if n.get('cross_from_sum') is None
                    else sums.index(round(n['cross_from_sum'], 4)) - i
                    for i, n in enumerate(L[v]['nodes'])]
    flat = [s for v in SWEPT for s in steps[v]]
    arm('Ⓕ③ the donor the one-step backward pass uses (+1) is the best donor at NONE of the twenty-six',
        len(flat) == 26 and 1 not in flat,
        '%d node(s), steps %d..%d, |step| >= 4 at %d, |step| = 1 at %d' % (
            len(flat), min(flat), max(flat), sum(1 for s in flat if abs(s) >= 4),
            sum(1 for s in flat if abs(s) == 1)))
    #: ⛔ AND THE NEAREST NEIGHBOUR IS THE BEST DONOR AT THREE OF THE TWENTY-SIX, so this receipt
    #:   does NOT assert that a near donor never wins -- only that `+1`, the single donor
    #:   `_reseed.py` can reach, wins nowhere.  The first form of this arm said the stronger thing
    #:   and the record contradicted it.

    # --------------------------------------------- Ⓖ the protocol against the register`s yardstick
    camb_cmb_free = L['camb_cmb_free']['crossing_meV']
    arm('Ⓖ the delta = 0 control reproduces the register`s own CMB half well inside the mask',
        abs(camb_cmb_free - REF_CMB_HALF) < MASK_MEV / 10.0,
        '%.5f against %.6f, gap %.5f meV, a %.0fth of the mask`s %.4f' % (
            camb_cmb_free, REF_CMB_HALF, REF_CMB_HALF - camb_cmb_free,
            MASK_MEV / abs(REF_CMB_HALF - camb_cmb_free), MASK_MEV))

    # ------------------------------------- Ⓗ 60`s r8026 receipt needed no re-pin, read off its tree
    if os.path.exists(R26RCPT):
        t26 = ast.parse(src(R26RCPT))
        read26 = sorted(set(n.value for n in ast.walk(t26)
                            if isinstance(n, ast.Constant) and isinstance(n.value, str)
                            and n.value in VARIANTS))
        arm('Ⓗ① 60`s r8026 receipt names camb_cmb_free and lcdm_cmb_free and no other variant',
            read26 == ['camb_cmb_free', 'lcdm_cmb_free'], ', '.join(read26) or 'none')
        arm('Ⓗ② and neither of those is one of the two ladders the sweep touched',
            not (set(read26) & set(SWEPT)), 'swept: %s' % ', '.join(SWEPT))
        #: ⇒ so `r8027` (69)'s standing instruction to re-pin that receipt with any repair that
        #:   moves a node it reads is satisfied with NO change to it, and that is measured here
        #:   rather than assumed.  The arm goes red if a later sweep reaches either variant.
    else:
        arm('Ⓗ 60`s r8026 receipt is present to be read', False, R26RCPT)

    # ------------------------------------------------------------- Ⓥ controls that keep it honest
    arm('Ⓥ① the two swept ladders are the only two, so Ⓓ and Ⓔ partition the sixteen',
        sorted(v for v in VARIANTS if L[v].get('cross_complete')) == sorted(SWEPT),
        ', '.join(sorted(v for v in VARIANTS if L[v].get('cross_complete'))))
    arm('Ⓥ② the free ladders DO leave the unit cell the coefficients were measured in',
        all(hullmax[v] > 1.0 for v in VARIANTS if v.endswith('_free')),
        'smallest free maximum %.4f' % min(hullmax[v] for v in VARIANTS if v.endswith('_free')))
    #: ⇒ including both `lcdm` free ladders, which is why `r8027` (69) has the hull-bounded control
    #:   printed beside the free one wherever the free one is quoted.
    arm('Ⓥ③ the backward pass repaired between four and eleven nodes on EVERY one of the sixteen',
        all(4 <= sum(1 for n in L[v]['nodes'] if n.get('reseed_replaced') is not None) <= 11
            for v in VARIANTS),
        '%d..%d of 13' % (min(sum(1 for n in L[v]['nodes'] if n.get('reseed_replaced') is not None)
                              for v in VARIANTS),
                          max(sum(1 for n in L[v]['nodes'] if n.get('reseed_replaced') is not None)
                              for v in VARIANTS)))
    arm('Ⓥ④ the crossing threshold this revision reads at is 2.71 and not 3.84',
        abs(CROSS - 2.71) < 1e-12 and CROSS != bar['T2_chi2'],
        'crossing at %.2f, the validation`s T2 at %.2f' % (CROSS, bar['T2_chi2']))

    # ------------------------------------------- Ⓟ every figure the INDEX row prints, pinned
    #: ⛭ ** EACH FIGURE BELOW IS DERIVED FROM A COMMITTED RECORD, NEVER RETYPED, ** so perturbing
    #:   the record turns its pin red.  The tolerance is half the last printed digit of the figure
    #:   as the row prints it, which is what `check_figures_pinned` asks for.
    C = dict((v, L[v]['crossing_meV']) for v in VARIANTS)
    gap = REF_CMB_HALF - C['camb_cmb_free']
    zmiss = C['lcdm_cmb_free'] - REF_CMB_HALF
    disp = C['lcdm_cmb_free'] - C['camb_cmb_free']
    ctrl = C['camb_cmb_free'] - C['camb_joint_free']
    aa_cmb = C['cr_cmb_free'] - C['lcdm_cmb_free']
    aa_joint = C['cr_joint_free'] - C['lcdm_joint_free']
    d_cmb_hull = C['crerr_cmb_hull'] - C['camb_cmb_hull']
    d_joint_hull = C['crerr_joint_hull'] - C['camb_joint_hull']
    x_lcdm_cmb = max(abs(float(n['x4_absmax'])) for n in L['lcdm_cmb_free']['nodes'])
    x_lcdm_joint = max(abs(float(n['x4_absmax'])) for n in L['lcdm_joint_free']['nodes'])
    x_cr_cmb = max(abs(float(n['x4_absmax'])) for n in L['cr_cmb_free']['nodes'])
    dcr = jload(os.path.join(r23, 'delta_cr.json'))['points']
    val_sum = sorted(set(float(v['sum']) for k, v in dcr.items()
                         if v['off'] and k.endswith('_S015')))[0]
    fit_sum = sorted(set(float(v['sum']) for k, v in dcr.items()
                         if v['off'] and k.endswith('_S030')))[0]
    PINS = [
        ('46.300      the delta = 0 control on the CMB half', C['camb_cmb_free'],
         abs(C['camb_cmb_free'] - 46.300) <= 0.0005),
        ('36.477      the same control with the nine bandpowers in', C['camb_joint_free'],
         abs(C['camb_joint_free'] - 36.477) <= 0.0005),
        ('57.823      the control under the hull, CMB half', C['camb_cmb_hull'],
         abs(C['camb_cmb_hull'] - 57.823) <= 0.0005),
        ('52.783      the control under the hull, joint half', C['camb_joint_hull'],
         abs(C['camb_joint_hull'] - 52.783) <= 0.0005),
        ('153.008     the cr arm, CMB half, free', C['cr_cmb_free'],
         abs(C['cr_cmb_free'] - 153.008) <= 0.0005),
        ('239.342     the cr arm, CMB half, hull', C['cr_cmb_hull'],
         abs(C['cr_cmb_hull'] - 239.342) <= 0.0005),
        ('33.125      the cr arm, joint half, free', C['cr_joint_free'],
         abs(C['cr_joint_free'] - 33.125) <= 0.0005),
        ('54.021      the cr arm, joint half, hull', C['cr_joint_hull'],
         abs(C['cr_joint_hull'] - 54.021) <= 0.0005),
        ('175.013     the crerr arm, CMB half, free', C['crerr_cmb_free'],
         abs(C['crerr_cmb_free'] - 175.013) <= 0.0005),
        ('273.190     the crerr arm, CMB half, hull, SWEPT', C['crerr_cmb_hull'],
         abs(C['crerr_cmb_hull'] - 273.190) <= 0.0005),
        ('34.015      the crerr arm, joint half, free', C['crerr_joint_free'],
         abs(C['crerr_joint_free'] - 34.015) <= 0.0005),
        ('115.618     the crerr arm, joint half, hull, SWEPT', C['crerr_joint_hull'],
         abs(C['crerr_joint_hull'] - 115.618) <= 0.0005),
        ('102.786     the lcdm control, CMB half, free', C['lcdm_cmb_free'],
         abs(C['lcdm_cmb_free'] - 102.786) <= 0.0005),
        ('95.082      the lcdm control, CMB half, hull', C['lcdm_cmb_hull'],
         abs(C['lcdm_cmb_hull'] - 95.082) <= 0.0005),
        ('82.087      the lcdm control, joint half, free', C['lcdm_joint_free'],
         abs(C['lcdm_joint_free'] - 82.087) <= 0.0005),
        ('87.703      the lcdm control, joint half, hull', C['lcdm_joint_hull'],
         abs(C['lcdm_joint_hull'] - 87.703) <= 0.0005),
        ('0.253       what the protocol costs against the register`s yardstick', gap,
         abs(gap - 0.253) <= 0.0005),
        ('56.233      (z)`s miss, the lcdm control against 46.552628', zmiss,
         abs(zmiss - 56.233) <= 0.0005),
        ('56.486      what switching delta from zero to delta_lcdm moves the read', disp,
         abs(disp - 56.486) <= 0.0005),
        ('9.822       how far the TWO delta = 0 controls are apart', ctrl,
         abs(ctrl - 9.822) <= 0.0005),
        ('50.222      (aa) on the CMB half, cr minus lcdm', aa_cmb,
         abs(aa_cmb - 50.222) <= 0.0005),
        ('48.962      (aa) on the joint half, the same difference with its sign reversed',
         -aa_joint, abs(-aa_joint - 48.962) <= 0.0005),
        ('215.368     crerr minus camb on the CMB hull, a swept arm against an unswept control',
         d_cmb_hull, abs(d_cmb_hull - 215.368) <= 0.0005),
        ('62.835      the same on the joint hull', d_joint_hull,
         abs(d_joint_hull - 62.835) <= 0.0005),
        ('1.350       the lcdm control`s own |x4| maximum, CMB half, free', x_lcdm_cmb,
         abs(x_lcdm_cmb - 1.350) <= 0.0005),
        ('1.327       the same on the joint half', x_lcdm_joint,
         abs(x_lcdm_joint - 1.327) <= 0.0005),
        ('2.295       the cr arm`s own |x4| maximum, CMB half, free', x_cr_cmb,
         abs(x_cr_cmb - 2.295) <= 0.0005),
        ('0.2000      where the swept CMB hull ladder`s minimum sits', L['crerr_cmb_hull']['min_at'],
         abs(L['crerr_cmb_hull']['min_at'] - 0.2000) <= 0.00005),
        ('0.0300      where the swept joint hull ladder`s minimum sits',
         L['crerr_joint_hull']['min_at'],
         abs(L['crerr_joint_hull']['min_at'] - 0.0300) <= 0.00005),
        ('46.552628   the register`s own CMB half, off _limit.py`s tree', REF_CMB_HALF,
         abs(REF_CMB_HALF - 46.552628) <= 0.0000005),
        ('5.1135      what the 613 to 555 mask is worth, off the same tree', MASK_MEV,
         abs(MASK_MEV - 5.1135) <= 0.00005),
        ('2.71        the one-sided crossing threshold, off r8005`s own tree', CROSS,
         abs(CROSS - 2.71) <= 0.005),
        ('3.84        the validation`s T2, which is the OTHER threshold', bar['T2_chi2'],
         abs(bar['T2_chi2'] - 3.84) <= 0.005),
        ('0.15        the sum the validation points sit at', val_sum,
         abs(val_sum - 0.15) <= 0.005),
        ('0.30        the sum the coefficients were fitted at', fit_sum,
         abs(fit_sum - 0.30) <= 0.005),
        ('0.1249      the crerr arm`s own worst error point, in sigma',
         L['crerr_cmb_hull']['error_max_sigma'],
         abs(L['crerr_cmb_hull']['error_max_sigma'] - 0.1249) <= 0.00005),
    ]
    bad_pins = [label.split()[0] for label, _got, ok in PINS if not ok]
    for label, got, ok in PINS:
        print('      %s %-70s read %s' % ('\u00b7' if ok else '\u2717', label, got))
    arm('\u24c5 every figure the INDEX row prints is derived from a committed record and matches',
        not bad_pins, '%d pin(s), %d off' % (len(PINS), len(bad_pins))
        + (('; ' + ', '.join(bad_pins)) if bad_pins else ''))

    print('\n  %d arm(s) ran, %d failed' % (len(_RAN), len(fails)))
    if fails:
        print('  FAILED: %s' % ', '.join(fails))
        return 1
    print('  [PASS] r8023 — the validation passes eight of eight, and the all-pairs sweep shows a '
          'monotone ladder is not a converged one')
    return 0


if __name__ == '__main__':
    sys.exit(main())
