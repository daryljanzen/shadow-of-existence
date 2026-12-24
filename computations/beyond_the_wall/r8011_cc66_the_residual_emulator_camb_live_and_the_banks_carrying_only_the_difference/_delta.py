# -*- coding: utf-8 -*-
"""r8011 (cc66) item ① -- δ = INSTRUMENT - CAMB AT EVERY BANKED POINT OF 60's TWO lcdm GRIDS.

Order `r8011` (69) ①, registered at `PREDICTION.md` (commit `e014f61a0`) before this file existed.

** WHAT δ IS, STATED ONCE AND NOT NEGOTIATED LATER. **  At a banked point the score does not see
the instrument's spectrum; it sees `A · m`, with ONE closed-form amplitude `A` fitted across the
three blocks.  The same is true of live CAMB.  So the residual that MATTERS -- the one the gap is
made of and the one a residual emulator would have to carry -- is the difference of the two
*after* each has been put on the data's own scale:

    δ_b  ≡  A_inst · m_inst,b  -  A_camb · m_camb,b                 (555 kept bins, muK^2)

⛭ *The alternative, differencing the raw binned vectors, measures mostly the two conventions'
overall scale, which the profiler refits away at every point and which no emulator needs to carry.
That is why it is not what is built here.*  Both amplitudes are `score_ttteee`'s own closed form on
the same kept set, so "data sigmas" below means `|δ_b| / sqrt(diag(COV))_b` in those same units.

** ON THE LENSING HALF δ IS FORMED IN ABSOLUTE UNITS, BY `model6`'s OWN CONVERSION. **  The banked
`bandpowers` are a SHAPE in the instrument's normalisation; `pp_model` makes them absolute as
`(a / T_CMB^2) · exp(2 tau) / amp_prim · shape`.  Here `a` is taken from the INSTRUMENT'S OWN binned
spectrum at that point rather than from the emulator's series, so no emulator error enters δ, and it
is HALVED exactly as `limits_nuhier._mod()` halves it for the limit of record.  CAMB's own
bandpowers come from `lensing_like.bandpowers_from` on its raw potential spectrum.

** THE 22 POINTS, which are 44 arm-points. **  A `pol` file and a `phiphi` file carrying the same
tag are the same cosmology, and one CAMB solve gives TT/TE/EE and phiphi together -- so ① costs 22
solves, as `PREDICTION.md` ⓪ registered.

    python3 _delta.py           writes `delta.json`, one resumable record per point in `_d62/`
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
R08 = glob.glob(os.path.join(BW, 'r8008_60_*'))[0]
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

#: `r8008`'s two banks: the eight directions re-solved at `Sum = 0.30`
POL30 = os.path.join(BW, 'bank', 'pol_grid_bvel1_nuhier_dirs_S030_r8008')
PP30 = os.path.join(BW, 'bank', 'phiphi_grid_eta4000_bvel1_primnorm1_nuhier_dirs_S030_r8008')
OUT = os.path.join(HERE, '_d62')
KEYS4 = ('H0', 'OM', 'WB', 'NS')
CENTRE = dict(H0=67.40, OM=0.3150, WB=0.0224, NS=0.965)
TAU = PL.X0[4]
T2 = M6.T_CMB_UK ** 2
#: `(59)`'s own live solves, to be reused where a point matches exactly
R05_NODES = os.path.join(R05, '_nodes')
R61_NODES = os.path.join(glob.glob(os.path.join(BW, 'r8007_cc66_*'))[0], '_n61')


def points():
    """the 22 banked cosmologies, each with its tag on each arm and its offsets in GRID STEPS"""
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
    for k in KEYS4:
        for sg, v in (('p', +1.0), ('m', -1.0)):
            out.append(dict(key='%s%s_S030' % (k, sg), pol='%s%s_S030' % (k, sg),
                            pp='%s%s_S030' % (k, sg), sum=0.30, off={k: v},
                            where='direction re-solved at Sum = 0.30',
                            pol_dir=POL30, pp_dir=PP30))
    return out


def physical(off, s):
    """the point's own physical parameters: the lcdm centre plus the offsets, in grid STEPS"""
    p = dict(CENTRE)
    for k, v in off.items():
        p[k] = p[k] + float(v) * R.STEP[k]
    return (p['H0'], p['OM'], p['WB'], p['NS'], TAU, float(s))


