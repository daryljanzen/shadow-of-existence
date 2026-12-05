# -*- coding: utf-8 -*-
"""r7955+cc66 ② SUPPORT — 60's TWO COLUMNS RE-CLOSED ON THE COMMITTED BANK.

⛔ ** THIS EXISTS BECAUSE OF WHAT THE PROVENANCE CENSUS FOUND, AND IT IS NOT REGISTERED. **
`r7954`'s `refine.py` sets `POL_DIR` to `r7884_60_*/_legs/pol_full` and `PPGRID` to
`_legs/pp_full`, and `computations/beyond_the_wall/*/_legs/` is matched by `.gitignore`.  Those two
directories are therefore NOT in version control.  Their contents are not a copy of the rung bank
either: `44` of the `64` CMB files and `22` of the `32` lensing files are byte-identical to the
committed `pol_grid_bvel1_nufd_only` / `phiphi_grid_eta4000_bvel1_primnorm1_nufd_only`, and the
remaining `20` and `10` -- EXACTLY the positive-sum nodes `Model3.base` splines the sum direction
over -- differ, with a generator `config` that differs in the neutrino keys.

⇒ *So the `chi^2(Sum)` curve `60`'s refined crossings are read off cannot be rebuilt from the
committed tree, and the question "how much does that matter in meV" has a number.*  This module
measures it the only way that answers it: by CLOSING THE SAME ENVELOPE, through `60`'s own
`closed_envelope` on `60`'s own refined grid, against the COMMITTED bank.

⚠ ** WHAT THIS IS NOT. **  It is not a check of `60`'s arithmetic, which `units_and_crossings.py`
makes separately by re-evaluating the objective at `60`'s banked optima.  It is a measurement of one
input's provenance, and a difference it finds is a statement about the two banks, NOT a correction
to either column.

    python3 reclose_committed.py            # ~30 min; writes reclose_committed.json
"""
import glob
import io
import json
import os
import sys
import time

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
BANK = os.path.join(BW, 'bank')
R70 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R64 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R40 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]
R54 = glob.glob(os.path.join(BW, 'r7954_60_*'))[0]
OUT = os.path.join(HERE, 'reclose_committed.json')

#: the COMMITTED rung bank -- the same rung `envelope_closed` names, read from version control
POL_C = os.path.join(BANK, 'pol_grid_bvel1_nufd_only')
PP_C = os.path.join(BANK, 'phiphi_grid_eta4000_bvel1_primnorm1_nufd_only')

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R70)
sys.path.insert(0, R40)
import envelope_closed as EC                                                # noqa: E402

#: set AFTER importing EC, exactly as `refine.py` does -- EC's own import sets these two from its
#: RUNGS table and the caller then overrides them; here the override points at the committed bank
os.environ['POL_DIR'] = POL_C
os.environ['PPGRID'] = PP_C


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    import model3 as M3                                                     # noqa: E402
    import distances as DI                                                  # noqa: E402
    import model6 as M6                                                     # noqa: E402
    print('  CMB grid     : %s' % M3.POL_DIR)
    print('  lensing grid : %s' % M6.GRID)
    assert os.path.abspath(M3.POL_DIR) == os.path.abspath(POL_C), M3.POL_DIR
    assert os.path.abspath(M6.GRID) == os.path.abspath(PP_C), M6.GRID
    sys.stdout.flush()

    ref = json.load(io.open(os.path.join(R54, 'refine.json'), encoding='utf-8'))
    r_bank = EC.L7864.Ruler(os.path.join(R64, 'rd_grid_nufd.npz'), 'r_drag',
                            "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                            'instrument')
    LANDED = list(EC.SUMS)

    def _mod():
        m = M6.Model6('lcdm')
        raw = m.amp_cmb
        m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
        return m

    out = dict(revision='r7955', node='cc66', pol_dir=os.path.basename(POL_C),
               pp_grid=os.path.basename(PP_C), columns={})
    for col, calibrate in (('minimised', False), ('calibrated', True)):
        grid = sorted(set(LANDED) | set(round(float(v), 6)
                                        for v in ref['refined'][col]['extra_nodes']))
        EC.SUMS = grid
        m = _mod()
        if calibrate:
            EC.L7864.attach(m, r_bank, M3, DI)
        t1 = time.time()
        r = EC.closed_envelope(m, 'COMMITTED BANK -- %s' % col)
        r['seconds'] = round(time.time() - t1, 1)
        r['grid'] = [float(v) for v in grid]
        r['sixty_crossing_meV'] = float(ref['refined'][col]['crossing_meV'])
        r['sixty_seconds'] = float(ref['refined'][col]['seconds'])
        if r.get('crossing_meV') is not None:
            r['shift_meV'] = float(r['crossing_meV']) - r['sixty_crossing_meV']
        out['columns'][col] = r
        EC.SUMS = list(LANDED)
        json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True,
                  default=float)
        print('  wrote %s after %s' % (os.path.basename(OUT), col))
        sys.stdout.flush()

    out['seconds'] = round(time.time() - t0, 1)
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    for col, r in sorted(out['columns'].items()):
        print('  %-11s committed %s meV   against 60 %.4f   shift %s'
              % (col, ('%.4f' % r['crossing_meV']) if r.get('crossing_meV') else 'not reached',
                 r['sixty_crossing_meV'],
                 ('%+.4f meV' % r['shift_meV']) if r.get('shift_meV') is not None else '--'))
    print('  [%.1f s]' % (time.time() - t0))
    return 0


if __name__ == '__main__':
    sys.exit(main())
