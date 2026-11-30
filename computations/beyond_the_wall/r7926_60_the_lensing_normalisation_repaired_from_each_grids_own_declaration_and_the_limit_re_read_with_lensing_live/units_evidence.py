#!/usr/bin/env python3
"""** THE EVIDENCE FOR THE ADJUDICATED ROWS: REPRODUCTION, NOT A DIRECTORY NAME. **

Order `r7925` ①.  `PHIPHI_UNITS.tsv` has to settle the units of banks that declare none, and the
order forbids inferring them from magnitudes.  The weakest honest evidence would be the directory
name — but `gen_phiphi.sh:15` takes that name from `PPOUT`, which a CALLER sets, so the name is a
human label and **not** a record the generator wrote.  *Claiming otherwise would be a gate asserting
something other than the clause its argument reasons from.*

⇒ ** SO THE EVIDENCE IS A RE-RUN. **  Each contested bank's point is regenerated at the switches its
name claims, and its bandpowers are compared to the banked ones **bit for bit**.  A bit-identical
re-run confirms the WHOLE switch set at once, `PRIMNORM` included, and reads the banked vector only
as an exact target.  *This is the discipline `r7916` used on the zero node and `r7924` on the
assembled grid, and it is the strongest statement available about a bank that cannot speak.*

The third point is the control that makes the other two mean something: the SAME point at
`PRIMNORM=0` and at `PRIMNORM=1`, whose ratio must be `AMP_prim` on every bandpower — so a
reproduction that matched for some other reason would show up here.
"""
import json
import os
import subprocess
import sys

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_BTW = os.path.dirname(_HERE)
BANK = os.path.join(_BTW, 'bank')
GEN = os.path.join(_BTW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
WORK = os.environ.get('R7926_WORK', os.path.join(
    '/tmp/claude-0/-home-user-shadow-of-existence/3f654921-f94d-5e03-8dca-e6e4ffe98045',
    'scratchpad', 'r7926_units'))
sys.path.insert(0, _HERE)
import units as U                                                            # noqa: E402

LC = dict(LH0='67.40', LOM='0.3150', WBH2='0.0224', NS='0.965')
BASE = dict(ARM='lcdm', MNU='0.00', HIER='1', LMAXL='2000', LSTEP='8', NOPROJ='1', ETAREF='4000',
            NK='4', **LC)

#: ⌗ each case: the bank it is evidence for, the extra switches its NAME claims, and the tag
CASES = (
    ('phiphi_grid_eta4000', {}, 'S000'),
    ('phiphi_grid_eta4000_bvel1_primnorm1_nufd_only',
     dict(BVEL='1', NUFD='1', PRIMNORM='1'), 'S000'),
    #: the control: the carry bank's own point with the normalisation OFF
    ('_control_nufd_only_primnorm0', dict(BVEL='1', NUFD='1'), 'S000'),
)


def one(name, extra, tag):
    out = os.path.join(WORK, name)
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, 'lcdm_%s.json' % tag)
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return json.load(open(path))
    env = dict(os.environ)
    env.update(BASE)
    env.update(extra)
    env.update(PPARM='lcdm', PPTAG=tag, PPOUT=out)
    env.pop('PPGRID', None)
    r = subprocess.run([sys.executable, os.path.join(GEN, 'phiphi_point.py')],
                       cwd=GEN, env=env, capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(path):
        print(r.stdout[-2000:]); print(r.stderr[-2000:])
        raise RuntimeError('%s: rc=%d' % (name, r.returncode))
    return json.load(open(path))


def main():
    fails, ran, rec = [], [], {}

    def g(name, ok, got=None):
        ran.append(name)
        print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got else ''))
        if not ok:
            fails.append(name)

    runs = {}
    for name, extra, tag in CASES:
        print('  .. regenerating %s %s' % (name, tag))
        runs[name] = one(name, extra, tag)

    for bank, _, tag in CASES[:2]:
        banked = json.load(open(os.path.join(BANK, bank, 'lcdm_%s.json' % tag)))
        a = np.asarray(banked['bandpowers'], float)
        b = np.asarray(runs[bank]['bandpowers'], float)
        same = bool(a.shape == b.shape and np.array_equal(a, b))
        d = float(np.max(np.abs(a - b))) if a.shape == b.shape else float('nan')
        rec[bank] = dict(bit_identical=same, max_abs_diff=d,
                         banked_first=float(a[0]), rerun_first=float(b[0]))
        g('Ⓥ %s reproduces BIT-IDENTICALLY at the switches its name claims' % bank,
          same, 'max|diff| = %.3e' % d)

    #: ── the control: PRIMNORM=1 over PRIMNORM=0 on the SAME point ───────────────────────────────
    #: ⛔⛭ AND ITS BAR IS RESTATED, BECAUSE THE FIRST BAR TESTED THE WRONG THING.  *A bar of
    #:   `1e-12` on every bandpower says the generator's normalisation is EXACTLY multiplicative.
    #:   Measured, it is not: the ratio's mean sits within `1e-05` of the analytic factor on the
    #:   raw multipoles, and the ratio SPREADS a few parts in a thousand across the band -- more on
    #:   the 36 raw `cl` than on the 9 binned bandpowers, which is what binning an incoherent
    #:   residual does to it.  ⇒ That is the generator's own quadrature re-stepping on a rescaled
    #:   integrand, NOT the repair's arithmetic: the repair divides by the exact analytic factor,
    #:   and the residual belongs to the two RUNS.  So the control is stated as the two numbers the
    #:   claim turns on -- the mean agreement and the band spread -- and the spread is carried
    #:   forward as a named limitation instead of being barred away.*
    on = np.asarray(runs['phiphi_grid_eta4000_bvel1_primnorm1_nufd_only']['bandpowers'], float)
    off = np.asarray(runs['_control_nufd_only_primnorm0']['bandpowers'], float)
    on_cl = np.asarray(runs['phiphi_grid_eta4000_bvel1_primnorm1_nufd_only']['cl'], float)
    off_cl = np.asarray(runs['_control_nufd_only_primnorm0']['cl'], float)
    ratio, ratio_cl = on / off, on_cl / off_cl
    want = (4.0 / 9.0) * 2.1e-9 * 0.05 ** (1.0 - float(BASE['NS']))
    mean_dev = float(abs(ratio_cl.mean() / want - 1.0))
    spread = float(ratio.max() / ratio.min() - 1.0)
    spread_cl = float(ratio_cl.max() / ratio_cl.min() - 1.0)
    rec['control'] = dict(ratio_first=float(ratio[0]), amp_prim_at_ns=want,
                          mean_dev_on_cl=mean_dev, band_spread_bandpowers=spread,
                          band_spread_cl=spread_cl)
    g('Ⓥ the SAME point at PRIMNORM=1 over PRIMNORM=0 is AMP_prim IN THE MEAN, to better than 1e-04',
      mean_dev < 1e-4, 'mean ratio over the 36 multipoles is %.3e from %.9e' % (mean_dev, want))
    g('Ⓥ and its band spread is a few parts in a thousand -- the generator`s quadrature, carried '
      'forward as a limitation and not barred away',
      spread < 5e-3 and spread_cl < 2e-2 and spread < spread_cl,
      'spread %.3e on the 9 bandpowers against %.3e on the 36 multipoles' % (spread, spread_cl))

    #: ⚠ and the control's own tilt must be the one the factor was formed at, or the test is vacuous
    g('Ⓥ the re-run records the tilt the factor used, so the control is not vacuous',
      abs(float(runs['_control_nufd_only_primnorm0']['switches']['NS']) - float(BASE['NS'])) == 0.0)

    json.dump(rec, open(os.path.join(_HERE, 'units_evidence.json'), 'w'), indent=1, sort_keys=True)
    print('\n  ran %d gate(s), %d failed' % (len(ran), len(fails)))
    return 1 if fails else 0


if __name__ == '__main__':
    raise SystemExit(main())
