"""P12 sec:strata -- ON THE ZIPOY--VOORHEES STRATUM THE BRACKET IS FIXED AND THE STRUCTURE FUNCTION IS NOT: THE KILLING
DEFORMATIONS CLOSE ONTO THE HYPERSURFACE-DEFORMATION BRACKET ON EVERY psi-CUT, BUT psi-CUTS WITH THE SAME KILLING DATA
ARE DIFFERENT GEOMETRIES.  (AND THE SCALAR CURVATURE IS NOT THE DATUM THAT WOULD FIX psi.)

The Zipoy--Voorhees cuts (receipt P12_in_the_two_killing_strata_the_killing_data_fix_no_cut), alpha = 1, m = 0.1,
gamma = 1.7, kappa = 2:  -X0^2 + X1^2 = e^{2U}/kappa^2, X2^2 + X3^2 = rho^2 e^{-2U}, (X4, X5) = R (cos psi, sin psi).

  (1) For psi = z and psi = rho z + 0.3 rho, the decomposition of the Lie bracket of any two of the fifteen Killing
      fields equals the hypersurface-deformation bracket of their decompositions, with the cut's own h^{ab} and the
      sign of a spacelike normal (the identity of receipt
      P12_the_killing_data_of_every_cut_carry_the_bracket_onto_the_hypersurface_deformation_bracket).
  (2) The scalar curvature of a cut, from Gauss, 12 + (tr K)^2 - tr K^2, differs between the two psi-cuts at points
      where their Killing norms agree (both carry -e^{2U} and rho^2 e^{-2U} at (rho, z)); for constant psi it is 12,
      the symmetric cut's.  The intrinsic geometry, and with it the structure function h^{ab}, depends on psi.
  (3) The Schwarzschild--de Sitter cut X5^2 = 2M/r, which the rule fixes, has scalar curvature different from the
      member's 4 Lambda = 12 and varying with r: matching the scalar curvature is not part of the rule.

COMPUTES: scope.
  * (1): 105 pairs at 3 points per cut, finite-difference step 1e-3 (the optimum of the morphism receipt); residual
    bar 1e-6.
  * (2), (3): second fundamental form by finite differences (h = 1e-4 first derivatives, 1e-3 second), three points;
    step-insensitivity checked at one point.
"""
import itertools
import numpy as np

eta = np.diag([-1., 1, 1, 1, 1, 1]); m, gam, kap = 0.1, 1.7, 2.0
def U(rho, z):
    Rp, Rm = np.hypot(rho, z + m), np.hypot(rho, z - m); return 0.5*gam*np.log((Rp + Rm - 2*m)/(Rp + Rm + 2*m))
def zv(psi):
    def X(u):
        t, ph, rho, z = u; w = U(rho, z); n = np.exp(w)/kap; r = rho*np.exp(-w); R = np.sqrt(1 - n*n - r*r); p = psi(rho, z)
        return np.array([n*np.sinh(kap*t), n*np.cosh(kap*t), r*np.cos(ph), r*np.sin(ph), R*np.cos(p), R*np.sin(p)])
    return X
