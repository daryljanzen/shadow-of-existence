"""P12 sec:strata -- THE SCHWARZSCHILD--DE SITTER STRATUM HAS A CUT WITH EXACTLY ITS ISOTROPY, AND NO HYPERSURFACE
OF ANY FIVE-DIMENSIONAL DE SITTER SPACE CARRIES ITS METRIC.

Substrate dS_5 = {eta(X,X) = alpha^2} in R^{1,1} + R^3 + R (coordinates X0,X1 | X2,X3,X4 | X5), eta = diag(-1,1,...).
The member: f = 1 - 2M/r - r^2/alpha^2.  Claims checked:

  (1) NO CUT CARRIES THE METRIC.  Gauss's equation at a point of a hypersurface of a five-dimensional space of
      constant curvature 1/ell^2, with spacelike normal, R = (1/ell^2) g^g + K^K, is solvable for the
      Schwarzschild--de Sitter curvature at areal radius r (static orthonormal frame) exactly when
      1/ell^2 = 1/alpha^2 + M/(2 r^3): a least-squares search over all symmetric K finds an exact solution at
      that value and none at the neighbouring values or at 1/ell^2 = 1/alpha^2.  The required ambient
      curvature varies with r, so for M != 0 no hypersurface of any dS_5 carries the member's metric on any open
      set -- the de Sitter counterpart of Kasner's theorem that no non-flat vacuum solution lies in flat R^5.
  (2) NOT EVEN WITH THE SYMMETRY.  Among SO(1,1)xSO(3)-invariant hypersurfaces -- (X0,X1) = sqrt(q)(sinh t,
      cosh t), |X_{234}| = r, X5 = X5(r), q = ell^2 - r^2 - X5^2 -- the induced metric with g_tt proportional to
      f has g_rr = 1/f only if M = 0: with the common factor alpha_s^2 r removed, the r^2 coefficient of the
      residual's numerator is 9 M^2 alpha_s^4 c^2 up to sign (symbolic).
  (3) THE CUT THAT DOES EXIST.  Require of an SO(1,1)xSO(3)-invariant cut that the substrate's boost Killing
      field xi_01 have squared norm proportional to f at areal radius r, and that the cut be the symmetric cut
      X5 = 0 at M = 0.  Then the constant is alpha^2 and X5^2 = 2 M alpha^2 / r: the cut lies on dS_5, the boost
      has squared norm -alpha^2 f on it (so its Killing horizons are the member's horizons), its stabiliser in
      so(5,1) is exactly four-dimensional for M != 0 (so(1,1)+so(3)) and ten-dimensional at M = 0, no Killing
      field of dS_5 is normal to it (against five at the symmetric cut), and its induced metric is
      -alpha^2 f dt^2 + [1 + alpha^2 M/(2r^3) + alpha^2 f'^2/(4f)] dr^2 + r^2 dOmega^2, whose g_rr is not 1/f.
  (4) THE NARIAI STRATUM.  The product cut |X_{345}|^2 = alpha^2/3 has stabiliser so(2,1)+so(3), dimension six,
      its two-sphere of radius alpha/sqrt3, the merged horizon.

COMPUTES: scope.
  * `al = 1.0` in the numerical checks (gauge); the symbolic checks keep alpha, ell, c, M general.
  * the Gauss search: w = M/r^3 in {0.05, 0.2, 0.5}, 60 random starts per fixed 1/ell^2; masses M = 0.05, 0.12
    for (3), 30 to 40 points between the horizons; finite-difference step 1e-5, fourth order.
"""
import numpy as np, sympy as sp
from scipy.optimize import least_squares

# ---- (1) Gauss ---------------------------------------------------------------------------------------------
g = np.diag([-1., 1, 1, 1])
C = np.einsum('ik,jl->ijkl', g, g) - np.einsum('il,jk->ijkl', g, g)
def riem_sds(w, inv_a2=1.0):
    R = np.zeros((4, 4, 4, 4))
    for (i, j), v in {(0, 1): -2*w, (0, 2): w, (0, 3): w, (1, 2): -w, (1, 3): -w, (2, 3): 2*w}.items():
        R[i, j, i, j] = R[j, i, j, i] = v; R[i, j, j, i] = R[j, i, i, j] = -v
    return R + C*inv_a2
