"""P12 sec:strata -- NO CUT CARRIES THE KILLING DATA OF A GENERIC BIANCHI-I MEMBER: EVERY THREE-DIMENSIONAL ABELIAN
SUBALGEBRA OF so(5,1) WITH SPACELIKE ORBITS IS ONE OF THREE KINDS, AND NONE CAN REPRODUCE THE MEMBER'S TRANSLATION
GRAM MATRIX diag(a_1^2, a_2^2, a_3^2) UNLESS TWO OF ITS SHEAR EXPONENTS ARE EQUAL.

The member (P9, Lambda = 3, alpha = 1): a_i^2 = sinh(3t)^{2/3} T^{2C_i/3}, T = tanh(3t/2), sum C = 0, sum C^2 = 6.
Its Killing data are the Gram matrix of its three translations.  A cut invariant under a three-dimensional abelian
subalgebra A carries the Gram matrix G_ij(X) = eta(K_i X, K_j X) of A's generators; to carry the member's data the
cut's values of G must be L^T diag(a_i^2(t)) L, for one constant L, over an interval of t.

THE CLASSIFICATION (argued, with the algebraic facts it rests on checked below).  Every element of so(5,1) is
elliptic, hyperbolic or parabolic.  (i) If A contains a hyperbolic element lambda D + omega (D a boost, omega a
rotation commuting with it), A lies in its centraliser, so(1,1) + c_so(4)(omega), whose three-dimensional abelian
subalgebras are D plus a maximal torus of so(4): the CARTAN kind, {boost, rotation, rotation}.  (ii) If every element
is elliptic, A is a torus in a conjugate of so(5), of dimension at most two: excluded.  (iii) Otherwise A contains a
parabolic element and lies in the parabolic subalgebra (so(1,1) + so(4)) x| R^4 fixing a null line; an element with a
boost part is conjugate to a hyperbolic one (case i), so A lies in e(4) = so(4) x| R^4.  The rotation parts of A
span an abelian R in so(4): dim R = 0 gives three NULL TRANSLATIONS; dim R = 1 forces a simple rotation J_P with two
translations orthogonal to its plane P (a double rotation commutes with no translation), the MIXED kind; dim R = 2
leaves no room for a third element (the translations commuting with a maximal torus are zero).  Inside so(4,1),
the subgroup a swept geometry inherits, only the null translations remain: a boost there commutes with one rotation
and a rotation with one translation.

THE THREE KINDS FAIL.
  * Null translations: G = V^2 Q with Q constant, so the member's shape would be constant: only C = 0.
  * Mixed: on the two translations G = V^2 Q_2 with Q_2 constant; because a_1^2, a_2^2, a_3^2 are linearly
    independent when the C_i are distinct, no two-dimensional subspace of the member's translations has a Gram
    matrix proportional to a constant one.  Only a member with two equal exponents (axisymmetric) passes.
  * Cartan: on dS_5, -b^2 + rho_1^2 + rho_2^2 = 1 for the boost and rotation norms, and these are linear in G, so
    sum c_i a_i(t)^2 = 1 on an interval.  Dividing by sinh(3t)^{2/3} = (2T/(1 - T^2))^{2/3}, this says
    sum c_i T^{2C_i/3} = 2^{-2/3} T^{-2/3} (1 - T^2)^{2/3} = 2^{-2/3} sum_k binom(2/3, k) (-1)^k T^{2k - 2/3}, whose
    coefficients never vanish: infinitely many powers of T against at most three.  This fails for EVERY member,
    axisymmetric included.

COMPUTES: scope.
  * The centraliser dimensions, commutators and Gram matrices: numerical, 6x6 matrices, at 20 random cut points.
  * binom(2/3, k) != 0: exact (sympy) for k <= 60; it is (2/3)(2/3 - 1)...(2/3 - k + 1)/k!, never zero because 2/3
    is not an integer.
  * Linear independence of the a_i^2 for distinct C: exact (distinct powers of T after the common factor
    sinh(3t)^{2/3} is removed), and checked as numerical rank 3 at 40 times in [0.2, 3] for three C directions.
  * A Cartan cut with stabiliser exactly three exists (so the stratum of cuts with a three-dimensional abelian
    stabiliser is non-empty): one curve, 12 points.
"""
import numpy as np, sympy as sp

