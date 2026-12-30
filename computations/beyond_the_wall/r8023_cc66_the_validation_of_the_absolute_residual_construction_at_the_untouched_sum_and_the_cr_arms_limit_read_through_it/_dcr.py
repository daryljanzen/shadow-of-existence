# -*- coding: utf-8 -*-
"""r8023 (cc66) (66) ① -- δ_cr AT 60's Σ = 0.15 DIRECTIONS AND AT ITS TWO NEW LADDER NODES.

Order `r8023` (69) item `(66)`: *"Your order is (66) ① then ②, unchanged: the validation as
registered, then, only if it passes, the CR arm of record's 95 per cent limit."*  The register is
`r8021_cc66_*/PREDICTION.md` at `d91042ec2`, written before a line of this existed and before 60's
first Σ = 0.15 point landed; nothing here re-words a bar, exactly as `(64)`'s READING ② and `r8019`
required of the same pattern one order ago.

** WHAT IS NEW, AND IT IS THE BANK AND NOT THE DEFINITIONS. **  `r8022` (60) banked twenty points:
the eight `cr` directions at `Σ = 0.15` on both legs, and sum nodes at `Σ = 0.375` and `Σ = 0.525`.
This reader is `r8019/_dcr.py`'s verbatim but for this docstring, the revision string, the record
directory, and the two bank resolvers below, which find 60's new grids BY NAME on the same glob
discipline the `Σ = 0.30` resolver already used.

** δ IS THE SAME DIFFERENCE AT EVERY POINT. **

    δ_b  ≡  A_cr · m_cr,b  −  A_camb · m_camb,b                 (555 kept bins, muK^2)

and the lensing half is halved exactly as `limits_nuhier._mod()` halves it for the limit of record.

** WHAT ① COSTS AND WHAT ② COSTS. **  ① is the eight `*_S015` direction records: **8 live CAMB
solves**, exactly as the register costed it.  The two `S0375`/`S0525` node records are ②'s
preparation, not ①'s, and are marked so in the record's `item` field; they extend the Σ ladder the
limit is read on and no coefficient of the construction sees them.  Forming δ at a node reads no
limit, so they are solved here whatever ① returns.  The fourteen `r8019` points are re-solved rather
than copied, so every record in this revision was measured by this revision.

    python3 _dcr.py           writes `delta_cr.json`, one resumable record per point in `_d66/`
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

#: ⛭ the arm is a PARAMETER so the `lcdm` CONTROL goes through this same reader rather than a
#:   second spelling of it.  `(66)` ② requires the control "through the same construction", and a
#:   second reader is how two numbers come to be compared that were never the same quantity.
#:   Default `cr`, so ①'s run and its records are untouched.
ARM = os.environ.get('DELTA_ARM', 'cr')
OUT = os.path.join(HERE, '_d66' if ARM == 'cr' else '_d66_%s' % ARM)
KEYS4 = ('H0', 'OM', 'WB', 'NS')
TAU = PL.X0[4]
T2 = M6.T_CMB_UK ** 2
#: the six Σ nodes the REGISTER's base spline is defined over.  `(66)` READING ② pins it: "δ_base
#: the cubic spline of δ over the six banked Σ nodes".  60's two new nodes do NOT enter it.
SUM6 = (('S000', 0.00), ('S006', 0.06), ('S015', 0.15),
        ('S030', 0.30), ('S045', 0.45), ('S060', 0.60))
#: 60's two new `cr` sum nodes (`r8022` ⓪ᵃ), for ②'s ladder only
NEW_NODES = (('S0375', 0.375), ('S0525', 0.525))


def centre():
    return dict(M3.ARMS[ARM]['centre'])


def _twin(p):
    """the `phiphi` twin of a `pol` bank, or `None` if it is not there"""
    q = p.replace('pol_grid_bvel1', 'phiphi_grid_eta4000_bvel1_primnorm1')
    return q if os.path.isdir(q) else None


def dirs_at(tag):
    """the `(pol, pp)` pair of 60's `cr` direction bank at one sum tag, read BY NAME

    `r8014` spelled the bank `..._cr_dirs_S030_...` and `r8022` spells it `..._crdirs_S015_...`, so
    the resolver globs on the SUM TAG and on `cr` rather than on either spelling, and requires the
    `phiphi` twin to exist before it returns anything.
    """
    for p in sorted(glob.glob(os.path.join(BW, 'bank', 'pol_grid*cr*dirs*_%s_*' % tag))) \
            + sorted(glob.glob(os.path.join(BW, 'bank', 'pol_grid*cr*%s*' % tag))):
        if 'dirs' in os.path.basename(p) and _twin(p):
            return (p, _twin(p))
    return (None, None)


def nodes_bank():
    """the `(pol, pp)` pair of 60's `cr` NODE bank (`S0375`, `S0525`), read by name"""
    for p in sorted(glob.glob(os.path.join(BW, 'bank', 'pol_grid*cr*nodes*'))):
        if _twin(p):
            return (p, _twin(p))
    return (None, None)