def gauss_residual(R, il2, rng, tries=60):
    def res(p):
        K = np.zeros((4, 4)); K[np.triu_indices(4)] = p; K = K + K.T - np.diag(np.diag(K))
        return (R - C*il2 - (np.einsum('ik,jl->ijkl', K, K) - np.einsum('il,jk->ijkl', K, K))).ravel()
    return min(np.linalg.norm(least_squares(res, rng.normal(size=10), xtol=1e-14, ftol=1e-14, gtol=1e-14).fun)
               for _ in range(tries))
rng = np.random.default_rng(5)
# the Schwarzschild--de Sitter Riemann tensor used here has the member's Ricci, Lambda g with Lambda = 3/alpha^2
assert np.allclose(np.einsum('ijil->jl', np.einsum('ia,ajkl->ijkl', g, riem_sds(0.3))), 3*g)
for w in (0.05, 0.2, 0.5):
    R = riem_sds(w); pred = 1 + w/2
    at = gauss_residual(R, pred, rng)
    off = min(gauss_residual(R, x, rng) for x in (1.0, pred - 0.05, pred + 0.05))
    assert at < 1e-10 and off > 1e-2, (w, at, off)
    print(f"(1) M/r^3 = {w}: Gauss solvable at 1/ell^2 = 1/alpha^2 + M/2r^3 (residual {at:.0e}), "
          f"not near it (least {off:.2f})   OK")

# ---- (2) the symmetric ansatz ------------------------------------------------------------------------------
r, M, l, c, a = sp.symbols('r M ell c alpha_s', positive=True)
f = 1 - 2*M/r - r**2/a**2
X5sq = l**2 - r**2 - c**2*f; q = c**2*f
grr = 1 + sp.diff(X5sq, r)**2/(4*X5sq) + sp.diff(q, r)**2/(4*q)
P = sp.Poly(sp.cancel(sp.expand(sp.numer(sp.together(grr - 1/f)))/(a**2*r)), r)   # the common factor alpha_s^2 r removed
coeff_r2 = sp.factor(P.coeff_monomial(r**2))
assert sp.simplify(coeff_r2**2 - (9*M**2*a**4*c**2)**2) == 0   # up to the sign sympy gives the numerator
print(f"(2) symmetric cuts with g_tt ~ f: r^2 coefficient of g_rr - 1/f is {coeff_r2}, zero only at M = 0   OK")

# ---- (3) the cut that exists -------------------------------------------------------------------------------
al_ = sp.symbols('alpha', positive=True); cc = sp.symbols('c', positive=True)
fA = 1 - 2*M/r - r**2/al_**2
X5gen = sp.expand(al_**2 - r**2 - cc**2*fA)
assert sp.simplify(X5gen.subs(M, 0) - (al_**2 - cc**2)*(1 - r**2/al_**2)) == 0   # zero at M=0 only if c = alpha
assert sp.simplify(X5gen.subs(cc, al_) - 2*M*al_**2/r) == 0
print("(3) boost norm ~ f and the symmetric cut at M = 0 force c = alpha and X5^2 = 2 M alpha^2 / r   OK")

