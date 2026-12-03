#!/usr/bin/env python3
"""r7944+60, order `r7943` item ①: ** THE PARAMETER BASIS OF BOTH INSTRUMENTS, OFF THE PARSE TREE. **

69's question is whether the sign of `Σ`'s correlation with `H0` and `Ω_m` -- opposite in the two
instruments -- is a BASIS artefact.  A different basis flips exactly that pair: `Ω_m` with or
without the neutrinos, `ω_c` or `Ω_m` held, `H0` or `θ_*` free.  So this module states each
instrument's basis and then says whether a Jacobian is owed.

** WHY THE PARSE TREE AND NOT THE PROSE. **  Both files SAY what they hold, in docstrings and
comments, and a substring test on those sentences would pin their spelling and nothing else -- the
liability `r7942` removed rather than adjudicated.  The claims here are about WHICH NAMES enter
which assignment and which keywords reach `set_cosmology`, read off `ast`, so a rename or a
re-spelling cannot pass and a change of content cannot pass either.

⚠ ** AND THE STRUCTURAL READ IS NOT TRUSTED ALONE. **  `Ⓑ⓶` is also MEASURED: the instrument's
background is built at two sums with `Ω_m` held and the cold sector's own fall is compared against
`ΔΩ_ν` by arithmetic.  A comment can be stale; a density cannot.
"""
import ast
import io
import json
import os
import subprocess
import sys
import time

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import glob                                                                  # noqa: E402

import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7749 = os.path.join(BW, 'r7749_70_leafgeom_refit')
R7923C = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
ACOUSTIC = os.path.join(BW, 'ACOUSTIC_two_arm.py')
OUT = os.path.join(HERE, 'basis.json')

#: the shared point: the `lcdm` centre, at the calibrated node's sum
PT = dict(H0=67.40, OM=0.3150, WB=0.0224, NS=0.965)
AT = 0.06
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


def assigns(path):
    """every top-level-or-nested `name = expr` in the file, name -> list of value nodes"""
    out = {}
    for node in ast.walk(tree(path)):
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    out.setdefault(t.id, []).append(node.value)
    return out


def names_in(node):
    """the set of bare NAMES the expression reads -- the claim, free of spelling"""
    return {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}


def literal(path, name):
    """the one top-level literal assigned to `name`, evaluated from the parse tree"""
    for node in tree(path).body:
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return ast.literal_eval(node.value)
    raise RuntimeError('%s has no top-level literal %s' % (path, name))


def dict_call(path, name):
    """`name = dict(k=v, ...)` read as a mapping off the parse tree"""
    for node in tree(path).body:
        if (isinstance(node, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == name for t in node.targets)
                and isinstance(node.value, ast.Call)
                and getattr(node.value.func, 'id', None) == 'dict'):
            return {kw.arg: ast.literal_eval(kw.value) for kw in node.value.keywords}
    raise RuntimeError('%s has no top-level dict(...) %s' % (path, name))


def fn(path, name):
    for node in tree(path).body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return node
    raise RuntimeError('%s has no top-level def %s' % (path, name))


def background(mnu, om, h0=None, wb=None, ns=None):
    """the instrument's background at one configuration, in its own process

    ⛔ `ACOUSTIC_two_arm` builds its whole background AT IMPORT from the environment, so one
    process can hold exactly one configuration.  A subprocess per point is not a convenience here,
    it is the only way to have two.
    """
    env = dict(os.environ)
    env.update(NOPROJ='1', NK='1', ARM='lcdm', BVEL='1', NUFD='1', HIER='1',
               LH0=repr(float(PT['H0'] if h0 is None else h0)),
               LOM=repr(float(om)), WBH2=repr(float(PT['WB'] if wb is None else wb)),
               NS=repr(float(PT['NS'] if ns is None else ns)), MNU=repr(float(mnu)))
    code = ('import json, numpy as np, ACOUSTIC_two_arm as A\n'
            'ag = np.asarray(A.ag, float)\n'
            'print("@@" + json.dumps(dict('
            'R_S=float(A.R_S), D_M=float(A.D_M), L_A=float(A.L_A), H0=float(A.H0),'
            'OM=float(A.OM), OB=float(A.OB), ONU=float(A.ONU), OCDM=float(A.OCDM),'
            'ONU_EARLY=float(A.ONU_EARLY), ONU_FD=float(A.ONU_FD), OL=float(A.OL),'
            'FNU=float(A.FNU), OR=float(A.OR),'
            'dust_at_1=float((A.OM - A.ONU_EARLY) + A.Onu_of(1.0)),'
            'a_grid=[float(ag.min()), float(ag.max())],'
            'Hphys_1=float(A.Hphys(1.0)), Hphys_01=float(A.Hphys(0.1)),'
            'Hphys_001=float(A.Hphys(0.01)))))\n')
    p = subprocess.run([sys.executable, '-c', code], cwd=BW, env=env,
                       capture_output=True, text=True, timeout=600)
    if p.returncode != 0:
        raise RuntimeError('background(%r, %r) failed: %s' % (mnu, om, p.stderr[-2000:]))
    line = [l for l in p.stdout.splitlines() if l.startswith('@@')][-1]
    return json.loads(line[2:])


