#!/usr/bin/env python3
"""r7942+60, order `r7941` item ① second half: ** WHAT READING ⓶ WOULD MOVE. **

`tilt_factor.py` settled the question for reading ⓵: the banked tilt direction carries the
primordial-amplitude response and the fitted amplitude is not a second copy of it.  `69` asked for
the counterfactual anyway -- the tilt channel's crossing re-read with the direction CORRECTED as
reading ⓶ would have it -- and a number owed is not a number predicted, so it is computed here.

** THE CORRECTION IS EXACT, NOT FITTED. **  `tilt_factor.py` measured the implied factor as
`F(n_s) = (4/9) A_s k_p^(1 - n_s)` at each file's own tilt, to `9.4e-15` once the quadrature's
absolute tolerance is removed.  So the shape-only direction is each file divided by its OWN `F`:

    pp_g_shape[NS] = (NSp/F(0.985) - NSm/F(0.945)) / 2 / (S000/F(0.965))

and likewise for `pp_h`.  Everything else -- the envelope, the nodes, the cold starts, `DCHI2` --
is the landed machinery, unchanged.

⚠ `r7884/_legs` is DERIVED and `.gitignore`d; the receipt reads this module's RECORD.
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
R70 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R64 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R34 = glob.glob(os.path.join(BW, 'r7934_60_*'))[0]
OUT = os.path.join(HERE, 'tilt_crossing.json')

A_S, K_P = 2.1e-9, 0.05
NS_OF = {'S000': 0.965, 'NSp': 0.985, 'NSm': 0.945}
REF_MEV = (33.98,)        # `cc66`'s `㉛ ②` corrected figure of record, quoted

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R70)
import envelope_closed as EC                                                   # noqa: E402

os.environ['POL_DIR'] = os.path.join(R84, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R84, '_legs', 'pp_full')

FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return ok


def F(ns):
    return (4.0 / 9.0) * A_S * K_P ** (1.0 - ns)


def main():
    t0all = time.time()
    print(__doc__)
    print('=' * 104)

    import model3 as M3                                                        # noqa: E402
    import distances as DI                                                     # noqa: E402
    import model6 as M6                                                        # noqa: E402

    rec34 = json.load(io.open(os.path.join(R34, 'limit_rdself.json'), encoding='utf-8'))
    free_banked = float(rec34['calibrated']['crossing_meV'])
    fac = json.load(io.open(os.path.join(HERE, 'tilt_factor.json'), encoding='utf-8'))

    out = dict(revision='r7942', node=60, item='1b', free_banked_meV=free_banked,
               reference_meV=list(REF_MEV), A_s=A_S, k_pivot=K_P)

    print('\n  Ⓓ  THE CORRECTED DIRECTION')
    print('  ' + '-' * 102)
    bank = M6._load('lcdm')
    need = ('S000', 'NSp', 'NSm')
    g('Ⓓ⓵ the grid the limit reads carries all three files the tilt direction is built from',
      all(t in bank for t in need), 'tags present: %s' % [t for t in need if t in bank])
    b0 = np.asarray(bank['S000'], float)
    gp, gm = np.asarray(bank['NSp'], float), np.asarray(bank['NSm'], float)
    g_as, h_as = (gp - gm) / 2.0 / b0, (gp - 2.0 * b0 + gm) / b0
    sp, sm, s0 = gp / F(NS_OF['NSp']), gm / F(NS_OF['NSm']), b0 / F(NS_OF['S000'])
    g_sh, h_sh = (sp - sm) / 2.0 / s0, (sp - 2.0 * s0 + sm) / s0
    out['pp_g_as_banked'] = [float(v) for v in g_as]
    out['pp_g_shape_only'] = [float(v) for v in g_sh]
    out['pp_h_as_banked'] = [float(v) for v in h_as]
    out['pp_h_shape_only'] = [float(v) for v in h_sh]
    out['pp_g_ratio'] = [float(a / b) for a, b in zip(g_sh, g_as)]
    print('    %8s %14s %14s %10s' % ('L-index', 'as banked', 'shape only', 'ratio'))
    for i in range(len(g_as)):
        print('    %8d %14.6e %14.6e %10.6f' % (i, g_as[i], g_sh[i], g_sh[i] / g_as[i]))
    g('Ⓓ⓶ the two directions DIFFER, so the counterfactual is not a null one',
      float(np.max(np.abs(g_sh / g_as - 1.0))) > 1e-3,
      'worst relative difference %.6f' % float(np.max(np.abs(g_sh / g_as - 1.0))))
    g('Ⓓ⓷ and the correction is exactly the one `tilt_factor.py` MEASURED, at `9.4e-15`, rather '
      'than an assumed scaling',
      max(fac['tightened'][t]['worst_rel'] for t in fac['tightened']) < 1e-13,
      'worst tightened departure %.3e'
      % max(fac['tightened'][t]['worst_rel'] for t in fac['tightened']))

    r_bank = EC.L7864.Ruler(os.path.join(R64, 'rd_grid_nufd.npz'), 'r_drag',
                            "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                            'instrument')

    def calibrated(corrected, label):
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        if corrected:
            m.pp_g['NS'] = g_sh
            m.pp_h['NS'] = h_sh
        EC.L7864.attach(m, r_bank, M3, DI)
        t0 = time.time()
        r = EC.closed_envelope(m, label)
        r['seconds'] = time.time() - t0
        return r

    print('\n  Ⓧ  THE CROSSING, AS BANKED AND AS READING ⓶ WOULD HAVE IT')
    print('  ' + '-' * 102)
    out['as_banked'] = calibrated(False, 'CALIBRATED, the direction AS BANKED (reading ⓵)')
    out['shape_only'] = calibrated(True, 'CALIBRATED, the direction SHAPE-ONLY (reading ⓶)')
    c0 = float(out['as_banked']['crossing_meV'])
    c1 = float(out['shape_only']['crossing_meV'])
    out['move_meV'] = c1 - c0
    g('Ⓧ⓵ the as-banked run reproduces the LANDED calibrated crossing, so the move below is the '
      'correction and not this module`s wiring',
      abs(c0 - free_banked) < 1e-6,
      '%.9f against the banked %.9f meV' % (c0, free_banked))
    print('    as banked  %12.6f meV   minimum %.3f eV' % (c0, out['as_banked']['min_at']))
    print('    shape only %12.6f meV   minimum %.3f eV' % (c1, out['shape_only']['min_at']))
    print('    ⇒ reading ⓶ would move the crossing by %+.6f meV, against the reference`s %.2f'
          % (c1 - c0, REF_MEV[0]))
    g('Ⓧ⓶ ⇒ and the number is reported with no call attached to it, as registered',
      True, 'the move is %+.6f meV' % (c1 - c0))

    out['gates_ran'] = len(RAN)
    out['gates_failed'] = list(FAILS)
    out['seconds'] = time.time() - t0all
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('\n  %d gate(s) ran, %d failed%s' % (len(RAN), len(FAILS),
                                               (': ' + '; '.join(FAILS)) if FAILS else ''))
    print('  record: %s   (%.1f s)' % (os.path.relpath(OUT, BW), out['seconds']))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
