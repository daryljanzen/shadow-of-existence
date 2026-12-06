#!/usr/bin/env python3
"""r7962 (60) item ① part two -- THE BANKED POTENTIAL AGAINST ITS OWN WRITER, CALLED ITS OWN WAY.

Order `r7961` rules the live operator built from the instrument's own banked `C_L^phiphi`.  Before
one operator is formed, the bank has to be reproducible: if the module that writes it does not
return what it holds, then the operator's input is not the object the crossings' lensing half read.

** THE CALL IS THE WRITER'S OWN, AND THE SWITCHES COME OUT OF THE BANK'S OWN FILE. **
`r7846_60_*/phiphi_point.py` builds `GrowthKDep(mnu, kk, a_start = a_of_eta(etaref))` with
`kk = logspace(KMIN, KMAX, 48)` and calls `phiphi.clpp(ls, mnu, etaref=etaref, growth=g)`.  This
module does exactly that, with `ARM`, `HIER`, `LH0`, `LOM`, `WBH2`, `NS`, `MNU` and `etaref` read
from `lcdm_S000.json` itself rather than assumed, on the bank's own `36` multipoles -- so a
difference cannot be a difference of configuration.

** AND THE ABSOLUTE FACTOR IS SEPARATED FROM THE SHAPE, because they are two different problems. **
`clpp` returns a SHAPE unless `PRIMNORM` is set; the constant it would apply is
`(4/9) A_s k_p^(1-ns)`, derived in `phiphi.py`'s own comment from the instrument's seed.  A constant
can be carried by an operator that takes a RATIO.  A TILT cannot: it means the two arrays are
different functions of `L`, and then one of them is not the potential the other is.

⌗ One point costs about `450` s -- the source build, not the projection.  This module makes ONE
  call and writes `provenance.json`.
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
R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
BANKF = os.path.join(R84, '_legs', 'pp_full', 'lcdm_S000.json')
OUT = os.path.join(HERE, 'provenance.json')

#: the constant `phiphi.py`'s own comment derives, written here as literals so the receipt can pin it
PRIM_AS, PRIM_KPIVOT, PRIM_NS = 2.1e-9, 0.05, 0.965
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    bank = json.load(io.open(BANKF, encoding='utf-8'))
    sw = dict(bank['switches'])
    for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[v] = '1'
    for k, v in sw.items():                       # the bank's OWN switches, copied from the bank
        os.environ[k] = str(v)
    R46 = glob.glob(os.path.join(BW, 'r7846_60_*'))[0]
    sys.path.insert(0, R46)
    import growth_kdep as GK                                                   # noqa: E402
    import phiphi as PPH                                                       # noqa: E402
    import ACOUSTIC_two_arm as A                                               # noqa: E402

    ls = [float(x) for x in bank['ls']]
    bc = np.asarray(bank['cl'], float)
    etaref = float(bank['etaref'])
    mnu = float(bank['mnu'])
    a_ref = float(A.a_of_eta(etaref))
    kk = np.logspace(np.log10(PPH.KMIN), np.log10(PPH.KMAX), 48)
    print('\n  the writer`s own call: etaref %.1f, a_ref %.8e, mnu %.2f, %d multipole(s), '
          'growth on %d k-node(s) from %.1e to %.1e'
          % (etaref, a_ref, mnu, len(ls), kk.size, kk[0], kk[-1]))
    gr = GK.GrowthKDep(mnu, kk=kk, a_start=a_ref)
    live = np.asarray(PPH.clpp(ls, mnu, etaref=etaref, growth=gr), float)
    dt = time.time() - t0

    AMP = (4.0 / 9.0) * PRIM_AS * PRIM_KPIVOT ** (1.0 - PRIM_NS)
    raw = live / bc
    res = (live * AMP) / bc
    slope = float(np.polyfit(np.log(np.asarray(ls, float)), np.log(res), 1)[0])
    out = dict(revision='r7962', node=60, item=1, part='provenance',
               bank=os.path.relpath(BANKF, BW), switches=sw, etaref=etaref, mnu=mnu,
               a_ref=a_ref, n_multipoles=len(ls), seconds=round(dt, 1),
               ls=ls, live=[float(v) for v in live], banked=[float(v) for v in bc],
               primnorm_constant=float(AMP),
               raw_ratio=dict(at_lmin=float(raw[0]), at_lmax=float(raw[-1])),
               residual_after_primnorm=dict(at_lmin=float(res[0]), at_lmax=float(res[-1]),
                                            spread=float(res.max() / res.min()),
                                            loglog_slope=slope))
    print('\n  Ⓟ  THE COMPARISON')
    print('  ' + '-' * 102)
    print('    as returned:      %.6e at L = %.0f  ->  %.6e at L = %.0f'
          % (raw[0], ls[0], raw[-1], ls[-1]))
    print('    the constant:     (4/9) A_s k_p^(1-ns) = %.6e' % AMP)
    print('    after it:         %.6f at L = %.0f  ->  %.6f at L = %.0f'
          % (res[0], ls[0], res[-1], ls[-1]))
    print('    the residual spans %.6f with a log-log slope of %.6f'
          % (res.max() / res.min(), slope))
    g('Ⓞ⓼ᵃ the ABSOLUTE factor is explained: the raw ratio is of the order of `1/AMP`, and applying '
      'the constant `%.6e` brings it to order one' % AMP,
      0.1 < res.max() < 10.0 and raw.min() > 1e7,
      'raw %.4e to %.4e; after the constant %.6f to %.6f'
      % (raw[0], raw[-1], res[0], res[-1]))
    g('Ⓞ⓼ THE BLOCK: a residual TILT of `%.6f` across the banked range survives the constant -- a '
      'log-log slope of `%.6f` -- so the writer called its own way does NOT return what the bank '
      'holds, and the two are different functions of `L` rather than one rescaled'
      % (res.max() / res.min(), slope),
      res.max() / res.min() > 1.05, 'spread %.6f, slope %.6f' % (res.max() / res.min(), slope))
    unrecorded = [k for k in ('PRIMNORM', 'NKP', 'BVEL', 'WRITER', 'MODULE') if k not in sw]
    out['unrecorded_knobs'] = unrecorded
    out['recorded_switches'] = sorted(sw)
    g('Ⓞ⓽ and the bank`s own record cannot settle which: it stores `%s` and none of `PRIMNORM`, '
      '`NKP`, `BVEL` or the writing module -- every one of which changes this object, and three of '
      'which landed revisions on this line changed' % ', '.join(sorted(sw)),
      {'PRIMNORM', 'NKP', 'BVEL'} <= set(unrecorded),
      'recorded %r; unrecorded of interest %r' % (sorted(sw), unrecorded))

    out['ran'], out['failed'] = list(RAN), list(FAILS)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d check(s), %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(OUT)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
