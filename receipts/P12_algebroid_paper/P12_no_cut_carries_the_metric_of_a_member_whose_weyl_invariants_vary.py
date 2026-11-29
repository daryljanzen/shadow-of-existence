"""P12 sec:strata -- NO CUT OF ANY DE SITTER SPACE CARRIES THE METRIC OF A MEMBER WHOSE WEYL INVARIANTS VARY: AN EINSTEIN
LORENTZIAN HYPERSURFACE OF A FIVE-DIMENSIONAL SPACE OF CONSTANT CURVATURE IS CONFORMALLY FLAT OR HAS CONSTANT CURVATURE
INVARIANTS.  EVERY MEMBER OFF THE SYMMETRIC STRATUM HERE EXCEPT NARIAI HAS VARYING ONES; NARIAI IS CARRIED, BY THE
PRODUCT CUT OF A DE SITTER SPACE OF RADIUS sqrt(2/Lambda).

THE ALGEBRA.  A Lorentzian hypersurface (spacelike normal) of a space of constant curvature c' has, by Gauss,
R_abcd = c'(g_ac g_bd - g_ad g_bc) + K_ac K_bd - K_ad K_bc, so R_ab = 3c' g_ab + K K_ab - (K^2)_ab.  If it is Einstein,
R_ab = 3c g_ab, then K^2 - S K + mu = 0 with S = tr K and mu = 3(c - c'): the shape operator satisfies one quadratic.
  * Two distinct real roots: K is diagonalisable and self-adjoint, so it has an orthonormal eigenframe, and its four
    eigenvalues are roots: all equal (K = k I, umbilic, mu = 3k^2), three and one (then a root is 0, mu = 0, rank 1),
    or two and two (then S = 0, eigenvalues +-s, mu = -s^2).
  * A repeated root r: K = r I + N, N nilpotent; tr K = 4r and also 2r (sum of the roots), so r = 0, mu = 0, K^2 = 0.
    Then g(Kx, Ky) = g(x, K^2 y) = 0: K's image is totally null, hence at most a line in Lorentzian signature, and
    K = lambda v v with v null.
  * Complex roots: every eigenvalue would be non-real, but a self-adjoint map of a Lorentzian space has at most one
    complex pair.  Impossible.
  In the cases K = kI, rank one, and K = lambda v v, K_ac K_bd - K_ad K_bc is k^2 (g g - g g) or zero: the Weyl
  tensor vanishes.  In the two-and-two case the frame components of the curvature are constants (c' + s^2 on the
  two eigenplanes, c' - s^2 on the four mixed planes), so every curvature invariant is constant.  For c = c' (a member
  with the substrate's own Lambda) only the first cases occur: the Weyl tensor vanishes.  (Fialkow 1938 classified
  Einstein hypersurfaces of Riemannian space forms; this is the Lorentzian form of that algebra.)

THE MEMBERS.  The Weyl square C_abcd C^abcd varies over each of: Schwarzschild--de Sitter (48 M^2/r^6); Kerr--de Sitter
(48 Re Psi2^2 with Psi2 = -M/(r - i a cos theta)^3);
Bianchi I, generic and axisymmetric (8 sum E_i^2 with E_i = (2 + C_i cosh 3t - C_i^2)/sinh^2 3t, P9); Zipoy--Voorhees;
van Stockum (3/(4 rho^3), for any harmonic Omega).  Nariai dS_2(a) x S^2(a), Lambda = 1/a^2, has constant invariants
and is the product cut -X0^2 + X1^2 + X2^2 = a^2, X3^2 + X4^2 + X5^2 = a^2 of the de Sitter space of radius sqrt(2) a,
with principal curvatures +-1/(sqrt 2 a): s^2 = 3(c' - c) with c = 1/(3a^2), c' = 1/(2a^2).

COMPUTES: scope.
  * The root patterns: exact (sympy), each multiplicity pattern solved separately.  The nilpotent and two-and-two
    curvature forms: exact on frame components.
  * Curvature of the members: sympy Christoffels, numerical evaluation at two or three points per member, parameters
    M = 0.1, a = 0.3 (Kerr--de Sitter, alpha = 1), delta = 1.7, m = 1 (Zipoy--Voorhees, prolate coordinates),
    Omega = z and ln rho (van Stockum); the Bianchi value from P9's machine-checked electric components.
"""
import sympy as sp, numpy as np, itertools

# ---- the algebra
r1, r2, S, mu, k = sp.symbols('r1 r2 S mu k')
for m in range(0, 5):     # m eigenvalues equal r1, 4 - m equal r2, r1 and r2 the two roots of x^2 - S x + mu
    eqs = [r1 + r2 - S, r1*r2 - mu, m*r1 + (4 - m)*r2 - S]
    sols = sp.solve(eqs, [S, mu, r2], dict=True)
    if m == 2:
        assert len(sols) == 1 and sp.simplify(sols[0][S]) == 0 and sp.simplify(sols[0][mu] + r1**2) == 0 \
            and sp.simplify(sols[0][r2] + r1) == 0
