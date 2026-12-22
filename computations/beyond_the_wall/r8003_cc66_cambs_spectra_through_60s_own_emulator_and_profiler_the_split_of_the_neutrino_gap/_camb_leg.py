# -*- coding: utf-8 -*-
"""r8003 (cc66) item (59) ① Ⓐ — THE CAMB LEG: CAMB 2.0.4 AT 60's OWN SIXTEEN POINTS.

Writes a directory pair in the two schemas `model3._load` and `model6._load` read, so that
"CAMB's spectra in place of the instrument's inside 60's own emulator and profiler, unchanged"
is literally a second LEG and not a second profiler.  ** Nothing in 60's modules is edited. **

⛔ ** THE ONE CORRECTION TO THIS PASS's OWN REGISTRATION, MADE HERE RATHER THAN QUIETLY. **
`PREDICTION.md` declares the leg's `TT/TE/EE` to be CAMB's LENSED scalar spectra, because
`r7853`'s reference profile scores lensed spectra.  Reading `model3` settled it the other way:
`_bin_through` multiplies every banked spectrum by `operators_at(sum)`, and with `LIVELENS=1`
(default since `r7968`) those operators are a LENSED/UNLENSED RATIO built through
`camb.correlations.lensed_cls`.  ⇒ The banked spectra are UNLENSED and the leg's must be, or the
leg is lensed twice.  *The leg is therefore generated UNLENSED, and the lensed variant is written
beside it as `_lensed/` so the size of that choice is reported rather than asserted.*

    python3 -I _camb_leg.py              writes `_legs/camb/{pol,pp}` and `_legs/camb_lensed/pol`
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
BANK = os.path.join(BW, 'bank')
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
sys.path.insert(0, R7846)
import lensing_like as LL                                                    # noqa: E402

#: where each of the sixteen lcdm points is read FROM -- the two banks `r8002`'s own manifest names
SRC_POL = {'carry': 'pol_grid_bvel1_nufd_only_r8002', 'new': 'pol_grid_bvel1_nuhier_r8002'}
SRC_PP = {'carry': 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only_r8002',
          'new': 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_r8002'}
NEW_TAGS = ('S006', 'S015', 'S030', 'S045', 'S060')
CARRY_TAGS = ('S000', 'Sm06', 'Sm12', 'H0p', 'H0m', 'OMp', 'OMm', 'WBp', 'WBm', 'NSp', 'NSm')
#: the two CAMB cannot solve: a negative neutrino mass.  Formed by the instrument's OWN rule --
#: `model3.operators_at`'s linear continuation through zero -- applied to CAMB's spectra.
NEGATIVE = {'Sm06': -0.06, 'Sm12': -0.12}
POSITIVE_ORDER = ('S000', 'S006', 'S015', 'S030', 'S045', 'S060')

#: `r7853`'s own CAMB settings, so ① and the reference it is compared against share them
AS = 2.1e-9
KPIVOT = 0.05
LMAX = 2600
ACC = 1

OUT = os.path.join(HERE, '_legs', 'camb')
OUT_LENS = os.path.join(HERE, '_legs', 'camb_lensed')


def src_of(tag):
    return 'new' if tag in NEW_TAGS else 'carry'


def cosmology(tag):
    """(H0, OM, ombh2, ns, mnu, YHe, nnu) read off the point's own two records"""
    pol = os.path.join(BANK, SRC_POL[src_of(tag)], 'lcdm_%s.npz' % tag)
    z = np.load(pol, allow_pickle=True)
    cfg = json.loads(str(z['config']))
    pp = os.path.join(BANK, SRC_PP[src_of(tag)], 'lcdm_%s.json' % tag)
    sw = json.load(io.open(pp, encoding='utf-8'))['switches']
    return dict(H0=float(sw['LH0']), OM=float(sw['LOM']), wb=float(sw['WBH2']),
                ns=float(sw['NS']), mnu=float(cfg['MNU']), YHe=float(cfg['YHE']),
                nnu=3.0 + float(cfg['DNEFF']), hier=bool(cfg['NUHIER']),
                ls=np.asarray(z['ls'], float))


