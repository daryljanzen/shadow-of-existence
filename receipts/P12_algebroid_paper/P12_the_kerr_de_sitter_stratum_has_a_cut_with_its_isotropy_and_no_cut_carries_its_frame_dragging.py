"""P12 sec:strata -- THE KERR--DE SITTER STRATUM HAS A CUT WITH EXACTLY ITS ISOTROPY, AND NO SUCH CUT CARRIES THE
FRAME DRAGGING THE MASS ADDS.

Kerr--de Sitter in Carter's form (Lambda = 3/ell^2): Sigma = r^2 + a^2 x^2, x = cos(theta),
Delta_r = (r^2 + a^2)(1 - r^2/ell^2) - 2 M r, Delta_theta = 1 + a^2 x^2/ell^2, Xi = 1 + a^2/ell^2.
Substrate dS_5 of radius alpha = ell in R^{1,1} + R^2 + R + R (X0,X1 | X2,X3 | X4 | X5).  Claims checked:

  (1) THE OBSTRUCTION.  On a cut whose isotropy is spanned by a boost-type T = B_01 + A J_23 and the rotation
      J = J_23 (the only rotation available inside the stabiliser so(4,1) of the symmetric cut X5 = 0, to which
      the family must reduce at M = 0), the ratio <T,J>/<J,J> = A is constant.  The member's frame-dragging rate
      omega = -g_tphi/g_phiphi is the constant a/(a^2 + ell^2) at M = 0 (the rotating frame of de Sitter) and
      depends on r for M != 0 (symbolic).  So the frame dragging the mass adds is carried by no such cut.
  (2) THE RULE.  Match what the cut can carry: the lapse of the foliation orthogonal to the axial circles,
      q = (ell Xi)^2 N^2 with N^2 = -g_tt + g_tphi^2/g_phiphi, and the axial radius, p = g_phiphi; keep
      X4 = r cos(theta) at its M = 0 value.  With the time normalisation ell Xi the M = 0 remainder
      alpha^2 - q - p is exactly r^2 cos^2(theta), so the M = 0 cut is the symmetric cut; for M != 0
      X5^2 = alpha^2 - q - p - r^2 cos^2(theta) is proportional to M, and at a = 0 it is 2 M ell^2 / r, the
      Schwarzschild--de Sitter cut (symbolic).
  (3) THE CUT.  For sub-extremal (M, a) the cut lies on dS_5, X5^2 > 0 on the whole static region, its
      stabiliser in so(5,1) is exactly two-dimensional (so(1,1) + so(2)), and no Killing field of dS_5 is
      normal to it (numerical ranks at 30 points).

COMPUTES: scope.
  * `ell = 1` in the numerical checks (gauge); the symbolic checks keep ell, a, M general.
  * three sub-extremal parameter sets (M, a) = (0.1, 0.05), (0.15, 0.1), (0.15, 0.15); the positivity scan is a
    200 x 101 grid of (r, cos theta) strictly between the event and cosmological horizons.
"""
import numpy as np, sympy as sp

r, M, a, l = sp.symbols('r M a ell', positive=True); x = sp.symbols('x', real=True)
S2 = 1 - x**2; Sig = r**2 + a**2*x**2; Xi = 1 + a**2/l**2
Dr = (r**2 + a**2)*(1 - r**2/l**2) - 2*M*r; Dth = 1 + a**2*x**2/l**2
gtt = -(Dr - Dth*a**2*S2)/(Sig*Xi**2)
gtp = a*S2*(Dr - (r**2 + a**2)*Dth)/(Sig*Xi**2)
gpp = S2*((r**2 + a**2)**2*Dth - Dr*a**2*S2)/(Sig*Xi**2)

# (1)
om = sp.cancel(-gtp/gpp)
assert sp.simplify(om.subs(M, 0) - a/(a**2 + l**2)) == 0
assert sp.simplify(sp.diff(om, r)) != 0
print("(1) omega = a/(a^2+ell^2) at M = 0 and r-dependent at M != 0; a cut's <T,J>/<J,J> is constant   OK")

