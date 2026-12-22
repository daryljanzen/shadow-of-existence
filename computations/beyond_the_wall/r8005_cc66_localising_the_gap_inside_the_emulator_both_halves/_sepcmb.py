# -*- coding: utf-8 -*-
"""r8005 (cc66) item ① third part -- THE SAME SEPARATION ON THE CMB HALF, so ① and ② are tested for
ONE cause rather than reported as two symptoms.

`②`'s separation (`_sep.py`) found the `phi-phi` sum-node interpolation innocent to better than one
per cent and put the whole lensing departure on the response carried from `Sum = 0`.  `Model3`'s
`555`-bin half is built the same way -- a banked `operators_at(sum)` times a four-direction response
whose derivatives are measured at `Sum = 0` -- so the same test applies and it is the test that says
whether ① and ② have one cause.

⛭ ** THE TEST. **  At `x4 = 0`, the arm's own centre, the response factor is exactly `1` by
construction and only the sum interpolation is exercised.  Compare the emulated `chi2_cmb(0, Sum)`
with `chi2_of` on live CAMB at the CENTRE's physical parameters for the same `Sum`, on the
instrument's own `555`-bin ladder so the masks match.  ⇒ *If the centre tracks and the profile's
points do not, the defect is the carried response and not the bank.*

    python3 -I _sepcmb.py

Resumable: one JSON per node under `_sepcmbnodes/`.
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
import model6 as M6                                                          # noqa: E402

sys.path.insert(0, HERE)
import _live as LV                                                           # noqa: E402

OUT = os.path.join(HERE, '_sepcmbnodes')
TAU0 = 0.054
ZERO = [0.0, 0.0, 0.0, 0.0]


def main():
    os.makedirs(OUT, exist_ok=True)
    m = M6.Model6('lcdm')
    sums = json.load(io.open(os.path.join(R02, 'halves.json'),
                             encoding='utf-8'))['halves']['cmb']['sums']
    rows = []
    for s in sums:
        s = float(s)
        path = os.path.join(OUT, '%.3f.json' % s)
        if os.path.exists(path):
            rows.append(json.load(io.open(path, encoding='utf-8')))
            print('  skip (already done): %.3f' % s, flush=True)
            continue
        ph = m.cmb.phys(ZERO, s)
        emu = float(m.cmb.chi2_cmb(ZERO, s))
        ls, tt, te, ee, _raw, _rd = LV.solve(ph['H0'], ph['OM'], ph['WB'], ph['NS'], TAU0, s)
        two = LV.score_two_masks(ls, tt, te, ee)
        rec = dict(sum=s, at='x4 = 0, the arm centre, where the response factor is exactly 1',
                   phys={k: float(v) for k, v in ph.items()}, tau=TAU0,
                   emulated_chi2_cmb=emu, masks=two,
                   shortfall_ladder=float(two['ladder']['chi2'] - emu))
        json.dump(rec, io.open(path, 'w', encoding='utf-8'), indent=1, sort_keys=True)
        rows.append(rec)
        print('  Sigma=%-5s  emulated %10.4f  live555 %10.4f  shortfall %+9.4f'
              % (s, emu, two['ladder']['chi2'], rec['shortfall_ladder']), flush=True)

    prof = json.load(io.open(os.path.join(HERE, 'live_cmb.json'),
                             encoding='utf-8'))['emulator_half']
    out = dict(item='(60) ① -- the separation', revision='r8005', node='cc66', tau=TAU0,
               sums=[r['sum'] for r in rows],
               centre_emulated=[r['emulated_chi2_cmb'] for r in rows],
               centre_live_ladder=[r['masks']['ladder']['chi2'] for r in rows],
               centre_shortfall=[r['shortfall_ladder'] for r in rows],
               profile_shortfall=prof['shortfall'],
               response_contribution=[float(a - b) for a, b in
                                      zip(prof['shortfall'],
                                          [r['shortfall_ladder'] for r in rows])])
    with io.open(os.path.join(HERE, 'cmb_separation.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(out, indent=1, sort_keys=True))
    print('\n  Sigma   centre shortfall   profile shortfall   the response`s share')
    for s, a, b, c in zip(out['sums'], out['centre_shortfall'], out['profile_shortfall'],
                          out['response_contribution']):
        print('   %-6s %15.4f %19.4f %21.4f' % (s, a, b, c))
    print('\n  wrote cmb_separation.json')
    return 0


if __name__ == '__main__':
    sys.exit(main())