# m = 3: r1 = 0 is forced (3 r1 + r2 = r1 + r2); m = 1 symmetric; m = 4 and 0 are the single-root (umbilic) case
assert sp.solve([3*r1 + r2 - (r1 + r2)], [r1]) == {r1: 0}
assert sp.solve(sp.Eq(k*(4*k - k), mu), mu) == [3*k**2]
# repeated root: 4r = 2r forces r = 0
assert sp.solve(sp.Eq(4*k, 2*k), k) == [0]
eta4 = np.diag([-1., 1, 1, 1])
def wedge(K):
    return np.einsum('ac,bd->abcd', K, K) - np.einsum('ad,bc->abcd', K, K)
gg = np.einsum('ac,bd->abcd', eta4, eta4) - np.einsum('ad,bc->abcd', eta4, eta4)
v = np.array([1., 0.6, 0.8, 0.]); assert abs(v@eta4@v) < 1e-12
Kn = 0.7*np.outer(v, v); assert np.allclose(Kn@eta4@Kn, 0) and np.allclose(wedge(Kn), 0)   # K = lambda v v (lowered)
for kk in (0.4, 1.3): assert np.allclose(wedge(kk*eta4), kk**2*gg)
def weyl_sq(Rl, g):
    gi = np.linalg.inv(g); Ric = np.einsum('ac,abcd->bd', gi, Rl); Rs = np.einsum('bd,bd', gi, Ric)
    W = (Rl - (np.einsum('ac,bd->abcd', g, Ric) - np.einsum('ad,bc->abcd', g, Ric) - np.einsum('bc,ad->abcd', g, Ric)
         + np.einsum('bd,ac->abcd', g, Ric))/2 + Rs*(np.einsum('ac,bd->abcd', g, g) - np.einsum('ad,bc->abcd', g, g))/6)
    Wu = np.einsum('ap,bq,cr,ds,pqrs->abcd', gi, gi, gi, gi, W)
    return float(np.einsum('abcd,abcd', W, Wu)), Ric, Rs
for timelike_in_plus in (True, False):
    for s_, cp in ((0.5, 1.0), (1.2, 0.3)):
        D = np.diag([1., 1, -1, -1]) if timelike_in_plus else np.diag([-1., 1, 1, -1])
        K = s_*(eta4@D)                                        # lowered: K_ab = eta_ac (s D)^c_b, self-adjoint
        Kmix = np.linalg.inv(eta4)@K; assert np.allclose(Kmix@Kmix, s_**2*np.eye(4)) and abs(np.trace(Kmix)) < 1e-12
        Rl = cp*gg + wedge(K); c2, Ric, Rs = weyl_sq(Rl, eta4)
        assert np.allclose(Ric, (3*cp - s_**2)*eta4)           # Einstein: 3c = 3c' - s^2, mu = -s^2
print("(1) Gauss: the shape operator of an Einstein cut satisfies one quadratic; umbilic, rank one or null give Weyl 0,"
      " two-and-two (+-s) gives constant frame curvature, Einstein with c = c' - s^2/3   OK")

