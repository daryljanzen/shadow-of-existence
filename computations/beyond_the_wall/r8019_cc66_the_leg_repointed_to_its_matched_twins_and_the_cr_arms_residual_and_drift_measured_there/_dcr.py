# -*- coding: utf-8 -*-
"""r8019 (cc66) (65) ② -- δ_cr AT THE MATCHED N_eff, THE SAME FOURTEEN POINTS, THE SAME READER.

Order `r8019` (69) item `(65)` `②`: run `(64)` AS REGISTERED on the repointed leg.  `(64)`'s
register is `r8017_cc66_*/PREDICTION.md` at commit `5bf9f182f`, written before a line of this
existed; 69 forbade re-registering it, so nothing here re-words a bar.

** WHAT IS DIFFERENT FROM `r8013`, AND IT IS NOT THIS FILE. **  Only the leg underneath.  `(65)`
`①` repointed `r8002`'s `_leg.py` onto the `_r8002` twins, so `POL_DIR` and `PPGRID` -- unchanged
below -- now resolve to a `cr` arm banked at `DNEFF = 0.04437234493939579` on the same instrument
blob as its `lcdm` partner, where `r8013` read one at `DNEFF = None`.  The reader is `r8013`'s
verbatim but for this docstring, the revision string and the record directory, because `(64)`'s
READING ② says the definitions carry over unchanged and a second spelling of a measurement is how
two numbers come to be compared that were never the same quantity.

** THE MATCHED SET IS SIXTEEN TAGS, NOT A FOURTEEN-POINT REBANK. **  `r8018` `⓪ᵈ` (60) measured that
the ordered fourteen on one rung CANNOT be solved -- `ACOUSTIC_two_arm.py:1082` refuses `NUHIER=1`
with `MNU == 0` -- and that all sixteen tags the leg needs already sat matched in tracked banks.  So
`(64)` `①`'s condition is met by a repoint at ZERO solves rather than by a new grid, and the
fourteen CAMB can be solved at are the same fourteen, for the same reason: `Sm06` and `Sm12` are
negative sums.

** WHAT δ_cr IS, AND WHY IT IS A DIFFERENCE AND NOT A RATIO. **  The order says *"as a ratio at the
same sum, as 60 said"*.  `(62)` ⒤ had already rejected the multiplicative reading STRUCTURALLY: a
fractional series divides by a base that a residual crosses zero inside, and on `lcdm` that reading
missed by 17.2773 data sigmas against the absolute reading's 0.2722.  So the primary quantity here is
the same difference `(62)` built, after each side is put on the data's own scale by
`score_ttteee`'s single closed-form amplitude,

    δ_b  ≡  A_cr · m_cr,b  −  A_camb · m_camb,b                 (555 kept bins, muK^2)

** and the ratio is reported beside it rather than set aside ** -- per bin, as a band over the kept
set, and with the count of bins whose CAMB denominator is within one sigma of zero, where a ratio
says nothing.  Both are in every record.

** WHY FOURTEEN AND NOT SIXTEEN. **  `r8002`'s leg banks `cr` at `Sm12 Sm06 S000 S006 S015 S030
S045 S060` and at the eight directions at `Σ = 0`.  `Sm06` and `Sm12` are NEGATIVE sums; CAMB 2.0.4
has no negative neutrino mass, so δ cannot be formed there at all.  Registered in writing, not
skipped quietly.

** THE CR CENTRE IS NOT THE LCDM CENTRE. **  `model3.ARMS['cr']['centre']` is `refit.CENTRE` --
`H0 = 68.570730, Om = 0.291246, wb = 0.021643, ns = 1.015066` -- and `refit.STEP` is shared with
`lcdm`.  `amp_prim` for `cr` is `9.764232106803493e-10`.  CAMB is solved at the `cr` point's OWN
physical parameters, which is what "identical physical parameters" means: the comparison is the
arm's physics against LCDM's at the same numbers, not against a different cosmology.

    python3 _dcr.py           writes `delta_cr.json`, one resumable record per point in `_d65/`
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
R05 = glob.glob(os.path.join(BW, 'r8005_cc66_*'))[0]
R53 = glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0]
R46 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
R42 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R49 = glob.glob(os.path.join(BW, 'r7749_70_*'))[0]

#: the leg `r8002`'s own `_leg.py` assembled -- the grid the limit of record was read on
LEG = os.path.join(R02, '_legs', 'repaired')
os.environ.setdefault('POL_DIR', os.path.join(LEG, 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(LEG, 'pp_full'))

for p in (R05, R53, R46, R42, R49):
    sys.path.insert(0, p)
import _live as LV                                                           # noqa: E402
import lensing_like as LL                                                    # noqa: E402
import model3 as M3                                                          # noqa: E402
import model6 as M6                                                          # noqa: E402
import profile_likeforlike as PL                                             # noqa: E402
import refit as R                                                            # noqa: E402
import score_ttteee as SC                                                    # noqa: E402

ARM = 'cr'
OUT = os.path.join(HERE, '_d65')
KEYS4 = ('H0', 'OM', 'WB', 'NS')
TAU = PL.X0[4]
T2 = M6.T_CMB_UK ** 2
#: 60's `cr` directions re-solved at `Sum = 0.30`, if `r8014` has landed; read by NAME, so ② needs
#: no change here when it does
CR30 = [os.path.join(BW, 'bank', d) for d in
        ('pol_grid_bvel1_nuhier_cr_dirs_S030_r8014', 'pol_grid_bvel1_nuhier_dirs_S030_cr_r8014')]


def centre():
    return dict(M3.ARMS[ARM]['centre'])


def cr30_dirs():
    """the `(pol, pp)` pair of 60's `cr` `Σ = 0.30` bank, or `(None, None)` until `r8014` lands"""
    for p in CR30:
        if os.path.isdir(p):
            q = p.replace('pol_grid_bvel1', 'phiphi_grid_eta4000_bvel1_primnorm1')
            if os.path.isdir(q):
                return (p, q)
    for p in sorted(glob.glob(os.path.join(BW, 'bank', 'pol_grid*cr*S030*'))):
        q = p.replace('pol_grid_bvel1', 'phiphi_grid_eta4000_bvel1_primnorm1')
        if os.path.isdir(q):
            return (p, q)
    return (None, None)


