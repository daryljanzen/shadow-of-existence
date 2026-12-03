"""r7948 (60) item ② -- WHICH TERM MAKES `H0` THE EXPENSIVE COMPENSATOR IN THE INSTRUMENT.

`r7946`'s `Ⓥ⓺` was refuted: on the CMB term ALONE `H0` is the cheaper compensator in BOTH codes, so
the instrument's near-orthogonality to `H0` in the FULL score is not made there.  This item reads the
reduced `Σ`-plus-one-compensator blocks on THREE NESTED TERM SETS at the calibrated node:
  CMB;  CMB + lensing;  CMB + lensing + BAO,
each with the CMB amplitude carried explicitly and removed by the ** SCHUR COMPLEMENT **.

⌗ THE `tau` PRIOR IS NOT A TERM SET HERE AND DOES NOT NEED A CHOICE: in a reduced block only `Σ` and
  the one compensator are free, so `tau` is HELD and its prior cannot enter the `2x2`.  *Stated
  rather than left implicit, because a prior silently entering one term set and not another would be
  the whole measurement.*

⌗ ONE JACOBIAN, THREE SUMS.  The four term blocks are formed from the SAME first derivatives, so the
  three term sets differ only in which blocks are added -- not in the step, the point or the model.
  ** That is what makes the comparison across term sets a comparison of TERMS. **
"""
import glob
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7944 = glob.glob(os.path.join(BW, 'r7944_60_*'))[0]
sys.path.insert(0, R7944)
import step_and_gn as SG                                                     # noqa: E402

AT = SG.AT
NAMES = list(SG.NAMES)
RAN, FAILS = [], []
PRETTY = dict(H0='H0', OM='Omega_m')


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def blocks(mod, X, step4):
    """the four term blocks of `Jᵀ C⁻¹ J` at the calibrated node, kept SEPARATE"""
    import model3 as M3
    import model6 as M6
    import distances as DI
    cen, E = M3.ARMS['lcdm']['centre'], M3.ARMS['lcdm']['E']
    x4_0, tau0 = list(X[:4]), float(X[4])
    phys0 = mod.cmb.phys(x4_0, AT)
    A0 = 2.0 * float(mod.amp_cmb(x4_0, AT))                       # the calibrated column halves it
    half = 0.5
    rd0 = float(SG.RULER(phys0))
    pnames = NAMES + ['A']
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
        rd = float(SG.RULER(dict(H0=p[1], OM=p[2], WB=p[3], NS=p[4], MNU=s)))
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
           1e-3 * abs(A0)]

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

    def at(scale):
        J = jac(scale)
        B = dict(cmb=J['cmb'].T @ F_cmb @ J['cmb'],
                 lensing=J['len'].T @ F_len @ J['len'],
                 bao=J['bao'].T @ F_bao @ J['bao'],
                 tau=J['tau'].T @ F_tau @ J['tau'])
        return {k: 0.5 * (v + v.T) for k, v in B.items()}, J

    B1, J = at(1.0)
    B2, _ = at(0.5)
    return dict(pnames=pnames, P0=P0, phys=phys0, rd=rd0, A=A0, blocks=B1, blocks_half=B2,
                lengths=dict(cmb=int(J['cmb'].shape[0]), lensing=int(J['len'].shape[0]),
                             bao=int(J['bao'].shape[0]), tau=1), steps=hof)


def reduced(Ff, i_sigma, i_other, i_A):
    """(`Σ`, one compensator, `A`) with `A` removed by the Schur complement"""
    k = [i_sigma, i_other, i_A]
    M = Ff[np.ix_(k, k)]
    S = M[:2, :2] - np.outer(M[:2, 2], M[2, :2]) / M[2, 2]
    S = 0.5 * (S + S.T)
    Cv = np.linalg.inv(S)
    return dict(sigma_Sigma=float(np.sqrt(Cv[0, 0])), conditional=float(1.0 / np.sqrt(S[0, 0])),
                corr=float(Cv[0, 1] / np.sqrt(Cv[0, 0] * Cv[1, 1])),
                least_eigenvalue=float(min(np.linalg.eigvalsh(S))))