# (2)
N2 = -gtt + gtp**2/gpp
q = sp.cancel((l*Xi)**2*N2); p = sp.cancel(gpp)
rem0 = sp.cancel((l**2 - q - p).subs(M, 0))
assert sp.simplify(rem0 - r**2*x**2) == 0
X5sq = sp.cancel(sp.together(l**2 - q - p - r**2*x**2))
assert sp.simplify(X5sq.subs(M, 0)) == 0
assert sp.simplify(X5sq.subs(a, 0) - 2*M*l**2/r) == 0
assert sp.simplify(sp.cancel(X5sq/M).subs(M, 0)) != 0            # first order in M, not higher
print("(2) at M = 0 the remainder is r^2 cos^2(theta); X5^2 vanishes at M = 0 and is 2 M ell^2/r at a = 0   OK")

# (3)
q_ = sp.lambdify((r, x, M, a, l), q); p_ = sp.lambdify((r, x, M, a, l), p); X5_ = sp.lambdify((r, x, M, a, l), X5sq)
eta = np.diag([-1., 1, 1, 1, 1, 1])
def Kmat(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
gens = [Kmat(A, B) for A in range(6) for B in range(A + 1, 6)]
rng = np.random.default_rng(2); h_ = 1e-5
rank = lambda A: (lambda s: (s > 1e-7*s[0]).sum())(np.linalg.svd(np.array(A), compute_uv=False))
for Mv, av in ((0.1, 0.05), (0.15, 0.1), (0.15, 0.15)):
    lv = 1.0
    rts = sorted(z.real for z in np.roots([-1, 0, 1 - av**2, -2*Mv, av**2]) if abs(z.imag) < 1e-9 and z.real > 0)
    rb, rc = rts[-2], rts[-1]
    mn = min(X5_(rr, xx, Mv, av, lv) for rr in np.linspace(rb + 1e-3, rc - 1e-3, 200) for xx in np.linspace(-0.999, 0.999, 101))
    assert mn > 0
    def X(u, Mv=Mv, av=av):
        t, rr, xx, ph = u; qq = q_(rr, xx, Mv, av, lv); pp = p_(rr, xx, Mv, av, lv)
        return np.array([np.sqrt(qq)*np.sinh(t), np.sqrt(qq)*np.cosh(t), np.sqrt(pp)*np.cos(ph), np.sqrt(pp)*np.sin(ph),
                         rr*xx, np.sqrt(X5_(rr, xx, Mv, av, lv))])
    def dd(F, u, i):
        e = np.zeros(4); e[i] = h_; return (-F(u + 2*e) + 8*F(u + e) - 8*F(u - e) + F(u - 2*e))/(12*h_)
    rn, rt, onS = [], [], 0.0
    for _ in range(30):
        u = np.array([rng.uniform(-.5, .5), rng.uniform(rb + .05, rc - .05), rng.uniform(-.9, .9), rng.uniform(0, 6)])
        E = np.array([dd(X, u, i) for i in range(4)]); xx_ = X(u); onS = max(onS, abs(xx_ @ eta @ xx_ - lv**2))
        n = np.linalg.svd(np.vstack([eta @ xx_] + [eta @ e for e in E]))[2][-1]
        rn.append([(K @ xx_) @ eta @ n for K in gens]); rt += [[(K @ xx_) @ eta @ e for K in gens] for e in E]
    stab, nrm = 15 - rank(rn), 15 - rank(rt)
    assert onS < 1e-12 and stab == 2 and nrm == 0, (Mv, av, onS, stab, nrm)
    print(f"(3) M = {Mv}, a = {av}: horizons {rb:.3f}, {rc:.3f}; min X5^2 {mn:.3f} > 0; on dS_5; stabiliser 2;"
          " no normal Killing field   OK")
