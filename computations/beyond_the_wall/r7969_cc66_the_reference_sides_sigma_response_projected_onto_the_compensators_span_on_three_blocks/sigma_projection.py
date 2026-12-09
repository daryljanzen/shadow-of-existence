#!/usr/bin/env python3
"""r7969 (cc66) item 2 -- THE REFERENCE SIDE'S Sigma RESPONSE AGAINST THE SPAN OF ITS COMPENSATORS.

Order `r7969` ㊷ ②: *an independent read of the reference side of `60`'s `r7970` ②, at your own
point*: Sigma's whitened, amplitude-projected lensed response, its residual after projection onto
the span of `H0`, `Om`, `wb` and `ns`, and the pairwise cosines, on the tail, the peaks and the
whole mask.  Banked for `60`.

** EVERY CONVENTION HERE IS THE CORPUS'S OWN, TAKEN FROM THE CODE AND NOT RESTATED: ** the solve is
`r7960`'s `camb_both` lensed half (`ref555_deg._params` + `CMB_unit='muK'`), the binning is
`score_ttteee.bin_three`, the blocks are `r7960`'s tail and peaks on the TT block plus the whole
555-bin mask, each block is whitened by ITS OWN Cholesky factor, every solve is carried in the
data's units by ITS OWN profiled amplitude on the whole mask (`r7968`'s `amp_of`), the response is
the amplitude-matched central difference (`r7968`'s `dvec`), and `amplitude-projected` is `r7946`'s
own `proj_out` -- the component along the whitened amplitude-matched base spectrum removed.

⛭ THE POINT IS THIS SEAT'S OWN, NOT `60`'s: `r7923`'s Sigma = 0.06 profile minimum, the point
`r7967` ⑤ measured on.  `60` reads `r7956`'s fixed point.  Two points is the independence the order
asks for, and it is a stated limit on any comparison of the two sets of numbers.

⛔ THE RESIDUAL IS A LEAST-SQUARES RESIDUAL, NOT A HAND-ROLLED GRAM INVERSE: the four compensator
directions can be nearly collinear in a whitened block, and an explicit inverse would turn that into
a number instead of reporting it.  The Gram's condition number is printed beside every residual so a
reader can see when the ATTRIBUTION to one compensator is not available even though the residual is.

    python3 sigma_projection.py
"""
import glob
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
OUT = os.path.join(HERE, 'sigma_projection.json')

sys.path.insert(0, glob.glob(os.path.join(BW, 'r7946_60_*'))[0])
import compensators as CP                                                      # noqa: E402
M3, SC, REFD = CP.M3, CP.SC, CP.R

#: this seat's own point of record -- r7923's Sigma = 0.06 profile minimum (the r7967 point)
X0 = dict(SUM=0.06, H0=68.398611536, OM=0.301316597, WB=0.022526822,
          NS=0.968718454, TAU=0.058107579)
#: 60's own steps: Sigma from r7968's H_SIGMA, the four from r7966's live_operator.json
STEP = dict(SUM=0.01, H0=2.0, OM=0.015, WB=0.0008, NS=0.02)
WIDE_SUM = 0.02                     #: the one-sided second estimate at twice the Sigma step
HALF_H0 = 1.0                       #: the second H0 estimate at half the step
COMP = ('H0', 'OM', 'WB', 'NS')
PARS = ('SUM',) + COMP
PRETTY = dict(SUM='Sigma', H0='H0', OM='Om', WB='wb', NS='ns')
RANGES = (('the damping tail', 1500.0, 1e9), ('the acoustic peaks', 400.0, 1500.0))

_FAILS, _RAN, _SOLVES = [], [], [0]


def g(label, ok, extra=''):
    _RAN.append(label)
    if not ok:
        _FAILS.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + (('  -- ' + extra) if extra else ''),
          flush=True)


def camb_lensed(mnu, h0, om, wb, ns, tau):
    """ONE CAMB solve, the lensed scalar spectrum -- r7960's own camb_both, lensed half only"""
    import camb
    om_m = float(om) * (float(h0) / 100.0) ** 2
    p = REFD._params(mnu, h0, om_m, wb, ns, tau, 0.0)
    p = REFD._params(mnu, h0, om_m, wb, ns, tau, p.omnuh2)
    r = camb.get_results(p)
    _SOLVES[0] += 1
    return r.get_cmb_power_spectra(p, CMB_unit='muK', spectra=['lensed_scalar'])['lensed_scalar']


