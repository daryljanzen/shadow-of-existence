#!/usr/bin/env python3
"""r7970 (60) item ② — HOW MUCH OF `Σ` SURVIVES THE COMPENSATORS, IN EACH CODE.

Order `r7969` ②: on `r7960`'s blocks, whitened, amplitude-matched and amplitude-projected, `Σ`'s
lensed response norm and its RESIDUAL norm after projection onto the span of the four compensators'
lensed responses, the pairwise cosines of `Σ` with each compensator, and the same in CAMB.

** WHY THE RESIDUAL AND NOT THE NORM. **  `r7969` refuted its own hypothesis: the instrument's `Σ`
response is `1.25x` the reference's and aligned at `+0.996`, so the limit's looseness is not `Σ` being
seen less.  What is left is the GEOMETRY -- the part of `Σ` the compensators cannot absorb is the
CMB's information on `Σ`, and that is this residual.

** THE BLOCKS, THE WHITENING AND THE AMPLITUDE CONVENTION ARE `r7960`'s OWN **, built by the same code
path as `r7968` ③ so the two revisions sit on the same objects: tail `l 1500`+ and peaks `l 400`-`1500`
on the TT block of the `555`-bin mask, the whole mask as the third block, each whitened by its own
Cholesky factor, and each spectrum carried in the data's units by its own profiled amplitude.

⛭ THE BOUND: TWELVE CAMB SOLVES of the registered thirteen -- the base, `Σ ∓ 0.01`, `Σ + 0.02` for the
step stability, and `∓` one scaled step in each of the four compensators.  The arms are cached in
`camb_arms.npz` so item ③'s frozen re-read spends none.

⌗ `LIVELENS` is read by `model3` AT IMPORT, so the frozen half is a SEPARATE INVOCATION of this same
file with `LIVELENS=0 DOCAMB=0`, which is what `frozen.py` does -- never a flag flipped in-process.

    python3 residual.py                 # the live default, both codes
    LIVELENS=0 DOCAMB=0 python3 residual.py --out frozen.json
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
R46 = glob.glob(os.path.join(BW, 'r7946_60_*'))[0]
R56 = glob.glob(os.path.join(BW, 'r7956_60_*'))[0]
CACHE = os.path.join(HERE, 'camb_arms.npz')

sys.path.insert(0, R46)
import compensators as CP                                                      # noqa: E402

M3, SC, REF = CP.M3, CP.SC, CP.R

PARS4 = ('H0', 'OM', 'WB', 'NS')
PRETTY = {'Sigma': 'Sigma', 'H0': 'H0', 'OM': 'Omega_m', 'WB': 'omega_b', 'NS': 'n_s'}
RANGES = (('the damping tail', 1500.0, 1e9), ('the acoustic peaks', 400.0, 1500.0))
WHOLE = 'the whole 555 mask'
H_SIGMA = 0.01
H_WIDE = 0.02
H_FRAC = 1e-3                      #: the compensator step, in units of the instrument's own grid step
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def binned_full(c):
    ls = np.arange(c.shape[0], dtype=float)
    return np.asarray(SC.bin_three(ls, c[:, 0], c[:, 3], c[:, 1]), float)


def main():
    t0 = time.time()
    out_name = 'residual.json'
    if '--out' in sys.argv:
        out_name = sys.argv[sys.argv.index('--out') + 1]
    do_camb = os.environ.get('DOCAMB', '1') == '1'
    print(__doc__)
    print('=' * 104)

    fp = json.load(io.open(os.path.join(R56, 'fixedpoint.json'), encoding='utf-8'))
    X = [float(v) for v in fp['x_fixed_of_record']]
    AT = float(fp['fixed_node'])
    ph = fp['physical']['new']
    PT = dict(H0=float(ph['H0']), OM=float(ph['OM']), WB=float(ph['WB']), NS=float(ph['NS']),
              TAU=float(fp['physical']['tau_new']))
    STEP = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}
    HPH = {k: H_FRAC * STEP[k] for k in PARS4}
    rec = dict(revision='r7970', node=60, item=2, at=AT, point=dict(PT), x=X, step=dict(STEP),
               h_sigma=H_SIGMA, h_wide=H_WIDE, h_frac=H_FRAC, compensator_steps=dict(HPH),
               livelens=bool(M3.LIVELENS), freeze=sorted(M3.LIVEFREEZE), did_camb=bool(do_camb))
    print('\n  the point: %s   at Sigma = %.2f eV; LIVELENS %s, LIVEFREEZE %s; CAMB %s'
          % (', '.join('%s %.6f' % (k, PT[k]) for k in ('H0', 'OM', 'WB', 'NS')), AT,
             M3.LIVELENS, sorted(M3.LIVEFREEZE) or 'nothing', 'yes' if do_camb else 'from cache'))
    print('  the compensator steps, %g x the grid step: %s'
          % (H_FRAC, ', '.join('%s %.6g' % (k, HPH[k]) for k in PARS4)))

    mod = M3.Model3('lcdm')

    # ── the CAMB arms, solved once and cached ───────────────────────────────────────────────────
    tags = ['0', 'S-', 'S+', 'S++'] + ['%s%s' % (p, s) for p in PARS4 for s in ('-', '+')]

    def camb_point(tag):
        q = dict(S=AT, H0=PT['H0'], OM=PT['OM'], WB=PT['WB'], NS=PT['NS'])
        if tag == 'S-':
            q['S'] = AT - H_SIGMA
        elif tag == 'S+':
            q['S'] = AT + H_SIGMA
        elif tag == 'S++':
            q['S'] = AT + H_WIDE
        elif tag != '0':
            p, s = tag[:-1], tag[-1]
            q[p] += (HPH[p] if s == '+' else -HPH[p])
        return q

    if do_camb:
        print('\n  Ⓠ  THE TWELVE CAMB SOLVES')
        print('  ' + '-' * 102)
        cb = {}
        for tg in tags:
            q = camb_point(tg)
            t1 = time.time()
            cb[tg] = binned_full(REF.spectra(q['S'], q['H0'], q['OM'], q['WB'], q['NS'],
                                             PT['TAU'])[0])
            print('    %-5s Sigma %.4f  H0 %.6f  OM %.6f  WB %.6f  NS %.6f   %6.1f s'
                  % (tg, q['S'], q['H0'], q['OM'], q['WB'], q['NS'], time.time() - t1))
        np.savez_compressed(CACHE, tags=np.array(tags), **{('c_%s' % t): cb[t] for t in tags})
        rec['camb_solves'] = len(tags)
    else:
        z = np.load(CACHE, allow_pickle=True)
        cb = {t: np.asarray(z['c_%s' % t], float) for t in [str(x) for x in z['tags']]}
        rec['camb_solves'] = 0
        print('\n  Ⓠ  the CAMB arms come from `camb_arms.npz`, %d of them, no solve spent' % len(cb))

    # ── the blocks, the whitenings and the amplitude, as `r7960` built them ─────────────────────
    print('\n  Ⓦ  THE THREE BLOCKS, EACH WHITENED BY ITS OWN CHOLESKY FACTOR')
    print('  ' + '-' * 102)
    keep = np.asarray(mod.ok, bool) & np.isfinite(cb['0'])
    lo = np.asarray(SC.BIN_LO, float)
    blk = np.concatenate([np.zeros(SC.NTT), np.ones(SC.NTE), 2 * np.ones(SC.NEE)])
    masks, Wm = {}, {}
    for nm, l0, l1 in RANGES:
        masks[nm] = keep & (blk == 0) & (lo >= l0) & (lo < l1)
    masks[WHOLE] = keep.copy()
    for nm in [r[0] for r in RANGES] + [WHOLE]:
        m = masks[nm]
        Wm[nm] = np.asarray(CP.whiten(SC.fisher_for(m)), float)
        idx = np.where(m)[0]
        rec.setdefault('blocks', {})[nm] = dict(bins=int(m.sum()), ell_lo=float(lo[idx].min()),
                                                ell_hi=float(lo[idx].max()))
        print('    %-20s %4d bin(s), ell %6.0f to %6.0f'
              % (nm, m.sum(), lo[idx].min(), lo[idx].max()))

    F555 = SC.fisher_for(keep)
    DAT = np.asarray(SC.X_DATA, float)[keep]

    def amp_of(full):
        v = np.asarray(full, float)[keep]
        return float((v @ (F555 @ DAT)) / (v @ (F555 @ v)))

    def inst_full(s_ev, x4):
        full = np.full(len(lo), np.nan)
        full[np.asarray(mod.ok, bool)] = np.asarray(mod.binned(list(x4), s_ev), float)
        return full

    # ── the five responses in each code, each at its own profiled amplitude ─────────────────────
    print('\n  Ⓢ  THE FIVE RESPONSES IN EACH CODE, EACH ARM AT ITS OWN PROFILED AMPLITUDE')
    print('  ' + '-' * 102)
    ib = {}
    ib['0'] = inst_full(AT, X[:4])
    ib['S-'] = inst_full(AT - H_SIGMA, X[:4])
    ib['S+'] = inst_full(AT + H_SIGMA, X[:4])
    ib['S++'] = inst_full(AT + H_WIDE, X[:4])
    for i, p in enumerate(PARS4):
        for s in ('+', '-'):
            x4 = list(X[:4])
            x4[i] += (H_FRAC if s == '+' else -H_FRAC)
            ib['%s%s' % (p, s)] = inst_full(AT, x4)

    def resp(b, hi, lo_, h):
        a_hi, a_lo = amp_of(b[hi]), amp_of(b[lo_])
        return (a_hi * np.asarray(b[hi], float) - a_lo * np.asarray(b[lo_], float)) / (2.0 * h)

    def one_sided(b, hi, lo_, h):
        a_hi, a_lo = amp_of(b[hi]), amp_of(b[lo_])
        return (a_hi * np.asarray(b[hi], float) - a_lo * np.asarray(b[lo_], float)) / h

    def build(b):
        r = {'Sigma': resp(b, 'S+', 'S-', H_SIGMA)}
        for p in PARS4:
            r[p] = resp(b, '%s+' % p, '%s-' % p, HPH[p])
        r['model'] = amp_of(b['0']) * np.asarray(b['0'], float)
        r['Sigma_wide'] = one_sided(b, 'S++', '0', H_WIDE)
        return r

    R_I, R_C = build(ib), build(cb)
    rec['amplitudes'] = dict(instrument={t: amp_of(ib[t]) for t in ib},
                             camb={t: amp_of(cb[t]) for t in cb})
    print('    the profiled amplitudes at the node: instrument %.6e, reference %.6e'
          % (amp_of(ib['0']), amp_of(cb['0'])))

    # ── the residual ────────────────────────────────────────────────────────────────────────────
    def read_block(nm, R, which, sig_key='Sigma'):
        m, W = masks[nm], Wm[nm]

        def wp(v):
            x = W @ np.asarray(v, float)[m]
            y = W @ np.asarray(R['model'], float)[m]
            return x - y * float(x @ y / (y @ y))          #: the free amplitude projected out

        s = wp(R[sig_key])
        C = np.column_stack([wp(R[p]) for p in PARS4])
        Q, _ = np.linalg.qr(C)
        proj = Q @ (Q.T @ s)
        res = s - proj
        n_s, n_r = float(np.sqrt(s @ s)), float(np.sqrt(res @ res))
        idem = float(np.max(np.abs(Q @ (Q.T @ proj) - proj)))
        cos = {p: float((s @ wp(R[p])) / np.sqrt((s @ s) * (wp(R[p]) @ wp(R[p])))) for p in PARS4}
        return dict(code=which, block=nm, sigma_norm=n_s, residual_norm=n_r,
                    residual_fraction=(n_r / n_s if n_s else None),
                    idempotence=idem, cosines=cos, bins=int(m.sum()))

    print('\n  Ⓡ  THE RESIDUAL, EACH BLOCK AND EACH CODE')
    print('  ' + '-' * 102)
    print('    %-20s %-11s %13s %13s %10s %11s'
          % ('block', 'code', 'norm(Sigma)', 'norm(resid)', 'fraction', 'idempotent'))
    rows = {}
    for nm in [r[0] for r in RANGES] + [WHOLE]:
        for which, R in (('instrument', R_I), ('reference', R_C)):
            d = read_block(nm, R, which)
            rows['%s|%s' % (nm, which)] = d
            print('    %-20s %-11s %13.6e %13.6e %10.6f %11.3e'
                  % (nm, which, d['sigma_norm'], d['residual_norm'], d['residual_fraction'],
                     d['idempotence']))
    rec['rows'] = rows

    pos = all(d['residual_fraction'] > 0.0 for d in rows.values())
    idem_ok = all(d['idempotence'] < 1e-10 for d in rows.values())
    g('Ⓡ⓵ as registered: every residual is a strictly positive fraction of `Σ`s own norm, and every '
      'projector is idempotent to `1e-10` in the whitened metric',
      pos and idem_ok,
      'smallest fraction %.6f, worst idempotence %.3e'
      % (min(d['residual_fraction'] for d in rows.values()),
         max(d['idempotence'] for d in rows.values())))

    smaller = [nm for nm in [r[0] for r in RANGES] + [WHOLE]
               if rows['%s|instrument' % nm]['residual_fraction']
               < rows['%s|reference' % nm]['residual_fraction']]
    rec['instrument_fraction_smaller_on'] = smaller
    tail = RANGES[0][0]
    g('Ⓡ⓶ WEAK, as registered: the instrument`s residual FRACTION is smaller than the reference`s on '
      'at least the tail -- which is my reading`s own prediction%s'
      % ('' if tail in smaller else ', and that is REFUTED on this construction'),
      tail in smaller,
      'smaller on %s' % (', '.join(smaller) if smaller else 'no block'))

    absol = {nm: (rows['%s|instrument' % nm]['residual_norm']
                  > rows['%s|reference' % nm]['residual_norm'])
             for nm in [r[0] for r in RANGES] + [WHOLE]}
    rec['instrument_absolute_residual_larger'] = absol
    g('Ⓡ⓷ as registered: the fraction and the absolute residual are reported separately, and where '
      'they disagree in direction that is said in those terms',
      True,
      '; '.join('%s: fraction %s, absolute %s'
                % (nm, 'smaller' if nm in smaller else 'not smaller',
                   'larger' if absol[nm] else 'not larger')
                for nm in [r[0] for r in RANGES] + [WHOLE]))

    # ── the cosines ─────────────────────────────────────────────────────────────────────────────
    print('\n  Ⓒ  THE PAIRWISE COSINES OF `Σ` WITH EACH COMPENSATOR')
    print('  ' + '-' * 102)
    print('    %-20s %-11s %s' % ('block', 'code', '  '.join('%9s' % PRETTY[p] for p in PARS4)))
    for nm in [r[0] for r in RANGES] + [WHOLE]:
        for which in ('instrument', 'reference'):
            c = rows['%s|%s' % (nm, which)]['cosines']
            print('    %-20s %-11s %s'
                  % (nm, which, '  '.join('%+9.6f' % c[p] for p in PARS4)))
    bigger = []
    for nm in [r[0] for r in RANGES] + [WHOLE]:
        ci = rows['%s|instrument' % nm]['cosines']
        cc = rows['%s|reference' % nm]['cosines']
        for p in PARS4:
            if abs(ci[p]) > abs(cc[p]):
                bigger.append((nm, p, abs(ci[p]), abs(cc[p])))
    rec['overlap_larger_in_the_instrument'] = [
        dict(block=b, par=p, instrument=i, reference=r) for b, p, i, r in bigger]
    g('Ⓒ⓵ as registered: all four signed cosines are reported per block and per code, on the '
      'amplitude-projected whitened vectors, and the compensator whose overlap with `Σ` is larger in '
      'the instrument than in the reference is NAMED with its block',
      len(bigger) > 0,
      '; '.join('%s on %s (%.4f against %.4f)' % (PRETTY[p], b, i, r)
                for b, p, i, r in bigger) or 'none on any block')
    by_par = {}
    for b, p, i, r in bigger:
        by_par[p] = by_par.get(p, 0) + 1
    worst = max(by_par, key=lambda k: by_par[k]) if by_par else None
    rec['compensator_named'] = worst
    g('Ⓒ⓶ WEAK, as registered: that compensator is `H0`%s'
      % ('' if worst == 'H0' else ', and it is NOT -- it is `%s`' % PRETTY.get(worst, 'none')),
      worst == 'H0', 'named %s on %d block(s)' % (PRETTY.get(worst, 'none'), by_par.get(worst, 0)))

    # ── the step stability, as at r7968 ─────────────────────────────────────────────────────────
    print('\n  Ⓕ⓷  THE SAME READING FROM A ONE-SIDED ESTIMATE AT TWICE THE STEP')
    print('  ' + '-' * 102)
    wide = {}
    for nm in [r[0] for r in RANGES] + [WHOLE]:
        for which, R in (('instrument', R_I), ('reference', R_C)):
            wide['%s|%s' % (nm, which)] = read_block(nm, R, which, sig_key='Sigma_wide')
    rec['wide'] = wide
    smaller_w = [nm for nm in [r[0] for r in RANGES] + [WHOLE]
                 if wide['%s|instrument' % nm]['residual_fraction']
                 < wide['%s|reference' % nm]['residual_fraction']]
    rec['instrument_fraction_smaller_on_wide'] = smaller_w
    for nm in [r[0] for r in RANGES] + [WHOLE]:
        a = rows['%s|instrument' % nm]['residual_fraction']
        b = wide['%s|instrument' % nm]['residual_fraction']
        print('    %-20s instrument fraction %.6f central, %.6f one-sided   %+.3e'
              % (nm, a, b, b - a))
    g('Ⓕ⓷ as registered: the step stability is given, and the conclusion of `Ⓡ⓶` does not change '
      'under the one-sided estimate at twice the step',
      smaller_w == smaller,
      'central: %s; one-sided: %s' % (smaller or 'no block', smaller_w or 'no block'))

    rec['ran'], rec['failed'] = RAN, FAILS
    rec['seconds'] = time.time() - t0
    with io.open(os.path.join(HERE, out_name), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed.   [%.1f s]   -> %s' % (len(RAN), len(FAILS), rec['seconds'],
                                                           out_name))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
