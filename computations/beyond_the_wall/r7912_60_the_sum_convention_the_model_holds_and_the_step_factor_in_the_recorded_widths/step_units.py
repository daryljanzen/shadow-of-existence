# -*- coding: utf-8 -*-
"""r7912+60 — WHAT THE RECORDED PARAMETER WIDTHS ARE IN, AND WHAT THE MODEL HOLDS AS Σ MOVES.

Order `r7911` (69) items ① and ③.  **UNREGISTERED, and deliberately so: a units question has a
determinate answer, so there is nothing to pre-commit.**  What would need registering is the
recomputation under another convention, and that is a separate revision if this one finds a
difference.

⛔ **THE SUSPICION 69 RAISED, STATED AS IT WAS RAISED:** the banked physical `σ(ω_b)` = `1.1e-07` and
`σ(Ω_m)` = `3.1e-05` are three and two orders tighter than the published ones while `σ(H0)` = `0.38`
is ordinary, and it asks whether they are in `R.STEP` units rather than physical ones.
⛭ *That is a hypothesis about a factor, and a factor has a direction.  This module measures the
factor and its direction rather than adopting the wording: if the recorded widths were widths IN STEP
UNITS they would be the physical ones DIVIDED by `STEP`, and what is measured here is the opposite.*

    python3 step_units.py
"""
import ast
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BTW = os.path.dirname(HERE)
R7842 = os.path.join(BTW, 'r7842_60_polarisation_added_to_the_score_and_the_two_data_the_harness'
                          '_does_not_have')
R7749 = os.path.join(BTW, 'r7749_70_leafgeom_refit')
R7904 = [os.path.join(BTW, d) for d in sorted(os.listdir(BTW)) if d.startswith('r7904_60_')][0]
sys.path.insert(0, R7842)
sys.path.insert(0, R7749)
import model3 as M3                                                         # noqa: E402
import refit as R                                                           # noqa: E402

KEYS4 = list(R.STEP)
STEP = [float(R.STEP[k]) for k in KEYS4]
NAMES = ['Sigma'] + KEYS4

#: ⛭ THE PUBLISHED WIDTHS THE SUSPICION IS SIZED AGAINST, as 69 states them and no tighter.  They
#:   are a SCALE CHECK and nothing here is gated on their exact values: what decides the question is
#:   the exact factor between two blocks this module builds itself.
PUBLISHED = dict(H0=0.5, OM=0.007, WB=0.00015, NS=0.0042)

FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


print(__doc__)
print('=' * 100)

# ---------------------------------------------------------------------------------------------- Ⓢ
print('\nⓈ  WHAT THE SOURCE SAYS, READ OFF THE PARSE TREE AND NOT OFF ITS PROSE')

SRC = io.open(os.path.join(R7842, 'model3.py'), encoding='utf-8').read()
TREE = ast.parse(SRC)
LINES = SRC.splitlines()


def _lineno(pred):
    return [i + 1 for i, ln in enumerate(LINES) if pred(ln)]


#: The two sites that have to be read TOGETHER, because each is innocent alone:
#:   the derivative's divisor, and what `phys` says the same coefficient multiplies.
_gdiv = _lineno(lambda ln: 'g[k].append(' in ln)
_hdiv = _lineno(lambda ln: 'h[k].append(' in ln)
_phys = _lineno(lambda ln: "H0=c['H0'] + R.STEP['H0'] * x4[0]" in ln)
_binned = [n.lineno for n in ast.walk(TREE)
           if isinstance(n, ast.FunctionDef) and n.name == 'binned']

check('Ⓢ① the banked direction rows are CENTRAL DIFFERENCES DIVIDED BY THE PHYSICAL STEP, so each '
      'is a derivative with respect to the PHYSICAL parameter — located by line, not asserted',
      len(_gdiv) == 1 and len(_hdiv) == 1
      and 'R.STEP[k]' in LINES[_gdiv[0] - 1] and 'R.STEP[k]' in LINES[_hdiv[0] - 1],
      'model3.py:%d  %s' % (_gdiv[0], LINES[_gdiv[0] - 1].strip()))

check('Ⓢ② and the SAME coefficient is multiplied, inside the model, by a deviation that the model\'s '
      'own `phys` converts to physical units BY MULTIPLYING BY THE SAME STEP. ⇒ *So the model carries '
      'the step factor TWICE over if its deviations are read as steps, and once over if they are '
      'read as physical offsets — the two sites disagree and one of them has to give*',
      len(_phys) == 1 and len(_binned) == 1 and _binned[0] < _phys[0],
      'model3.py:%d  %s' % (_phys[0], LINES[_phys[0] - 1].strip()))

