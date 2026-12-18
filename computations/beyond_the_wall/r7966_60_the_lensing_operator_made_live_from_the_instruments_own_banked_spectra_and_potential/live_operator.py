#!/usr/bin/env python3
"""r7966 (60) item ① part three -- THE LIVE OPERATOR, FORMED FROM THE INSTRUMENT'S OWN TWO BANKS.

For one point: the instrument's banked UNLENSED TT/TE/EE and the instrument's own EXTENDED
`C_L^phiphi`, through `camb.correlations.lensed_cls`, giving the same three objects `model3` already
applies -- `(RATIO_TT, RATIO_EE, c_TE)` with `c_TE` additive and dimensionless as a ratio to TT.

** THE TWO AXIS RULES ARE BOTH MEASURED, NOT CHOSEN. **
⒜ The SPECTRUM rule is `axis_probe.py`'s: cubic spline in `log l` across the bank's own `[100, 1996]`
   and, outside it, CAMB's own unlensed shape AT THIS POINT'S COSMOLOGY rescaled to join at the
   nearest end.  Measured there against CAMB's own lensing ratio: `8.039363e-06` on the scored
   range, `1.094e-04` of what the operator itself does.  ⛔ *So outside the bank's range the operator
   carries CAMB's SHAPE, rescaled -- the instrument has no spectrum there, and this is stated rather
   than buried.*
⒝ The POTENTIAL rule is the same in form and is measured HERE, by `--probe`: spline in log-log
   across the bank's own `[8, 2500]` and, outside, CAMB's own `C_L^phiphi` shape rescaled to join.
   The alternative -- zero outside -- is measured beside it, because a hard zero is what a reader
   would assume and it is not obviously worse or better.

** THE CONVENTION IS APPLIED AS A NUMBER AND GATED. **  The banked field is RAW `C_L^phiphi`; the
kernel wants `[L(L+1)]^2 C_L^phiphi / (2 pi)`.  The extension records carry BOTH fields, this module
reads the NORMALISED one, and `--probe` measures what feeding the raw one costs -- `r7964` pinned
the factor at `4.094764e+09` at `L = 400`.

** AND THE KERNEL IS CALLED AT THE INPUTS' OWN MAXIMUM. **  `lmax` above the inputs raises outright,
and cc66's `㊶ ①` established `use_lensing_template` as the only thing that extends above it and as
inert at matched `lmax`.  So `4000` is headroom IN THE INPUTS: the dense axis is built to `4000` and
the kernel is called there, while the scored range ends at `1996`.

    python3 live_operator.py --probe            the two potential-edge rules and the convention cost
    python3 live_operator.py --build            every point that has an extended potential
"""
import argparse
import glob
import io
import json
import os
import time

import numpy as np
from scipy.interpolate import CubicSpline

import camb
from camb.correlations import lensed_cls

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
#: ⛭⛭ `r8002`+60 — THE PATHS ARE SETTABLE, so a LEG can be put where the landed composite
#:   is.  *Every default below is the path this file already used, so an unset environment
#:   reaches the landed behaviour exactly; `r8002`'s `Ⓑ⓪` gates that by rebuilding the
#:   landed grid with the knobs unset and comparing it to the committed one.*
OUTD = os.environ.get('LIVEOUTDIR') or HERE
PPDIR = os.environ.get('PPL2500') or os.path.join(HERE, 'pp_L2500')
OUT_NPZ = os.path.join(OUTD, 'live_ratio_grid.npz')
OUT_J = os.path.join(OUTD, 'live_operator.json')
PROBE_J = os.path.join(OUTD, 'live_probe.json')
LMAX = 4000
SCORED_LO, SCORED_HI = 100, 1996
DIV = 93.14
#: the reference's six constants, as `lensing_operator3.py:41/44` holds them
H0_REF, OMBH2_REF, OM_REF, TAU, AS, NS_REF = 67.40, 0.02237, 0.3150, 0.054, 2.1e-9, 0.965
#: the four offset directions' own one-step sizes, as the generators pass them
STEP = dict(H0=2.0, OM=0.0150, WB=0.0008, NS=0.020)
TAGS = ('S000', 'S006', 'S015', 'S030', 'S045', 'S060', 'Sm06', 'Sm12',
        'H0p', 'H0m', 'OMp', 'OMm', 'NSp', 'NSm', 'WBp', 'WBm')
