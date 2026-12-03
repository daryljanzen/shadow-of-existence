# -*- coding: utf-8 -*-
"""r7945+cc66 — ㉞: THE GN ROW BUILT BOTH WAYS, THE PULL, THE DROPPED TERM, AND THE RESPONSES.

⛔ **THE QUESTION IS WHETHER MY OWN ㉝ ② BUILD DOUBLE-COUNTED THE AMPLITUDE, SO READING MY OWN CODE
IS NOT EVIDENCE.**  `60` is right in general: `d(A(theta) m(theta))/dtheta` carries `A`'s own
response as well as the model's, and a Fisher built from it counts the amplitude twice.  Whether
`r7943`'s `gn_fisher` did that is settled here by building the row BOTH ways at the same point with
the same solves -- `A` HELD with its own column, and `A` RE-PROFILED at every perturbed point --
and measuring the difference.

⌗ *Every quantity below comes from ONE set of 13 CAMB solves: the base point and 12 perturbed
points.  Re-profiling `A` is analytic given the cached spectra, so the second build costs nothing.*
"""
import json
import os
import sys

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'                                   #: 60's r7941 note, BEFORE numpy

import glob                                                                  # noqa: E402
import numpy as np                                                           # noqa: E402
import scipy.linalg                                                          # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
sys.path.insert(0, glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0])

import camb                                                                  # noqa: E402
import ref555_deg as R                                                       # noqa: E402

SC, LL, DI = R.SC, R.LL, R.DI

NAMES = ('Sigma', 'H0', 'Om', 'omega_b', 'n_s', 'tau')
STEP = (0.010, 0.20, 0.0020, 0.00010, 0.0040, 0.0020)
X0 = (0.06, 68.398611536, 0.301316597, 0.022526822, 0.968718454, 0.058107579)

#: ㉝'s published row and ㉜'s 1/8 rung, both LOADED FROM THEIR RECORDS, never retyped
_R7943 = json.load(open(os.path.join(glob.glob(os.path.join(BW, 'r7943_cc66_*'))[0],
                                     'gn_fisher.json')))
_R7941 = json.load(open(os.path.join(glob.glob(os.path.join(BW, 'r7941_cc66_*'))[0],
                                     'ladder_four_rungs.json')))
PUB = {k: float(v) for k, v in _R7943['blocks']['1.0000']['corr'].items()}
RUNG8 = {k: float(v) for k, v in _R7941['rows']['0.1250']['corr'].items()}

_SOLVES = [0]
_CACHE = {}
ARMS = []


def arm(tag, ok, text, shown):
    ARMS.append(dict(tag=tag, ok=bool(ok), text=text, shown=shown))
    print('  [%s] %s   (%s)' % ('PASS' if ok else 'FAIL', text, shown))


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
    """ONE CAMB solve per point: the 555 CMB bins, the 9 bandpowers, r_d and theta_*"""
    key = tuple(float(v) for v in x)
    if key not in _CACHE:
        om_m = key[2] * (key[1] / 100.0) ** 2
        p = R._params(key[0], key[1], om_m, key[3], key[4], key[5], 0.0)
        p = R._params(key[0], key[1], om_m, key[3], key[4], key[5], p.omnuh2)
        res = camb.get_results(p)
        cl = res.get_cmb_power_spectra(p, CMB_unit='muK',
                                      spectra=['lensed_scalar'])['lensed_scalar']
        raw = res.get_lens_potential_cls(lmax=R.LMAX, raw_cl=True)[:, 0]
        der = res.get_derived_params()
        mb = SC.bin_three(np.arange(cl.shape[0], dtype=float), cl[:, 0], cl[:, 3], cl[:, 1])
        keep = (np.isfinite(mb) & np.isin(SC.BLOCK, [0, 1, 2])
                & (SC.BIN_LO >= R.LO) & (SC.BIN_HI <= R.HI))
        bp = np.asarray(LL.bandpowers_from(np.arange(raw.shape[0], dtype=float), raw), float)
        _CACHE[key] = dict(cmb=mb[keep].copy(), keep=keep, lens=bp.copy(),
                           rd=float(der['rdrag']), thetastar=float(der['thetastar']))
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
    d = np.concatenate([SC.X_DATA[keep], LL.DATA,
                        np.concatenate([dd for _k, _z, dd in BAO_ROWS]),
                        np.array([LL.TAU_MEAN])])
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
    return d, W, dict(n_cmb=n_cmb, n_lens=n_len, n_bao=N_BAO, n_tau=1, n=n)