def camb_at(mnu, om, h0=None, wb=None, ns=None):
    """CAMB's own derived background at the SAME convention cc66's wrapper builds"""
    import camb
    h0 = float(PT['H0'] if h0 is None else h0)
    wb = float(PT['WB'] if wb is None else wb)
    ns = float(PT['NS'] if ns is None else ns)
    om_m = float(om) * (h0 / 100.0) ** 2

    def build(onu):
        p = camb.CAMBparams()
        p.set_cosmology(H0=h0, ombh2=wb, omch2=max(om_m - wb - onu, 1e-4), mnu=float(mnu),
                        num_massive_neutrinos=3, tau=0.054)
        p.InitPower.set_params(As=2.1e-9, ns=ns)
        return p
    p = build(build(0.0).omnuh2)
    r = camb.get_results(p)
    d = r.get_derived_params()
    return dict(omnuh2=float(p.omnuh2), omch2=float(p.omch2), ombh2=float(p.ombh2),
                om_m=om_m, thetastar=float(d['thetastar']), rstar=float(d['rstar']),
                DAstar=float(d['DAstar']), rdrag=float(d['rdrag']),
                num_nu_massive=int(p.num_nu_massive))


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    out = dict(revision='r7944', node=60, item=1, at=AT, point=dict(PT))

    # ── Ⓑ⓵ the instrument's four directions, its step registry and its centre ──────────────────
    print('\n  Ⓑ⓵  THE INSTRUMENT TAKES `[H0, Ω_m, ω_b, n_s]` AS STEP OFFSETS, PLUS `Σ` AND `τ`')
    print('  ' + '-' * 102)
    step = dict_call(os.path.join(R7749, 'refit.py'), 'STEP')
    centre_refit = dict_call(os.path.join(R7749, 'refit.py'), 'CENTRE')
    arms = None
    for node in tree(os.path.join(R7842, 'model3.py')).body:
        if (isinstance(node, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == 'ARMS' for t in node.targets)):
            for k, v in zip(node.value.keys, node.value.values):
                if ast.literal_eval(k) == 'lcdm':
                    cen = [kw.value for kw in v.keywords if kw.arg == 'centre'][0]
                    arms = {kw.arg: ast.literal_eval(kw.value) for kw in cen.keywords}
    out['step_registry'] = step
    out['centre_refit'] = centre_refit
    out['centre_lcdm'] = arms
    g('Ⓑ⓵ᵃ the step registry names exactly the four `(H0, Ω_m, ω_b, n_s)` and no fifth -- so the '
      'matter parameter is `Ω_m` and not `ω_c` or `ω_m`, and `θ_*` is not among them',
      sorted(step) == ['H0', 'NS', 'OM', 'WB'],
      'STEP = %s' % json.dumps(step, sort_keys=True))
    g('Ⓑ⓵ᵇ and the `lcdm` arm\'s centre carries the same four keys',
      arms is not None and sorted(arms) == ['H0', 'NS', 'OM', 'WB'],
      'centre = %s' % json.dumps(arms, sort_keys=True))

    #: the six-vector's own unpacking, off `Model6.chi2`'s parse tree: `x4, s, tau = x6[:4], ...`
    m6 = tree(os.path.join(R7846, 'model6.py'))
    chi2 = [n for n in ast.walk(m6)
            if isinstance(n, ast.FunctionDef) and n.name == 'chi2'][0]
    unpack = [n for n in ast.walk(chi2) if isinstance(n, ast.Assign)
              and isinstance(n.targets[0], ast.Tuple)]
    tgt = [e.id for e in unpack[0].targets[0].elts] if unpack else []
    idx = sorted({int(ast.literal_eval(n.slice))
                  for n in ast.walk(unpack[0].value) if isinstance(n, ast.Subscript)
                  and isinstance(n.slice, ast.Constant)}) if unpack else []
    out['x6_unpacking'] = dict(targets=tgt, scalar_indices=idx)
    g('Ⓑ⓵ᶜ `Model6.chi2` splits its six-vector as the four step offsets, then `Σ`, then `τ` -- '
      'read off the unpacking itself, not off the docstring that describes it',
      tgt == ['x4', 's', 'tau'] and idx == [4, 5],
      'targets %s, scalars x6[%s]' % (tgt, '], x6['.join(str(i) for i in idx)))

    #: `L_A` is a DIAGNOSTIC: it is assigned FROM `D_M` and `R_S`, never read as a parameter
    aco = assigns(ACOUSTIC)
    la = names_in(aco['L_A'][0])
    g('Ⓑ⓵ᵈ `θ_*` is never held: `L_A` is assigned FROM the background\'s own `D_M` and `R_S`, and '
      'no environment knob sets it',
      la == {'np', 'D_M', 'R_S'} and 'L_A' not in literal_env_keys(),
      'L_A reads %s' % sorted(la))

    # ── Ⓑ⓶ Ω_m includes the neutrinos, structurally AND by measurement ────────────────────────
    print('\n  Ⓑ⓶  `Ω_m` IS THE TOTAL, NEUTRINOS INCLUDED -- AND THE COLD SECTOR IS WHAT MOVES')
    print('  ' + '-' * 102)
    onu, ocdm = names_in(aco['ONU'][0]), names_in(aco['OCDM'][0])
    om_of = names_in(aco['Om_of'][0])
    out['acoustic_assignments'] = dict(ONU=sorted(onu), OCDM=sorted(ocdm), Om_of=sorted(om_of))
    g('Ⓑ⓶ᵃ `ONU` is formed from `MNU` and `H0` alone -- the `93.14` rule -- so a sum is a density '
      'in this file and not a knob with its own fraction',
      onu == {'MNU', 'H0'}, 'ONU reads %s' % sorted(onu))
    g('Ⓑ⓶ᵇ `OCDM` SUBTRACTS the neutrinos from `Ω_m`: it reads exactly `OM`, `OB` and `ONU`, so '
      '`ω_cb = Ω_m h² - ω_ν` and `Ω_m` is the total',
      ocdm == {'OM', 'OB', 'ONU'}, 'OCDM reads %s' % sorted(ocdm))
    g('Ⓑ⓶ᶜ and the clustering source carries `(OM - ONU)`, not `OM`',
      {'OM', 'ONU'} <= om_of, 'Om_of reads %s' % sorted(om_of))

    b0 = background(AT, PT['OM'])
    b1 = background(2 * AT, PT['OM'])
    out['background'] = {'Sigma=%.6g' % AT: b0, 'Sigma=%.6g' % (2 * AT): b1}
    d_onu = b1['ONU'] - b0['ONU']
    d_ocdm = b1['OCDM'] - b0['OCDM']
    out['measured'] = dict(d_ONU=d_onu, d_OCDM=d_ocdm, sum_of_the_two=d_onu + d_ocdm,
                           d_OM=b1['OM'] - b0['OM'], d_OB=b1['OB'] - b0['OB'])
    g('Ⓑ⓶ᵈ MEASURED, not read: doubling the sum at fixed `Ω_m` moves the cold sector by exactly '
      'minus the neutrinos\' gain, to machine precision -- the budget closes',
      abs(d_onu + d_ocdm) < 1e-15 and abs(b1['OM'] - b0['OM']) == 0.0,
      'ΔΩ_ν %+.12e, ΔΩ_cdm %+.12e, sum %+.3e' % (d_onu, d_ocdm, d_onu + d_ocdm))
    dust = abs(b1['dust_at_1'] - b0['dust_at_1']) / b0['dust_at_1']
    hdr = max(abs(b1['Hphys_%s' % k] / b0['Hphys_%s' % k] - 1.0) for k in ('1', '01', '001'))
    out['measured'].update(dust_total_at_a1_relative_move=dust, Hphys_worst_relative_move=hdr,
                           Hphys=({k: b0['Hphys_%s' % k] for k in ('1', '01', '001')},
                                  {k: b1['Hphys_%s' % k] for k in ('1', '01', '001')}))
    #: ⛔⛭ ** `PREDICTION.md`'s `Ⓑ⓶ᵉ` IS REFUTED, AND THE REFUTATION IS WHAT THIS GATE ASSERTS. **
    #:   *I registered that the dust total at `a = 1` is UNCHANGED by the sum at fixed `Ω_m`.  It is
    #:   not.  Under `NUFD` the dust total is `(OM - ONU_EARLY) + Onu_of(a)`, and at `a = 1` that is
    #:   `OM + (ONU_FD - ONU_EARLY)` -- the file's own documented `1.2` per cent gap between its
    #:   Fermi-Dirac late density and the `93.14` rule it subtracted.  So the total moves with the
    #:   sum by exactly that gap, and the gate below asserts the IDENTITY rather than the wish.*
    id_gap = ((b1['dust_at_1'] - b1['OM']) - (b1['ONU_FD'] - b1['ONU_EARLY']),
              (b0['dust_at_1'] - b0['OM']) - (b0['ONU_FD'] - b0['ONU_EARLY']))
    out['measured']['dust_total_identity_residual'] = [float(v) for v in id_gap]
    out['measured']['ONU_FD_minus_ONU_EARLY'] = [b0['ONU_FD'] - b0['ONU_EARLY'],
                                                 b1['ONU_FD'] - b1['ONU_EARLY']]
    g('Ⓑ⓶ᵉ ⛔ REFUTED AS REGISTERED, and this gate asserts the refutation: the dust total at '
      '`a = 1` is NOT `Ω_m` but `Ω_m + (Ω_ν,FD - Ω_ν,93.14)`, so it DOES move with the sum -- by '
      'the file\'s own convention gap and by nothing else',
      max(abs(v) for v in id_gap) < 1e-15 and dust > 1e-12,
      'identity residual %.3e; relative move %.4e at a = 1; worst |ΔH/H| over a = 0.01, 0.1, 1 '
      'is %.4e' % (max(abs(v) for v in id_gap), dust, hdr))
    g('Ⓑ⓶ᶠ what survives is the claim the basis question needs: the cold sector carries the WHOLE '
      'of the clustering budget\'s change, and the residual background motion is a stated '
      'convention systematic of relative size below one part in ten thousand, not a basis '
      'difference',
      abs(d_onu + d_ocdm) < 1e-15 and dust < 1e-04,
      'budget closes to %.3e; background moves %.4e of the dust total' % (abs(d_onu + d_ocdm),
                                                                          dust))

    # ── Ⓑ⓷ the reference's basis, off cc66's own committed wrapper ────────────────────────────
    print('\n  Ⓑ⓷  THE REFERENCE HOLDS THE SAME SIX, SO NO JACOBIAN IS OWED')
    print('  ' + '-' * 102)
    refp = os.path.join(R7923C, 'ref555_deg.py')
    params = fn(refp, '_params')
    calls = [n for n in ast.walk(params) if isinstance(n, ast.Call)
             and getattr(n.func, 'attr', None) == 'set_cosmology']
    kws = sorted(kw.arg for kw in calls[0].keywords) if calls else []
    omch2 = [kw.value for kw in calls[0].keywords if kw.arg == 'omch2'][0]
    spec = fn(refp, 'spectra')
    om_m = [n.value for n in ast.walk(spec) if isinstance(n, ast.Assign)
            and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'om_m'][0]
    out['reference_basis'] = dict(set_cosmology_keywords=kws,
                                  omch2_reads=sorted(names_in(omch2)),
                                  om_m_reads=sorted(names_in(om_m)),
                                  params_signature=[a.arg for a in params.args.args],
                                  spectra_signature=[a.arg for a in spec.args.args])
    g('Ⓑ⓷ᵃ the reference passes `H0` to `set_cosmology` and passes NO acoustic angle -- neither '
      '`cosmomc_theta` nor `thetastar` is among its keywords, so `H0` is free there too',
      'H0' in kws and not ({'cosmomc_theta', 'thetastar'} & set(kws)),
      'keywords %s' % kws)
    g('Ⓑ⓷ᵇ its `omch2` is `om_m` LESS `wb` AND `onu`, so the reference\'s `Ω_m` includes the '
      'neutrinos exactly as the instrument\'s does',
      {'om_m', 'wb', 'onu'} <= names_in(omch2),
      'omch2 reads %s' % sorted(names_in(omch2)))
    g('Ⓑ⓷ᶜ and its matter parameter is the dimensionless `Ω_m`, converted by `h²` inside the '
      'wrapper -- `om_m = om * (h0/100)²` -- so the two instruments vary the same quantity',
      {'om', 'h0'} <= names_in(om_m) and 'om' in [a.arg for a in spec.args.args],
      'om_m reads %s' % sorted(names_in(om_m)))
    g('Ⓑ⓷ᵈ ⇒ ** THE TWO BASES ARE THE SAME AND NO JACOBIAN TRANSFORM IS OWED. **  The sign '
      'difference 69 asks about is not a basis artefact.',
      sorted(step) == ['H0', 'NS', 'OM', 'WB']
      and {'OM', 'OB', 'ONU'} == ocdm
      and {'om_m', 'wb', 'onu'} <= names_in(omch2)
      and not ({'cosmomc_theta', 'thetastar'} & set(kws)))

    # ── Ⓑ⓸/Ⓑ⓹ the one residual difference: the neutrino density relation ──────────────────────
    print('\n  Ⓑ⓸  THE ONE RESIDUAL DIFFERENCE IS THE NEUTRINO DENSITY RELATION, AND IT IS PRICED')
    print('  ' + '-' * 102)
    c0 = camb_at(AT, PT['OM'])
    h2 = (PT['H0'] / 100.0) ** 2
    mine_onuh2 = b0['ONU'] * h2
    rel_onu = abs(mine_onuh2 / c0['omnuh2'] - 1.0)
    mine_ocbh2 = (b0['OCDM'] + b0['OB']) * h2
    rel_ocb = abs(mine_ocbh2 / (c0['omch2'] + c0['ombh2']) - 1.0)
    out['nu_density'] = dict(mine_omnuh2=mine_onuh2, camb_omnuh2=c0['omnuh2'],
                             relative=rel_onu, mine_omcbh2=mine_ocbh2,
                             camb_omcbh2=c0['omch2'] + c0['ombh2'], relative_cb=rel_ocb,
                             camb=c0, mine_ONU_FD=b0['ONU_FD'],
                             mine_ONU_FD_omega=b0['ONU_FD'] * h2)
    g('Ⓑ⓸ the two `ω_ν` at `Σ = %.2f` eV differ by under one per cent -- the `93.14` rule against '
      'CAMB\'s own integral' % AT, rel_onu < 0.01,
      'mine %.9e against CAMB %.9e, %.4f per cent' % (mine_onuh2, c0['omnuh2'], 100 * rel_onu))
    g('Ⓑ⓹ and the derived `ω_cb` the two instruments reach from the SAME `(H0, Ω_m, ω_b)` differs '
      'by that much and no more',
      rel_ocb < 0.01,
      'mine %.9f against CAMB %.9f, %.4f per cent' % (mine_ocbh2, c0['omch2'] + c0['ombh2'],
                                                      100 * rel_ocb))

    out['gates_ran'], out['gates_failed'] = RAN, FAILS
    out['seconds'] = time.time() - t0
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ' + '=' * 102)
    print('  %d gate(s) ran, %d failed   (%.1f s)' % (len(RAN), len(FAILS), out['seconds']))
    if FAILS:
        print('  FAILED: ' + '; '.join(FAILS))
    return 1 if FAILS else 0


def literal_env_keys():
    """every environment key `ACOUSTIC_two_arm` reads, off its own parse tree"""
    keys = set()
    for n in ast.walk(tree(ACOUSTIC)):
        if isinstance(n, ast.Call) and getattr(n.func, 'attr', None) in ('get', 'getenv'):
            if n.args and isinstance(n.args[0], ast.Constant):
                keys.add(n.args[0].value)
        if isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Constant):
            tgt = n.value
            if getattr(tgt, 'attr', None) == 'environ':
                keys.add(n.slice.value)
    return keys


if __name__ == '__main__':
    sys.exit(main())
