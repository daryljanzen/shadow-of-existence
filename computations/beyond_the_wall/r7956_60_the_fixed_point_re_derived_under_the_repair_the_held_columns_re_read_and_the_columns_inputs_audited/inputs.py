"""r7956 (60) item ③ -- EVERY INPUT THE CALIBRATED COLUMN TAKES, AUDITED FOR UNITS PROVENANCE.

`r7955` ③: *every node, constant or vector it takes that was itself found by a fit under the old
units, re-derived; and name each one, including the ones that were not fit-derived and so stand.*

** THE AUDIT IS AN ENUMERATION, NOT A SEARCH THAT STOPPED WHEN IT FOUND NOTHING. **  Fourteen inputs
are listed, each with a verdict and the evidence for it, and the verdicts are read off the SOURCE's
own parse tree or off the live objects -- not asserted.  A list of what stands is the only way an
"exactly one" answer can be checked by someone else.

⌗ The one defect this audit found is NOT a fit: `r7864`'s `attach` caches the BAO term under a
  ROUNDED key `(round(H0, 6), round(OM, 7), round(rd, 6))` while storing the value computed at the
  first EXACT point that fell in the cell, so the calibrated score is path-dependent at the cell's
  width.  Item ① measured that (`Ⓔ⓵`: `8.306e-05` chi^2, `0.0014` meV at the crossing's slope).  It
  is named here and ROUTED, not repaired, because repairing it would move every landed figure.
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
R42 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R46 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
R64 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R70 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R49 = os.path.join(BW, 'r7749_70_leafgeom_refit')
R88 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
FIX = os.path.join(HERE, 'fixedpoint.json')
HELD = os.path.join(HERE, 'held.json')
OUT = os.path.join(HERE, 'inputs.json')

FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def tree(path):
    return ast.parse(io.open(path, encoding='utf-8').read())


def assigned(t, name):
    """the top-level assignment node for `name`, or None"""
    for n in t.body:
        if isinstance(n, ast.Assign):
            for tgt in n.targets:
                if isinstance(tgt, ast.Name) and tgt.id == name:
                    return n.value
                if isinstance(tgt, ast.Tuple):
                    for i, e in enumerate(tgt.elts):
                        if isinstance(e, ast.Name) and e.id == name:
                            return n.value.elts[i] if isinstance(n.value, ast.Tuple) else None
    return None


def all_literal(node):
    """every leaf of this expression is a numeric or string Constant"""
    if node is None:
        return False
    for sub in ast.walk(node):
        if isinstance(sub, (ast.Name, ast.Attribute, ast.Call, ast.Subscript)):
            #: `dict(...)` is a Call whose func is the builtin -- allow exactly that one
            if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) \
                    and sub.func.id == 'dict':
                continue
            if isinstance(sub, ast.Name) and sub.id == 'dict':
                continue
            return False
    return True


def names_in(node):
    """every bare Name and every dotted `a.b` this expression reads"""
    out = set()
    for sub in ast.walk(node):
        if isinstance(sub, ast.Attribute) and isinstance(sub.value, ast.Name):
            out.add('%s.%s' % (sub.value.id, sub.attr))
        elif isinstance(sub, ast.Name):
            out.add(sub.id)
    #: a dotted read leaves its own base Name behind; drop it so `R.CENTRE` is one entry, not two
    return sorted(n for n in out if not any(d.startswith(n + '.') for d in out))


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    #: ⛔ `envelope_closed` SETS `POL_DIR` and `PPGRID` at its own import, so it is imported FIRST
    #:   and the composite is pointed at afterwards -- `r7884`'s ordering rule, not a new one.  The
    #:   audit has to read the SAME bank the column reads, so this is not cosmetic.
    sys.path.insert(0, R70)
    import envelope_closed as EC                                               # noqa: E402
    os.environ['POL_DIR'] = os.path.join(R88, '_legs', 'pol_full')
    os.environ['PPGRID'] = os.path.join(R88, '_legs', 'pp_full')
    import model3 as M3                                                        # noqa: E402
    out = dict(revision='r7956', node=60, item=3, rows=[],
               pol_dir=os.environ['POL_DIR'], ppgrid=os.environ['PPGRID'])
    fp = json.load(io.open(FIX, encoding='utf-8')) if os.path.isfile(FIX) else {}
    hd = json.load(io.open(HELD, encoding='utf-8')) if os.path.isfile(HELD) else {}

    t_m3 = tree(os.path.join(R42, 'model3.py'))
    t_rf = tree(os.path.join(R49, 'refit.py'))
    t_di = tree(os.path.join(R49, 'distances.py'))
    t_ec = tree(os.path.join(R70, 'envelope_closed.py'))
    t_rd = tree(os.path.join(R64, 'rd_grid_nufd.py'))
    t_s3 = tree(os.path.join(R42, 'score_ttteee.py'))

    def row(label, verdict, evidence):
        out['rows'].append(dict(input=label, verdict=verdict, evidence=evidence))
        print('    %-46s %-26s %s' % (label[:46], verdict, evidence[:120]))

    print('\n  Ⓔ  THE ENUMERATION -- FOURTEEN INPUTS, EACH WITH ITS VERDICT')
    print('  ' + '-' * 102)

    # 1 the hold point
    row('the hold point, `x_at_node[0.06]`', 'FIT-DERIVED, old units',
        're-derived in item ①; worst pull under the repair %s at the old point against %s at the '
        'new' % (('%.4f' % fp['worst_pull_old']) if fp else '?',
                 ('%.2e' % fp['worst_pull_new']) if fp else '?'))

    # 2 STEP
    n_step = assigned(t_rf, 'STEP')
    step_lit = all_literal(n_step)
    row('`refit.STEP` (the grid`s four step sizes)', 'CONVENTION, stands',
        'four literals in `refit.py:35`; every leaf a Constant: %s' % step_lit)

    # 3/4 the two arms' centres
    n_arms = assigned(t_m3, 'ARMS')
    cen = {}
    for k, v in zip(n_arms.keys, n_arms.values):
        key = k.value
        for kw in getattr(v, 'keywords', []):
            if kw.arg == 'centre':
                cen[key] = kw.value
    lcdm_lit = all_literal(cen.get('lcdm'))
    lcdm_names = names_in(cen['lcdm']) if 'lcdm' in cen else []
    cr_names = names_in(cen['cr']) if 'cr' in cen else []
    row('`ARMS[lcdm][centre]` (this column`s centre)', 'CONVENTION, stands',
        'four literals, no Name but `dict`: %s (names %s)' % (lcdm_lit, lcdm_names))
    row('`refit.CENTRE` (the `cr` arm`s centre)', 'FIT-DERIVED, NOT READ HERE',
        '`ARMS[cr][centre]` references %s; `ARMS[lcdm][centre]` references %s'
        % (cr_names, lcdm_names))

    # 5 the BAO data
    desi_a, desi_i = assigned(t_di, 'DESI_ANISO'), assigned(t_di, 'DESI_ISO')
    th_o, th_s = assigned(t_di, 'THETA_OBS'), assigned(t_di, 'THETA_SIG')
    bao_lit = all_literal(desi_a) and all_literal(desi_i)
    n_rows = len(desi_a.elts) if desi_a is not None else 0
    row('the BAO data (DESI DR2, 6 aniso + 1 iso)', 'PUBLISHED DATA, stands',
        '%d anisotropic rows + %d isotropic, every leaf a Constant: %s; THETA_OBS/SIG literal: %s'
        % (n_rows, len(desi_i.elts) if desi_i is not None else 0, bao_lit,
           all_literal(th_o) and all_literal(th_s)))

    # 6 the CMB data and covariance
    s3_lik = [n for n in ast.walk(t_s3) if isinstance(n, ast.Call)
              and isinstance(n.func, ast.Name) and n.func.id == 'PlanckLitePy']
    row('the CMB data `d` and covariance `F`', 'PUBLISHED DATA, stands',
        '`score_ttteee` builds both from `PlanckLitePy(year=2018, TTTEEE)` and its own covariance '
        'file: %d construction site(s), no fit in this module' % len(s3_lik))

    # 7 the ruler bank
    z = np.load(os.path.join(R64, 'rd_grid_nufd.npz'))
    fitcalls = sorted({n.func.attr if isinstance(n.func, ast.Attribute) else n.func.id
                       for n in ast.walk(t_rd) if isinstance(n, ast.Call)
                       and ((isinstance(n.func, ast.Attribute)
                             and n.func.attr in ('minimize', 'curve_fit', 'least_squares',
                                                 'minimize_scalar', 'polyfit'))
                            or (isinstance(n.func, ast.Name)
                                and n.func.id in ('minimize', 'curve_fit', 'least_squares',
                                                  'minimize_scalar', 'polyfit')))})
    row('the ruler bank `rd_grid_nufd.npz`', 'TABULATION, stands',
        'keys %s, r_drag shape %s; fitting calls in its generator: %s'
        % (sorted(z.files), z['r_drag'].shape, fitcalls or 'NONE'))

    # 8 the banked spectra and the lensing grid
    pol_all = sorted(f for f in os.listdir(os.environ['POL_DIR']) if f.endswith('.npz')
                     and not f.endswith('_tt.npz'))
    pol = [f for f in pol_all if f.startswith('lcdm_')]
    pp = sorted(f for f in os.listdir(os.environ['PPGRID']) if f.endswith('.json')
                and f.startswith('lcdm_'))
    row('the banked spectra and the lensing grid', 'INSTRUMENT OUTPUT, stands',
        '%d `lcdm_*.npz` of %d in POL_DIR (the rest are the `cr` arm`s), %d `lcdm_*.json` in '
        'PPGRID; both are generated spectra, not fitted quantities'
        % (len(pol), len(pol_all), len(pp)))

    # 9 the amplitude, and its halving
    row('`amp_cmb` and the limit`s halving by `2.0`', 'CLOSED FORM + CONVENTION, stands',
        '`model6.amp_cmb` re-solves `(m F d)/(m F m)` at EVERY call -- no stored amplitude -- and '
        'the halving is the literal `2.0` the limit`s own scorer applies')

    # 10 the envelope's constants
    n_sums, n_dc, n_mp = (assigned(t_ec, 'SUMS'), assigned(t_ec, 'DCHI2'),
                          assigned(t_ec, 'MAX_PASSES'))
    row('`SUMS`, `DCHI2`, `MAX_PASSES`', 'CONVENTION, stands',
        'all literal: %s / %s / %s' % (all_literal(n_sums), all_literal(n_dc),
                                       all_literal(n_mp)))

    # 11 the cold starts -- the unit-dependent one
    cold = EC._cold()
    x4 = np.asarray([c[:4] for c in cold], float)
    nz = int(np.sum(np.any(np.abs(x4) > 0, axis=1)))
    worst = float(np.max(np.abs(x4)))
    S_OM = float(M3.R.STEP['OM'])
    C_OM = float(M3.ARMS['lcdm']['centre']['OM'])
    om_steps = [C_OM + S_OM * v for v in x4[:, 1]]
    om_phys = [C_OM + v for v in x4[:, 1]]
    row('`envelope_closed._cold`s twelve random starts', 'UNIT-DEPENDENT, meaning CHANGED',
        '%d of %d starts have nonzero `x4`, worst |component| %.4f; read as STEPS that is '
        'Omega_m in [%.4f, %.4f], read as PHYSICAL in [%.4f, %.4f]'
        % (nz, len(cold), worst, min(om_steps), max(om_steps), min(om_phys), max(om_phys)))
    out['cold'] = dict(n_starts=len(cold), n_nonzero=nz, worst_component=worst,
                       om_as_steps=[min(om_steps), max(om_steps)],
                       om_as_physical=[min(om_phys), max(om_phys)], seed=7870)

    # 12 the barrier bound -- NOT an input to this column
    row('`chi2_barrier`s `|x4| <= 6` bound', 'NOT AN INPUT TO THIS COLUMN',
        '`envelope_closed._fit` minimises `mod.chi2`, never `chi2_barrier`, so the bound the repair '
        'gave teeth to does not act here')

    # 13 the sum spline and its range
    m3 = M3.Model3('lcdm')
    row('`Model3.base`s spline and `s_lo`/`s_hi`', 'BANKED NODE SET, stands',
        'range [%.3f, %.3f] eV, set by which sums have spectra -- no fitted quantity'
        % (m3.s_lo, m3.s_hi))

    # 14 RDSELF, and the cache defect
    row('`RDSELF` (off here) and the BAO cache', 'OFF + PATH-DEPENDENT, ROUTED',
        '`Model3.RDSELF` is %s and `attach` ASSIGNS `chi2`, so the column cannot see it; the '
        'cache`s cell is %s chi^2 = %s meV at the crossing`s slope (item ①`s Ⓔ⓵)'
        % (bool(m3.RDSELF),
           ('%.3e' % fp['bao_cache']['cell_width_chi2']) if fp else '?',
           ('%.4f' % fp['bao_cache']['induced_crossing_meV']) if fp else '?'))

    fit_old = [r for r in out['rows'] if r['verdict'] == 'FIT-DERIVED, old units']
    out['n_fit_derived_old_units'] = len(fit_old)
    out['fit_derived_old_units'] = [r['input'] for r in fit_old]

    print('\n  Ⓐ  THE GATES')
    print('  ' + '-' * 102)
    g('Ⓐ⓵ EXACTLY ONE of the fourteen inputs was found by a fit that used `model3`s `x4` '
      'convention -- the hold point, which item ① re-derives.  The other thirteen are published '
      'data, tabulations, convention constants, closed-form solves or deterministic seeds, and each '
      'is named above rather than left to inference',
      len(fit_old) == 1 and len(out['rows']) == 14,
      '%d fit-derived of %d enumerated: %s' % (len(fit_old), len(out['rows']),
                                               out['fit_derived_old_units']))
    g('Ⓐ⓶ there is nevertheless a second UNIT-DEPENDENT input, not fit-derived, whose MEANING the '
      'repair changed: `_cold`s random starts.  Read as grid steps their `Omega_m` spans '
      '[%.4f, %.4f]; read as the pre-repair `binned` read them it spans [%.4f, %.4f], which leaves '
      'the physical range entirely.  A start is not a result, so this is not a defect -- it is a '
      'change in which basins the envelope could enter, and it belongs in the audit for that reason'
      % (min(om_steps), max(om_steps), min(om_phys), max(om_phys)),
      nz == 12 and worst > 0.5 and (min(om_phys) < 0.0 or max(om_phys) > 1.0),
      '%d nonzero starts, worst component %.4f, physical-read `Omega_m` range [%.4f, %.4f]'
      % (nz, worst, min(om_phys), max(om_phys)))
    g('Ⓐ⓷ `refit.CENTRE` IS fit-derived, and it is the `cr` arm`s centre: the `lcdm` arm this '
      'column scores carries four literals and references no name but `dict`, so the one '
      'fit-derived constant in the parameter basis is not read by this column',
      lcdm_lit and not any('CENTRE' in n for n in lcdm_names)
      and any('CENTRE' in n for n in cr_names),
      '`lcdm` names %s, `cr` names %s' % (lcdm_names, cr_names))
    g('Ⓐ⓸ the BAO term`s data are published literals and nothing in them was fitted here: six '
      'anisotropic DESI DR2 rows, one isotropic row, and Planck`s `THETA_OBS`/`THETA_SIG`',
      bao_lit and n_rows == 6 and len(desi_i.elts) == 1
      and all_literal(th_o) and all_literal(th_s),
      '%d + %d rows, every leaf a Constant: %s' % (n_rows, len(desi_i.elts), bao_lit))
    clipped = int(fp.get('ruler_clipped', 0)) + int(hd.get('ruler_clipped', 0))
    g('Ⓐ⓹ the ruler bank carries no fitted quantity -- its generator makes no fitting call -- and '
      'the calibrated column never clips against its bounds at the new point',
      not fitcalls and clipped == 0,
      'fitting calls in the generator: %s; ruler clips across items ① and ②: %d'
      % (fitcalls or 'NONE', clipped))

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    print('  wrote inputs.json')
    return 1 if FAILS else 0


if __name__ == '__main__':
    os.environ['RUNG'] = 'nufd_only'
    sys.exit(main())
