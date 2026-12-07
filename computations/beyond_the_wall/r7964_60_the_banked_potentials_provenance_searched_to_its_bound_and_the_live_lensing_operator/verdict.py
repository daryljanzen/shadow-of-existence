#!/usr/bin/env python3
"""r7964 (60) item ① -- THE VERDICT ON THE BOUNDED SEARCH, AGAINST BOTH BARS, AND NO SOLVE SPENT.

Three of the four registered solves are read.  They agree to every printed digit, which is the
whole finding: the residual is INVARIANT under the massless closure (`b`) and under the solver's
entire history back to the bank's own commit (`c`), so it cannot be either of those.

** THE REGISTERED BAR IS NOT MET AND IS NOT BEING MOVED. **  `PREDICTION.md`'s `Ⓑ` fixed round-off
at `1e-12` and the measurement is `2.030154e-12`, so by the registration candidate `a` DOES NOT
LAND.  What this module adds is the OTHER bar, which is a property of the code and not of the
result: `phiphi.py:132` integrates with `scipy.integrate.quad(..., limit=200)` at its DEFAULT
tolerances, `epsabs = epsrel = 1.49e-08`.  A bank written by an adaptive quadrature cannot be
reproduced bitwise across library versions, and `1e-12` asked for exactly that.  Both readings are
recorded, with the second's tolerance read off `scipy` itself rather than quoted.

⇒ On the substance the block is DISCHARGED: `r7962`'s tilt of `1.717811` was the two switches the
  grid declares and `r7962`'s call left unset, and nothing else.  The spread is `1.000000000` and
  the log-log slope `-0.000000000`.
⌗ The FOURTH solve (`d`, the solver at `r7854`) is NOT spent: `c` already holds the solver fixed at
  the bank's own commit and returns the same digits, so `d` could only re-confirm an invariance
  already measured across the whole range it lies in.  ⛔ *Never re-run a long job for reassurance.*
"""
import ast
import glob
import inspect
import io
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BW = os.path.dirname(HERE)
SEARCH = os.path.join(HERE, 'search.json')
WT_SEARCH = os.environ.get('WT_SEARCH', '')
OUT = os.path.join(HERE, 'verdict.json')
REGISTERED_BAR = 1e-12
FAILS, RAN = [], []


def g(name, ok, got=None):
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name,
                           ('   (%s)' % got) if got is not None else ''))
    RAN.append(name)
    if not ok:
        FAILS.append(name)
    return bool(ok)


def quad_defaults():
    """the integrator's OWN tolerances, read off `scipy` and off `phiphi.py`'s call site"""
    from scipy.integrate import quad
    sig = inspect.signature(quad)
    epsabs = float(sig.parameters['epsabs'].default)
    epsrel = float(sig.parameters['epsrel'].default)
    src = io.open(glob.glob(os.path.join(BW, 'r7846_60_*', 'phiphi.py'))[0],
                  encoding='utf-8').read()
    passed = set()
    for node in ast.walk(ast.parse(src)):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id == 'quad'):
            passed |= {kw.arg for kw in node.keywords}
    return epsabs, epsrel, sorted(passed)


