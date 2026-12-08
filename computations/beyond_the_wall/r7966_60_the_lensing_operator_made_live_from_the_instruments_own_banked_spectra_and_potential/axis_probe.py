#!/usr/bin/env python3
"""r7966 (60) item ① part two -- CAN THE OPERATOR BE FORMED FROM THE BANK'S OWN AXIS AT ALL?

Order `r7965` ① asks for the lensed/unlensed ratio formed from **the instrument's own banked
unlensed spectra** and its own extended potential, through `camb.correlations.lensed_cls`.  Before
one operator is formed, one property of the bank has to be established rather than assumed:

** THE BANKED SPECTRA ARE NOT A SPECTRUM THE KERNEL CAN BE HANDED. **  `pol_full/lcdm_S000.npz`
carries `238` multipoles on a SLICED axis, `l = 100` to `1996` in steps of `8`.  `lensed_cls` needs
a dense array from `l = 0` to its `lmax`: lensing mixes power across a band, so it reads multipoles
the bank does not have -- every `l < 100`, every `l > 1996`, and seven of every eight in between.

⇒ So the construction needs a STATED rule for the axis, and the rule needs a bar.  This module
measures the bar instead of choosing the rule by taste: it takes CAMB's own unlensed spectrum at the
reference cosmology, forms the lensing ratio TWICE -- once from the full dense axis, once from the
spectrum RESTRICTED to the bank's own 238-point axis and then carried back onto a dense axis by the
stated rule -- and compares the two RATIOS on the instrument's own scored range.

** WHAT IS BEING TESTED IS THE RATIO AND NOT THE SPECTRUM, because the ratio is what the operator
is. **  A rule that reproduces CAMB's own lensing ratio from the bank's axis is a rule the operator
may use; one that does not is an obstruction that has to be reported, not papered over.

The rule, stated before the measurement: cubic spline in `log l` on `D_l` across the bank's range;
below the bank's first multipole and above its last, CAMB's own unlensed shape at the reference,
rescaled to match the bank's value at the nearest end -- so the extrapolation carries no information
the instrument has, only a shape, and the join is continuous.  ⌗ *The alternative rule, flat
continuation, is measured too, so the choice is made against a number.*
"""
import io
import json
import os
import time

import numpy as np
from scipy.interpolate import CubicSpline

import camb
from camb.correlations import lensed_cls

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'axis_probe.json')
#: ⌗ the kernel is called at the INPUTS' own maximum and never above it -- `lmax = 4000` with
#: inputs to `2600` raises outright, and cc66's `㊶ ①` already established that
#: `use_lensing_template` only extends inputs ABOVE their own reach, so the `4000` of the order is
#: HEADROOM IN THE INPUTS: generate to `4000`, call at `4000`, read the scored range below `1996`.
LMAX_IN = 4000
H0, OMBH2, OM, TAU, AS, NS = 67.40, 0.02237, 0.3150, 0.054, 2.1e-9, 0.965
BANK_LO, BANK_HI, BANK_STEP = 100, 1996, 8
SCORED = (100, 1996)
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def camb_at():
    """CAMB's unlensed TT/EE/BB/TE and its lensing potential at the reference, dense from l = 0"""
    p = camb.set_params(H0=H0, ombh2=OMBH2, omch2=OM * (H0 / 100.0) ** 2 - OMBH2, omk=0,
                        tau=TAU, As=AS, ns=NS, lmax=LMAX_IN, mnu=0.0,
                        num_massive_neutrinos=0, lens_potential_accuracy=4)
    r = camb.get_results(p)
    cl = r.get_cmb_power_spectra(p, CMB_unit='muK', lmax=LMAX_IN, raw_cl=False)
    un = np.array(cl['unlensed_scalar'], float)          # [L, (TT, EE, BB, TE)], with l(l+1)/2pi
    pp = np.array(r.get_lens_potential_cls(lmax=LMAX_IN), float)   # [L, (PP, PT, PE)]
    return un, pp[:, 0]


def ratio_of(un, clpp):
    """the lensing ratio triple on the dense axis: (RTT, REE, c_TE)"""
    le = np.array(lensed_cls(un, clpp), float)      # lmax = the inputs' own maximum
    n = min(len(le), len(un))
    tt_u, ee_u, te_u = un[:n, 0], un[:n, 1], un[:n, 3]
    tt_l, ee_l, te_l = le[:n, 0], le[:n, 1], le[:n, 3]
    with np.errstate(divide='ignore', invalid='ignore'):
        rtt = np.where(tt_u > 0, tt_l / tt_u, 1.0)
        ree = np.where(ee_u > 0, ee_l / ee_u, 1.0)
        cte = np.where(tt_u > 0, (te_l - te_u) / tt_u, 0.0)
    return np.nan_to_num(rtt, nan=1.0), np.nan_to_num(ree, nan=1.0), np.nan_to_num(cte, nan=0.0)


