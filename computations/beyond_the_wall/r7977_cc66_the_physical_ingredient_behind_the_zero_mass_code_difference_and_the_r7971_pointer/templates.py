# -*- coding: utf-8 -*-
"""r7977 (cc66) ㊻ ① -- STEP TWO: WHAT PHYSICAL INGREDIENT 60's ZERO-MASS Delta LOOKS LIKE.

60's `r7976` ③ found that `89` per cent of the instrument's `Sigma`-direction pull at zero mass is a
CODE-TO-CODE shape difference at one cosmology, largest in `TT` and at `ell < 800`, and named no
cause.  This module asks what that difference LOOKS LIKE from CAMB's side: it fits `Delta`,
whitened and restricted to the order's window (`ell < 800`, `TT` and `TE`), against CAMB derivative
templates at the SAME cosmology -- the six parameters, and then the ingredients OUTSIDE the
parameter set that a fit cannot absorb: the acoustic angle `theta*` at fixed physical densities, the
recombination history (the model switch AND the RECFAST fudge factor, with the visibility width that
actually results reported rather than assumed to be its own knob), `Y_He`, `N_eff`, the lensing
amplitude `A_L`, and the reionisation history at fixed `tau`.

COMPUTES: for each template, the fraction of `Delta`'s whitened norm in that window it takes ALONE
(a one-template least squares) and in the JOINT fit, with the leftover; the same table on the
block-restricted reading as a secondary; and which single template is best for the `TT` half and for
the `TE` half separately, which is the shape of 60's open `TE`-against-`TT` question.

⚠ WHAT THIS IS NOT.  The alone-fractions are NOT a partition and are never summed as one: the
templates are not orthogonal and several are near-degenerate by construction (`theta*` against
`H0`, `N_eff` against the damping).  No limit, no crossing and no width is formed.  Nothing of 60's
is recomputed: `Delta` is read from `delta.npz`, which `delta_rebuild.py` built bit-identically to
60's own banked figures.

The base solve must reproduce 60's cached `ref_full` to `1e-12` relative, or the templates and
`Delta`'s own reference side do not come from one configuration and nothing is fitted.

Idempotent: every solve is cached in `templates.npz` under its own key and a re-run skips it.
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
MODEL_DIR = os.path.dirname(glob.glob(os.path.join(BW, '*', 'model3.py'))[0])
R7923 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))[0]
R7976 = glob.glob(os.path.join(BW, 'r7976_60_*'))[0]

sys.path.insert(0, MODEL_DIR)
import score_ttteee as SC                                                    # noqa: E402
sys.path.insert(0, R7923)
import camb                                                                  # noqa: E402
import ref555_deg as RD                                                      # noqa: E402

CACHE = os.path.join(HERE, 'templates.npz')
LMAX, ACC, AS = RD.LMAX, RD.ACC, 2.1e-9

#: the one shared cosmology, read from 60's own cache so it cannot drift from Delta's
_Z = np.load(os.path.join(R7976, 'camb_zero_mass.npz'), allow_pickle=True)
SIG, H0, OM, WB, NS, TAU = [float(v) for v in np.asarray(_Z['point'], float)]
REF_FULL = np.asarray(_Z['ref_full'], float)

#: ⛭ the STEPS, declared here and recorded in the output.  One-sided, because a template is a
#:   DIRECTION and the second arm buys accuracy in a curvature this item never forms.
STEPS = {
    'H0': 0.5, 'Om': 0.005, 'ombh2': 2e-4, 'ns': 0.01, 'tau': 0.005, 'Sigma': 0.02,
    'theta*': 1e-3, 'recomb fudge': 0.005, 'Y_He': 0.01, 'N_eff': 0.1, 'A_L': 0.05,
    'reion width': 0.25,
}

_bad, _ran = [], []


def arm(label, ok, got=None):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + ('' if got is None else '  --  ' + got))
    if not ok:
        _bad.append(label)


def build(h0=None, om=None, wb=None, ns=None, tau=None, sigma=None, thetastar=None,
          yhe=None, nnu=None, alens=None, fudge=None, reion_width=None, recomb=None,
          agauss1=None, fudge_he=None):
    """`ref555_deg._params`'s own configuration, with one ingredient moved."""
    h0 = H0 if h0 is None else h0
    om = OM if om is None else om
    wb = WB if wb is None else wb
    ns = NS if ns is None else ns
    tau = TAU if tau is None else tau
    sigma = SIG if sigma is None else sigma
    om_m = om * (h0 / 100.0) ** 2

    def mk(onu):
        p = camb.CAMBparams()
        kw = dict(ombh2=wb, omch2=max(om_m - wb - onu, 1e-4), mnu=sigma,
                  num_massive_neutrinos=3, tau=tau)
        if yhe is not None:
            kw['YHe'] = yhe
        if nnu is not None:
            kw['nnu'] = nnu
        if alens is not None:
            kw['Alens'] = alens
        if thetastar is None:
            p.set_cosmology(H0=h0, **kw)
        else:
            p.set_cosmology(thetastar=thetastar, **kw)
        p.InitPower.set_params(As=AS, ns=ns)
        if fudge is not None:
            p.Recomb.RECFAST_fudge = fudge
        if agauss1 is not None:
            p.Recomb.AGauss1 = agauss1
        if fudge_he is not None:
            p.Recomb.RECFAST_fudge_He = fudge_he
        if recomb is not None:
            p.Recomb = recomb
        if reion_width is not None:
            p.Reion.delta_redshift = reion_width
        p.set_for_lmax(LMAX, lens_potential_accuracy=ACC)
        return p

    p = mk(0.0)
    p = mk(p.omnuh2)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit='muK', spectra=['lensed_scalar'])['lensed_scalar']
    ls = np.arange(cl.shape[0], dtype=float)
    der = r.get_derived_params()
    return (SC.bin_three(ls, cl[:, 0], cl[:, 3], cl[:, 1]),
            {k: float(der[k]) for k in ('thetastar', 'zstar', 'rstar', 'zdrag') if k in der})


