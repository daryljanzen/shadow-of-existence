"""P12 sec:bracket -- THE KILLING DATA OF EVERY CUT CARRY THE so(5,1) BRACKET ONTO THE HYPERSURFACE-DEFORMATION
BRACKET, AND AT THE SYMMETRIC CUT THE COSET METRIC IS THE STRUCTURE FUNCTION READ ON THE COSET LAPSES.

The substrate is dS_5 = {X : eta(X,X) = alpha^2} in R^{5,1}, eta = diag(-1,1,1,1,1,1), with Killing fields
xi_{AB} = X_A d_B - X_B d_A (the matrices K_{AB}, xi(X) = K X).  A cut is a parametrised timelike hypersurface
X(u), u in R^4; its unit normal n inside dS_5 is spacelike, eps = eta(n,n) = +1, and h_ab is its induced
(Lorentzian) metric.  A Killing field restricted to the cut decomposes as xi = N n + N^a d_a X, with
N = eps eta(xi,n).  Claims checked:

  (1) THE MORPHISM.  For any two of the fifteen Killing fields, the decomposition of their Lie bracket equals the
      hypersurface-deformation bracket of their decompositions,
          N_[xi1,xi2]   = N1^a d_a N2 - N2^a d_a N1,
          N^a_[xi1,xi2] = [N1, N2]^a - eps h^ab (N1 d_b N2 - N2 d_b N1),
      with ONE sign convention for all 105 pairs, on three cuts: the totally geodesic cut X5 = 0, the umbilic
      offset plane X5 = c, and a generic curved hypersurface.  The structure function is the cut's own inverse
      metric, with the sign -eps that a spacelike normal carries.
  (2) THE COSET METRIC.  At the symmetric cut X5 = 0 the coset generators M_{a5} (a = 0..4) are normal to the
      cut, their lapses are N_a = X_a, and
          eta_ab = h^cd d_c N_a d_d N_b + N_a N_b / alpha^2 ,
      so the coset metric diag(-1,1,1,1,1) is the structure function read on the coset lapses (rank four,
      signature (1,3), the cut's own) plus one positive radial direction.
  (3) THE LEVEL BELOW.  On dS_4 in R^{4,1} with the round slice X0 = 0 (normal timelike, eps = -1) the boosts
      M_{0i} have lapses N_i = X_i and delta_ij = h^cd d_c N_i d_d N_j + N_i N_j / alpha^2: the same identity,
      with a definite coset metric because the slice is Riemannian.

What this does NOT establish, and why: over the space of UNparametrised cuts no morphism into a
hypersurface-deformation algebroid is injective on the isotropy, because that algebroid's anchor is injective
and the isotropy's anchor is zero; the morphism lives over parametrised cuts, where the cut-fixing subalgebra acts
as tangential deformations.  The checks are pointwise identities at sampled points, with derivatives along the
cut by a fourth-order central difference.

COMPUTES: scope.
  * `al = 1.3` is the de Sitter radius, a generic value; every identity is homogeneous in it.
  * the offset `c = 0.5` and the curved cut X5 = 0.4 P1 + 0.2 P2^2 (P a point of the unit dS_4) are generic
    choices, not pinned; six random points per cut for (1), eight for (2) and (3).
  * `h_ = 1e-3` is the finite-difference step, chosen at the ROUND-OFF/TRUNCATION optimum: the residual
    falls as the step grows up to 1e-3 (round-off, ~eps/h) and rises after it (truncation, ~h^4).  r7919 (69), on
    60's measured patch: at 1e-4 the bounded residual was round-off and moved 18 per cent between CI builds.
"""
import itertools
import numpy as np

eta = np.diag([-1., 1, 1, 1, 1, 1]); al = 1.3; h_ = 1e-3

def unit_dS4(u):
    t, x, y, z = u
    s3 = [np.cos(x), np.sin(x)*np.cos(y), np.sin(x)*np.sin(y)*np.cos(z), np.sin(x)*np.sin(y)*np.sin(z)]
    return np.array([np.sinh(t)] + [np.cosh(t)*q for q in s3])

def cut(phi):
    def X(u):
        p = unit_dS4(u); f = phi(u, p)
        return np.concatenate([np.sqrt(al**2 - f**2)*p, [f]])
    return X

def Kmat(A, B, g=eta):
    m = g.shape[0]; K = np.zeros((m, m))
    for i in range(m):
        for j in range(m):
            K[i, j] = (i == B)*g[A, j] - (i == A)*g[B, j]
    return K

def deriv(F, u, i):
    e = np.zeros(len(u)); e[i] = h_
    return (-F(u + 2*e) + 8*F(u + e) - 8*F(u - e) + F(u - 2*e))/(12*h_)

def frame(X, u, g=eta, orient=5):
    E = np.array([deriv(X, u, i) for i in range(len(u))])
    x = X(u); M = np.vstack([g @ x] + [g @ e for e in E])
    n = np.linalg.svd(M)[2][-1]; n = n*np.sign(n[orient] + 1e-12)
    nn = n @ g @ n; n = n/np.sqrt(abs(nn))
    return E, n, np.sign(nn), E @ g @ E.T

