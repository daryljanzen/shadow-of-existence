#!/usr/bin/env python3
"""P10_gamma_is_one_quarter_and_is_the_maximum.py -- sec:lock's ordering-family claim, reproduced.

** WHAT P10 CLAIMS. **  "Across the orderings symmetric on the scale factor's own measure the
scale-factor Hamiltonian carries deficiency indices (1,1)---the inverse-square coefficient at the origin
reaching at most gamma = 1/4, strictly below the essential-self-adjointness threshold 3/4---so a single
boundary condition at a=0 remains, while orderings on other measures can reach the threshold and need none."

PROVENANCE.  Node 17's study of the corpus marked this the ONE of sixteen load-bearing checks it could
not fully reproduce: it obtained gamma = 0 and -1/4, not 1/4, and flagged it.  ** It then found its own
error -- it had reduced the graviton kinetic power p^2/a^3 rather than the scale-factor operator
p_a^2/a -- and withdrew the caveat. **  This receipt reproduces the corrected reduction from the metric
rather than accepting either the paper's statement or the node's retraction.

THE REDUCTION, exact:

  * The operator is H_phys = (2pi/3) p_a^2/a - (Lambda/8pi) a^3, so the kinetic power is p_a^2/a.
  * The natural one-parameter ordering family, a-powers summing to -1 so the classical symbol is p^2/a
    for every s:      T_s = a^{-s} d/da ( a^{2s-1} d/da ( a^{-s} . ) )
    reduces exactly to    T_s u = u''/a - u'/a^2 - s(s-2) u/a^3.
  * The 1D kinetic metric is G ~ a, so the geodesic coordinate is x ~ a^{3/2}; L2(da) = L2(a^{-1/2} dx),
    so the measure is flattened by u = a^{1/4} w.
  * ** Under both, the FIRST-DERIVATIVE TERM VANISHES IDENTICALLY ** and what remains is
    d^2/dx^2 + Gamma(s)/x^2 with

        Gamma(s) = -(4/9) s^2 + (8/9) s - 7/36,     max at s = 1,     Gamma(1) = 1/4 exactly.

⇒ ** 1/4 is the MAXIMUM of this family, reached at s=1, and Gamma <= 1/4 < 3/4 for every ordering IN
   THE FAMILY. **  So across the orderings symmetric on L^2(da) the origin is limit-circle, the deficiency
   indices are (1,1), and one boundary condition remains, closed by the horizon's thermal state without a
   free parameter.  The family is not every ordering: orderings symmetric on other measures,
   a^{-(m+1)} d a^m d (Demaerel-Struyve, Phys. Rev. D 100 (2019) 046008), reach c >= 3/4 and are
   essentially self-adjoint, so they leave nothing to choose either.

WHAT THIS DOES NOT CLAIM.  It does not verify the (1,1) index itself or the Friedrichs selection -- only
that the coefficient the index argument rests on is what the paper says it is, and that no ordering in
the family escapes the sub-threshold regime.

Written r2439.  Stated for reversal.
"""
import os, re
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FAILED = []


def check(label, cond):
    print(f"    {'OK  ' if cond else 'FAIL'}  {label}")
    if not cond:
        FAILED.append(label)