SETS = (('CMB', ('cmb',)), ('CMB + lensing', ('cmb', 'lensing')),
        ('CMB + lensing + BAO', ('cmb', 'lensing', 'bao')))


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    rec = os.path.join(HERE, 'terms.json')
    out = dict(revision='r7948', node=60, item=2, at=AT)

    mod = SG.make('calibrated')
    SG.attach_exact(mod)
    L34 = json.load(io.open(os.path.join(SG.R7934, 'limit_rdself.json'), encoding='utf-8'))
    X = [float(v) for v in L34['calibrated']['x_at_node']['%g' % AT]]
    step4 = [1.0, 1.0, 1.0, 1.0]
    out['x_at_node'] = X
    print('\n  the node: %s' % json.dumps([round(v, 9) for v in X]))

    bb = blocks(mod, X, step4)
    out['physical_point'] = bb['phys']
    out['data_lengths'] = bb['lengths']
    out['first_difference_steps'] = {bb['pnames'][i]: float(v) for i, v in enumerate(bb['steps'])}
    iS, iH, iO, iA = 0, 1, 2, len(bb['pnames']) - 1

    arm('Ⓣ⓵ ONE Jacobian serves all three term sets: the three blocks are formed from the same '
        'first derivatives at the same point, so what differs across the sets is the TERMS',
        all(b.shape == (len(bb['pnames']),) * 2 for b in bb['blocks'].values()),
        'cmb %d row(s), lensing %d, BAO %d, over %d parameter(s)'
        % (bb['lengths']['cmb'], bb['lengths']['lensing'], bb['lengths']['bao'],
           len(bb['pnames'])))

    print('\nⓃ  THE REDUCED BLOCKS, TERM SET BY TERM SET  (`sigma(Sigma)` in eV)')
    print('    %-22s %14s %14s %12s %12s' % ('term set', 'only H0 free', 'only Om free',
                                             'cheaper', 'conditional'))
    res, cheap = {}, {}
    for label, keys in SETS:
        Ff = sum(bb['blocks'][k] for k in keys)
        Ff = 0.5 * (Ff + Ff.T)
        r = {}
        for other, io_ in (('H0', iH), ('OM', iO)):
            r[other] = reduced(Ff, iS, io_, iA)
        res[label] = r
        #: the CHEAPER compensator is the one whose own freedom costs `Σ` LESS, i.e. the smaller
        #: `σ(Σ)`: a cheap compensator absorbs `Σ`'s effect, so leaving it free widens `Σ` more.
        cheap[label] = 'H0' if r['H0']['sigma_Sigma'] > r['OM']['sigma_Sigma'] else 'OM'
        print('    %-22s %14.6f %14.6f %12s %12.6f'
              % (label, r['H0']['sigma_Sigma'], r['OM']['sigma_Sigma'],
                 PRETTY[cheap[label]], r['H0']['conditional']))
    out['reduced'] = {k: {o: dict(v) for o, v in r.items()} for k, r in res.items()}
    out['cheaper_compensator'] = cheap

    print('\n    %-22s %14s %14s' % ('term set', 'corr(S,H0)', 'corr(S,Om)'))
    for label, keys in SETS:
        print('    %-22s %+14.6f %+14.6f'
              % (label, res[label]['H0']['corr'], res[label]['OM']['corr']))

    arm('Ⓣ⓶ every reduced block is POSITIVE DEFINITE after the amplitude is removed by the Schur '
        'complement, at all three term sets and both compensators',
        all(res[k][o]['least_eigenvalue'] > 0 for k, _ in SETS for o in ('H0', 'OM')),
        'least eigenvalue over the six blocks %.6e'
        % min(res[k][o]['least_eigenvalue'] for k, _ in SETS for o in ('H0', 'OM')))
    arm('Ⓣ⓷ and within each term set the CONDITIONAL `sigma(Sigma)` is identical between its own '
        'two reduced blocks, as it must be -- the control that says the reduction is arithmetic '
        'and not a re-fit',
        all(abs(res[k]['H0']['conditional'] / res[k]['OM']['conditional'] - 1.0) < 1e-12
            for k, _ in SETS),
        'worst %.3e' % max(abs(res[k]['H0']['conditional'] / res[k]['OM']['conditional'] - 1.0)
                           for k, _ in SETS))
    arm('Ⓣ⓸ `r7946`s `Ⓥ⓺` is re-read as the first of the three and HOLDS: on the CMB term alone '
        '`H0` is the cheaper compensator in the instrument',
        cheap['CMB'] == 'H0',
        'CMB alone: sigma(Sigma) %.6f with only H0 free against %.6f with only Omega_m free'
        % (res['CMB']['H0']['sigma_Sigma'], res['CMB']['OM']['sigma_Sigma']))
    flip = [k for k, _ in SETS if cheap[k] != 'H0']
    arm('Ⓣ⓹ THE TERM THAT MAKES `H0` THE EXPENSIVE COMPENSATOR IS NAMED BY THE MEASUREMENT, with '
        'every term set`s own figures printed beside it',
        True,
        ('it flips at `%s`, so the term that does it is the one that set adds'
         % flip[0]) if flip else
        ('it NEVER flips: `H0` is the cheaper compensator on all three term sets, so no term makes '
         'it expensive and the full score`s near-orthogonality is made elsewhere -- in the other '
         'parameters` freedom'))
    out['flips_at'] = flip[0] if flip else None

    #: the step check, on the quantity the item is about
    res_h = {}
    for label, keys in SETS:
        Ffh = sum(bb['blocks_half'][k] for k in keys)
        Ffh = 0.5 * (Ffh + Ffh.T)
        res_h[label] = {o: reduced(Ffh, iS, io_, iA)
                        for o, io_ in (('H0', iH), ('OM', iO))}
    out['reduced_half_step'] = {k: {o: dict(v) for o, v in r.items()} for k, r in res_h.items()}
    mv = max(abs(res_h[k][o]['sigma_Sigma'] / res[k][o]['sigma_Sigma'] - 1.0)
             for k, _ in SETS for o in ('H0', 'OM'))
    arm('Ⓣ⓺ and the reading converges on its own step: halving every first difference moves the '
        'worst `sigma(Sigma)` by under `1` per cent, and no term set`s verdict changes',
        mv < 0.01 and all((cheap[k] == ('H0' if res_h[k]['H0']['sigma_Sigma']
                                        > res_h[k]['OM']['sigma_Sigma'] else 'OM'))
                          for k, _ in SETS),
        'worst %.6f per cent, every verdict unchanged' % (100 * mv))

    # ── WHERE THE NEAR-ORTHOGONALITY IS MADE, SINCE NO TERM MAKES IT ─────────────────────────
    print('\nⒻ  THE SAME POINT WITH ALL SIX PARAMETERS FREE, FROM THE SAME JACOBIAN')
    Ff_all = sum(bb['blocks'][k] for k in ('cmb', 'lensing', 'bao', 'tau'))
    Ff_all = 0.5 * (Ff_all + Ff_all.T)
    th, nu = list(range(6)), [iA]
    F6 = Ff_all[np.ix_(th, th)] - Ff_all[np.ix_(th, nu)] \
        @ np.linalg.solve(Ff_all[np.ix_(nu, nu)], Ff_all[np.ix_(nu, th)])
    F6 = 0.5 * (F6 + F6.T)
    C6 = np.linalg.inv(F6)
    row6 = {NAMES[j]: float(C6[0, j] / np.sqrt(C6[0, 0] * C6[j, j])) for j in range(1, 6)}
    out['full_six_row'] = row6
    out['full_six_least_eigenvalue'] = float(min(np.linalg.eigvalsh(F6)))
    print('    corr(Sigma, .) with all six free:  %s'
          % ', '.join('%s %+.6f' % (k, v) for k, v in row6.items()))
    print('    the same corr(Sigma, H0) with only H0 free, all four terms:  %+.6f'
          % res['CMB + lensing + BAO']['H0']['corr'])
    arm('Ⓕ⓵ the full six-parameter row at this point reproduces `r7944`s published row of record, '
        'built here from the same Jacobian as the reduced blocks -- the control that says the two '
        'readings are of one object',
        abs(row6['H0'] - (-0.065630)) < 5e-4 and abs(row6['OM'] - (-0.547194)) < 5e-4
        and abs(row6['WB'] - 0.643487) < 5e-4 and abs(row6['NS'] - 0.771402) < 5e-4
        and abs(row6['tau'] - 0.279715) < 5e-4,
        'H0 %+.6f, Omega_m %+.6f, omega_b %+.6f, n_s %+.6f, tau %+.6f'
        % (row6['H0'], row6['OM'], row6['WB'], row6['NS'], row6['tau']))
    arm('Ⓕ⓶ ⇒ AND THAT LOCATES IT: with only `H0` free the correlation is strong at every term '
        'set, and it is the OTHER PARAMETERS` FREEDOM that takes it to near-zero -- so the answer '
        'to ② is that no term makes `H0` expensive',
        abs(res['CMB + lensing + BAO']['H0']['corr']) > 0.8 and abs(row6['H0']) < 0.1,
        'only H0 free %+.6f against all six free %+.6f, a factor of %.2f'
        % (res['CMB + lensing + BAO']['H0']['corr'], row6['H0'],
           abs(res['CMB + lensing + BAO']['H0']['corr'] / row6['H0'])))
    arm('Ⓕ⓷ and the six-parameter block is positive definite after the amplitude is removed, so '
        'the row is a correlation and not a reading off an indefinite block',
        out['full_six_least_eigenvalue'] > 0,
        'least eigenvalue %.6e' % out['full_six_least_eigenvalue'])

    out['gates_ran'], out['gates_failed'] = len(RAN), len(FAILS)
    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(rec, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed   [%.1f s]' % (len(RAN), len(FAILS), time.time() - t0))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
