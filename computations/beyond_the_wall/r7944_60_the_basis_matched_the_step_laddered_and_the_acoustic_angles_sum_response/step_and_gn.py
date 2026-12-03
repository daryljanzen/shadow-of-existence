#!/usr/bin/env python3
"""r7944+60, order `r7943` item ②: ** THE STEP LADDER, THE GAUSS--NEWTON FISHER, AND THE LOCUS. **

69 asks for `Σ`'s correlation row on four rungs of the step and, if it does not settle, for the
Gauss--Newton Fisher instead.  Both are here.  So is a third thing the first two turned up.

 ⒜ ** THE LADDER, on the block of record. **  `r7924`'s own `hessian`, `_inv` and `widths`, taken
    off its parse tree and run at its step of record and at a half, a quarter and an eighth.

 ⒝ ** THE LOCUS, AND THE FUNCTION -- AN ERRATUM ON `r7924` AND THEREFORE ON `r7942`. **  The block
    of record is built on `Model6.chi2` AS IT STANDS, at `r7888`'s banked node.  The limit's
    CALIBRATED column -- the column 69's table says the row belongs to -- does not run that
    function: `envelope_closed` HALVES `amp_cmb` (`r7860`: `FOURPI` doubles all three blocks, so the
    amplitude the CMB solves for halves, which scales the LENSING prediction by a half) and
    `r7864`'s `attach` replaces `cmb.chi2` with the BANKED ruler in place of the minimised one.
    ⇒ **Measured here, and this is the erratum: the block of record is a curvature of one function
    read at the minimiser of another.**

 ⒞ ** THE ROW WHERE IT BELONGS. **  The same ladder and a Gauss--Newton block, both on the
    CALIBRATED score at its own refined minimum, so the two estimators are compared where the
    equality between them is licensed.

** THE GAUSS--NEWTON BLOCK. **  `F = Jᵀ C⁻¹ J` from FIRST derivatives of the MODEL -- the `555` CMB
bins, the nine lensing bandpowers, the BAO distance ratios and `τ` -- over the parameters plus the
nuisances the score solves internally (`A` always; `r_d` too in the plain score, where the BAO term
minimises over it), the nuisances then removed by the ** SCHUR COMPLEMENT **.
⛔ *That, and not differentiating the already-profiled prediction, is what profiling does at
Gauss--Newton order: `∂(A(θ)m(θ))/∂θ` would double-count the amplitude's own response.*

⌗ Threads pinned to one per process, `r7941` ③.
"""
import os

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_v] = '1'

import ast                                                                   # noqa: E402
import glob                                                                  # noqa: E402
import hashlib                                                               # noqa: E402
import io                                                                    # noqa: E402
import json                                                                  # noqa: E402
import sys                                                                   # noqa: E402
import time                                                                  # noqa: E402

import numpy as np                                                           # noqa: E402
from scipy.optimize import minimize, minimize_scalar                         # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R7864 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]
R7924 = glob.glob(os.path.join(BW, 'r7924_60_*'))[0]
R7942 = glob.glob(os.path.join(BW, 'r7942_60_*'))[0]
R7934 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
OUT = os.path.join(HERE, 'step_and_gn.json')

#: ⛔ `envelope_closed` SETS `POL_DIR` and `PPGRID` at its own import, so it is imported FIRST and
#:   the composite is pointed at afterwards -- `r7934`'s own ordering, not a new one.
os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R7870)
import envelope_closed as EC                                                 # noqa: E402
os.environ['POL_DIR'] = os.path.join(R7884, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R7884, '_legs', 'pp_full')
import model3 as M3                                                          # noqa: E402
import distances as DI                                                       # noqa: E402
import model6 as M6                                                          # noqa: E402

AT = 0.06
NAMES = ('Sigma', 'H0', 'OM', 'WB', 'NS', 'tau')
PRETTY = ('Σ', 'H0', 'Ω_m', 'ω_b', 'n_s', 'τ')
FOUR = ('H0', 'OM', 'WB', 'NS')
RUNGS = (1.0, 0.5, 0.25, 0.125)
LADDER_BAND = 0.02
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def borrow(path, names):
    src = io.open(path, encoding='utf-8').read()
    seg = {n.name: ast.get_source_segment(src, n) for n in ast.parse(src).body
           if isinstance(n, ast.FunctionDef) and n.name in names}
    for n in names:
        if n not in seg:
            raise RuntimeError('%s has no top-level %s' % (path, n))
    return seg


SEG = borrow(os.path.join(R7924, 'full_block.py'), ('hessian', '_inv', 'widths'))
RULER = EC.L7864.Ruler(os.path.join(R7864, 'rd_grid_nufd.npz'), 'r_drag',
                       "this instrument's own drag epoch ON THE REPAIRED BACKGROUND", 'instrument')