def _load_pol(d, tag):
    z = np.load(os.path.join(d, 'lcdm_%s.npz' % tag), allow_pickle=True)
    return (np.asarray(z['ls'], float), np.asarray(z['Dl'], float),
            np.asarray(z['Dl_TE'], float), np.asarray(z['Dl_EE'], float))


def _load_pp(d, tag):
    j = json.load(io.open(os.path.join(d, 'lcdm_%s.json' % tag), encoding='utf-8'))
    return np.asarray(j['bandpowers'], float)


def _amp(m, F, d):
    """`score_ttteee`'s own closed form, one amplitude across the kept bins"""
    den = float(m @ F @ m)
    return float(m @ F @ d) / den if den > 0 else float('nan')


def reusable():
    """`(59)`'s and `(61)`'s live solves, keyed by the physical tuple they were solved at

    ⛔ ** AND WHAT "REUSE" CAN AND CANNOT MEAN HERE, said rather than quietly skipped. **  The order
    asks to reuse `(59)`'s CAMB solves where they are the same points.  Those records store the
    SCORES the solves produced -- `pl_score_chi2_cmb`, the two masks, `rdrag` -- and not the spectra,
    because a 613-bin vector per node was not what `(59)` was measuring.  δ needs the SPECTRUM.  So
    no solve can be skipped, and a solve here costs 1.3 s against the megabytes banking one would.
    ⇒ *What the overlap buys instead is a CONTROL: where a point coincides, this file's own solve is
    compared with the score `(59)` recorded at it, and the agreement is reported per point.*
    """
    have = {}
    for d in (R05_NODES, R61_NODES):
        for p in sorted(glob.glob(os.path.join(d, '*.json'))):
            try:
                j = json.load(io.open(p, encoding='utf-8'))
            except Exception:
                continue
            x = j.get('phys')
            if not (isinstance(x, (list, tuple)) and len(x) == 6):
                if all(k in j for k in ('H0', 'Om', 'ombh2', 'ns', 'tau', 'sum')):
                    x = [j['H0'], j['Om'], j['ombh2'], j['ns'], j['tau'], j['sum']]
                else:
                    continue
            k = tuple(round(float(v), 9) for v in x)
            if 'pl_score_chi2_cmb' in j:
                have[k] = dict(file=os.path.basename(p), where=os.path.basename(d),
                               pl_score_chi2_cmb=float(j['pl_score_chi2_cmb']))
    return have


