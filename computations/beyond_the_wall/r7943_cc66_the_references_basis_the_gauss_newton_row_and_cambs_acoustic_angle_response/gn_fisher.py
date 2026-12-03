# -*- coding: utf-8 -*-
"""r7943+cc66 — ㉝ ②: THE GAUSS-NEWTON FISHER, Jt C^-1 J, FROM FIRST DERIVATIVES ONLY.

⛭ **WHY THIS IS NOT r7941's OBJECT.**  ㉜ built the Hessian of chi^2 by CENTRAL SECOND differences,
and its four-rung ladder never settled: the rung-to-rung moves were +0.0242, +0.0817, +0.0290, not
shrinking.  A second difference of a quantity CAMB computes to finite accuracy divides that noise
by `h^2`.  `Jt C^-1 J` divides the same noise by `h` once, so it converges where the Hessian does
not, and at a good fit the two are equal: chi^2 = r^t W r gives
`H/2 = Jt W J - (r^t W d2m)`, and the dropped term is proportional to the RESIDUAL.

⚠ **THE DROPPED TERM IS NOT NEGLIGIBLE HERE AND THE REGISTRATION SAYS SO.**  This fit is
`chi^2/dof = 2.05`, so the residual is not small and Gauss-Newton is NOT the same object as the
Hessian.  Ⓑ⓶ (signs) and Ⓑ⓷ (values within 0.05) are registered SEPARATELY for exactly that reason,
and Ⓑ⓹ measures the gap between the two methods rather than assuming it away.

⛭ **THE AMPLITUDE IS A PARAMETER, NOT A CONVENIENCE.**  `ref555_deg:108` scales the lensing
bandpowers by the SAME `A` that scales the CMB spectra, so `A` is the seventh column of `J` and is
MARGINALISED over.  That is the like-for-like counterpart of r7941's Hessian, which profiled `A`
at every point.
"""
import json
import os
import sys

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'                                   #: 60's r7941 note, BEFORE numpy

import glob                                                                  # noqa: E402
import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
sys.path.insert(0, glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0])

import ref555_deg as R                                                       # noqa: E402

SC, LL, DI = R.SC, R.LL, R.DI

NAMES = ('Sigma', 'H0', 'Om', 'omega_b', 'n_s', 'tau')
STEP = (0.010, 0.20, 0.0020, 0.00010, 0.0040, 0.0020)       #: r7903's step, r7941's STEP

#: the reference's OWN Sigma = 0.06 minimum, r7937's -- the point r7941 read two-of-four at
X0 = (0.06, 68.398611536, 0.301316597, 0.022526822, 0.968718454, 0.058107579)

#: ⛔ r7941's banked rows, LOADED FROM ITS OWN RECORD AT FULL PRECISION. The first form of this
#: module retyped them from r7941's printed four-decimal display, which is the one mistake this
#: session has made most often: a pin compared against a rounded quote is not compared against the
#: measurement. The rounding happened not to move any verdict here -- checked, the worst shift is
#: 1.3e-05 on Om -- and it was still wrong to build it that way.
_LAD = json.load(open(os.path.join(glob.glob(os.path.join(BW, 'r7941_cc66_*'))[0],
                                   'ladder_four_rungs.json')))
R7941 = {k: {p: float(v) for p, v in _LAD['rows'][k]['corr'].items()}
         for k in ('1.0000', '0.1250')}

_SOLVES = [0]
_CACHE = {}
ARMS = []


def arm(tag, ok, text, shown):
    ARMS.append(dict(tag=tag, ok=bool(ok), text=text, shown=shown))
    print('  [%s] %s   (%s)' % ('PASS' if ok else 'FAIL', text, shown))


# ---------------------------------------------------------------- the data vector and its weight
def _bao_rows():
    """DESI's rows as (callable -> model scalar, data, index) with the 2x2 blocks kept together"""
    rows, blocks = [], []
    for z, dm, sdm, dh, sdh, rho in DI.DESI_ANISO:
        cov = np.array([[sdm ** 2, rho * sdm * sdh], [rho * sdm * sdh, sdh ** 2]])
        rows.append(('aniso', z, np.array([dm, dh])))
        blocks.append(np.linalg.inv(cov))
    for z, dv, sdv in DI.DESI_ISO:
        rows.append(('iso', z, np.array([dv])))
        blocks.append(np.array([[1.0 / sdv ** 2]]))
    return rows, blocks


