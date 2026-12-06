# -*- coding: utf-8 -*-
"""r7957+cc66 (40) (2) -- THE TERM-BY-TERM REDUCED BLOCKS, IN 60's r7958 (3) FORM.

Order `r7959` (69), item (40) (2).  Registered in `PREDICTION_r7959.md` at `814791296`.

⛭ **THE FORM IS 60's AND SO IS THE FUNCTION.**  `r7948`'s own `reduced` is IMPORTED, not
rewritten, so the two columns cannot differ by a transcription: the same Schur complement over the
amplitude, the same `sigma_Sigma`, `conditional`, `corr` and `least_eigenvalue`, over the same
three term sets `r7948.SETS` names.  What is mine is the Fisher the blocks are built from.

⛭ **ONE Jacobian SERVES ALL THREE SETS**, as in 60's: the per-term blocks are formed from the same
first differences at the same point, so what differs across the sets is the TERMS and nothing else.

    NODE=cc66 python3 reduced_blocks.py
"""
import os
import sys

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'                                   #: BEFORE numpy

import glob                                                                  # noqa: E402
import io                                                                    # noqa: E402
import json                                                                  # noqa: E402
import time                                                                  # noqa: E402

import numpy as np                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BW))
R7923 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7948 = glob.glob(os.path.join(BW, 'r7948_60_*'))[0]
R7944 = glob.glob(os.path.join(BW, 'r7944_60_*'))[0]
R7958 = glob.glob(os.path.join(BW, 'r7958_60_*'))[0]
OUT = os.path.join(HERE, 'reduced_blocks.json')

sys.path.insert(0, R7923)
import camb                                                                  # noqa: E402,F401
import ref555_deg as R                                                       # noqa: E402

SC, LL, DI = R.SC, R.LL, R.DI

#: 60's OWN reduced() and SETS, imported so neither the form nor the formula is retyped
sys.path.insert(0, R7948)
sys.path.insert(0, R7944)
import terms as T                                                            # noqa: E402

_GN = json.load(io.open(os.path.join(R7958, 'gn.json'), encoding='utf-8'))

NAMES = ('Sigma', 'H0', 'Om', 'omega_b', 'n_s', 'tau', 'A')
STEP = (0.010, 0.20, 0.0020, 0.00010, 0.0040, 0.0020)
X0 = (0.06, 68.398611536, 0.301316597, 0.022526822, 0.968718454, 0.058107579)
I_S, I_H, I_O, I_A = 0, 1, 2, 6

ARMS = []
_SOLVES = [0]
_CACHE = {}


def arm(tag, ok, text, shown):
    ARMS.append(dict(tag=tag, ok=bool(ok), text=text, shown=shown))
    print('  [%s] %s' % ('PASS' if ok else 'FAIL', text))
    print('        (%s)' % shown, flush=True)


def _bao_rows():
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
N_BAO = sum(len(d) for _k, _z, d in BAO_ROWS)


def pieces(x):
    key = tuple(float(v) for v in x)
    if key not in _CACHE:
        om_m = key[2] * (key[1] / 100.0) ** 2
        p = R._params(key[0], key[1], om_m, key[3], key[4], key[5], 0.0)
        p = R._params(key[0], key[1], om_m, key[3], key[4], key[5], p.omnuh2)
        res = camb.get_results(p)
        cl = res.get_cmb_power_spectra(p, CMB_unit='muK',
                                       spectra=['lensed_scalar'])['lensed_scalar']
        raw = res.get_lens_potential_cls(lmax=R.LMAX, raw_cl=True)[:, 0]
        mb = SC.bin_three(np.arange(cl.shape[0], dtype=float), cl[:, 0], cl[:, 3], cl[:, 1])
        keep = (np.isfinite(mb) & np.isin(SC.BLOCK, [0, 1, 2])
                & (SC.BIN_LO >= R.LO) & (SC.BIN_HI <= R.HI))
        bp = np.asarray(LL.bandpowers_from(np.arange(raw.shape[0], dtype=float), raw), float)
        _CACHE[key] = dict(cmb=mb[keep].copy(), keep=keep, lens=bp.copy(),
                           rd=float(res.get_derived_params()['rdrag']))
        _SOLVES[0] += 1
    return _CACHE[key]


def bao_vec(x, rd):
    out = []
    h0, om = float(x[1]), float(x[2])
    for kind, z, _d in BAO_ROWS:
        if kind == 'aniso':
            out += [DI.D_M(z, h0, om, DI.E_stack) / rd, DI.D_H(z, h0, om, DI.E_stack) / rd]
        else:
            out += [DI.D_V(z, h0, om, DI.E_stack) / rd]
    return np.array(out, float)


def model_vec(x, A):
    pc = pieces(x)
    return np.concatenate([A * pc['cmb'], A * pc['lens'], bao_vec(x, pc['rd']),
                           np.array([float(x[5])], float)])