def points():
    """the fourteen banked `cr` cosmologies CAMB can be solved at, with offsets in GRID STEPS"""
    out = []
    for tag, s in (('S000', 0.00), ('S006', 0.06), ('S015', 0.15),
                   ('S030', 0.30), ('S045', 0.45), ('S060', 0.60)):
        out.append(dict(key=tag, pol=tag, pp=tag, sum=s, off={}, where='sum node',
                        pol_dir=os.environ['POL_DIR'], pp_dir=os.environ['PPGRID']))
    for k in KEYS4:
        for sg, v in (('p', +1.0), ('m', -1.0)):
            out.append(dict(key='%s%s' % (k, sg), pol='%s%s' % (k, sg), pp='%s%s' % (k, sg),
                            sum=0.00, off={k: v}, where='direction at Sum = 0',
                            pol_dir=os.environ['POL_DIR'], pp_dir=os.environ['PPGRID']))
    pol30, pp30 = cr30_dirs()
    if pol30:
        for k in KEYS4:
            for sg, v in (('p', +1.0), ('m', -1.0)):
                out.append(dict(key='%s%s_S030' % (k, sg), pol='%s%s_S030' % (k, sg),
                                pp='%s%s_S030' % (k, sg), sum=0.30, off={k: v},
                                where='direction re-solved at Sum = 0.30 (60, r8014)',
                                pol_dir=pol30, pp_dir=pp30))
    return out


def excluded():
    """said out loud, so the count is never read as a silent omission"""
    return [dict(tag='Sm06', sum=-0.06, why='negative sum: CAMB 2.0.4 has no negative mnu'),
            dict(tag='Sm12', sum=-0.12, why='negative sum: CAMB 2.0.4 has no negative mnu')]


def physical(off, s):
    """the point's own physical parameters: the `cr` centre plus the offsets, in grid STEPS"""
    p = centre()
    for k, v in off.items():
        p[k] = p[k] + float(v) * R.STEP[k]
    return (p['H0'], p['OM'], p['WB'], p['NS'], TAU, float(s))


def _load_pol(d, tag):
    z = np.load(os.path.join(d, '%s_%s.npz' % (ARM, tag)), allow_pickle=True)
    return (np.asarray(z['ls'], float), np.asarray(z['Dl'], float),
            np.asarray(z['Dl_TE'], float), np.asarray(z['Dl_EE'], float))


def _load_pp(d, tag):
    j = json.load(io.open(os.path.join(d, '%s_%s.json' % (ARM, tag)), encoding='utf-8'))
    return np.asarray(j['bandpowers'], float)


def _amp(m, F, d):
    """`score_ttteee`'s own closed form, one amplitude across the kept bins"""
    den = float(m @ F @ m)
    return float(m @ F @ d) / den if den > 0 else float('nan')


def _ratio(a, b, sig):
    """the order's ratio reading, with the bins where a denominator says nothing counted, not hidden

    A ratio of two spectra is only meaningful where the denominator is away from zero.  `TE` crosses
    zero inside the kept set, so the band is reported over the bins whose CAMB value exceeds its own
    data sigma, and the rest are COUNTED rather than averaged in.
    """
    ok = np.abs(b) > sig
    r = np.full(len(a), np.nan)
    r[ok] = a[ok] / b[ok]
    fin = r[np.isfinite(r)]
    return dict(n_usable=int(ok.sum()), n_near_zero=int((~ok).sum()),
                lo=float(np.min(fin)) if fin.size else None,
                hi=float(np.max(fin)) if fin.size else None,
                median=float(np.median(fin)) if fin.size else None,
                max_abs_dev=float(np.max(np.abs(fin - 1.0))) if fin.size else None,
                per_bin=[float(v) if np.isfinite(v) else None for v in r])


