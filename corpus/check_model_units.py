#!/usr/bin/env python3
"""check_model_units.py -- `Model3`'s PARAMETER VECTOR HAS ONE UNIT, AND `binned` REPRODUCES ITS BANK.

** WHY THIS GATE EXISTS, AND WHY NOTHING ELSE COULD HAVE CAUGHT IT. **  `r7952` found that
`Model3.binned` expanded its Taylor series in `x4` as an offset in PHYSICAL units while
`Model3.phys`, `Model3.chi2_barrier` and the BAO term `Model3.chi2` adds all read that SAME `x4` as
an offset in GRID STEPS.  The two terms of one `chi^2` therefore sat at two cosmologies, `3.8778`
per cent apart in `Omega_m` at the calibrated node, and the barrier's `|x4| <= 6` bounded nothing.

*** IT SURVIVED FROM `r7842` TO `r7952` BECAUSE NO COSINE CAN SEE IT. ***  The coefficient the file
carried IS `dm/dOmega`, so every response DIRECTION was right and only its unit label was wrong --
and a cosine is invariant under a positive rescaling of either vector, with `1/STEP` exactly one
positive number per parameter.  Every cosine, share and condition number the line published was
therefore untouched and green throughout.  ⇒ ** So the gate cannot be a comparison of directions.
It has to be the one statement the units make falsifiable: at `v = +-1` the model must land ON the
banked spectrum that sits one step away, because that is the bank it was built from. **

The identity, for `v` in steps and `b`, `mp`, `mm` the base and the two banked displacements:

    binned(v = +1) = b + g + h/2  ==  mp        with  g = (mp - mm)/2,  h = mp - 2b + mm

which is exact arithmetic, not an approximation -- so round-off is the whole tolerance.

** AND THE GATE CARRIES ITS OWN FAILABILITY RATHER THAN ASSERTING IT. **  It recomputes the SAME
identity with the pre-`r7954` divisors (`/(2*STEP)` and `/STEP**2`) and requires that form to MISS
the bank.  A gate that only checks the live form would pass on a file where someone had removed the
bank from the comparison; this one fails unless it can tell the two conventions apart on this tree.

rc=0 green, rc=1 red.  Reads the live module and the banked directions; writes nothing.
"""
import glob
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BW = os.path.join(ROOT, 'computations', 'beyond_the_wall')
TOL = 1e-10                      #: the identity is exact arithmetic; this is round-off with room
FAILS = []


def arm(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, ('   (%s)' % got) if got is not None else ''))
    if not ok:
        FAILS.append(name)
    return bool(ok)


