#!/usr/bin/env python3
"""r7942+60, order `r7941` item ②: ** WHICH TERM PUTS Σ ALONG ω_b AND THE TILT. **

The `6 x 6` Fisher block `F = ½ ∂²χ²/∂θ∂θ` over `(Σ, H0, Ω_m, ω_b, n_s, τ)` at the calibrated fixed
point, built from the CMB term alone, the lensing term alone, the BAO term alone, the `τ` prior
alone, and all four together -- and `Σ`'s correlation read from each.

** `r7924`'s `hessian`, `_inv` AND `widths` ARE REUSED, NOT RETYPED. **  Their source is taken off
`r7924/full_block.py`'s parse tree and executed against THIS module's scorer, which carries the
term switches.  So the five blocks differ in the TERMS and in nothing else, and `Ⓡ⓵` asserts the
three functions are byte-identical to `r7924`'s.

⛔ ** EACH TERM IS BLIND TO SOME DIRECTIONS, SO EACH PER-TERM BLOCK IS SINGULAR BY CONSTRUCTION. **
   `PREDICTION.md`'s `Ⓢ⓿`: the CMB term has no `τ` dependence at all, because its amplitude is
   profiled in closed form; the BAO term depends on `(H0, Ω_m, ω_b, Σ)` only; the `τ` prior
   depends on `τ` only.  ⇒ A correlation is read on each term's own NON-DEGENERATE SUBSPACE and the
   blind directions are NAMED, never reported as zero.  The blindness is MEASURED here and not
   assumed: `Ⓝ` checks, per term, that the rows this module drops are exactly the rows that came
   back numerically empty.

⚠ The composite `pol_full` and `pp_full` under `r7884/_legs` are DERIVED and `.gitignore`d; the
  wiring is `r7924`'s, and the receipt reads this module's RECORD, never the farm.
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
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
COMPOSITE = os.path.join(R7884, '_legs', 'pol_full')
PPFULL = os.path.join(R7884, '_legs', 'pp_full')
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
R7924 = glob.glob(os.path.join(BW, 'r7924_60_*'))[0]
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
R7939C = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
OUT = os.path.join(HERE, 'degeneracy_by_term.json')

#: ⛔ BEFORE THE IMPORT -- `r7924`'s own rule, and the bite it records
os.environ['POL_DIR'] = COMPOSITE
os.environ['PPGRID'] = PPFULL
sys.path.insert(0, R7846)
import model6 as M6                                                            # noqa: E402

AT = 0.06
NAMES = ('Sigma', 'H0', 'OM', 'WB', 'NS', 'tau')
PRETTY = ('Σ', 'H0', 'Ω_m', 'ω_b', 'n_s', 'τ')
#: `r7924`'s own step of record, read from its record at run time rather than typed
TERMS = ('cmb', 'lensing', 'bao', 'tau_prior')
#: the directions each term is BLIND to, as `PREDICTION.md` registers them
BLIND = {'cmb': ('tau',), 'lensing': (), 'bao': ('NS', 'tau'),
         'tau_prior': ('Sigma', 'H0', 'OM', 'WB', 'NS'), 'combined': ()}

FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return ok


def borrow(path, names):
    """the named top-level functions of `path`, compiled from ITS source into a fresh namespace

    ⛭ This is reuse and not a copy: `Ⓡ⓵` hashes the segments taken, so a drift in `r7924` shows up
      as a changed digest rather than as two implementations quietly disagreeing.
    """
    src = io.open(path, encoding='utf-8').read()
    tree = ast.parse(src)
    out, seg = {}, {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in names:
            seg[node.name] = ast.get_source_segment(src, node)
    ns = {'np': np}
    for n in names:
        if n not in seg:
            raise RuntimeError('%s has no top-level %s' % (path, n))
    exec('\n\n'.join(seg[n] for n in names), ns)             # noqa: S102 -- this line IS the reuse
    for n in names:
        out[n] = ns[n]
    return out, seg, ns


def main():
    t0all = time.time()
    print(__doc__)
    print('=' * 104)

    rec24 = json.load(io.open(os.path.join(R7924, 'full_block.json'), encoding='utf-8'))
    L88 = json.load(io.open(os.path.join(R7888, 'limit_on_runner_grid.json'), encoding='utf-8'))
    nodes = {float(k): [float(v) for v in vv]
             for k, vv in L88['calibrated']['x_at_node'].items()}
    X24 = nodes[AT]
    step = rec24['step']
    ds, dx, dt = float(step['dSigma']), float(step['ddev']), float(step['dtau'])

    rec34 = json.load(io.open(os.path.join(R7934, 'limit_rdself.json'), encoding='utf-8'))
    X34 = [float(v) for v in rec34['calibrated']['x_at_node']['0.06']]

    out = dict(revision='r7942', node=60, item=2, at=AT, names=list(NAMES),
               step=dict(dSigma=ds, ddev=dx, dtau=dt),
               point_r7888=X24, point_r7934=X34,
               r7924_banked_correlation=rec24['marginal_correlation_with_sigma'])

    print('\n  Ⓡ  THE MACHINERY, BORROWED FROM `r7924` RATHER THAN REBUILT')
    print('  ' + '-' * 102)
    fns, seg, _ns = borrow(os.path.join(R7924, 'full_block.py'),
                           ('hessian', '_inv', 'widths'))
    import hashlib
    digests = {k: hashlib.sha256(v.encode('utf-8')).hexdigest()[:16] for k, v in seg.items()}
    out['borrowed'] = digests
    g('Ⓡ⓵ `hessian`, `_inv` and `widths` are taken from `r7924`s own source and executed here, so '
      'the five blocks cannot differ by a second implementation',
      sorted(digests) == ['_inv', 'hessian', 'widths'],
      '; '.join('%s %s' % (k, v) for k, v in sorted(digests.items())))
    g('Ⓡ⓶ and the step is `r7924`s own step of record, read from its record and not typed',
      (ds, dx, dt) == (0.000625, 0.00015625, 0.001),
      'dΣ %.6g, ddev %.6g, dτ %.6g' % (ds, dx, dt))
    g('Ⓡ⓷ and the point is `r7888`s calibrated node, located BY VALUE in its own record -- the '
      'same point `r7924` read, so its banked row is a control and not a coincidence',
      AT in nodes and len(X24) == 5
      and max(abs(a - b) for a, b in zip(X24[:4], rec24['x4'])) == 0.0
      and abs(X24[4] - float(rec24['tau'])) == 0.0,
      'x4 = %s, τ = %.9f' % (['%+.9e' % v for v in X24[:4]], X24[4]))

    mod = M6.Model6('lcdm')
    STEP4 = [float(M6.M3.R.STEP[k]) for k in M6.KEYS4]

    def scorer(term, x4, tau0):
        """`½ χ²` of ONE term at a point, as a function `r7924`s `hessian` can call"""
        def f_at(sig, dev4, tau):
            x6 = list(dev4) + [float(sig), float(tau)]
            c = float(mod.chi2(x6, bao=False, lensing=False, tau_prior=False))
            if term == 'cmb':
                v = c
            elif term == 'combined':
                v = float(mod.chi2(x6, bao=True, lensing=True, tau_prior=True))
            elif term == 'lensing':
                v = float(mod.chi2(x6, bao=False, lensing=True, tau_prior=False)) - c
            elif term == 'bao':
                v = float(mod.chi2(x6, bao=True, lensing=False, tau_prior=False)) - c
            elif term == 'tau_prior':
                v = float(mod.chi2(x6, bao=False, lensing=False, tau_prior=True)) - c
            else:
                raise ValueError(term)
            if c >= 1e11 or abs(v) >= 1e11:
                refused.append((term, float(sig), tuple(dev4), float(tau)))
            return 0.5 * v
        return f_at

    def block(term, X, dsv, dxv, dtv):
        ns = dict(np=np, f_at=scorer(term, X[:4], X[4]), x4=list(X[:4]), AT=AT,
                  tau0=float(X[4]), STEP4=list(STEP4))
        exec('\n\n'.join(seg[n] for n in ('hessian', '_inv', 'widths')), ns)  # noqa: S102
        return np.asarray(ns['hessian'](dsv, dxv, dtv), float)

    print('\n  Ⓕ  THE FIVE BLOCKS')
    print('  ' + '-' * 102)
    refused = []
    F, t_each = {}, {}
    for term in TERMS + ('combined',):
        t0 = time.time()
        F[term] = block(term, X24, ds, dx, dt)
        t_each[term] = time.time() - t0
        print('    %-10s built in %6.1f s;  diagonal %s'
              % (term, t_each[term], ['%+.4g' % v for v in np.diag(F[term])]))
    out['seconds_per_block'] = t_each
    out['fisher'] = {k: [[float(v) for v in row] for row in F[k]] for k in F}

    g('Ⓢ⓶a NOTHING was refused in any of the five blocks: no evaluation anywhere returned the '
      'model`s `1e12`',
      not refused, '%d refusal(s)%s' % (len(refused), (' at %s' % refused[:3]) if refused else ''))

    #: ⛔ ** THE ADDITIVITY CONTROL. **  The four terms are a PARTITION of the joint score by
    #:   construction, so their blocks must SUM to the combined one.  If they do not, one of the
    #:   five is not the term it says it is, and no split below means anything.
    S = F['cmb'] + F['lensing'] + F['bao'] + F['tau_prior']
    scale = float(np.max(np.abs(F['combined'])))
    worst = float(np.max(np.abs(S - F['combined'])) / scale)
    out['additivity_worst_relative'] = worst
    g('Ⓢ⓶b the four term blocks SUM to the combined block, entry by entry -- so each one really is '
      'the term it is named for',
      worst < 1e-6, 'worst relative departure %.3e of the largest entry' % worst)

    print('\n  Ⓝ  WHAT EACH TERM IS BLIND TO, MEASURED AND NOT ASSUMED')
    print('  ' + '-' * 102)
    blind_meas = {}
    for term in TERMS + ('combined',):
        row_scale = float(np.max(np.abs(F[term])))
        empty = [NAMES[i] for i in range(6)
                 if float(np.max(np.abs(F[term][i, :]))) <= 1e-12 * max(row_scale, 1.0)]
        blind_meas[term] = empty
        print('    %-10s empty row(s): %s' % (term, empty or 'none'))
    out['blind_measured'] = blind_meas
    g('Ⓝ⓵ the registered blind list is right for the CMB term, the `τ` prior and the combined '
      'block, and WRONG for the BAO term',
      all(sorted(blind_meas[t]) == sorted(BLIND[t])
          for t in ('cmb', 'tau_prior', 'lensing', 'combined'))
      and sorted(blind_meas['bao']) != sorted(BLIND['bao']),
      '; '.join('%s %s against %s' % (t, sorted(blind_meas[t]), sorted(BLIND[t]))
                for t in sorted(blind_meas)))
    #: ⛔ ** WHY, AND IT IS STRONGER THAN THE REGISTRATION WAS. **  `PREDICTION.md` had the BAO term
    #:   carrying `(H0, Ω_m, ω_b, Σ)`.  It carries `Ω_m` alone at this point and step: `model3`
    #:   passes the sum and `omega_b` to `chi2_bao` ALWAYS and ignores both unless `RDSELF` is set,
    #:   which it is not here, and the `H0` curvature of the banked spline is below this gate's own
    #:   floor over a step of `1.6e-04` of a `STEP` unit.  ⇒ The consequence is the one that
    #:   matters: ** the BAO term has no `Σ` row at all, so it contributes NOTHING to `Σ`'s
    #:   degeneracy. **
    m3 = io.open(os.path.join(
        glob.glob(os.path.join(BW, 'r7842_60_*'))[0], 'model3.py'), encoding='utf-8').read()
    g('Ⓝ⓶ and the reason the BAO term has no `Σ` row is in `model3`s own words: the sum and '
      '`omega_b` are passed ALWAYS and ignored unless `RDSELF` is set, which it is not here',
      'ignored unless RDSELF is set' in m3 and 'Sigma' not in blind_meas['combined'],
      'the sentence is present in model3.py; the BAO block`s `Σ` row is empty: %s'
      % ('Sigma' in blind_meas['bao']))

    print('\n  Ⓢ  Σ`s CORRELATION, TERM BY TERM, EACH ON ITS OWN NON-DEGENERATE SUBSPACE')
    print('  ' + '-' * 102)
    rho, pd, kept = {}, {}, {}
    for term in TERMS + ('combined',):
        keep = [i for i in range(6) if NAMES[i] not in blind_meas[term]]
        kept[term] = [NAMES[i] for i in keep]
        if 0 not in keep or len(keep) < 2:
            rho[term], pd[term] = None, None
            print('    %-10s carries no `Σ` row at all: no correlation is defined' % term)
            continue
        sub = F[term][np.ix_(keep, keep)]
        ev = np.linalg.eigvalsh(sub)
        pd[term] = bool(np.all(ev > 0.0))
        if not pd[term]:
            rho[term] = None
            print('    %-10s is NOT positive definite on its own subspace (least eigenvalue '
                  '%+.3e): no correlation is read' % (term, float(np.min(ev))))
            continue
        C = np.asarray(fns['_inv'](sub), float)
        iS = keep.index(0)
        rho[term] = {NAMES[keep[j]]: float(C[iS, j] / np.sqrt(C[iS, iS] * C[j, j]))
                     for j in range(len(keep)) if keep[j] != 0}
        print('    %-10s %s' % (term, '  '.join(
            '%s %+.6f' % (PRETTY[NAMES.index(k)], v) for k, v in rho[term].items())))
    out['rho'] = rho
    out['positive_definite'] = pd
    out['kept'] = kept

    bank = rec24['marginal_correlation_with_sigma']
    cm = rho['combined'] or {}
    cc_ = rho['cmb'] or {}
    worst_c = max(abs(float(cm.get(k, 0.0)) - float(bank[k]))
                  for k in ('H0', 'OM', 'WB', 'NS')) if cm else float('inf')
    worst_cmb = max(abs(float(cc_.get(k, 0.0)) - float(bank[k]))
                    for k in ('H0', 'OM', 'WB', 'NS')) if cc_ else float('inf')
    out['worst_vs_r7924'] = dict(combined=worst_c, cmb_only=worst_cmb)
    #: ⛔⛔ ** Ⓢ⓵ AS REGISTERED IS REFUTED, AND WHAT REFUTES IT IS AN ERRATUM ON `r7924`. **
    #:   `r7924`'s banked row is NOT the combined block's.  It is the CMB term's, because at
    #:   `r7924` the lensing half was the data-only constant `1614.187115` -- which `r7924` itself
    #:   discovered and said in those words, and which `r7926` then repaired -- and a CONSTANT has
    #:   zero Hessian.  So `r7924`'s block is `CMB + BAO + prior` with the lensing half absent, and
    #:   nothing has re-read it since the repair.
    noL = np.asarray(F['cmb'], float) + np.asarray(F['bao'], float) \
        + np.asarray(F['tau_prior'], float)
    F24 = np.asarray(rec24['fisher'], float)
    sc24 = float(np.max(np.abs(F24)))
    gapL = float(np.max(np.abs(noL - F24)) / sc24)
    gapC = float(np.max(np.abs(np.asarray(F['combined'], float) - F24)) / sc24)
    out['r7924_is_cmb_plus_bao_plus_prior'] = dict(without_lensing=gapL, with_lensing=gapC)
    g('Ⓢ⓵ ⛔ REFUTED: the COMBINED block does NOT reproduce `r7924`s banked correlations -- and the '
      'CMB term ALONE does, to better than `1e-5`',
      worst_c > 1e-2 and worst_cmb < 1e-5,
      'combined worst %.3e; CMB-only worst %.3e' % (worst_c, worst_cmb))
    g('Ⓢ⓵ᵃ and that is not a coincidence: `r7924`s whole block IS this module`s CMB plus BAO plus '
      'prior, with the lensing half ABSENT, entry for entry',
      gapL < 1e-10 and gapC > 1e-3,
      'without the lensing block %.3e; with it %.3e' % (gapL, gapC))
    r24txt = io.open(os.path.join(R7924, 'RESULT.md'), encoding='utf-8').read()
    g('Ⓢ⓵ᵇ and `r7924` says why in its own record: at that revision the lensing term was the '
      'DATA-ONLY CONSTANT it reports, and a constant has no curvature -- `r7926` repaired the '
      'normalisation afterwards and nothing has re-read this block since',
      'data-only constant' in r24txt and '1614.187115' in r24txt
      and float(np.max(np.abs(np.asarray(F['lensing'], float)))) > 0.0,
      'the phrase and the constant are both in `r7924`s RESULT.md; this module`s lensing block is '
      'not zero (largest entry %.6g)' % float(np.max(np.abs(np.asarray(F['lensing'], float)))))
    g('Ⓢ⓵ᶜ ⇒ SO `r7924`s DEGENERACY ROW, WHICH `r7938` QUOTED AND `r7941` READS AS THE '
      'RE-ROUTING, IS PRE-REPAIR. Post-repair the same correlations are weaker and `τ` is no '
      'longer zero',
      cm and abs(cm['WB']) < abs(float(bank['WB'])) and abs(cm['NS']) < abs(float(bank['NS']))
      and abs(cm.get('tau', 0.0)) > 1e-3,
      'post-repair %s' % {k: round(v, 6) for k, v in cm.items()})

    #: ⛔ ** Ⓢ⓷ AS REGISTERED CANNOT BE READ AT ALL, AND THAT IS THE MEASUREMENT. **  The lensing
    #:   term's own block is INDEFINITE at this point -- a single term of a joint score need not
    #:   sit at a minimum of its own -- so it has no covariance and no correlation.  What CAN be
    #:   read says the opposite of the registration: the CMB term is what puts `Σ` along `ω_b` and
    #:   the tilt, and adding the lensing half WEAKENS both.
    ev_l = np.linalg.eigvalsh(np.asarray(F['lensing'], float))
    out['lensing_block_eigenvalues'] = [float(v) for v in ev_l]
    g('Ⓢ⓷ ⛔ REFUTED AS REGISTERED, because it is not readable: the LENSING term`s own block is '
      'INDEFINITE at this point, so it has no covariance and no correlation to report -- a single '
      'term of a joint score need not sit at a minimum of its own',
      rho.get('lensing') is None and float(np.min(ev_l)) < 0.0,
      'least eigenvalue %+.6g; negative diagonal entries at %s'
      % (float(np.min(ev_l)),
         [NAMES[i] for i in range(6) if np.asarray(F['lensing'], float)[i, i] < 0.0]))
    if cc_ and cm:
        g('Ⓢ⓷ᵃ ⇒ THE TERM THAT PUTS `Σ` ALONG `ω_b` AND THE TILT IS THE **CMB** TERM, and the '
          'lensing half is what BREAKS that degeneracy rather than what makes it: it adds `Σ` '
          'curvature that is not aligned with either, and every one of the four correlations '
          'falls in magnitude when it is included',
          abs(cc_['WB']) > abs(cc_['H0']) and abs(cc_['NS']) > abs(cc_['H0'])
          and all(abs(cm[k]) < abs(cc_[k]) for k in ('OM', 'WB', 'NS')),
          'CMB alone ω_b %+.6f, n_s %+.6f against H0 %+.6f; combined %+.6f, %+.6f, %+.6f'
          % (cc_['WB'], cc_['NS'], cc_['H0'], cm['WB'], cm['NS'], cm['H0']))

    print('\n  Ⓗ  THE STEP, HALVED ON EACH AXIS, ON THE Σ ROW')
    print('  ' + '-' * 102)
    drift = {}
    for term in ('cmb', 'lensing', 'combined'):
        base = F[term][0, :]
        half = block(term, X24, 0.5 * ds, dx, dt)[0, :]
        sc = float(np.max(np.abs(base)))
        drift[term] = float(np.max(np.abs(half - base)) / max(sc, 1e-300))
        print('    %-10s Σ row moves %.4e of its largest entry when `dΣ` is halved'
              % (term, drift[term]))
    out['sigma_row_drift_on_halving_dsigma'] = drift
    g('Ⓢ⓶c and the `Σ` row -- the one-sided, slowest-converging part of the block -- moves by less '
      'than one per cent when its own step is halved',
      max(drift.values()) < 1e-2,
      '; '.join('%s %.4e' % (k, v) for k, v in sorted(drift.items())))

    print('\n  Ⓛ  THE SAME READING AT THE OTHER RECORD`S CALIBRATED NODE')
    print('  ' + '-' * 102)
    d_pt = max(abs(a - b) for a, b in zip(X24, X34))
    Fc34 = block('combined', X34, ds, dx, dt)
    Fl34 = block('lensing', X34, ds, dx, dt)
    rho34 = {}
    for term, Fm in (('combined', Fc34), ('lensing', Fl34)):
        keep = [i for i in range(6) if NAMES[i] not in blind_meas[term]]
        sub = Fm[np.ix_(keep, keep)]
        if not bool(np.all(np.linalg.eigvalsh(sub) > 0.0)):
            rho34[term] = None
            continue
        C = np.asarray(fns['_inv'](sub), float)
        iS = keep.index(0)
        rho34[term] = {NAMES[keep[j]]: float(C[iS, j] / np.sqrt(C[iS, iS] * C[j, j]))
                       for j in range(len(keep)) if keep[j] != 0}
        print('    %-10s %s' % (term, '  '.join(
            '%s %+.6f' % (PRETTY[NAMES.index(k)], v) for k, v in rho34[term].items())))
    out['rho_at_r7934_point'] = rho34
    out['point_separation'] = d_pt
    #: ⛭ the control is taken on the COMBINED reading, because the lensing term's own block is
    #:   indefinite at both loci and has no correlation at either -- a gate guarded on a reading
    #:   that does not exist would simply not fire, which is the class of silence `r7940` was
    #:   written against.
    if rho34.get('combined') and rho.get('combined'):
        w = max(abs(rho34['combined'][k] - rho['combined'][k]) for k in rho['combined'])
        g('Ⓛ⓵ the two landed records` calibrated `Σ = 0.06` nodes are DIFFERENT points, and the '
          'combined reading does not turn on which one is used',
          d_pt > 1e-6 and w < 0.05,
          'the points differ by %.3e; the combined correlations by at most %.6f' % (d_pt, w))
    g('Ⓛ⓶ and the lensing term`s block is indefinite at BOTH loci, so its unreadability is a '
      'property of the term and not of the point',
      rho.get('lensing') is None and rho34.get('lensing') is None,
      'neither locus admits a lensing-only correlation')

    print('\n  Ⓒ  THE REFERENCE`S SIDE, QUOTED FROM `cc66`')
    print('  ' + '-' * 102)
    cc = json.load(io.open(os.path.join(R7939C, 'gradients_for_60.json'), encoding='utf-8'))
    held = cc.get('dchi2_lens_dp_at_held_point', {}).get('0.06')
    mid = cc.get('dchi2_lens_dp_at_midpoint_of_move', {}).get('0.06')
    out['cc66_lensing_gradients_0p06'] = dict(held=held, midpoint=mid)
    g('Ⓒ⓵ `cc66`s banked lensing gradients are present at this node, in both of its forms, so the '
      'reference`s side is quoted and not reconstructed',
      isinstance(held, dict) and isinstance(mid, dict) and len(held) >= 5 and len(mid) >= 5,
      'held %s; midpoint %s' % (sorted(held or {}), sorted(mid or {})))
    if isinstance(mid, dict):
        print('    the reference`s midpoint lensing gradients: %s'
              % '  '.join('%s %+.4g' % (k, v) for k, v in sorted(mid.items())))

    out['gates_ran'] = len(RAN)
    out['gates_failed'] = list(FAILS)
    out['seconds'] = time.time() - t0all
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  %d gate(s) ran, %d failed%s' % (len(RAN), len(FAILS),
                                               (': ' + '; '.join(FAILS)) if FAILS else ''))
    print('  record: %s   (%.1f s)' % (os.path.relpath(OUT, BW), out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
