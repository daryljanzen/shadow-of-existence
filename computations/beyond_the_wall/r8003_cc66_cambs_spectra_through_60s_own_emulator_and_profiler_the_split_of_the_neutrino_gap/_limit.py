# -*- coding: utf-8 -*-
"""r8003 (cc66) item (59) ① Ⓑ — THE LIMIT, Sigma_min AND BOTH HALVES ON THE CAMB LEG.

60's `Model6` / `Model3` / `envelope_closed` are IMPORTED AND NOT RETYPED, with `POL_DIR` and
`PPGRID` pointed at `_legs/camb`.  The two reads and the `Half` wrapper are `limits_nuhier.py`'s
and `r8002/_halves.py`'s own twenty lines, read off those files rather than remembered.

⛔ ** THE ONE DEVIATION FROM `_mod()`, MEASURED AND NOT ASSUMED. **  `limits_nuhier._mod()` halves
`amp_cmb`, and that halving is a REPAIR OF THE INSTRUMENT'S BANK: `r7855+cc66` measured the banked
binned `TT` at `0.504672` of CAMB's lensed `TT`, so fitting the bank returns an amplitude twice what
the data implies.  A CAMB leg carries no such factor -- MEASURED, and not searched for:
`Ⓖ④` below forms the leg's OWN binned TT against CAMB's own lensed TT over all 185 bins and
reports the ratio -- `1.000091`, range `0.996599` to `1.003610` -- so the absence is a number in
this record and not a search of the source.  ⇒ Both columns are read BOTH ways -- halved
as `_mod()` writes it and unhalved -- and `Ⓖ④` reports the leg's own ratio, so the choice is a
measured number in the record rather than a preference.

    python3 -I _limit.py              writes `limit_camb.json`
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
#: ⌗ `R8003_LEG` lets the SAME runner read the cut leg (`camb_no_negatives`), so the ninth
#:   envelope that settles `(f)` is this file at a different directory and not a second profiler.
LEG = os.path.join(HERE, '_legs', os.environ.get('R8003_LEG', 'camb'))
os.environ['POL_DIR'] = os.path.join(LEG, 'pol')
os.environ['PPGRID'] = os.path.join(LEG, 'pp')
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
R7846 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7926 = glob.glob(os.path.join(BW, 'r7926_60_*'))[0]
R7853 = glob.glob(os.path.join(BW, 'r7853_cc66_*'))[0]
R7749 = os.path.join(BW, 'r7749_70_leafgeom_refit')
for q in (R7842, R7846, R7870, R7926, R7884, R7749, HERE):
    sys.path.insert(0, q)
import distances as DI                                                       # noqa: E402
import lensing_like as LL                                                    # noqa: E402
import model3 as M3                                                          # noqa: E402
import model6 as M6                                                          # noqa: E402
import score_ttteee as SC                                                    # noqa: E402
import units as UN                                                           # noqa: E402
import envelope_closed as EC                                                 # noqa: E402

#: the terms each half keeps -- `r8002/_halves.py:66-67`, itself copied from `r7999_cc66_*`
HALVES = {'cmb': ('chi2_cmb', 'chi2_tau', 'chi2_bao'),
          'lens': ('chi2_lens', 'chi2_tau', 'chi2_bao')}
X0 = (67.40, 0.3150, 0.0224, 0.965, 0.054)
OUT = os.path.join(HERE, 'limit_%s.json' % os.environ.get('R8003_LEG', 'camb'))
FAILS, RAN = [], []


def g(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''),
          flush=True)
    if not ok:
        FAILS.append(name)
    return bool(ok)


class Half(object):
    """`Model6` seen through one half's terms -- `r8002/_halves.py`'s class, unchanged"""

    def __init__(self, mod, which):
        self.mod, self.which = mod, which
        self.cmb = mod.cmb
        self.s_lo, self.s_hi = mod.s_lo, mod.s_hi

    def terms(self, x6):
        x6 = np.asarray(x6, float)
        x4, s, tau = x6[:4], float(x6[4]), float(x6[5])
        m = self.mod
        out = {'chi2_cmb': float(m.cmb.chi2_cmb(x4, s))}
        p = m.cmb.phys(x4, s)
        out['chi2_bao'] = float(m.cmb.chi2_bao(p['H0'], p['OM'], p['WB'], s)[0])
        out['chi2_tau'] = float(LL.chi2_tau(tau))
        pp = m.pp_model(x4, s, tau)
        out['chi2_lens'] = float(LL.chi2(pp)) if pp is not None else float('inf')
        return out

    def chi2(self, x6):
        x6 = np.asarray(x6, float)
        s, tau = float(x6[4]), float(x6[5])
        if not (self.mod.s_lo - 1e-9 <= s <= self.mod.s_hi + 1e-9):
            return 1e12
        if not (M6.TAU_LO <= tau <= M6.TAU_HI):
            return 1e12
        t = self.terms(x6)
        v = sum(t[k] for k in HALVES[self.which])
        return 1e12 if not np.isfinite(v) else float(v)


def mod(halve):
    """`limits_nuhier._mod()`, with the halving switchable -- see the docstring"""
    m = M6.Model6('lcdm')
    if halve:
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
    return m


def calibrated(m):
    """the ruler attach of `limits_nuhier.py:413-416`, unchanged"""
    r_inst = EC.L7864.Ruler(os.path.join(EC.R7864, 'rd_grid_nufd.npz'), 'r_drag',
                            "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                            'instrument')
    EC.L7864.attach(m, r_inst, M3, DI)
    return m


def gates(rec):
    #: Ⓖ① the resolver reads the leg from the FILE, and no row was minted for it
    r = UN.resolve(json.load(io.open(os.path.join(LEG, 'pp', 'lcdm_S000.json'), encoding='utf-8')),
                   os.path.join(LEG, 'pp'), path=os.path.join(LEG, 'pp', 'lcdm_S000.json'))
    g('Ⓖ① the phi-phi leg resolves RELATIVE from its own file, amp_prim exactly 1.0',
      r['state'] == UN.RELATIVE and r['amp_prim'] == 1.0 and r['state_from'] == 'file',
      '%s, amp_prim %r, from %s' % (r['state'], r['amp_prim'], r['state_from']))
    g('Ⓖ①ᵇ no row was minted in PHIPHI_UNITS.tsv for this leg',
      os.path.basename(os.path.join(LEG, 'pp')) not in UN.adjudication(),
      '%d adjudicated bank(s), none of them this leg' % len(UN.adjudication()))
    rec['units'] = {k: (v if isinstance(v, (str, float, int, type(None))) else str(v))
                    for k, v in r.items()}

    #: Ⓖ② tau is analytic to the bar
    import camb
    sys.path.insert(0, R7853)

    def tt_at(tau, reion):
        p = camb.CAMBparams()
        onu = 0.0
        for _ in range(2):
            p = camb.CAMBparams()
            p.set_cosmology(H0=X0[0], ombh2=X0[2],
                            omch2=max(X0[1] * (X0[0] / 100.0) ** 2 - X0[2] - onu, 1e-4),
                            mnu=0.0, nnu=3.04437234493939579, YHe=0.2456699685624532,
                            num_massive_neutrinos=0, tau=tau)
            p.InitPower.set_params(As=2.1e-9, ns=X0[3], pivot_scalar=0.05)
            p.set_for_lmax(2600, lens_potential_accuracy=1)
            p.Reion.Reionization = reion
            onu = p.omnuh2
        r2 = camb.get_results(p)
        b = r2.get_cmb_power_spectra(p, CMB_unit=None, spectra=['unlensed_scalar'])['unlensed_scalar']
        return b[100:1997, 0]
    off = tt_at(0.0, False)
    on = tt_at(0.054, True)
    frac = np.max(np.abs(off * np.exp(-2.0 * 0.054) / on - 1.0))
    g('Ⓖ② reionisation off, times exp(-2 tau), is CAMB at tau = 0.054 to 0.5 per cent over 100-1996',
      frac < 5e-3, 'worst |ratio - 1| = %.4e' % frac)
    rec['tau_is_analytic_worst_frac'] = float(frac)

    #: Ⓖ④ the leg carries no factor two -- the thing `_mod()`'s halving repairs in the bank
    m0 = M6.Model6('lcdm')
    x4 = np.zeros(4)
    leg_binned = m0.cmb.binned(x4, 0.0)
    import _camb_leg as G                                                    # noqa: E402
    c = G.cosmology('S000')
    o = G.run_camb(c)
    lensed = SC.bin_three(np.arange(o['len'].shape[0], dtype=float),
                          o['len'][:, 0], o['len'][:, 3], o['len'][:, 1])[m0.cmb.ok]
    tt = SC.BLOCK[m0.cmb.ok] == 0
    ratio = float(np.mean(leg_binned[tt] / lensed[tt]))
    lo, hi = float(np.min(leg_binned[tt] / lensed[tt])), float(np.max(leg_binned[tt] / lensed[tt]))
    g("Ⓖ④ the leg's binned TT is CAMB's own lensed TT to within 5 per cent, so the bank's factor "
      "0.504672 is ABSENT and `_mod()`'s halving must not be applied to it",
      abs(ratio - 1.0) < 0.05, 'mean %.6f  range %.6f - %.6f' % (ratio, lo, hi))
    rec['operator_vs_camb_lensing'] = dict(mean=ratio, lo=lo, hi=hi,
                                           bank_factor_r7855=0.504672)
    return rec


def read_halves(m, tag, rec):
    out = {}
    for which in ('cmb', 'lens'):
        h = Half(m, which)
        r = EC.closed_envelope(h, 'the %s half of the CAMB leg (%s)' % (which, tag))
        sums = [s for s in EC.SUMS if m.cmb.s_lo - 1e-9 <= s <= m.cmb.s_hi + 1e-9]
        t0 = h.terms(list(r['x_at_node'][str(sums[0])][:4]) + [sums[0],
                                                               r['x_at_node'][str(sums[0])][4]])
        series = []
        for s in sums:
            x = r['x_at_node'].get(str(s))
            series.append(None if x is None else h.terms(list(x[:4]) + [s, x[4]]))
        key = 'chi2_lens' if which == 'lens' else 'chi2_cmb'
        vals = [None if t is None else t[key] for t in series]
        fin = [v for v in vals if v is not None]
        out[which] = dict(crossing_meV=r['crossing_meV'], min_at=r['min_at'],
                          totals=r['totals'], sums=sums, delta=r['delta'],
                          term=key, term_at_node=vals,
                          term_range=(max(fin) - min(fin)) if fin else None,
                          first_term_at_zero=t0[key])
    rec['halves_%s' % tag] = out
    return rec


def save(rec, t0):
    """⛔ written after EVERY envelope, not once at the end: each closed envelope is about twenty
    minutes and a container reclaimed mid-run would otherwise take all of them with it"""
    rec['minutes'] = round((time.time() - t0) / 60.0, 2)
    #: ⛔ ** MERGED, NOT OVERWRITTEN. **  *A resumed run SKIPS the gates, so writing `RAN` and
    #:   `FAILS` unconditionally replaced four green gates with two empty lists -- and the receipt's
    #:   own `A4` arm read that as "no gate ran" and went red.  The record of a gate that ran is not
    #:   the resuming run's to erase.*
    if RAN:
        rec['gates'] = dict(ran=RAN, failed=FAILS)
    rec.setdefault('gates', dict(ran=[], failed=[]))
    io.open(OUT, 'w', encoding='utf-8').write(json.dumps(rec, indent=1, sort_keys=True))
    print('  ⌗ saved %s at %.1f min' % (os.path.basename(OUT), rec['minutes']), flush=True)


def main():
    print(__doc__)
    t0 = time.time()
    want = [a for a in sys.argv[1:] if not a.startswith('-')] or ['unhalved', 'halved']
    rec = {}
    if os.path.exists(OUT):
        rec = json.load(io.open(OUT, encoding='utf-8'))      # resume: keep what already landed
    rec['leg'] = os.path.relpath(LEG, os.path.dirname(os.path.dirname(BW)))
    if 'units' not in rec or '--gates' in sys.argv:
        gates(rec)
        save(rec, t0)
    for tag, halve in (('unhalved', False), ('halved', True)):
        if tag not in want:
            continue
        print('\n  ══ the CAMB leg, amp_cmb %s ══' % tag, flush=True)
        if 'minimised_%s' % tag not in rec:
            rec['minimised_%s' % tag] = EC.closed_envelope(
                mod(halve), 'THE RULER MINIMISED on the CAMB leg (%s)' % tag)
            save(rec, t0)
        if 'calibrated_%s' % tag not in rec:
            rec['calibrated_%s' % tag] = EC.closed_envelope(
                calibrated(mod(halve)), 'CALIBRATED on the CAMB leg (%s)' % tag)
            save(rec, t0)
        if 'halves_%s' % tag not in rec:
            read_halves(mod(halve), tag, rec)
            save(rec, t0)
    print('\n  done in %.1f min; gates %d/%d'
          % (rec['minutes'], len(RAN) - len(FAILS), len(RAN)))


if __name__ == '__main__':
    main()