_blk = io.open(os.path.join(R7904, 'fisher_block.py'), encoding='utf-8').read()
_bdiv = [i + 1 for i, ln in enumerate(_blk.splitlines()) if '/ st' in ln or '/st' in ln]
check('Ⓢ③ and the recorded BLOCK divides those rows by the step ONCE MORE when it forms its columns, '
      'which is the third site and the one that decides the units of every width that record carries',
      len(_bdiv) >= 1,
      'fisher_block.py:%d  %s' % (_bdiv[0], _blk.splitlines()[_bdiv[0] - 1].strip()))

# ---------------------------------------------------------------------------------------------- Ⓕ
print('\nⒻ  THE TWO BLOCKS, BUILT HERE FROM THE SAME ROWS AND DIFFERING ONLY BY THAT DIVISION')

P4_PT = json.load(io.open(os.path.join(R7904, 'fisher_block.json'), encoding='utf-8'))
mod = M3.Model3('lcdm')
#: ⛭ THE POINT IS THE PREDECESSOR'S OWN, read out of its record rather than re-derived, so that the
#:   block built below is the block that record carries and the comparison is about units alone.
x5 = [float(v) for v in P4_PT['x5_at_zero']]
x4 = x5[:4]

dbase = mod.base.derivative()
dg = {k: mod.g[k].derivative() for k in KEYS4}
dh = {k: mod.h[k].derivative() for k in KEYS4}

dmdS = np.asarray(dbase(0.0), float).copy()
for k, v in zip(KEYS4, x4):
    dmdS = dmdS + np.asarray(dg[k](0.0), float) * v + 0.5 * np.asarray(dh[k](0.0), float) * v * v
raw = [(np.asarray(mod.g[k](0.0), float) + np.asarray(mod.h[k](0.0), float) * v)
       for k, v in zip(KEYS4, x4)]

m = mod.binned(x4, 0.0)
F, d = mod.F, mod.d
Fm = F @ m
mFm = float(m @ Fm)
A = float((m @ F @ d) / mFm)


def block(cols):
    D = np.column_stack(cols)
    DtFm = D.T @ Fm
    return (A * A) * (D.T @ (F @ D) - np.outer(DtFm, DtFm) / mFm)


F_once = block([dmdS] + [c / s for c, s in zip(raw, STEP)])     # what `r7904` recorded
F_direct = block([dmdS] + list(raw))                            # the rows as the bank defines them

rec = np.asarray(P4_PT['fisher'], float)
check('Ⓕ① the first of the two IS the recorded block, entry for entry, so what follows is a statement '
      'about THAT record and not about a neighbour of it',
      float(np.max(np.abs(F_once - rec))) / float(np.max(np.abs(rec))) < 1e-12,
      'worst relative departure %.3e over %d entries'
      % (float(np.max(np.abs(F_once - rec))) / float(np.max(np.abs(rec))), rec.size))

SC_ = np.array([1.0] + STEP)
pred = F_direct / np.outer(SC_, SC_)
check('Ⓕ② the two differ by EXACTLY one step factor per parameter index and none on the Σ index, '
      'which is what an extra division by the step does and nothing else does',
      float(np.max(np.abs(F_once - pred))) / float(np.max(np.abs(F_once))) < 1e-12,
      'worst relative departure %.3e' % (float(np.max(np.abs(F_once - pred)))
                                         / float(np.max(np.abs(F_once))),))


def widths(M):
    c = np.linalg.inv(M)
    return np.sqrt(np.diag(c)), c


w_once, c_once = widths(F_once)
w_direct, c_direct = widths(F_direct)

print('\n       parameter        recorded        rows as banked      published (69\'s scale)')
for i, n in enumerate(NAMES):
    p = PUBLISHED.get(n)
    print('      %-10s %16.8e %16.8e   %s'
          % (n, w_once[i], w_direct[i], ('%12.6g' % p) if p is not None else '           —'))

# ---------------------------------------------------------------------------------------------- Ⓤ
print('\nⓊ  WHICH OF THE TWO IS CREDIBLE, AND IN WHICH DIRECTION THE FACTOR RUNS')

_ratio = [float(w_once[i + 1] / w_direct[i + 1]) for i in range(4)]
check('Ⓤ① the recorded widths are the directly-built ones MULTIPLIED by the step, parameter by '
      'parameter — so they are not widths in step units, which would be the physical ones DIVIDED '
      'by it. ⇒ *The hypothesis names the right factor and the wrong direction, and the direction is '
      'what says which record is wrong*',
      all(abs(r - s) / s < 1e-10 for r, s in zip(_ratio, STEP)),
      'the four ratios are %s against the steps %s'
      % (['%.6f' % r for r in _ratio], ['%.4f' % s for s in STEP]))

