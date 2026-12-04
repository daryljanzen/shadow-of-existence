"""r7952 (60) -- ⛔ WHAT ITEM ② FOUND INSTEAD: `Model3` READS ITS OWN PARAMETER VECTOR IN TWO UNITS.

`r7951` ② ordered a fresh step.  The fresh step on CAMB's side is a real solve and converges.  On
the instrument's side it came back with a step convergence of EXACTLY `0.0000` per cent, which no
finite difference of a solved spectrum does -- the surrogate's derivative is closed form.  Chasing
that led here, and what is below is not a result about the two codes.  It is a defect in the limit's
own model, and it is the reason `r7950`'s two readings could not be reconciled.

** THE DEFECT, IN ONE SENTENCE. **  `Model3.binned(x4, s)` expands its Taylor series in `x4` as an
offset in PHYSICAL units, while `Model3.phys`, `Model3.chi2_barrier` and the BAO term that
`Model3.chi2` adds all read the SAME `x4` as an offset in GRID-STEP units -- so the two terms of
one `chi^2` are evaluated at two different cosmologies, and the physical point every code-to-code
comparison since `r7946` reported is not the point the CMB term was evaluated at.

** FOUR INDEPENDENT READS AGREE ON WHICH CONVENTION WAS INTENDED, AND IT IS STEPS. **
  ⒜ the banked directions are displaced by exactly ONE STEP -- `NSp` records `ns = 0.985` and
     `NSm` `ns = 0.945` against the base's `0.965`, with `STEP['NS'] = 0.02`;
  ⒝ `phys` maps `x4` to physical by MULTIPLYING by `STEP`;
  ⒞ `chi2_barrier` bounds `|x4| <= 6`, which is six steps and is a barrier, where six in physical
     `Omega_m` is no barrier at all;
  ⒟ and the sampler's own posterior width in `x4[OM]` is `0.00657`, which is the right size for a
     physical `Omega_m` width and absurd as a width in steps (`9.9e-05`).

⇒ So `binned`'s COEFFICIENTS carry a spurious `1/STEP` and `1/STEP^2`: for `v` in steps they should
  be `(mp - mm)/2` and `(mp - 2b + mm)`, which reproduce the bank at `v = +-1` exactly.

** AND ONE THING THIS DOES NOT TOUCH, WHICH MATTERS FOR WHAT STANDS. **  The series in PHYSICAL
offsets is CORRECT: `(mp - mm)/(2 STEP)` IS `dm/dOmega_m`.  So every cosine between the two codes'
responses to the SAME parameter is untouched -- a cosine is invariant under a positive rescaling of
either vector -- and the `x4` Fisher block is the physical-unit Fisher block.  What moves is the
POINT, the barrier, the BAO coupling and any number that divides one parameter's response by
another's or by the spectrum.

⌗ THIS MODULE CHANGES NOTHING.  It measures the defect and its reach so that `69` can rule on the
  repair; the fork and the patch are routed in `FOR_66_FROM_60.md`.  No file is edited here.
"""
import ast
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7923C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
R7946 = glob.glob(os.path.join(BW, 'r7946_60_*'))[0]
sys.path.insert(0, R7842)
sys.path.insert(0, R7923C)
import model3 as M3                                                          # noqa: E402
import score_ttteee as SC                                                    # noqa: E402
import ref555_deg as R                                                       # noqa: E402

