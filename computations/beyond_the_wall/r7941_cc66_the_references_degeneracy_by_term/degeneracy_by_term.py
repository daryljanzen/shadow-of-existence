# -*- coding: utf-8 -*-
"""r7941+cc66 — ㉜: THE REFERENCE'S DEGENERACY BY TERM.

Order `r7941` item ㉜.  In Fisher form at my fixed point, Sigma's correlation with H0, Om, omega_b,
n_s and tau (tau as the amplitude degeneracy) for the CMB term alone, the lensing term alone, the
BAO term alone, and combined.  60 computes the instrument's counterpart in `r7942` 2.

⛭ **FOUR CASES FOR THE PRICE OF ONE SET OF EVALUATIONS.**  `r7923`'s `chi2_at` already returns
`c2c`, `c2l`, `c2t` and `c2b` separately from ONE cached CAMB solve, so the same ~73 Hessian points
serve every case.  That is the whole reason a per-term Fisher is affordable here.

⛔ **A CORRELATION NEEDS `F^-1`, AND A SINGLE TERM NEED NOT CONSTRAIN SIX DIRECTIONS.**  The BAO term
provably does not: `DI.chi2_bao(h0, om, rd_camb, E_stack)` takes only H0, Om and the drag ruler, so
n_s and tau reach it through nothing except r_d's motion.  Inverting that would print noise dressed
as a correlation.  So EVERY case reports its condition number and numerical rank BEFORE any
correlation is read, and an unconstrained direction is reported as undefined with the rank that
makes it so -- never as a number.

    NODE=cc66 python3 degeneracy_by_term.py
"""
import os

#: ⛭ 60's practical note from r7941: pin the threads BEFORE numpy is imported.
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import glob                                                                  # noqa: E402
import io                                                                    # noqa: E402
import json                                                                  # noqa: E402
import sys                                                                   # noqa: E402

import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7923 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7927 = glob.glob(os.path.join(BW, 'r7927_cc66_*'))[0]
sys.path.insert(0, R7923)

import ref555_deg as R                                                       # noqa: E402

OUT = os.path.join(HERE, 'degeneracy_by_term.json')
NAMES = ('Sigma', 'H0', 'Om', 'omega_b', 'n_s', 'tau')
#: r7903's own steps for (Sigma, H0, Om, omega_b, n_s); tau from r7923's block
STEP = (0.010, 0.20, 0.0020, 0.00010, 0.0040, 0.0020)
TERMS = ('cmb', 'lens', 'bao', 'combined')
TARGET = {'H0': -0.49, 'Om': 0.37, 'omega_b': 0.11, 'n_s': 0.24}   #: r7938's row
BAND = 0.05
CMB_GAP = 0.30
LADDER_BAND = 0.02
RANK_TOL = 1e-08                   #: relative singular-value floor for the rank call

FAILS, RAN = [], []
_CACHE, _SOLVES = {}, [0]


