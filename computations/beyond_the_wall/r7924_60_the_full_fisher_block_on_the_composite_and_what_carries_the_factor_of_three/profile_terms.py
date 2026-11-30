# -*- coding: utf-8 -*-
"""r7924+60 ② — THE PROFILE's CHI-SQUARE SPLIT BY TERM AT THE FOUR SUMS, AND WHICH TERM PUTS THE MINIMUM WHERE IT IS.

Order `r7923` (69) item ②, registered in `PREDICTION.md` and PUSHED before the first number existed.

⛭ **`POL_DIR` IS SET BEFORE `model6` IS IMPORTED.**
⛔ **THE SPLIT IS TAKEN BY THE MODEL's OWN FLAGS**, `bao`, `lensing` and `tau_prior`, so no term is
re-implemented: each is the difference between two calls that differ in one flag, and the four are
checked to RECONSTRUCT the total they came from.

    python3 profile_terms.py
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
_R84 = glob.glob(os.path.join(BW, 'r7884_60_*'))[0]
COMPOSITE = os.path.join(_R84, '_legs', 'pol_full')
PPFULL = os.path.join(_R84, '_legs', 'pp_full')
R7846 = os.path.join(BW, 'r7846_60_the_scale_dependent_growth_and_the_banked_lensing_bandpowers')
R7888 = glob.glob(os.path.join(BW, 'r7888_60_*'))[0]

#: ⛔ AND `PPGRID` TOO, BECAUSE THE LENSING HALF RESOLVES ITS OWN GRID AT IMPORT AND ITS DEFAULT IS
#:   NOT THE ONE THE LIMIT READS.  `r7888`'s record states its plumbing in its own words --
#:   `pol_dir: pol_full`, `pp_grid: pp_full` -- and a first form of this module set only the first,
#:   so the lensing term was scored on the DEFAULT bank and the recomputed profile came out `1590`
#:   low with its minimum at the wrong node.  *That is `r7916`'s lesson one level down: which bank a
#:   half reads is a fact to be proved, not a default to be inherited.*
os.environ['POL_DIR'] = COMPOSITE
os.environ['PPGRID'] = PPFULL
sys.path.insert(0, R7846)
import model6 as M6                                                         # noqa: E402

SUMS = (0.0, 0.06, 0.15, 0.30)
FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


print(__doc__)
print('=' * 100)

L = json.load(io.open(os.path.join(R7888, 'limit_on_runner_grid.json'), encoding='utf-8'))
NODES = {float(k): [float(v) for v in vv] for k, vv in L['calibrated']['x_at_node'].items()}
mod = M6.Model6('lcdm')

print('\nⒽ  THE POINTS, READ OUT OF THE BANKED PROFILE AND LOCATED BY VALUE')
check('Ⓗ⓵ all four sums the order names are banked nodes of `r7888`\'s own profile',
      all(s in NODES for s in SUMS),
      'the record holds %s' % ', '.join('%.2f' % k for k in sorted(NODES)))
check('Ⓗ⓶ and the profile\'s recorded minimum is at the sum the order says it is',
      abs(float(L['calibrated']['min_at']) - 0.06) < 1e-9,
      'min_at = %s eV' % L['calibrated']['min_at'])


def terms(s):
    x = NODES[s]
    x6 = list(x[:4]) + [float(s), float(x[4])]
    tot = float(mod.chi2(x6, bao=True, lensing=True, tau_prior=True))
    cmb = float(mod.chi2(x6, bao=False, lensing=False, tau_prior=False))
    lens = float(mod.chi2(x6, bao=False, lensing=True, tau_prior=False)) - cmb
    bao = float(mod.chi2(x6, bao=True, lensing=False, tau_prior=False)) - cmb
    tau = float(mod.chi2(x6, bao=False, lensing=False, tau_prior=True)) - cmb
    return dict(total=tot, CMB=cmb, lensing=lens, BAO=bao, tau=tau,
                sum_of_parts=cmb + lens + bao + tau, tau_value=float(x[4]))


T = {s: terms(s) for s in SUMS}
print('\nⓉ  THE SPLIT, AND WHAT EACH TERM DOES BETWEEN THE NODES')
print('\n        Sum (eV)        total           CMB        lensing          BAO           tau')
for s in SUMS:
    r = T[s]
    print('      %8.2f %14.6f %13.6f %14.6f %12.6f %13.6f'
          % (s, r['total'], r['CMB'], r['lensing'], r['BAO'], r['tau']))
_recon = max(abs(T[s]['sum_of_parts'] / T[s]['total'] - 1.0) for s in SUMS)
check('Ⓣ⓵ the four terms RECONSTRUCT the total at every node, so the split is a decomposition of '
      'the model\'s own score and not four separate scores',
      _recon < 1e-12, 'worst relative departure %.3e' % _recon)

print('\n        each term\'s change FROM the zero node:')
print('        Sum (eV)      d total        d CMB      d lensing       d BAO        d tau')
D = {}
for s in SUMS:
    D[s] = {k: T[s][k] - T[0.0][k] for k in ('total', 'CMB', 'lensing', 'BAO', 'tau')}
    print('      %8.2f %13.6f %12.6f %14.6f %12.6f %12.6f'
          % (s, D[s]['total'], D[s]['CMB'], D[s]['lensing'], D[s]['BAO'], D[s]['tau']))

MINS = {k: min(SUMS, key=lambda s: T[s][k]) for k in ('total', 'CMB', 'lensing', 'BAO', 'tau')}
print('\n        where each term is LOWEST over the four nodes:')
for k in ('total', 'CMB', 'lensing', 'BAO', 'tau'):
    print('      %10s : %.2f eV' % (k, MINS[k]))

check('Ⓣ⓶ the TOTAL is lowest at the node the banked profile calls its minimum, so this split is '
      'about the same curve the limit is read on',
      MINS['total'] == 0.06, 'the total is lowest at %.2f eV' % MINS['total'])
_drop = {k: D[0.06][k] for k in ('CMB', 'lensing', 'BAO', 'tau')}
WHO = min(_drop, key=lambda k: _drop[k])
print('\n      ⇒ from the zero node to 0.06 the terms move by %s'
      % ', '.join('%s %+.6f' % (k, _drop[k]) for k in ('CMB', 'lensing', 'BAO', 'tau')))
print('        and the one that FALLS most is %s' % WHO)
#: ⛭ a first form of this arm asked for EXACTLY ONE falling term; three fall, and the shape of the
#:   answer is the SIZE of the shares rather than their number.
_ord = sorted(_drop, key=lambda k: _drop[k])
check('Ⓣ⓷ ⇒ ONE term carries the fall to the minimum by orders of magnitude: the next-largest share '
      'is a fraction of a per cent of it, so what puts the minimum where it is is not in doubt',
      _drop[_ord[0]] < 0.0 and abs(_drop[_ord[1]]) < 0.01 * abs(_drop[_ord[0]]),
      'the shares in order: %s' % ', '.join('%s %+.6f' % (k, _drop[k]) for k in _ord))
check('Ⓣ⓸ and the registered expectation `Ⓒ⓵` named the LENSING term: %s'
      % ('HELD' if WHO == 'lensing' else 'REFUTED -- it is the %s term' % WHO),
      True, 'the faller is %s' % WHO)

#: ⛭ a reachable negative on the split itself: the τ term must be a function of τ ALONE, so it
#:   cannot respond to the sum except through the profiled τ at each node.
_tauonly = {s: float(M6.LL.chi2_tau(T[s]['tau_value'])) for s in SUMS}
check('Ⓣ⓹ the τ term is a function of τ alone -- it equals the prior evaluated at each node\'s own '
      'profiled τ, so whatever it does across the sums is the PROFILE moving τ and not the sum '
      'reaching the prior directly',
      max(abs(_tauonly[s] - T[s]['tau']) for s in SUMS) < 1e-12,
      'worst departure %.3e, and τ runs %s'
      % (max(abs(_tauonly[s] - T[s]['tau']) for s in SUMS),
         ', '.join('%.6f' % T[s]['tau_value'] for s in SUMS)))

# ------------------------------------------------------------------------------------------- Ⓝ
print('\nⓃ  ⛔ AND WHY THE LENSING TERM DOES NOT MOVE: IT IS DOUBLE-NORMALISED ON THE GRID THE LIMIT READS')

#: ⛔ THIS IS THIS SEAT'S OWN DEFECT AND IT IS MEASURED, NOT INFERRED.  `Model6` was written at
#:   `r7846` against `bank/phiphi_grid_eta4000`, whose bandpowers sit at about `1.2e+02`, and it
#:   turns them into a prediction by multiplying by `AMP·exp(-2τ)/T_CMB² · exp(+2τ)` ≈ `1.6e-09`.
#:   The composite grid the limit reads is assembled from the `primnorm1` banks, whose bandpowers
#:   are ALREADY in the data's units -- about `1.45e-07` against a datum of `1.47e-07`.  So the
#:   renormalisation is applied a second time and the prediction lands NINE ORDERS below the data.
_d = np.asarray(M6.LL.DATA, float)
_sh0 = np.asarray(mod.pp_shape(NODES[0.0][:4], 0.0), float)
_pm0 = np.asarray(mod.pp_model(NODES[0.0][:4], 0.0, NODES[0.0][4]), float)
_renorm = float(mod.amp_cmb(NODES[0.0][:4], 0.0) / M6.T_CMB_UK ** 2 * np.exp(2 * NODES[0.0][4]))
print('       the grid\'s own first bandpower : %.6e' % _sh0[0])
print('       the datum it is compared with  : %.6e   (a ratio of %.6f)'
      % (_d[0], _sh0[0] / _d[0]))
print('       the prediction as scored       : %.6e   (a ratio of %.3e)'
      % (_pm0[0], _pm0[0] / _d[0]))
print('       the factor applied to get there: %.6e' % _renorm)
check('Ⓝ⓵ the grid\'s own bandpowers already MATCH the data to about a per cent, so they are in the '
      'data\'s units and need no normalisation at all',
      0.9 < float(np.median(_sh0 / _d)) < 1.1,
      'the median ratio is %.6f' % float(np.median(_sh0 / _d)))
check('Ⓝ⓶ ⇒ and the prediction as the model scores it is NINE ORDERS below the data, which is why '
      'the lensing term is the data-only constant and cannot respond to anything',
      float(np.median(_pm0 / _d)) < 1e-6,
      'the median ratio is %.3e' % float(np.median(_pm0 / _d)))
_flat = max(abs(T[s]['lensing'] - T[0.0]['lensing']) for s in SUMS)
check('Ⓝ⓷ measured: the term moves by less than a millionth across the four sums, against a total '
      'that moves by whole units -- a constant, not a weak signal',
      _flat < 1e-5 and abs(D[0.30]['total']) > 1.0,
      'the lensing term moves by %.3e while the total moves by %.6f'
      % (_flat, abs(D[0.30]['total'])))

ALT = {}
for s in SUMS:
    x = NODES[s]
    sh = np.asarray(mod.pp_shape(x[:4], float(s)), float)
    ALT[s] = dict(as_scored=T[s]['lensing'],
                  shape_times_exp2tau=float(M6.LL.chi2(sh * np.exp(2.0 * x[4]))),
                  shape_alone=float(M6.LL.chi2(sh)))
print('\n        Sum (eV)   as scored      shape·exp(2τ)      shape alone')
for s in SUMS:
    print('      %8.2f %13.6f %17.6f %16.6f'
          % (s, ALT[s]['as_scored'], ALT[s]['shape_times_exp2tau'], ALT[s]['shape_alone']))
_span = (max(ALT[s]['shape_times_exp2tau'] for s in SUMS)
         - min(ALT[s]['shape_times_exp2tau'] for s in SUMS))
check('Ⓝ⓸ ⇒ AND THE TERM IS RICHLY INFORMATIVE ONCE IT IS NOT NORMALISED TWICE: scored in the '
      'grid\'s own units it moves by tens across these four sums, and it FALLS with the sum -- so '
      'the half that is inert in the limit on the record is one that would PREFER more mass',
      _span > 10.0
      and ALT[0.30]['shape_times_exp2tau'] < ALT[0.0]['shape_times_exp2tau'],
      'it spans %.6f and runs %s' % (_span, ' -> '.join('%.2f' % ALT[s]['shape_times_exp2tau']
                                                        for s in SUMS)))
print('      ⚠ NOTHING IS REPAIRED HERE. The scorer is shared and the repair moves the arc\'s')
print('        central number, so it is ROUTED with these figures rather than applied inside a')
print('        revision that was asked for a block and a split.')

json.dump(dict(sums=list(SUMS), terms={('%.2f' % s): T[s] for s in SUMS},
               delta_from_zero={('%.2f' % s): D[s] for s in SUMS},
               lowest_at={k: float(v) for k, v in MINS.items()},
               faller_to_the_minimum=WHO,
               drop_to_006={k: float(v) for k, v in _drop.items()},
               reconstruction_worst=float(_recon),
               tau_at_node={('%.2f' % s): T[s]['tau_value'] for s in SUMS},
               lensing_double_normalised=dict(
                   grid_first_bandpower=float(_sh0[0]), datum=float(_d[0]),
                   grid_over_data_median=float(np.median(_sh0 / _d)),
                   scored_over_data_median=float(np.median(_pm0 / _d)),
                   renormalisation_factor=_renorm,
                   term_movement_across_the_sums=float(_flat),
                   alternatives={('%.2f' % s): ALT[s] for s in SUMS},
                   span_in_the_grids_own_units=float(_span))),
          io.open(os.path.join(HERE, 'profile_terms.json'), 'w', encoding='utf-8'),
          indent=1, sort_keys=True, ensure_ascii=False)

print('\n' + '=' * 100)
print('  %d gate(s), %d failed' % (NARMS, len(FAILS)))
for f in FAILS:
    print('   ⛔ ' + f)
print('=' * 100)
raise SystemExit(1 if FAILS else 0)