eta = np.diag([-1., 1, 1, 1, 1, 1])
def J(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
GEN = [J(A, B) for A in range(6) for B in range(A + 1, 6)]
def cent(Ms):
    return 15 - np.linalg.matrix_rank(np.vstack([np.array([(M@g - g@M).ravel() for g in GEN]).T for M in Ms]), 1e-9)
comm = lambda a, b: np.abs(a@b - b@a).max()

# (i) hyperbolic: generic boost-plus-rotation has centraliser exactly the Cartan {J05, J12, J34}
D, J12, J34 = J(0, 5), J(1, 2), J(3, 4)
assert cent([D + 0.7*J12 + 1.3*J34]) == 3 and max(comm(D, J12), comm(D, J34), comm(J12, J34)) == 0
# null translations along the null pair (0,4): four, mutually commuting
T = {a: J(0, a) + J(a, 4) for a in (1, 2, 3, 5)}
assert max(comm(T[a], T[b]) for a in T for b in T) == 0
# (iii) the boost J04 of the null pair rescales the translations, and boost-plus-translation is conjugate to it
D4 = J(0, 4)
assert all(np.allclose(D4@T[a] - T[a]@D4, T[a]) or np.allclose(D4@T[a] - T[a]@D4, -T[a]) for a in T)
assert cent([D4 + T[1]]) == cent([D4]) == 7 and all(comm(D4 + T[1], T[a]) > 0 for a in T)
# e(4): a simple rotation commutes exactly with the translations orthogonal to its plane; a double rotation with none
J35 = J(3, 5)
assert comm(J12, T[3]) == 0 == comm(J12, T[5]) and comm(J12, T[1]) > 0 and comm(J12, T[2]) > 0
ttr = lambda M: [a for a in T if comm(M, T[a]) == 0]
assert ttr(J12 + J35) == []
# dim R = 2: the translations commuting with the torus {J12, J35} are none, and its centraliser is the Cartan kind
assert ttr(J12) == [3, 5] and ttr(J35) == [1, 2] and cent([J12, J35]) == 3
# inside so(4,1) (indices 0-4, the subgroup a swept geometry inherits): the Cartan kind does not fit (a boost
# commutes with one rotation only) and the mixed kind does not (a rotation commutes with one translation only)
G41 = [J(A, B) for A in range(5) for B in range(A + 1, 5)]
cent41 = lambda Ms: 10 - np.linalg.matrix_rank(np.vstack([np.array([(M@g - g@M).ravel() for g in G41]).T for M in Ms]), 1e-9)
assert cent41([D4 + 0.7*J12]) == 2 and [a for a in (1, 2, 3) if comm(J12, T[a]) == 0] == [3]
print("(1) classification facts: Cartan centraliser 3; inside so(4,1) only null translations; simple rotation commutes with the 2 orthogonal translations,"
      " double rotation with none; torus leaves none   OK")

rng = np.random.default_rng(1)
def rand_dS():
    y = rng.normal(size=6); y[0] = 0; y /= np.linalg.norm(y); s = rng.uniform(-1.5, 1.5)
    y[1:] *= np.cosh(s); y[0] = np.sinh(s); return y
for _ in range(20):
    X = rand_dS(); assert abs(X@eta@X - 1) < 1e-12; V = X[0] + X[4]
    Gt = np.array([[(T[a]@X)@eta@(T[b]@X) for b in T] for a in T])
    assert np.allclose(Gt, V**2*np.eye(4), atol=1e-10)              # null translations: V^2 times a constant
    assert abs((J12@X)@eta@(T[3]@X)) < 1e-10 and abs((J12@X)@eta@(T[5]@X)) < 1e-10   # mixed: block diagonal
    g = lambda K: (K@X)@eta@(K@X)
    assert abs(g(D) - (X[0]**2 - X[5]**2)) < 1e-10 and abs(-g(D) + g(J12) + g(J34) - 1) < 1e-10  # Cartan relation
print("(2) Gram matrices: null translations V^2*identity; mixed block-diagonal with constant translation block;"
      " Cartan norms obey -b^2 + rho1^2 + rho2^2 = 1   OK")

assert all(sp.binomial(sp.Rational(2, 3), n) != 0 for n in range(61))
t = sp.symbols('t', positive=True); Tt = sp.tanh(3*t/2)
for tv in (0.3, 0.6, 1.0):
    assert abs(float((2*Tt/(1 - Tt**2)/sp.sinh(3*t)).subs(t, tv)) - 1) < 1e-12
    Tv = float(Tt.subs(t, tv))
    ser = sum(float(sp.binomial(sp.Rational(2, 3), n))*(-1)**n*Tv**(2*n - sp.Rational(2, 3)) for n in range(400))
    assert abs(2**(-2/3)*ser/float(sp.sinh(3*t).subs(t, tv))**(-2/3) - 1) < 1e-6
print("(3) Cartan: sinh(3t)^(-2/3) = 2^(-2/3) sum binom(2/3,k)(-1)^k T^(2k-2/3), all coefficients nonzero (k <= 60)"
      " -- no finite sum of three powers equals it   OK")

ts = np.linspace(0.2, 3, 40)
for C in ((np.sqrt(3), 0, -np.sqrt(3)), (1.5, 0.5, -2.0), (1.0, 0.2, -1.2)):
    C = np.array(C); C *= np.sqrt(6/np.sum(C**2))
    S = np.array([[np.tanh(1.5*x)**(2*c/3) for c in C] for x in ts])   # a_i^2 without their common factor
    sv = np.linalg.svd(S/np.linalg.norm(S, axis=0), compute_uv=False); assert sv[-1] > 1e-2
print("(4) mixed: a_1^2, a_2^2, a_3^2 linearly independent for distinct C (three directions)   OK")

# a Cartan cut with stabiliser exactly 3: X(lam, x1, x2, x3) on the curve b = sinh lam, rho = cosh lam (cos phi, sin phi)
phi = lambda l: 0.3 + 0.2*l
def Xc(u):
    l, x1, x2, x3 = u; b, r1, r2 = np.sinh(l), np.cosh(l)*np.cos(phi(l)), np.cosh(l)*np.sin(phi(l))
    return np.array([b*np.cosh(x1), r1*np.cos(x2), r1*np.sin(x2), r2*np.cos(x3), r2*np.sin(x3), b*np.sinh(x1)])
h = 1e-4
def dd(u, i):
    e = np.zeros(4); e[i] = h; return (-Xc(u + 2*e) + 8*Xc(u + e) - 8*Xc(u - e) + Xc(u - 2*e))/(12*h)
rows = []
for _ in range(12):
    u = np.array([rng.uniform(0.3, 1.5), *rng.uniform(-1, 1, 3)]); x = Xc(u); E = np.array([dd(u, i) for i in range(4)])
    assert abs(x@eta@x - 1) < 1e-12 and np.linalg.det(E@eta@E.T) < 0
    n = np.linalg.svd(np.vstack([eta@x] + [eta@e for e in E]))[2][-1]
    rows.append([(K@x)@eta@n for K in GEN])
sv = np.linalg.svd(np.array(rows), compute_uv=False)
assert 15 - (sv > 1e-7*sv[0]).sum() == 3
print("(5) a Cartan cut (Lorentzian, on dS_5) has stabiliser exactly 3: the abelian stratum is not empty   OK")