def points():
    """every banked `cr` cosmology CAMB can be solved at, with offsets in GRID STEPS"""
    out = []
    for tag, s in SUM6:
        out.append(dict(key=tag, pol=tag, pp=tag, sum=s, off={}, where='sum node',
                        item='the register\'s base ladder', pol_dir=os.environ['POL_DIR'],
                        pp_dir=os.environ['PPGRID']))
    for k in KEYS4:
        for sg, v in (('p', +1.0), ('m', -1.0)):
            out.append(dict(key='%s%s' % (k, sg), pol='%s%s' % (k, sg), pp='%s%s' % (k, sg),
                            sum=0.00, off={k: v}, where='direction at Sum = 0',
                            item='the register\'s stencil', pol_dir=os.environ['POL_DIR'],
                            pp_dir=os.environ['PPGRID']))
    for tag, s, what in (('S030', 0.30, 'the FITTING set (60, r8014)'),
                         ('S015', 0.15, 'the VALIDATION set (60, r8022) -- (66) ①')):
        pol, pp = dirs_at(tag) if ARM == 'cr' else (None, None)
        if pol:
            for k in KEYS4:
                for sg, v in (('p', +1.0), ('m', -1.0)):
                    out.append(dict(key='%s%s_%s' % (k, sg, tag), pol='%s%s_%s' % (k, sg, tag),
                                    pp='%s%s_%s' % (k, sg, tag), sum=s, off={k: v},
                                    where='direction re-solved at Sum = %.2f' % s,
                                    item=what, pol_dir=pol, pp_dir=pp))
    npol, npp = nodes_bank() if ARM == 'cr' else (None, None)
    if npol:
        for tag, s in NEW_NODES:
            if os.path.exists(os.path.join(npol, '%s_%s.npz' % (ARM, tag))):
                out.append(dict(key=tag, pol=tag, pp=tag, sum=s, off={},
                                where='new sum node (60, r8022)',
                                item='(66) ②\'s extended ladder -- NOT in the register\'s base '
                                     'spline and seen by no coefficient',
                                pol_dir=npol, pp_dir=npp))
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


def _cfg(d, tag):
    """the point's own recorded switch snapshot, so the bank is read and not assumed"""
    z = np.load(os.path.join(d, '%s_%s.npz' % (ARM, tag)), allow_pickle=True)
    c = json.loads(str(z['config'].item()))
    return dict(MNU=c.get('MNU'), DNEFF=c.get('DNEFF'), NUHIER=c.get('NUHIER'),
                KFAC=c.get('KFAC'), YHE=c.get('YHE'), blob=str(c.get('instrument_blob'))[:8],
                CRH0=c.get('CRH0'), CROM=c.get('CROM'), WBH2=c.get('WBH2'), NS=c.get('NS'))


def _amp(m, F, d):
    """`score_ttteee`'s own closed form, one amplitude across the kept bins"""
    den = float(m @ F @ m)
    return float(m @ F @ d) / den if den > 0 else float('nan')


def _ratio(a, b, sig):
    """the order's ratio reading, with the bins where a denominator says nothing counted, not hidden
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
    pol30, _ = dirs_at('S030') if ARM == 'cr' else (None, None)
    pol15, _ = dirs_at('S015') if ARM == 'cr' else (None, None)
    npol, _ = nodes_bank() if ARM == 'cr' else (None, None)
    print('\n  arm = %s   centre = %s' % (ARM, centre()))
    print('  the kept set: %d of %d bins; the lensing half: %d bandpowers'
          % (int(ok.sum()), int(SC.NBIN), int(LL.NBP)))
    print('  amp_prim = %.9g   units = %s   tau = %.3f' % (mod.pp_amp_prim, mod.pp_units, TAU))
    for e in excluded():
        print('  [excluded] cr_%-5s sum = %+.2f -- %s' % (e['tag'], e['sum'], e['why']))
    print("  the FITTING set,    Σ = 0.30 (r8014): %s"
          % (os.path.basename(pol30) if pol30 else 'NOT LANDED'))
    print("  the VALIDATION set, Σ = 0.15 (r8022): %s"
          % (os.path.basename(pol15) if pol15 else 'NOT LANDED -- ① stays NOT MEASURED'))
    print("  60's two new sum nodes      (r8022): %s"
          % (os.path.basename(npol) if npol else 'NOT LANDED'))
    if pol15:
        print('\n  the validation bank read off its own points, not assumed:')
        for k in KEYS4:
            for sg in ('p', 'm'):
                c = _cfg(pol15, '%s%s_S015' % (k, sg))
                print('    cr_%-4s MNU = %.3f  DNEFF = %.17g  NUHIER = %s  blob %s  '
                      'H0 = %.6f  OM = %.6f  wb = %.6f  ns = %.6f'
                      % ('%s%s' % (k, sg), c['MNU'], c['DNEFF'], c['NUHIER'], c['blob'],
                         c['CRH0'], c['CROM'], c['WBH2'], c['NS']))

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

        rec = dict(key=pt['key'], arm=ARM, where=pt['where'], item=pt['item'], sum=s,
                   off=dict(pt['off']), bank=os.path.basename(pt['pol_dir']),
                   cfg=_cfg(pt['pol_dir'], pt['pol']),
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

    out = dict(revision='r8023', arm=ARM,
               item='(66) ① δ_cr at 60\'s Σ = 0.15 directions, and at its two new ladder nodes',
               register='r8021_cc66_*/PREDICTION.md @ d91042ec2',
               definition='delta_b = A_cr * m_cr,b - A_camb * m_camb,b on the 555 kept bins',
               kept_bins=int(ok.sum()), bandpowers=int(LL.NBP), tau=TAU, centre=centre(),
               step=dict(R.STEP), amp_prim=float(mod.pp_amp_prim), units=mod.pp_units,
               excluded=excluded(), base_ladder=[t for t, _ in SUM6],
               cr_S030_bank=(os.path.basename(pol30) if pol30 else None),
               cr_S015_bank=(os.path.basename(pol15) if pol15 else None),
               cr_nodes_bank=(os.path.basename(npol) if npol else None),
               points={k: v for k, v in recs.items()})
    with io.open(os.path.join(HERE, 'delta_%s.json' % ARM), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    print('\n  %d point(s) measured on the %s arm' % (len(recs), ARM))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