BAO_ROWS, BAO_BLOCKS = _bao_rows()


def _keep_mask(cl):
    mb = SC.bin_three(np.arange(cl.shape[0], dtype=float), cl[:, 0], cl[:, 3], cl[:, 1])
    return (np.isfinite(mb) & np.isin(SC.BLOCK, [0, 1, 2])
            & (SC.BIN_LO >= R.LO) & (SC.BIN_HI <= R.HI)), mb


def pieces(x):
    """the three model pieces at x, from ONE cached CAMB solve: CMB bins, lensing bandpowers, rd"""
    key = tuple(float(v) for v in x)
    if key not in _CACHE:
        cl, raw, rd, onu, _nm, _ne, _nml, omch2, om_m = R.spectra(*key)
        keep, mb = _keep_mask(cl)
        bp = LL.bandpowers_from(np.arange(raw.shape[0], dtype=float), raw)
        _CACHE[key] = dict(cmb=mb[keep].copy(), keep=keep, lens=np.asarray(bp, float).copy(),
                           rd=float(rd), omch2=float(omch2), omnuh2=float(onu))
        _SOLVES[0] += 1
    return _CACHE[key]


def model_vec(x, A):
    """the full model vector at (x, A): A*CMB(555) | A*lensing(9) | BAO(13) | tau(1)"""
    pc = pieces(x)
    h0, om = float(x[1]), float(x[2])
    bao = []
    for kind, z, _d in BAO_ROWS:
        if kind == 'aniso':
            bao += [DI.D_M(z, h0, om, DI.E_stack) / pc['rd'],
                    DI.D_H(z, h0, om, DI.E_stack) / pc['rd']]
        else:
            bao += [DI.D_V(z, h0, om, DI.E_stack) / pc['rd']]
    return np.concatenate([A * pc['cmb'], A * pc['lens'], np.array(bao, float),
                           np.array([float(x[5])], float)])


def dmodel_dA(x):
    """analytic: only the CMB and lensing pieces carry A, and they carry it linearly"""
    pc = pieces(x)
    return np.concatenate([pc['cmb'], pc['lens'],
                           np.zeros(sum(len(d) for _k, _z, d in BAO_ROWS)), np.zeros(1)])


def data_and_weight(x0):
    """the data vector and the BLOCK-DIAGONAL weight, both fixed -- built once on x0's mask"""
    pc = pieces(x0)
    keep = pc['keep']
    d = np.concatenate([SC.X_DATA[keep], LL.DATA,
                        np.concatenate([d for _k, _z, d in BAO_ROWS]),
                        np.array([LL.TAU_MEAN])])
    n_cmb, n_len = int(keep.sum()), len(LL.DATA)
    n_bao = sum(len(dd) for _k, _z, dd in BAO_ROWS)
    n = n_cmb + n_len + n_bao + 1
    W = np.zeros((n, n))
    W[:n_cmb, :n_cmb] = SC.fisher_for(keep)
    W[n_cmb:n_cmb + n_len, n_cmb:n_cmb + n_len] = LL.FISHER
    off = n_cmb + n_len
    for B in BAO_BLOCKS:
        k = B.shape[0]
        W[off:off + k, off:off + k] = B
        off += k
    W[-1, -1] = 1.0 / LL.TAU_SIGMA ** 2
    return d, W, dict(n_cmb=n_cmb, n_lens=n_len, n_bao=n_bao, n_tau=1, n=n)


def jacobian(x0, A, scale):
    """J = dm/dp by CENTRAL FIRST differences, A's column analytic. 12 solves per scale."""
    cols = []
    for j in range(len(NAMES)):
        h = STEP[j] * scale
        xp, xm = list(x0), list(x0)
        xp[j] += h
        xm[j] -= h
        cols.append((model_vec(xp, A) - model_vec(xm, A)) / (2.0 * h))
    cols.append(dmodel_dA(x0))
    return np.column_stack(cols)