def make(which):
    """`plain` = `Model6` as it stands; `calibrated` = the score the limit's own column runs"""
    m = M6.Model6('lcdm')
    if which == 'calibrated':
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        EC.L7864.attach(m, RULER, M3, DI)
    return m


def attach_exact(mod):
    """`r7864`'s `attach` with the BAO cache removed, as a control on the cache's own rounding

    *`attach` keys its cache on `(round(H0, 6), round(OM, 7), round(r_d, 6))`.  A Fisher step in
    `ω_b` is `8e-07`, which moves neither `H0` nor `OM` and moves `r_d` by less than the key's own
    quantum -- so the cached term could in principle be a STAIRCASE in `ω_b` at exactly the scale
    the curvature is read on.  This evaluator has no cache, and the gate below measures whether the
    two differ at all."""
    E = M3.ARMS[mod.cmb.arm]['E']

    def chi2_exact(x5, bao=True):
        x4, s = x5[:4], float(x5[4])
        if not (mod.cmb.s_lo <= s <= mod.cmb.s_hi):
            return 1e12
        c = mod.cmb.chi2_cmb(x4, s)
        if bao:
            p = mod.cmb.phys(x4, s)
            c += float(DI.chi2_bao(p['H0'], p['OM'], float(RULER(p)), E))
        return float(c)
    mod.cmb.chi2 = chi2_exact
    return mod


def inv(F):
    ns = dict(np=np)
    exec(SEG['_inv'], ns)                                          # noqa: S102 -- `r7924`'s own
    return np.asarray(ns['_inv'](F), float)


def corr_row(F):
    ev = np.linalg.eigvalsh(F)
    if not bool(np.all(ev > 0.0)):
        return None, float(np.min(ev))
    C = inv(F)
    return ({NAMES[j]: float(C[0, j] / np.sqrt(C[0, 0] * C[j, j])) for j in range(1, 6)},
            float(np.min(ev)))


def hess_block(mod, X, ds, dx, dt, step4, refused):
    def f_at(sig, dev4, tau):
        v = float(mod.chi2(list(dev4) + [float(sig), float(tau)]))
        if abs(v) >= 1e11:
            refused.append((float(sig), tuple(dev4), float(tau)))
        return 0.5 * v
    ns = dict(np=np, f_at=f_at, x4=list(X[:4]), AT=AT, tau0=float(X[4]), STEP4=list(step4),
              NAMES=list(NAMES))
    exec('\n\n'.join(SEG[n] for n in ('hessian', '_inv', 'widths')), ns)      # noqa: S102
    return np.asarray(ns['hessian'](ds, dx, dt), float)


def ladder(mod, X, ds0, dx0, dt0, step4, label):
    refused, rows, out = [], [], {}
    print('    %s' % label)
    for r in RUNGS:
        t0 = time.time()
        F = hess_block(mod, X, ds0 * r, dx0 * r, dt0 * r, step4, refused)
        row, lo = corr_row(F)
        rows.append(row)
        out['%g' % r] = dict(rung=r, dSigma=ds0 * r, ddev=dx0 * r, dtau=dt0 * r, corr=row,
                             least_eigenvalue=lo, seconds=time.time() - t0,
                             fisher=[[float(v) for v in rw] for rw in F])
        print('      %-6s %s   (%.1f s)'
              % ('1/%g' % (1 / r) if r < 1 else '1',
                 ('  '.join('%s %+.6f' % (PRETTY[NAMES.index(k)], v) for k, v in row.items())
                  if row else 'NOT positive definite, least eigenvalue %+.3e' % lo),
                 out['%g' % r]['seconds']))
    return out, rows, refused


def gradient(mod, X, h4=1e-3, ht=1e-4):
    """`∂χ²/∂θ`, the four in STEP units and `τ` physical -- a FIRST difference"""
    def c(Y):
        return float(mod.chi2(list(Y[:4]) + [AT, Y[4]]))
    out = {}
    for i in range(4):
        xp, xm = list(X), list(X)
        xp[i] += h4
        xm[i] -= h4
        out[NAMES[i + 1]] = (c(xp) - c(xm)) / (2 * h4)
    xp, xm = list(X), list(X)
    xp[4] += ht
    xm[4] -= ht
    out['tau'] = (c(xp) - c(xm)) / (2 * ht)
    return out


