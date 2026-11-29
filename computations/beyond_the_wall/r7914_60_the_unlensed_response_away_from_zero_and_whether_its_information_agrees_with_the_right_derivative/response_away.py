# -*- coding: utf-8 -*-
"""r7914+60 — THE UNLENSED Σ RESPONSE AWAY FROM ZERO, AND WHETHER ITS INFORMATION AGREES WITH THE
RIGHT DERIVATIVE AT THE BOUNDARY.

Order `r7911` (69) item ②, registered in `PREDICTION.md` and PUSHED before the first difference
quotient existed.

⛭ **THE UNLENSED CHANNEL IS `r7910`'s, DEFINED THE SAME WAY SO THE TWO ARE COMPARABLE:** the lensing
operator frozen at its zero-sum form, only the spectra varying.  ⌗ *And with the operator frozen the
four direction rows carry NO Σ dependence at all — `r7910` established that their whole Σ dependence
is the operator's — so the unlensed response is the base term's alone, which is what makes the
quotient below the whole of it rather than a part.*

    python3 response_away.py
"""
import io
import json
import os
import sys

import numpy as np
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
BTW = os.path.dirname(HERE)
R7842 = os.path.join(BTW, 'r7842_60_polarisation_added_to_the_score_and_the_two_data_the_harness'
                          '_does_not_have')
R7888 = [os.path.join(BTW, d) for d in sorted(os.listdir(BTW)) if d.startswith('r7888_60_')][0]
R7910 = [os.path.join(BTW, d) for d in sorted(os.listdir(BTW)) if d.startswith('r7910_60_')][0]
sys.path.insert(0, R7842)
import model3 as M3                                                         # noqa: E402

ARM = 'lcdm'
SUMS = [0.06, 0.15, 0.30]
GROW, FLAT_LO = 1.20, 1.0 / 1.20
AGREE_LO, AGREE_HI = 0.90, 1.10

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


def verdict(T1, T2):
    """PURE.  The registered glyphs, from the registered bars and the measured ratios only."""
    outs = ['Ⓜ⓵' if T1 >= GROW else ('Ⓜ⓶' if T1 <= FLAT_LO else 'Ⓜ⓷')]
    outs.append('Ⓝ⓵' if AGREE_LO <= T2 <= AGREE_HI else ('Ⓝ⓶' if T2 < AGREE_LO else 'Ⓝ⓷'))
    return dict(outcomes=outs,
                note='T1 = %.6f on the shape and T2 = %.6f at the bottom' % (T1, T2))


print(__doc__)
print('=' * 100)

mod = M3.Model3(ARM)
L = json.load(io.open(os.path.join(R7888, 'limit_on_runner_grid.json'), encoding='utf-8'))
S10 = json.load(io.open(os.path.join(R7910, 'split_info.json'), encoding='utf-8'))
#: ⛭ THE ZERO NODE IS FOUND BY ITS OWN SUM VALUE, not by an index or a typed key: the record keys
#:   its nodes by a stringified sum, and picking the first entry would be picking whatever sorts
#:   first.  The key is the one whose float value is exactly zero.
_NODES = L['calibrated']['x_at_node']
_ZK = [k for k in _NODES if float(k) == 0.0]
assert len(_ZK) == 1, _ZK
x5 = [float(v) for v in _NODES[_ZK[0]]]
x4 = x5[:4]

ok = mod.ok
m = mod.binned(x4, 0.0)
F, d = mod.F, mod.d
Fm = F @ m
mFm = float(m @ Fm)
A = float((m @ F @ d) / mFm)


def P_of(v):
    """the amplitude-profiled metric applied to one vector: A^2 ( v'Fv - (v'Fm)^2 / m'Fm )"""
    Fv = F @ v
    return (A * A) * (float(v @ Fv) - float(v @ Fm) ** 2 / mFm)


OPS0 = M3.operators_at(0.0)
ALLSUMS = M3.available_sums()


def base_u(s):
    """the binned UNLENSED vector at this sum: the operator frozen at zero, the spectra at `s`"""
    return np.asarray(M3._bin_through(OPS0, *M3._load(ARM, M3._SUM_TAGS[float(s)])), float)[ok]