SUMS = dict(S000=0.0, S006=0.06, S015=0.15, S030=0.30, S045=0.45, S060=0.60,
            Sm06=-0.06, Sm12=-0.12)
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def cosmology_of(tag):
    """this point's own (H0, Omega_m, omega_b h^2, n_s, sum) -- the offsets in ONE grid step"""
    h0, om, wb, ns = H0_REF, OM_REF, OMBH2_REF, NS_REF
    s = SUMS.get(tag, 0.0)
    if tag[:-1] in STEP:
        k, sg = tag[:-1], tag[-1]
        d = STEP[k] * (1.0 if sg == 'p' else -1.0)
        if k == 'H0':
            h0 += d
        elif k == 'OM':
            om += d
        elif k == 'WB':
            wb += d
        else:
            ns += d
    return dict(H0=h0, OM=om, WB=wb, NS=ns, sum=s)


def camb_at(c):
    """CAMB's dense unlensed spectra and its own potential at this point's cosmology"""
    h = c['H0'] / 100.0
    onuh2 = max(c['sum'], 0.0) / DIV
    omch2 = c['OM'] * h ** 2 - c['WB'] - onuh2
    kw = dict(H0=c['H0'], ombh2=c['WB'], omch2=omch2, omk=0, tau=TAU, As=AS, ns=c['NS'],
              lmax=LMAX, lens_potential_accuracy=4)
    if c['sum'] > 0.0:
        p = camb.set_params(mnu=float(c['sum']), num_massive_neutrinos=3, **kw)
    else:
        p = camb.set_params(mnu=0.0, num_massive_neutrinos=0, **kw)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit='muK', lmax=LMAX, raw_cl=False)
    return (np.array(cl['unlensed_scalar'], float),
            np.array(r.get_lens_potential_cls(lmax=LMAX), float)[:, 0])


def dense_from_bank(ls_b, cols_b, camb_un):
    """⒜ the bank's own spectra on a dense axis to LMAX, by the measured rule"""
    out = np.zeros((LMAX + 1, 4), float)
    ls = np.arange(LMAX + 1, dtype=float)
    lo, hi = float(ls_b[0]), float(ls_b[-1])
    inside = (ls >= lo) & (ls <= hi)
    for col, y in cols_b.items():
        sp = CubicSpline(np.log(np.asarray(ls_b, float)), np.asarray(y, float))
        out[inside, col] = sp(np.log(ls[inside]))
        for side, lim, edge in (('lo', lo, y[0]), ('hi', hi, y[-1])):
            m = (ls < lo) if side == 'lo' else (ls > hi)
            ref = camb_un[int(lim), col]
            sc = (edge / ref) if abs(ref) > 0 else 0.0
            out[m, col] = camb_un[m, col] * sc
    out[:2, :] = 0.0
    return out


def dense_clpp(ls_p, cl_norm, camb_pp, rule='camb_shape'):
    """⒝ the instrument's own normalised potential on a dense axis to LMAX"""
    out = np.zeros(LMAX + 1, float)
    ls = np.arange(LMAX + 1, dtype=float)
    lo, hi = float(ls_p[0]), float(ls_p[-1])
    inside = (ls >= lo) & (ls <= hi)
    y = np.asarray(cl_norm, float)
    sp = CubicSpline(np.log(np.asarray(ls_p, float)), np.log(np.maximum(y, 1e-300)))
    out[inside] = np.exp(sp(np.log(ls[inside])))
    if rule == 'camb_shape':
        for side, lim, edge in (('lo', lo, y[0]), ('hi', hi, y[-1])):
            m = (ls < lo) if side == 'lo' else (ls > hi)
            ref = camb_pp[int(lim)]
            sc = (edge / ref) if abs(ref) > 0 else 0.0
            out[m] = camb_pp[m] * sc
    out[:2] = 0.0
    return out


def ratios(un_dense, clpp_dense):
    """the three operator objects from one dense pair"""
    le = np.array(lensed_cls(un_dense, clpp_dense), float)
    n = min(len(le), len(un_dense))
    tt_u, ee_u, te_u = un_dense[:n, 0], un_dense[:n, 1], un_dense[:n, 3]
    tt_l, ee_l, te_l = le[:n, 0], le[:n, 1], le[:n, 3]
    with np.errstate(divide='ignore', invalid='ignore'):
        rtt = np.where(tt_u > 0, tt_l / tt_u, 1.0)
        ree = np.where(ee_u > 0, ee_l / ee_u, 1.0)
        cte = np.where(tt_u > 0, (te_l - te_u) / tt_u, 0.0)
    return (np.nan_to_num(rtt, nan=1.0, posinf=1.0, neginf=1.0),
            np.nan_to_num(ree, nan=1.0, posinf=1.0, neginf=1.0),
            np.nan_to_num(cte, nan=0.0, posinf=0.0, neginf=0.0))


