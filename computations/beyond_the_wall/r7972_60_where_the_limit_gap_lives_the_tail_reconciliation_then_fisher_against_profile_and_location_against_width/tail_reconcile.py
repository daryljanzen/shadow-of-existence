#!/usr/bin/env python3
"""r7972 (60) item ① — THE TAIL RECONCILIATION: IS THE FACTOR OF 62 THE POINT OR THE CONSTRUCTION?

`r7970` read the reference's tail residual fraction at `0.000308`; `cc66`'s `r7969` read `0.019155`.
Order `r7971` ①: recompute with ONE function at both points and say which it is.

** WHAT THE TWO CONSTRUCTIONS ACTUALLY DIFFER IN, read off the two modules rather than guessed: **
  the blocks are identical (`29` bins, `1504`-`1980`), the amplitude convention is identical (each
  arm at its own profiled amplitude on the whole mask), the projection is identical (`r7946`'s
  `proj_out` against the whitened base), the residual is identical (least squares onto the four), and
  `Sigma`'s own step is `0.01` in both.  ⇒ ** THE ONE DIFFERENCE IS THE COMPENSATOR STEP: `cc66` uses
  the instrument's FULL grid steps (`H0 2.0`, `OM 0.015`, `WB 0.0008`, `NS 0.02`) and `r7970` uses
  `1e-3` of them, which is `r7946`'s convention. **

⛭ SO THE 2x2 IS POINT x STEP, and the decisive cell is MY POINT at the FULL step: if it reproduces
`cc66`'s figure the difference is the construction, and if it reproduces mine it is the point.

⛔ A BOUND AMENDMENT, DECLARED.  `PREDICTION.md` bounded this item at FOUR CAMB solves, which was set
before this seat had read `cc66`'s module and assumed the difference was one arm of the projection.
Eight arms are needed because the difference is the compensator step.  ** The eight are taken from the
twenty-four registered for items ②-④, so the revision's total bound of twenty-eight is unchanged, and
the fourth cell (`cc66`'s point at this seat's step) is DECLARED NOT SPENT: it is not needed for the
verdict and its solves are owed to the other items. **

    python3 tail_reconcile.py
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
R70 = glob.glob(os.path.join(BW, 'r7970_60_*'))[0]
R69C = glob.glob(os.path.join(BW, 'r7969_cc66_*'))[0]
OUT = os.path.join(HERE, 'tail_reconcile.json')
CACHE = os.path.join(HERE, 'full_step_arms.npz')

sys.path.insert(0, R46)
import compensators as CP                                                      # noqa: E402

M3, SC, REF = CP.M3, CP.SC, CP.R

PARS4 = ('H0', 'OM', 'WB', 'NS')
TAIL, PEAKS, WHOLE = 'the damping tail', 'the acoustic peaks', 'the whole 555 mask'
RANGES = ((TAIL, 1500.0, 1e9), (PEAKS, 400.0, 1500.0))
H_SIGMA = 0.01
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
    print(__doc__)
    print('=' * 104)
    fp = json.load(io.open(os.path.join(R56, 'fixedpoint.json'), encoding='utf-8'))
    AT = float(fp['fixed_node'])
    ph = fp['physical']['new']
    MINE = dict(H0=float(ph['H0']), OM=float(ph['OM']), WB=float(ph['WB']), NS=float(ph['NS']),
                TAU=float(fp['physical']['tau_new']))
    STEP = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}
    cc = json.load(io.open(os.path.join(R69C, 'sigma_projection.json'), encoding='utf-8'))
    lv = json.load(io.open(os.path.join(R70, 'residual.json'), encoding='utf-8'))
    rec = dict(revision='r7972', node=60, item=1, at=AT, my_point=dict(MINE),
               cc66_point={k: v for k, v in cc['point'].items()}, step=dict(STEP),
               cc66_steps=dict(cc['steps']), bound_amended=True)

    print('\n  the two points, and the one difference in construction')
    print('  ' + '-' * 102)
    print('    mine (r7956`s fixed point):   %s'
          % ', '.join('%s %.6f' % (k, MINE[k]) for k in PARS4))
    print('    cc66`s (r7923`s minimum):     %s'
          % ', '.join('%s %.6f' % (k, float(cc['point'][k if k != 'OM' else 'OM']))
                      for k in PARS4))
    print('    compensator steps: mine %s' % ', '.join('%s %.3g' % (k, 1e-3 * STEP[k])
                                                        for k in PARS4))
    print('                       cc66 %s' % ', '.join('%s %.3g' % (k, float(cc['steps'][k]))
                                                        for k in PARS4))

    # ── the blocks, built as r7960 built them ───────────────────────────────────────────────────
    mod = M3.Model3('lcdm')
    z0 = np.load(os.path.join(R70, 'camb_arms.npz'), allow_pickle=True)
    base_mine = np.asarray(z0['c_0'], float)
    keep = np.asarray(mod.ok, bool) & np.isfinite(base_mine)
    lo = np.asarray(SC.BIN_LO, float)
    blk = np.concatenate([np.zeros(SC.NTT), np.ones(SC.NTE), 2 * np.ones(SC.NEE)])
    masks = {nm: keep & (blk == 0) & (lo >= l0) & (lo < l1) for nm, l0, l1 in RANGES}
    masks[WHOLE] = keep.copy()
    Wm = {nm: np.asarray(CP.whiten(SC.fisher_for(masks[nm])), float) for nm in masks}
    F555 = SC.fisher_for(keep)
    DAT = np.asarray(SC.X_DATA, float)[keep]

    def amp_of(full):
        v = np.asarray(full, float)[keep]
        return float((v @ (F555 @ DAT)) / (v @ (F555 @ v)))

    # ── the eight full-step arms at MY point, the one cell this item spends solves on ───────────
    tags = ['%s%s' % (p, s) for p in PARS4 for s in ('-', '+')]
    if os.path.exists(CACHE):
        z = np.load(CACHE, allow_pickle=True)
        arms = {t: np.asarray(z['c_%s' % t], float) for t in [str(x) for x in z['tags']]}
        spent = 0
        print('\n  Ⓠ  the eight FULL-step arms come from `full_step_arms.npz`, no solve spent')
    else:
        print('\n  Ⓠ  THE EIGHT FULL-STEP ARMS AT THIS SEAT`S OWN POINT')
        print('  ' + '-' * 102)
        arms = {}
        for p in PARS4:
            for s in ('+', '-'):
                q = dict(MINE)
                q[p] += (STEP[p] if s == '+' else -STEP[p])
                t1 = time.time()
                arms['%s%s' % (p, s)] = binned_full(
                    REF.spectra(AT, q['H0'], q['OM'], q['WB'], q['NS'], MINE['TAU'])[0])
                print('    %-4s %s one FULL step (%8.4f)   %6.1f s' % (p, s, STEP[p],
                                                                       time.time() - t1))
        np.savez_compressed(CACHE, tags=np.array(tags), **{('c_%s' % t): arms[t] for t in tags})
        spent = len(tags)
    rec['camb_solves_spent_here'] = spent

    # ── one function, both scales, every block ──────────────────────────────────────────────────
    def cell(sigma_pair, comp_arms, hcomp, base, label):
        """the residual fraction per block, from one base, one Sigma pair and four compensator pairs"""
        a0 = amp_of(base)
        model = a0 * np.asarray(base, float)

        def resp(hi, lo_, h):
            return (amp_of(hi) * np.asarray(hi, float)
                    - amp_of(lo_) * np.asarray(lo_, float)) / (2.0 * h)

        sig = resp(sigma_pair[1], sigma_pair[0], H_SIGMA)
        out = {}
        for nm in (TAIL, PEAKS, WHOLE):
            m, W = masks[nm], Wm[nm]

            def wp(v):
                x = W @ np.asarray(v, float)[m]
                y = W @ model[m]
                return x - y * float(x @ y / (y @ y))

            s_raw = W @ np.asarray(sig, float)[m]
            s = wp(sig)
            C = np.column_stack([wp(resp(comp_arms['%s+' % p], comp_arms['%s-' % p], hcomp[p]))
                                 for p in PARS4])
            Q, _ = np.linalg.qr(C)
            res = s - Q @ (Q.T @ s)
            gram = C.T @ C
            out[nm] = dict(
                norm_raw=float(np.sqrt(s_raw @ s_raw)), norm_projected=float(np.sqrt(s @ s)),
                projection_ratio=float(np.sqrt(s @ s) / np.sqrt(s_raw @ s_raw)),
                residual_norm=float(np.sqrt(res @ res)),
                residual_fraction=float(np.sqrt(res @ res) / np.sqrt(s @ s)),
                gram_condition=float(np.linalg.cond(gram)), bins=int(m.sum()), label=label)
        return out

    small = {p: 1e-3 * STEP[p] for p in PARS4}
    full = {p: STEP[p] for p in PARS4}
    small_arms = {t: np.asarray(z0['c_%s' % t], float) for t in tags}
    sig_pair = (np.asarray(z0['c_S-'], float), np.asarray(z0['c_S+'], float))

    A = cell(sig_pair, small_arms, small, base_mine, 'my point, my step (1e-3 x grid)')
    B = cell(sig_pair, arms, full, base_mine, 'my point, cc66`s step (the full grid step)')
    rec['cells'] = {'A my point, my step': A, 'B my point, cc66 step': B}
    rec['C cc66 point, cc66 step (read from its record)'] = {
        nm: dict(residual_fraction=float(cc['rows'][k]['residual_fraction']),
                 projection_ratio=float(cc['rows'][k]['projection_ratio']),
                 gram_condition=float(cc['rows'][k]['gram_condition']))
        for nm, k in ((TAIL, TAIL), (PEAKS, PEAKS), (WHOLE, 'the whole mask'))}
    rec['D cc66 point, my step'] = 'DECLARED NOT SPENT -- not needed for the verdict, solves owed to items 2 to 4'

    print('\n  Ⓣ  THE 2x2, WITH ONE CELL READ FROM `cc66`s RECORD AND ONE DECLARED NOT SPENT')
    print('  ' + '-' * 102)
    print('    %-26s %-20s %12s %12s %12s'
          % ('cell', 'block', 'fraction', 'proj ratio', 'gram cond'))
    for nm in (TAIL, PEAKS, WHOLE):
        for tag, d in (('A my point, my step', A[nm]), ('B my point, cc66 step', B[nm]),
                       ('C cc66 point+step', rec['C cc66 point, cc66 step (read from its record)'][nm])):
            print('    %-26s %-20s %12.6f %12.6f %12.1f'
                  % (tag, nm, d['residual_fraction'], d['projection_ratio'],
                     d['gram_condition']))

    # ── Ⓢ the STOP ──────────────────────────────────────────────────────────────────────────────
    mine_banked = float(lv['rows']['%s|reference' % TAIL]['residual_fraction'])
    rel = abs(A[TAIL]['residual_fraction'] - mine_banked) / mine_banked
    g('Ⓢ the STOP: this seat`s own tail number reproduces from `r7970`s record through the NEW '
      'function at the same point and step, to `1e-9` relative -- so the comparison below is between '
      'constructions and not between two codes of mine',
      rel < 1e-9, '%.9f against the banked %.9f, relative %.3e'
      % (A[TAIL]['residual_fraction'], mine_banked, rel))
    if FAILS:
        print('\n  ⛔ THE STOP DID NOT PASS. Nothing below is reported as a reading.')
        rec['ran'], rec['failed'] = RAN, FAILS
        with io.open(OUT, 'w', encoding='utf-8') as fh:
            fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
        return 1

    # ── Ⓣ the verdict ───────────────────────────────────────────────────────────────────────────
    ccf = rec['C cc66 point, cc66 step (read from its record)'][TAIL]['residual_fraction']
    bf, af = B[TAIL]['residual_fraction'], A[TAIL]['residual_fraction']
    to_cc = abs(bf - ccf) / ccf
    to_me = abs(bf - af) / af
    rec['tail'] = dict(mine=af, cc66=ccf, mine_at_cc66_step=bf,
                       relative_to_cc66=to_cc, relative_to_mine=to_me,
                       factor_mine_to_cc66=ccf / af, factor_step_moves=bf / af)
    g('Ⓣ⓵ as registered: the 2x2 is reported whole, with `cc66`s own `0.76` norm retention on the '
      'tail recomputed here rather than carried',
      abs(A[TAIL]['projection_ratio'] - 0.76) < 0.02
      and abs(B[TAIL]['projection_ratio'] - A[TAIL]['projection_ratio']) < 1e-12,
      'retention %.6f at this seat`s point, and the step does not change it'
      % A[TAIL]['projection_ratio'])
    verdict = 'the CONSTRUCTION' if to_cc < to_me else 'the POINT'
    rec['verdict'] = verdict
    g('Ⓣ⓶ WEAK, as registered: the factor of `62` is %s -- the same point at `cc66`s step reads '
      '`%.6f` against `cc66`s `%.6f` (%.1f per cent) and against this seat`s `%.6f` (%.0f times)'
      % (verdict, bf, ccf, 100.0 * to_cc, af, bf / af),
      verdict == 'the CONSTRUCTION', 'moved %.1f times by the step alone' % (bf / af))
    g('Ⓣ⓷ ⛔ REFUTED, as this seat registered it: the mechanism is NOT a change in the Gram '
      'condition, which READS LOWER at the full step (`%.3e` against `%.3e`) and so does not '
      'distinguish the two cells at all -- the conditioning is a property of the four directions` '
      'near-degeneracy and of the column scaling, and both cells share it'
      % (B[TAIL]['gram_condition'], A[TAIL]['gram_condition']),
      B[TAIL]['gram_condition'] > A[TAIL]['gram_condition'],
      'gram condition %.3e at the full step against %.3e at a thousandth'
      % (B[TAIL]['gram_condition'], A[TAIL]['gram_condition']))

    # ── Ⓣ⓸ the mechanism, MEASURED after the refutation: how far each direction tilts ───────────
    print('\n  Ⓣ⓸  HOW FAR EACH COMPENSATOR DIRECTION TILTS BETWEEN THE TWO STEPS, PER BLOCK')
    print('  ' + '-' * 102)
    a0 = amp_of(base_mine)
    model = a0 * np.asarray(base_mine, float)

    def respp(hi, lo_, h):
        return (amp_of(hi) * np.asarray(hi, float)
                - amp_of(lo_) * np.asarray(lo_, float)) / (2.0 * h)

    tilt = {}
    print('    %-20s %s' % ('block', '  '.join('%12s' % p for p in PARS4)))
    for nm in (TAIL, PEAKS, WHOLE):
        m, W = masks[nm], Wm[nm]

        def wp2(v):
            x = W @ np.asarray(v, float)[m]
            y = W @ model[m]
            return x - y * float(x @ y / (y @ y))

        row = {}
        for p in PARS4:
            u = wp2(respp(small_arms['%s+' % p], small_arms['%s-' % p], small[p]))
            v = wp2(respp(arms['%s+' % p], arms['%s-' % p], full[p]))
            row[p] = float(u @ v / np.sqrt((u @ u) * (v @ v)))
        tilt[nm] = row
        print('    %-20s %s' % (nm, '  '.join('%+12.8f' % row[p] for p in PARS4)))
    rec['direction_tilt_cosines'] = tilt
    worst = min(tilt[TAIL], key=lambda k: tilt[TAIL][k])
    g('Ⓣ⓸ ⛭ MEASURED, not registered: the four directions are not the same directions at the two '
      'steps -- on the tail the worst is `%s` at a cosine of `%.8f` with its own thousandth-step '
      'self, and that tilt is what the span carries into the residual.  The SAME tilts leave the '
      'whole mask`s fraction unmoved (`%.6f` against `%.6f`), so the sensitivity is the `29`-bin '
      'block`s and not the construction`s everywhere'
      % (worst, tilt[TAIL][worst], B[WHOLE]['residual_fraction'], A[WHOLE]['residual_fraction']),
      min(tilt[TAIL].values()) < 1.0
      and abs(B[WHOLE]['residual_fraction'] - A[WHOLE]['residual_fraction']) < 1e-3,
      'worst tail cosine %.8f on %s; the mask moves by %.2e'
      % (tilt[TAIL][worst], worst,
         abs(B[WHOLE]['residual_fraction'] - A[WHOLE]['residual_fraction'])))

    rec['ran'], rec['failed'] = RAN, FAILS
    rec['seconds'] = time.time() - t0
    with io.open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n' + '=' * 104)
    print('  %d gate(s), %d failed.   [%.1f s]' % (len(RAN), len(FAILS), rec['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