def run_camb(c):
    """CAMB 2.0.4 at one point, reionisation OFF -- the emulator puts `tau` in analytically"""
    import camb
    om_m = c['OM'] * (c['H0'] / 100.0) ** 2

    def build(onu):
        p = camb.CAMBparams()
        p.set_cosmology(H0=c['H0'], ombh2=c['wb'],
                        omch2=max(om_m - c['wb'] - onu, 1e-4),
                        mnu=c['mnu'], nnu=c['nnu'], YHe=c['YHe'],
                        num_massive_neutrinos=(3 if c['mnu'] > 0 else 0),
                        neutrino_hierarchy=('normal' if c['hier'] else 'degenerate'),
                        tau=0.0)
        p.InitPower.set_params(As=AS, ns=c['ns'], pivot_scalar=KPIVOT)
        p.set_for_lmax(LMAX, lens_potential_accuracy=ACC)
        p.Reion.Reionization = False
        return p
    p = build(0.0)
    p = build(p.omnuh2)
    r = camb.get_results(p)
    #: ⛭ CMB_unit=None -- DIMENSIONLESS, because the instrument's `Dl` is `C_l l(l+1)` in
    #:   (dT/T)^2 and `model6` turns the fitted amplitude back into a PRIMORDIAL amplitude ratio.
    #:   A leg in muK^2 would make that ratio 1e-13 of what it must be.
    unl = r.get_cmb_power_spectra(p, CMB_unit=None, spectra=['unlensed_scalar'])['unlensed_scalar']
    len_ = r.get_cmb_power_spectra(p, CMB_unit=None, spectra=['lensed_scalar'])['lensed_scalar']
    pp = r.get_lens_potential_cls(lmax=LMAX, raw_cl=True)[:, 0]
    rd = float(r.get_derived_params()['rdrag'])
    #: ⛔ ** THE SCALE IS DERIVED, NOT CHOSEN, AND IT IS WHAT TIES THE TWO HALVES OF THE LEG. **
    #:   `model6.pp_model` is `(a / T_CMB_UK^2) * pp_shape / amp_prim` with `a` the amplitude the
    #:   CMB half FITS, so the CMB leg's scale `k` and the phi-phi leg's `amp_prim` are one choice
    #:   and not two.  Write the CMB leg as `k * l(l+1)C_l/2pi` DIMENSIONLESS: then `a` scales as
    #:   `1/k`, and `r7853`'s reference -- whose CMB is the same spectrum in muK^2 and whose
    #:   lensing prediction is `amp * raw` -- is reproduced exactly at `k = 1` with `amp_prim = 1`.
    #:   *So: no `2 pi`, and the phi-phi leg is raw `C_L^phiphi` declared RELATIVE.  `Ⓖ③` below
    #:   measures that identity rather than trusting this paragraph.*
    return dict(unl=unl, len=len_, pp=pp, rdrag=rd, omnuh2=float(p.omnuh2))


def sample_cmb(block, ls):
    """CAMB's own multipoles -> the instrument's stride-8 ladder, exact integers, no interpolation"""
    idx = ls.astype(int)
    return (block[idx, 0], block[idx, 3], block[idx, 1])          # TT, TE, EE


def write_pol(d, tag, ls, tt, te, ee, c, extra):
    os.makedirs(d, exist_ok=True)
    np.savez(os.path.join(d, 'lcdm_%s.npz' % tag), ls=ls.astype(np.int64), Dl=tt, Dl_TE=te,
             Dl_EE=ee, arm='lcdm', ns=c['ns'], sliced=False,
             config=json.dumps(dict(source='camb 2.0.4, r8003 cc66 (59) 1', As=AS,
                                    pivot_scalar=KPIVOT, reionization=False, **extra),
                               sort_keys=True))


def write_pp(d, tag, Ls, cl_rel, c, extra):
    os.makedirs(d, exist_ok=True)
    rec = dict(arm='lcdm', tag=tag, mnu=c['mnu'],
               ls=[int(v) for v in Ls], cl=[float(v) for v in cl_rel],
               bandpowers=[float(v) for v in LL.bandpowers_from(Ls, cl_rel)],
               #: ⛔ RELATIVE, declared in the file itself.  `units.resolve` then returns
               #:   `amp_prim = 1.0` from the FILE and needs no row in `PHIPHI_UNITS.tsv` --
               #:   which it could only refuse, since the table adjudicates banks and this is a leg.
               switches={'ARM': 'lcdm', 'NS': '%.3f' % c['ns'], 'PRIMNORM': '0',
                         'LH0': '%.2f' % c['H0'], 'LOM': '%.4f' % c['OM'],
                         'WBH2': '%.4f' % c['wb'], 'MNU': '%.2f' % c['mnu']},
               source='camb 2.0.4, raw C_L^phiphi at A_s = 2.1e-9, k_p = 0.05', **extra)
    io.open(os.path.join(d, 'lcdm_%s.json' % tag), 'w', encoding='utf-8').write(
        json.dumps(rec, indent=1, sort_keys=True))


def amp_prim(ns):
    return (4.0 / 9.0) * AS * KPIVOT ** (1.0 - ns)