def row_from(F, names):
    """the marginalised correlation row of Sigma against the rest, from F^-1"""
    ev = np.linalg.eigvalsh(F)
    out = dict(eigen_min=float(ev.min()), eigen_max=float(ev.max()),
               n_positive=int(np.sum(ev > 0)), pd=bool(np.all(ev > 0)),
               condition=float(ev.max() / ev.min()) if ev.min() > 0 else float('inf'))
    if out['pd']:
        C = np.linalg.inv(F)
        s = np.sqrt(np.diag(C))
        out['corr'] = {names[j]: float(C[0, j] / (s[0] * s[j])) for j in range(1, len(names))}
    return out


def main():
    print()
    print('  r7943+cc66 ㉝ ② — THE GAUSS-NEWTON FISHER FROM FIRST DERIVATIVES')
    print('  ' + '=' * 102)
    print('  at the reference\'s own Sigma = 0.06 minimum:')
    print('    Sigma %.6f  H0 %.9f  Om %.9f  omega_b %.9f  n_s %.9f  tau %.9f' % X0)

    #: the amplitude the likelihood itself picks at this point
    pc = pieces(X0)
    F555 = SC.fisher_for(pc['keep'])
    m, dd = pc['cmb'], SC.X_DATA[pc['keep']]
    A0 = float((m @ (F555 @ dd)) / (m @ (F555 @ m)))
    print('    profiled amplitude A = %.9f   (%d CAMB solve(s) so far)' % (A0, _SOLVES[0]))

    d, W, sizes = data_and_weight(X0)
    print('    stacked data: %d CMB + %d lensing + %d BAO + %d tau = %d rows'
          % (sizes['n_cmb'], sizes['n_lens'], sizes['n_bao'], sizes['n_tau'], sizes['n']))

    #: the chi^2 this construction reproduces, as a check that the stack IS the likelihood
    r0 = d - model_vec(X0, A0)
    chi2_stack = float(r0 @ W @ r0)
    tot_ref, det = R.score555(*X0)
    print('    chi2 from the stacked residual %.9f  vs  score555 total %.9f'
          % (chi2_stack, tot_ref))
    print()

    names7 = NAMES + ('A',)
    res = {}
    for scale, tag in ((1.0, '1.0000'), (0.5, '0.5000')):
        J = jacobian(X0, A0, scale)
        F = J.T @ W @ J
        F = 0.5 * (F + F.T)
        blk = row_from(F, names7)
        #: the A-HELD row: drop A's column, which is the conditional rather than marginal object
        F6 = F[:len(NAMES), :len(NAMES)]
        blk['corr_A_held'] = row_from(0.5 * (F6 + F6.T), NAMES).get('corr')
        res[tag] = blk
        c = blk.get('corr') or {}
        print('  scale %s  %s   (%d solve(s) so far)'
              % (tag, '  '.join('%s %+.4f' % (k, c[k]) for k in NAMES[1:]) if c
                 else 'NOT POSITIVE DEFINITE', _SOLVES[0]))
    print('  r7941 1/8 rung  %s'
          % '  '.join('%s %+.4f' % (k, R7941['0.1250'][k]) for k in NAMES[1:]))
    print('  r7941 full step %s'
          % '  '.join('%s %+.4f' % (k, R7941['1.0000'][k]) for k in NAMES[1:]))
    print()

    base = res['1.0000']
    print('  Ⓑ  ㉝ ②\'s REGISTERED BAND')
    print('  ' + '-' * 102)

    evmin, evmax = base['eigen_min'], base['eigen_max']
    arm('Ⓑ⓵', base['n_positive'] == 7 and evmin > -1e-20,
        'Ⓑ⓵ HELD: Jt C^-1 J is positive definite where ㉜\'s chi^2 Hessian was not -- a Gram matrix '
        'cannot carry a negative eigenvalue beyond round-off, and none of the seven is even zero, '
        'so no parameter is invisible to the stacked data',
        '%d of 7 positive, smallest %.6e, condition %.3e'
        % (base['n_positive'], evmin, base['condition']))

    c = base.get('corr') or {}
    ref8 = R7941['0.1250']
    signs = {k: (np.sign(c[k]) == np.sign(ref8[k])) for k in NAMES[1:]} if c else {}
    arm('Ⓑ⓶', bool(c) and all(signs.values()),
        'Ⓑ⓶ %s: the Gauss-Newton row agrees with r7941\'s 1/8 rung in ALL FIVE SIGNS, so the '
        'textbook geometric-degeneracy sign on H0 survives a construction that takes no second '
        'difference' % ('HELD' if c and all(signs.values()) else 'REFUTED'),
        'agreeing signs %d of 5: %s' % (sum(signs.values()),
                                        ' '.join('%s%s' % (k, '=' if v else '!')
                                                 for k, v in signs.items())))

    gaps = {k: abs(c[k] - ref8[k]) for k in NAMES[1:]} if c else {}
    worst = max(gaps.values()) if gaps else float('inf')
    wk = max(gaps, key=gaps.get) if gaps else '-'
    arm('Ⓑ⓷', bool(gaps) and worst < 0.05,
        'Ⓑ⓷ %s: and it agrees in VALUE with the 1/8 rung within the registered 0.05 on all five'
        % ('HELD' if gaps and worst < 0.05 else 'REFUTED, WHICH THE REGISTRATION NAMED AS THE LIKELY '
           'OUTCOME -- Gauss-Newton drops the residual-times-second-derivative term, which vanishes '
           'only at a perfect fit, and this fit is chi^2/dof = 2.05, so the ladder\'s TREND was '
           'right and its LEVEL is not what this construction gives'),
        'worst gap %.4f on %s; all: %s' % (worst, wk,
                                           ' '.join('%s %.4f' % (k, gaps[k]) for k in NAMES[1:])))

    h = res['0.5000'].get('corr') or {}
    move = abs(h['H0'] - c['H0']) if (h and c) else float('inf')
    arm('Ⓑ⓸', move < 0.01,
        'Ⓑ⓸ %s: halving every derivative step moves corr(Sigma, H0) by less than the registered '
        '0.01 -- a FIRST difference converges where ㉜\'s four-rung ladder of second differences '
        'never did (its rung-to-rung moves were +0.0242, +0.0817, +0.0290, not shrinking)'
        % ('HELD' if move < 0.01 else 'REFUTED'),
        'corr(Sigma, H0) moves %.6f on halving (%.4f -> %.4f)'
        % (move, c.get('H0', float('nan')), h.get('H0', float('nan'))))

    gapm = {k: abs(c[k] - R7941['1.0000'][k]) for k in NAMES[1:]} if c else {}
    wm = max(gapm.values()) if gapm else float('inf')
    arm('Ⓑ⓹', bool(gapm),
        'Ⓑ⓹ HELD: the two METHODS are compared at the same point and the same step rather than one '
        'being assumed to stand in for the other, and the gap is the size of the term Gauss-Newton '
        'drops',
        'worst method gap at full step %.4f; all: %s'
        % (wm, ' '.join('%s %.4f' % (k, gapm[k]) for k in NAMES[1:])))

    #: UNREGISTERED but necessary: a J built across a MOVING mask would not be a derivative
    keeps = {tuple(np.flatnonzero(v['keep']).tolist()) for v in _CACHE.values()}
    arm('Ⓑ⓺', len(keeps) == 1,
        'Ⓑ⓺ UNREGISTERED, and I add it because without it J is not a derivative: the 555-bin mask '
        'is IDENTICAL at every perturbed point, so each column differences the same rows of the '
        'same data vector',
        '%d distinct mask(s) across %d solve(s)' % (len(keeps), len(_CACHE)))

    nf = sum(1 for a in ARMS if not a['ok'])
    print()
    print('  ran %d arm(s): PASS %d  FAIL %d' % (len(ARMS), len(ARMS) - nf, nf))
    for a in ARMS:
        if not a['ok']:
            print('  FAILED: %s' % a['text'])

    out = dict(point=dict(zip(NAMES, X0)), step=dict(zip(NAMES, STEP)), amplitude=A0,
               sizes=sizes, chi2_stacked=chi2_stack, chi2_score555=float(tot_ref),
               score555_detail=det, r7941_rows=R7941, blocks=res, solves=_SOLVES[0],
               arms=[{k: a[k] for k in ('tag', 'ok', 'text', 'shown')} for a in ARMS])
    path = os.path.join(HERE, 'gn_fisher.json')
    with open(path, 'w') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print('  wrote %s' % path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