B0 = base_u(0.0)
ROWS = {s: base_u(s) for s in ALLSUMS}
SPL_U = CubicSpline(np.asarray(ALLSUMS, float),
                    np.asarray([ROWS[s] for s in ALLSUMS]), axis=0)

# ---------------------------------------------------------------------------------------------- Ⓒ
print('\nⒸ  THE CONTROLS, FIRST, BECAUSE EVERY NUMBER BELOW IS CONDITIONAL ON THEM')

I0 = P_of(np.asarray(SPL_U.derivative()(0.0), float))
_rec = float(S10['information']['unlensed'])
check('Ⓒ⓵ BINDING: this module\'s own `I(0⁺)` reproduces `r7910`\'s recorded unlensed information '
      'THROUGH ITS OWN CODE PATH rather than by copying the number — so a departure at the bottom '
      'end below is a fact about the two quantities and not about two implementations',
      abs(I0 - _rec) / _rec < 1e-10,
      'this module %.6f against that record\'s %.6f, relative %.3e'
      % (I0, _rec, abs(I0 - _rec) / _rec))

_mov_ops = max(float(np.max(np.abs(np.asarray(a, float) - np.asarray(b, float))))
               for a, b in zip(M3.operators_at(0.15), M3.operators_at(0.30)))
_froz = max(float(np.max(np.abs(np.asarray(a, float) - np.asarray(b, float))))
            for a, b in zip(M3.operators_at(0.0), OPS0))
_mov_spec = float(np.max(np.abs(ROWS[0.15] - ROWS[0.30])))
check('Ⓒ⓶ the operator is FROZEN and the spectra VARY, shown on the objects themselves: the frozen '
      'operator differs from itself by exactly zero while the operator that moves does move, and the '
      'binned spectra move between the same two sums',
      _froz == 0.0 and _mov_ops > 0.0 and _mov_spec > 0.0,
      'the frozen operator differs from itself by %.1e; a moving one by %.4e; the spectra by %.4e'
      % (_froz, _mov_ops, _mov_spec))

check('Ⓒ⓷ the mask and the expansion point are the records\' own, read out and never typed: the '
      'instrument\'s own bin count, and the limit record\'s own banked zero-sum node',
      int(ok.sum()) == int(mod.nb) and int(ok.sum()) == 555
      and x5 == [float(v) for v in _NODES[_ZK[0]]] and float(_ZK[0]) == 0.0,
      '%d bins, chi2_cmb %.4f at the node, amplitude %.4f'
      % (int(ok.sum()), mod.chi2_cmb(x4, 0.0), A))

_annih = abs(P_of(m)) / abs(P_of(np.asarray(SPL_U.derivative()(0.0), float)))
check('Ⓒ⓸ the metric ANNIHILATES the model vector, which is what "amplitude profiled out" means — '
      'measured here by scoring `m` itself through the same form and finding it at the floor relative '
      'to the response\'s own information',
      _annih < 1e-12 and all(len(ROWS[s]) == int(ok.sum()) for s in ALLSUMS),
      'the model vector scores %.3e of the response\'s information, and every row has %d bins'
      % (_annih, int(ok.sum())))

# ---------------------------------------------------------------------------------------------- Ⓠ
print('\nⓆ  THE DIFFERENCE QUOTIENTS, FROM THE BANKED ROWS THEMSELVES')

Q, INFO = {}, {}
for s in SUMS:
    Q[s] = (ROWS[s] - B0) / float(s)
    INFO[s] = P_of(Q[s])

print('\n       Sum (eV)      information        sigma it alone would give     against I(0+)')
for s in SUMS:
    print('      %8.2f %16.6f %22.8f eV %18.6f'
          % (s, INFO[s], 1.0 / np.sqrt(INFO[s]), INFO[s] / I0))
print('      %8s %16.6f %22.8f eV %18.6f' % ('0+', I0, 1.0 / np.sqrt(I0), 1.0))

T1 = float(INFO[0.30] / INFO[0.06])
T2 = float(INFO[0.06] / I0)
out = verdict(T1, T2)

print('\n      T1 = I(0.30)/I(0.06) = %.6f   (bars: >= %.2f grows, <= %.4f falls)'
      % (T1, GROW, FLAT_LO))