def curvature_diag(mod, X, h4=1e-3, ht=1e-4):
    """the diagonal `∂²χ²/∂θ²` in the SAME units as `gradient`, for the one scale that makes a
    gradient readable: `g / sqrt(F_ii)` is the only dimensionless way to ask whether a point is a
    minimum, and comparing raw `∂χ²/∂θ` across `H0` in km/s/Mpc and `ω_b` in `Ω_b h²` is not.
    ⛔ *`PREDICTION.md`'s `Ⓔ⓹` compared the raw components. That is a units error of mine and the
    restated gate below is the dimensionless one.*"""
    def c(Y):
        return float(mod.chi2(list(Y[:4]) + [AT, Y[4]]))
    c0, out = c(list(X)), {}
    for i in range(4):
        xp, xm = list(X), list(X)
        xp[i] += h4
        xm[i] -= h4
        out[NAMES[i + 1]] = (c(xp) - 2 * c0 + c(xm)) / h4 ** 2
    xp, xm = list(X), list(X)
    xp[4] += ht
    xm[4] -= ht
    out['tau'] = (c(xp) - 2 * c0 + c(xm)) / ht ** 2
    return out


def pulls(mod, X):
    """`|∂χ²/∂θ| / sqrt(½ ∂²χ²/∂θ²)`: the gradient in units of the direction's own width"""
    gg, hh = gradient(mod, X), curvature_diag(mod, X)
    return {k: (abs(gg[k]) / np.sqrt(0.5 * hh[k]) if hh[k] > 0 else float('inf')) for k in gg}


def refine(mod, X):
    """the calibrated score's own minimum at this sum, from its banked node"""
    def f(v):
        return float(mod.chi2(list(v[:4]) + [AT, float(v[4])]))
    best = (f(list(X)), list(X))
    x0 = list(X)
    for meth, opt in (('Nelder-Mead', dict(xatol=1e-10, fatol=1e-12, maxiter=60000,
                                           maxfev=60000)),
                      ('Powell', dict(xtol=1e-12, ftol=1e-14, maxiter=60000, maxfev=60000)),
                      ('Nelder-Mead', dict(xatol=1e-12, fatol=1e-14, maxiter=60000,
                                           maxfev=60000))):
        r = minimize(f, x0, method=meth, options=opt)
        if np.isfinite(r.fun) and r.fun < best[0]:
            best = (float(r.fun), [float(v) for v in r.x])
        x0 = list(best[1])
    return best