def gate(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def terms_at(x):
    """all four chi2 terms at x = (Sigma, H0, Om, wb, ns, tau), from ONE cached solve"""
    s, h0, om, wb, ns, tau = [float(v) for v in x]
    key = (s, h0, om, wb, ns, tau)
    if key not in _CACHE:
        cl, raw, rd, onu, nm, ne, nml, omch2, om_m = R.spectra(s, h0, om, wb, ns, tau)
        c2c = float(R.chi2_555(np.arange(cl.shape[0], dtype=float),
                               cl[:, 0], cl[:, 3], cl[:, 1], None)[0])
        A = float(R.chi2_555(np.arange(cl.shape[0], dtype=float),
                             cl[:, 0], cl[:, 3], cl[:, 1], None)[2])
        c2l = float(R.LL.chi2(A * R.LL.bandpowers_from(np.arange(raw.shape[0], dtype=float), raw)))
        c2t = float(R.LL.chi2_tau(tau))
        c2b = float(R.DI.chi2_bao(h0, om, rd, R.DI.E_stack))
        _CACHE[key] = {'cmb': c2c, 'lens': c2l, 'tau_prior': c2t, 'bao': c2b}
        _SOLVES[0] += 1
    return _CACHE[key]


def hessians(x0, step):
    """one pass of central differences giving a Hessian PER TERM, from shared evaluations"""
    n = len(x0)
    keys = ('cmb', 'lens', 'tau_prior', 'bao')
    H = {k: np.zeros((n, n)) for k in keys}

    def at(shift):
        x = list(x0)
        for i, d in shift:
            x[i] = x[i] + d
        return terms_at(x)

    f0 = at([])
    for i in range(n):
        h = step[i]
        up, dn = at([(i, h)]), at([(i, -h)])
        for k in keys:
            H[k][i, i] = (up[k] - 2.0 * f0[k] + dn[k]) / (h * h)
    for i in range(n):
        for j in range(i + 1, n):
            hi, hj = step[i], step[j]
            pp, pm = at([(i, hi), (j, hj)]), at([(i, hi), (j, -hj)])
            mp, mm = at([(i, -hi), (j, hj)]), at([(i, -hi), (j, -hj)])
            for k in keys:
                v = (pp[k] - pm[k] - mp[k] + mm[k]) / (4.0 * hi * hj)
                H[k][i, j] = H[k][j, i] = v
    F = {}
    for k in keys:
        M = 0.5 * H[k]
        F[k] = 0.5 * (M + M.T)
    F['combined'] = F['cmb'] + F['lens'] + F['tau_prior'] + F['bao']
    return F, f0


def read_block(F):
    """rank and conditioning FIRST; correlations only where the block constrains the direction"""
    sv = np.linalg.svd(F, compute_uv=False)
    ev = np.linalg.eigvalsh(F)
    rank = int(np.sum(sv > RANK_TOL * sv[0])) if sv[0] > 0 else 0
    cond = float(sv[0] / sv[-1]) if sv[-1] > 0 else float('inf')
    #: a direction is unconstrained by this block when its own diagonal is negligible against
    #: the block's largest -- which is the honest per-parameter statement, not a global rank
    diag = np.diag(F).astype(float)
    weak = [NAMES[i] for i in range(len(NAMES)) if abs(diag[i]) <= RANK_TOL * float(np.max(np.abs(diag)))]
    #: ⛔ A CORRELATION NEEDS POSITIVE DEFINITENESS, NOT MERELY RANK. SVD values are absolute, so
    #:   a NEGATIVE eigenvalue passes a rank test and then F^-1 has a negative diagonal and the
    #:   correlation comes back NaN. My first form of this gate used rank and that is what it cost.
    npos = int(np.sum(ev > 0))
    pd = bool(np.all(ev > 0))
    out = {'singular_values': [float(v) for v in sv], 'eigenvalues': [float(v) for v in ev],
           'rank': rank, 'condition': cond, 'negative_eigenvalues': int(np.sum(ev < 0)),
           'positive_definite': pd, 'n_positive_eigenvalues': npos,
           'full_rank': rank == len(NAMES), 'unconstrained': weak, 'diagonal': list(diag)}
    if pd:
        C = np.linalg.inv(F)
        d = np.sqrt(np.diag(C))
        out['corr'] = {NAMES[j]: float(C[0, j] / (d[0] * d[j])) for j in range(1, len(NAMES))}
    else:
        out['corr'] = None
        out['corr_note'] = ('undefined: the block has %d negative eigenvalue(s) of %d, so it is '
                            'not positive definite, F^-1 has a negative diagonal, and NO '
                            'marginalised correlation exists to report (rank %d)'
                            % (int(np.sum(ev < 0)), len(NAMES), rank))
    return out


def main():
    pt = json.load(io.open(os.path.join(R7927, 'response7.json'),
                           encoding='utf-8'))['point_physical']
    x0 = [float(pt['Sum']), float(pt['H0']), float(pt['Om']), float(pt['ombh2']),
          float(pt['ns']), float(pt['tau'])]
    print('\n  r7941+cc66 ㉜ — THE REFERENCE\'S DEGENERACY BY TERM')
    print('  ' + '=' * 104)
    print('  at: ' + '  '.join('%s %.9f' % (NAMES[i], x0[i]) for i in range(len(NAMES))))
    print('  step: ' + '  '.join('%s %g' % (NAMES[i], STEP[i]) for i in range(len(NAMES))))

    #: ⛔⛔ THE ORDER'S "YOUR FIXED POINT" IS AMBIGUOUS AND ONLY ONE READING ADMITS A FISHER.
    #:   r7927's calibrated point is the INSTRUMENT's; ㉚ measured the reference's chi2 there as
    #:   1877.129651 from its OWN CMB minimum. A Hessian at a non-minimum is not a Fisher, and at
    #:   this point every block has a negative eigenvalue. So BOTH points are computed: the
    #:   instrument's calibrated point as the order's letter, and the reference's own Sigma = 0.06
    #:   profile minimum, which is where a Fisher of the reference can exist at all.
    prof = json.load(io.open(os.path.join(R7923, 'chi2_split.json'),
                             encoding='utf-8'))['rows']['0.06']
    x1 = [0.06, float(prof['H0']), float(prof['Om']), float(prof['ombh2']),
          float(prof['ns']), float(prof['tau'])]
    POINTS = (('instrument_calibrated', x0), ('reference_own_minimum', x1))
    allF, allb, allf0 = {}, {}, {}
    for pname, xp in POINTS:
        print('\n  == %s ==' % pname)
        print('     ' + '  '.join('%s %.9f' % (NAMES[i], xp[i]) for i in range(len(NAMES))))
        Fp, f0p = hessians(xp, STEP)
        allF[pname], allf0[pname] = Fp, f0p
        allb[pname] = {t: read_block(Fp[t]) for t in TERMS}
        print('     %d CAMB solve(s) so far' % _SOLVES[0])
    F, f0 = allF['instrument_calibrated'], allf0['instrument_calibrated']
    blocks = allb['instrument_calibrated']

    print('\n   case        rank  condition      ' + '  '.join('%9s' % n for n in NAMES[1:]))
    print('  ' + '-' * 104)
    for t in TERMS:
        b = blocks[t]
        row = ('  %-10s  %d/%d   %.3e   ' % (t, b['rank'], len(NAMES), b['condition']))
        if b['corr'] is None:
            row += 'UNDEFINED -- %d negative eigenvalue(s)' % b['negative_eigenvalues']
        else:
            row += '  '.join('%+9.4f' % b['corr'][n] for n in NAMES[1:])
        print(row)
        if b['unconstrained']:
            print('     unconstrained by this term: %s' % ', '.join(b['unconstrained']))

    out = {'point': {NAMES[i]: x0[i] for i in range(len(NAMES))},
           'step': {NAMES[i]: STEP[i] for i in range(len(NAMES))},
           'names': list(NAMES), 'terms': list(TERMS), 'rank_tol': RANK_TOL,
           'chi2_at_point': f0, 'camb_solves': _SOLVES[0],
           'target_r7938': TARGET, 'band': BAND,
           'blocks': {t: blocks[t] for t in TERMS},
           'points_computed': {pn: {NAMES[i]: xp[i] for i in range(len(NAMES))}
                               for pn, xp in POINTS},
           'blocks_by_point': {pn: {t: allb[pn][t] for t in TERMS} for pn, _ in POINTS},
           'fisher_by_point': {pn: {t: [[float(v) for v in r] for r in allF[pn][t]]
                                    for t in TERMS} for pn, _ in POINTS},
           'chi2_by_point': {pn: allf0[pn] for pn, _ in POINTS},
           'fisher': {t: [[float(v) for v in r] for r in F[t]] for t in TERMS},
           'reading_note': 'corr is the MARGINALISED correlation from F^-1, reported only where '
                           'the block is full rank at 6. combined = cmb + lens + tau_prior + bao, '
                           'which is the object r7938\'s row was read from; the tau prior has no '
                           'case of its own in the order.'}
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  wrote %s  (gates follow in the ladder pass)' % OUT)
    return 0


if __name__ == '__main__':
    sys.exit(main())