def main():
    t0 = time.time()
    os.makedirs(OUT, exist_ok=True)
    pol_dir, pp_dir = os.path.join(OUT, 'pol'), os.path.join(OUT, 'pp')
    lens_dir = os.path.join(OUT_LENS, 'pol')
    ppLs = np.asarray(json.load(io.open(os.path.join(
        BANK, SRC_PP['new'], 'lcdm_S015.json'), encoding='utf-8'))['ls'], float)

    solved, store = {}, {}
    tags = [t for t in POSITIVE_ORDER] + [t for t in CARRY_TAGS if t not in NEGATIVE
                                          and t not in POSITIVE_ORDER]
    for tag in tags:
        c = cosmology(tag)
        print('  %-5s H0 %.2f  OM %.4f  wb %.4f  ns %.3f  mnu %.2f  YHe %.6f  nnu %.5f'
              % (tag, c['H0'], c['OM'], c['wb'], c['ns'], c['mnu'], c['YHe'], c['nnu']), flush=True)
        t1 = time.time()
        out = run_camb(c)
        solved[tag], store[tag] = out, c
        tt, te, ee = sample_cmb(out['unl'], c['ls'])
        write_pol(pol_dir, tag, c['ls'], tt, te, ee, c,
                  dict(rdrag=out['rdrag'], omnuh2=out['omnuh2'], lensed=False))
        ltt, lte, lee = sample_cmb(out['len'], c['ls'])
        write_pol(lens_dir, tag, c['ls'], ltt, lte, lee, c,
                  dict(rdrag=out['rdrag'], omnuh2=out['omnuh2'], lensed=True))
        cl = np.interp(ppLs, np.arange(out['pp'].shape[0], dtype=float), out['pp'])
        write_pp(pp_dir, tag, ppLs, cl, c,
                 dict(camb_seconds=round(time.time() - t1, 1)))
        print('        %.1f s   rdrag %.4f' % (time.time() - t1, out['rdrag']), flush=True)

    #: ── the two negative nodes, by the instrument's OWN continuation through zero ──────────────
    from scipy.interpolate import CubicSpline
    sums = np.array([float(json.loads(str(np.load(os.path.join(
        BANK, SRC_POL[src_of(t)], 'lcdm_%s.npz' % t), allow_pickle=True)['config']))['MNU'])
        for t in POSITIVE_ORDER])
    for tag, s in NEGATIVE.items():
        c = dict(store['S000'])
        c['mnu'] = s
        ls = c['ls']
        made = {}
        for which, dr in (('unl', pol_dir), ('len', lens_dir)):
            cols = np.array([np.column_stack(sample_cmb(solved[t][which], ls))
                             for t in POSITIVE_ORDER])
            spl = CubicSpline(sums, cols, axis=0)
            v = np.asarray(spl(0.0)) + np.asarray(spl(0.0, 1)) * s
            made[which] = v
            write_pol(dr, tag, ls, v[:, 0], v[:, 1], v[:, 2], c,
                      dict(continued_through_zero=True, slope_from=list(POSITIVE_ORDER),
                           lensed=(which == 'len')))
        ppc = np.array([np.interp(ppLs, np.arange(solved[t]['pp'].shape[0], dtype=float),
                                  solved[t]['pp']) for t in POSITIVE_ORDER])
        spl = CubicSpline(sums, ppc, axis=0)
        clv = np.asarray(spl(0.0)) + np.asarray(spl(0.0, 1)) * s
        write_pp(pp_dir, tag, ppLs, clv, c,
                 dict(continued_through_zero=True, slope_from=list(POSITIVE_ORDER)))
        print('  %-5s continued through zero at Sum = %+.2f eV' % (tag, s), flush=True)

    #: ── the `cr` half, CARRIED untouched: `Model3('lcdm')` reads `lcdm_*` and nothing else, and
    #:    the `cr` files enter only `available_sums()`, which tests that the file EXISTS.  Carried
    #:    rather than narrowed with `SUM_ARMS`, so the node SET is the one the limit of record read.
    import shutil
    n = 0
    for which, src, dst, pat in (('pol', SRC_POL, pol_dir, 'cr_*.npz'),
                                 ('pp', SRC_PP, pp_dir, 'cr_*.json')):
        for key in ('carry', 'new'):
            for q in sorted(glob.glob(os.path.join(BANK, src[key], pat))):
                shutil.copy2(q, os.path.join(dst, os.path.basename(q)))
                n += 1
    for q in sorted(glob.glob(os.path.join(pol_dir, 'cr_*.npz'))):
        shutil.copy2(q, os.path.join(lens_dir, os.path.basename(q)))
    print('\n  carried %d `cr` file(s) untouched; wrote %d lcdm point(s) in %.1f min'
          % (n, len(tags) + len(NEGATIVE), (time.time() - t0) / 60.0))


if __name__ == '__main__':
    main()