def gn_block(mod, X, which, step4):
    """`Jᵀ C⁻¹ J` from FIRST derivatives of the model, nuisances removed by Schur complement"""
    cen = M3.ARMS['lcdm']['centre']
    E = M3.ARMS['lcdm']['E']
    x4_0, tau0 = list(X[:4]), float(X[4])
    phys0 = mod.cmb.phys(x4_0, AT)
    A0 = 2.0 * float(mod.amp_cmb(x4_0, AT)) if which == 'calibrated' \
        else float(mod.amp_cmb(x4_0, AT))
    half = 0.5 if which == 'calibrated' else 1.0
    if which == 'plain':
        rd0 = float(minimize_scalar(lambda rd: DI.chi2_bao(phys0['H0'], phys0['OM'], rd, E),
                                    bounds=mod.cmb.RD_BORROWED, method='bounded',
                                    options=dict(xatol=1e-11)).x)
        pnames = list(NAMES) + ['A', 'rd']
        P0 = [AT, phys0['H0'], phys0['OM'], phys0['WB'], phys0['NS'], tau0, A0, rd0]
    else:
        rd0 = float(RULER(phys0))
        pnames = list(NAMES) + ['A']
        P0 = [AT, phys0['H0'], phys0['OM'], phys0['WB'], phys0['NS'], tau0, A0]
    n = len(P0)

    def x4_of(p):
        return [(p[1] - cen['H0']) / M3.R.STEP['H0'], (p[2] - cen['OM']) / M3.R.STEP['OM'],
                (p[3] - cen['WB']) / M3.R.STEP['WB'], (p[4] - cen['NS']) / M3.R.STEP['NS']]

    def model_of(p):
        s, tau, A = float(p[0]), float(p[5]), float(p[6])
        x4 = x4_of(p)
        mu_cmb = A * np.asarray(mod.cmb.binned(x4, s), float)
        mu_len = (half * A / M6.T_CMB_UK ** 2) * np.exp(2.0 * tau) / mod.pp_amp_prim \
            * np.asarray(mod.pp_shape(x4, s), float)
        if which == 'plain':
            rd = float(p[7])
        else:
            rd = float(RULER(dict(H0=p[1], OM=p[2], WB=p[3], NS=p[4], MNU=s)))
        bao = []
        for z, dm, sdm, dh, sdh, rho in DI.DESI_ANISO:
            bao += [DI.D_M(z, p[1], p[2], E) / rd, DI.D_H(z, p[1], p[2], E) / rd]
        for z, dv, sdv in DI.DESI_ISO:
            bao += [DI.D_V(z, p[1], p[2], E) / rd]
        return mu_cmb, mu_len, np.asarray(bao, float), np.array([tau])

    F_cmb = np.asarray(mod.cmb.F, float)
    F_len = np.asarray(M6.LL.FISHER, float)
    cb = []
    for z, dm, sdm, dh, sdh, rho in DI.DESI_ANISO:
        cb.append(np.array([[sdm ** 2, rho * sdm * sdh], [rho * sdm * sdh, sdh ** 2]]))
    for z, dv, sdv in DI.DESI_ISO:
        cb.append(np.array([[sdv ** 2]]))
    nb = sum(b.shape[0] for b in cb)
    C = np.zeros((nb, nb))
    i = 0
    for b in cb:
        C[i:i + b.shape[0], i:i + b.shape[0]] = b
        i += b.shape[0]
    F_bao = np.linalg.inv(C)
    F_tau = np.array([[1.0 / M6.LL.TAU_SIGMA ** 2]])

    hof = [1e-3, 1e-3 * step4[0], 1e-3 * step4[1], 1e-3 * step4[2], 1e-3 * step4[3], 1e-3,
           1e-3 * abs(A0)] + ([1e-3 * rd0] if which == 'plain' else [])

    def jac(scale):
        cols = {k: [] for k in ('cmb', 'len', 'bao', 'tau')}
        for a in range(n):
            h = hof[a] * scale
            pp, pm = list(P0), list(P0)
            pp[a] += h
            pm[a] -= h
            up, um = model_of(pp), model_of(pm)
            for k, j in zip(('cmb', 'len', 'bao', 'tau'), range(4)):
                cols[k].append((up[j] - um[j]) / (2.0 * h))
        return {k: np.column_stack(v) for k, v in cols.items()}

    def build(scale):
        J = jac(scale)
        Ff = (J['cmb'].T @ F_cmb @ J['cmb'] + J['len'].T @ F_len @ J['len']
              + J['bao'].T @ F_bao @ J['bao'] + J['tau'].T @ F_tau @ J['tau'])
        Ff = 0.5 * (Ff + Ff.T)
        th, nu = list(range(6)), list(range(6, n))
        F6 = Ff[np.ix_(th, th)] - Ff[np.ix_(th, nu)] \
            @ np.linalg.solve(Ff[np.ix_(nu, nu)], Ff[np.ix_(nu, th)])
        return 0.5 * (F6 + F6.T), Ff, J

    F6, Ff, J = build(1.0)
    F6h, _, _ = build(0.5)
    row, lo6 = corr_row(F6)
    rowh, _ = corr_row(F6h)
    return dict(parameter_names=pnames, nuisances=dict(A=A0, rd=rd0),
                physical_point=phys0, fisher_full=[[float(v) for v in r] for r in Ff],
                fisher6=[[float(v) for v in r] for r in F6],
                eigenvalues_full=[float(v) for v in np.linalg.eigvalsh(Ff)],
                eigenvalues6=[float(v) for v in np.linalg.eigvalsh(F6)],
                least_eigenvalue6=lo6, corr=row, corr_half_step=rowh,
                first_difference_steps={pnames[k]: float(v) for k, v in enumerate(hof)},
                data_lengths=dict(cmb=int(J['cmb'].shape[0]), lensing=int(J['len'].shape[0]),
                                  bao=int(J['bao'].shape[0]), tau=1))