print('      T2 = I(0.06)/I(0+)   = %.6f   (bars: agree in [%.2f, %.2f])'
      % (T2, AGREE_LO, AGREE_HI))
print('\n  OUTCOME  %s' % (' + '.join(out['outcomes']),))
print('  %s' % out['note'])

check('Ⓡ⓵ the shape outcome is read off the registered bars and the measured ratio, not off a list',
      (T1 >= GROW) == ('Ⓜ⓵' in out['outcomes'])
      and (T1 <= FLAT_LO) == ('Ⓜ⓶' in out['outcomes']),
      'T1 = %.6f fires %s' % (T1, [o for o in out['outcomes'] if o.startswith('Ⓜ')][0]))

check('Ⓡ⓶ and the bottom-end outcome likewise, against the registered agreement window',
      (AGREE_LO <= T2 <= AGREE_HI) == ('Ⓝ⓵' in out['outcomes']),
      'T2 = %.6f fires %s' % (T2, [o for o in out['outcomes'] if o.startswith('Ⓝ')][0]))

# ---------------------------------------------------------------------------------------------- Ⓘ
print('\nⒾ  UNREGISTERED: DOES THE INTERPOLANT MOVE THE QUOTIENTS? — one of the order\'s two candidates')

QS, INFOS = {}, {}
for s in SUMS:
    QS[s] = (np.asarray(SPL_U(float(s)), float) - B0) / float(s)
    INFOS[s] = P_of(QS[s])
_spl_dev = {s: float(abs(INFOS[s] - INFO[s]) / INFO[s]) for s in SUMS}
print('      quotient from the banked rows against the same quotient off the spline:')
for s in SUMS:
    print('        Sum %.2f  rows %14.6f   spline %14.6f   relative %.3e'
          % (s, INFO[s], INFOS[s], _spl_dev[s]))
print('    ⌗ the three sums ARE spline nodes, so the two agree to the interpolant\'s own exactness')
print('      at its knots; what this rules out is a quotient taken THROUGH the interpolant differing')
print('      from one taken on the rows, which is one of the two candidates the order names.')

_half = [0.03, 0.10, 0.20]
_mid = {h: P_of((np.asarray(SPL_U(h), float) - B0) / h) for h in _half}
print('      and BETWEEN the nodes, where only the interpolant speaks:')
for h in _half:
    print('        Sum %.2f  spline-only %14.6f   against I(0+) %10.6f' % (h, _mid[h], _mid[h] / I0))

rec = dict(
    ordered_by='r7911', registered=True,
    arm=ARM, nbins=int(ok.sum()), amplitude=A, chi2_cmb_at_node=float(mod.chi2_cmb(x4, 0.0)),
    x5_at_zero=x5, sums=SUMS, available_sums=[float(s) for s in ALLSUMS],
    information={('%.2f' % s): float(INFO[s]) for s in SUMS},
    sigma_alone={('%.2f' % s): float(1.0 / np.sqrt(INFO[s])) for s in SUMS},
    information_right_derivative=float(I0),
    r7910_unlensed=_rec,
    ratio_to_derivative={('%.2f' % s): float(INFO[s] / I0) for s in SUMS},
    T1=T1, T2=T2,
    bars=dict(grow=GROW, fall=FLAT_LO, agree_lo=AGREE_LO, agree_hi=AGREE_HI),
    outcomes=out['outcomes'], note=out['note'],
    unregistered=dict(
        spline_vs_rows={('%.2f' % s): _spl_dev[s] for s in SUMS},
        between_nodes={('%.2f' % h): float(_mid[h]) for h in _half},
        between_nodes_over_derivative={('%.2f' % h): float(_mid[h] / I0) for h in _half},
    ),
    directions_carry_no_sum_dependence_when_frozen=True,
    camb_side='WAITING on cc66; no comparison is made here',
    failed=FAILS, ran=NARMS,
)
io.open(os.path.join(HERE, 'response_away.json'), 'w', encoding='utf-8').write(
    json.dumps(rec, indent=1, ensure_ascii=False, sort_keys=True))

print('\n' + '=' * 100)
print('  wrote response_away.json')
print('  ran %d gate(s), %d failed%s' % (NARMS, len(FAILS),
                                         ('' if not FAILS else ': ' + ', '.join(FAILS))))
sys.exit(1 if FAILS else 0)
