"""P12 sec:strata -- THE BIANCHI-I STRATUM'S CUT CARRIES THE MEMBER'S MEAN EXPANSION EXACTLY, NOT ITS SHEAR, AND SO
HAS A LARGER STABILISER THAN THE MEMBER'S ISOMETRY GROUP.

The member (P9): ds^2 = -dt^2 + sum_i a_i(t)^2 dx_i^2, a_i = sinh(3t)^{1/3} tanh(3t/2)^{C_i/3}, Lambda = 3
(alpha = 1), sum C_i = 0, sum C_i^2 = 6.  Its isometries are the three translations; at late times it approaches
de Sitter space in flat slicing, whose translations are the three null translations of so(4,1) along a null
vector k = e0 + e4.  Substrate dS_5 in R^{5,1}; null pair V = X0 + X4, W = X4 - X0.  Claims checked:

  (1) THE CUT.  On a cut invariant under those null translations the three translations have equal norm V^2,
      so the cut can carry only the mean scale factor (a1 a2 a3)^{1/3} = sinh(3t)^{1/3} (because sum C_i = 0).
      Matching it and proper time, V = sinh(3t)^{1/3} and V' W' + X5'^2 = -1 with W = (1 - X5^2)/V, is the linear
      equation z' = z coth(3t) - csch(3t) for z = X5, whose one solution vanishing at late times is
      X5 = sinh(3t)^{1/3} int_t^inf sinh(3u)^{-4/3} du.  The cut lies on dS_5 and its induced metric is exactly
      -dt^2 + sinh(3t)^{2/3} dx^2: it carries the metric of the member's volume average, the flat Lambda-and-
      stiff-fluid cosmology, and approaches the symmetric cut as t -> infinity.
  (2) THE STABILISER.  That cut's stabiliser in so(5,1) is six-dimensional (the three translations and the three
      rotations of the isotropic slices), against the member's three: not carrying the shear raises the
      stabiliser above the member's isotropy.
  (3) THE OTHER ABELIAN REALISATIONS.  Through the Cartan subalgebra (a spacelike boost and two rotations) the
      squared norms would satisfy a fixed linear relation sum c_i a_i^2 = alpha^2, and the constant is not in the
      span of the a_i^2 for any C tested (least-squares misfit about 0.5 of the target); a mixture of two null
      translations and a rotation forces a constant ratio of two scale factors, which only the axisymmetric
      member has, and that rotation lies outside the symmetric cut's stabiliser.  So among these realisations
      none gives the generic member a cut with exactly its isotropy.

COMPUTES: scope.
  * `alpha = 1` (gauge), Lambda = 3.
  * (1)-(2): 25 points with t in [0.3, 2], |x_i| <= 1; finite-difference step 1e-4, fourth order.
  * (3): C in {(sqrt3, 0, -sqrt3), (2, -1, -1), (1.5, 0.5, -2) normalised to sum C^2 = 6}, 40 times in [0.2, 3].
    The classification of three-dimensional abelian subalgebras of so(5,1) with spacelike orbits is not done
    here; the claim is about the three realisations named.
"""
import numpy as np
from scipy.integrate import quad

eta = np.diag([-1., 1, 1, 1, 1, 1])
sh = lambda t: np.sinh(3*t)
V = lambda t: sh(t)**(1/3)
Z = lambda t: V(t)*quad(lambda u: np.exp(-4*np.log(np.sinh(3*u))/3), t, 40, limit=400)[0]

# the ODE itself: z' = z coth(3t) - csch(3t)
for t in (0.4, 1.0, 2.0):
    e = 1e-5; zp = (Z(t + e) - Z(t - e))/(2*e)
    assert abs(zp - (Z(t)/np.tanh(3*t) - 1/np.sinh(3*t))) < 1e-7

def X(u):
    t, x = u[0], u[1:]; v = V(t); z = Z(t); W = (1 - z**2 - v**2*(x @ x))/v; Xs = v*x
    return np.array([(v - W)/2, Xs[0], Xs[1], Xs[2], (v + W)/2, z])
h_ = 1e-4
def dd(F, u, i):
    e = np.zeros(4); e[i] = h_; return (-F(u + 2*e) + 8*F(u + e) - 8*F(u - e) + F(u - 2*e))/(12*h_)
rng = np.random.default_rng(0)
pts = [np.concatenate([[rng.uniform(0.3, 2.0)], rng.uniform(-1, 1, 3)]) for _ in range(25)]
worst = onS = 0.0
for u in pts:
    E = np.array([dd(X, u, i) for i in range(4)]); g = E @ eta @ E.T; x = X(u)
    onS = max(onS, abs(x @ eta @ x - 1)); worst = max(worst, np.max(abs(g - np.diag([-1] + [V(u[0])**2]*3))))
assert onS < 1e-12 and worst < 1e-8 and Z(4.0) < 1e-4 < Z(0.3)
print(f"(1) cut on dS_5, induced metric -dt^2 + sinh(3t)^(2/3) dx^2 to {worst:.0e}; X5 -> 0 at late times   OK")

def Kmat(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
gens = [Kmat(A, B) for A in range(6) for B in range(A + 1, 6)]
rows = []
for u in pts:
    E = np.array([dd(X, u, i) for i in range(4)]); x = X(u)
    n = np.linalg.svd(np.vstack([eta @ x] + [eta @ e for e in E]))[2][-1]
    rows.append([(K @ x) @ eta @ n for K in gens])
sv = np.linalg.svd(np.array(rows), compute_uv=False); stab = 15 - (sv > 1e-7*sv[0]).sum()
assert stab == 6
print("(2) stabiliser of the cut: 6, against the member's 3   OK")

ts = np.linspace(0.2, 3, 40)
for C in ((np.sqrt(3), 0, -np.sqrt(3)), (2, -1, -1), (1.5, 0.5, -2.0)):
    C = np.array(C, float); C = C*np.sqrt(6/np.sum(C**2))
    A2 = np.array([[sh(t)**(2/3)*np.tanh(1.5*t)**(2*c/3) for c in C] for t in ts])
    coef = np.linalg.lstsq(A2, np.ones_like(ts), rcond=None)[0]
    mis = np.max(abs(A2 @ coef - 1)); assert mis > 0.3
    ratios = [A2[:, i]/A2[:, j] for i in range(3) for j in range(i + 1, 3)]
    const_pairs = sum(1 for q in ratios if q.max()/q.min() - 1 < 1e-9)
    assert const_pairs == (1 if len(set(np.round(C, 9))) == 2 else 0)
    print(f"(3) C = {np.round(C, 3)}: constant not in span(a_i^2), misfit {mis:.2f}; "
          f"pairs with constant ratio: {const_pairs}   OK")