_off_once = {k: float(w_once[i + 1] / PUBLISHED[k]) for i, k in enumerate(KEYS4)}
_off_dir = {k: float(w_direct[i + 1] / PUBLISHED[k]) for i, k in enumerate(KEYS4)}
check('Ⓤ② and the directly-built widths are the credible set ON EVERY ONE of the four, each within a '
      'factor of a few of the published width, while the recorded set misses by orders on three of '
      'them and only looks ordinary on the one whose step is near unity',
      all(0.2 < v < 5.0 for v in _off_dir.values())
      and max(max(_off_once.values()), 1.0 / min(_off_once.values())) > 100.0,
      'as a multiple of published — recorded %s; as banked %s'
      % ({k: '%.3g' % v for k, v in _off_once.items()},
         {k: '%.3g' % v for k, v in _off_dir.items()}))

check('Ⓤ③ ⛭ *and the reason `σ(H0)` never looked wrong is measured rather than guessed:* its step is '
      'the only one near unity, so the factor it carries is the smallest of the four by far',
      min(abs(np.log(s)) for s in STEP) == abs(np.log(float(R.STEP['H0']))),
      'the four steps are %s, and only the first is within a factor of three of one'
      % (['%.4f' % s for s in STEP],))

# ---------------------------------------------------------------------------------------------- Ⓘ
print('\nⒾ  WHAT MOVES AND WHAT DOES NOT — READ OFF THE PREDECESSOR\'S OWN UNIT-INVARIANCE')


def corr(M):
    c = np.linalg.inv(M)
    dd = np.sqrt(np.diag(c))
    return c / np.outer(dd, dd)


check('Ⓘ① NO correlation moves, and no degradation factor, because the two blocks differ by a '
      'DIAGONAL rescaling and `r7904` established on this very block that such a rescaling leaves '
      'every correlation where it was. ⇒ *So the finding is contained: it is the per-parameter '
      'widths in physical units, and nothing read off the correlation matrix*',
      float(np.max(np.abs(corr(F_once) - corr(F_direct)))) < 1e-09,
      'worst correlation departure %.3e over %d entries'
      % (float(np.max(np.abs(corr(F_once) - corr(F_direct)))), rec.size))

_sig_once = float(np.sqrt(c_once[0, 0]))
_sig_dir = float(np.sqrt(c_direct[0, 0]))
check('Ⓘ② AND THE SUM\'S OWN WIDTH DOES NOT MOVE EITHER, marginalised or conditional: Σ carries no '
      'step, so the division never reached its row. ⇒ *Every limit this line has read is untouched by '
      'this correction, which is why it survived unnoticed*',
      abs(_sig_once - _sig_dir) / _sig_dir < 1e-09
      and abs(1.0 / np.sqrt(F_once[0, 0]) - 1.0 / np.sqrt(F_direct[0, 0]))
      / (1.0 / np.sqrt(F_direct[0, 0])) < 1e-09,
      'marginalised %.10f against %.10f eV; conditional %.10f against %.10f'
      % (_sig_once, _sig_dir, 1.0 / np.sqrt(F_once[0, 0]), 1.0 / np.sqrt(F_direct[0, 0])))

out = dict(
    unregistered=True,
    ordered_by='r7911',
    keys4=KEYS4, step=STEP, published=PUBLISHED,
    sites=dict(g_divides_by_step='model3.py:%d' % _gdiv[0],
               h_divides_by_step='model3.py:%d' % _hdiv[0],
               phys_multiplies_by_step='model3.py:%d' % _phys[0],
               block_divides_again='fisher_block.py:%d' % _bdiv[0]),
    recorded_widths={n: float(w_once[i]) for i, n in enumerate(NAMES)},
    as_banked_widths={n: float(w_direct[i]) for i, n in enumerate(NAMES)},
    ratio_recorded_over_banked={k: _ratio[i] for i, k in enumerate(KEYS4)},
    multiple_of_published=dict(recorded=_off_once, as_banked=_off_dir),
    sigma_sum_marginalised=dict(recorded=_sig_once, as_banked=_sig_dir),
    sigma_sum_conditional=dict(recorded=float(1.0 / np.sqrt(F_once[0, 0])),
                               as_banked=float(1.0 / np.sqrt(F_direct[0, 0]))),
    worst_correlation_departure=float(np.max(np.abs(corr(F_once) - corr(F_direct)))),
    fisher_recorded=F_once.tolist(), fisher_as_banked=F_direct.tolist(),
    failed=FAILS, ran=NARMS,
)
io.open(os.path.join(HERE, 'step_units.json'), 'w', encoding='utf-8').write(
    json.dumps(out, indent=1, ensure_ascii=False, sort_keys=True))

print('\n' + '=' * 100)
print('  wrote step_units.json')
print('  ran %d gate(s), %d failed%s' % (NARMS, len(FAILS),
                                         ('' if not FAILS else ': ' + ', '.join(FAILS))))
sys.exit(1 if FAILS else 0)