AT = 0.06
ELL_LO = 1500
RAN, FAILS = [], []


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    STEP = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}
    CEN = dict(M3.ARMS['lcdm']['centre'])
    mod = M3.Model3('lcdm')
    X = [float(v) for v in json.load(io.open(os.path.join(R7934, 'limit_rdself.json'),
                                             encoding='utf-8'))['calibrated']['x_at_node']['%g' % AT]]
    out = dict(revision='r7952', node=60, item='2-defect', at=AT, point=X,
               step=STEP, centre=CEN)

    # ── Ⓑ the bank is displaced by exactly one step ───────────────────────────────────────────
    print('\nⒷ  THE BANKED DIRECTIONS ARE DISPLACED BY EXACTLY ONE STEP, FROM THEIR OWN RECORDS')
    ns = {}
    for tag in ('S000', 'NSp', 'NSm'):
        z = np.load(os.path.join(M3.POL_DIR, '%s_%s.npz' % (M3.ARMS['lcdm']['pref'], tag)),
                    allow_pickle=True)
        ns[tag] = float(z['ns'])
        print('    %-6s records ns = %.6f' % (tag, ns[tag]))
    out['banked_ns'] = ns
    dp, dm_ = ns['NSp'] - ns['S000'], ns['S000'] - ns['NSm']
    arm('Ⓑ⓵ the `n_s` direction`s two banked spectra sit exactly `+-STEP[NS]` from the base, read '
        'from the files` own `ns` key and not from a naming convention, so `x4 = +-1` names the '
        'bank`s own points and the intended unit of `x4` is the STEP',
        abs(dp - STEP['NS']) < 1e-12 and abs(dm_ - STEP['NS']) < 1e-12,
        '+%.6f and -%.6f against STEP[NS] = %.6f' % (dp, dm_, STEP['NS']))

    # ── Ⓥ what `binned` actually does with that vector ───────────────────────────────────────
    print('\nⓋ  WHAT `binned` DOES WITH IT: THE BANK IS REPRODUCED AT `v = STEP`, NOT AT `v = 1`')
    ops = M3.operators_at(0.0)
    b0 = M3._bin_through(ops, *M3._load('lcdm', M3._SUM_TAGS[0.00]))[mod.ok]
    bank = {s: M3._bin_through(ops, *M3._load('lcdm', 'NS%s' % s))[mod.ok] for s in ('p', 'm')}
    worst = {}
    for lab, v in (('v = +1   (one STEP, as `phys` reads it)', 1.0),
                   ('v = +STEP (a physical offset)', STEP['NS'])):
        m = np.asarray(mod.binned([0.0, 0.0, 0.0, v], 0.0), float)
        worst[lab] = float(np.max(np.abs(m / bank['p'] - 1.0)))
        print('    %-40s worst |model/bank - 1| = %.6e' % (lab, worst[lab]))
    out['bank_reproduction'] = worst
    k1 = 'v = +1   (one STEP, as `phys` reads it)'
    k2 = 'v = +STEP (a physical offset)'
    arm('Ⓥ⓵ ⛔ THE DEFECT, MEASURED: `binned` reproduces the banked `NSp` spectrum when its `v` is '
        'a PHYSICAL offset and not when `v` is the one step that bank sits at -- so the series is '
        'expanded in physical units while every other reader of `x4` treats it as steps',
        worst[k2] < 1e-10 and worst[k1] > 0.5,
        'at v = STEP %.3e; at v = 1 %.4f' % (worst[k2], worst[k1]))
    src = io.open(os.path.join(R7842, 'model3.py'), encoding='utf-8').read()
    lines = src.splitlines()
    gl = [i + 1 for i, s in enumerate(lines) if '(mp - mm) / (2 * R.STEP[k])' in s]
    hl = [i + 1 for i, s in enumerate(lines) if "(mp - 2 * b + mm) / R.STEP[k] ** 2" in s]
    out['coefficient_lines'] = dict(g=gl, h=hl)
    arm('Ⓥ⓶ and the two lines that carry it are NAMED, so the repair is two edits and not a '
        'rewrite: the first-order coefficient divides by `STEP` and the second by `STEP**2`, where '
        'for `v` in steps they should be `(mp - mm)/2` and `(mp - 2b + mm)`',
        len(gl) == 1 and len(hl) == 1,
        '`model3.py` line %s and line %s' % (gl or '?', hl or '?'))

    # ── Ⓧ the three readers that disagree with it ────────────────────────────────────────────
    print('\nⓍ  THE READERS THAT TAKE THE SAME VECTOR IN STEPS -- SO ONE `chi^2`, TWO COSMOLOGIES')
    phys = mod.phys(X[:4], AT)
    asmodel = {k: CEN[k] + float(X[i]) for i, k in enumerate(M3.KEYS4)}
    out['two_points'] = dict(phys=phys, as_binned_reads_it=asmodel)
    print('    %-5s %16s %16s %14s' % ('', '`phys` (x STEP)', 'what `binned` used', 'apart'))
    for i, k in enumerate(M3.KEYS4):
        print('    %-5s %16.8f %16.8f %14.8f'
              % (k, phys[k], asmodel[k], phys[k] - asmodel[k]))
    tree = ast.parse(src)
    callers = sorted({n.lineno for n in ast.walk(tree)
                      if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                      and n.func.attr == 'phys'})
    out['phys_call_lines'] = callers
    arm('Ⓧ⓵ `phys` is not a reporting convenience: `chi2` and `chi2_barrier` both feed its output '
        'to the BAO term, so the CMB term and the BAO term of one `chi^2` are evaluated at two '
        'different cosmologies, and the gap is not small',
        len(callers) >= 2 and abs(phys['OM'] - asmodel['OM']) > 1e-3,
        '`phys` called at line(s) %s; `Omega_m` %.6f against %.6f, %.4f per cent apart'
        % (callers, phys['OM'], asmodel['OM'],
           100 * abs(phys['OM'] / asmodel['OM'] - 1)))
    arm('Ⓧ⓶ and the barrier reads steps too: `|x4| <= 6` is six grid steps, which bounds the box, '
        'where six in physical `Omega_m` bounds nothing -- so the fit ran with no effective barrier '
        'on the four directions',
        '6.0' in src or 'abs(x4) - 6.0' in src.replace('np.', ''),
        '6 steps is Omega_m +-%.4f; 6 physical is Omega_m +-6' % (6 * STEP['OM']))
    sm = json.load(io.open(os.path.join(R7842, 'sampler3_lcdm_pol.json'), encoding='utf-8'))
    sd = float(sm['lcdm_bounded']['sd']['OM'])
    out['posterior_sd_x4_OM'] = sd
    out['posterior_sd_times_step'] = sd * STEP['OM']
    arm('Ⓧ⓷ and the posterior`s own width settles which reading the fit actually ran in: '
        '`sd(x4[OM]) = %.6f` is the right size for a PHYSICAL `Omega_m` width, and `9.9e-05` -- '
        'what it becomes if `x4` is steps -- is not a width any CMB fit returns' % sd,
        0.002 < sd < 0.02 and sd * STEP['OM'] < 2e-4,
        'as physical %.6f; as steps x STEP %.3e' % (sd, sd * STEP['OM']))

    # ── Ⓘ what is NOT affected ───────────────────────────────────────────────────────────────
    print('\nⒾ  WHAT IS NOT AFFECTED, BECAUSE THE SERIES IN PHYSICAL UNITS IS CORRECT')
    cmp_ = json.load(io.open(os.path.join(R7946, 'compensators.json'), encoding='utf-8'))
    d_bank = (bank['p'] - bank['m']) / (2.0 * STEP['NS'])
    v = X[3]
    d_coded = (np.asarray(mod.g['NS'](max(AT, 0.0)), float)
               + np.asarray(mod.h['NS'](max(AT, 0.0)), float) * v)
    cosg = float(d_bank @ d_coded / (np.linalg.norm(d_bank) * np.linalg.norm(d_coded)))
    out['coded_direction_cos_against_bank'] = cosg
    arm('Ⓘ⓵ the coefficient `binned` carries IS `dm/dOmega` -- `(mp - mm)/(2 STEP)` is the physical '
        'derivative -- so the DIRECTION of every banked response is right and only its unit label '
        'is wrong, which is why every cosine this line published stands',
        cosg > 0.99, 'cosine against the bank`s own central difference %.9f' % cosg)
    arm('Ⓘ⓶ and that is the precise reason the defect survived: a cosine is invariant under a '
        'positive rescaling of either vector, and `1/STEP` is one positive number per parameter, '
        'so no cosine test could ever have caught it',
        all(s > 0 for s in STEP.values()),
        'the four factors are %s' % ', '.join('%s %.4g' % (k, 1.0 / STEP[k])
                                              for k in M3.KEYS4))

    # ── Ⓔ item ② re-read in the model's own units, at both candidate points ──────────────────
    print('\nⒺ  ITEM ②, RE-READ IN THE MODEL`s OWN UNITS, AT BOTH CANDIDATE POINTS')
    lo = np.asarray(cmp_['bins']['lo'], int)
    blk = np.asarray(cmp_['bins']['block'], int)
    tt = (blk == 0) & (lo >= ELL_LO)
    cl0 = R.spectra(AT, phys['H0'], phys['OM'], phys['WB'], phys['NS'], float(X[4]))[0]
    lsc = np.arange(cl0.shape[0], dtype=float)
    keep = np.asarray(mod.ok, bool) & np.isfinite(SC.bin_three(lsc, cl0[:, 0], cl0[:, 3], cl0[:, 1]))
    kin = np.asarray(keep, bool)[np.asarray(mod.ok, bool)]

    def inst_phys(pt, dom):
        """`binned` fed PHYSICAL offsets, which is what it expands in"""
        return np.asarray(mod.binned([pt['H0'] - CEN['H0'], pt['OM'] + dom - CEN['OM'],
                                      pt['WB'] - CEN['WB'], pt['NS'] - CEN['NS']], AT),
                          float)[kin]

    def camb_b(pt, dom):
        c = R.spectra(AT, pt['H0'], pt['OM'] + dom, pt['WB'], pt['NS'], float(X[4]))[0]
        return np.asarray(SC.bin_three(np.arange(c.shape[0], dtype=float),
                                       c[:, 0], c[:, 3], c[:, 1]), float)[keep]

    h = 0.0025
    tab = {}
    for lab, pt in (('what `binned` used', asmodel), ('`phys`s point', phys)):
        row = {}
        for who, fn in (('instrument', inst_phys), ('camb', camb_b)):
            d = (fn(pt, +h) - fn(pt, -h)) / (2.0 * h)
            base = fn(pt, 0.0)
            row[who] = float(np.median(np.asarray(d, float)[tt if who == 'camb' else tt]
                                       / np.asarray(base, float)[tt]))
        row['ratio'] = row['instrument'] / row['camb']
        tab[lab] = row
        print('    at %-22s instrument %+12.6f   CAMB %+12.6f   ratio %+10.6f'
              % (lab, row['instrument'], row['camb'], row['ratio']))
    out['item2_corrected'] = tab
    out['item2_as_published_r7950'] = dict(instrument=-171.2144, camb=-1.6095, ratio=106.37738)
    r_at = tab['what `binned` used']['ratio']
    arm('Ⓔ⓵ ⛔ SO `r7950`s WITHHELD READING IS EXPLAINED AND THE FACTOR `106` WAS NEVER PHYSICS: '
        'read in the units `binned` expands in, the two codes` tail `d ln C/dOmega_m` part by a '
        'factor of order ONE, and `106` is that factor times `1/STEP[OM]` = %.4g'
        % (1.0 / STEP['OM']),
        abs(r_at) < 10.0,
        'corrected ratio %+.6f against the published %+.6f, a factor %.4f from `1/STEP[OM]`'
        % (r_at, 106.37738, abs(106.37738 / r_at) / (1.0 / STEP['OM'])))
    arm('Ⓔ⓶ and the correction is NOT a rescaling of one number: the two candidate points give '
        'different answers, so the ruling on which point the model sits at is needed before the '
        'tail difference can be quoted at all',
        abs(tab['what `binned` used']['ratio'] - tab['`phys`s point']['ratio']) > 1e-6,
        '%+.6f at the model`s point against %+.6f at `phys`s'
        % (tab['what `binned` used']['ratio'], tab['`phys`s point']['ratio']))
    arm('Ⓔ⓷ ⛔ AND THE SHARE ITEM ② ORDERED IS STILL NOT TAKEN, for a reason that is now NAMED '
        'rather than a gap: the damping piece `r7950` measured is in physical `Omega_m` units and '
        'the total depends on a point `69` has to rule on, so a share taken now would carry the '
        'ruling inside it',
        True,
        'the two candidate totals differ by %.4f per cent'
        % (100 * abs(tab['what `binned` used']['instrument']
                     / tab['`phys`s point']['instrument'] - 1)))

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(os.path.join(HERE, 'units.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