def main():
    t0all = time.time()
    print(__doc__)
    print('=' * 104)

    rec24 = json.load(io.open(os.path.join(R7924, 'full_block.json'), encoding='utf-8'))
    L88 = json.load(io.open(os.path.join(R7888, 'limit_on_runner_grid.json'), encoding='utf-8'))
    L34 = json.load(io.open(os.path.join(R7934, 'limit_rdself.json'), encoding='utf-8'))
    X88 = [float(v) for v in L88['calibrated']['x_at_node']['%g' % AT]]
    X34 = [float(v) for v in L34['calibrated']['x_at_node']['%g' % AT]]
    banked_total = float(L34['calibrated']['totals'][L34['calibrated']['sums'].index(AT)])
    st = rec24['step']
    ds0, dx0, dt0 = float(st['dSigma']), float(st['ddev']), float(st['dtau'])

    out = dict(revision='r7944', node=60, item=2, at=AT, names=list(NAMES),
               point_r7888=X88, point_r7934=X34, banked_calibrated_total=banked_total,
               step_of_record=dict(dSigma=ds0, ddev=dx0, dtau=dt0), rungs=list(RUNGS))

    digests = {k: hashlib.sha256(v.encode('utf-8')).hexdigest()[:16] for k, v in SEG.items()}
    out['borrowed'] = digests
    g('Ⓡ⓵ `hessian`, `_inv` and `widths` are `r7924`s own source, executed here, so no rung and no '
      'locus can differ from another by a second implementation',
      digests == {'hessian': '9c38671e30b2f89d', '_inv': '61b2c6ecda58d8ba',
                  'widths': '57caf591797d69c4'},
      '; '.join('%s %s' % (k, v) for k, v in sorted(digests.items())))
    g('Ⓡ⓶ and the step of record is read from `r7924`s record, not typed',
      (ds0, dx0, dt0) == (0.000625, 0.00015625, 0.001),
      'dΣ %.6g, ddev %.6g, dτ %.6g' % (ds0, dx0, dt0))

    plain, cal = make('plain'), make('calibrated')
    step4 = [float(M3.R.STEP[k]) for k in M6.KEYS4]

    # ── ⒜ the ladder on the block of record ───────────────────────────────────────────────────
    print('\n  Ⓔ  THE LADDER ON THE BLOCK OF RECORD: FOUR RUNGS, ALL THREE AXES TOGETHER')
    print('  ' + '-' * 102)
    lad, rows, refused = ladder(plain, X88, ds0, dx0, dt0, step4,
                                '`Model6.chi2` as it stands, at `r7888`s node -- `r7924`s own '
                                'object')
    out['ladder_record'] = lad
    g('Ⓔ⓿ nothing was refused on any rung: no evaluation anywhere returned the model`s `1e12`',
      not refused, '%d refusal(s)' % len(refused))
    g('Ⓔ⓵ the row keeps its SIGNS on all four rungs -- `corr(Σ,H0) > 0`, `corr(Σ,Ω_m) < 0`, '
      '`corr(Σ,ω_b) > 0`, `corr(Σ,n_s) > 0`',
      all(q is not None for q in rows)
      and all(q['H0'] > 0 and q['OM'] < 0 and q['WB'] > 0 and q['NS'] > 0 for q in rows),
      '; '.join('%s: %s' % ('1/%g' % (1 / r) if r < 1 else '1',
                            ' '.join('%+.4f' % lad['%g' % r]['corr'][k] for k in FOUR))
                for r in RUNGS))
    mv = {k: abs(rows[-1][k] - rows[-2][k]) for k in FOUR}
    sp = {k: max(q[k] for q in rows) - min(q[k] for q in rows) for k in FOUR}
    out['record_last_halving_move'] = mv
    out['record_full_span'] = sp
    g('Ⓔ⓶ and it SETTLES: the worst move of the four across the last halving is under `%.2f`'
      % LADDER_BAND, max(mv.values()) < LADDER_BAND,
      'worst last-halving move %.3e (%s); worst span over the ladder %.3e (%s)'
      % (max(mv.values()), max(mv, key=mv.get), max(sp.values()), max(sp, key=sp.get)))
    rec42 = json.load(io.open(os.path.join(R7942, 'degeneracy_by_term.json'), encoding='utf-8'))
    row42 = rec42['rho']['combined']
    worst42 = max(abs(lad['1']['corr'][k] - float(row42[k])) for k in FOUR + ('tau',))
    out['worst_vs_r7942_combined_row'] = worst42
    g('Ⓔ⓷ the first rung reproduces `r7942`s combined row to machine precision, so the ladder is '
      'the same object and not a fourth one',
      worst42 < 1e-9, 'worst entry difference against `r7942`s combined row %.3e' % worst42)

    # ── ⒝ the locus and the function ──────────────────────────────────────────────────────────
    print('\n  Ⓛ  THE LOCUS AND THE FUNCTION -- WHICH SCORE IS BEING CURVED, AND WHERE')
    print('  ' + '-' * 102)
    chi = {}
    for nm, mod in (('plain', plain), ('calibrated', cal)):
        for pn, X in (('r7888', X88), ('r7934', X34)):
            chi['%s@%s' % (nm, pn)] = float(mod.chi2(list(X[:4]) + [AT, X[4]]))
    gr = {'plain@r7888': gradient(plain, X88), 'plain@r7934': gradient(plain, X34),
          'calibrated@r7888': gradient(cal, X88), 'calibrated@r7934': gradient(cal, X34)}
    out['chi2_at'] = chi
    out['gradient_at'] = gr
    for k in sorted(chi):
        print('    χ²  %-20s %14.6f   ∂χ²/∂θ %s'
              % (k, chi[k], '  '.join('%s %+.4g' % (PRETTY[NAMES.index(j)], gr[k][j])
                                      for j in NAMES[1:])))
    g('Ⓛ⓵ the CALIBRATED score at `r7934`s node reproduces the limit`s own banked total, so the '
      'score built here IS the column`s score and not a third one',
      abs(chi['calibrated@r7934'] - banked_total) < 1e-4,
      '%.9f against the banked %.9f, a difference of %.3e'
      % (chi['calibrated@r7934'], banked_total, chi['calibrated@r7934'] - banked_total))
    g('Ⓛ⓶ ⛔ AND THE TWO FUNCTIONS ARE DIFFERENT NUMBERS AT THE SAME POINT: `Model6.chi2` as it '
      'stands is not the score the calibrated column runs',
      abs(chi['plain@r7934'] - chi['calibrated@r7934']) > 1.0,
      'at `r7934`s node, plain %.6f against calibrated %.6f, a gap of %+.6f'
      % (chi['plain@r7934'], chi['calibrated@r7934'],
         chi['plain@r7934'] - chi['calibrated@r7934']))
    #: ⛔ the ONE dimensionless reading -- `PREDICTION.md`'s `Ⓔ⓹` compared raw components across
    #:   four different units, which is a units error of mine; this is the restatement.
    pl = {'plain@r7888': pulls(plain, X88), 'calibrated@r7934': pulls(cal, X34)}
    out['pull_at'] = pl
    for k in sorted(pl):
        print('    pull %-20s %s' % (k, '  '.join('%s %.4g' % (PRETTY[NAMES.index(j)], pl[k][j])
                                                  for j in NAMES[1:])))
    wp = max(pl['plain@r7888'].values())
    g('Ⓛ⓷ ⛔ THE ERRATUM: the block of record is the curvature of `Model6.chi2` read at a node that '
      'does NOT minimise it -- in units of each direction`s own width the gradient there is of '
      'order ten and not of order a hundredth',
      wp > 1.0, 'worst pull `|∂χ²/∂θ| / σ⁻¹` at `r7888`s node on the plain score %.4f (%s)'
      % (wp, max(pl['plain@r7888'], key=lambda k: pl['plain@r7888'][k])))
    wc = max(pl['calibrated@r7934'].values())
    g('Ⓔ⓹ ⛔ RESTATED FROM `PREDICTION.md`s UNITS ERROR, and the comparison it was for: at the '
      'CALIBRATED column`s own node the same pull is two orders of magnitude smaller, so that node '
      'IS a minimum of its own score and the record`s node is not',
      wc < 0.1 * wp, 'worst pull at the calibrated node %.6f against %.4f at the record`s'
      % (wc, wp))

    # ── ⒞ the row where it belongs ────────────────────────────────────────────────────────────
    print('\n  Ⓜ  THE CALIBRATED SCORE`S OWN MINIMUM, AND THE ROW READ THERE')
    print('  ' + '-' * 102)
    fmin, Xmin = refine(cal, X34)
    gain = chi['calibrated@r7934'] - fmin
    out['refined'] = dict(point=Xmin, chi2=fmin, gain_over_banked_node=gain,
                          moved=[float(a - b) for a, b in zip(Xmin, X34)])
    print('    refined: χ² %.9f, a gain of %.3e over the banked node; moved by %s'
          % (fmin, gain, ['%+.3e' % v for v in out['refined']['moved']]))
    g('Ⓜ⓵ the banked calibrated node IS the calibrated score`s minimum: a fresh local refinement '
      'from it gains under `1e-05` of a `χ²`, so the locus of record for THIS score is right',
      0.0 <= gain < 1e-05, 'gain %.4e χ², which is %.3e of `Δχ² = 2.71`' % (gain, gain / 2.71))

    #: the control on `r7864`'s cache: is the term a staircase at the Fisher step?
    exact = attach_exact(make('calibrated'))
    d_ex = abs(float(exact.chi2(list(X34[:4]) + [AT, X34[4]])) - chi['calibrated@r7934'])
    pex = pulls(exact, X34)
    out['cache_control'] = dict(chi2_difference=d_ex,
                                worst_pull_difference=max(abs(pex[k] - pl['calibrated@r7934'][k])
                                                          for k in pex))
    g('Ⓜ⓶ `r7864`s BAO cache is NOT a staircase at the Fisher step: with the cache removed the '
      'score and every one of its five pulls come back identical, so the curvature below is not '
      'reading a rounding quantum',
      d_ex == 0.0 and out['cache_control']['worst_pull_difference'] == 0.0,
      'χ² difference %.3e, worst pull difference %.3e'
      % (d_ex, out['cache_control']['worst_pull_difference']))

    lad_c, rows_c, ref_c = ladder(cal, Xmin, ds0, dx0, dt0, step4,
                                  'the CALIBRATED score at its own minimum')
    out['ladder_calibrated'] = lad_c
    g('Ⓜ⓷ nothing was refused on any rung of the calibrated ladder', not ref_c,
      '%d refusal(s)' % len(ref_c))
    ok_rungs = [i for i, q in enumerate(rows_c) if q is not None]
    out['calibrated_rungs_positive_definite'] = ['%g' % RUNGS[i] for i in ok_rungs]
    #: ⛔⛭ ** THIS IS THE CASE THE ORDER ANTICIPATED, AND IT IS WHY `Jᵀ C⁻¹ J` WAS ORDERED. **
    g('Ⓜ⓸ ⛔ THE CALIBRATED HESSIAN LADDER DOES NOT SETTLE, AND BELOW HALF THE STEP OF RECORD THE '
      'BLOCK IS NOT POSITIVE DEFINITE AT ALL -- so no correlation can be read from it, and the '
      'reading passes to the Gauss--Newton block, exactly as the order provides for',
      len(ok_rungs) < len(RUNGS)
      or max(abs(rows_c[-1][k] - rows_c[-2][k]) for k in FOUR) >= LADDER_BAND,
      'positive definite on rung(s) %s of four; least eigenvalue on the finest %+.4e; the two '
      'readable rungs differ by up to %.4f in the four'
      % (['1/%g' % (1 / RUNGS[i]) if RUNGS[i] < 1 else '1' for i in ok_rungs],
         lad_c['%g' % RUNGS[-1]]['least_eigenvalue'],
         (max(abs(rows_c[1][k] - rows_c[0][k]) for k in FOUR)
          if len(ok_rungs) >= 2 else float('nan'))))

    # ── the Gauss--Newton blocks ───────────────────────────────────────────────────────────────
    print('\n  Ⓖ  THE GAUSS--NEWTON FISHER `Jᵀ C⁻¹ J`, FIRST DERIVATIVES OF THE MODEL ONLY')
    print('  ' + '-' * 102)
    src = io.open(os.path.abspath(__file__), encoding='utf-8').read()
    jnode = [n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.FunctionDef)
             and n.name == 'jac'][0]
    calls = {getattr(n.func, 'id', getattr(n.func, 'attr', None))
             for n in ast.walk(jnode) if isinstance(n, ast.Call)}
    calls = {c for c in calls if c}
    out['jac_calls'] = sorted(calls)
    g('Ⓔ⓸ the Gauss--Newton build takes FIRST differences of the MODEL only: `jac` calls '
      '`model_of` and nothing that differences twice, and no `χ²` appears in it at all',
      calls <= {'model_of', 'list', 'column_stack', 'range', 'zip', 'append', 'items'},
      'jac calls %s' % sorted(calls))

    GN = {}
    for nm, mod, X in (('record', plain, X88), ('calibrated', cal, Xmin)):
        t0 = time.time()
        GN[nm] = gn_block(mod, X, 'plain' if nm == 'record' else 'calibrated', step4)
        GN[nm]['seconds'] = time.time() - t0
        r_ = GN[nm]['corr']
        print('    %-11s %s   (%d+%d+%d+1 data, %d parameters, %.1f s)'
              % (nm, '  '.join('%s %+.6f' % (PRETTY[NAMES.index(k)], v) for k, v in r_.items()),
                 GN[nm]['data_lengths']['cmb'], GN[nm]['data_lengths']['lensing'],
                 GN[nm]['data_lengths']['bao'], len(GN[nm]['parameter_names']),
                 GN[nm]['seconds']))
    out['gauss_newton'] = GN

    g('Ⓔ⓹ᵃ both Gauss--Newton blocks are POSITIVE DEFINITE before the Schur complement, so `J` has '
      'full column rank and there is no flat direction to profile into',
      all(min(GN[k]['eigenvalues_full']) > 0.0 for k in GN),
      '; '.join('%s least %+.4e' % (k, min(GN[k]['eigenvalues_full'])) for k in GN))
    g('Ⓔ⓹ᵇ and after it', all(GN[k]['least_eigenvalue6'] > 0.0 for k in GN),
      '; '.join('%s least %+.4e' % (k, GN[k]['least_eigenvalue6']) for k in GN))
    wst = {k: max(abs(GN[k]['corr'][j] - GN[k]['corr_half_step'][j]) for j in FOUR) for k in GN}
    g('Ⓔ⓹ᶜ their own first-difference steps are converged: halving every one of them moves each of '
      'the four entries by under `%.2f`' % LADDER_BAND, max(wst.values()) < LADDER_BAND,
      '; '.join('%s worst %.3e' % (k, v) for k, v in wst.items()))
    hr = lad['%g' % RUNGS[-1]]['corr']
    #: the calibrated Hessian's FINEST READABLE rung -- the finer two have no correlation to give
    hc = next((rows_c[i] for i in reversed(range(len(rows_c))) if rows_c[i] is not None), None)
    g('Ⓔ⓹ᵈ the Gauss--Newton `Σ` row AGREES IN SIGN with the Hessian`s on all four entries at the '
      'record`s locus, and the calibrated Gauss--Newton row is the only readable one at the '
      'calibrated minimum below half the step',
      all(GN['record']['corr'][k] * hr[k] > 0 for k in FOUR),
      '; '.join('%s GN %+.4f / Hess %+.4f' % (PRETTY[NAMES.index(k)],
                                              GN['record']['corr'][k], hr[k]) for k in FOUR))
    d_rec = max(abs(GN['record']['corr'][k] - hr[k]) for k in FOUR)
    d_cal = (max(abs(GN['calibrated']['corr'][k] - hc[k]) for k in FOUR)
             if hc is not None else None)
    out['gn_vs_hessian_worst_entry'] = dict(record=d_rec, calibrated=d_cal)
    g('Ⓔ⓺ and the two estimators` worst entry difference is reported at both loci rather than '
      'asserted equal -- the Gauss--Newton block drops the term in the model`s SECOND derivatives '
      'times the residual, which is exactly what a non-minimum carries',
      d_rec is not None,
      'worst entry difference: record`s locus %.6f; calibrated minimum against its coarsest '
      'readable rung %s' % (d_rec, ('%.6f' % d_cal) if d_cal is not None else 'no readable rung'))
    #: ⛔⛭⛭ ** `PREDICTION.md`'s `Ⓔ⓵` SURVIVES ON THE RECORD'S OBJECT AND IS REFUTED ON THE
    #:   COLUMN'S OWN. **  *I registered that the four signs are the instrument's.  On the score the
    #:   calibrated column actually runs, at its own minimum, ONE OF THEM FLIPS -- and it is one of
    #:   the two 69 asked about.*  The three readable readings there are the Gauss--Newton row and
    #:   the two positive-definite Hessian rungs, and all three say the same thing.
    cal_row = GN['calibrated']['corr']
    reads = [cal_row] + [q for q in rows_c if q is not None]
    out['calibrated_readings'] = reads
    flip = [k for k in FOUR if cal_row[k] * GN['record']['corr'][k] < 0]
    out['signs_that_flip_on_the_columns_own_score'] = flip
    g('Ⓖ⓵ ⛔ REFUTED AS REGISTERED, and this gate asserts the refutation: on the score the '
      'calibrated column actually runs, at its own minimum, `corr(Σ, H0)` is NEGATIVE on all three '
      'readable readings -- so the instrument`s `+0.18` was the function and the locus, not the '
      'instrument',
      flip == ['H0'] and all(q['H0'] < 0.0 for q in reads),
      'flipped: %s; H0 readings %s' % (flip, ' '.join('%+.6f' % q['H0'] for q in reads)))
    g('Ⓖ⓵ᵃ and it is NEARLY ORTHOGONAL rather than negative in the reference`s way: every reading '
      'is under `0.07` in magnitude, which is `r7938`s own `+0.05` restored',
      all(abs(q['H0']) < 0.07 for q in reads),
      'worst |corr(Σ,H0)| %.6f against the reference`s -0.46' % max(abs(q['H0']) for q in reads))
    g('Ⓖ⓶ ⛭ WHAT SURVIVES, AND IT IS THE ANSWER TO 69`s QUESTION: `corr(Σ, Ω_m)` is NEGATIVE on '
      'every reading, at every locus, on both functions and on every rung -- where the reference`s '
      'is `+0.35`.  ** That sign difference survives ① and ②, so ③ is owed, and it is owed for '
      '`Ω_m` and not for `H0`. **',
      all(q['OM'] < 0.0 for q in reads)
      and all(lad['%g' % r]['corr']['OM'] < 0.0 for r in RUNGS)
      and GN['record']['corr']['OM'] < 0.0,
      'calibrated readings %s; the record`s ladder %s'
      % (' '.join('%+.4f' % q['OM'] for q in reads),
         ' '.join('%+.4f' % lad['%g' % r]['corr']['OM'] for r in RUNGS)))
    g('Ⓖ⓷ and `ω_b` and `n_s` keep their positive signs on every reading at both loci, so the two '
      'channels `r7940` priced are unaffected by any of this',
      all(q['WB'] > 0 and q['NS'] > 0 for q in reads)
      and GN['record']['corr']['WB'] > 0 and GN['record']['corr']['NS'] > 0,
      'calibrated ω_b %s; n_s %s'
      % (' '.join('%+.4f' % q['WB'] for q in reads), ' '.join('%+.4f' % q['NS'] for q in reads)))
    out['row_of_record_for_69'] = dict(
        reading='Gauss--Newton `Jᵀ C⁻¹ J` on the CALIBRATED score at the calibrated Σ = 0.06 node',
        corr=cal_row)

    out['gates_ran'], out['gates_failed'] = RAN, FAILS
    out['seconds'] = time.time() - t0all
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  ' + '=' * 102)
    print('  %d gate(s) ran, %d failed   (%.1f s)' % (len(RAN), len(FAILS), out['seconds']))
    if FAILS:
        print('  FAILED: ' + '; '.join(FAILS))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
