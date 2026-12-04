"""P12 sec:strata -- NO CUT HAS EXACTLY THE VAN STOCKUM ISOTROPY: A CUT CARRYING ITS NULL KILLING FIELD LIES IN THE
HYPERSURFACE WHERE THE REALISING GENERATOR'S NORM VANISHES, SO EVERYTHING COMMUTING WITH THAT GENERATOR IS TANGENT TO IT,
AND THAT IS AT LEAST THREE DIMENSIONS.  (AND THE RULE'S SCHWARZSCHILD--DE SITTER CUT IS NOT OF ZERO MEAN CURVATURE.)

The van Stockum members rho Omega dt^2 - 2 rho dt dphi + rho^{-1/2}(drho^2 + dz^2) (Omega axisymmetric harmonic) have
d/dphi null everywhere (receipt P12_in_the_two_killing_strata_the_killing_data_fix_no_cut).  If a cut realises the
isotropy with d/dphi -> Q in so(5,1), then q(X) = eta(QX, QX) vanishes on the cut; q's zero set in dS_5 has dimension
at most four (q vanishes on no open set unless Q = 0), so the four-dimensional cut is an open piece of its smooth part.
Every Y commuting with Q satisfies q(e^{sY} X) = q(X), so Y is tangent to the zero set and hence to the cut: the
stabiliser contains the centraliser of Q, whose dimension is at least the rank of so(5,1), three.

COMPUTES: scope.
  * Centraliser dimensions exact on 6x6 matrices: five random elements (3 each) and the boost, rotation, boost plus
    rotation, null translation, null translation plus rotation and double rotation (7, 7, 3, 7, 3, 3).
  * The example Q = B01 + J23: its zero set w = |X_{23}| = sqrt(X1^2 - X0^2), parametrised by (t, phi, w, beta), is
    Lorentzian on dS_5, Q is null on it, the centraliser is tangent, and the stabiliser is 5; 10 points.
  * The Schwarzschild--de Sitter cut X5^2 = 2M/r (alpha = 1): trace of the shape operator at three radii for
    M = 0.05, 0.1, by finite differences (h = 1e-4 first, 1e-3 second); nonzero and varying with r.
"""
import numpy as np

eta = np.diag([-1., 1, 1, 1, 1, 1])
def J(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
GEN = [J(A, B) for A in range(6) for B in range(A + 1, 6)]
def centr(Q):
    A = np.array([(Q@g - g@Q).ravel() for g in GEN]).T
    u, s, vt = np.linalg.svd(A); return [sum(c*g for c, g in zip(v, GEN)) for v in vt[(s > 1e-9*s[0]).sum():]]
rng = np.random.default_rng(0)
dims = [len(centr(sum(rng.normal()*g for g in GEN))) for _ in range(5)]
T1 = J(0, 1) + J(1, 4)
named = {"boost": J(0, 1), "rotation": J(2, 3), "boost+rotation": J(0, 1) + J(2, 3), "null translation": T1,
         "null translation+rotation": T1 + J(2, 3), "double rotation": J(2, 3) + 0.7*J(4, 5)}
nd = {k: len(centr(Q)) for k, Q in named.items()}
assert dims == [3]*5 and min(nd.values()) >= 3 and list(nd.values()) == [7, 7, 3, 7, 3, 3]
print(f"(1) centralisers: random {dims}; named {nd}: never below 3   OK")

Q = J(0, 1) + J(2, 3); C = centr(Q)
def X(u):
    t, ph, w, b = u; R = np.sqrt(1 - 2*w*w)
    return np.array([w*np.sinh(t), w*np.cosh(t), w*np.cos(ph), w*np.sin(ph), R*np.cos(b), R*np.sin(b)])
def d(F, u, i, h=1e-5):
    e = np.zeros(len(u)); e[i] = h; return (-F(u + 2*e) + 8*F(u + e) - 8*F(u - e) + F(u - 2*e))/(12*h)
rows = []
for _ in range(10):
    u = np.array([rng.uniform(-1, 1), rng.uniform(0, 6), rng.uniform(0.1, 0.6), rng.uniform(0, 6)]); x = X(u)
    E = np.array([d(X, u, i) for i in range(4)]); g = E@eta@E.T
    assert abs(x@eta@x - 1) < 1e-12 and abs((Q@x)@eta@(Q@x)) < 1e-12 and np.linalg.det(g) < 0
    n = np.linalg.svd(np.vstack([eta@x] + [eta@e for e in E]))[2][-1]
    # r7949 (69): the backstop's whole-class tolerance probe measured this residue at 4.2e-12 (one thread)
    #   and 8.5e-12 (four threads) -- headroom 117 at 1e-9 and a 50 per cent move between builds.  At 1e-8
    #   the headroom is above 1e3 on every build; the claim (the centraliser is tangent: zero to round-off) is unchanged.
    rows.append([(K@x)@eta@n for K in GEN]); assert max(abs((K@x)@eta@n) for K in C) < 1e-8
sv = np.linalg.svd(np.array(rows), compute_uv=False); stab = 15 - (sv > 1e-7*sv[0]).sum()
assert len(C) == 3 and stab == 5
print("(2) Q = B01 + J23: zero set Lorentzian, Q null on it, its 3-dim centraliser tangent, stabiliser 5   OK")

def shape_trace(F, u, h=1e-4, hh=1e-3):
    def d2(i, j):
        e = np.zeros(4); e[i] = hh; f = np.zeros(4); f[j] = hh
        if i == j: return (-F(u + 2*e) + 16*F(u + e) - 30*F(u) + 16*F(u - e) - F(u - 2*e))/(12*hh*hh)
        return (F(u + e + f) - F(u + e - f) - F(u - e + f) + F(u - e - f))/(4*hh*hh)
    x = F(u); E = np.array([d(F, u, i, h) for i in range(4)]); g = E@eta@E.T
    n = np.linalg.svd(np.vstack([eta@x] + [eta@e for e in E]))[2][-1]; n /= np.sqrt(n@eta@n)
    n = n if n[5] > 0 else -n                       # one orientation along the cut
    K = np.array([[d2(i, j)@eta@n for j in range(4)] for i in range(4)]); return np.trace(np.linalg.solve(g, K))
for M in (0.05, 0.1):
    def Xs(u, M=M):
        t, r, th, ph = u; f = 1 - 2*M/r - r*r
        return np.array([np.sqrt(f)*np.sinh(t), np.sqrt(f)*np.cosh(t), r*np.sin(th)*np.cos(ph), r*np.sin(th)*np.sin(ph),
                         r*np.cos(th), np.sqrt(2*M/r)])
    H = [shape_trace(Xs, np.array([0.2, r, 1.0, 0.5])) for r in (0.3, 0.5, 0.7)]
    assert min(abs(v) for v in H) > 0.3 and max(H) - min(H) > 0.3
    print(f"(3) Schwarzschild--de Sitter cut, M = {M}: tr K = {', '.join(f'{v:.3f}' for v in H)} at r = 0.3, 0.5, 0.7:"
          " not zero, not constant   OK")