def main():
    print(__doc__)
    print('=' * 104)
    os.makedirs(OUT, exist_ok=True)

    mod = M6.Model6('lcdm')
    ok = mod.cmb.ok
    F, dat = mod.cmb.F, mod.cmb.d
    sig = np.sqrt(np.diag(SC.COV))[ok]
    bp_sig = np.sqrt(np.diag(LL.COV))
    print('\n  the kept set: %d of %d bins; the lensing half: %d bandpowers'
          % (int(ok.sum()), int(SC.NBIN), int(LL.NBP)))
    print('  amp_prim = %.9g   units = %s   tau = %.3f' % (mod.pp_amp_prim, mod.pp_units, TAU))

    reuse = reusable()
    matched = 0
    recs = {}
    for pt in points():
        f = os.path.join(OUT, '%s.json' % pt['key'])
        if os.path.exists(f):
            recs[pt['key']] = json.load(io.open(f, encoding='utf-8'))
            print('  [skip] %-12s already measured' % pt['key'])
            continue
        h0, om, wb, ns, tau, s = physical(pt['off'], pt['sum'])
        pkey = tuple(round(v, 9) for v in (h0, om, wb, ns, tau, s))

        #: the INSTRUMENT, binned through the operator at its own sum and its own offset
        ops = M3.operators_at(s, dict(pt['off'])) if pt['off'] else M3.operators_at(s)
        m_inst = M3._bin_through(ops, *_load_pol(pt['pol_dir'], pt['pol']))[ok]
        #: live CAMB at the identical physical parameters, on the banked ladder
        ls, Dtt, Dte, Dee, raw, rd = LV.solve(h0, om, wb, ns, tau, s)
        lad = LV._LADDER
        m_camb = SC.bin_three(lad, np.interp(lad, ls, Dtt), np.interp(lad, ls, Dte),
                              np.interp(lad, ls, Dee))[ok]

        masks = LV.score_two_masks(ls, Dtt, Dte, Dee)
        prior = reuse.get(pkey)
        if prior is not None:
            matched += 1
        A_i, A_c = _amp(m_inst, F, dat), _amp(m_camb, F, dat)
        d_cmb = A_i * m_inst - A_c * m_camb
        #: the lensing half, absolute on both sides.  `a` is the instrument's OWN amplitude at this
        #: point, halved as `limits_nuhier._mod()` halves it for the limit of record.
        a = A_i / 2.0
        shape = _load_pp(pt['pp_dir'], pt['pp'])
        bp_inst = (a / T2) * np.exp(2.0 * tau) / mod.pp_amp_prim * shape
        bp_camb = LL.bandpowers_from(np.arange(len(raw), dtype=float), raw)
        d_lens = bp_inst - bp_camb

        rec = dict(key=pt['key'], where=pt['where'], sum=s, off=dict(pt['off']),
                   phys=[h0, om, wb, ns, tau, s], rdrag=rd,
                   amp_inst=A_i, amp_camb=A_c, amp_ratio=A_i / A_c,
                   m_inst=[float(v) for v in m_inst], m_camb=[float(v) for v in m_camb],
                   delta_cmb=[float(v) for v in d_cmb],
                   bp_inst=[float(v) for v in bp_inst], bp_camb=[float(v) for v in bp_camb],
                   delta_lens=[float(v) for v in d_lens],
                   max_sigma=float(np.max(np.abs(d_cmb) / sig)),
                   chi2_delta=float(d_cmb @ F @ d_cmb),
                   max_bp_sigma=float(np.max(np.abs(d_lens) / bp_sig)),
                   masks=masks, prior=prior,
                   prior_rel=(abs(masks['full']['chi2'] - prior['pl_score_chi2_cmb'])
                              / abs(prior['pl_score_chi2_cmb'])) if prior else None)
        with io.open(f, 'w', encoding='utf-8') as fh:
            fh.write(json.dumps(rec, indent=1, sort_keys=True))
        recs[pt['key']] = rec
        print('  [done] %-12s  max|d|/sigma = %9.4f   chi2(d) = %12.3f   max|d_pp|/sigma = %8.4f'
              % (pt['key'], rec['max_sigma'], rec['chi2_delta'], rec['max_bp_sigma']))

    out = dict(revision='r8011', item='① δ = instrument − CAMB at the 22 banked points',
               definition='delta_b = A_inst * m_inst,b - A_camb * m_camb,b on the 555 kept bins',
               kept_bins=int(ok.sum()), bandpowers=int(LL.NBP), tau=TAU,
               amp_prim=float(mod.pp_amp_prim), units=mod.pp_units,
               coincide_with_59=int(matched), points={k: v for k, v in recs.items()})
    with io.open(os.path.join(HERE, 'delta.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    worst = max([r['prior_rel'] for r in recs.values() if r.get('prior_rel') is not None] or [0.0])
    print('\n  %d point(s) measured; %d coincide with a (59)/(61) point, worst relative '
          'disagreement with the score recorded there %.3e' % (len(recs), matched, worst))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