def Kmat(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
def deriv(F, u, i, h):
    e = np.zeros(len(u)); e[i] = h; return (-F(u + 2*e) + 8*F(u + e) - 8*F(u - e) + F(u - 2*e))/(12*h)
def frame(X, u, h=1e-3):
    E = np.array([deriv(X, u, i, h) for i in range(4)]); x = X(u)
    n = np.linalg.svd(np.vstack([eta@x] + [eta@e for e in E]))[2][-1]; n = n*np.sign(n[5] + 1e-12)
    n = n/np.sqrt(abs(n@eta@n)); return E, n, np.sign(n@eta@n), E@eta@E.T
def dec(X, K, u):
    E, n, eps, h = frame(X, u); v = K@X(u); N = eps*(v@eta@n)
    return np.concatenate([[N], np.linalg.solve(h, E@eta@(v - N*n))])
PSI = {"psi = z": lambda r, z: z, "psi = rho z + 0.3 rho": lambda r, z: r*z + 0.3*r}
gens = [(A, B) for A in range(6) for B in range(A + 1, 6)]
for label, psi in PSI.items():
    X = zv(psi); worst = 0.0
    for u in (np.array([0.1, 0.5, 0.3, 0.2]), np.array([-0.2, 2.0, 0.45, -0.3]), np.array([0.3, 4.0, 0.25, 0.1])):
        E, n, eps, h = frame(X, u); hinv = np.linalg.inv(h); assert eps == 1
        for g1, g2 in itertools.combinations(gens, 2):
            K1, K2 = Kmat(*g1), Kmat(*g2)
            F1 = lambda uu, K=K1: dec(X, K, uu); F2 = lambda uu, K=K2: dec(X, K, uu)
            s1, s2 = F1(u), F2(u)
            d1 = np.array([deriv(F1, u, i, 1e-3) for i in range(4)]); d2 = np.array([deriv(F2, u, i, 1e-3) for i in range(4)])
            N1, V1, N2, V2 = s1[0], s1[1:], s2[0], s2[1:]
            Nf = V1@d2[:, 0] - V2@d1[:, 0]
            Vf = d2[:, 1:].T@V1 - d1[:, 1:].T@V2 - eps*hinv@(N1*d2[:, 0] - N2*d1[:, 0])
            worst = max(worst, np.max(abs(dec(X, K2@K1 - K1@K2, u) - np.concatenate([[Nf], Vf]))))
    assert worst < 1e-6, (label, worst)
    print(f"(1) Zipoy--Voorhees cut, {label}: 105 pairs x 3 points close onto the deformation bracket, worst {worst:.1e}   OK")

def scal(X, u, h=1e-4, hh=1e-3):
    def d2(i, j):
        e = np.zeros(4); e[i] = hh; f = np.zeros(4); f[j] = hh
        if i == j: return (-X(u + 2*e) + 16*X(u + e) - 30*X(u) + 16*X(u - e) - X(u - 2*e))/(12*hh*hh)
        return (X(u + e + f) - X(u + e - f) - X(u - e + f) + X(u - e - f))/(4*hh*hh)
    x = X(u); E = np.array([deriv(X, u, i, h) for i in range(4)]); g = E@eta@E.T
    n = np.linalg.svd(np.vstack([eta@x] + [eta@e for e in E]))[2][-1]; n /= np.sqrt(n@eta@n)
    S = np.linalg.solve(g, np.array([[d2(i, j)@eta@n for j in range(4)] for i in range(4)]))
    return 12 + np.trace(S)**2 - np.trace(S@S), g
pts = [(0.3, 0.2), (0.45, -0.3), (0.2, 0.05)]
vals = {}
for label, psi in list(PSI.items()) + [("psi = 0.4", lambda r, z: 0.4 + 0*r)]:
    vals[label] = []
    for rr, zz in pts:
        Rs, g = scal(zv(psi), np.array([0.1, 0.5, rr, zz])); w = U(rr, zz)
        assert abs(g[0, 0] + np.exp(2*w)) < 1e-8 and abs(g[1, 1] - rr*rr*np.exp(-2*w)) < 1e-8 and abs(g[0, 1]) < 1e-8
        vals[label].append(Rs)
a_, b_ = vals["psi = z"], vals["psi = rho z + 0.3 rho"]
assert all(abs(x - 12) < 1e-4 for x in vals["psi = 0.4"])
assert min(abs(x - y) for x, y in zip(a_, b_)) > 0.5
st = [scal(zv(PSI["psi = z"]), np.array([0.1, 0.5, 0.3, 0.2]), h, hh)[0] for h, hh in ((1e-4, 1e-3), (5e-5, 2e-3), (2e-4, 5e-4))]
assert max(st) - min(st) < 1e-3
print(f"(2) same Killing norms, scalar curvature {', '.join(f'{x:.2f}' for x in a_)} (psi = z) against "
      f"{', '.join(f'{x:.2f}' for x in b_)} (psi = rho z + 0.3 rho); 12 for constant psi   OK")
sd = []
for M in (0.05, 0.1):
    def Xs(u, M=M):
        t, r, th, ph = u; f = 1 - 2*M/r - r*r
        return np.array([np.sqrt(f)*np.sinh(t), np.sqrt(f)*np.cosh(t), r*np.sin(th)*np.cos(ph), r*np.sin(th)*np.sin(ph),
                         r*np.cos(th), np.sqrt(2*M/r)])
    v = [scal(Xs, np.array([0.2, r, 1.0, 0.5]))[0] for r in (0.3, 0.5, 0.7)]
    assert max(abs(x - 12) for x in v) > 1 and max(v) - min(v) > 1; sd.append(v)
print(f"(3) Schwarzschild--de Sitter cut: scalar curvature {', '.join(f'{x:.2f}' for x in sd[0])} (M = 0.05), not the"
      " member's 12   OK")