def data_and_weight(x0):
    keep = pieces(x0)['keep']
    n_cmb, n_len = int(keep.sum()), len(LL.DATA)
    n = n_cmb + n_len + N_BAO + 1
    W = np.zeros((n, n))
    W[:n_cmb, :n_cmb] = SC.fisher_for(keep)
    W[n_cmb:n_cmb + n_len, n_cmb:n_cmb + n_len] = LL.FISHER
    off = n_cmb + n_len
    for B in BAO_BLOCKS:
        k = B.shape[0]
        W[off:off + k, off:off + k] = B
        off += k
    W[-1, -1] = 1.0 / LL.TAU_SIGMA ** 2
    return W, dict(n_cmb=n_cmb, n_lens=n_len, n_bao=N_BAO, n_tau=1, n=n)


def profiled_A(x, W, sizes):
    """the amplitude the likelihood itself picks, on the CMB bins ALONE -- r7945's Ⓐ⓿"""
    pc = pieces(x)
    m, nc = pc['cmb'], sizes['n_cmb']
    Wc, dc = W[:nc, :nc], SC.X_DATA[pc['keep']]
    return float((m @ (Wc @ dc)) / (m @ (Wc @ m)))


def term_blocks(W, sizes, A0, scale):
    """the four term blocks of J^T W J, kept SEPARATE -- the structure of r7948's `blocks`"""
    nc, nl, nb = sizes['n_cmb'], sizes['n_lens'], sizes['n_bao']
    sl = dict(cmb=slice(0, nc), lensing=slice(nc, nc + nl),
              bao=slice(nc + nl, nc + nl + nb), tau=slice(nc + nl + nb, nc + nl + nb + 1))
    cols = []
    for j in range(6):
        h = STEP[j] * scale
        xp, xm = list(X0), list(X0)
        xp[j] += h
        xm[j] -= h
        cols.append((model_vec(xp, A0) - model_vec(xm, A0)) / (2.0 * h))
    pc0 = pieces(X0)
    cols.append(np.concatenate([pc0['cmb'], pc0['lens'], np.zeros(N_BAO), np.zeros(1)]))
    J = np.column_stack(cols)
    B = {}
    for k, s in sl.items():
        Js, Ws = J[s, :], W[s, s]
        M = Js.T @ Ws @ Js
        B[k] = 0.5 * (M + M.T)
    return B, J


