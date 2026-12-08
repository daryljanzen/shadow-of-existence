#!/usr/bin/env python3
"""r7968 (60) item ② part two — THE CALIBRATED COARSE COLUMN WITH THE OPERATOR'S PARAMETER
RESPONSE FROZEN, one configuration per invocation.

⚑ ** THE COLUMN IS BUILT EXACTLY AS `r7966`'s `limit_live_columns.py` BUILT IT **, line for line:
`Model6` with `amp_cmb` halved, the instrument's own ruler attached on the instance, through
`r7870`'s own `closed_envelope`.  Only the environment differs, and only in `LIVEFREEZE`.  ⌗ *The
import ORDER matters and is `r7884`'s rule: `RUNG` before `envelope_closed`, `POL_DIR` and `PPGRID`
after it and before `model6`.*

⛔ ** THE COMPARISON IS BETWEEN COARSE COLUMNS, NEVER AGAINST A REFINED FIGURE. **  A coarse crossing
is a line drawn across `50` meV, so the only defensible reading is a DIFFERENCE between columns
measured the same way.  `r7966`'s live coarse calibrated crossing is `142.4179` meV and `r7954`'s
frozen coarse is `128.7677`; both are coarse and both are quoted from their own records.

    LIVEFREEZE=all python3 separate_column.py
    LIVEFREEZE=H0  python3 separate_column.py
    LIVELENS=0     python3 separate_column.py        # the frozen template, as a control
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
R42 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]
#: the two coarse figures of record this difference is read against, quoted from their own records
LIVE_COARSE, FROZEN_COARSE = 142.4179, 128.7677

R40 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R70)
sys.path.insert(0, R40)
import envelope_closed as EC                                                   # noqa: E402

#: ⛔ AFTER the import and BEFORE `model6` is imported -- `r7884`'s own ordering rule
os.environ['POL_DIR'] = os.path.join(R84, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R84, '_legs', 'pp_full')


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    #: ⌗ inside `main`, after `envelope_closed` has extended `sys.path` -- which is where
    #: `limit_live_columns.py` imports them, and the reason is that the path is not complete until
    #: that import has run
    import model3 as M3                                                        # noqa: E402
    import distances as DI                                                     # noqa: E402
    import model6 as M6                                                        # noqa: E402
    tag = (os.environ.get('LIVEFREEZE', '').strip() or
           ('livelens0' if not M3.LIVELENS else 'live'))
    out_path = os.path.join(HERE, 'column_%s.json' % tag.replace(',', '_').lower())
    print('\n  configuration: LIVELENS %s, LIVEFREEZE %s  -> %s'
          % (M3.LIVELENS, sorted(M3.LIVEFREEZE) or 'nothing', os.path.basename(out_path)))

    #: the standing identity, so the column is read on the repaired units whatever is frozen
    mod0 = M3.Model3('lcdm')
    worst = 0.0
    for j, k in enumerate(M3.KEYS4):
        for sg, v in (('p', +1.0), ('m', -1.0)):
            ops = (M3.operators_at(0.0, {k: v}) if M3.LIVELENS else M3.operators_at(0.0))
            bank = M3._bin_through(ops, *M3._load('lcdm', '%s%s' % (k, sg)))[mod0.ok]
            x4 = [0.0] * 4
            x4[j] = v
            m = np.asarray(mod0.binned(x4, 0.0), float)
            worst = max(worst, float(np.max(np.abs(m / bank - 1.0))))
    print('    the bank identity at each direction`s own offset: worst %.3e' % worst)
    #: ⛔ *a frozen direction's offset is suppressed in the operator but NOT in the bank side, so this
    #:   identity is NOT expected to hold at round-off when something is frozen -- it is printed as
    #:   a number and asserted only where nothing is frozen.*
    if not M3.LIVEFREEZE and worst >= 1e-10:
        raise SystemExit('the bank identity fails with nothing frozen: %.3e' % worst)

    r_bank = EC.L7864.Ruler(os.path.join(R64, 'rd_grid_nufd.npz'), 'r_drag',
                            "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                            'instrument')
    m = M6.Model6('lcdm')
    raw = m.amp_cmb
    m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
    EC.L7864.attach(m, r_bank, M3, DI)
    t1 = time.time()
    r = EC.closed_envelope(m, 'CALIBRATED, LIVEFREEZE=%s' % (tag,))
    r['seconds'] = round(time.time() - t1, 1)

    rec = dict(revision='r7968', node=60, item=2, part='column', tag=tag,
               livelens=bool(M3.LIVELENS), freeze=sorted(M3.LIVEFREEZE),
               bank_identity_worst=worst, column=r,
               live_coarse_of_record=LIVE_COARSE, frozen_coarse_of_record=FROZEN_COARSE)
    c = r.get('crossing_meV')
    if c is not None:
        rec['crossing_meV'] = float(c)
        rec['move_from_live_coarse'] = float(c) - LIVE_COARSE
        rec['move_from_frozen_coarse'] = float(c) - FROZEN_COARSE
        print('\n    crossing %.4f meV   against the live coarse %.4f (%+.4f) and the frozen '
              'coarse %.4f (%+.4f)'
              % (c, LIVE_COARSE, float(c) - LIVE_COARSE, FROZEN_COARSE,
                 float(c) - FROZEN_COARSE))
    else:
        print('\n    the column does not reach its crossing')
    rec['seconds'] = round(time.time() - t0, 1)
    json.dump(rec, io.open(out_path, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  wrote %s   [%.1f s]' % (os.path.basename(out_path), time.time() - t0))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