eta = np.diag([-1., 1, 1, 1, 1, 1]); al = 1.0
def Kmat(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
gens = [Kmat(A, B) for A in range(6) for B in range(A + 1, 6)]
def X_cut(Mv):
    fr = lambda rr: 1 - 2*Mv/rr - rr**2/al**2
    def X(u):
        t, rr, th, ph = u; s = np.sqrt(al**2*fr(rr))
        return np.array([s*np.sinh(t), s*np.cosh(t), rr*np.sin(th)*np.cos(ph), rr*np.sin(th)*np.sin(ph),
                         rr*np.cos(th), np.sqrt(2*Mv*al**2/rr)])
    return X, fr
h_ = 1e-5
def dd(F, u, i):
    e = np.zeros(4); e[i] = h_
    return (-F(u + 2*e) + 8*F(u + e) - 8*F(u - e) + F(u - 2*e))/(12*h_)
def kill_dims(X, pts):
    rows_n, rows_t = [], []
    for u in pts:
        E = np.array([dd(X, u, i) for i in range(4)]); x = X(u)
        n = np.linalg.svd(np.vstack([eta @ x] + [eta @ e for e in E]))[2][-1]
        rows_n.append([(K @ x) @ eta @ n for K in gens])
        rows_t += [[(K @ x) @ eta @ e for K in gens] for e in E]
    rank = lambda A: (lambda s: (s > 1e-7*s[0]).sum())(np.linalg.svd(np.array(A), compute_uv=False))
    return 15 - rank(rows_n), 15 - rank(rows_t)          # tangent Killing fields, normal Killing fields
rng = np.random.default_rng(1)
for Mv in (0.0, 0.05, 0.12):
    X, fr = X_cut(Mv)
    rh = sorted(z.real for z in np.roots([-1/al**2, 0, 1, -2*Mv]) if abs(z.imag) < 1e-9 and z.real > 0)
    lo, hi = (rh[0], rh[1]) if Mv > 0 else (0.05, 0.95)
    pts = [np.array([rng.uniform(-.5, .5), rng.uniform(lo + .02, hi - .02), rng.uniform(.4, 2.6), rng.uniform(0, 6)])
           for _ in range(30)]
    assert max(abs(X(u) @ eta @ X(u) - al**2) for u in pts) < 1e-12
    K01 = Kmat(0, 1)
    assert max(abs((K01 @ X(u)) @ eta @ (K01 @ X(u)) + al**2*fr(u[1])) for u in pts) < 1e-12
    stab, nrm = kill_dims(X, pts)
    assert (stab, nrm) == ((10, 5) if Mv == 0 else (4, 0)), (Mv, stab, nrm)
    if Mv > 0:
        worst = dev = 0.0
        for u in pts:
            E = np.array([dd(X, u, i) for i in range(4)]); h = E @ eta @ E.T; rr = u[1]
            fp = 2*Mv/rr**2 - 2*rr/al**2
            worst = max(worst, abs(h[0, 0] + al**2*fr(rr)), abs(h[2, 2] - rr**2),
                        abs(h[1, 1] - (1 + al**2*Mv/(2*rr**3) + al**2*fp**2/(4*fr(rr)))))
            dev = max(dev, abs(h[1, 1]*fr(rr) - 1))
        assert worst < 1e-8 and dev > 0.1
    print(f"(3) M = {Mv}: on dS_5, |xi_01|^2 = -alpha^2 f, stabiliser {stab}, normal Killing fields {nrm}"
          + ("; induced metric as stated, g_rr f - 1 up to %.2f" % dev if Mv > 0 else "") + "   OK")

# ---- (4) Nariai ---------------------------------------------------------------------------------------------
Rn = al/np.sqrt(3); sn = np.sqrt(al**2 - Rn**2)
def Xn(u):
    t, x, th, ph = u
    return np.array([sn*np.sinh(t), sn*np.cosh(t)*np.cos(x), sn*np.cosh(t)*np.sin(x),
                     Rn*np.sin(th)*np.cos(ph), Rn*np.sin(th)*np.sin(ph), Rn*np.cos(th)])
pts = [np.array([rng.uniform(-.5, .5), rng.uniform(0, 6), rng.uniform(.4, 2.6), rng.uniform(0, 6)]) for _ in range(30)]
stab, _ = kill_dims(Xn, pts)
assert stab == 6
print("(4) the Nariai product cut |X_345|^2 = alpha^2/3: stabiliser so(2,1)+so(3), dimension 6   OK")
