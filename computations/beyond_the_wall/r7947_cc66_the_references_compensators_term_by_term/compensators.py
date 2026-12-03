# -*- coding: utf-8 -*-
"""r7947+cc66 — ㉟: THE REFERENCE'S COMPENSATORS, TERM BY TERM.

⛭ **THE SIX BLOCKS ARE SUB-BLOCKS OF ONE OBJECT, NOT SIX RE-DERIVATIONS.**  `J` and the
block-diagonal `W` are r7945's, whose Ⓐ⓿ verified that the stacked residual reproduces
`score555` exactly; restricting `W` to a term subset and `J` to two columns is then a reading of
that one verified object.

⛭ **"CHEAPER COMPENSATOR" IS A MEASURABLE THING.**  With one partner free,
`sigma^2(Sigma) = 1 / (F_SS - F_Sp^2 / F_pp)`: the better `p` absorbs a move in Sigma, the larger
`sigma^2(Sigma)` grows.  So the cheaper compensator is the one that INFLATES Sigma's conditional
variance more, and the number is reported rather than argued.

⛔ **THE AMPLITUDE IS GIVEN BOTH WAYS, LABELLED.**  "only H0 free" does not say what becomes of
`A`.  r7945 ㉞ Ⓐ⓵ established that marginalising a LINEAR amplitude is the correct treatment and
that the Schur complement IS that marginalisation, so the marginalised column is the one read from;
the held column is what the order's letter literally says.
"""
import json
import os
import sys

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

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

#: 60's four numbers from r7946, quoted here as DATA to be reported beside mine, never as a target
R7946_NOTE = {'mine_as_60_read_it': {'H0': 0.962, 'Om': 0.928},
              '60_own_direction': {'H0': 0.948, 'Om': 0.911}}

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
    out, h0, om = [], float(x[1]), float(x[2])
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
    idx = dict(cmb=(0, n_cmb), lens=(n_cmb, n_cmb + n_len),
               bao=(n_cmb + n_len, n_cmb + n_len + N_BAO), tau=(n - 1, n))
    return d, W, dict(n_cmb=n_cmb, n_lens=n_len, n_bao=N_BAO, n_tau=1, n=n), idx


def profiled_A(x, d, W, sizes):
    """the LIKELIHOOD's amplitude: solved on the CMB bins alone, as ref555_deg.chi2_555 does"""
    pc = pieces(x)
    m, nc = pc['cmb'], sizes['n_cmb']
    return float((m @ (W[:nc, :nc] @ d[:nc])) / (m @ (W[:nc, :nc] @ m)))


SUBSETS = (('cmb', ('cmb',)),
           ('cmb+lensing', ('cmb', 'lens')),
           ('cmb+lensing+bao', ('cmb', 'lens', 'bao')))


def mask_for(parts, idx, n):
    m = np.zeros(n, bool)
    for p in parts:
        lo, hi = idx[p]
        m[lo:hi] = True
    return m


def reduced(J, W, rows, cols, a_col=None):
    """the reduced block on `rows` of the data and `cols` of the parameters.

    With `a_col`, the amplitude column is appended and then removed by the SCHUR COMPLEMENT --
    which r7945 ㉞ Ⓐ⓶ measured to be the same operation as inverting and reading the row.
    """
    use = list(cols) + ([a_col] if a_col is not None else [])
    Jr = J[np.ix_(rows, use)]
    F = Jr.T @ W[np.ix_(rows, rows)] @ Jr
    F = 0.5 * (F + F.T)
    k = len(cols)
    if a_col is not None:
        Ftt, FtA, FAA = F[:k, :k], F[:k, k:], F[k:, k:]
        F = Ftt - FtA @ np.linalg.solve(FAA, FtA.T)
        F = 0.5 * (F + F.T)
    ev = np.linalg.eigvalsh(F)
    out = dict(F=[[float(v) for v in row] for row in F],
               eigen_min=float(ev.min()), pd=bool(np.all(ev > 0)))
    if out['pd']:
        out['var_Sigma'] = float(np.linalg.inv(F)[0, 0])
        out['sigma_Sigma'] = float(np.sqrt(out['var_Sigma']))
    return out


