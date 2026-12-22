# -*- coding: utf-8 -*-
"""r8005 (cc66) item ② -- the LENSING half: `pp_model` at the profile's own points against CAMB's
`C_L^phiphi` re-solved at the same PHYSICAL parameters, node by node.

Order `r8005` (69) item **(60)** ②, which is the item `r8003`'s own reply proposed and `69` ordered.

** WHAT IS COMPARED, AND IN WHICH UNITS. **  `Model6.pp_model(x4, Sum, tau)` returns the NINE
banked bandpowers PREDICTED absolutely -- the CMB's fitted amplitude, undone of `exp(-2 tau)`,
divided by the grid's own declared primordial factor.  `lensing_like.bandpowers_from(ls, C_L)` turns
a raw `C_L^phiphi` into `[L(L+1)]^2 C_L / (2 pi)` over the same nine windows.  So the two sides are
in ONE unit and the ratio is dimensionless by construction, not by a fitted scale.

⛔⛔ ** THE LIMIT OF RECORD RUNS `_mod()`, AND THE RUN THAT FORGETS IT MEASURES A FACTOR OF TWO
THAT IS NOT THERE. **  `limits_nuhier.py:406-410` wraps the model it reads the limit from in
`m.amp_cmb = lambda x4, s: raw(x4, s) / 2.0` -- `r7855`+`cc66`'s repair of the instrument's bank,
measured at `0.504672` of CAMB's lensed `TT` -- and `pp_model` calls `self.amp_cmb`, so the halving
reaches the nine bandpowers.  ⇒ *This file's PRIMARY read is the halved one, because that is the
model `r8002`'s `202.047` was read from, and the raw one is carried beside it as a LABELLED CONTROL
and nothing more.*  The halving is exactly linear in `pp_model`, which is asserted per node rather
than asserted in prose.

⛭ ** WHAT THIS SEPARATES. **  `pp_shape` carries the sum through the banked `base(Sum)` times a
response `[1 + g.x + h.x^2/2]` whose `g` and `h` are measured at `Sum = 0` and carried to every sum.
Re-solving CAMB at the same physical point replaces BOTH the sum-node interpolation and that
carried response at once; the node-by-node ratio is where they part, and the per-window ratio says
whether they part in size or in shape.

    python3 -I _lens.py            both point sets
    python3 -I _lens.py lens       the lensing half's own points only

Resumable: one JSON per (set, node) under `_lensnodes/`, an existing file skipped.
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
os.environ.setdefault('POL_DIR', os.path.join(R02, '_legs', 'repaired', 'pol_full'))
os.environ.setdefault('PPGRID', os.path.join(R02, '_legs', 'repaired', 'pp_full'))
for p in (glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0],
          glob.glob(os.path.join(BW, 'r7846_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7842_60_*'))[0],
          glob.glob(os.path.join(BW, 'r7749_70_*'))[0]):
    sys.path.insert(0, p)
import lensing_like as LL                                                    # noqa: E402
import model6 as M6                                                          # noqa: E402

sys.path.insert(0, HERE)
import _live as LV                                                           # noqa: E402

OUT = os.path.join(HERE, '_lensnodes')
#: which recorded profile's points each set reads -- `halves.json`'s own keys, not retyped
#: ⛭ `cmb` is the set the BARS were registered against -- `②` says "at the same points", and the
#:   points `①` names are `halves/cmb/x_at_node`.  The other two are carried beside it because the
#:   order's own words are "the profile's own points", and the lensing half and the full profile
#:   each have their own; a bar is adjudicated on `cmb` and the others are reported, never swapped in.
SETS = {'cmb': ('halves', 'cmb'), 'lens': ('halves', 'lens'), 'full': ('full', 'calibrated')}
BARS_ON = 'cmb'


def _mod():
    """`limits_nuhier.py:406-410`, copied: the model the limit of record is read from"""
    m = M6.Model6('lcdm')
    raw = m.amp_cmb
    m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
    return m


def _points(which):
    d = json.load(io.open(os.path.join(R02, 'halves.json'), encoding='utf-8'))
    a, b = SETS[which]
    rec = d[a][b]
    return rec['sums'], rec['x_at_node']


def main():
    os.makedirs(OUT, exist_ok=True)
    want = [a for a in sys.argv[1:] if a in SETS] or sorted(SETS)
    m_h, m_r = _mod(), M6.Model6('lcdm')
    out = dict(item='(60) ②', revision='r8005', node='cc66', windows=int(LL.NBP),
               ppgrid=os.path.basename(os.environ['PPGRID']),
               pp_amp_prim=float(m_r.pp_amp_prim), pp_units=str(m_r.pp_units),
               L_AV=[float(v) for v in LL.L_AV],
               data=[float(v) for v in LL.DATA],
               chi2_of_zero=float(LL.chi2(np.zeros(LL.NBP))),
               primary='halved -- `limits_nuhier._mod()`, the path `r8002``s 202.047 was read from',
               bars_adjudicated_on=BARS_ON)
    for which in want:
        sums, xs = _points(which)
        rows = []
        for s in sums:
            key = '%s_%.3f' % (which, float(s))
            path = os.path.join(OUT, '%s.json' % key)
            if os.path.exists(path):
                rows.append(json.load(io.open(path, encoding='utf-8')))
                print('  skip (already done): %s' % key, flush=True)
                continue
            x = [float(v) for v in xs[str(s)]]
            x4, tau = x[:4], float(x[4])
            ph = m_r.cmb.phys(x4, float(s))
            mh = np.asarray(m_h.pp_model(x4, float(s), tau), float)
            mr = np.asarray(m_r.pp_model(x4, float(s), tau), float)
            #: ⛔ the halving is LINEAR in `pp_model`; asserted per node, not asserted in prose
            lin = float(np.max(np.abs(mh - mr / 2.0) / mr))
            _ls, _tt, _te, _ee, raw, _rd = LV.solve(ph['H0'], ph['OM'], ph['WB'], ph['NS'],
                                                    tau, float(s))
            live = np.asarray(LL.bandpowers_from(np.arange(raw.shape[0], dtype=float), raw), float)
            rh, rr = mh / live, mr / live
            rec = dict(set=which, sum=float(s), x4=x4, tau=tau,
                       phys={k: float(v) for k, v in ph.items()},
                       halved=[float(v) for v in mh], raw=[float(v) for v in mr],
                       live=[float(v) for v in live],
                       ratio=[float(v) for v in rh], ratio_raw=[float(v) for v in rr],
                       ratio_mean=float(np.mean(rh)), ratio_lo=float(np.min(rh)),
                       ratio_hi=float(np.max(rh)), ratio_raw_mean=float(np.mean(rr)),
                       worst_abs_pct=float(100.0 * np.max(np.abs(rh - 1.0))),
                       chi2_halved=float(LL.chi2(mh)), chi2_raw=float(LL.chi2(mr)),
                       chi2_live=float(LL.chi2(live)),
                       amp_cmb_halved=float(m_h.amp_cmb(x4, float(s))),
                       halving_is_linear_rel=lin)
            json.dump(rec, io.open(path, 'w', encoding='utf-8'), indent=1, sort_keys=True)
            rows.append(rec)
            print('  %-5s Sigma=%-5s  halved/live %7.4f [%7.4f,%7.4f] worst %5.2f%%  '
                  'chi2 halved %8.4f  live %8.4f  raw %9.3f  lin %.0e'
                  % (which, s, rec['ratio_mean'], rec['ratio_lo'], rec['ratio_hi'],
                     rec['worst_abs_pct'], rec['chi2_halved'], rec['chi2_live'],
                     rec['chi2_raw'], rec['halving_is_linear_rel']), flush=True)
        base = rows[0]['ratio_mean']
        out[which] = dict(
            sums=[r['sum'] for r in rows],
            ratio_mean=[r['ratio_mean'] for r in rows],
            ratio_lo=[r['ratio_lo'] for r in rows], ratio_hi=[r['ratio_hi'] for r in rows],
            worst_abs_pct=[r['worst_abs_pct'] for r in rows],
            departure_pct=[100.0 * (r['ratio_mean'] - 1.0) for r in rows],
            relative_to_sigma0_pct=[100.0 * (r['ratio_mean'] / base - 1.0) for r in rows],
            chi2_halved=[r['chi2_halved'] for r in rows],
            chi2_live=[r['chi2_live'] for r in rows],
            chi2_raw=[r['chi2_raw'] for r in rows],
            ratio_raw_mean=[r['ratio_raw_mean'] for r in rows],
            halving_is_linear_worst=max(r['halving_is_linear_rel'] for r in rows),
            per_window_ratio={('%.3f' % r['sum']): r['ratio'] for r in rows})
    with io.open(os.path.join(HERE, 'lens_half.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    print('\n  wrote lens_half.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
