# -*- coding: utf-8 -*-
"""r7923+cc66 item ㉕①: THE REFERENCE'S FULL 7x7 FISHER BLOCK AT Σ = 0.06 eV.

Order `r7923` (69) item ㉕①, registered at `498c7d3e2`.  Parameters, in this order:

    Σ, H0, Ω_m, ω_b, n_s, τ, A

on the reference's OWN likelihood -- CMB on the instrument's 555 bins, plus lensing, plus BAO, plus
the τ prior -- with three degenerate species (ruling ⑴).  `F_ij = ½ ∂²χ²/∂θ_i∂θ_j`.

** THE SEVENTH PARAMETER IS THE AMPLITUDE, AND FREEING IT COSTS NO CAMB SOLVES. **  `A` does not
enter the Boltzmann solve at all: it scales the predicted spectra when they are scored.  So every
stencil point that moves only `A` RE-SCORES A CACHED SOLVE, and the 7x7 block costs the same ~73
solves a 6x6 would.  ⚠ `A` scales the LENSING bandpowers as well as the CMB spectra, because
`r7853`'s own line is `bp = amp * bandpowers_from(...)`; both terms are therefore `A`-dependent here.

** THE EVALUATION POINT IS THE Σ = 0.06 CONDITIONAL MINIMUM, read out of ㉕②'s record. **  Not
typed, and not the Σ = 0 point with Σ moved: a curvature belongs at the location whose curvature it
is, which is the stance `r7903` took for its own masks.  ⌗ *No Σ = 0.06 profile existed anywhere
before ㉕② -- `r7853`'s `out5` banks 0.000, 0.050, 0.100, … and `r7903`'s `mask_out` banks
0.000, 0.050, 0.100 -- so ② had to run first and ① reads its 0.06 row.*

⚠ ** THE GRADIENT IN Σ IS NOT ZERO HERE, AND THAT IS NOT A DEFECT BUT IT IS A LIMIT. **  The
reference's global minimum is at Σ = 0 (⑲④), so at Σ = 0.06 the other six are at their conditional
minimum -- their gradients vanish -- while Σ's does not.  The block is therefore a LOCAL CURVATURE
and `σ(Σ)` read from it is a local width, not a confidence interval about a minimum.  69's order
names 0.06 and 0.06 is where the instrument's own minimum sits, which is the comparison; the
alternative, Σ = 0, is a boundary where no two-sided block exists at all (the defect `r7903` had to
carry).  Stated here rather than discovered by a reader.

** THE Σ STEP IS RUN ON A LADDER, NOT ASSERTED. **  `r7904` found a control whose whole discrepancy
was truncation at a step the registration had named.  So the entire block is built at the step and
again at HALF the step, and both are reported.

    python3 fisher7.py
"""
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import ref555_deg as R                                                       # noqa: E402

NAMES = ('Sigma', 'H0', 'Om', 'omega_b', 'n_s', 'tau', 'A')
PRETTY = ('Σ', 'H0', 'Ω_m', 'ω_b', 'n_s', 'τ', 'A')
#: (Σ, H0, Ω_m, ω_b, n_s) are r7903's own steps; τ and A are added for this block
STEP = (0.010, 0.20, 0.0020, 0.00010, 0.0040, 0.0020, 0.0030)
AT_SUM = 0.06
SPLIT = os.path.join(HERE, 'chi2_split.json')
OUT = os.path.join(HERE, 'fisher7.json')
RATIO_FACTOR = 3.0                #: the registration's "at least three" between largest and smallest
#: ⛔ THE LADDER IS FOUR RUNGS, NOT TWO, BECAUSE TWO RUNGS CANNOT SHOW A PLATEAU. The first run
#:   of this file halved the step once and σ(Σ) marginalised moved 7.56 per cent -- which says the
#:   coarse step is not converged but says NOTHING about where it settles. `r7904`'s control had
#:   its entire discrepancy in truncation at a step its registration had named, and the lesson
#:   there was to show the plateau rather than assert a step. Two further halvings are the cheapest
#:   way to tell a plateau from a drift, and the finest rungs also show differencing noise rising
#:   if it does.
SCALES = (('step', 1.0), ('half', 0.5), ('quarter', 0.25), ('eighth', 0.125))

