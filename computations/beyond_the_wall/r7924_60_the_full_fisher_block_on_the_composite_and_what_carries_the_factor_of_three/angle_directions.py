# -*- coding: utf-8 -*-
"""r7924+60 ③ — THE ACOUSTIC ANGLE's RESPONSE TO H0 AND Ω_m WITH THE RECOMBINATION REDSHIFT A LITERAL.

Order `r7923` (69) item ③, registered in `PREDICTION.md` and PUSHED before the first number existed.

⛭ **ONE PROCESS PER POINT**, because the instrument reads its environment at import: the perturbed
`H0` and `Ω_m` go in through the names the instrument's own source reads, `LH0` and `LOM`, and
`r7920`'s probe is reused UNCHANGED so no background is re-implemented here.

    python3 angle_directions.py
"""
import glob
import io
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
PROBE = os.path.join(glob.glob(os.path.join(BW, 'r7920_60_*'))[0], 'bg_probe.py')
AT = 0.06
REL = 0.01                      # the logarithmic step, swept below
FAILS, NARMS = [], 0


def check(name, ok, got=None):
    global NARMS
    NARMS += 1
    print(('  [PASS] ' if ok else '  [FAIL] ') + name + ('   (%s)' % got if got is not None else ''))
    if not ok:
        FAILS.append(name)


def probe(extra=None):
    env = dict(os.environ, ARM='lcdm', MNU=repr(float(AT)), NUFD='1')
    for k in ('BVEL', 'NUPERT', 'NUHIER', 'LH0', 'LOM'):
        env.pop(k, None)
    env.update(extra or {})
    p = subprocess.run((sys.executable, PROBE), cwd=os.path.dirname(PROBE), env=env,
                       capture_output=True, text=True, timeout=1800)
    for line in p.stdout.splitlines():
        if line.startswith('__BG_JSON__'):
            return json.loads(line[len('__BG_JSON__'):])
    raise SystemExit('  ⛔ the probe printed no record for %s\n%s' % (extra, p.stderr[-2000:]))


print(__doc__)
print('=' * 100)

print('\nⓀ  THE POINT, AND THAT THE RECOMBINATION REDSHIFT REALLY IS A LITERAL ACROSS IT')
B = probe()
H0_0, OM_0 = float(B['H0']), float(B['OM'])
print('       the control\'s own point: H0 = %.6f, Ω_m = %.6f, at Σ = %.2f eV' % (H0_0, OM_0, AT))
print('       z_* = %.6f, r_s = %.6f, D_M = %.6f, θ_* = %.10f'
      % (B['z_rec'], B['r_s'], B['D_M'], B['theta_star']))


def shifted(which, rel):
    key = {'H0': 'LH0', 'OM': 'LOM'}[which]
    base = {'H0': H0_0, 'OM': OM_0}[which]
    return probe({key: repr(float(base * (1.0 + rel)))})


PTS = {}
for which in ('H0', 'OM'):
    for sgn in (+1.0, -1.0):
        PTS[(which, sgn)] = shifted(which, sgn * REL)
_zs = {B['z_rec']} | {float(v['z_rec']) for v in PTS.values()}
check('Ⓚ⓵ the recombination redshift is BIT-IDENTICAL on every one of the five backgrounds, so it '
      'is a literal and not a solved quantity -- which is the premise the order\'s question rests on',
      len(_zs) == 1 and abs(next(iter(_zs)) - 1089.9) < 1e-9,
      'the set of z_* values is {%s}' % ', '.join('%.9f' % v for v in sorted(_zs)))
check('Ⓚ⓶ and the perturbations ARRIVED: each shifted background carries the parameter it was given '
      'and the other one unchanged',
      all(abs(PTS[(w, s)][w] / ({'H0': H0_0, 'OM': OM_0}[w] * (1.0 + s * REL)) - 1.0) < 1e-12
          for w in ('H0', 'OM') for s in (+1.0, -1.0))
      and all(abs(PTS[('H0', s)]['OM'] / OM_0 - 1.0) < 1e-12 for s in (+1.0, -1.0))
      and all(abs(PTS[('OM', s)]['H0'] / H0_0 - 1.0) < 1e-12 for s in (+1.0, -1.0)),
      'H0 runs %s and Ω_m runs %s'
      % (', '.join('%.4f' % PTS[('H0', s)]['H0'] for s in (-1.0, +1.0)),
         ', '.join('%.6f' % PTS[('OM', s)]['OM'] for s in (-1.0, +1.0))))