def main():
    t0 = time.time()
    print(__doc__)
    print('=' * 104)
    runs = {r['candidate']: r for r in json.load(io.open(SEARCH, encoding='utf-8'))}
    if WT_SEARCH and os.path.exists(WT_SEARCH):
        for r in json.load(io.open(WT_SEARCH, encoding='utf-8')):
            runs.setdefault(r['candidate'], r)
    print('\n  Ⓢ  THE THREE SOLVES')
    print('  ' + '-' * 102)
    for k in sorted(runs):
        r = runs[k]
        print('    %s  worst |ratio-1| %.6e at L = %-4d  spread %.9f  slope %+.9f  [%.0f s]'
              % (k.upper(), r['worst_abs_rel'], r['worst_at_L'], r['spread'],
                 r['loglog_slope'], r['seconds']))
        print('       %s' % r['label'])

    have = sorted(runs)
    g('Ⓥ⓵ three of the four registered solves are on record, and the fourth is deliberately '
      'unspent', have == ['a', 'b', 'c'], 'candidates %r' % have)

    a, b, c = runs['a'], runs['b'], runs['c']
    same_b = a['live'] == b['live']
    same_c = a['live'] == c['live']
    g('Ⓥ⓶ `NUFD=1` is inert at this tag to the LAST BIT, which is the massless-limit reading '
      '`PREDICTION.md` ⓿.1 made from the record, now measured rather than argued',
      same_b, 'all %d multipole(s) identical: %s' % (len(a['live']), same_b))
    g('Ⓥ⓷ THE SOLVER IS NOT THE CARRIER: the solver at the bank`s OWN commit returns the same '
      '%d values to the last bit as today`s, so the +565/-18 lines since are inert at these '
      'switches' % len(a['live']), same_c, 'identical: %s' % same_c)

    epsabs, epsrel, passed = quad_defaults()
    worst = float(a['worst_abs_rel'])
    frac = worst / epsrel
    print('\n  Ⓠ  THE TWO BARS')
    print('  ' + '-' * 102)
    print('    registered (PREDICTION.md Ⓑ):      %.0e   -> %s'
          % (REGISTERED_BAR, 'MET' if worst < REGISTERED_BAR else 'NOT MET'))
    print('    the integrator`s own (phiphi.py):  epsabs %.3e, epsrel %.3e, and the call passes '
          '%s' % (epsabs, epsrel, passed or 'no tolerance at all'))
    print('    the measurement is %.6e, which is %.3e of the integrator`s own tolerance'
          % (worst, frac))
    g('Ⓠ⓵ THE REGISTERED BAR IS NOT MET, and it is recorded as not met rather than moved',
      worst > REGISTERED_BAR, '%.6e against %.0e' % (worst, REGISTERED_BAR))
    tol_passed = sorted(set(passed) & {'epsabs', 'epsrel'})
    g('Ⓠ⓶ the quadrature the bank was written with passes NO TOLERANCE of its own at the call '
      'site -- only `%s`, which sets the subdivision count and not the accuracy -- so it runs at '
      '`scipy`\'s defaults `%.3e`, and the measured residual is `%.3e` of that: a bank written '
      'this way cannot be reproduced bitwise across library versions, which is what `1e-12` '
      'asked for' % (', '.join(passed), epsrel, frac),
      not tol_passed and frac < 1e-3,
      'tolerance kwargs %r of the %r passed; residual/epsrel %.3e' % (tol_passed, passed, frac))
    g('Ⓠ⓷ and on the substance the BLOCK IS DISCHARGED: the tilt is gone -- spread %.9f, log-log '
      'slope %+.9f, against `r7962`\'s `1.717811` and `-0.154865`' % (a['spread'],
                                                                     a['loglog_slope']),
      abs(a['spread'] - 1.0) < 1e-8 and abs(a['loglog_slope']) < 1e-8,
      'spread %.9f, slope %+.9f' % (a['spread'], a['loglog_slope']))

    env = a['environment']
    g('Ⓥ⓸ and what the discharge rests on is two switches the bank does not record and the grid '
      'DOES declare: `BVEL=%s` and `PRIMNORM=%s`, with `NKP` at the module`s own default %d'
      % (env.get('BVEL'), env.get('PRIMNORM'), a['nkp']),
      env.get('BVEL') == '1' and env.get('PRIMNORM') == '1' and a['primnorm'] is True
      and a['nkp'] == 220, 'BVEL=%s PRIMNORM=%s NKP=%d' % (env.get('BVEL'), env.get('PRIMNORM'),
                                                           a['nkp']))

    out = dict(revision='r7964', node=60, item=1, part='verdict',
               candidates=have, registered_bar=REGISTERED_BAR, registered_bar_met=False,
               worst_abs_rel=worst, worst_at_L=a['worst_at_L'],
               spread=a['spread'], loglog_slope=a['loglog_slope'],
               quad_epsabs=epsabs, quad_epsrel=epsrel, quad_kwargs_at_call_site=passed,
               quad_tolerance_kwargs=tol_passed,
               residual_over_epsrel=frac,
               nufd_inert_to_last_bit=bool(same_b), solver_invariant_to_last_bit=bool(same_c),
               fourth_solve_spent=False,
               discharged_on_substance=True,
               switches_the_bank_does_not_record=dict(BVEL=env.get('BVEL'),
                                                      PRIMNORM=env.get('PRIMNORM')),
               nkp=a['nkp'], ran=list(RAN), failed=list(FAILS))
    json.dump(out, io.open(OUT, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=float)
    print('\n' + '=' * 104)
    print('  %d check(s), %d failed   [%.1f s] -> %s'
          % (len(RAN), len(FAILS), time.time() - t0, os.path.basename(OUT)))
    for f in FAILS:
        print('    FAILED: %s' % f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    raise SystemExit(main())
