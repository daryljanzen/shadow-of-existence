# -*- coding: utf-8 -*-
"""r8013 (cc66) ②ᶜ -- AN UNREGISTERED DIAGNOSTIC: THE TWO ARMS OF THE REPAIRED LEG WERE BANKED AT
DIFFERENT N_eff, AND THAT IS WHERE MOST OF δ_cr COMES FROM.

⚠ **THIS IS A DIAGNOSTIC AND CARRIES NO REGISTERED BAR.**  It is reported exactly as `r8013`'s ②ᵇ
leave-one-out was: it was not predicted in `PREDICTION.md`, so nothing here is adjudicated HELD or
REFUTED.  It exists because ② could not be measured without it.

** HOW IT WAS FOUND. **  ② expands δ_cr on the `Σ = 0` stencil and reads it at 60's `r8014` `cr`
`Σ = 0.30` directions.  The expansion missed by ≈ 0.95 σ at ALL EIGHT points, and the miss was the
SAME VECTOR at all four parameter directions -- pairwise correlation 0.98 to 0.9999, each within
0.02-0.22 σ of their common mean, whose own size is 0.9705 σ in max and 0.2980 σ rms.  A response
that does not depend on WHICH parameter moved is not a parameter response; and the even part of the
CONTROL (live CAMB, the same code both times) shows nothing of the kind -- 1.2262 / 0.3809 / 0.0930 /
0.0101 σ at `Σ = 0.30`, matching its own `Σ = 0` values to three digits.  So the offset is on the
instrument's side, between two of its legs.

** WHAT THE RECORDS SAY.**  Each banked `.npz` carries its own `config` blob.  Read out, in
`r8002`'s repaired leg -- the grid the limit of record was read on, and the grid item ① measured
δ_cr on -- the two arms do not share a setting:

    lcdm_S000, lcdm_S030, lcdm_H0p   DNEFF = 0.04437234493939579   YHE = 0.2456699685624532
    cr_S000,   cr_S030,   cr_H0p     DNEFF = None                  YHE = None

and 60's own banks are both at the `lcdm` value: `r8008`'s `lcdm` directions at `Σ = 0.30` carry
`DNEFF = 0.04437…`, and `r8014`'s `cr` directions at `Σ = 0.30` carry `DNEFF = 0.04437…` as well.
**So 60's new `cr` bank closes a mismatch that the repaired leg's `cr` arm carries and its `lcdm`
arm does not.**

** WHY IT MATTERS FOR δ. **  `_live.solve` calls `camb.set_cosmology` without `nnu` or `YHe`, so the
control is at CAMB's defaults, measured here as `nnu = 3.0440` and `YHe = 0.245338` at the `cr`
centre -- i.e. CAMB is at ΔN_eff = 0.044, exactly where the repaired leg's `lcdm` arm and both of
60's banks sit, and NOT where the repaired leg's `cr` arm sits.  This file measures what that is
worth by moving the control and nothing else.

    python3 _cfg.py             writes `legs_cr.json`
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R02 = glob.glob(os.path.join(BW, 'r8002_60_*'))[0]
LEG = os.path.join(R02, '_legs', 'repaired')
os.environ.setdefault('POL_DIR', os.path.join(LEG, 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(LEG, 'pp_full'))
for p in (glob.glob(os.path.join(BW, 'r8005_cc66_*'))[0],
          glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0],
          glob.glob(os.path.join(BW, 'r7846_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7842_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7749_70_*'))[0]):
    sys.path.insert(0, p)
import camb                                                                  # noqa: E402

import _live as LV                                                           # noqa: E402
import model3 as M3                                                          # noqa: E402
import model6 as M6                                                          # noqa: E402
import profile_likeforlike as PL                                             # noqa: E402
import score_ttteee as SC                                                    # noqa: E402

KEYS4 = ('H0', 'OM', 'WB', 'NS')
#: what ① measured at the `cr` centre on the repaired leg, carried for the comparison
D_CR_CENTRE_SIGMA, D_CR_CENTRE_CHI2 = 0.8471, 53.496


def cfg_of(path):
    z = np.load(path, allow_pickle=True)
    return json.loads(str(z['config'].item()))


def main():
    print(__doc__)
    print('=' * 104)
    mod = M6.Model6('cr')
    ok = mod.cmb.ok
    F, dat = mod.cmb.F, mod.cmb.d
    sig = np.sqrt(np.diag(SC.COV))[ok]
    lad = LV._LADDER
    C = dict(M3.ARMS['cr']['centre'])
    tau = PL.X0[4]

    #: ── ⒜ the banked settings, read out of the records themselves ────────────────────────────
    want = [('repaired leg, lcdm', os.path.join(LEG, 'pol_full', 'lcdm_S030.npz')),
            ('repaired leg, cr', os.path.join(LEG, 'pol_full', 'cr_S030.npz')),
            ("60's r8008 lcdm dirs",
             os.path.join(BW, 'bank', 'pol_grid_bvel1_nuhier_dirs_S030_r8008', 'lcdm_H0p_S030.npz')),
            ("60's r8014 cr dirs",
             os.path.join(BW, 'bank', 'pol_grid_bvel1_nuhier_crdirs_S030_r8014', 'cr_H0p_S030.npz'))]
    banked = []
    print('\n  ── ⒜ WHAT EACH BANK RECORDS FOR ITSELF ' + '─' * 62)
    print('  %-24s %-24s %-22s' % ('bank', 'DNEFF', 'YHE'))
    for name, path in want:
        if not os.path.exists(path):
            print('  %-24s %s' % (name, '<absent>'))
            continue
        c = cfg_of(path)
        banked.append(dict(bank=name, file=os.path.basename(path),
                           DNEFF=c.get('DNEFF'), YHE=c.get('YHE'), MNU=c.get('MNU'),
                           instrument_blob=c.get('instrument_blob')))
        print('  %-24s %-24s %-22s' % (name, c.get('DNEFF'), c.get('YHE')))

    lcdm_dneff = next(b['DNEFF'] for b in banked if b['bank'] == 'repaired leg, lcdm')
    cr_dneff = next(b['DNEFF'] for b in banked if b['bank'] == 'repaired leg, cr')
    cr30_dneff = next(b['DNEFF'] for b in banked if b['bank'] == "60's r8014 cr dirs")
    split = (lcdm_dneff != cr_dneff)
    closed = (cr30_dneff == lcdm_dneff)
    print('\n  the repaired leg banks its two arms at DIFFERENT DNEFF: %s' % ('YES' if split else 'no'))
    print("  60's r8014 cr bank sits at the lcdm/CAMB value: %s" % ('YES' if closed else 'no'))

    #: ── ⒝ what the control's own N_eff is, and what moving it costs ─────────────────────────
    print('\n  ── ⒝ MOVING THE CONTROL AND NOTHING ELSE, AT THE CR CENTRE ' + '─' * 42)

    def solve(nnu=None, yhe=None):
        om_m = C['OM'] * (C['H0'] / 100.0) ** 2

        def build(onu):
            p = camb.CAMBparams()
            kw = {}
            if nnu is not None:
                kw['nnu'] = nnu
            if yhe is not None:
                kw['YHe'] = yhe
            p.set_cosmology(H0=C['H0'], ombh2=C['WB'], omch2=max(om_m - C['WB'] - onu, 1e-4),
                            mnu=0.0, num_massive_neutrinos=3, neutrino_hierarchy='normal',
                            tau=tau, **kw)
            p.InitPower.set_params(As=2.1e-9, ns=C['NS'])
            p.set_for_lmax(LV.LMAX, lens_potential_accuracy=LV.ACC)
            return p
        p = build(0.0)
        p = build(p.omnuh2)
        r = camb.get_results(p)
        cl = r.get_cmb_power_spectra(p, CMB_unit='muK', spectra=['lensed_scalar'])['lensed_scalar']
        ls = np.arange(cl.shape[0], dtype=float)
        m = SC.bin_three(lad, np.interp(lad, ls, cl[:, 0]), np.interp(lad, ls, cl[:, 3]),
                         np.interp(lad, ls, cl[:, 1]))[ok]
        return m, float(p.num_nu_massless + p.num_nu_massive), float(p.YHe)

    def amp(m):
        den = float(m @ F @ m)
        return float(m @ F @ dat) / den if den > 0 else float('nan')

    base, nnu0, yhe0 = solve()
    print('  CAMB default at the cr centre: nnu = %.4f, YHe = %.6f' % (nnu0, yhe0))
    moves = []
    for lbl, nnu, yhe in (('N_eff 3.044 -> 3.0', 3.0, None),
                          ('YHe -> the cr bank\'s 0.2453371', None, 0.24533711619192264),
                          ('both', 3.0, 0.24533711619192264)):
        m, n, y = solve(nnu, yhe)
        d = amp(base) * base - amp(m) * m
        row = dict(move=lbl, nnu=n, yhe=y, max_sigma=float(np.max(np.abs(d) / sig)),
                   chi2=float(d @ F @ d))
        row['share_of_delta_max'] = row['max_sigma'] / D_CR_CENTRE_SIGMA
        row['share_of_delta_chi2'] = row['chi2'] / D_CR_CENTRE_CHI2
        moves.append(row)
        print('  %-34s nnu = %.4f  YHe = %.6f  ->  max|Δ|/σ = %8.4f   chi2 = %10.3f'
              % (lbl, n, y, row['max_sigma'], row['chi2']))
    neff = moves[0]
    print('\n  against δ_cr at the cr centre (%.4f σ, %.3f χ²): the N_eff mismatch ALONE is '
          '%.1f%% of the max norm and %.1f%% of the χ²'
          % (D_CR_CENTRE_SIGMA, D_CR_CENTRE_CHI2,
             100.0 * neff['share_of_delta_max'], 100.0 * neff['share_of_delta_chi2']))

    #: ── ⒞ δ_cr where the setting IS matched: 60's eight r8014 points ────────────────────────
    P = json.load(io.open(os.path.join(HERE, 'delta_cr.json'), encoding='utf-8'))['points']
    matched = ['%s%s_S030' % (k, s) for k in KEYS4 for s in ('p', 'm')]
    unmatched = ['%s%s' % (k, s) for k in KEYS4 for s in ('p', 'm')]
    print('\n  ── ⒞ δ_cr AT A MATCHED SETTING AGAINST δ_cr AT A SPLIT ONE ' + '─' * 42)
    agg = {}
    for lbl, keys in (('matched (60 r8014, Σ = 0.30)', matched),
                      ('split (repaired leg, Σ = 0)', unmatched)):
        ms = [P[k]['max_sigma'] for k in keys if k in P]
        c2 = [P[k]['chi2_delta'] for k in keys if k in P]
        rms = [float(np.sqrt(np.mean((np.asarray(P[k]['delta_cmb'], float) / sig) ** 2)))
               for k in keys if k in P]
        agg[lbl] = dict(n=len(ms), max_sigma_lo=min(ms), max_sigma_hi=max(ms),
                        chi2_lo=min(c2), chi2_hi=max(c2), rms_lo=min(rms), rms_hi=max(rms))
        print('  %-30s n = %d   max|δ|/σ in [%.4f, %.4f]   χ² in [%.3f, %.3f]   rms/σ in '
              '[%.4f, %.4f]' % (lbl, len(ms), min(ms), max(ms), min(c2), max(c2),
                                min(rms), max(rms)))

    out = dict(revision='r8013', arm='cr', diagnostic=True, registered_bar=False,
               item='②ᶜ the repaired leg banks its two arms at different N_eff',
               banked=banked, arms_split=bool(split), r8014_closes_it=bool(closed),
               camb_default=dict(nnu=nnu0, yhe=yhe0), moves=moves,
               delta_cr_centre=dict(max_sigma=D_CR_CENTRE_SIGMA, chi2=D_CR_CENTRE_CHI2),
               matched_vs_split=agg)
    with io.open(os.path.join(HERE, 'legs_cr.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    print('\n  written: legs_cr.json')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