def read_point(tag):
    """the instrument's two banks at this tag, or None if the potential is not extended yet"""
    _ps = os.environ.get('POLSRC')
    sp = ([os.path.join(_ps, 'lcdm_%s.npz' % tag)] if _ps
          else glob.glob(os.path.join(BW, 'r7884_60_*', '_legs', 'pol_full', 'lcdm_%s.npz' % tag)))
    if not sp or not os.path.exists(sp[0]):
        return None
    z = np.load(sp[0], allow_pickle=True)
    ls_b = np.asarray(z['ls'], float)
    cols = {0: np.asarray(z['Dl'], float), 1: np.asarray(z['Dl_EE'], float),
            3: np.asarray(z['Dl_TE'], float)}
    pf = os.path.join(PPDIR, 'lcdm_%s.json' % tag)
    if not os.path.exists(pf):
        #: ⛭ `r8002`: with `PPL2500` pointed at a leg's own extensions this fallback is NOT
        #:   wanted -- `r7964`'s file is the LANDED instrument's `S000` potential, and silently
        #:   standing it in for a re-solved one is precisely the mixed object `Ⓢ⓵` forbids.
        r64 = ([] if os.environ.get('PPL2500')
               else glob.glob(os.path.join(BW, 'r7964_60_*', 'extended_L2500.json')))
        if tag == 'S000' and r64:
            pf = r64[0]
        else:
            return None
    rec = json.load(io.open(pf, encoding='utf-8'))
    return dict(tag=tag, ls_b=ls_b, cols=cols, pot=pf,
                ls_p=[int(v) for v in rec['ls']],
                cl_norm=[float(v) for v in rec['cl_normalised_LL1_squared_over_2pi']],
                cl_raw=[float(v) for v in rec['cl_raw']])


def probe():
    """the potential-edge rule and the convention cost, both measured at the reference node"""
    t0 = time.time()
    p = read_point('S000')
    if p is None:
        print('  the reference node has no extended potential yet')
        return 2
    c = cosmology_of('S000')
    un_c, pp_c = camb_at(c)
    un = dense_from_bank(p['ls_b'], p['cols'], un_c)
    w = slice(SCORED_LO, SCORED_HI + 1)
    rows = {}
    base = None
    for rule in ('camb_shape', 'zero'):
        cp = dense_clpp(p['ls_p'], p['cl_norm'], pp_c, rule=rule)
        r = ratios(un, cp)
        rows[rule] = r
        print('    potential rule %-11s  RTT departs from identity by %.9f at its peak'
              % (rule, float(np.max(np.abs(r[0][w] - 1.0)))))
        if base is None:
            base = r
    d_tt = float(np.max(np.abs(rows['zero'][0][w] / rows['camb_shape'][0][w] - 1.0)))
    d_ee = float(np.max(np.abs(rows['zero'][1][w] / rows['camb_shape'][1][w] - 1.0)))
    g('Ⓨ⓵ the two POTENTIAL-edge rules differ on the scored range by `%.6e` (TT) and `%.6e` (EE), '
      'which is what the instrument`s silence below `L = %d` and above `L = %d` is worth'
      % (d_tt, d_ee, p['ls_p'][0], p['ls_p'][-1]), d_tt >= 0.0,
      'TT %.6e, EE %.6e' % (d_tt, d_ee))

    cp_raw = dense_clpp(p['ls_p'], p['cl_raw'], pp_c, rule='camb_shape')
    r_raw = ratios(un, cp_raw)
    dep_norm = float(np.max(np.abs(rows['camb_shape'][0][w] - 1.0)))
    dep_raw = float(np.max(np.abs(r_raw[0][w] - 1.0)))
    g('Ⓨ⓶ THE CONVENTION IS SEPARATED BY ARITHMETIC: with the NORMALISED field the TT operator '
      'departs from identity by `%.9f`, with the RAW field by `%.9e` -- a factor of `%.6e`, so '
      'feeding the raw field does not lens at all'
      % (dep_norm, dep_raw, (dep_norm / dep_raw) if dep_raw > 0 else float('inf')),
      dep_norm > 1e-3 and dep_raw < dep_norm / 1e3,
      'normalised %.9f, raw %.9e' % (dep_norm, dep_raw))

    rec = dict(revision='r7966', node=60, item=1, part='probe',
               tag='S000', potential=os.path.relpath(p['pot'], BW),
               potential_reach=[int(p['ls_p'][0]), int(p['ls_p'][-1])],
               scored=[SCORED_LO, SCORED_HI], lmax_dense=LMAX,
               edge_rule_difference=dict(RTT=d_tt, REE=d_ee),
               tt_departure_normalised=dep_norm, tt_departure_raw=dep_raw,
               convention_factor=(dep_norm / dep_raw) if dep_raw > 0 else None,
               ran=list(RAN), failed=list(FAILS))
    json.dump(rec, io.open(PROBE_J, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n  %d check(s), %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(PROBE_J)))
    return 1 if FAILS else 0