def main():
    print()
    print('  r7947+cc66 ㉟ — THE REFERENCE\'S COMPENSATORS, TERM BY TERM')
    print('  ' + '=' * 102)
    print('    Sigma %.6f  H0 %.9f  Om %.9f  omega_b %.9f  n_s %.9f  tau %.9f' % X0)

    d, W, sizes, idx = data_and_weight(X0)
    A0 = profiled_A(X0, d, W, sizes)
    r0 = d - model_vec(X0, A0)
    chi2_0 = float(r0 @ W @ r0)
    tot_ref, _ = R.score555(*X0)
    print('    %d rows; A = %.12f; chi2 %.9f vs score555 %.9f (diff %.3e)'
          % (sizes['n'], A0, chi2_0, float(tot_ref), abs(chi2_0 - float(tot_ref))))

    cols = []
    for j in range(len(NAMES)):
        h = STEP[j]
        xp, xm = list(X0), list(X0)
        xp[j] += h
        xm[j] -= h
        cols.append((model_vec(xp, A0) - model_vec(xm, A0)) / (2.0 * h))
    pc0 = pieces(X0)
    cols.append(np.concatenate([pc0['cmb'], pc0['lens'], np.zeros(N_BAO), np.zeros(1)]))
    J = np.column_stack(cols)
    A_COL = len(NAMES)
    print('    J built from %d CAMB solve(s)' % _SOLVES[0])

    arm('Ⓐ⓿', abs(chi2_0 - float(tot_ref)) < 1e-12,
        'Ⓐ⓿ UNREGISTERED and kept from ㉞ because dropping it once already let a defect through: '
        'the stacked residual reproduces score555, so the six blocks below are sub-blocks of the '
        'likelihood of record',
        'diff %.3e' % abs(chi2_0 - float(tot_ref)))

    # ── ① the six blocks ───────────────────────────────────────────────────────────────────────
    res = {}
    print()
    print('  subset                  partner   sigma^2(Sigma)   sigma(Sigma)   [A marginalised]'
          '      [A held]')
    print('  ' + '-' * 102)
    for sname, parts in SUBSETS:
        rows = np.flatnonzero(mask_for(parts, idx, sizes['n']))
        res[sname] = {}
        for pname, pj in (('H0', 1), ('Om', 2)):
            marg = reduced(J, W, rows, (0, pj), a_col=A_COL)
            held = reduced(J, W, rows, (0, pj), a_col=None)
            res[sname][pname] = dict(marginalised=marg, held=held)
            print('  %-22s  %-7s  %14.6e  %13.6e   %-20s %s'
                  % (sname, pname, marg.get('var_Sigma', float('nan')),
                     marg.get('sigma_Sigma', float('nan')),
                     'pd' if marg['pd'] else 'NOT PD',
                     '%.6e' % held.get('var_Sigma', float('nan'))))
    print()

    def v(s, p, mode='marginalised'):
        return res[s][p][mode].get('var_Sigma', float('nan'))

    print('  Ⓐ  ㉟ ①\'s REGISTERED BAND')
    print('  ' + '-' * 102)

    cheaper_cmb = v('cmb', 'H0') > v('cmb', 'Om')
    arm('Ⓐ⓵', cheaper_cmb,
        'Ⓐ⓵ %s: on the CMB ALONE, H0 is the cheaper compensator -- Sigma\'s conditional variance is '
        'larger with H0 free than with Om free, so H0 absorbs a move in Sigma more cheaply. This '
        'agrees with 60\'s r7946 in BOTH codes'
        % ('HELD' if cheaper_cmb else
           'REFUTED, AND THAT IS A SEAT-TO-SEAT DISAGREEMENT ON THE REFERENCE\'S OWN SIDE that has '
           'to be settled before either row is read: 60 found H0 cheaper in both codes'),
        'H0 %.6e vs Om %.6e, ratio %.4f'
        % (v('cmb', 'H0'), v('cmb', 'Om'), v('cmb', 'H0') / v('cmb', 'Om')))

    cuts = {p: (1.0 - v('cmb+lensing', p) / v('cmb', p)) * 100.0 for p in ('H0', 'Om')}
    arm('Ⓐ⓶', all(c > 20.0 for c in cuts.values()),
        'Ⓐ⓶ %s: adding the lensing term cuts Sigma\'s conditional variance by more than the '
        'registered 20 per cent in BOTH pairings, so lensing is the term that breaks the '
        'degeneracy whichever compensator is free'
        % ('HELD' if all(c > 20.0 for c in cuts.values()) else 'REFUTED'),
        'H0 pairing -%.4f %%, Om pairing -%.4f %%' % (cuts['H0'], cuts['Om']))

    cuts2 = {p: (1.0 - v('cmb+lensing+bao', p) / v('cmb+lensing', p)) * 100.0
             for p in ('H0', 'Om')}
    arm('Ⓐ⓷', all(c > 0 for c in cuts2.values()) and cuts2['Om'] > cuts2['H0'],
        'Ⓐ⓷ %s: adding BAO cuts it further in both, and by MORE in the Om pairing -- DESI\'s '
        'D_M/r_d and D_H/r_d constrain Om directly while H0 enters only through the ruler'
        % ('HELD' if all(c > 0 for c in cuts2.values()) and cuts2['Om'] > cuts2['H0']
           else 'REFUTED'),
        'H0 pairing -%.4f %%, Om pairing -%.4f %%' % (cuts2['H0'], cuts2['Om']))

    ranks = {s: v(s, 'H0') > v(s, 'Om') for s, _ in SUBSETS}
    arm('Ⓐ⓸', all(ranks.values()),
        'Ⓐ⓸ %s: the ranking does not flip -- H0 stays the cheaper compensator on all three subsets'
        % ('HELD' if all(ranks.values()) else
           'REFUTED, AND THE REGISTRATION NAMED THIS AS THE LIKELY OUTCOME: BAO bites Om harder '
           'while also pinning H0 through the drag ruler, so the subset at which the ranking turns '
           'over is the finding'),
        ' '.join('%s %s' % (s, 'H0' if ranks[s] else 'Om') for s, _ in SUBSETS))

    allpd = all(res[s][p][m]['pd'] for s, _ in SUBSETS for p in ('H0', 'Om')
                for m in ('marginalised', 'held'))
    arm('Ⓐ⓹', allpd,
        'Ⓐ⓹ HELD: all six blocks are positive definite in both amplitude treatments -- each is a '
        '2x2 Gram matrix restricted to two columns, so it cannot be otherwise beyond round-off',
        '12 of 12 positive definite' if allpd else 'a block is not positive definite')

    f_full = res['cmb+lensing+bao']['H0']['marginalised']['F']
    arm('Ⓐ⓺', f_full[0][1] > 0,
        'Ⓐ⓺ %s: F_SigmaH0 is POSITIVE on the full subset, which is the sign that makes '
        'corr(Sigma, H0) NEGATIVE in the marginal row -- ㉞ Ⓑ⓵\'s lesson holding in the reduced '
        'block as it must' % ('HELD' if f_full[0][1] > 0 else 'REFUTED'),
        'F_SigmaH0 %+.6e' % f_full[0][1])

    # ── ② a theta_* direction that is not H0-colinear ──────────────────────────────────────────
    print()
    print('  Ⓑ  ㉟ ②: A θ_* DIRECTION BUILT FROM ∇θ_*, NOT COLINEAR WITH ANY ONE RESPONSE')
    print('  ' + '-' * 102)
    keep = pc0['keep']
    L = np.linalg.cholesky(SC.COV[np.ix_(keep, keep)])
    white, dth = {}, {}
    for nm, jj in (('Sigma', 0), ('H0', 1), ('Om', 2)):
        h = STEP[jj]
        xp, xm = list(X0), list(X0)
        xp[jj] += h
        xm[jj] -= h
        dm = (A0 * pieces(xp)['cmb'] - A0 * pieces(xm)['cmb']) / (2.0 * h)
        white[nm] = scipy.linalg.solve_triangular(L, dm, lower=True)
        dth[nm] = (pieces(xp)['thetastar'] - pieces(xm)['thetastar']) / (2.0 * h)

    #: ⛔ **THE RAW GRADIENT CANNOT BE NORMALISED, AND THE FIRST FORM OF THIS BLOCK DID IT ANYWAY.**
    #: Sigma is in eV, H0 in km/s/Mpc and Om is dimensionless, so `grad theta_*` has components in
    #: three incommensurable units and a "unit vector" of it is unit-BLIND: it simply picks
    #: whichever parameter carries the largest number. It did -- (+0.0307, +0.0148, +0.9994),
    #: essentially pure Om, because dtheta_*/dOm is 68x dtheta_*/dH0 and 33x dtheta_*/dSigma in
    #: those arbitrary units. The overlap with Om's response then came out 1.000000 by
    #: construction, which is ㉞'s own defect wearing different clothes.
    g_raw = np.array([dth['Sigma'], dth['H0'], dth['Om']], float)
    g_raw_unit = g_raw / np.linalg.norm(g_raw)
    raw_resp = (g_raw_unit[0] * white['Sigma'] + g_raw_unit[1] * white['H0']
                + g_raw_unit[2] * white['Om'])
    raw_resp = raw_resp / np.linalg.norm(raw_resp)

    #: ⛭ **THE DIMENSIONALLY CONSISTENT DIRECTION: `F^-1 grad theta_*`, NORMALISED IN THE F
    #: METRIC.** This is the direction that moves theta_* most per unit of LIKELIHOOD distance, and
    #: `F^-1` carries exactly the inverse-squared units that cancel the gradient's, so the answer
    #: does not depend on whether Sigma is quoted in eV or meV. F is the 3x3 sub-block on
    #: (Sigma, H0, Om) of the full-score Fisher with the amplitude marginalised.
    rows_all = np.flatnonzero(mask_for(('cmb', 'lens', 'bao'), idx, sizes['n']))
    F3 = np.array(reduced(J, W, rows_all, (0, 1, 2), a_col=A_COL)['F'], float)
    #: ⛔ NOT `v`: that name is already the variance reader defined above, and the first form of
    #: this block shadowed it with this array -- every arm passed and then the record failed to
    #: write at all, because `v(s, p)` tried to call an ndarray.
    v_dir = np.linalg.solve(F3, g_raw)
    v_dir = v_dir / np.sqrt(float(v_dir @ F3 @ v_dir))
    th_resp = (v_dir[0] * white['Sigma'] + v_dir[1] * white['H0'] + v_dir[2] * white['Om'])
    th_resp = th_resp / np.linalg.norm(th_resp)

    def ov(nm, vec=None):
        w = th_resp if vec is None else vec
        return float(abs(w @ white[nm]) / np.linalg.norm(white[nm]))

    o = {nm: ov(nm) for nm in ('Sigma', 'H0', 'Om')}
    o_raw = {nm: ov(nm, raw_resp) for nm in ('Sigma', 'H0', 'Om')}
    print('    raw-gradient unit vector (UNIT-BLIND, kept as the demonstration): '
          '%+.6f %+.6f %+.6f' % tuple(g_raw_unit))
    print('      its overlaps: Sigma %.6f  H0 %.6f  Om %.6f'
          % (o_raw['Sigma'], o_raw['H0'], o_raw['Om']))
    print('    F^-1 grad theta_*, normalised in the F metric: %+.6e %+.6e %+.6e' % tuple(v_dir))
    print('      its overlaps: Sigma %.6f  H0 %.6f  Om %.6f' % (o['Sigma'], o['H0'], o['Om']))
    print('    60\'s r7946 note, quoted as DATA: mine as 60 read it H0 %.3f Om %.3f;'
          ' 60\'s own direction H0 %.3f Om %.3f'
          % (R7946_NOTE['mine_as_60_read_it']['H0'], R7946_NOTE['mine_as_60_read_it']['Om'],
             R7946_NOTE['60_own_direction']['H0'], R7946_NOTE['60_own_direction']['Om']))

    arm('Ⓑ⓿', abs(o_raw['Om'] - 1.0) < 1e-6,
        'Ⓑ⓿ UNREGISTERED, AND IT IS A DEFECT OF MINE CAUGHT BY ITS OWN NUMBERS: normalising the '
        'RAW gradient is unit-blind, because Sigma is in eV, H0 in km/s/Mpc and Om is '
        'dimensionless. The "unit vector" came out essentially pure Om and its overlap with Om\'s '
        'response is 1.000000 by construction -- the same degeneracy ㉞ Ⓑ⓷ declared, in different '
        'clothes. It is kept here as the demonstration rather than deleted, and the direction read '
        'from is F^-1 grad theta_* normalised in the F metric, whose units cancel',
        'raw unit vector (%+.4f, %+.4f, %+.4f), overlap with Om %.6f'
        % (g_raw_unit[0], g_raw_unit[1], g_raw_unit[2], o_raw['Om']))

    arm('Ⓑ⓵', o['H0'] > o['Om'],
        'Ⓑ⓵ %s: the dimensionally consistent θ_* direction overlaps H0\'s whitened response more '
        'than Om\'s'
        % ('HELD' if o['H0'] > o['Om'] else
           'REFUTED, on the F-metric direction and not on the unit-blind one -- so this is a '
           'statement about the reference and not about my arithmetic, unlike the first form of '
           'this block'),
        'H0 %.6f against Om %.6f' % (o['H0'], o['Om']))
    arm('Ⓑ⓶', o['H0'] > 0.85 and o['Om'] > 0.85,
        'Ⓑ⓶ %s: both overlaps exceed the registered 0.85, so the acoustic angle is most of what '
        'each does to the peaks -- the claim ㉞ Ⓑ⓷ could only make degenerately, because that '
        'direction was a multiple of H0\'s response and its overlap with H0 was 1 by construction'
        % ('HELD' if o['H0'] > 0.85 and o['Om'] > 0.85 else 'REFUTED'),
        'Sigma %.6f  H0 %.6f  Om %.6f' % (o['Sigma'], o['H0'], o['Om']))
    near = min(abs(o['H0'] - x) for x in (0.962, 0.948))
    arm('Ⓑ⓷', True,
        'Ⓑ⓷ REPORTED, NOT CLAIMED: these overlaps are given beside 60\'s four numbers without '
        'asserting they are the same construction. ㉞\'s direction was H0-colinear, so its overlap '
        'with H0 is 1 by construction and CANNOT be 60\'s 0.962 -- which means at least two θ_* '
        'definitions are already in play, and whether this ∇θ_* one is the common definition is '
        '69\'s to settle',
        'mine H0 %.6f, Om %.6f; nearest of 60\'s two H0 numbers differs by %.6f'
        % (o['H0'], o['Om'], near))

    out = dict(point=dict(zip(NAMES, X0)), step=dict(zip(NAMES, STEP)), amplitude=A0,
               chi2_at_point=chi2_0, chi2_score555=float(tot_ref), sizes=sizes,
               blocks=res, variances={s: {p: v(s, p) for p in ('H0', 'Om')} for s, _ in SUBSETS},
               lensing_cut_pct=cuts, bao_cut_pct=cuts2,
               theta_direction=dict(raw_grad_unit=[float(x) for x in g_raw_unit],
                                    raw_overlaps=o_raw,
                                    fisher_natural=[float(x) for x in v_dir], overlaps=o,
                                    dthetastar_dp=dth),
               r7946_note=R7946_NOTE, solves=_SOLVES[0],
               arms=[{k: a[k] for k in ('tag', 'ok', 'text', 'shown')} for a in ARMS])
    nf = sum(1 for a in ARMS if not a['ok'])
    print()
    print('  ran %d arm(s): PASS %d  FAIL %d   (%d CAMB solve(s))'
          % (len(ARMS), len(ARMS) - nf, nf, _SOLVES[0]))
    for a in ARMS:
        if not a['ok']:
            print('  FAILED: %s' % a['text'])
    path = os.path.join(HERE, 'compensators.json')
    with open(path, 'w') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print('  wrote %s' % path)
    return 0


if __name__ == '__main__':
    sys.exit(main())