def main():
    print(__doc__)
    print('=' * 104)
    os.makedirs(OUT, exist_ok=True)

    mod = M6.Model6(ARM)
    ok = mod.cmb.ok
    F, dat = mod.cmb.F, mod.cmb.d
    sig = np.sqrt(np.diag(SC.COV))[ok]
    bp_sig = np.sqrt(np.diag(LL.COV))
    pol30, _ = cr30_dirs()
    print('\n  arm = %s   centre = %s' % (ARM, centre()))
    print('  the kept set: %d of %d bins; the lensing half: %d bandpowers'
          % (int(ok.sum()), int(SC.NBIN), int(LL.NBP)))
    print('  amp_prim = %.9g   units = %s   tau = %.3f' % (mod.pp_amp_prim, mod.pp_units, TAU))
    for e in excluded():
        print('  [excluded] cr_%-5s sum = %+.2f -- %s' % (e['tag'], e['sum'], e['why']))
    print("  60's cr Sum = 0.30 bank (r8014): %s"
          % (os.path.basename(pol30) if pol30 else 'NOT LANDED -- ② stays NOT MEASURED'))

    recs = {}
    for pt in points():
        f = os.path.join(OUT, '%s.json' % pt['key'])
        if os.path.exists(f):
            recs[pt['key']] = json.load(io.open(f, encoding='utf-8'))
            print('  [skip] %-12s already measured' % pt['key'])
            continue
        h0, om, wb, ns, tau, s = physical(pt['off'], pt['sum'])

        #: the INSTRUMENT'S CR ARM, binned through the operator at its own sum and offset
        ops = M3.operators_at(s, dict(pt['off'])) if pt['off'] else M3.operators_at(s)
        m_inst = M3._bin_through(ops, *_load_pol(pt['pol_dir'], pt['pol']))[ok]
        #: live CAMB-LCDM at the identical physical parameters, on the banked ladder
        ls, Dtt, Dte, Dee, raw, rd = LV.solve(h0, om, wb, ns, tau, s)
        lad = LV._LADDER
        m_camb = SC.bin_three(lad, np.interp(lad, ls, Dtt), np.interp(lad, ls, Dte),
                              np.interp(lad, ls, Dee))[ok]

        masks = LV.score_two_masks(ls, Dtt, Dte, Dee)
        A_i, A_c = _amp(m_inst, F, dat), _amp(m_camb, F, dat)
        d_cmb = A_i * m_inst - A_c * m_camb
        #: the lensing half, absolute on both sides, `a` the arm's OWN amplitude, HALVED exactly as
        #: `limits_nuhier._mod()` halves it for the limit of record
        a = A_i / 2.0
        shape = _load_pp(pt['pp_dir'], pt['pp'])
        bp_inst = (a / T2) * np.exp(2.0 * tau) / mod.pp_amp_prim * shape
        bp_camb = LL.bandpowers_from(np.arange(len(raw), dtype=float), raw)
        d_lens = bp_inst - bp_camb

        rec = dict(key=pt['key'], arm=ARM, where=pt['where'], sum=s, off=dict(pt['off']),
                   phys=[h0, om, wb, ns, tau, s], rdrag=rd,
                   amp_inst=A_i, amp_camb=A_c, amp_ratio=A_i / A_c,
                   m_inst=[float(v) for v in m_inst], m_camb=[float(v) for v in m_camb],
                   delta_cmb=[float(v) for v in d_cmb],
                   ratio_cmb=_ratio(A_i * m_inst, A_c * m_camb, sig),
                   bp_inst=[float(v) for v in bp_inst], bp_camb=[float(v) for v in bp_camb],
                   delta_lens=[float(v) for v in d_lens],
                   ratio_lens=[float(x / y) if y else None for x, y in zip(bp_inst, bp_camb)],
                   max_sigma=float(np.max(np.abs(d_cmb) / sig)),
                   chi2_delta=float(d_cmb @ F @ d_cmb),
                   max_bp_sigma=float(np.max(np.abs(d_lens) / bp_sig)),
                   masks=masks)
        with io.open(f, 'w', encoding='utf-8') as fh:
            fh.write(json.dumps(rec, indent=1, sort_keys=True))
        recs[pt['key']] = rec
        print('  [done] %-12s  max|d|/sigma = %9.4f   chi2(d) = %14.3f   max|d_pp|/sigma = %8.4f'
              % (pt['key'], rec['max_sigma'], rec['chi2_delta'], rec['max_bp_sigma']))

    out = dict(revision='r8019', arm=ARM,
               item='(65) ② = (64) ① δ_cr at the MATCHED N_eff, cr arm − CAMB-LCDM, same reader',
               definition='delta_b = A_cr * m_cr,b - A_camb * m_camb,b on the 555 kept bins',
               kept_bins=int(ok.sum()), bandpowers=int(LL.NBP), tau=TAU, centre=centre(),
               step=dict(R.STEP), amp_prim=float(mod.pp_amp_prim), units=mod.pp_units,
               excluded=excluded(), cr_S030_bank=(os.path.basename(pol30) if pol30 else None),
               points={k: v for k, v in recs.items()})
    with io.open(os.path.join(HERE, 'delta_cr.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    print('\n  %d point(s) measured on the cr arm' % len(recs))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