# ---- the members
def curvature(g, x, pts):
    n = 4; gi = g.inv()
    Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])) for d in range(n))/2
             for c in range(n)] for b in range(n)] for a in range(n)]
    Rup = [[[[sp.diff(Gam[a][b][d], x[c]) - sp.diff(Gam[a][b][c], x[d])
              + sum(Gam[a][c][e]*Gam[e][b][d] - Gam[a][d][e]*Gam[e][b][c] for e in range(n))
              for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
    out = []
    for pt in pts:
        G = np.array(g.subs(pt).evalf(), dtype=float)
        Ru = np.array([[[[float(sp.N(Rup[a][b][c][d].subs(pt))) for d in range(n)] for c in range(n)] for b in range(n)]
                       for a in range(n)])
        Rl = np.einsum('ae,ebcd->abcd', G, Ru); out.append((weyl_sq(Rl, G), G))
    return out
def check(name, g, x, pts, lam):
    res = curvature(g, x, pts); vals = []
    for (c2, Ric, Rs), G in res:
        assert np.allclose(Ric, lam*G, atol=1e-9), name            # vacuum with the stated Lambda
        vals.append(c2)
    assert max(vals) - min(vals) > 1e-3*max(abs(np.array(vals)))
    print(f"(2) {name}: vacuum (R_ab = {lam} g_ab); Weyl square {', '.join(f'{v_:.4g}' for v_ in vals)}: varies   OK")
    return vals
t, ph, r, th, rho, z, x, y = sp.symbols('t phi r theta rho z x y', real=True)
M = sp.Rational(1, 10); f = 1 - 2*M/r - r**2
v_ = check("Schwarzschild--de Sitter", sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2), [t, r, th, ph],
           [{r: 0.4, th: 1.0}, {r: 0.7, th: 1.0}], 3)
assert all(abs(c2 - 48*0.01/rr**6) < 1e-8*c2 for c2, rr in zip(v_, (0.4, 0.7)))
a = sp.Rational(3, 10); Xi = 1 + a**2
Dr = (r**2 + a**2)*(1 - r**2) - 2*M*r; Dt = 1 + a**2*sp.cos(th)**2; p2 = r**2 + a**2*sp.cos(th)**2; s2 = sp.sin(th)**2
gtt = -(Dr - Dt*a**2*s2)/(p2*Xi**2); gtp = a*s2*(Dr - Dt*(r**2 + a**2))/(p2*Xi**2)
gpp = s2*(Dt*(r**2 + a**2)**2 - Dr*a**2*s2)/(p2*Xi**2)
vk = check("Kerr--de Sitter", sp.Matrix([[gtt, 0, 0, gtp], [0, p2/Dr, 0, 0], [0, 0, p2/Dt, 0], [gtp, 0, 0, gpp]]),
           [t, r, th, ph], [{r: 0.5, th: 0.7}, {r: 0.7, th: 1.2}], 3)
for c2, (rr, tt) in zip(vk, ((0.5, 0.7), (0.7, 1.2))):          # type D: C^2 = 48 Re Psi2^2, Psi2 = -M/(r - i a cos)^3
    assert abs(c2 - 48*((-0.1/(rr - 0.3j*np.cos(tt))**3)**2).real) < 1e-9*abs(c2)
d = sp.Rational(17, 10); F = ((x - 1)/(x + 1))**d; E2 = ((x**2 - 1)/(x**2 - y**2))**(d**2)
check("Zipoy--Voorhees (delta = 1.7)", sp.diag(-F, E2*(x**2 - y**2)/((x**2 - 1)*F), E2*(x**2 - y**2)/((1 - y**2)*F),
      (x**2 - 1)*(1 - y**2)/F), [t, x, y, ph], [{x: 1.5, y: 0.2}, {x: 2.5, y: 0.6}, {x: 4, y: -0.3}], 0)
for Om in (z, sp.log(rho)):
    vs = check(f"van Stockum (Omega = {Om})", sp.Matrix([[rho*Om, -rho, 0, 0], [-rho, 0, 0, 0],
               [0, 0, rho**sp.Rational(-1, 2), 0], [0, 0, 0, rho**sp.Rational(-1, 2)]]), [t, ph, rho, z],
               [{rho: 0.7, z: 0.3}, {rho: 2.0, z: 1.1}], 0)
    assert all(abs(c2 - 3/(4*rr**3)) < 1e-9 for c2, rr in zip(vs, (0.7, 2.0)))
for C in ((np.sqrt(3), 0, -np.sqrt(3)), (2, -1, -1)):
    E = lambda tt: [(2 + c*np.cosh(3*tt) - c*c)/np.sinh(3*tt)**2 for c in C]
    w = [8*sum(e*e for e in E(tt)) for tt in (0.5, 1.0)]; assert abs(w[0] - w[1]) > 1e-3*w[0]
    print(f"(2) Bianchi I, C = {np.round(C, 3)}: Weyl square 8 sum E_i^2 = {w[0]:.4g}, {w[1]:.4g}: varies   OK")

# ---- Nariai: carried by the product cut of a de Sitter space of radius sqrt(2) a
A = 0.8; R5 = np.sqrt(2)*A; th1, th2, tau = sp.symbols('th1 th2 tau', real=True)
Xs = sp.Matrix([A*sp.sinh(tau), A*sp.cosh(tau)*sp.cos(th1), A*sp.cosh(tau)*sp.sin(th1),
                A*sp.cos(th2), A*sp.sin(th2)*sp.cos(ph), A*sp.sin(th2)*sp.sin(ph)])
eta6 = sp.diag(-1, 1, 1, 1, 1, 1); assert abs(float(sp.simplify((Xs.T*eta6*Xs)[0])) - R5**2) < 1e-12
Jm = Xs.jacobian([tau, th1, th2, ph]); gind = sp.simplify(Jm.T*eta6*Jm)
target = sp.diag(-A**2, A**2*sp.cosh(tau)**2, A**2, A**2*sp.sin(th2)**2)
assert all(abs(float(sp.N((gind - target)[i, j].subs({tau: 0.3, th1: 0.4, th2: 1.1, ph: 0.2})))) < 1e-12
           for i in range(4) for j in range(4))
c, cp = 1/(3*A*A), 1/R5**2; s_ = 1/(np.sqrt(2)*A); assert abs(s_**2 - 3*(cp - c)) < 1e-12
print("(3) Nariai dS_2(a) x S^2(a) is the product cut of the de Sitter space of radius sqrt(2) a, "
      "principal curvatures +-1/(sqrt 2 a), s^2 = 3(c' - c)   OK")
