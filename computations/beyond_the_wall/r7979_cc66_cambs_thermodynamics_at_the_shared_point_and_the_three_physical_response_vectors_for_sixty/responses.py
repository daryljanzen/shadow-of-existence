# -*- coding: utf-8 -*-
"""r7979 (cc66) ㊼ ② -- THE THREE PHYSICAL RESPONSE VECTORS, BANKED FOR 60 TO ORTHOGONALISE.

60 asked for three directions on its own `555` mask, at THIS seat's `Sigma = 0` optimum: the
response to the acoustic angle, to the primordial amplitude, and to the damping scale.  It will
orthogonalise them itself, so this module hands over vectors and the few properties the
registration named, and draws no further conclusion from them.

COMPUTES: central-difference responses of the binned `TT/TE/EE` spectra at this seat's banked
`Sigma = 0` optimum, whitened with the SAME `W`, `F` and mask the `r7977` pass used (read from that
revision's own `delta.npz`, so the metric cannot drift), for -- `theta*` taken as `H0` at FIXED
`omega_b` and `omega_c`; the primordial amplitude `A_s`; and the damping scale as `N_eff` at FIXED
`theta*`, with `Y_He` banked beside it as the alternative.

⚠ WHY `N_eff` AT FIXED `theta*` AND NOT `Y_He`: the choice is the order's to leave and this seat's
to reason, and it is made from `r7977`'s own measurement rather than guessed -- below `ell 800`
`N_eff` took `0.401254` of 60's `Delta` alone against `Y_He`'s `0.298091`.  Holding `theta*` fixed
is what makes it a DAMPING direction rather than a geometry one, since `N_eff` moved on its own
also moves the acoustic angle.  `Y_He` is banked beside it and an arm asserts the two agree about
the direction; if they did not, 60 would need to be told which one it is holding.

No limit, no crossing and no width is formed, and nothing of 60's is recomputed.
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
R7939 = glob.glob(os.path.join(BW, 'r7939_cc66_*'))[0]
R7977 = glob.glob(os.path.join(BW, 'r7977_cc66_*'))[0]

sys.path.insert(0, MODEL_DIR)
import score_ttteee as SC                                                    # noqa: E402
sys.path.insert(0, R7923)
import camb                                                                  # noqa: E402
import ref555_deg as RD                                                      # noqa: E402

AS0 = 2.1e-9
#: ⛭ THE STEPS, declared here and recorded in the output.  Central differences throughout.
STEPS = {'theta* (H0 at fixed w_b, w_c)': 0.5, 'A_s': 0.01 * AS0,
         'damping (N_eff at fixed theta*)': 0.1, 'Y_He (the alternative)': 0.01}
CACHE = os.path.join(HERE, 'responses_cache.npz')
_bad, _ran = [], []


def arm(label, ok, got=None):
    _ran.append(label)
    print(('  [ ok ] ' if ok else '  [FAIL] ') + label + ('' if got is None else '  --  ' + got))
    if not ok:
        _bad.append(label)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)

    #: this seat's own Sigma = 0 optimum, READ from r7939's banked record
    CT = json.load(io.open(os.path.join(R7939, 'channel_test.json'), encoding='utf-8'))
    o = CT['rows']['free']['points']['0.000']
    H0, OM, WB, NS, TAU = (float(o['H0']), float(o['Om']), float(o['ombh2']),
                           float(o['ns']), float(o['tau']))
    print('  this seat`s Sigma = 0 optimum (r7939, banked): H0 %.8f  Om %.8f  wb %.10f  '
          'ns %.10f  tau %.10f' % (H0, OM, WB, NS, TAU))

    #: the metric: the SAME W, F and mask the r7977 pass used
    z = np.load(os.path.join(R7977, 'delta.npz'), allow_pickle=True)
    W, F = np.asarray(z['W'], float), np.asarray(z['F'], float)
    keep, blk, ell = (np.asarray(z['keep'], bool), np.asarray(z['blk'], int),
                      np.asarray(z['ell'], float))
    print('  the metric is r7977`s: %d bins (TT %d, TE %d, EE %d)'
          % (keep.sum(), (blk == 0).sum(), (blk == 1).sum(), (blk == 2).sum()))

    OMCH2 = OM * (H0 / 100.0) ** 2 - WB            #: Sigma = 0, so no neutrino mass density
    cache, solves = {}, [0]
    if os.path.exists(CACHE):
        cz = np.load(CACHE, allow_pickle=True)
        cache = {k: np.asarray(cz[k], float) for k in cz.files}
        print('  cache: %d solve(s) already on disk' % len([k for k in cache
                                                            if not k.startswith('DERIVED')]))

    def spec(key, h0=None, omch2=None, nnu=None, yhe=None, As=None, thetastar=None):
        if key in cache:
            return cache[key]
        p = camb.CAMBparams()
        kw = dict(ombh2=WB, omch2=OMCH2 if omch2 is None else omch2, mnu=0.0,
                  num_massive_neutrinos=3, tau=TAU)
        if nnu is not None:
            kw['nnu'] = nnu
        if yhe is not None:
            kw['YHe'] = yhe
        if thetastar is None:
            p.set_cosmology(H0=H0 if h0 is None else h0, **kw)
        else:
            p.set_cosmology(thetastar=thetastar, **kw)
        p.InitPower.set_params(As=AS0 if As is None else As, ns=NS)
        p.set_for_lmax(RD.LMAX, lens_potential_accuracy=RD.ACC)
        t1 = time.time()
        r = camb.get_results(p)
        cl = r.get_cmb_power_spectra(p, CMB_unit='muK', spectra=['lensed_scalar'])['lensed_scalar']
        mb = SC.bin_three(np.arange(cl.shape[0], dtype=float), cl[:, 0], cl[:, 3], cl[:, 1])
        cache[key] = mb
        cache['DERIVED::' + key] = np.array([float(r.get_derived_params()['thetastar'])], float)
        solves[0] += 1
        print('    solve %-28s %.1f s   100 theta* %.8f'
              % (key, time.time() - t1, cache['DERIVED::' + key][0]))
        np.savez_compressed(CACHE, **cache)
        return cache[key]

    base = spec('base')
    th0 = float(cache['DERIVED::base'][0])

    #: ⓵ theta*: H0 moved at FIXED omega_b and omega_c -- the order's own prescription
    hp = spec('H0+', h0=H0 + STEPS['theta* (H0 at fixed w_b, w_c)'])
    hm = spec('H0-', h0=H0 - STEPS['theta* (H0 at fixed w_b, w_c)'])
    #: ⓶ the primordial amplitude
    ap = spec('As+', As=AS0 + STEPS['A_s'])
    am = spec('As-', As=AS0 - STEPS['A_s'])
    #: ⓷ the damping scale: N_eff at FIXED theta*
    npp = spec('Neff+@theta*', nnu=3.044 + STEPS['damping (N_eff at fixed theta*)'],
               thetastar=th0 / 100.0)
    nmm = spec('Neff-@theta*', nnu=3.044 - STEPS['damping (N_eff at fixed theta*)'],
               thetastar=th0 / 100.0)
    #: and the alternative, banked beside it
    yp = spec('YHe+', yhe=0.2455852541496274 + STEPS['Y_He (the alternative)'])
    ym = spec('YHe-', yhe=0.2455852541496274 - STEPS['Y_He (the alternative)'])

    def resp(plus, minus, h):
        return ((plus - minus) / (2.0 * h))[keep]

    R = {
        'theta* (H0 at fixed w_b, w_c)': resp(hp, hm, STEPS['theta* (H0 at fixed w_b, w_c)']),
        'A_s': resp(ap, am, STEPS['A_s']),
        'damping (N_eff at fixed theta*)': resp(npp, nmm,
                                                STEPS['damping (N_eff at fixed theta*)']),
        'Y_He (the alternative)': resp(yp, ym, STEPS['Y_He (the alternative)']),
    }
    Wh = {k: W @ v for k, v in R.items()}
    m_w = W @ base[keep]
    cos = lambda a, b: float((a @ b) / (np.linalg.norm(a) * np.linalg.norm(b)))

    hi = ell >= 800.0
    print('\n  Ⓡ  THE THREE VECTORS (and the alternative), WHITENED ON 60`s MASK')
    print('  ' + '-' * 100)
    print('    %-34s %12s %10s %10s %10s %10s'
          % ('direction', '|v|_W', 'ell<800', 'ell>=800', 'TT', 'TE'))
    tab = {}
    for k in ('theta* (H0 at fixed w_b, w_c)', 'A_s', 'damping (N_eff at fixed theta*)',
              'Y_He (the alternative)'):
        v = Wh[k]
        n = float(np.linalg.norm(v))
        s_lo = float(np.linalg.norm(v[~hi]) / n)
        s_hi = float(np.linalg.norm(v[hi]) / n)
        n_tt = float(np.linalg.norm(v[blk == 0]) / n)
        n_te = float(np.linalg.norm(v[blk == 1]) / n)
        tab[k] = dict(norm=n, share_below_800=s_lo, share_at_or_above_800=s_hi,
                      share_TT=n_tt, share_TE=n_te,
                      share_EE=float(np.linalg.norm(v[blk == 2]) / n))
        print('    %-34s %12.4e %10.6f %10.6f %10.6f %10.6f' % (k, n, s_lo, s_hi, n_tt, n_te))

    c_ta = cos(Wh['theta* (H0 at fixed w_b, w_c)'], Wh['A_s'])
    c_td = cos(Wh['theta* (H0 at fixed w_b, w_c)'], Wh['damping (N_eff at fixed theta*)'])
    c_ad = cos(Wh['A_s'], Wh['damping (N_eff at fixed theta*)'])
    c_dy = cos(Wh['damping (N_eff at fixed theta*)'], Wh['Y_He (the alternative)'])
    c_am = cos(Wh['A_s'], m_w)
    print('\n    whitened cosines:  theta*.A_s %+.8f   theta*.damping %+.8f   A_s.damping %+.8f'
          % (c_ta, c_td, c_ad))
    print('                       damping.Y_He %+.8f   A_s.model %+.8f' % (c_dy, c_am))
    print('    100 theta* held on the damping arms: %.8f and %.8f against the base %.8f'
          % (float(cache['DERIVED::Neff+@theta*'][0]),
             float(cache['DERIVED::Neff-@theta*'][0]), th0))

    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 100)
    arm('Ⓑ⓵ the amplitude response is NOT a pure rescaling of the model: its whitened cosine '
        'against the model vector is below 0.999', abs(c_am) < 0.999, '%+.8f' % c_am)
    arm('Ⓑ⓶ theta* and the damping direction are not near-degenerate on this mask',
        abs(c_td) < 0.9, '%+.8f' % c_td)
    arm('Ⓑ⓷ N_eff-at-fixed-theta* and Y_He agree about the damping direction, cosine above +0.5',
        c_dy > 0.5, '%+.8f' % c_dy)
    others = [k for k in tab if k != 'A_s']
    arm('Ⓑ⓸ each response is dominated by ell >= 800 EXCEPT the amplitude`s',
        all(tab[k]['share_at_or_above_800'] > tab[k]['share_below_800'] for k in others)
        and tab['A_s']['share_at_or_above_800'] <= tab['A_s']['share_below_800'],
        '; '.join('%s %.4f/%.4f' % (k.split(' ')[0], tab[k]['share_below_800'],
                                    tab[k]['share_at_or_above_800']) for k in sorted(tab)))
    arm('Ⓑ⓹ all three responses have a larger whitened norm in TT than in TE on this mask',
        all(tab[k]['share_TT'] > tab[k]['share_TE'] for k in tab),
        '; '.join('%s TT %.4f TE %.4f' % (k.split(' ')[0], tab[k]['share_TT'], tab[k]['share_TE'])
                  for k in sorted(tab)))

    np.savez_compressed(os.path.join(HERE, 'responses_for_sixty.npz'),
                        bins_mask=keep, block=blk, ell_lo=ell,
                        theta_star=R['theta* (H0 at fixed w_b, w_c)'], A_s=R['A_s'],
                        damping_Neff_at_fixed_thetastar=R['damping (N_eff at fixed theta*)'],
                        Y_He_alternative=R['Y_He (the alternative)'],
                        model_at_the_optimum=base[keep],
                        theta_star_whitened=Wh['theta* (H0 at fixed w_b, w_c)'],
                        A_s_whitened=Wh['A_s'],
                        damping_whitened=Wh['damping (N_eff at fixed theta*)'],
                        Y_He_whitened=Wh['Y_He (the alternative)'])
    out = dict(revision='r7979', item='(2) the three physical response vectors for 60',
               optimum=dict(H0=H0, Om=OM, ombh2=WB, ns=NS, tau=TAU, Sigma=0.0),
               steps=STEPS, bins=int(keep.sum()), camb_solves=solves[0],
               hundred_theta_star_base=th0,
               hundred_theta_star_on_damping_arms=[float(cache['DERIVED::Neff+@theta*'][0]),
                                                  float(cache['DERIVED::Neff-@theta*'][0])],
               table=tab,
               cosines=dict(theta_star_with_As=c_ta, theta_star_with_damping=c_td,
                            As_with_damping=c_ad, damping_with_Y_He=c_dy, As_with_model=c_am),
               damping_choice=('N_eff at fixed theta*, chosen from r7977`s own measurement -- '
                               'N_eff took 0.401254 of 60`s Delta below ell 800 against Y_He`s '
                               '0.298091 -- with Y_He banked beside it'),
               handed_over='responses_for_sixty.npz',
               seconds=time.time() - t0, arms_run=len(_ran), arms_failed=list(_bad))
    io.open(os.path.join(HERE, 'responses.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=2, sort_keys=True) + '\n')
    print('\n  %d read(s), %d failed; %d solve(s) in %.1f s'
          % (len(_ran), len(_bad), solves[0], out['seconds']))
    print('  written: responses_for_sixty.npz, responses.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