def dec(X, K, u, g=eta, orient=5):
    E, n, eps, h = frame(X, u, g, orient); v = K @ X(u)
    N = eps*(v @ g @ n)
    return np.concatenate([[N], np.linalg.solve(h, E @ g @ (v - N*n))])

rng = np.random.default_rng(0)
gens = [(A, B) for A in range(6) for B in range(A + 1, 6)]
cuts = [("the totally geodesic cut X5 = 0", lambda u, p: 0.0),
        ("the umbilic offset plane X5 = 0.5", lambda u, p: 0.5),
        ("a generic curved cut", lambda u, p: 0.4*p[1] + 0.2*p[2]**2)]
for label, phi in cuts:
    X = cut(phi); worst = 0.0
    for _ in range(6):
        u = rng.uniform([-0.6, 0.4, 0.4, 0.4], [0.6, 2.5, 2.5, 2.5])
        E, n, eps, h = frame(X, u); hinv = np.linalg.inv(h)
        assert eps == 1, "a cut of dS_5 is timelike: its normal is spacelike"
        for g1, g2 in itertools.combinations(gens, 2):
            K1, K2 = Kmat(*g1), Kmat(*g2)
            F1 = lambda uu, K=K1: dec(X, K, uu); F2 = lambda uu, K=K2: dec(X, K, uu)
            s1, s2 = F1(u), F2(u)
            d1 = np.array([deriv(F1, u, i) for i in range(4)]); d2 = np.array([deriv(F2, u, i) for i in range(4)])
            N1, V1, N2, V2 = s1[0], s1[1:], s2[0], s2[1:]
            Nf = V1 @ d2[:, 0] - V2 @ d1[:, 0]
            Vf = d2[:, 1:].T @ V1 - d1[:, 1:].T @ V2 - eps*hinv @ (N1*d2[:, 0] - N2*d1[:, 0])
            sb = dec(X, K2 @ K1 - K1 @ K2, u)          # the Lie bracket of the two vector fields
            worst = max(worst, np.max(abs(sb - np.concatenate([[Nf], Vf]))))
    assert worst < 1e-6, (label, worst)
    print(f"(1) {label}: 105 pairs x 6 points, one sign, worst residual {worst:.1e}           OK")

# (2) the coset metric at the symmetric cut
X = cut(lambda u, p: 0.0); worst = 0.0
for _ in range(8):
    u = rng.uniform([-0.6, 0.4, 0.4, 0.4], [0.6, 2.5, 2.5, 2.5])
    E, n, eps, h = frame(X, u); hinv = np.linalg.inv(h)
    Ns, dNs = [], []
    for a in range(5):
        F = lambda uu, K=Kmat(a, 5): dec(X, K, uu)[0]
        Ns.append(F(u)); dNs.append(np.array([deriv(F, u, i) for i in range(4)]))
        Vt = dec(X, Kmat(a, 5), u)[1:]
        assert np.max(abs(Vt)) < 1e-9, "the coset generators are normal to the symmetric cut"
    assert np.allclose(np.abs(Ns), np.abs((eta @ X(u))[:5]), atol=1e-9), "their lapses are the embedding coordinates"
    G = np.array([[dNs[a] @ hinv @ dNs[b] for b in range(5)] for a in range(5)])
    worst = max(worst, np.max(abs(G + np.outer(Ns, Ns)/al**2 - np.diag([-1., 1, 1, 1, 1]))))
    ev = np.linalg.eigvalsh(G)
    assert (ev < -1e-6).sum() == 1 and (abs(ev) < 1e-6).sum() == 1 and (ev > 1e-6).sum() == 3
assert worst < 1e-8
print(f"(2) eta_ab = h^cd dN_a dN_b + N_a N_b/alpha^2 at the symmetric cut, worst {worst:.1e}; the first term")
print("    has signature (1,3) and rank four, the radial term supplies the fifth, positive direction   OK")

# (3) the level below: dS_4 in R^{4,1}, round slice X0 = 0, boosts M_{0i}
g4 = np.diag([-1., 1, 1, 1, 1])
def slice_S3(u):
    x, y, z = u
    return al*np.array([0.0, np.cos(x), np.sin(x)*np.cos(y), np.sin(x)*np.sin(y)*np.cos(z), np.sin(x)*np.sin(y)*np.sin(z)])
worst = 0.0
for _ in range(8):
    u = rng.uniform([0.4, 0.4, 0.4], [2.5, 2.5, 2.5])
    E, n, eps, h = frame(slice_S3, u, g4, orient=0); hinv = np.linalg.inv(h)
    assert eps == -1, "the slice of dS_4 is spacelike: its normal is timelike"
    Ns, dNs = [], []
    for i in range(1, 5):
        F = lambda uu, K=Kmat(0, i, g4): dec(slice_S3, K, uu, g4, 0)[0]
        Ns.append(F(u)); dNs.append(np.array([deriv(F, u, j) for j in range(3)]))
    G = np.array([[dNs[a] @ hinv @ dNs[b] for b in range(4)] for a in range(4)])
    worst = max(worst, np.max(abs(G + np.outer(Ns, Ns)/al**2 - np.eye(4))))
assert worst < 1e-8
print(f"(3) one level down, delta_ij = h^cd dN_i dN_j + N_i N_j/alpha^2 on the round slice, worst {worst:.1e};")
print("    the coset metric is definite there because the slice is Riemannian                         OK")