def binned(c):
    ls = np.arange(c.shape[0], dtype=float)
    return np.asarray(SC.bin_three(ls, c[:, 0], c[:, 3], c[:, 1]), float)


def solve_at(**over):
    """the binned lensed spectrum at the point, with named parameters overridden"""
    q = dict(X0)
    q.update(over)
    return binned(camb_lensed(q['SUM'], q['H0'], q['OM'], q['WB'], q['NS'], q['TAU']))


def proj_out(W, v, u):
    """r7946's own amplitude projection, in the whitened block"""
    x, y = W @ np.asarray(v, float), W @ np.asarray(u, float)
    return x - y * float(x @ y / (y @ y))


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    mod = M3.Model3('lcdm')
    rec = dict(revision='r7969', node='cc66', item=2, point=dict(X0), steps=dict(STEP),
               wide_sum_step=WIDE_SUM, half_h0_step=HALF_H0,
               conventions=dict(solve='ref555_deg._params + lensed_scalar, CMB_unit muK',
                                amplitude='own profiled amplitude on the whole mask',
                                response='amplitude-matched central difference',
                                projection="r7946 proj_out against the whitened base spectrum",
                                residual='least squares onto the four compensator directions'))

    print('\n  the point (this seat`s own, r7923`s Sigma = 0.06 profile minimum):')
    print('    ' + ',  '.join('%s %.9f' % (k, X0[k]) for k in ('SUM', 'H0', 'OM', 'WB', 'NS', 'TAU')))

    # -- the base solve, the mask and the three blocks ------------------------------------------
    base = solve_at()
    keep = np.asarray(mod.ok, bool) & np.isfinite(base)
    lo = np.asarray(SC.BIN_LO, float)
    blk = np.concatenate([np.zeros(SC.NTT), np.ones(SC.NTE), 2 * np.ones(SC.NEE)])
    F555 = SC.fisher_for(keep)
    DAT = np.asarray(SC.X_DATA, float)[keep]

    def amp_of(full):
        v = np.asarray(full, float)[keep]
        return float((v @ (F555 @ DAT)) / (v @ (F555 @ v)))

    print('\n  Ⓦ  THE THREE BLOCKS, EACH WHITENED BY ITS OWN CHOLESKY FACTOR')
    print('  ' + '-' * 102)
    masks, Wm = {}, {}
    spec = list(RANGES) + [('the whole mask', None, None)]
    for nm, l0, l1 in spec:
        m = keep.copy() if l0 is None else (keep & (blk == 0) & (lo >= l0) & (lo < l1))
        masks[nm] = m
        try:
            Wm[nm] = np.asarray(CP.whiten(SC.fisher_for(m)), float)
        except Exception as exc:                                       # pragma: no cover
            Wm[nm] = None
            print('    %-20s UNMEASURABLE: %s' % (nm, exc))
            continue
        idx = np.where(m)[0]
        rec.setdefault('blocks', {})[nm] = dict(
            bins=int(m.sum()), ell_lo=float(lo[idx].min()), ell_hi=float(lo[idx].max()),
            per_block=[int((m & (blk == b)).sum()) for b in (0, 1, 2)])
        print('    %-20s %4d bin(s), ell %6.0f to %6.0f, TT/TE/EE %s'
              % (nm, m.sum(), lo[idx].min(), lo[idx].max(),
                 '/'.join(str(int((m & (blk == b)).sum())) for b in (0, 1, 2))))

    # -- the five responses, amplitude-matched central differences ------------------------------
    print('\n  Ⓢ  THE FIVE RESPONSES, EACH SOLVE AT ITS OWN PROFILED AMPLITUDE')
    print('  ' + '-' * 102)
    a0 = amp_of(base)
    model = a0 * base
    print('    the base`s profiled amplitude: %.9f' % a0)

    def response(par, h):
        hi = solve_at(**{par: X0[par] + h})
        lo_ = solve_at(**{par: X0[par] - h})
        return (amp_of(hi) * hi - amp_of(lo_) * lo_) / (2.0 * h)

    resp = {}
    for p in PARS:
        resp[p] = response(p, STEP[p])
        print('    %-6s step %-9.4g  rms of the amplitude-matched difference %.6e'
              % (PRETTY[p], STEP[p], float(np.sqrt(np.nanmean(resp[p][keep] ** 2)))))
    hi2 = solve_at(SUM=X0['SUM'] + WIDE_SUM)
    resp_wide = (amp_of(hi2) * hi2 - a0 * base) / WIDE_SUM
    resp_h0_half = response('H0', HALF_H0)
    rec['camb_solves'] = _SOLVES[0]
    print('    CAMB solves taken: %d (registered bound: fourteen)' % _SOLVES[0])

    # -- the geometry, block by block -----------------------------------------------------------
    print('\n  Ⓖ  Sigma AGAINST THE SPAN OF THE FOUR COMPENSATORS, BLOCK BY BLOCK')
    print('  ' + '-' * 102)
    rows = {}

    def geometry(nm, sig_vec):
        m, W = masks[nm], Wm[nm]
        if W is None:
            return None
        raw = W @ np.asarray(sig_vec, float)[m]
        u = proj_out(W, np.asarray(sig_vec, float)[m], model[m])
        B = np.column_stack([proj_out(W, resp[p][m], model[m]) for p in COMP])
        coef, _, rank, sv = np.linalg.lstsq(B, u, rcond=None)
        res = u - B @ coef
        nu = float(np.linalg.norm(u))
        cond = float(sv.max() / sv.min()) if sv.size and sv.min() > 0 else float('inf')
        cos = {}
        for j, p in enumerate(COMP):
            bj = B[:, j]
            cos[p] = float(u @ bj / np.sqrt((u @ u) * (bj @ bj)))
        return dict(norm_raw=float(np.linalg.norm(raw)), norm_projected=nu,
                    projection_ratio=nu / float(np.linalg.norm(raw)),
                    residual_norm=float(np.linalg.norm(res)),
                    residual_fraction=float(np.linalg.norm(res)) / nu if nu else None,
                    cosines=cos, gram_condition=cond, span_rank=int(rank),
                    coefficients={p: float(coef[j]) for j, p in enumerate(COMP)})

    print('    %-20s %10s %10s %12s   %s' % ('block', 'norm', 'residual', 'residual/norm',
                                             'cosines Sigma with H0 / Om / wb / ns'))
    for nm, _, _ in spec:
        r = geometry(nm, resp['SUM'])
        if r is None:
            continue
        rows[nm] = r
        print('    %-20s %10.4e %10.4e %12.6f   %s'
              % (nm, r['norm_projected'], r['residual_norm'], r['residual_fraction'],
                 ' / '.join('%+0.4f' % r['cosines'][p] for p in COMP)))
        print('      the amplitude projection keeps %.6f of the raw whitened norm; the Gram`s '
              'condition number is %.3e at rank %d'
              % (r['projection_ratio'], r['gram_condition'], r['span_rank']))
    rec['rows'] = rows

    wide = {nm: geometry(nm, resp_wide) for nm, _, _ in spec if Wm.get(nm) is not None}
    rec['rows_wide_sum_step'] = wide
    half = {}
    for nm, _, _ in spec:
        if Wm.get(nm) is None:
            continue
        m, W = masks[nm], Wm[nm]
        u = proj_out(W, resp['SUM'][m], model[m])
        bj = proj_out(W, resp_h0_half[m], model[m])
        half[nm] = float(u @ bj / np.sqrt((u @ u) * (bj @ bj)))
    rec['cos_sigma_h0_half_step'] = half

    WHOLE, TAIL, PEAK = 'the whole mask', RANGES[0][0], RANGES[1][0]

    # -- Ⓐ⓵ ------------------------------------------------------------------------------------
    print('\n  Ⓥ  THE REGISTERED READS')
    print('  ' + '-' * 102)
    finite_nonzero = True
    for nm, _, _ in spec:
        if Wm.get(nm) is None:
            finite_nonzero = False
            continue
        m, W = masks[nm], Wm[nm]
        for p in PARS:
            v = proj_out(W, resp[p][m], model[m])
            if not np.all(np.isfinite(v)) or float(np.linalg.norm(v)) <= 0:
                finite_nonzero = False
    bites = all(0.0 < rows[nm]['projection_ratio'] < 1.0 for nm in rows)
    g('Ⓐ⓵ all five responses are finite and nonzero on all three blocks, and the amplitude '
      'projection strictly reduces Sigma`s whitened norm on each',
      finite_nonzero and bites and len(rows) == 3,
      'keeps ' + ', '.join('%s %.6f' % (nm, rows[nm]['projection_ratio']) for nm in rows))

    # -- Ⓐ⓶ ------------------------------------------------------------------------------------
    rf_whole = rows[WHOLE]['residual_fraction']
    g('Ⓐ⓶ the four compensators absorb most of Sigma on the whole mask: the residual fraction is '
      'below `0.5`', rf_whole < 0.5, 'residual/norm = %.6f' % rf_whole)

    # -- Ⓐ⓷ ------------------------------------------------------------------------------------
    cw = rows[WHOLE]['cosines']
    biggest = max(COMP, key=lambda p: abs(cw[p]))
    g('Ⓐ⓷ `H0` is Sigma`s largest single cosine on the whole mask in absolute value',
      biggest == 'H0',
      'largest is %s at %+0.6f; ' % (PRETTY[biggest], cw[biggest])
      + ', '.join('%s %+0.6f' % (PRETTY[p], cw[p]) for p in COMP))

    # -- Ⓐ⓸ ------------------------------------------------------------------------------------
    rf_t, rf_p = rows[TAIL]['residual_fraction'], rows[PEAK]['residual_fraction']
    g('Ⓐ⓸ the tail is where Sigma is least absorbed: the residual fraction on the damping tail '
      'exceeds the one on the acoustic peaks', rf_t > rf_p,
      'tail %.6f against peaks %.6f' % (rf_t, rf_p))

    # -- Ⓐ⓹ ------------------------------------------------------------------------------------
    rf_tw = wide[TAIL]['residual_fraction']
    move = abs(rf_tw / rf_t - 1.0) if rf_t else float('nan')
    dcos = abs(half[WHOLE] - cw['H0'])
    rec['step_stability'] = dict(tail_residual_fraction_central=rf_t,
                                 tail_residual_fraction_wide=rf_tw, relative_move=move,
                                 cos_sigma_h0_step_2=cw['H0'], cos_sigma_h0_step_1=half[WHOLE],
                                 cos_absolute_move=dcos)
    g('Ⓐ⓹ the reading is not an artefact of one difference: the tail`s residual fraction moves by '
      'less than `0.25` relative between the central difference at `h = 0.01` and the one-sided '
      'estimate at `h = 0.02`, and `cos(Sigma, H0)` on the whole mask by less than `0.05` absolute '
      'between `H0`s step `2.0` and its step `1.0`', move < 0.25 and dcos < 0.05,
      'residual fraction %.6f -> %.6f (%.4f relative); cosine %+0.6f -> %+0.6f (%.4f absolute)'
      % (rf_t, rf_tw, move, cw['H0'], half[WHOLE], dcos))

    # -- what is banked for 60 ------------------------------------------------------------------
    print('\n  Ⓑ  WHAT IS BANKED FOR `60`, PER BLOCK')
    print('  ' + '-' * 102)
    for nm in rows:
        r = rows[nm]
        print('    %s: norm %.6e, residual %.6e (%.6f of the norm), cosines %s'
              % (nm, r['norm_projected'], r['residual_norm'], r['residual_fraction'],
                 ', '.join('%s %+0.6f' % (PRETTY[p], r['cosines'][p]) for p in COMP)))
    print('\n    the compensators` own pairwise cosines, for the same reason 60 asks for Sigma`s:')
    pair = {}
    for nm in rows:
        m, W = masks[nm], Wm[nm]
        d = {}
        for i, p in enumerate(COMP):
            for q in COMP[i + 1:]:
                a = proj_out(W, resp[p][m], model[m])
                b = proj_out(W, resp[q][m], model[m])
                d['%s|%s' % (p, q)] = float(a @ b / np.sqrt((a @ a) * (b @ b)))
        pair[nm] = d
        print('      %-20s %s' % (nm, ', '.join('%s-%s %+0.4f'
                                                % (PRETTY[k.split('|')[0]],
                                                   PRETTY[k.split('|')[1]], v)
                                                for k, v in d.items())))
    rec['compensator_pairwise_cosines'] = pair

    rec['arms_run'] = len(_RAN)
    rec['arms_failed'] = list(_FAILS)
    rec['seconds'] = round(time.time() - t0, 1)
    with open(OUT, 'w') as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print('\n  %d arm(s) run, %d failed; %d CAMB solve(s) in %.1f s' % (len(_RAN), len(_FAILS),
                                                                        _SOLVES[0], rec['seconds']))
    print('  written: %s' % os.path.basename(OUT))
    print('\n  VERDICT: ' + ('ALL REGISTERED READS HOLD' if not _FAILS
                             else 'REGISTERED READS THAT DO NOT HOLD: ' + '; '.join(_FAILS)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