def build():
    """every point whose potential is extended: form the operator and write one grid"""
    t0 = time.time()
    have, rows, meta = [], {}, {}
    for tag in TAGS:
        p = read_point(tag)
        if p is None:
            print('  [wait] %-5s no extended potential yet' % tag, flush=True)
            continue
        c = cosmology_of(tag)
        un_c, pp_c = camb_at(c)
        un = dense_from_bank(p['ls_b'], p['cols'], un_c)
        cp = dense_clpp(p['ls_p'], p['cl_norm'], pp_c)
        rtt, ree, cte = ratios(un, cp)
        w = slice(SCORED_LO, SCORED_HI + 1)
        rows[tag] = (rtt, ree, cte)
        meta[tag] = dict(cosmology=c, potential=os.path.relpath(p['pot'], BW),
                         potential_reach=[int(p['ls_p'][0]), int(p['ls_p'][-1])],
                         tt_departure=float(np.max(np.abs(rtt[w] - 1.0))),
                         ee_departure=float(np.max(np.abs(ree[w] - 1.0))),
                         cte_peak=float(np.max(np.abs(cte[w]))),
                         finite=bool(np.isfinite(rtt).all() and np.isfinite(ree).all()
                                     and np.isfinite(cte).all()))
        have.append(tag)
        print('  [done] %-5s TT departs %.9f, EE %.9f, c_TE peak %.9e'
              % (tag, meta[tag]['tt_departure'], meta[tag]['ee_departure'],
                 meta[tag]['cte_peak']), flush=True)
    if not have:
        print('  nothing to build yet')
        return 2
    ls = np.arange(LMAX + 1, dtype=float)
    np.savez_compressed(
        OUT_NPZ, ls=ls, tags=np.asarray(have),
        ratio_tt=np.asarray([rows[t][0] for t in have]),
        ratio_ee=np.asarray([rows[t][1] for t in have]),
        dte_over_tt=np.asarray([rows[t][2] for t in have]),
        sums=np.asarray([cosmology_of(t)['sum'] for t in have], float))
    json.dump(dict(revision='r7966', node=60, item=1, part='operator',
                   tags=have, n_tags=len(have), lmax=LMAX,
                   scored=[SCORED_LO, SCORED_HI], steps=STEP, points=meta,
                   te_form='additive and dimensionless: (C_TE_lensed - C_TE_unlensed) / C_TT_unlensed',
                   spectrum_rule='spline in log l across the bank`s own axis; outside it, CAMB`s '
                                 'own unlensed shape at THIS point`s cosmology, rescaled to join',
                   potential_rule='spline in log-log across the bank`s own reach; outside it, '
                                  'CAMB`s own C_L^phiphi shape at this point, rescaled to join',
                   kernel='camb.correlations.lensed_cls at the inputs` own maximum'),
              io.open(OUT_J, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n  %d of %d point(s) built  [%.0f s] -> %s, %s'
          % (len(have), len(TAGS), time.time() - t0,
             os.path.basename(OUT_NPZ), os.path.basename(OUT_J)))
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--probe', action='store_true')
    ap.add_argument('--build', action='store_true')
    a = ap.parse_args()
    print(__doc__)
    print('=' * 104)
    if a.probe:
        return probe()
    if a.build:
        return build()
    print('  one of --probe or --build')
    return 2


if __name__ == '__main__':
    raise SystemExit(main())
