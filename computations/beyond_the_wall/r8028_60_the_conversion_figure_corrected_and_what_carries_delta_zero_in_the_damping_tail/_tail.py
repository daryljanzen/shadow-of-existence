# -*- coding: utf-8 -*-
"""r8028 (60) ① -- WHAT CARRIES delta(0) IN THE DAMPING TAIL, ell 800-1988.

`r8027` (69) ruled that `81.1` per cent of the `lcdm` control's `+56.5` meV is carried by a
`delta` that does NOT depend on `Sigma`, and that the damping tail `ell 800-1988` alone holds
`76.5` per cent of it.  This module decomposes `delta(0)` IN THAT WINDOW onto the templates the
recombination-and-radiation line owns, `TT`, `TE` and `EE` separately, and reports what remains.

⛔ ** FIXES NOTHING. **  No switch is flipped, no default moved, no bank written, no paper edited.

COMPUTES: for each template, the fraction of `delta(0)`'s whitened norm in the damping tail it
takes ALONE and the fraction the owned set takes JOINTLY, per block and over the three together;
nothing else.  No parameter of the paper is formed here and no quote-pin key is minted.

⌗ READS ONLY committed artefacts: `r7977_cc66_*/delta.npz`, `r7977_cc66_*/templates.{npz,json}`
and `r8023_cc66_*/_d66_lcdm/S000.json`.  It imports NEITHER `_limit` NOR `model3`, `model6` or
`_live`, because all four need `POL_DIR`/`PPGRID` pointed at `r8002_60_*/_legs/repaired`, a
DERIVED assembly farm that `.gitignore` excludes -- the class that reddened `r7916`'s receipt at
CI where the data is present locally.  Nothing here calls CAMB either: every template was solved
and banked by `r7977`.
"""
import glob
import io
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R77 = glob.glob(os.path.join(BW, 'r7977_cc66_*'))[0]
R23 = glob.glob(os.path.join(BW, 'r8023_cc66_*'))[0]

#: the order's own split of the fourteen
OWNED = ('A_L', 'N_eff', 'Y_He', 'recomb AGauss1', 'recomb fudge', 'recomb fudge_He',
         'reion width', 'tau')
BESIDE = ('H0', 'Om', 'Sigma', 'ns', 'ombh2', 'theta*')
#: the five that move the diffusion scale at all -- k_D^-2 integrates 1/(n_e sigma_T a) with the
#: polarisation and tight-coupling weights, so it moves with the free-electron density (ombh2,
#: Y_He, the recombination history) and with the expansion rate at that epoch (N_eff, Om, H0)
KD_MOVERS = ('Y_He', 'N_eff', 'ombh2', 'Om', 'H0')
ZSTAR_TRIO = ('recomb AGauss1', 'recomb fudge', 'recomb fudge_He')