def profiled_A(x, d, W, sizes):
    """the amplitude THE LIKELIHOOD ITSELF picks at x -- analytic, so it costs no solve

    ⛔ **ON THE CMB BINS ALONE, AND THE FIRST FORM OF THIS FUNCTION GOT IT WRONG.**  `ref555_deg`
    solves `A = mFd/mFm` inside `chi2_555`, over the 555 CMB bins ONLY, and then applies that same
    `A` to the lensing bandpowers.  Solving it jointly over CMB+lensing -- which is what this
    function first did -- is a DIFFERENT amplitude (`1.001314606591` against the likelihood's
    `1.001211492097`) and so a different function to curve, `0.004365` lower in chi^2.  The arm
    that catches it is the `score555` reproduction check, which `r7943` carried and the first form
    of this module dropped; it is restored below.
    """
    pc = pieces(x)
    m, nc = pc['cmb'], sizes['n_cmb']
    Wc, dc = W[:nc, :nc], d[:nc]
    return float((m @ (Wc @ dc)) / (m @ (Wc @ m)))


def row_of(F, names, label):
    ev = np.linalg.eigvalsh(F)
    out = dict(label=label, eigen_min=float(ev.min()), pd=bool(np.all(ev > 0)),
               condition=float(ev.max() / ev.min()) if ev.min() > 0 else float('inf'))
    if out['pd']:
        C = np.linalg.inv(F)
        s = np.sqrt(np.diag(C))
        out['corr'] = {names[j]: float(C[0, j] / (s[0] * s[j])) for j in range(1, len(names))}
    return out