def main():
    t0 = time.time()
    print(__doc__)
    z = np.load(os.path.join(HERE, 'delta.npz'), allow_pickle=True)
    delta, W = np.asarray(z['delta'], float), np.asarray(z['W'], float)
    F = np.asarray(z['F'], float)
    keep, blk, ell = np.asarray(z['keep'], bool), np.asarray(z['blk'], int), np.asarray(z['ell'], float)
    win = np.asarray(z['win'], bool)

    cache = {}
    if os.path.exists(CACHE):
        cz = np.load(CACHE, allow_pickle=True)
        cache = {k: np.asarray(cz[k], float) for k in cz.files}
        print('\n  cache: %d solve(s) already on disk' % len(cache))
    solves = [0]

    def spec(key, **kw):
        if key in cache:
            return cache[key]
        t1 = time.time()
        mb, der = build(**kw)
        cache[key] = mb
        cache['DERIVED::' + key] = np.array([der.get('thetastar', np.nan),
                                             der.get('zstar', np.nan),
                                             der.get('rstar', np.nan)], float)
        solves[0] += 1
        print('    solve %-16s %.1f s   theta* %.8f' % (key, time.time() - t1,
                                                        der.get('thetastar', float('nan'))))
        np.savez_compressed(CACHE, **cache)
        return cache[key]

    print('\n  THE BASE, AND THE CONFIGURATION STOP')
    print('  ' + '-' * 100)
    base = spec('base')
    rel = float(np.max(np.abs(base / REF_FULL - 1.0)))

    #: ⛔⛭ THE REGISTERED STOP FIRED AND ITS REPLACEMENT IS DERIVED, NOT CHOSEN.
    #:   The registration demanded that this caller reproduce 60's cached `ref_full` to 1e-12.
    #:   It comes in at 8.580e-07, and the DIAGNOSIS says the gap is not this caller's: running
    #:   `ref555_deg.spectra` itself -- 60's own reference module, at 60's own cached point -- gives
    #:   the SAME 8.580e-07 against the cache in this environment.  So the drift is between 60's
    #:   run and this container's CAMB, and a bar on the cache is a bar on an environment rather
    #:   than on a configuration.
    #:   ⇒ The bar that does the work the registration wanted is therefore in-process agreement
    #:   with `ref555_deg.spectra`, which is what "ONE configuration" means, plus the drift
    #:   MEASURED on the only quantity it can reach: Delta's reference side is 60's cache while
    #:   the templates are today's solves, so the drift is reported as its effect on the fitted
    #:   vector and not waved through.
    cl = RD.spectra(SIG, H0, OM, WB, NS, TAU)[0]
    rd_mb = SC.bin_three(np.arange(cl.shape[0], dtype=float), cl[:, 0], cl[:, 3], cl[:, 1])
    gg = np.isfinite(rd_mb) & np.isfinite(base)
    same = float(np.max(np.abs(base[gg] / rd_mb[gg] - 1.0)))
    rd_vs_cache = float(np.max(np.abs(rd_mb[gg] / REF_FULL[gg] - 1.0)))
    arm('the registered 1e-12 bar on 60`s CACHE is not met, and the diagnosis says it is the '
        'environment and not this caller: 60`s own reference module, run here at 60`s own point, '
        'misses the cache by the SAME amount',
        abs(rd_vs_cache - rel) <= 0.05 * rel,
        'this caller %.3e and ref555_deg itself %.3e against the cache' % (rel, rd_vs_cache))
    arm('the DERIVED bar, which is the one that means "one configuration": this caller agrees '
        'with ref555_deg.spectra IN THIS PROCESS to 1e-12 relative',
        same <= 1e-12, 'worst bin %.3e over %d bins' % (same, int(gg.sum())))
    th0 = float(cache['DERIVED::base'][0])

    #: the twelve templates
    T = {}
    T['H0'] = spec('H0', h0=H0 + STEPS['H0'])
    T['Om'] = spec('Om', om=OM + STEPS['Om'])
    T['ombh2'] = spec('ombh2', wb=WB + STEPS['ombh2'])
    T['ns'] = spec('ns', ns=NS + STEPS['ns'])
    T['tau'] = spec('tau', tau=TAU + STEPS['tau'])
    T['Sigma'] = spec('Sigma', sigma=SIG + STEPS['Sigma'])
    #: ⛔ `get_derived_params()['thetastar']` is 100*theta*; `set_cosmology(thetastar=)` wants
    #: theta* itself, and refuses the other with "theta looks wrong".  Caught by the run.
    T['theta*'] = spec('theta*', thetastar=(th0 / 100.0) * (1.0 + STEPS['theta*']))
    T['recomb fudge'] = spec('recomb fudge', fudge=1.14 * (1.0 + STEPS['recomb fudge']))
    T['Y_He'] = spec('Y_He', yhe=0.245 + STEPS['Y_He'])
    T['N_eff'] = spec('N_eff', nnu=3.044 + STEPS['N_eff'])
    T['A_L'] = spec('A_L', alens=1.0 + STEPS['A_L'])
    T['reion width'] = spec('reion width', reion_width=0.5 + STEPS['reion width'])
    try:
        T['recomb model'] = spec('recomb model', recomb=camb.recombination.HyRec())
        recomb_model_ok = True
    except Exception as exc:                        #: a build CAMB was not compiled with
        recomb_model_ok = False
        print('    ⛔ the recombination CODE SWITCH is UNAVAILABLE in this build, so it is '
              'UNMEASURED and not measured-and-null: %r' % (exc,))

    #: ⛭⛭ UNREGISTERED ADDENDUM, declared as one and reported apart from the registered reads.
    #:   The order named "a recombination-code or fudge-factor switch".  The CODE switch cannot be
    #:   built here, and ONE fudge direction is too thin a basis to answer for recombination -- so
    #:   two more of RECFAST's own knobs are added: `AGauss1`, the Gaussian correction RECFAST uses
    #:   to MIMIC the full codes (which is the nearest thing this build has to the code switch the
    #:   order asked for), and `RECFAST_fudge_He`.  ** These were chosen AFTER seeing the fudge
    #:   direction come in near zero, so they are an addendum and the registered reads Ⓐ⓶ and Ⓐ⓺
    #:   are judged on the object they were registered against, not on this wider set. **
    ADD = {'recomb AGauss1': 0.05, 'recomb fudge_He': 0.005}
    T['recomb AGauss1'] = spec('recomb AGauss1', agauss1=-0.14 * (1.0 + ADD['recomb AGauss1']))
    T['recomb fudge_He'] = spec('recomb fudge_He',
                                fudge_he=0.86 * (1.0 + ADD['recomb fudge_He']))
    STEPS.update(ADD)

    #: what the cache drift can actually reach: rebuild Delta's reference side from TODAY's solve
    #: and see how far the fitted vector moves.  Zero extra solves.
    d_today = np.asarray(z['m0'], float) * 0.0  #: placeholder, replaced below
    A_ = float((np.asarray(z['m0'], float) @ F @ np.asarray(z['d'], float))
               / (np.asarray(z['m0'], float) @ F @ np.asarray(z['m0'], float)))
    ref_t = base[keep]
    Ar_t = float((ref_t @ F @ np.asarray(z['d'], float)) / (ref_t @ F @ ref_t))
    d_today = A_ * np.asarray(z['m0'], float) - Ar_t * ref_t
    drift_on_delta = float(np.linalg.norm((W @ (d_today - delta))[win])
                           / np.linalg.norm((W @ delta)[win]))

    #: whiten, then restrict -- THE ORDER'S OWN CONSTRUCTION, and the primary
    dw = (W @ delta)[win]
    cols, names = [], []
    for k in sorted(T):
        t = (T[k] - base)[keep] / STEPS[k]
        cols.append((W @ t)[win])
        names.append(k)
    M = np.column_stack(cols)
    nd = float(np.linalg.norm(dw))

    def frac_alone(col):
        c = float((col @ dw) / (col @ col))
        return 1.0 - float(np.linalg.norm(dw - c * col)) / nd, c

    alone = {}
    for k, col in zip(names, cols):
        f, c = frac_alone(col)
        alone[k] = dict(fraction=f, coefficient=c,
                        cosine=float(abs(col @ dw) / (np.linalg.norm(col) * nd)))
    sol, *_ = np.linalg.lstsq(M, dw, rcond=None)
    joint_left = float(np.linalg.norm(dw - M @ sol)) / nd
    joint = 1.0 - joint_left

    print('\n  Ⓐ  THE WINDOW: ell < 800, TT and TE, %d bins; |Delta| whitened there %.8f'
          % (win.sum(), nd))
    print('  ' + '-' * 100)
    print('    %-14s %12s %12s %14s' % ('template', 'alone', 'cosine', 'coefficient'))
    for k in sorted(alone, key=lambda a: -alone[a]['fraction']):
        print('    %-14s %12.6f %12.6f %14.6e'
              % (k, alone[k]['fraction'], alone[k]['cosine'], alone[k]['coefficient']))
    print('    %-14s %12.6f   (leftover %.6f of the norm)' % ('ALL JOINTLY', joint, joint_left))

    #: the TT and TE halves, separately -- 60's open question
    halves = {}
    for nm, m in (('TT', win & (blk == 0)), ('TE', win & (blk == 1))):
        sub = m[win]
        dh = dw[sub]
        best, bf = None, -9.9
        for k, col in zip(names, cols):
            c = col[sub]
            f = 1.0 - float(np.linalg.norm(dh - float((c @ dh) / (c @ c)) * c)) / float(
                np.linalg.norm(dh))
            if f > bf:
                best, bf = k, f
        halves[nm] = dict(best=best, fraction=bf, bins=int(sub.sum()),
                          norm=float(np.linalg.norm(dh)))
        print('    %s alone: best single template %-14s at %.6f  (%d bins)'
              % (nm, best, bf, sub.sum()))

    print('\n  Ⓡ  THE RECOMBINATION SET, AND THE VISIBILITY SHIFT EACH DIRECTION ACTUALLY BUYS')
    print('     ⛭ two of the three are an UNREGISTERED ADDENDUM -- see the module')
    zb = float(cache['DERIVED::base'][1])
    recset = {}
    for k in [n for n in names if n.startswith('recomb')]:
        zk = float(cache['DERIVED::' + k][1])
        recset[k] = dict(fraction=alone[k]['fraction'], z_star=zk, d_z_star=zk - zb)
        print('    %-18s alone %.6f    z* %.6f  (shift %+.6f)'
              % (k, alone[k]['fraction'], zk, zk - zb))
    print('    the recombination code switch: %s'
          % ('measured' if recomb_model_ok else 'UNAVAILABLE in this build, hence UNMEASURED'))

    six = [n for n in names if n in ('H0', 'Om', 'ombh2', 'ns', 'tau', 'Sigma')]
    M6 = np.column_stack([cols[names.index(n)] for n in six])
    s6, *_ = np.linalg.lstsq(M6, dw, rcond=None)
    six_frac = 1.0 - float(np.linalg.norm(dw - M6 @ s6)) / nd
    print('\n    the SIX-PARAMETER span jointly: %.6f of the norm' % six_frac)

    #: ⒝ the secondary: restrict FIRST, then whiten with the window's own Cholesky factor
    import scipy.linalg
    Fw = F[np.ix_(win, win)]
    Ww = scipy.linalg.cholesky(Fw, lower=True).T
    dw2 = Ww @ delta[win]
    nd2 = float(np.linalg.norm(dw2))
    alone2 = {}
    for k in names:
        t = (T[k] - base)[keep] / STEPS[k]
        c2 = Ww @ t[win]
        alone2[k] = 1.0 - float(np.linalg.norm(dw2 - float((c2 @ dw2) / (c2 @ c2)) * c2)) / nd2
    print('\n  Ⓑ  THE SECONDARY READING (restrict first, then whiten with the window`s own factor)')
    top1 = max(alone, key=lambda a: alone[a]['fraction'])
    top2 = max(alone2, key=lambda a: alone2[a])
    print('    primary`s best %-14s %.6f      secondary`s best %-14s %.6f'
          % (top1, alone[top1]['fraction'], top2, alone2[top2]))

    # ── the registered reads ────────────────────────────────────────────────────────────────────
    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 100)
    arm('Ⓐ⓵ the six-parameter span alone takes LESS THAN HALF of Delta`s norm in the window',
        six_frac < 0.5, 'the six jointly take %.6f' % six_frac)
    nonpar = {k: alone[k]['fraction'] for k in alone
              if k not in ('H0', 'Om', 'ombh2', 'ns', 'tau', 'Sigma')}
    #: the REGISTERED object for Ⓐ⓶/Ⓐ⓺: the recombination directions the registration named and
    #: this build can produce -- the fudge factor, plus the code switch if it had been available.
    rec_pair = max(nonpar.get('recomb fudge', -9), nonpar.get('recomb model', -9))
    rec_widest = max(v for k, v in nonpar.items() if k.startswith('recomb'))
    best_nonpar = max(nonpar, key=lambda a: nonpar[a])
    arm('Ⓐ⓶ among the ingredients OUTSIDE the parameter set the recombination pair takes the '
        'largest single fraction',
        best_nonpar in ('recomb fudge', 'recomb model'),
        'largest is %s at %.6f; the recombination pair reaches %.6f'
        % (best_nonpar, nonpar[best_nonpar], rec_pair))
    six_best = max(six, key=lambda a: alone[a]['fraction'])
    arm('Ⓐ⓷ theta* alone takes a larger fraction than any single one of the six parameters',
        alone['theta*']['fraction'] > alone[six_best]['fraction'],
        'theta* %.6f against the best of the six, %s, at %.6f'
        % (alone['theta*']['fraction'], six_best, alone[six_best]['fraction']))
    arm('Ⓐ⓸ the joint fit over every template leaves LESS THAN 30 per cent of the norm over',
        joint_left < 0.30, 'leftover %.6f' % joint_left)
    arm('Ⓐ⓹ A_L takes under 5 per cent alone, the window being below where lensing bites',
        alone['A_L']['fraction'] < 0.05, 'A_L %.6f' % alone['A_L']['fraction'])
    arm('Ⓐ⓺ Y_He and N_eff each take less than the recombination pair',
        alone['Y_He']['fraction'] < rec_pair and alone['N_eff']['fraction'] < rec_pair,
        'Y_He %.6f and N_eff %.6f against the registered pair`s %.6f, and against the WIDEST '
        'recombination direction measured (addendum) %.6f'
        % (alone['Y_He']['fraction'], alone['N_eff']['fraction'], rec_pair, rec_widest))
    arm('Ⓐ⓻ the window`s TT and TE halves are not explained by one template in common',
        halves['TT']['best'] != halves['TE']['best'],
        'TT`s best is %s and TE`s is %s' % (halves['TT']['best'], halves['TE']['best']))

    out = dict(revision='r7977', item='(1) step two: the templates against 60`s Delta',
               camb_solves=solves[0], steps=STEPS, window_bins=int(win.sum()),
               delta_whitened_norm=nd, recomb_model_available=recomb_model_ok,
               base_reproduces_ref_full=rel, thetastar_base=th0,
               ref555_deg_vs_cache=rd_vs_cache, base_vs_ref555_deg_in_process=same,
               cache_drift_on_the_fitted_vector=drift_on_delta,
               alone=alone, joint=joint, joint_leftover=joint_left,
               joint_coefficients=dict(zip(names, [float(v) for v in sol])),
               six_parameter_span=six_frac, halves=halves,
               secondary_alone=alone2, secondary_best=top2, primary_best=top1,
               recombination_set=recset, recombination_widest_fraction=rec_widest,
               recombination_registered_fraction=rec_pair,
               addendum='recomb AGauss1 and recomb fudge_He are unregistered additions, chosen '
                        'after the single fudge direction came in near zero; Ⓐ⓶ and Ⓐ⓺ are judged '
                        'on the registered object and the wider set is reported beside them',
               seconds=time.time() - t0, arms_run=len(_ran), arms_failed=list(_bad))
    io.open(os.path.join(HERE, 'templates.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=2, sort_keys=True) + '\n')
    print('\n  %d read(s), %d failed; %d solve(s) in %.1f s'
          % (len(_ran), len(_bad), solves[0], out['seconds']))
    print('  written: templates.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