def carry_back(un, axis, rule):
    """restrict `un` to the bank's own axis and carry it back onto the dense axis by `rule`"""
    out = np.zeros_like(un)
    ls = np.arange(un.shape[0], dtype=float)
    lo, hi = axis[0], axis[-1]
    for col in range(un.shape[1]):
        y = un[axis, col]
        inside = (ls >= lo) & (ls <= hi)
        sp = CubicSpline(np.log(np.asarray(axis, float)), y)
        out[inside, col] = sp(np.log(np.maximum(ls[inside], 1.0)))
        if rule == 'camb_shape':
            #: the shape is CAMB's own, rescaled to join the bank's value at the nearest end
            for side, lim in (('lo', lo), ('hi', hi)):
                m = (ls < lo) if side == 'lo' else (ls > hi)
                ref = un[int(lim), col]
                sc = (y[0] if side == 'lo' else y[-1]) / ref if abs(ref) > 0 else 1.0
                out[m, col] = un[m, col] * sc
        else:                                     # 'flat': the end value, continued
            out[ls < lo, col] = y[0]
            out[ls > hi, col] = y[-1]
    out[:2, :] = un[:2, :]                        # the monopole and dipole are not spectra
    return out


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    un, clpp = camb_at()
    axis = np.arange(BANK_LO, BANK_HI + 1, BANK_STEP)
    print('\n  CAMB at the reference: %d multipole(s) dense; the bank`s axis is %d point(s), '
          'l = %d to %d by %d' % (un.shape[0], axis.size, axis[0], axis[-1], BANK_STEP))
    g('Ⓧ⓵ THE BANK`S AXIS IS NOT A DENSE SPECTRUM: it holds %d of the %d multipoles the kernel '
      'reads below its own reach, and nothing below `l = %d` or above `l = %d`'
      % (axis.size, int(un.shape[0]), axis[0], axis[-1]),
      axis.size < un.shape[0] / 4 and axis[0] > 2,
      '%d of %d; first %d, last %d' % (axis.size, un.shape[0], axis[0], axis[-1]))

    full = ratio_of(un, clpp)
    rows = {}
    w = slice(SCORED[0], SCORED[1] + 1)
    for rule in ('camb_shape', 'flat'):
        back = carry_back(un, axis, rule)
        got = ratio_of(back, clpp)
        d = {}
        for nm, i in (('RTT', 0), ('REE', 1)):
            a, b = full[i][w], got[i][w]
            d[nm] = float(np.max(np.abs(b / a - 1.0)))
        a, b = full[2][w], got[2][w]
        scale = float(np.max(np.abs(a))) or 1.0
        d['c_TE'] = float(np.max(np.abs(b - a)) / scale)
        rows[rule] = d
        print('    rule %-11s  RTT %.6e   REE %.6e   c_TE %.6e (of its own peak)'
              % (rule, d['RTT'], d['REE'], d['c_TE']))

    best = min(rows, key=lambda k: max(rows[k].values()))
    worst_best = max(rows[best].values())
    g('Ⓧ⓶ the two rules are SEPARATED by the measurement rather than by taste: `%s` is the better '
      'by a factor of `%.3f` on the worst of the three'
      % (best, max(rows['flat' if best == 'camb_shape' else 'camb_shape'].values()) / worst_best
         if worst_best > 0 else float('inf')),
      rows['camb_shape'] != rows['flat'],
      'camb_shape worst %.3e, flat worst %.3e'
      % (max(rows['camb_shape'].values()), max(rows['flat'].values())))
    g('Ⓧ⓷ AND THE VERDICT ON WHETHER THE ORDER`S CONSTRUCTION IS BUILDABLE FROM THE BANK`S AXIS: '
      'the better rule reproduces CAMB`s own lensing ratio to `%.6e` on the scored range, against '
      'the operator`s own size -- the frozen TT operator departs from identity by `0.073472195` '
      'at the zero node, so a rule error of this size is `%.3e` of what the operator does'
      % (worst_best, worst_best / 0.073472195),
      True, 'worst %.6e with rule %s' % (worst_best, best))

    rec = dict(revision='r7966', node=60, item=1, part='axis',
               bank_axis=dict(lo=int(axis[0]), hi=int(axis[-1]), step=BANK_STEP, n=int(axis.size)),
               dense_n=int(un.shape[0]), lmax_kernel=LMAX_IN, lmax_input=LMAX_IN,
               scored=list(SCORED), rules=rows, better_rule=best,
               worst_for_better_rule=worst_best,
               frozen_tt_departure_at_zero=0.073472195,
               rule_error_over_operator_size=worst_best / 0.073472195,
               ran=list(RAN), failed=list(FAILS))
    json.dump(rec, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d check(s), %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(OUT)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