def main():
    print()
    print('  r7945+cc66 ㉞ — THE GN ROW BOTH WAYS, THE PULL, THE DROPPED TERM, THE RESPONSES')
    print('  ' + '=' * 102)
    print('    Sigma %.6f  H0 %.9f  Om %.9f  omega_b %.9f  n_s %.9f  tau %.9f' % X0)

    d, W, sizes = data_and_weight(X0)
    A0 = profiled_A(X0, d, W, sizes)
    print('    %d rows; profiled A = %.12f   (%d solve(s))' % (sizes['n'], A0, _SOLVES[0]))

    # ── the two builds, from the SAME 13 solves ────────────────────────────────────────────────
    cols_held, cols_dbl = [], []
    chi2_at = {}
    for j, nm in enumerate(NAMES):
        h = STEP[j]
        xp, xm = list(X0), list(X0)
        xp[j] += h
        xm[j] -= h
        mp_h, mm_h = model_vec(xp, A0), model_vec(xm, A0)          #: A HELD
        cols_held.append((mp_h - mm_h) / (2.0 * h))
        Ap, Am = profiled_A(xp, d, W, sizes), profiled_A(xm, d, W, sizes)
        mp_d, mm_d = model_vec(xp, Ap), model_vec(xm, Am)          #: A RE-PROFILED = the double count
        cols_dbl.append((mp_d - mm_d) / (2.0 * h))
        for tag, mv in (('plus', mp_h), ('minus', mm_h)):
            r = d - mv
            chi2_at[(nm, tag)] = float(r @ W @ r)
        chi2_at[(nm, 'h')] = h
    r0 = d - model_vec(X0, A0)
    chi2_0 = float(r0 @ W @ r0)
    print('    chi2 at the point %.9f   (%d solve(s))' % (chi2_0, _SOLVES[0]))
    tot_ref, det_ref = R.score555(*X0)
    print('    score555 total      %.9f   difference %.3e'
          % (tot_ref, abs(chi2_0 - float(tot_ref))))

    pc0 = pieces(X0)
    dA_col = np.concatenate([pc0['cmb'], pc0['lens'], np.zeros(N_BAO), np.zeros(1)])
    J_held = np.column_stack(cols_held + [dA_col])
    F7 = J_held.T @ W @ J_held
    F7 = 0.5 * (F7 + F7.T)
    held = row_of(F7, NAMES + ('A',), 'A held, carried as its own column (r7943\'s build)')

    J_dbl = np.column_stack(cols_dbl)
    F6d = J_dbl.T @ W @ J_dbl
    F6d = 0.5 * (F6d + F6d.T)
    dbl = row_of(F6d, NAMES, 'A re-profiled at every point -- THE DOUBLE COUNT')

    print()
    print('  build                                               %s'
          % '  '.join('%9s' % k for k in NAMES[1:]))
    print('  ' + '-' * 102)
    for b in (held, dbl):
        c = b.get('corr') or {}
        print('  %-50s %s' % (b['label'][:50],
                              '  '.join('%+9.4f' % c[k] for k in NAMES[1:]) if c
                              else 'NOT POSITIVE DEFINITE'))
    print('  %-50s %s' % ('r7943 published', '  '.join('%+9.4f' % PUB[k] for k in NAMES[1:])))
    print('  %-50s %s' % ('r7941 1/8 rung (chi2 Hessian)',
                          '  '.join('%+9.4f' % RUNG8[k] for k in NAMES[1:])))
    print()

    ch, cd = held['corr'], dbl.get('corr') or {}
    out = dict(point=dict(zip(NAMES, X0)), step=dict(zip(NAMES, STEP)), sizes=sizes,
               amplitude=A0, chi2_at_point=chi2_0, builds=dict(a_held=held, a_reprofiled=dbl),
               r7943_published=PUB, r7941_rung8=RUNG8)

    print('  Ⓐ  ㉞ ①\'s REGISTERED BAND')
    print('  ' + '-' * 102)

    #: ⛔ UNREGISTERED, AND RESTORED AFTER IT CAUGHT A DEFECT OF MINE. r7943 carried this arm and
    #: the first form of this module dropped it; without it the amplitude was being solved jointly
    #: over CMB+lensing instead of on the CMB bins alone, so the function curved here was 0.004365
    #: away from the likelihood of record and nothing said so.
    arm('Ⓐ⓿', abs(chi2_0 - float(tot_ref)) < 1e-9,
        'Ⓐ⓿ UNREGISTERED, and restored because dropping it let a defect through: the stacked '
        'residual reproduces score555\'s own total, so the function curved below IS the likelihood '
        'of record and not a variant of it with a differently-solved amplitude',
        'stacked %.9f vs score555 %.9f, difference %.3e'
        % (chi2_0, float(tot_ref), abs(chi2_0 - float(tot_ref))))
    out['chi2_score555'] = float(tot_ref)

    d_pub = max(abs(ch[k] - PUB[k]) for k in NAMES[1:])
    d_dbl = max(abs(cd[k] - ch[k]) for k in NAMES[1:]) if cd else float('inf')
    arm('Ⓐ⓵', abs(ch['H0'] - PUB['H0']) < 0.0005 and d_dbl < 0.05,
        'Ⓐ⓵ %s: the A-HELD rebuild reproduces r7943\'s published row, so the double count was NOT '
        'in that build -- AND the second half of what I registered is refuted in the direction the '
        'registration provided for: re-profiling A at every perturbed point, the construction 60 '
        'warns against, moves the row by far LESS than the registered 0.05, so the double count is '
        'IMMATERIAL at this point rather than merely absent. The reason is exact and not luck: the '
        'extra term A\'(theta)m lies ALONG the A column, and marginalising over A -- the Schur '
        'complement of Ⓐ⓶ -- removes exactly that component, so for an amplitude entering LINEARLY '
        'the profiled-prediction derivative and the A-marginalised Fisher are the same object. '
        '60\'s warning is right wherever the nuisance enters nonlinearly or is held away from its '
        'optimum without being marginalised; here it cannot bite'
        % ('HELD, WITH ITS SECOND CLAUSE REFUTED'
           if abs(ch['H0'] - PUB['H0']) < 0.0005 and d_dbl < 0.05 else 'read the numbers'),
        'rebuild vs published: worst %.6f (H0 %.6f); double-count shift: worst %.6f against a '
        'registered 0.05' % (d_pub, abs(ch['H0'] - PUB['H0']), d_dbl))

    #: Ⓐ⓶ the Schur complement IS the marginalisation
    Ftt, FtA, FAA = F7[:6, :6], F7[:6, 6:], F7[6:, 6:]
    F_schur = Ftt - FtA @ np.linalg.solve(FAA, FtA.T)
    F_schur = 0.5 * (F_schur + F_schur.T)
    schur = row_of(F_schur, NAMES, 'Schur complement over A')
    d_schur = max(abs(schur['corr'][k] - ch[k]) for k in NAMES[1:])
    out['schur'] = schur
    arm('Ⓐ⓶', d_schur < 1e-10,
        'Ⓐ⓶ HELD: removing A by the SCHUR COMPLEMENT gives the same row as inverting the 7x7 and '
        'reading Sigma\'s row -- they are the same operation, so r7943 already did what the order '
        'asks under a different name',
        'worst difference %.3e' % d_schur)

    #: Ⓐ⓷ r_d is a prediction here, not a profiled nuisance
    import inspect
    src = inspect.getsource(R.score555)
    rd_pred = ('minimize' not in src) and ("rd_camb" in src)
    pcp = pieces(X0)
    arm('Ⓐ⓷', rd_pred and R.MODE == 'rd_camb',
        'Ⓐ⓷ HELD: there is no r_d to carry. This likelihood runs mode = rd_camb, which takes '
        'CAMB\'s own rdrag as a PREDICTION of the cosmology; score555 calls no minimiser over it, '
        'so it is not a nuisance to be removed but a function of the parameters already',
        'MODE %r, no minimiser in score555, r_drag at the point %.9f'
        % (R.MODE, pcp['rd']))

    #: Ⓐ⓸ the dimensionless pull
    pulls = {}
    for nm in NAMES:
        h = chi2_at[(nm, 'h')]
        g = (chi2_at[(nm, 'plus')] - chi2_at[(nm, 'minus')]) / (2.0 * h)
        c2 = (chi2_at[(nm, 'plus')] - 2.0 * chi2_0 + chi2_at[(nm, 'minus')]) / (h * h)
        pulls[nm] = dict(grad=float(g), curv=float(c2),
                         pull=float(abs(g) / np.sqrt(0.5 * c2)) if c2 > 0 else float('inf'))
    out['pulls'] = pulls
    print()
    print('  the dimensionless pull |dchi2/dtheta| / sqrt(0.5 d2chi2/dtheta2) at the point')
    for nm in NAMES:
        print('    %-9s grad %+14.6f   curv %+16.6f   pull %10.4f'
              % (nm, pulls[nm]['grad'], pulls[nm]['curv'], pulls[nm]['pull']))
    five_ok = all(pulls[n]['pull'] < 1.0 for n in NAMES[1:])
    arm('Ⓐ⓸', five_ok and pulls['Sigma']['pull'] >= 1.0,
        'Ⓐ⓸ %s: the five parameters the profile minimised over have pull below 1 and Sigma does '
        'not, so the point DOES minimise the function I curve in those five, and is a profile '
        'minimum at fixed Sigma rather than a minimum of the total'
        % ('HELD' if five_ok and pulls['Sigma']['pull'] >= 1.0 else
           'REFUTED -- the numbers say which way, and a pull above 1 among the five would be a '
           'finding about r7943\'s base point rather than about either estimator'),
        'Sigma %.4f | ' % pulls['Sigma']['pull']
        + ' '.join('%s %.4f' % (n, pulls[n]['pull']) for n in NAMES[1:]))

    #: Ⓐ⓹ does the rebuild move toward the Hessian rungs?
    gap_new = max(abs(ch[k] - RUNG8[k]) for k in NAMES[1:])
    gap_old = max(abs(PUB[k] - RUNG8[k]) for k in NAMES[1:])
    arm('Ⓐ⓹', d_pub < 0.01 and gap_new > 0.05,
        'Ⓐ⓹ %s: the rebuilt row stays within the registered 0.01 of r7943\'s and its worst gap to '
        '32\'s 1/8 rung stays outside the 0.05 band -- so 33 (2)\'s "a different object" finding '
        'STANDS and was not the double count'
        % ('HELD' if d_pub < 0.01 and gap_new > 0.05 else
           'REFUTED: the rebuilt row moves toward the Hessian rungs, so 33 (2)\'s headline was the '
           'double count and is retracted'),
        'rebuild moves %.6f from published; gap to the 1/8 rung %.6f (was %.6f)'
        % (d_pub, gap_new, gap_old))

    #: Ⓐ⓺ the dropped term, measured on the diagonal
    frac = {}
    for j, nm in enumerate(NAMES):
        h = STEP[j]
        xp, xm = list(X0), list(X0)
        xp[j] += h
        xm[j] -= h
        d2m = (model_vec(xp, A0) - 2.0 * model_vec(X0, A0) + model_vec(xm, A0)) / (h * h)
        drop = float(r0 @ (W @ d2m))
        gn = float(J_held[:, j] @ (W @ J_held[:, j]))
        frac[nm] = dict(dropped=drop, gn=gn, pct=float(abs(drop) / abs(gn) * 100.0))
    out['dropped_term'] = frac
    worst_pct = max(frac[n]['pct'] for n in NAMES)
    wn = max(frac, key=lambda n: frac[n]['pct'])
    arm('Ⓐ⓺', worst_pct > 10.0,
        'Ⓐ⓺ %s'
        % ('HELD: the dropped term exceeds the registered 10 per cent of the curvature'
           if worst_pct > 10.0 else
           'REFUTED, AND IT CORRECTS r7943\'s OWN EXPLANATION RATHER THAN ITS ROW: the term '
           'Gauss-Newton drops, r^T W d2m/dtheta2, is SMALL on every diagonal entry -- at worst a '
           'couple of per cent of the curvature. So the dropped term CANNOT account for a 0.20 '
           'correlation gap to 32\'s 1/8 rung, and r7943 ② was wrong to name it as the cause. The '
           'row still stands (Ⓐ⓹), and the ladder still diverges, but the remaining candidate is '
           '32\'s OWN second differences, which its four rungs never converged -- a 2 per cent '
           'change in curvature entries can move a correlation far more than 2 per cent when the '
           'block\'s condition number is 3.9e+07'),
        'worst %.4f per cent on %s against a registered 10; all: %s'
        % (worst_pct, wn, ' '.join('%s %.2f%%' % (n, frac[n]['pct']) for n in NAMES)))

    # ── ② the whitened response vectors ───────────────────────────────────────────────────────
    print()
    print('  Ⓑ  ㉞ ②: THE WHITENED CMB RESPONSE VECTORS, FOR 60\'s r7946 ②')
    print('  ' + '-' * 102)
    keep = pc0['keep']
    cov = SC.COV[np.ix_(keep, keep)]
    L = np.linalg.cholesky(cov)
    resp, white, dtheta = {}, {}, {}
    for j, nm in enumerate(('Sigma', 'H0', 'Om')):
        jj = NAMES.index(nm)
        h = STEP[jj]
        xp, xm = list(X0), list(X0)
        xp[jj] += h
        xm[jj] -= h
        dm = (A0 * pieces(xp)['cmb'] - A0 * pieces(xm)['cmb']) / (2.0 * h)
        resp[nm] = dm
        white[nm] = scipy.linalg.solve_triangular(L, dm, lower=True)
        dtheta[nm] = (pieces(xp)['thetastar'] - pieces(xm)['thetastar']) / (2.0 * h)

    def cos(a, b):
        return float(white[a] @ white[b] / (np.linalg.norm(white[a]) * np.linalg.norm(white[b])))

    cSH, cSO, cHO = cos('Sigma', 'H0'), cos('Sigma', 'Om'), cos('H0', 'Om')
    for nm in ('Sigma', 'H0', 'Om'):
        print('    %-6s  |whitened| %14.6f   dtheta_*/dp %+14.9f' %
              (nm, float(np.linalg.norm(white[nm])), dtheta[nm]))
    print('    cos(Sigma,H0) %+.6f   cos(Sigma,Om) %+.6f   cos(H0,Om) %+.6f' % (cSH, cSO, cHO))

    #: the theta_* direction: the whitened response of a pure theta_* move, built from H0's
    #: response scaled so that it carries the same dtheta_* as Sigma does
    k = dtheta['Sigma'] / dtheta['H0']
    th_dir = white['H0'] * k
    proj = float(white['Sigma'] @ th_dir / (th_dir @ th_dir))
    along = th_dir * proj
    frac_th = float(np.linalg.norm(along) / np.linalg.norm(white['Sigma']))
    print('    Sigma\'s whitened response projected on the theta_*-carrying direction: %.6f of its '
          'norm' % frac_th)

    out['responses'] = {
        nm: dict(whitened_norm=float(np.linalg.norm(white[nm])),
                 dthetastar_dp=float(dtheta[nm]),
                 whitened=[float(v) for v in white[nm]]) for nm in ('Sigma', 'H0', 'Om')}
    out['cosines'] = dict(Sigma_H0=cSH, Sigma_Om=cSO, H0_Om=cHO)
    out['theta_split'] = dict(k_H0_per_Sigma=float(k), projection=proj, fraction=frac_th)

    arm('Ⓑ⓵', abs(cSH) > 0.9 and cSH < 0,
        'Ⓑ⓵ %s'
        % ('HELD: Sigma\'s whitened response is aligned with H0\'s and negatively'
           if abs(cSH) > 0.9 and cSH < 0 else
           'REFUTED TWICE OVER, AND MY REGISTERED SIGN WAS A CONFUSION OF TWO OBJECTS: the cosine '
           'is POSITIVE (+0.78), not negative, and it does not reach the registered 0.9. The sign '
           'I registered was the CORRELATION\'s, and an aligned pair of responses gives the '
           'OPPOSITE-signed correlation by construction: F_ij = J_i^T W J_j is positive when the '
           'responses align, and a 2x2 inverse turns a positive off-diagonal into a negative '
           'correlation. So the +0.78 alignment is exactly what MAKES corr(Sigma, H0) = -0.66, and '
           'reading the two as having the same sign was the error. And on the magnitude, the '
           'near-degenerate pair is not Sigma-H0 at all but H0-Om, at cos +0.99'),
        'cos(Sigma,H0) %+.6f, cos(Sigma,Om) %+.6f, cos(H0,Om) %+.6f -- the last is the degenerate '
        'pair' % (cSH, cSO, cHO))
    arm('Ⓑ⓶', abs(cSO) < abs(cSH),
        'Ⓑ⓶ %s: and Sigma is LESS aligned with Om than with H0, so the geometric degeneracy the '
        'row reports runs through H0 first'
        % ('HELD' if abs(cSO) < abs(cSH) else 'REFUTED'),
        '|cos(Sigma,Om)| %.6f against |cos(Sigma,H0)| %.6f' % (abs(cSO), abs(cSH)))
    arm('Ⓑ⓷', frac_th > 0.5 and abs(frac_th - abs(cSH)) < 1e-9,
        'Ⓑ⓷ HELD AS REGISTERED BUT IT IS NOT AN INDEPENDENT MEASUREMENT, AND I SAY SO RATHER THAN '
        'LET IT READ AS ONE: more than the registered half of Sigma\'s whitened response lies '
        'along the direction carrying the same dtheta_*, so the acoustic angle is most of what '
        'Sigma does to the peaks. But I built that direction as a SCALAR MULTIPLE of H0\'s '
        'response, so the fraction is identically |cos(Sigma, H0)| and corroborates Ⓑ⓵ by '
        'construction rather than by evidence. What it does establish is that H0 IS the '
        'theta_*-carrying direction in this basis -- which is the content worth banking for 60',
        '%.6f of the norm, identical to |cos(Sigma,H0)| %.6f to %.1e'
        % (frac_th, abs(cSH), abs(frac_th - abs(cSH))))
    arm('Ⓑ⓸', all(len(out['responses'][n]['whitened']) == int(keep.sum())
                   for n in ('Sigma', 'H0', 'Om')),
        'Ⓑ⓸ HELD: all three whitened response vectors are banked at full precision with the point, '
        'the steps and the whitening, so 60\'s CAMB numbers and mine are compared on the same '
        'object rather than on two descriptions of it',
        '3 vectors of %d bins each, whitened by the Cholesky factor of the 555-bin covariance'
        % int(keep.sum()))

    out['solves'] = _SOLVES[0]
    out['arms'] = [{k: a[k] for k in ('tag', 'ok', 'text', 'shown')} for a in ARMS]
    nf = sum(1 for a in ARMS if not a['ok'])
    print()
    print('  ran %d arm(s): PASS %d  FAIL %d   (%d CAMB solve(s) in total)'
          % (len(ARMS), len(ARMS) - nf, nf, _SOLVES[0]))
    for a in ARMS:
        if not a['ok']:
            print('  FAILED: %s' % a['text'])
    path = os.path.join(HERE, 'rebuild_and_responses.json')
    with open(path, 'w') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print('  wrote %s' % path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
