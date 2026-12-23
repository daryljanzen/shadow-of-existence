# -*- coding: utf-8 -*-
"""r8008 (60) item ② SECOND PART — THE REMEDIED **CALIBRATED** COLUMN, WHICH IS THE LIMIT OF RECORD.

⛔ ** `_remedy.py`'s full-score read IS THE MINIMISED COLUMN, EXACTLY AS `_box.py`'s WAS. **  The
   same trap `_box_cal.py` was written for applies unchanged to the remedy: `Model6` as `_remedy.py`
   builds it carries the ruler MINIMISED, whose unremedied, unbounded value is `r8002`'s `185.401`;
   `202.047` -- the figure `r8007` and `r8009` ask the remedy to move -- is the CALIBRATED column,
   which `limits_nuhier.py:414-420` makes by attaching `r7864`'s drag-epoch ruler to the same model.
   *So the two columns are named rather than one standing for the other, and this file reads the
   remedy on the one the order is about.*

⌗ Nothing is retyped: the patch is `_remedy.remedy()` ITSELF, applied to `_box_cal.py`'s own
  calibrated model, under `_box.Whole` with the same bounds and `envelope_closed`'s own profiler.

    NODE=60 python3 _remedy_cal.py          writes `remedy_calibrated.json`
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import _box as B                                                             # noqa: E402
import _remedy as R                                                          # noqa: E402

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

    def _modc():
        """`_box_cal.py`'s own `_modc()`: `limits_nuhier.py:406-419` plus the calibrated attachment"""
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        r_inst = EC.L7864.Ruler(os.path.join(EC.R7864, 'rd_grid_nufd.npz'), 'r_drag',
                                "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                                'instrument')
        EC.L7864.attach(m, r_inst, M3, DI)
        return m

    unrem = json.load(io.open(os.path.join(HERE, 'box_calibrated.json'), encoding='utf-8'))

    fixed = _modc()
    moved = R.remedy(fixed, M3)

    rec = {'revision': 'r8008',
           'item': '② second part: the remedy on the CALIBRATED column',
           'column': 'calibrated (r7864 drag-epoch ruler attached, limits_nuhier.py:414-420)',
           'banks': B.BANKS, 'pol30': os.path.basename(R.POL30),
           'pp30': os.path.basename(R.PP30), 'sref': R.SREF,
           'extrapolated_above': R.EXTRAPOLATED_ABOVE, 'moved': moved,
           'unremedied': {b: {'crossing_meV': unrem['whole'][b]['crossing_meV'],
                              'min_at': unrem['whole'][b]['min_at']}
                          for b in ('none', 'hull')},
           'whole': {}}

    for bound in ('none', 'hull'):
        w = B.Whole(fixed, bound=bound)
        rec['whole'][bound] = EC.closed_envelope(
            w, 'THE CALIBRATED COLUMN, REMEDIED, BOUND = %s' % bound.upper())
        rec['whole'][bound]['norms_at_node'] = {
            k: B.norms(v) for k, v in rec['whole'][bound]['x_at_node'].items()}

    #: ⛔ every node above 0.45 is EXTRAPOLATED in the correction and is marked so, not dropped
    for bound in ('none', 'hull'):
        d = rec['whole'][bound]
        d['extrapolated_nodes'] = [float(s) for s in d['sums'] if s > R.EXTRAPOLATED_ABOVE]

    # ── Ⓡᶜ the Σ = 0 node is untouched on this column too, which is where the landed path is exact ─
    worst0 = max(abs(rec['whole'][b]['totals'][0] - unrem['whole'][b]['totals'][0])
                 for b in ('none', 'hull'))
    g('⛭ Ⓡᶜ ** THE REMEDY LEAVES THE `Σ = 0` NODE OF THE CALIBRATED COLUMN WHERE IT WAS **, under '
      'both readings of the cell -- the correction is weighted by `Σ/0.30`, so the column the limit '
      'is read against is unmoved at the sum the construction is exact at',
      worst0 < 5e-4, 'worst move of the zero node over the two bounds: %.3e' % worst0)

    print('\n  THE REMEDIED LIMIT OF RECORD, AGAINST ITS UNREMEDIED SELF')
    print('  ' + '-' * 104)
    for bound in ('none', 'hull'):
        q, p = rec['whole'][bound], unrem['whole'][bound]
        print('    bound %-5s  unremedied %10s meV  ->  remedied %10s meV   Sigma_min %.3f -> %.3f eV'
              % (bound,
                 ('%.4f' % p['crossing_meV']) if p['crossing_meV'] is not None else 'none',
                 ('%.4f' % q['crossing_meV']) if q['crossing_meV'] is not None else 'none',
                 p['min_at'], q['min_at']))

    with io.open(os.path.join(HERE, 'remedy_calibrated.json'), 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False))
    print('\n  %d check(s) ran, %d failed%s'
          % (len(RAN), len(FAILS), (': ' + '; '.join(FAILS)) if FAILS else ''))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.path.insert(0, B.R7884)
    sys.exit(main())