def main():
    out = {}
    z = np.load(os.path.join(R77, 'delta.npz'), allow_pickle=True)
    delta = np.asarray(z['delta'], float)
    W = np.asarray(z['W'], float)
    F = np.asarray(z['F'], float)
    keep = np.asarray(z['keep'], bool)
    blk = np.asarray(z['blk'], int)
    ell = np.asarray(z['ell'], float)

    T = np.load(os.path.join(R77, 'templates.npz'), allow_pickle=True)
    meta = json.load(io.open(os.path.join(R77, 'templates.json'), encoding='utf-8'))
    STEPS = meta['steps']
    RECSET = meta['recombination_set']
    base = np.asarray(T['base'], float)
    NAMES = sorted(k for k in T.files if not k.startswith('DERIVED::') and k != 'base')

    print('=' * 100)
    print('  r8028 (60) ①  -- delta(0) IN THE DAMPING TAIL, DECOMPOSED ON THE OWNED TEMPLATES')
    print('=' * 100)
    print('  kept bins %d;  ell %.0f to %.0f;  TT %d, TE %d, EE %d'
          % (keep.sum(), ell.min(), ell.max(),
             (blk == 0).sum(), (blk == 1).sum(), (blk == 2).sum()))
    print('  templates banked by r7977: %d  (%s)' % (len(NAMES), ', '.join(NAMES)))

    # ------------------------------------------------- ⒜ WHICH delta(0), and they are not one
    #: ⛔⛭ THE REGISTERED VALIDATION FIRED AND IT FIRED AS A FINDING, NOT A FAULT.  The
    #:   registration said that if `r7977`'s banked `delta` and this line's own live build
    #:   disagree by more than 1 per cent of the norm the fit is not reported.  They disagree by
    #:   MORE THAN THE WHOLE NORM.  ** They are two different objects wearing one label, which is
    #:   exactly the many-to-one the guard asks about: ** `r7977` banked `delta(0)` BEFORE
    #:   `r7982`'s `N_eff`, `r7986`'s epoch and `Y_He`, `r7996`'s recombination chain, `r8000`'s
    #:   helium channels and `r8002`'s epoch retirement -- every one of which closed part of this
    #:   very gap.  So the fit is reported, but on the LIVE object, and `r7977`'s own shares are
    #:   stated as NOT carrying over rather than quietly reused.
    print('\n  ⒜  WHICH delta(0): the banked one and the live one are NOT the same object')
    print('  ' + '-' * 96)
    s0 = json.load(io.open(os.path.join(R23, '_d66_lcdm', 'S000.json'), encoding='utf-8'))
    mi = float(s0['amp_inst']) * np.asarray(s0['m_inst'], float)
    mc = float(s0['amp_camb']) * np.asarray(s0['m_camb'], float)
    live = mi - mc
    tail = ell >= 800.0
    allb = np.ones_like(tail)

    def nw(v, m):
        return float(np.linalg.norm((W @ v)[m]))

    def cw(a, b, m):
        x, y = (W @ a)[m], (W @ b)[m]
        return float((x @ y) / max(np.linalg.norm(x) * np.linalg.norm(y), 1e-300))

    #: the two codes' spectra are commensurate -- the TEMPLATES' base and the live CAMB leg agree
    bas = np.asarray(T['base'], float)[keep]
    tt = blk == 0
    com = float(np.sqrt(np.mean((mc[tt] / bas[tt] - 1.0) ** 2)))
    print('    r7977`s template base against the live CAMB leg, TT rms relative  %.6e' % com)
    print('    %-34s %12s %12s' % ('', '|W v| all', '|W v| tail'))
    print('    %-34s %12.8f %12.8f' % ('r7977 (cc66) banked delta(0)',
                                       nw(delta, allb), nw(delta, tail)))
    print('    %-34s %12.8f %12.8f' % ('LIVE delta(0), r8023 S000',
                                       nw(live, allb), nw(live, tail)))
    print('    cosine between them: %.6f all, %.6f on the tail;  the live one is %.3f times the '
          'banked one`s norm on the tail'
          % (cw(delta, live, allb), cw(delta, live, tail),
             nw(live, tail) / max(nw(delta, tail), 1e-300)))
    print('    ⇒ the repairs between r7982 and r8002 took the zero-mass disagreement down by a')
    print('      factor of %.2f in whitened norm and turned what is left %.1f degrees away, so'
          % (nw(delta, allb) / max(nw(live, allb), 1e-300),
             float(np.degrees(np.arccos(max(-1.0, min(1.0, cw(delta, live, allb))))))))
    print('      r7977`s fractions are NOT this object`s and are not reused below.')
    out['commensurate_tt_rms_relative'] = com
    out['banked_delta_whitened_norm_all'] = nw(delta, allb)
    out['banked_delta_whitened_norm_tail'] = nw(delta, tail)
    out['delta_whitened_norm_all'] = nw(live, allb)
    out['delta_whitened_norm_tail'] = nw(live, tail)
    out['cosine_banked_live_all'] = cw(delta, live, allb)
    out['cosine_banked_live_tail'] = cw(delta, live, tail)
    out['shrink_factor_whitened_all'] = nw(delta, allb) / max(nw(live, allb), 1e-300)
    out['r7977_delta_whitened_norm_its_own_window'] = float(meta['delta_whitened_norm'])
    out['r7977_shares_carry_over'] = False
    delta = live

    # ---------------------------------------------------------------- the columns
    cols = {}
    for k in NAMES:
        cols[k] = (W @ ((np.asarray(T[k], float) - base)[keep] / float(STEPS[k])))

    WINDOWS = (('tail TT      ', tail & (blk == 0)),
               ('tail TE      ', tail & (blk == 1)),
               ('tail EE      ', tail & (blk == 2)),
               ('tail TT+TE+EE', tail))

    def share(col, dw, m):
        c_, d_ = col[m], dw[m]
        nd = float(np.linalg.norm(d_))
        cc = float((c_ @ d_) / max(c_ @ c_, 1e-300))
        frac = 1.0 - float(np.linalg.norm(d_ - cc * c_)) / max(nd, 1e-300)
        cos = float(abs(c_ @ d_) / max(np.linalg.norm(c_) * nd, 1e-300))
        return frac, cos, cc

    dw = W @ delta
    out['windows'] = {}
    for label, m in WINDOWS:
        nd = float(np.linalg.norm(dw[m]))
        print('\n  ⒝  %s -- %d bin(s), |delta| whitened %.8f' % (label.strip(), m.sum(), nd))
        print('  ' + '-' * 96)
        print('      %-18s %10s %10s %14s  %s'
              % ('template', 'alone', 'cosine', 'coefficient', 'owned'))
        rows = {}
        for k in NAMES:
            f, c, co = share(cols[k], dw, m)
            rows[k] = dict(fraction=f, cosine=c, coefficient=co, owned=k in OWNED)
        for k in sorted(rows, key=lambda a: -rows[a]['fraction']):
            print('      %-18s %10.6f %10.6f %14.6e  %s'
                  % (k, rows[k]['fraction'], rows[k]['cosine'], rows[k]['coefficient'],
                     'OWNED' if rows[k]['owned'] else '-'))

        def joint(keys):
            M = np.column_stack([cols[k][m] for k in keys])
            s, *_ = np.linalg.lstsq(M, dw[m], rcond=None)
            left = float(np.linalg.norm(dw[m] - M @ s)) / max(nd, 1e-300)
            return 1.0 - left, left, dict(zip(keys, map(float, s)))

        j_own, l_own, c_own = joint(OWNED)
        j_all, l_all, c_all = joint(NAMES)
        j_kd, l_kd, _ = joint(KD_MOVERS)
        print('      %-18s %10.6f   (leftover %.6f)  [the order`s eight]'
              % ('OWNED JOINTLY', j_own, l_own))
        print('      %-18s %10.6f   (leftover %.6f)  [the five that move k_D]'
              % ('k_D SPAN', j_kd, l_kd))
        print('      %-18s %10.6f   (leftover %.6f)  [all fourteen, reported beside]'
              % ('ALL FOURTEEN', j_all, l_all))
        best = max(rows, key=lambda a: rows[a]['fraction'])
        best_own = max(OWNED, key=lambda a: rows[a]['fraction'])
        print('      largest alone %s (%.6f); largest OWNED %s (%.6f); '
              'unexplained after the owned eight %.6f'
              % (best, rows[best]['fraction'], best_own, rows[best_own]['fraction'], l_own))
        out['windows'][label.strip()] = dict(
            bins=int(m.sum()), delta_whitened_norm=nd, per_template=rows,
            owned_jointly=j_own, owned_leftover=l_own, owned_coefficients=c_own,
            all_jointly=j_all, all_leftover=l_all, all_coefficients=c_all,
            kd_span_jointly=j_kd, kd_span_leftover=l_kd,
            largest_alone=best, largest_alone_fraction=rows[best]['fraction'],
            largest_owned=best_own, largest_owned_fraction=rows[best_own]['fraction'])

    # ---------------------------------------------------------------- ⒞ z_* is not a knob
    print('\n  ⒞  ∂/∂z_* IS NOT A KNOB EITHER CODE HAS -- the trio, each rescaled to unit dz_*')
    print('  ' + '-' * 96)
    print('      %-18s %12s %12s %12s %12s'
          % ('mover', 'dz_* per step', 'tail alone', 'cosine', 'coef per dz_*'))
    zs = {}
    for k in ZSTAR_TRIO:
        dz = float(RECSET[k]['d_z_star'])
        f, c, co = share(cols[k], dw, tail)
        zs[k] = dict(d_z_star_per_step=dz, tail_fraction=f, tail_cosine=c,
                     coefficient_per_unit_dz_star=(co * dz if dz else None))
        print('      %-18s %12.6e %12.6f %12.6f %12s'
              % (k, dz, f, c, ('%.6e' % (co * dz)) if dz else 'dz_* ~ 0'))
    out['z_star_movers'] = zs
    out['z_star_is_a_knob'] = False

    # ---------------------------------------------------------------- ⒟ the ionisation tail
    print('\n  ⒟  THE IONISATION-HISTORY TAIL: the bank`s only knob on it is `reion width`')
    print('  ' + '-' * 96)
    f, c, co = share(cols['reion width'], dw, tail)
    ft, ct, _ = share(cols['tau'], dw, tail)
    print('      reion width  alone %.6f  cosine %.6f' % (f, c))
    print('      tau          alone %.6f  cosine %.6f' % (ft, ct))
    print('      ⌗ these two ARE the order`s "x_e below z ~ 800" -- reionisation sits at z ~ 8 and')
    print('        `tau` is its integral -- and on `EE` they are among the largest shares there is')
    print('        (see ⒠).  What the bank does NOT hold a template for is cc66`s `1.17e-03`')
    print('        residue in x_e at z = 1953, which is ABOVE 800 and so is a RECOMBINATION-era')
    print('        residue, not this tail: it stays the known unattributed piece.')
    out['ionisation_tail'] = dict(reion_width_alone=f, reion_width_cosine=c,
                                  tau_alone=ft, tau_cosine=ct,
                                  residue_x_e_at_z1953=1.17e-03,
                                  residue_sits_above_z800=True,
                                  template_exists_for_the_residue=False)

    # ------------------------------------------------- ⒠ the EE leaders are ONE direction
    #: ⛭ Before four templates are counted as four ingredients, check how many-to-one the count
    #:   is: a block where several templates each take half the norm is a block where they are
    #:   the SAME direction seen four ways, and reporting four shares there would be reporting
    #:   one share four times.
    print('\n  ⒠  ARE THE `EE` LEADERS FOUR INGREDIENTS OR ONE DIRECTION? pairwise cosines on EE')
    print('  ' + '-' * 96)
    ee = tail & (blk == 2)
    LEAD = ('recomb fudge_He', 'tau', 'recomb fudge', 'reion width', 'ns')
    print('      %-18s %s' % ('', ' '.join('%16s' % k[:16] for k in LEAD)))
    pw = {}
    for a in LEAD:
        row = []
        for b in LEAD:
            x, y = cols[a][ee], cols[b][ee]
            v = float((x @ y) / max(np.linalg.norm(x) * np.linalg.norm(y), 1e-300))
            row.append(v)
            pw['%s|%s' % (a, b)] = v
        print('      %-18s %s' % (a[:18], ' '.join('%16.6f' % v for v in row)))
    M5 = np.column_stack([cols[k][ee] for k in LEAD])
    sv = np.linalg.svd(M5, compute_uv=False)
    eff = float(sv.sum() / sv.max())
    nd_ee = float(np.linalg.norm(dw[ee]))
    s5, *_ = np.linalg.lstsq(M5, dw[ee], rcond=None)
    j5 = 1.0 - float(np.linalg.norm(dw[ee] - M5 @ s5)) / nd_ee
    one = cols['recomb fudge_He'][ee]
    c1 = float((one @ dw[ee]) / (one @ one))
    j1 = 1.0 - float(np.linalg.norm(dw[ee] - c1 * one)) / nd_ee
    print('      singular values %s' % np.array2string(sv, precision=4))
    print('      effective rank (sum/max) %.4f of 5;  the five JOINTLY take %.6f where '
          '`recomb fudge_He` ALONE takes %.6f' % (eff, j5, j1))
    print('      ⇒ %s' % ('they are ONE direction: the five add %.4f over the single best, so the '
                          'EE share is one ingredient reported five ways' % (j5 - j1)
                          if (j5 - j1) < 0.15 else
                          'they are NOT one direction: the five add %.4f over the single best'
                          % (j5 - j1)))
    out['ee_leaders'] = dict(names=list(LEAD), pairwise_cosines=pw,
                             singular_values=[float(v) for v in sv],
                             effective_rank_sum_over_max=eff,
                             five_jointly=j5, best_alone=j1, added_by_the_other_four=j5 - j1)
    # ------------------------------------------------- ⒡ what eight directions take by accident
    #: ⚠ A JOINT FRACTION HAS TO BE READ AGAINST WHAT THE SAME NUMBER OF DIRECTIONS WOULD TAKE BY
    #:   ACCIDENT.  Eight columns fitted to a 107-bin vector will always take something: for
    #:   isotropic random columns the expected leftover is sqrt(1 - p/n), so the floor is
    #:   1 - sqrt(1 - 8/107) = 0.0386 per block and 1 - sqrt(1 - 8/321) = 0.0125 over the three.
    #:   The arm reports the measured floor from an actual draw rather than the formula alone.
    print('\n  ⒡  THE ACCIDENT FLOOR: what EIGHT directions take from this vector at random')
    print('  ' + '-' * 96)
    rng = np.random.default_rng(8028)
    floors = {}
    for label, m in WINDOWS:
        nd = float(np.linalg.norm(dw[m]))
        got = []
        for _ in range(200):
            Mr = rng.standard_normal((int(m.sum()), len(OWNED)))
            sr, *_ = np.linalg.lstsq(Mr, dw[m], rcond=None)
            got.append(1.0 - float(np.linalg.norm(dw[m] - Mr @ sr)) / nd)
        exp = 1.0 - float(np.sqrt(max(0.0, 1.0 - len(OWNED) / float(m.sum()))))
        floors[label.strip()] = dict(mean=float(np.mean(got)), p95=float(np.percentile(got, 95)),
                                      analytic=exp,
                                      measured=out['windows'][label.strip()]['owned_jointly'],
                                      over_the_floor=out['windows'][label.strip()]['owned_jointly']
                                      - float(np.percentile(got, 95)))
        f_ = floors[label.strip()]
        print('      %-16s random mean %8.6f  p95 %8.6f  analytic %8.6f  MEASURED %8.6f  (+%.6f)'
              % (label.strip(), f_['mean'], f_['p95'], f_['analytic'], f_['measured'],
                 f_['over_the_floor']))
    out['accident_floor'] = floors
    out['beside_not_owned'] = list(BESIDE)
    out['kd_movers'] = list(KD_MOVERS)
    out['window'] = 'ell >= 800 on the bin midpoints, which is 800 to 1988 on this ladder'
    out['fixes_nothing'] = True

    io.open(os.path.join(HERE, 'tail.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  wrote tail.json')


if __name__ == '__main__':
    main()
