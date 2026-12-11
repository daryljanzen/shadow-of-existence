#!/usr/bin/env python3
"""r7982 (60) — ONE ENVELOPE LEG of item ③: the closed envelope on ONE polarisation bank.

Run by `limit.py`, twice, on PURE banks differing only in `DNEFF`.  `r7974`'s own wiring, verbatim
except for the bank: `Model6('lcdm')` with the `FOURPI` halving and `r7864`'s own drag ruler
attached, then ONE `EC.closed_envelope` call.  Nothing is concluded here.

    POL_DIR=... PPGRID=... LEG=<name> OUT=<json> python3 _env.py
"""
import glob
import io
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7870 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R7940 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]
R7864 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')

#: ⛔ `envelope_closed` SETS these at its own import, so they are held and re-asserted after it
_WANT_POL, _WANT_PP = os.environ['POL_DIR'], os.environ['PPGRID']
os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R7870)
sys.path.insert(0, R7940)
import envelope_closed as EC                                                   # noqa: E402
os.environ['POL_DIR'], os.environ['PPGRID'] = _WANT_POL, _WANT_PP
sys.path.insert(0, R7846)
import model3 as M3                                                            # noqa: E402
import distances as DI                                                         # noqa: E402
import model6 as M6                                                            # noqa: E402


def main():
    t0 = time.time()
    leg = os.environ.get('LEG', '?')
    mod = M6.Model6('lcdm')
    _raw = mod.amp_cmb
    mod.amp_cmb = lambda x4, s, _r=_raw: _r(x4, s) / 2.0
    ruler = EC.L7864.Ruler(os.path.join(R7864, 'rd_grid_nufd.npz'), 'r_drag',
                           "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                           'instrument')
    EC.L7864.attach(mod, ruler, M3, DI)
    out = EC.closed_envelope(mod, 'r7982 (3) -- CALIBRATED, %s' % leg)
    rec = dict(leg=leg, asked_pol=os.path.basename(_WANT_POL),
               pol_dir=os.path.basename(os.path.realpath(M3.POL_DIR)),
               asked_pp=os.path.basename(_WANT_PP),
               pp_dir=os.path.basename(os.path.realpath(os.environ['PPGRID'])),
               livelens=bool(getattr(M3, 'LIVELENS', False)),
               sums=[float(v) for v in out['sums']],
               totals=[float(v) for v in out['totals']],
               delta=[float(v) for v in out['delta']],
               min_at=float(out['min_at']), dips=out['dips'], passes=int(out['passes']),
               crossing_meV=(float(out['crossing_meV']) if out['crossing_meV'] else None),
               x_at_node=out['x_at_node'], seconds=float(time.time() - t0))
    io.open(os.environ['OUT'], 'w', encoding='utf-8').write(
        json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('@@%s  bank=%s  min_at=%.4f  crossing=%s  passes=%d  %.1f s'
          % (leg, rec['pol_dir'], rec['min_at'],
             ('%.8f' % rec['crossing_meV']) if rec['crossing_meV'] else 'none',
             rec['passes'], rec['seconds']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