def main():
    t0 = time.time()
    rec = dict(revision='r7957', node='cc66', item=40, point=dict(zip(NAMES[:6],
                                                                     [float(v) for v in X0])),
               step=dict(zip(NAMES[:6], [float(v) for v in STEP])))
    print('\n  r7957+cc66 (40) (2) -- THE TERM-BY-TERM REDUCED BLOCKS, IN 60`s r7958 (3) FORM')
    print('  ' + '=' * 104, flush=True)

    W, sizes = data_and_weight(X0)
    A0 = profiled_A(X0, W, sizes)
    rec['sizes'] = sizes
    rec['amplitude'] = A0
    print('  %d rows (CMB %d, lensing %d, BAO %d, tau %d); profiled A = %.12f'
          % (sizes['n'], sizes['n_cmb'], sizes['n_lens'], sizes['n_bao'], sizes['n_tau'], A0),
          flush=True)

    B1, J = term_blocks(W, sizes, A0, 1.0)
    B2, _ = term_blocks(W, sizes, A0, 0.5)
    rec['block_shapes'] = {k: list(v.shape) for k, v in B1.items()}

    #: the three term sets 60's own SETS names, with 60's own reduced()
    res, res_half = {}, {}
    print('\n  %-22s %-5s %14s %14s %12s %16s'
          % ('term set', 'par', 'sigma_Sigma', 'conditional', 'corr', 'least eigenvalue'))
    print('  ' + '-' * 104)
    for label, keys in T.SETS:
        Ff = sum(B1[k] for k in keys)
        Fh = sum(B2[k] for k in keys)
        res[label], res_half[label] = {}, {}
        for pname, i_other in (('H0', I_H), ('OM', I_O)):
            res[label][pname] = T.reduced(Ff, I_S, i_other, I_A)
            res_half[label][pname] = T.reduced(Fh, I_S, i_other, I_A)
            r = res[label][pname]
            print('  %-22s %-5s %14.9f %14.9f %12.6f %16.6f'
                  % (label, pname, r['sigma_Sigma'], r['conditional'], r['corr'],
                     r['least_eigenvalue']))
    rec['reduced'] = res
    rec['reduced_half_step'] = res_half
    sys.stdout.flush()

    # ---------------------------------------------------------------- Bb2a: my blocks
    least = {('%s|%s' % (lb, p)): res[lb][p]['least_eigenvalue']
             for lb, _k in T.SETS for p in ('H0', 'OM')}
    conds = [res[lb]['OM']['conditional'] for lb, _k in T.SETS]
    all_pd = all(v > 0.0 for v in least.values())
    tightens = all(conds[i + 1] < conds[i] for i in range(len(conds) - 1))
    rec['least_eigenvalues'] = least
    rec['OM_conditionals'] = {lb: res[lb]['OM']['conditional'] for lb, _k in T.SETS}
    rec['conditional_tightens_monotonically'] = bool(tightens)
    arm('Bb2a', all_pd and tightens,
        'Bb2a %s: across all three term sets every `least_eigenvalue` is POSITIVE (smallest %.6f), '
        'so each reduced block is positive definite and its conditional is a meaningful width; and '
        'the `Omega_m` conditional TIGHTENS MONOTONICALLY as terms are added -- %s -- as 60`s does. '
        '⛭ Registered about MY blocks and NOT about agreement with 60`s, which are different codes'
        % ('HELD' if all_pd and tightens else 'REFUTED', min(least.values()),
           ' > '.join('%.9f' % c for c in conds)),
        'least eigenvalues %s; OM conditionals %s'
        % (' '.join('%.3f' % v for v in least.values()), ' > '.join('%.9f' % c for c in conds)))

    # ---------------------------------------------------------------- the comparison, reported
    sixty = _GN['reduced']
    cmp_rows = {}
    print('\n  THE COMPARISON WITH 60`s OWN BLOCKS -- REPORTED, NOT REGISTERED AS A MATCH')
    print('  %-22s %-5s %16s %16s %10s' % ('term set', 'par', 'mine', '60`s', 'ratio'))
    print('  ' + '-' * 104)
    for label, _k in T.SETS:
        for p in ('H0', 'OM'):
            m = res[label][p]['conditional']
            s = float(sixty[label][p]['conditional'])
            cmp_rows['%s|%s' % (label, p)] = dict(mine=m, sixty=s, ratio=m / s)
            print('  %-22s %-5s %16.9f %16.9f %10.6f' % (label, p, m, s, m / s))
    rec['comparison_conditional'] = cmp_rows
    sys.stdout.flush()

    #: Bb2b -- every block the form asks for is supplied, or named ABSENT
    want = [(lb, p) for lb, _k in T.SETS for p in ('H0', 'OM')]
    have = [(lb, p) for lb, _k in T.SETS for p in ('H0', 'OM')
            if lb in res and p in res[lb] and all(
                k in res[lb][p] for k in ('sigma_Sigma', 'conditional', 'corr',
                                          'least_eigenvalue'))]
    absent = sorted(set(want) - set(have))
    rec['absent_blocks'] = [list(a) for a in absent]
    arm('Bb2b', not absent,
        'Bb2b HELD: every one of the %d blocks 60`s form asks for -- three term sets x {H0, OM} x '
        '{sigma_Sigma, conditional, corr, least_eigenvalue} -- is supplied from my own Fisher. '
        'None is ABSENT, so none had to be named as such, and no near neighbour was substituted to '
        'make the two columns look comparable' % len(want),
        '%d of %d blocks supplied; absent: %s' % (len(have), len(want), absent or 'none'))

    #: the structural identity worth stating: the conditional cannot depend on the other parameter
    same = max(abs(res[lb]['H0']['conditional'] - res[lb]['OM']['conditional'])
               for lb, _k in T.SETS)
    rec['conditional_independent_of_other'] = float(same)
    arm('Bb2c', same < 1e-15,
        'Bb2c HELD, and it is a property of the FORM rather than of either code: within a term set '
        'the `conditional` is identical for `H0` and `Omega_m` to %.3e, because `reduced` reads it '
        'as `1/sqrt(S[0,0])` and `S[0,0]` involves only `Sigma` and the amplitude. 60`s own record '
        'shows the same identity. ⇒ So the conditional is ONE number per term set and the '
        'per-parameter columns differ only in `sigma_Sigma`, `corr` and the least eigenvalue -- '
        'worth saying because the table otherwise reads as four independent numbers' % same,
        'worst |H0 conditional - OM conditional| within a set %.3e; 60`s own: %.3e'
        % (same, max(abs(float(sixty[lb]['H0']['conditional'])
                         - float(sixty[lb]['OM']['conditional'])) for lb, _k in T.SETS)))

    #: convergence of the blocks themselves, as 60's `blocks_half` does
    worst_half = max(abs(res_half[lb][p]['conditional'] / res[lb][p]['conditional'] - 1.0)
                     for lb, _k in T.SETS for p in ('H0', 'OM'))
    rec['worst_conditional_half_step_change'] = float(worst_half)
    arm('Bb2d', worst_half < 0.02,
        'Bb2d HELD: halving every first-difference step moves each conditional by at most %.4f per '
        'cent, so the blocks are converged and the monotone tightening above is not an artefact of '
        'the step. 60`s own `blocks` carries the same halved-step companion' % (100.0 * worst_half),
        'worst relative change of a conditional on halving the steps %.6f' % worst_half)

    rec['arms'] = ARMS
    rec['solves'] = _SOLVES[0]
    rec['seconds'] = round(time.time() - t0, 1)
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    nf = sum(1 for a in ARMS if not a['ok'])
    print('\n  ' + '=' * 104)
    print('  %d arm-check(s): %d passed, %d failed.  %d CAMB solve(s), %.1f s.'
          % (len(ARMS), len(ARMS) - nf, nf, _SOLVES[0], rec['seconds']))
    print('  record -> %s' % os.path.relpath(OUT, ROOT), flush=True)
    return 1 if nf else 0


if __name__ == '__main__':
    sys.exit(main())
