# -*- coding: utf-8 -*-
"""r7981 (cc66) ㊽ ③ -- THE N_eff REPAIR CARRIED TO THE SPECTRUM, SIZED AGAINST 60's Delta.

69 found the instrument codes `N_eff = 3.000` where this seat uses `3.044`, and item ① measured
that this alone lengthens the sound horizon by `+0.153521` per cent on CAMB's own integrator --
`0.7833` of 60's `+0.196`.  This module carries the same switch through to the SPECTRUM and asks
how much of 60's `Delta` it accounts for, so the repair is sized from this side before 60's
repaired instrument reports.

COMPUTES: at 60's shared point, CAMB's binned `TT/TE/EE` at `N_eff = 3.000` minus at `3.044`,
whitened on the `555` mask with the metric `r7977` used, and the fraction of 60's `Delta` that this
one difference takes -- below `ell 800` and over the whole mask -- with its whitened cosine against
`Delta` and its own share of norm by block.

⚠ THE SIGN CONVENTION, stated once: `Delta` is `A * m_instrument - A_ref * reference`, so a
difference taken as `3.000` MINUS `3.044` is the instrument's side minus this seat's, the same way
round.  A positive cosine therefore means the switch points along the difference `60` measured.

No limit, no crossing and no width is formed; `Delta` is read from `r7977`'s record and nothing of
60's is recomputed.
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
R7977 = glob.glob(os.path.join(BW, 'r7977_cc66_*'))[0]

sys.path.insert(0, MODEL_DIR)
import score_ttteee as SC                                                    # noqa: E402
sys.path.insert(0, R7923)
import camb                                                                  # noqa: E402
import ref555_deg as RD                                                      # noqa: E402

_Z = np.load(os.path.join(R7976, 'camb_zero_mass.npz'), allow_pickle=True)
SIG, H0, OM, WB, NS, TAU = [float(v) for v in np.asarray(_Z['point'], float)]
CACHE = os.path.join(HERE, 'neff_cache.npz')
NEFF_REF, NEFF_INSTRUMENT = 3.044, 3.000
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

    z = np.load(os.path.join(R7977, 'delta.npz'), allow_pickle=True)
    delta, W = np.asarray(z['delta'], float), np.asarray(z['W'], float)
    keep, blk, ell = (np.asarray(z['keep'], bool), np.asarray(z['blk'], int),
                      np.asarray(z['ell'], float))
    win = np.asarray(z['win'], bool)

    cache, solves = {}, [0]
    if os.path.exists(CACHE):
        cz = np.load(CACHE, allow_pickle=True)
        cache = {k: np.asarray(cz[k], float) for k in cz.files}

    def spec(key, nnu):
        if key in cache:
            return cache[key]
        om_m = OM * (H0 / 100.0) ** 2

        def mk(onu):
            p = camb.CAMBparams()
            p.set_cosmology(H0=H0, ombh2=WB, omch2=max(om_m - WB - onu, 1e-4), mnu=SIG,
                            num_massive_neutrinos=3, tau=TAU, nnu=nnu)
            p.InitPower.set_params(As=2.1e-9, ns=NS)
            p.set_for_lmax(RD.LMAX, lens_potential_accuracy=RD.ACC)
            return p

        p = mk(0.0)
        p = mk(p.omnuh2)
        t1 = time.time()
        r = camb.get_results(p)
        cl = r.get_cmb_power_spectra(p, CMB_unit='muK', spectra=['lensed_scalar'])['lensed_scalar']
        cache[key] = SC.bin_three(np.arange(cl.shape[0], dtype=float), cl[:, 0], cl[:, 3], cl[:, 1])
        solves[0] += 1
        print('    solve %-12s N_eff %.3f   %.1f s' % (key, nnu, time.time() - t1))
        np.savez_compressed(CACHE, **cache)
        return cache[key]

    ref = spec('neff_3044', NEFF_REF)
    ins = spec('neff_3000', NEFF_INSTRUMENT)
    #: the instrument's side MINUS this seat's, the same way round as Delta
    diff = (ins - ref)[keep]
    dw_all, vw_all = W @ delta, W @ diff
    cos = lambda a, b: float((a @ b) / (np.linalg.norm(a) * np.linalg.norm(b)))

    def frac(target, col):
        c = float((col @ target) / (col @ col))
        return 1.0 - float(np.linalg.norm(target - c * col)) / float(np.linalg.norm(target))

    f_all, f_win = frac(dw_all, vw_all), frac(dw_all[win], vw_all[win])
    c_all, c_win = cos(dw_all, vw_all), cos(dw_all[win], vw_all[win])

    print('\n  Ⓝ  THE SWITCH ON THE SPECTRUM, %d bins' % keep.sum())
    print('  ' + '-' * 100)
    print('    |N_eff difference| whitened %.8f   against |Delta| %.8f   = %.6f of it'
          % (np.linalg.norm(vw_all), np.linalg.norm(dw_all),
             np.linalg.norm(vw_all) / np.linalg.norm(dw_all)))
    print('    fraction of Delta taken:   whole mask %.6f     below ell 800 %.6f'
          % (f_all, f_win))
    print('    whitened cosine with Delta: whole mask %+.8f   below ell 800 %+.8f'
          % (c_all, c_win))
    nrm = float(np.linalg.norm(vw_all))
    shares = {nm: float(np.linalg.norm(vw_all[blk == i]) / nrm)
              for i, nm in ((0, 'TT'), (1, 'TE'), (2, 'EE'))}
    hi = ell >= 800.0
    print('    its own norm by block: TT %.6f  TE %.6f  EE %.6f;  below ell 800 %.6f, above %.6f'
          % (shares['TT'], shares['TE'], shares['EE'],
             float(np.linalg.norm(vw_all[~hi]) / nrm), float(np.linalg.norm(vw_all[hi]) / nrm)))

    print('\n  THE REGISTERED READS')
    print('  ' + '-' * 100)
    arm('Ⓒ⓵ the fraction is LARGER below ell 800 than over the whole mask',
        f_win > f_all, 'below %.6f against whole %.6f' % (f_win, f_all))
    arm('Ⓒ⓶ it is below 0.5 on both: one knob cannot account for most of Delta',
        f_all < 0.5 and f_win < 0.5, 'whole %.6f, below %.6f' % (f_all, f_win))
    arm('Ⓒ⓷ it is above 0.02 on at least one of the two, so the repair is worth 60 making',
        max(f_all, f_win) > 0.02, 'the larger is %.6f' % max(f_all, f_win))
    arm('Ⓒ⓸ the difference vector`s whitened cosine with Delta is NEGATIVE',
        c_all < 0.0, '%+.8f on the whole mask, %+.8f below ell 800' % (c_all, c_win))

    out = dict(revision='r7981', item='(3) the N_eff switch carried to the spectrum',
               point=dict(Sigma=SIG, H0=H0, Om=OM, ombh2=WB, ns=NS, tau=TAU),
               N_eff_reference=NEFF_REF, N_eff_instrument=NEFF_INSTRUMENT,
               sign_convention=('Delta is A*m_instrument - A_ref*reference, and the difference is '
                                '3.000 minus 3.044, so both are the instrument`s side minus this '
                                'seat`s; a positive cosine means the switch points along Delta'),
               bins=int(keep.sum()), window_bins=int(win.sum()), camb_solves=solves[0],
               norm_whitened=nrm, delta_norm_whitened=float(np.linalg.norm(dw_all)),
               norm_ratio_to_delta=float(np.linalg.norm(vw_all) / np.linalg.norm(dw_all)),
               fraction_whole_mask=f_all, fraction_below_800=f_win,
               cosine_whole_mask=c_all, cosine_below_800=c_win,
               own_share_by_block=shares,
               own_share_below_800=float(np.linalg.norm(vw_all[~hi]) / nrm),
               own_share_at_or_above_800=float(np.linalg.norm(vw_all[hi]) / nrm),
               seconds=time.time() - t0, arms_run=len(_ran), arms_failed=list(_bad))
    io.open(os.path.join(HERE, 'neff_on_the_spectrum.json'), 'w', encoding='utf-8').write(
        json.dumps(out, indent=2, sort_keys=True) + '\n')
    print('\n  %d read(s), %d failed; %d solve(s) in %.1f s'
          % (len(_ran), len(_bad), solves[0], out['seconds']))
    print('  written: neff_on_the_spectrum.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