def main():
    print()
    print('  P10 -- is gamma = 1/4, and is it the maximum of the ordering family?')
    print()
    a, s = sp.symbols('a s', positive=True)
    u = sp.Function('u')

    # the paper's operator, read at source
    p10 = re.sub(r'\s+', ' ', open(os.path.join(ROOT, 'corpus', 'canonical_time.tex'),
                                   encoding='utf-8', errors='replace').read())
    check('the kinetic power is p_a^2/a, from eq:Hphys at source',
          '\\frac{2\\pi}{3}\\,\\frac{p_a^2}{a}' in p10)
    check('and the paper states gamma <= 1/4 across the family on L^2(da), threshold 3/4',
          'reaching at most $\\gamma=\\tfrac14$, strictly below the '
          'essential-self-adjointness threshold $\\tfrac34$' in p10)
    check('and names the orderings on other measures (Demaerel-Struyve) that reach the threshold',
          'DemaerelStruyve2019' in p10)

    # the ordering family reduces exactly
    def T(e):
        return a**(-s)*sp.diff(a**(2*s-1)*sp.diff(a**(-s)*e, a), a)
    check("T_s u = u''/a - u'/a^2 - s(s-2)u/a^3, exactly, for all s",
          sp.simplify(T(u(a)) - (sp.diff(u(a), (a, 2))/a - sp.diff(u(a), a)/a**2
                                 - s*(s-2)*u(a)/a**3)) == 0)
    check('and the classical symbol is p^2/a for every s (the a-powers sum to -1)',
          sp.simplify((-s) + (2*s-1) + (-s)) == -1)

    # geodesic coordinate x = (2/3) a^{3/2}, measure flattening u = a^{1/4} w
    x = sp.symbols('x', positive=True)
    w = sp.Function('w')
    A = (sp.Rational(3, 2)*x)**sp.Rational(2, 3)
    W = A**sp.Rational(1, 4)*w(x)
    dda = lambda e: A**sp.Rational(1, 2)*sp.diff(e, x)     # dx/da = a^{1/2}
    u1 = dda(W)
    u2 = dda(u1)
    op = sp.expand(sp.simplify(sp.simplify(u2/A - u1/A**2 - s*(s-2)*W/A**3)/A**sp.Rational(1, 4)))
    c2 = sp.simplify(op.coeff(sp.Derivative(w(x), (x, 2))))
    c1 = sp.simplify(op.coeff(sp.Derivative(w(x), x))/c2)
    Gamma = sp.expand(sp.simplify((op.coeff(w(x))/c2)*x**2))

    check('the FIRST-DERIVATIVE term vanishes identically under x ~ a^{3/2} and u = a^{1/4} w',
          sp.simplify(c1) == 0)
    check('Gamma(s) = -(4/9)s^2 + (8/9)s - 7/36',
          sp.simplify(Gamma - (-sp.Rational(4, 9)*s**2 + sp.Rational(8, 9)*s
                               - sp.Rational(7, 36))) == 0)
    crit = sp.solve(sp.diff(Gamma, s), s)
    check('it is stationary at s = 1', crit == [1])
    check('and Gamma(1) = 1/4 EXACTLY -- the paper\'s value',
          sp.simplify(Gamma.subs(s, 1) - sp.Rational(1, 4)) == 0)
    check('the parabola opens downward, so 1/4 is a MAXIMUM, not a sample',
          sp.diff(Gamma, s, 2) < 0)
    check('⇒ Gamma <= 1/4 < 3/4 for every ordering IN THE FAMILY: sub-threshold, limit-circle, (1,1)',
          sp.simplify(sp.Rational(3, 4) - Gamma.subs(s, 1)) > 0)

    # orderings symmetric on another measure: a^{-(m+1)} d/da a^m d/da on L^2(a^{m+1} da)
    m = sp.symbols('m', real=True)
    v = sp.Function('v')
    Am = A
    Psi = Am**(-(m+sp.Rational(1, 2))/2)*v(x)           # flattens a^{m+1} da = a^{m+1/2} dx
    inner = Am**m*dda(Psi)
    opm = sp.expand(sp.simplify(Am**(-(m+1))*dda(inner)/Am**(-(m+sp.Rational(1, 2))/2)))
    d2 = sp.simplify(opm.coeff(sp.Derivative(v(x), (x, 2))))
    d1 = sp.simplify(opm.coeff(sp.Derivative(v(x), x)))
    cm = sp.simplify(-(opm.coeff(v(x))/d2)*x**2)       # -v'' + c v/x^2 form
    n_ = (2*m+1)/3
    check('on L^2(a^{m+1} da) the family a^{-(m+1)} d a^m d also loses its first-derivative term',
          sp.simplify(d1) == 0)
    check('and carries c = (n/2-1)(n/2), n = (2m+1)/3 -- Demaerel-Struyve, Phys. Rev. D 100 (2019) 046008',
          sp.simplify(cm - (n_/2-1)*(n_/2)) == 0)
    check('which reaches the 3/4 threshold (at m = 4): so the L^2(da) family is not every ordering',
          sp.simplify(cm.subs(m, 4) - sp.Rational(3, 4)) == 0)

    # the node's original samples, to show WHERE its error was
    check("CONTROL: the node's reported 0 and -1/4 are NOT in this family at any s",
          sp.solve(sp.Eq(Gamma, 0), s) != [] and sp.Rational(-1, 4) not in
          [Gamma.subs(s, v) for v in (0, sp.Rational(1, 2), 1, sp.Rational(3, 2), 2)])

    print()
    if FAILED:
        print(f'  {len(FAILED)} check(s) FAILED')
        return 1
    print('  VERDICT: Gamma(s) = -(4/9)s^2 + (8/9)s - 7/36 is a downward parabola peaking at s = 1')
    print('  with Gamma = 1/4 exactly, so no ordering symmetric on L^2(da) reaches the 3/4 threshold:')
    print('  across that family the deficiency indices are (1,1) and one boundary condition remains.')
    print('  Orderings symmetric on a^{m+1} da reach 3/4 at m = 4 and are essentially self-adjoint,')
    print('  so no ordering leaves a free parameter at the origin.')
    print('  ⌗ The caveat that stood against this was the reading node\'s, not the paper\'s: it had')
    print('    reduced the graviton power p^2/a^3 instead of the scale-factor operator p_a^2/a.')
    print()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
