# -*- coding: utf-8 -*-
"""r8008 (60) item ① SECOND PART — THE SAME THREE BOUNDS ON THE **CALIBRATED** COLUMN.

⛔ ** `_box.py`'s full-score read IS THE MINIMISED COLUMN, NOT THE LIMIT OF RECORD, AND THE
   DIFFERENCE IS 16.6 meV. **  `Model6` as `_box.py` builds it carries the ruler MINIMISED, which is
   `r8002`'s `185.401` -- reproduced there to the digit.  `202.047`, the figure the order asks
   about, is the CALIBRATED column: `limits_nuhier.py:414-420` attaches `r7864`'s drag-epoch ruler to
   the same model before profiling it.  *So this file does that attachment, under the same three
   bounds, and the two columns are kept apart by name rather than one standing for the other.*

⌗ Nothing is retyped: `Whole` and `violation` are IMPORTED from `_box.py`, the attachment is
  `envelope_closed`'s own `L7864.attach` with `limits_nuhier`'s own `Ruler` arguments, and the
  assembly is `limits_nuhier.assemble` exactly as `_box.py` calls it.

    NODE=60 python3 _box_cal.py          writes `box_calibrated.json`
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import _box as B                                                             # noqa: E402

FAILS, RAN = [], []


def g(name, ok, got=None):
    RAN.append(name)
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('\n        %s' % got) if got else ''))
    if not ok:
        FAILS.append(name)
    return ok


def main():
    import limits_nuhier as LN                                               # noqa: E402
    print(__doc__)
    print('=' * 104)
    os.makedirs(B.WORK, exist_ok=True)
    LN.CARRY_POL = os.path.join(LN.BANK, B.BANKS['carry_pol'])
    LN.CARRY_PP = os.path.join(LN.BANK, B.BANKS['carry_pp'])
    LN.NEW_POL = os.path.join(LN.BANK, B.BANKS['new_pol'])
    LN.NEW_PP = os.path.join(LN.BANK, B.BANKS['new_pp'])
    LN.WORK = B.WORK
    LN.OUT_POL = os.path.join(B.WORK, 'pol_full')
    LN.OUT_PP = os.path.join(B.WORK, 'pp_full')
    os.environ['POL_DIR'] = LN.OUT_POL
    os.environ['PPGRID'] = LN.OUT_PP
    man = LN.assemble()
    print('\n  the grid assembled: %d carried, %d new' % (len(man['carried']), len(man['new'])))

    sys.path.insert(0, B.R7846)
    import model6 as M6                                                      # noqa: E402
    import model3 as M3                                                      # noqa: E402
    import distances as DI                                                   # noqa: E402
    sys.path.insert(0, B.R7870)
    import envelope_closed as EC                                             # noqa: E402
    B.M6 = M6

    ref = json.load(io.open(os.path.join(B.R8002, 'limit_of_record.json'), encoding='utf-8'))

    def _modc():
        """`limits_nuhier.py:406-419`'s own `_mod()` plus its own calibrated attachment"""
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        r_inst = EC.L7864.Ruler(os.path.join(EC.R7864, 'rd_grid_nufd.npz'), 'r_drag',
                                "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                                'instrument')
        EC.L7864.attach(m, r_inst, M3, DI)
        return m

    rec = {'revision': 'r8008', 'item': '① second part: the three bounds on the CALIBRATED column',
           'column': 'calibrated (r7864 drag-epoch ruler attached, limits_nuhier.py:414-420)',
           'r8002_calibrated_crossing_meV': ref['calibrated'].get('crossing_meV'),
           'r8002_calibrated_min_at': ref['calibrated'].get('min_at'),
           'r8002_minimised_crossing_meV': ref['minimised'].get('crossing_meV'),
           'bounds': ['none'] + list(B.BOUNDS), 'whole': {}}

    for b in ['none'] + list(B.BOUNDS):
        w = B.Whole(_modc(), bound=b)
        rec['whole'][b] = EC.closed_envelope(w, 'THE CALIBRATED COLUMN, BOUND = %s' % b.upper())
        rec['whole'][b]['norms_at_node'] = {k: B.norms(v)
                                            for k, v in rec['whole'][b]['x_at_node'].items()}

    c_none = rec['whole']['none']['crossing_meV']
    g('Ⓐ⑥ WITH THE BOUND OFF THE CALIBRATED COLUMN IS r8002\'s 202.047 -- so this file reads the '
      'LIMIT OF RECORD and not the minimised envelope beside it',
      c_none is not None and ref['calibrated'].get('crossing_meV') is not None
      and abs(c_none - float(ref['calibrated']['crossing_meV'])) < 1e-6,
      'this read %s against r8002\'s %s'
      % (c_none, ref['calibrated'].get('crossing_meV')))

    print('\n  HOW MUCH OF 202.047 SURVIVES')
    print('  ' + '-' * 104)
    for b in ['none'] + list(B.BOUNDS):
        q = rec['whole'][b]
        print('    bound %-5s  crossing %14s meV   Sigma_min %.3f eV'
              % (b, ('%.4f' % q['crossing_meV']) if q['crossing_meV'] is not None
                 else 'none in range', q['min_at']))

    with io.open(os.path.join(HERE, 'box_calibrated.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d check(s) ran, %d failed%s'
          % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.path.insert(0, B.R7884)
    sys.exit(main())
