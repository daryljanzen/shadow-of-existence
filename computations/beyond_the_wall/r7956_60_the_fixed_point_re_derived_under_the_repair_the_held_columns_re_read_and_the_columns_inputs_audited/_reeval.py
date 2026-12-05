"""r7956 (60) item ① helper -- re-evaluate ONE recorded vector with the thread pin ABSENT.

`fixedpoint.py` imports `r7944`'s module, which pins every BLAS thread variable to `1` before numpy
loads.  `r7954`'s `crossings.py` did not.  This script is the same evaluation with no pin, run in
its own process, so the gap between the record and the pinned re-evaluation can be ATTRIBUTED
rather than guessed at.  It prints one JSON object and nothing else.
"""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R54 = glob.glob(os.path.join(BW, 'r7954_60_*'))[0]
R64 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R70 = glob.glob(os.path.join(BW, 'r7870_60_*'))[0]

os.environ['RUNG'] = 'nufd_only'
sys.path.insert(0, R70)
import envelope_closed as EC                                                   # noqa: E402
os.environ['POL_DIR'] = os.path.join(R84, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R84, '_legs', 'pp_full')
import model3 as M3                                                            # noqa: E402
import distances as DI                                                         # noqa: E402
import model6 as M6                                                            # noqa: E402

AT = 0.06
rec = json.load(open(os.path.join(R54, 'refine.json'), encoding='utf-8'))
x = [float(v) for v in rec['x_at_node']['calibrated']['%g' % AT]]
banked = float(dict(zip(['%.10g' % s for s in rec['refined']['calibrated']['sums']],
                        rec['refined']['calibrated']['totals']))['%.10g' % AT])

m = M6.Model6('lcdm')
raw = m.amp_cmb
m.amp_cmb = lambda x4, s, _r=raw: _r(x4, s) / 2.0
EC.L7864.attach(m, EC.L7864.Ruler(os.path.join(R64, 'rd_grid_nufd.npz'), 'r_drag', 'u', 'i'),
                M3, DI)
got = float(m.chi2(list(x[:4]) + [AT, float(x[4])]))
print(json.dumps(dict(banked=banked, unpinned=got, gap=got - banked,
                      threads_pinned=bool(os.environ.get('OMP_NUM_THREADS') == '1'))))
