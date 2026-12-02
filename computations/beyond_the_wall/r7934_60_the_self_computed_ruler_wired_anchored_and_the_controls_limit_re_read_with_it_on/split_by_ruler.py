# -*- coding: utf-8 -*-
"""r7934+60 ⓿ — WHICH RULER THE CALIBRATED COLUMN ACTUALLY USES, AND WHAT MY OWN SPLIT REPORTED.

⛔ **THIS IS A CORRECTION I OWE, AND IT IS LOAD-BEARING FOR THE ORDER THAT ASKED FOR THIS WORK.**
`69` read `model3.chi2_bao` and concluded the BAO ruler is a number from the caller, so the term is
blind to the sum.  That is true of **`model3`'s own paths** — `RDFIX` and the minimised one.  It is
**not** true of the **calibrated column of the limit of record**: `limits_nuhier.py` builds
`r7864`'s `Ruler` on `rd_grid_nufd.npz`, a `r_d(ω_m, ω_b, Σ)` table, and `attach` REPLACES
`mod.cmb.chi2` wholesale — so that column never reaches `chi2_bao` at all and has carried a
sum-dependent instrument ruler since `r7864`.

⇒ **And the number that misled the order is mine.** `r7926`'s `limit_split.py` calls `mod.chi2`,
the UNATTACHED model, so its `BAO 14.484 → 14.463, falling slightly` is a fact about a model the
calibrated limit does not use.  *That is the split's defect, not the order's error: `69` read what
this seat published.*

This module measures all three rulers at the same points so the three statements can be told apart.

    python3 split_by_ruler.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
R7884 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
R7864 = glob.glob(os.path.join(BW, 'r7864_60_*'))[0]
R7932 = glob.glob(os.path.join(BW, 'r7932_60_*'))[0]
R7842 = glob.glob(os.path.join(BW, 'r7842_60_*'))[0]

os.environ['POL_DIR'] = os.path.join(R7884, '_legs', 'pol_full')
os.environ['PPGRID'] = os.path.join(R7884, '_legs', 'pp_full')
os.environ.pop('RDSELF', None)
sys.path.insert(0, HERE)
sys.path.insert(0, R7864)
sys.path.insert(0, R7842)
import rd_fast as RF                                                        # noqa: E402
import limits as L7864                                                      # noqa: E402
import model3 as M3                                                         # noqa: E402
import distances as DI                                                      # noqa: E402

SUMS = (0.0, 0.06, 0.15, 0.30)
AT = 0.06
PT = dict(LH0='68.5455795', LOM='0.31482102786748034', WBH2='0.02239991655301307')

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


print(__doc__)
print('=' * 100)

# ------------------------------------------------------------------------------------------- Ⓦ
print('\nⓌ  WHAT THE CALIBRATED COLUMN IS BUILT ON, READ OFF THE LIMIT MODULE\'S PARSE TREE')
import ast                                                                  # noqa: E402
_src = io.open(os.path.join(R7884, 'limits_nuhier.py'), encoding='utf-8').read()
_tree = ast.parse(_src)
_calls = [n for n in ast.walk(_tree) if isinstance(n, ast.Call)]
_attaches = [n for n in _calls if isinstance(n.func, ast.Attribute) and n.func.attr == 'attach']
_rulers = [n for n in _calls if isinstance(n.func, ast.Attribute) and n.func.attr == 'Ruler']
check('Ⓦ⓵ the limit module BUILDS a ruler and ATTACHES it, which is a fact about its parse tree '
      'and not about its prose: so the calibrated column is scored through a replaced `chi2` and '
      'never reaches `model3`\'s own BAO path at all',
      len(_rulers) == 1 and len(_attaches) == 1,
      '%d Ruler construction(s), %d attach call(s)' % (len(_rulers), len(_attaches)))
_fn = [n for n in ast.walk(ast.parse(io.open(os.path.join(R7864, 'limits.py'),
                                             encoding='utf-8').read()))
       if isinstance(n, ast.FunctionDef) and n.name == 'attach']
_assigns = [t.attr for n in ast.walk(_fn[0]) if isinstance(n, ast.Assign)
            for t in n.targets if isinstance(t, ast.Attribute)]
check('Ⓦ⓶ and `attach` replaces the model\'s own `chi2`, so the substitution is total rather than '
      'a wrapper around the landed term -- which is why the frozen ruler cannot be reached from '
      'that column and why a split taken off the UNATTACHED model is about a different object',
      'chi2' in _assigns,
      'attach assigns %s' % ', '.join(sorted(set(_assigns))))

# ------------------------------------------------------------------------------------------- Ⓡ
print('\nⓇ  THE THREE RULERS AT THE SAME FOUR POINTS')
L = json.loads(io.open(os.path.join(R7884, 'limits_nuhier.json'), encoding='utf-8').read())
NODES = {float(k): [float(v) for v in vv] for k, vv in L['calibrated']['x_at_node'].items()}
mod = M3.Model3('lcdm')
RUL = {s: RF.Ruler(RF.tabulate(s, PT)) for s in SUMS}
_rd_ctrl = RUL[AT].r_d(float(PT['LH0']), float(PT['LOM']), float(PT['WBH2']))
GRID = L7864.Ruler(os.path.join(R7864, 'rd_grid_nufd.npz'), 'r_drag',
                   "the banked instrument drag ruler the calibrated column already uses", 'grid')
R32 = json.loads(io.open(os.path.join(R7932, 'ruler.json'), encoding='utf-8').read())
REF = {s: float(R32['reference_r_d'][str(s)]) for s in SUMS}

ROWS = {}
print('        %5s %14s %14s %14s %12s' % ('Σ', 'banked grid', 'RDSELF anchored', 'minimised',
                                           'the reference'))
for s in SUMS:
    x = NODES[s] if s in NODES else NODES[min(NODES, key=lambda k: abs(k - s))]
    p = mod.phys(np.asarray(x[:4], float), s)
    rd_grid = GRID(p)
    rd_self = RF.REF_RD_AT_CONTROL * RUL[s].r_d(p['H0'], p['OM'], p['WB']) / _rd_ctrl
    chi_grid = float(DI.chi2_bao(p['H0'], p['OM'], rd_grid, M3.ARMS['lcdm']['E']))
    chi_self = float(DI.chi2_bao(p['H0'], p['OM'], rd_self, M3.ARMS['lcdm']['E']))
    chi_min, rd_min = mod.bao_direct(p['H0'], p['OM'])
    ROWS[s] = dict(point=[float(v) for v in x], phys={k: float(v) for k, v in p.items()},
                   rd_grid=rd_grid, rd_self=rd_self, rd_min=float(rd_min),
                   chi_grid=chi_grid, chi_self=chi_self, chi_min=float(chi_min),
                   reference=REF[s])
    print('        %5.2f %14.6f %14.6f %14.6f %12.3f'
          % (s, rd_grid, rd_self, float(rd_min), REF[s]))
print('\n        and the BAO term each of the three gives at those same points:')
print('        %5s %14s %14s %14s' % ('Σ', 'banked grid', 'RDSELF anchored', 'minimised'))
for s in SUMS:
    r = ROWS[s]
    print('        %5.2f %14.6f %14.6f %14.6f' % (s, r['chi_grid'], r['chi_self'], r['chi_min']))

#: ⛔ TWO OBJECTS, AND A FIRST FORM OF THESE ARMS CONFLATED THEM.  The rows above are at each
#:   NODE'S OWN PROFILE POINT, so the parameters move with the sum and the BAO term is not a
#:   function of the sum alone -- it is non-monotone there.  The ruler's own SUM TREND has to be
#:   read at a FIXED point, which is what `r7932` and `cc66` both report.  Both are measured here
#:   and neither is used for the other's question.
_g = ROWS[0.30]['chi_grid'] - ROWS[0.0]['chi_grid']
_s = ROWS[0.30]['chi_self'] - ROWS[0.0]['chi_self']
_m = ROWS[0.30]['chi_min'] - ROWS[0.0]['chi_min']
_span_g = max(ROWS[s]['chi_grid'] for s in SUMS) - min(ROWS[s]['chi_grid'] for s in SUMS)
_span_s = max(ROWS[s]['chi_self'] for s in SUMS) - min(ROWS[s]['chi_self'] for s in SUMS)
_span_m = max(ROWS[s]['chi_min'] for s in SUMS) - min(ROWS[s]['chi_min'] for s in SUMS)
print('\n        the BAO term\'s SPAN across the four nodes, each at its own profile point:')
print('        banked grid %.6f      RDSELF %.6f      minimised %.6f'
      % (_span_g, _span_s, _span_m))
check('Ⓡ⓵ THE RULER THE CALIBRATED COLUMN ALREADY USES CARRIES THE SUM, and the minimised one does '
      'not: across the four nodes its BAO term spans about one unit of chi-square where the '
      'minimised term spans two hundredths -- a factor of forty-five -- so the information `69` '
      'priced as discarded is ALREADY IN THE LIMIT OF RECORD',
      _span_g > 0.9 and _span_m < 0.03 and _span_g / _span_m > 40.0,
      'spans %.6f against %.6f, a factor of %.0f' % (_span_g, _span_m, _span_g / _span_m))
#: ⛭ and the term is NON-MONOTONE at these points, which is reported rather than smoothed: the
#:   profile point moves with the sum, so what the rows show is the ruler and the parameters
#:   together and not the ruler alone.
_mono = [ROWS[s]['chi_grid'] for s in SUMS]
check('Ⓡ⓵ᵃ and that term is NOT monotone in the sum at these points, because each row sits at its '
      'own profile point and the parameters move with it -- so the rows are the ruler AND the '
      'parameters, and the ruler\'s own trend is a different measurement, taken next',
      not all(_mono[i + 1] > _mono[i] for i in range(3))
      and not all(_mono[i + 1] < _mono[i] for i in range(3)),
      'the term runs %s' % ', '.join('%.3f' % v for v in _mono))

print('\n        and the three rulers\' OWN sum trend, at the control\'s FIXED point:')
_fix = dict(H0=float(PT['LH0']), OM=float(PT['LOM']), WB=float(PT['WBH2']))
_tg = {s: GRID(dict(_fix, MNU=s)) for s in SUMS}
_ts = {s: RF.REF_RD_AT_CONTROL * RUL[s].r_d(_fix['H0'], _fix['OM'], _fix['WB']) / _rd_ctrl
       for s in SUMS}
_trend = {'banked grid': _tg[0.30] / _tg[0.0] - 1.0,
          'RDSELF': _ts[0.30] / _ts[0.0] - 1.0,
          'the reference': REF[0.30] / REF[0.0] - 1.0}
for k in ('banked grid', 'RDSELF', 'the reference'):
    print('        %-16s %+.6f per cent over 0.30 eV' % (k, 100.0 * _trend[k]))
check('Ⓡ⓶ AT A FIXED POINT the banked ruler\'s own sum trend agrees with the reference\'s to better '
      'than a part in three hundred, which is CLOSER than the ruler this seat built at `r7932` '
      'gets -- so the calibrated column\'s existing ruler is not merely sum-dependent, it is the '
      'better of the two self-computed ones',
      abs(_trend['banked grid'] / _trend['the reference'] - 1.0) < 0.01
      and (abs(_trend['banked grid'] / _trend['the reference'] - 1.0)
           < abs(_trend['RDSELF'] / _trend['the reference'] - 1.0)),
      'the banked ruler is %.4f per cent from the reference\'s trend against RDSELF\'s %.4f'
      % (100.0 * abs(_trend['banked grid'] / _trend['the reference'] - 1.0),
         100.0 * abs(_trend['RDSELF'] / _trend['the reference'] - 1.0)))
_lvl = max(abs(_tg[s] / REF[s] - 1.0) for s in SUMS)
check('Ⓡ⓶ᵃ and its LEVEL sits inside a fifth of a per cent of the reference\'s at every node, '
      'without any anchoring at all -- where the `r7932` ruler needed an anchor to remove a 2.65 '
      'per cent offset',
      _lvl < 2e-3,
      'worst level departure %.4f per cent across the four nodes' % (100.0 * _lvl))
check('Ⓡ⓷ and the MINIMISED ruler is the one that is genuinely blind: across the same four nodes '
      'it moves four and a half times less than the banked one, because an inner minimisation '
      'over the ruler absorbs exactly what the sum was supposed to show',
      (abs(ROWS[0.30]['rd_grid'] / ROWS[0.0]['rd_grid'] - 1.0)
       > 4.0 * abs(ROWS[0.30]['rd_min'] / ROWS[0.0]['rd_min'] - 1.0)),
      'the minimised ruler moves %+.6f per cent over the scan against the banked one\'s %+.6f'
      % (100.0 * (ROWS[0.30]['rd_min'] / ROWS[0.0]['rd_min'] - 1.0),
         100.0 * (ROWS[0.30]['rd_grid'] / ROWS[0.0]['rd_grid'] - 1.0)))

# ------------------------------------------------------------------------------------------- Ⓧ
print('\nⓍ  AND WHAT `r7926`\'s SPLIT READ, WHICH IS THE NUMBER THAT MISLED THE ORDER')
_sp = ast.parse(io.open(os.path.join(glob.glob(os.path.join(BW, 'r7926_60_*'))[0],
                                     'limit_split.py'), encoding='utf-8').read())
_mods = [n for n in ast.walk(_sp) if isinstance(n, ast.Call)
         and isinstance(n.func, ast.Attribute) and n.func.attr == 'chi2']
_has_attach = [n for n in ast.walk(_sp) if isinstance(n, ast.Call)
               and isinstance(n.func, ast.Attribute) and n.func.attr == 'attach']
check('Ⓧ⓵ `r7926`\'s split scores through the model\'s own `chi2` and NEVER attaches a ruler, read '
      'off its parse tree -- so its BAO column is the UNATTACHED model\'s and not the calibrated '
      'column\'s, and the falling term it reported is about an object the limit does not use',
      len(_mods) >= 4 and len(_has_attach) == 0,
      '%d `chi2` call(s), %d attach call(s)' % (len(_mods), len(_has_attach)))
check('Ⓧ⓶ ⇒ and this is this seat\'s defect and not the order\'s error: the unattached term is '
      'nearly FLAT across the scan, two hundredths of a unit, where the attached one spans about '
      'one -- so `69` priced the frozen ruler off a number this seat published, and the correction '
      'is owed upward rather than argued about',
      _span_m < 0.03 and _span_g > 0.9,
      'the unattached term spans %.6f where the attached one spans %.6f' % (_span_m, _span_g))

with io.open(os.path.join(HERE, 'split_by_ruler.json'), 'w', encoding='utf-8') as fh:
    fh.write(json.dumps(dict(revision='r7934', node=60, item='⓿', sums=list(SUMS),
                             rows={str(s): ROWS[s] for s in SUMS},
                             moves=dict(banked_grid=_g, rdself=_s, minimised=_m),
                             spans=dict(banked_grid=_span_g, rdself=_span_s, minimised=_span_m),
                             fixed_point_trend=_trend,
                             fixed_point_rd=dict(banked_grid={str(s): _tg[s] for s in SUMS},
                                                 rdself={str(s): _ts[s] for s in SUMS}),
                             level_departure_banked=_lvl,
                             anchor=RF.REF_RD_AT_CONTROL, rd_self_at_control=_rd_ctrl,
                             grid_clipped=int(GRID.clipped),
                             arms=NARMS, failed=FAILS), indent=1, sort_keys=True,
                        ensure_ascii=False))

print('\n' + '=' * 100)
print('%d arm(s), %d failed' % (NARMS, len(FAILS)))
for f in FAILS:
    print('   FAILED: ' + f)
sys.exit(1 if FAILS else 0)