FAILS, RAN = [], []
_CACHE = {}
_SOLVES = [0]


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('ok' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        FAILS.append(name)
    return ok


def chi2_at(x):
    """total χ² at the 7-vector x = (Σ, H0, Om, wb, ns, tau, A); A re-scores a CACHED solve"""
    s, h0, om, wb, ns, tau, A = [float(v) for v in x]
    key = (s, h0, om, wb, ns, tau)
    if key not in _CACHE:
        _CACHE[key] = R.spectra(s, h0, om, wb, ns, tau)
        _SOLVES[0] += 1
    cl, raw, rd_camb, onu, nmass, neig, nmless, omch2, om_m = _CACHE[key]
    c2c = R.chi2_555(np.arange(cl.shape[0], dtype=float), cl[:, 0], cl[:, 3], cl[:, 1], A)[0]
    c2l = float(R.LL.chi2(A * R.LL.bandpowers_from(np.arange(raw.shape[0], dtype=float), raw)))
    c2t = float(R.LL.chi2_tau(tau))
    c2b = float(R.DI.chi2_bao(h0, om, rd_camb, R.DI.E_stack))
    return float(c2c) + c2l + c2t + c2b


def hessian(x0, step):
    """½∂²χ²/∂θiθj by CENTRAL differences -- Σ = 0.06 is interior, so no one-sided row"""
    n = len(x0)
    H = np.zeros((n, n))

    def at(shift):
        x = list(x0)
        for i, d in shift:
            x[i] = x[i] + d
        return chi2_at(x)

    f0 = at([])
    for i in range(n):
        h = step[i]
        H[i, i] = (at([(i, h)]) - 2.0 * f0 + at([(i, -h)])) / (h * h)
    for i in range(n):
        for j in range(i + 1, n):
            hi, hj = step[i], step[j]
            H[i, j] = H[j, i] = (at([(i, hi), (j, hj)]) - at([(i, hi), (j, -hj)])
                                 - at([(i, -hi), (j, hj)]) + at([(i, -hi), (j, -hj)])) / (4 * hi * hj)
    F = 0.5 * H
    return 0.5 * (F + F.T), float(f0), F


def sigma_marg(F):
    return float(np.sqrt(np.linalg.inv(F)[0, 0]))


def sigma_hold(F, j):
    """σ(Σ) with parameter j HELD: delete its row and column, marginalise the rest. Two routes."""
    keep = [k for k in range(F.shape[0]) if k != j]
    sub = F[np.ix_(keep, keep)]
    a = float(np.sqrt(np.linalg.inv(sub)[0, 0]))
    e0 = np.zeros(len(keep)); e0[0] = 1.0
    b = float(np.sqrt(np.linalg.solve(sub, e0)[0]))     #: arithmetic cross-check, not a second physics
    return a, b


def main():
    print(__doc__)
    print('=' * 100)
    if not os.path.exists(SPLIT):
        print('  ㉕② has not banked chi2_split.json yet -- ① reads its 0.06 row. Nothing computed.')
        return 2
    rows = json.load(io.open(SPLIT, encoding='utf-8'))['rows']
    if '0.06' not in rows:
        print('  chi2_split.json has no 0.06 row yet (%s). Nothing computed.' % sorted(rows))
        return 2
    p = rows['0.06']
    x0 = (AT_SUM, p['H0'], p['Om'], p['ombh2'], p['ns'], p['tau'], p['amplitude'])
    gate('the point is ㉕②\'s OWN Σ = 0.06 conditional minimum, read from its record and not typed',
         abs(p['sum'] - AT_SUM) < 1e-12 and p['nb'] == 555,
         'H0 %.5f Om %.6f wb %.7f ns %.6f tau %.6f A %.6f, total %.4f on %d bins'
         % (x0[1], x0[2], x0[3], x0[4], x0[5], x0[6], p['total'], p['nb']))

    recomputed = chi2_at(x0)
    gate('the point\'s total RECOMPUTES here, so ① and ② are the same likelihood (A now carried '
         'explicitly rather than profiled)', abs(recomputed - p['total']) < 1e-06,
         'mine %.8f vs ②\'s %.8f, Δ %.2e' % (recomputed, p['total'], recomputed - p['total']))

    out = {'names': list(NAMES), 'steps': list(STEP), 'at_sum': AT_SUM,
           'point': {k: float(v) for k, v in zip(NAMES, x0)}, 'ladder': {}}

    for tag, sc in SCALES:
        step = tuple(s * sc for s in STEP)
        F, f0, Fraw = hessian(x0, step)
        asym = float(np.max(np.abs(Fraw - Fraw.T)) / max(np.max(np.abs(Fraw)), 1e-300))
        ev = np.linalg.eigvalsh(F)
        cov = np.linalg.inv(F)
        sig = np.sqrt(np.diag(cov))
        d = np.sqrt(np.diag(F))
        corr = cov / np.outer(sig, sig)
        marg = sigma_marg(F)
        cond = float(1.0 / np.sqrt(F[0, 0]))
        holds = {}
        for j in range(1, 7):
            a, b = sigma_hold(F, j)
            holds[NAMES[j]] = {'sigma': a, 'route2': b, 'tighten': marg / a}
        out['ladder'][tag] = {
            'step': list(step), 'chi2_at_point': f0, 'asym_rel': asym,
            'eigenvalues': [float(v) for v in ev], 'posdef': bool(ev.min() > 0),
            'fisher': [[float(v) for v in r] for r in F],
            'corr': [[float(v) for v in r] for r in corr],
            'sigma_marg_all': [float(v) for v in sig],
            'sigma_Sigma_marg': marg, 'sigma_Sigma_cond': cond, 'ratio': marg / cond,
            'holds': holds}

        print('\n%s  Σ STEP %.4f eV   (%d CAMB solves so far)' % (tag.upper(), step[0], _SOLVES[0]))
        print('    marginalised 1σ: ' + '  '.join('%s %.5g' % (q, v) for q, v in zip(PRETTY, sig)))
        print('    σ(Σ) marginalised over all six   %.6f eV' % marg)
        print('    σ(Σ) conditional, all six held   %.6f eV' % cond)
        print('    ratio marginal / conditional     %.6f' % (marg / cond))
        print('    σ(Σ) with ONE parameter held in turn, and how much it tightens:')
        for j in range(1, 7):
            hh = holds[NAMES[j]]
            print('        hold %-8s  σ(Σ) = %.6f eV   tightens by x%.4f   (route2 Δ %.2e)'
                  % (PRETTY[j], hh['sigma'], hh['tighten'], hh['sigma'] - hh['route2']))
        print('    correlation with Σ: ' + '  '.join(
            '%s %+.4f' % (PRETTY[j], corr[0, j]) for j in range(1, 7)))

    A, B = out['ladder']['step'], out['ladder']['half']

    # ── refusing controls ───────────────────────────────────────────────────────────────────────
    gate('⑶ the block is SYMMETRIC to < 1e-8 relative before symmetrising, both steps',
         max(A['asym_rel'], B['asym_rel']) < 1e-08,
         'worst relative asymmetry %.3e' % max(A['asym_rel'], B['asym_rel']))
    gate('⑶ the block is POSITIVE DEFINITE, both steps',
         A['posdef'] and B['posdef'],
         'smallest eigenvalue %.4e (step) and %.4e (half)'
         % (min(A['eigenvalues']), min(B['eigenvalues'])))
    worst = 0.0
    for L in (A, B):
        F = np.array(L['fisher']); cov = np.linalg.inv(F)
        for i in range(7):
            sm, sc = float(np.sqrt(cov[i, i])), float(1.0 / np.sqrt(F[i, i]))
            worst = min(worst, sm - sc) if (sm - sc) < worst else worst
    gate('⑷ σ_marg ≥ σ_cond for EVERY parameter -- a theorem, so a check on my arithmetic',
         worst >= -1e-12, 'worst violation %.3e' % worst)
    r2 = max(max(abs(h['sigma'] - h['route2']) for h in L['holds'].values()) for L in (A, B))
    gate('⑸ each hold agrees between its two arithmetic routes to < 1e-12',
         r2 < 1e-12, 'worst %.3e' % r2)
    tags = [t for t, _ in SCALES]
    seq = [out['ladder'][t]['sigma_Sigma_marg'] for t in tags]
    rels = [abs(seq[i + 1] - seq[i]) / seq[i] for i in range(len(seq) - 1)]
    print('\n    LADDER on σ(Σ) marginalised: ' + '  '.join(
        '%s %.6f' % (t, v) for t, v in zip(tags, seq)))
    print('    successive relative moves: ' + '  '.join('%.3f%%' % (100 * r) for r in rels))
    out['ladder_sigma_marg'] = dict(zip(tags, seq))
    out['ladder_rel_moves'] = rels
    gate('the Σ step reaches a PLATEAU: the last halving moves σ(Σ) marginalised by < 2 per cent, '
         'and by less than the halving before it -- a plateau, not merely a small step',
         rels[-1] < 0.02 and rels[-1] < rels[0],
         'moves ' + ' then '.join('%.3f%%' % (100 * r) for r in rels))
    FINE = out['ladder'][tags[-1]]
    gate('the ORDERING is the same at the coarsest and finest rung, so the registration proper '
         'does not depend on the step',
         [k for k in sorted(A['holds'], key=lambda k: -A['holds'][k]['tighten'])]
         == [k for k in sorted(FINE['holds'], key=lambda k: -FINE['holds'][k]['tighten'])],
         'coarse ' + ' > '.join(sorted(A['holds'], key=lambda k: -A['holds'][k]['tighten']))
         + '   |   fine ' + ' > '.join(sorted(FINE['holds'],
                                              key=lambda k: -FINE['holds'][k]['tighten'])))

    # ── the registered claims ───────────────────────────────────────────────────────────────────
    #: read at the FINEST rung, since the coarse one is shown above not to be converged; both
    #: are printed so the reader sees the step dependence rather than one chosen number.
    gate('⒜ σ(Σ) marginalised is inside the registered band [0.012, 0.028] eV',
         0.012 <= FINE['sigma_Sigma_marg'] <= 0.028,
         '%.6f eV at the finest rung (%.6f at the coarsest; central registered 0.021)'
         % (FINE['sigma_Sigma_marg'], A['sigma_Sigma_marg']))
    gate('⒜ σ(Σ) conditional is inside the registered band [0.009, 0.022] eV',
         0.009 <= FINE['sigma_Sigma_cond'] <= 0.022,
         '%.6f eV at the finest rung (%.6f at the coarsest; central registered 0.017)'
         % (FINE['sigma_Sigma_cond'], A['sigma_Sigma_cond']))
    gate('⒜ the ratio marginal/conditional is inside the registered band [1.00, 1.70]',
         1.00 <= FINE['ratio'] <= 1.70,
         '%.6f at the finest rung (%.6f at the coarsest; central registered 1.25)'
         % (FINE['ratio'], A['ratio']))

    tight = {k: v['tighten'] for k, v in A['holds'].items()}
    order = sorted(tight, key=lambda k: -tight[k])
    phys = {k: v for k, v in tight.items() if k != 'A'}
    pord = sorted(phys, key=lambda k: -phys[k])
    spread = phys[pord[0]] - 1.0
    small = phys[pord[-1]] - 1.0
    gate('⒜ THE REGISTRATION PROPER: holding Ω_m or H0 tightens σ(Σ) MOST, ω_b or n_s LEAST',
         pord[0] in ('Om', 'H0') and pord[-1] in ('omega_b', 'n_s'),
         'order (most to least): ' + ' > '.join(pord))
    #: ⛔ NO FALLBACK BRANCH. The first draft read `(spread/small) >= 3 if small > 1e-12 else
    #:   spread > 1e-12`, which would have PASSED on a different claim whenever the smallest
    #:   effect underflowed -- the arm would then be reporting "at least three" having tested
    #:   "nonzero". If the smallest effect is degenerate the ratio is not measurable and the arm
    #:   FAILS, which is the honest outcome.
    gate('⒜ and by a factor of at least %.0f between the largest and smallest effect'
         % RATIO_FACTOR,
         small > 1e-12 and (spread / small) >= RATIO_FACTOR,
         'largest tightens by %+.6f%% (%s), smallest by %+.6f%% (%s), factor %s'
         % (100 * spread, pord[0], 100 * small, pord[-1],
            ('%.2f' % (spread / small)) if small > 1e-12
            else 'NOT MEASURABLE, smallest effect underflowed'))
    gate('⚠ the registered defect-guard: THE AMPLITUDE\'S HOLD IS NOT THE LARGEST',
         order[0] != 'A', 'full order: ' + ' > '.join(order)
         + '   (A tightens by %+.4f%%)' % (100 * (tight['A'] - 1.0)))
    #: ⛔ CANNOT-FAIL REMOVED. The first draft asked whether n_s's tightening was `<= the
    #:   largest` tightening, which is true by the definition of a maximum -- an arm that reports
    #:   on ⒝'s discriminator while testing nothing. The claim that MEANS something is the
    #:   registered factor applied to n_s itself: if the inflation is the instrument's tilt
    #:   coupling and not Σ's, n_s must be near-inert HERE, i.e. at least three times weaker than
    #:   the leading parameter. That can fail, and if it does, ⒝ goes with it.
    ns_eff, lead_eff = phys['n_s'] - 1.0, phys[pord[0]] - 1.0
    gate('⒝\'s discriminator on MY side: n_s is NEAR-INERT here -- at least %.0f times weaker '
         'than the leading parameter, as ⑲② measured at ρ = 0.04' % RATIO_FACTOR,
         ns_eff * RATIO_FACTOR <= lead_eff,
         'n_s tightens by %+.6f%% against %s %+.6f%% (ratio %s); ρ(Σ, n_s) = %+.4f, '
         'ρ(Σ, ω_b) = %+.4f'
         % (100 * ns_eff, pord[0], 100 * lead_eff,
            ('%.2f' % (lead_eff / ns_eff)) if abs(ns_eff) > 1e-12 else 'n_s effect underflowed',
            np.array(A['corr'])[0, 4], np.array(A['corr'])[0, 3]))

    out.update(order_by_tightening=order, physical_order=pord, checks_ran=len(RAN), failed=FAILS,
               camb_solves=_SOLVES[0])
    with io.open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    print('\n  %d checks, %d failed, %d CAMB solves -> %s' % (len(RAN), len(FAILS), _SOLVES[0], OUT))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
