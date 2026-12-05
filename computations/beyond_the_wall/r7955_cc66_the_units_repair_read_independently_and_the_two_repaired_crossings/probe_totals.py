# -*- coding: utf-8 -*-
"""r7955+cc66 ② — 60's BANKED TOTALS RE-EVALUATED THROUGH THE OBJECTIVE, ON A NAMED BANK.

`r7954`'s `refine.json` carries, per column, both the envelope's `totals` and the `x_at_node` they
were reached at.  ** That pair is checkable without redoing the minimisation: the objective
evaluated at the banked argmin must return the banked total. **  What that does and does not
establish is stated rather than implied:

  * it DOES establish that the `chi^2` my reader consumes is the instrument's own value at the
    banked point -- not a transcription, and not a number from a different grid or treatment;
  * it does NOT establish that the banked point is a minimum.  A closed envelope is a lower
    envelope over the basins reached, which is `60`'s own stated limitation, and re-evaluating at
    its argmin cannot widen that.

The bank is an ARGUMENT, because `model3` and `model6` read `POL_DIR` and `PPGRID` at import and one
process can therefore hold one bank.  That is what makes the two banks comparable at all: each is
read by its own process, through the same code, at the same points.

    python3 probe_totals.py <column> <pol_dir> <pp_dir>      # -> one JSON object on stdout
"""
import glob
import io
import json
import os
import sys

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[_v] = '1'

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R70 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]
R64 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R40 = glob.glob(os.path.join(BW, 'r7940_60_*'))[0]
R54 = glob.glob(os.path.join(BW, 'r7954_60_*'))[0]

#: `CALIBRATE` is the only thing that separates the two columns in `refine.py`'s own JOBS table,
#: and it is reproduced from that table rather than guessed: ('minimised', None, False) and
#: ('calibrated', None, True).  The held columns are NOT handled here -- `69` states they were held
#: at a point found under the old units and `60` re-derives that point in `r7956`.
CALIBRATE = {'minimised': False, 'calibrated': True}


def run(column, pol_dir, pp_dir):
    os.environ['RUNG'] = 'nufd_only'
    sys.path.insert(0, R70)
    sys.path.insert(0, R40)
    import envelope_closed as EC
    #: set AFTER importing EC, exactly as `refine.py` does at its own line 51
    os.environ['POL_DIR'] = pol_dir
    os.environ['PPGRID'] = pp_dir
    import model3 as M3
    import distances as DI
    import model6 as M6

    assert os.path.abspath(M3.POL_DIR) == os.path.abspath(pol_dir), M3.POL_DIR
    assert os.path.abspath(M6.GRID) == os.path.abspath(pp_dir), M6.GRID

    m = M6.Model6('lcdm')
    raw = m.amp_cmb
    #: `refine.py`'s own `_mod()`: the CMB amplitude halved before anything else touches the model
    m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
    if CALIBRATE[column]:
        r_bank = EC.L7864.Ruler(os.path.join(R64, 'rd_grid_nufd.npz'), 'r_drag',
                                "this instrument's own drag epoch ON THE REPAIRED BACKGROUND",
                                'instrument')
        EC.L7864.attach(m, r_bank, M3, DI)

    ref = json.load(io.open(os.path.join(R54, 'refine.json'), encoding='utf-8'))
    col = ref['refined'][column]
    xs = ref['x_at_node'][column]
    rows = []
    for s, banked in zip(col['sums'], col['totals']):
        key = str(s)
        if key not in xs:
            rows.append(dict(sum=float(s), banked=float(banked), mine=None, missing_x=True))
            continue
        x = [float(v) for v in xs[key]]
        mine = float(m.chi2(list(x[:4]) + [float(s), x[4]]))
        rows.append(dict(sum=float(s), banked=float(banked), mine=mine,
                         gap=mine - float(banked), x=x))
    return dict(column=column, pol_dir=os.path.abspath(pol_dir),
                pp_dir=os.path.abspath(pp_dir), calibrated=bool(CALIBRATE[column]),
                dchi2=float(EC.DCHI2), rows=rows)


def main(argv):
    if len(argv) != 4 or argv[1] not in CALIBRATE:
        sys.stderr.write('usage: probe_totals.py <%s> <pol_dir> <pp_dir>\n'
                         % '|'.join(sorted(CALIBRATE)))
        return 2
    try:
        out = run(argv[1], argv[2], argv[3])
    except BaseException as exc:
        json.dump(dict(blocked='%s: %s' % (type(exc).__name__, exc)), sys.stdout)
        sys.stdout.write('\n')
        return 3
    json.dump(out, sys.stdout, sort_keys=True)
    sys.stdout.write('\n')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