print('\nⓁ  THE LOGARITHMIC RESPONSES, AND THE DECOMPOSITION INTO THE RULER AND THE DISTANCE')


def dlog(which, field):
    hi, lo = PTS[(which, +1.0)][field], PTS[(which, -1.0)][field]
    return float((np.log(hi) - np.log(lo)) / (2.0 * np.log1p(REL)))


D = {w: {f: dlog(w, f) for f in ('r_s', 'D_M', 'theta_star')} for w in ('H0', 'OM')}
print('\n        against     dln r_s     dln D_M     dln θ_*     r_s − D_M    the residual')
for w in ('H0', 'OM'):
    _res = D[w]['theta_star'] - (D[w]['r_s'] - D[w]['D_M'])
    print('      %10s %12.6f %11.6f %11.6f %13.6f %13.3e'
          % (w, D[w]['r_s'], D[w]['D_M'], D[w]['theta_star'],
             D[w]['r_s'] - D[w]['D_M'], _res))
_worst = max(abs(D[w]['theta_star'] - (D[w]['r_s'] - D[w]['D_M'])) for w in ('H0', 'OM'))
check('Ⓛ⓵ ⇒ THE ANGLE\'s RESPONSE IS EXACTLY THE RULER\'s MINUS THE DISTANCE\'s, with no third term: '
      'the identity closes to round-off, which is what "responds through r_s and D_M only" MEANS '
      'when the recombination redshift cannot move',
      _worst < 1e-9, 'the worst residual is %.3e' % _worst)

_lad = {}
for rel in (0.02, 0.01, 0.005):
    old = REL
    REL = rel
    PTS.update({(w, s): shifted(w, s * rel) for w in ('H0', 'OM') for s in (+1.0, -1.0)})
    _lad[rel] = {w: dlog(w, 'theta_star') for w in ('H0', 'OM')}
    REL = old
print('\n        the step ladder on the angle\'s own response:')
for rel in sorted(_lad, reverse=True):
    print('      rel = %.4f   against H0 %12.6f   against Ω_m %12.6f'
          % (rel, _lad[rel]['H0'], _lad[rel]['OM']))
_mv = max(abs(_lad[0.005][w] / _lad[0.01][w] - 1.0) for w in ('H0', 'OM'))
check('Ⓛ⓶ and the two finest rungs agree, so these are derivatives and not secants of a curve that '
      'is still turning', _mv < 1e-2, 'the finest move is %.3e' % _mv)

print('\nⓂ  WHETHER THAT OPENS A DIRECTION THE REFERENCE CLOSES')
print('      ⌗ On a code that SOLVES recombination, the same response carries a third term,')
print('        (∂ln r_s/∂ln z_* − ∂ln D_M/∂ln z_*) · dln z_*/dln H0, which is identically zero')
print('        here because the second factor is zero by construction.')
print('      ⇒ So the direction this control opens, relative to one that solves z_*, is exactly')
print('        that product — and its second factor is a number the REFERENCE side owns, not this')
print('        one. `r7920` already measured the reference\'s z_* moving with Σ; its movement with')
print('        H0 and Ω_m is `cc66`\'s to report. THIS SEAT DOES NOT HAVE IT AND DOES NOT GUESS IT.')
check('Ⓜ⓵ what this seat can say is said and what it cannot is named: the third term is zero HERE, '
      'identically, and the comparison needs one number from the other side',
      abs(D['H0']['theta_star'] - (D['H0']['r_s'] - D['H0']['D_M'])) < 1e-9)

json.dump(dict(at=AT, H0=H0_0, OM=OM_0, z_rec=float(B['z_rec']),
               baseline={k: float(B[k]) for k in ('r_s', 'D_M', 'theta_star', 'z_rec')},
               log_derivatives=D,
               identity_residual={w: float(D[w]['theta_star'] - (D[w]['r_s'] - D[w]['D_M']))
                                  for w in ('H0', 'OM')},
               ladder={('%.4f' % k): v for k, v in _lad.items()},
               z_rec_set=sorted(_zs),
               third_term='zero identically, because dln z_*/dln H0 = 0 with z_* a literal'),
          io.open(os.path.join(HERE, 'angle_directions.json'), 'w', encoding='utf-8'),
          indent=1, sort_keys=True, ensure_ascii=False)

print('\n' + '=' * 100)
print('  %d gate(s), %d failed' % (NARMS, len(FAILS)))
for f in FAILS:
    print('   ⛔ ' + f)
print('=' * 100)
raise SystemExit(1 if FAILS else 0)