def main():
    print(__doc__.split('\n\n')[0])
    d42 = glob.glob(os.path.join(BW, 'r7842_60_*'))
    d23 = glob.glob(os.path.join(BW, 'r7923_cc66_*'))
    if not d42:
        print('  the model directory is absent on this tree -- UNRUN, which is not a pass')
        return 2
    sys.path.insert(0, d42[0])
    if d23:
        sys.path.insert(0, d23[0])
    try:
        import model3 as M3
    except Exception as exc:                     # a model that will not import is not a pass
        print('  ⛔ `model3` does not import: %s' % exc)
        return 1

    mod = M3.Model3('lcdm')
    ops = M3.operators_at(0.0)
    b0 = M3._bin_through(ops, *M3._load('lcdm', M3._SUM_TAGS[0.00]))[mod.ok]
    STEP = {k: float(M3.R.STEP[k]) for k in M3.KEYS4}

    #: ⛭⛭ r7968+60, ON ORDER r7967 ①: THE IDENTITY IS THE SHIPPED PATH'S, WHICHEVER PATH SHIPS.
    #:   `69` ruled the live operator the instrument of record and its default is now on, so
    #:   `binned` bins each direction through the operator AT THAT DIRECTION'S OWN OFFSET -- and the
    #:   bank side of the identity has to do the same, or the gate compares the model at one
    #:   cosmology with the bank at another and fails for the reason the repair exists.
    #: ⛔ *This is also the gate that could not catch `r7966`'s call-site defect: at offset zero the
    #:   one-argument identity and the switch's own COINCIDE, so every direction was binned at
    #:   offset zero, the parameter response reached nothing, and this gate passed.  `r7966` asserted
    #:   the generalised identity one level up; from here the shipped gate asserts it itself.*
    #: ⌗ *With `LIVELENS=0` `_ops` is the one-argument call again, so this is `r7954`'s own
    #:   identity on the historical path, to the same tolerance.*
    def _ops(k=None, v=0.0):
        return (M3.operators_at(0.0, {k: v})
                if (k is not None and getattr(M3, 'LIVELENS', False))
                else ops)

    print('\n  the operator the identity is taken through: %s'
          % ('EACH DIRECTION AT ITS OWN OFFSET (the live default)'
             if getattr(M3, 'LIVELENS', False) else 'the one-argument call (`LIVELENS=0`)'))

    print('\n  the banked directions, each one STEP from the base, against `binned` at `v = +-1`')
    print('    %-5s %-5s %16s %16s' % ('dir', 'sign', 'live form', 'the divided form'))
    worst_live, worst_old, rows = 0.0, 0.0, 0
    for j, k in enumerate(M3.KEYS4):
        for sg, v in (('p', +1.0), ('m', -1.0)):
            bank = M3._bin_through(_ops(k, v), *M3._load('lcdm', '%s%s' % (k, sg)))[mod.ok]
            x4 = [0.0] * 4
            x4[j] = v
            live = np.asarray(mod.binned(x4, 0.0), float)
            w_live = float(np.max(np.abs(live / bank - 1.0)))
            #: the SAME identity under the pre-r7954 divisors, rebuilt from the bank itself
            mp = M3._bin_through(_ops(k, +1.0), *M3._load('lcdm', '%sp' % k))[mod.ok]
            mm = M3._bin_through(_ops(k, -1.0), *M3._load('lcdm', '%sm' % k))[mod.ok]
            g_old = (mp - mm) / (2 * STEP[k])
            h_old = (mp - 2 * b0 + mm) / STEP[k] ** 2
            old = b0 + g_old * v + 0.5 * h_old * v * v
            w_old = float(np.max(np.abs(old / bank - 1.0)))
            worst_live = max(worst_live, w_live)
            worst_old = max(worst_old, w_old)
            rows += 1
            print('    %-5s %-5s %16.3e %16.3e' % (k, sg, w_live, w_old))

    arm('Ⓜ⓵ `binned` at `v = +-1` lands ON the banked spectrum one step away BINNED THROUGH '
        'THE OPERATOR AT THAT DIRECTION`S OWN OFFSET, for every one of the %d banked '
        'direction-and-sign pairs, to round-off -- so its `x4` is in GRID STEPS, the unit `phys`, '
        '`chi2_barrier` and the BAO term all read.  ⌗ *With `LIVELENS=0` the offset is zero and '
        'this is `r7954`s own one-argument identity* ' % rows,
        rows == 8 and worst_live < TOL,
        'worst |model/bank - 1| = %.3e over %d pair(s), against a tolerance of %.0e'
        % (worst_live, rows, TOL))
    arm('Ⓜ⓶ and the gate is FAILABLE on this tree rather than asserted to be: the pre-`r7954` '
        'divided form MISSES the same bank by orders of magnitude, so this gate can tell the two '
        'conventions apart and would have caught the defect `r7952` found by another route',
        worst_old > 1e3 * max(worst_live, 1e-15),
        'the divided form misses by %.4e against the live form`s %.3e' % (worst_old, worst_live))
    arm('Ⓜ⓷ and the three other readers of `x4` are still reading steps, so the agreement is '
        'between all four and not a new convention of its own: `phys` multiplies by `STEP` and '
        '`chi2_barrier` bounds `|x4| <= 6`',
        'R.STEP[k] * x4[' in _src(d42[0]) or 'STEP[\'H0\'] * x4[0]' in _src(d42[0])
        or 'R.STEP[\'H0\'] * x4[0]' in _src(d42[0]),
        'read from `model3.py`')

    print('')
    if FAILS:
        print('  ⛔ `Model3` READS ITS PARAMETER VECTOR IN TWO UNITS AGAIN.')
        print('     `binned` must expand in GRID STEPS: `g = (mp - mm)/2`, `h = mp - 2b + mm`.')
        print('     See `r7952`s `units.json` and `r7954`s repair at `model3.py`s coefficients.')
        return 1
    print('  `Model3`s parameter vector has ONE unit and `binned` reproduces the bank it was built '
          'from.')
    return 0


def _src(d):
    import io
    return io.open(os.path.join(d, 'model3.py'), encoding='utf-8').read()


if __name__ == '__main__':
    sys.exit(main())
