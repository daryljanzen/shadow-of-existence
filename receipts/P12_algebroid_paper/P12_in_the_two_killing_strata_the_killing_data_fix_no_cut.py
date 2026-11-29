"""P12 sec:strata -- IN THE TWO-KILLING STRATA THE KILLING DATA FIX NO CUT: THEY ARE COORDINATES ON A TWO-DIMENSIONAL
ORBIT SPACE.  ZIPOY--VOORHEES HAS CUTS WITH EXACTLY ITS ISOTROPY FOR EVERY NON-CONSTANT ANGLE psi, A REGION OF THE
SYMMETRIC CUT CARRIES THE SAME DATA, AND THE ZERO-MASS LIMIT IS A CUT WITH STABILISER SEVEN.  NO CUT OF ANY KIND
CARRIES THE KERR--DE SITTER FRAME DRAGGING.  VAN STOCKUM'S VACUA HAVE A NULL KILLING FIELD.

Units alpha = 1 (substrate dS_5 of radius 1).  The isotropy R_t x SO(2): the closed generator is elliptic, conjugate
to p J23 + q J45 with p, q integers.

  (1) ZIPOY--VOORHEES (gamma-metric, Lambda = 0), Weyl form -e^{2U} dt^2 + e^{-2U}[e^{2k}(drho^2 + dz^2) + rho^2 dphi^2],
      e^{2U} = ((R+ + R- - 2m)/(R+ + R- + 2m))^gamma.  The cut
          X0 = n sinh(kappa t), X1 = n cosh(kappa t), (X2, X3) = r (cos phi, sin phi), (X4, X5) = R (cos psi, sin psi),
          n = e^U/kappa, r = rho e^{-U}, R^2 = 1 - n^2 - r^2,
      carries both Killing norms exactly (g_tt = -e^{2U}, g_phiphi = rho^2 e^{-2U}, g_tphi = 0) for any constant kappa
      and function psi(rho, z), where R^2 > 0.  psi constant: stabiliser 10 (a region of the symmetric cut);
      psi = z or rho z + 0.3 rho: stabiliser 2, the member's.  At m = 0 (Minkowski) the same cut has stabiliser 7,
      so(1,1) + so(4): it is a region of -X0^2 + X1^2 = 1/kappa^2, R x S^3.
  (2) FRAME DRAGGING.  With the closed generator a simple rotation (q = 0), the time generator lies in its
      centraliser so(2) + so(3,1) and only its J23 part has an inner product with J23, so omega = -g_tphi/g_phiphi
      is constant.  With a double rotation (p, q != 0, centraliser spanned by J01, J23, J45 up to conjugacy), the
      three Gram entries are affine in (r^2, R^2) on n^2 + r^2 + R^2 = 1, so 1, g_tt, g_tphi, g_phiphi are linearly
      dependent; a constant change of Killing basis keeps them so.  Kerr--de Sitter (Carter form, alpha = 1, a = 0.3):
      dependent at M = 0 (the rotating frame of de Sitter space), independent at M = 0.05 and 0.15.
  (3) VAN STOCKUM: rho Omega dt^2 - 2 rho dt dphi + rho^{-1/2}(drho^2 + dz^2) is Ricci-flat exactly when
      Omega_rhorho + Omega_rho/rho + Omega_zz = 0, and its Killing field d/dphi is null everywhere.

COMPUTES: scope.
  * (1): m = 0.1, gamma = 1.7, kappa = 2; 14 points with rho in [0.15, 0.6], |z| <= 0.5; first derivatives by fourth-order
    differences, h = 1e-5; stabiliser rank threshold 1e-7.  Also m = 0 and m = 0.01.
  * (2): centraliser dimensions exact on 6x6 matrices; the affine form checked at 20 random substrate points; the Kerr
    rank from 60 points of the static region (Delta_r > 0.02) with r in [0.2, 0.95], theta in [0.2, 2.9].
  * (3): symbolic (sympy), Omega an arbitrary function.
"""
import numpy as np, sympy as sp

eta = np.diag([-1., 1, 1, 1, 1, 1])
def J(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
GEN = [J(A, B) for A in range(6) for B in range(A + 1, 6)]
cent = lambda M: 15 - np.linalg.matrix_rank(np.array([(M@g - g@M).ravel() for g in GEN]).T, 1e-9)

def zv_stab(m, psi, gam=1.7, kap=2.0, seed=3):
    def U(rho, z):
        if m == 0: return 0*rho
        Rp, Rm = np.hypot(rho, z + m), np.hypot(rho, z - m); return 0.5*gam*np.log((Rp + Rm - 2*m)/(Rp + Rm + 2*m))
    def X(u):
        t, ph, rho, z = u; w = U(rho, z); n = np.exp(w)/kap; r = rho*np.exp(-w); R = np.sqrt(1 - n*n - r*r); p = psi(rho, z)
        return np.array([n*np.sinh(kap*t), n*np.cosh(kap*t), r*np.cos(ph), r*np.sin(ph), R*np.cos(p), R*np.sin(p)])
    def d(u, i, h=1e-5):
        e = np.zeros(4); e[i] = h; return (-X(u + 2*e) + 8*X(u + e) - 8*X(u - e) + X(u - 2*e))/(12*h)
    rng = np.random.default_rng(seed); rows = []; err = 0
    for _ in range(14):
        u = np.array([rng.uniform(-1, 1), rng.uniform(0, 6), rng.uniform(0.15, 0.6), rng.uniform(-0.5, 0.5)])
        x = X(u); E = np.array([d(u, i) for i in range(4)]); G = E@eta@E.T; w = U(u[2], u[3])
        assert abs(x@eta@x - 1) < 1e-10 and np.linalg.det(G) < 0
        err = max(err, abs(G[0, 0] + np.exp(2*w)), abs(G[1, 1] - u[2]**2*np.exp(-2*w)), abs(G[0, 1]))
        nrm = np.linalg.svd(np.vstack([eta@x] + [eta@e for e in E]))[2][-1]; rows.append([(K@x)@eta@nrm for K in GEN])
    sv = np.linalg.svd(np.array(rows), compute_uv=False)
    return 15 - (sv > 1e-7*sv[0]).sum(), err

# r7915 (69): the Killing-norm residual is finite-difference round-off, 5e-11 to 8e-11 across the three CI builds, so a
#   1e-9 bar left 12x headroom and the build sweep flagged it; 1e-7 gives over 1e3, and a norm NOT carried misses by O(0.1).
s, e = zv_stab(0.1, lambda r, z: 0.4 + 0*r); assert s == 10 and e < 1e-7
s1, e1 = zv_stab(0.1, lambda r, z: z); s2, e2 = zv_stab(0.1, lambda r, z: r*z + 0.3*r)
assert s1 == s2 == 2 and max(e1, e2) < 1e-7
assert zv_stab(0.01, lambda r, z: z)[0] == 2
assert zv_stab(0.0, lambda r, z: z)[0] == zv_stab(0.0, lambda r, z: r*z + 0.3*r)[0] == 7
assert cent(J(0, 1)) == 7                           # n = const is fixed by J01's centraliser so(1,1) + so(4)
print(f"(1) Zipoy--Voorhees: Killing norms carried to {max(e, e1, e2):.0e}; psi constant -> stabiliser 10 (symmetric cut);"
      " psi non-constant -> 2; m = 0 -> 7 = so(1,1)+so(4)   OK")

J01, J23, J45 = J(0, 1), J(2, 3), J(4, 5)
assert cent(J23) == 7                                   # so(2) + so(3,1) on (0,1,4,5)
assert cent(J23 + 2*J45) == 3 and cent(J23 + J45) == 5  # torus + boost; u(2) + boost when |q| = 1
rng = np.random.default_rng(5)
for _ in range(20):
    y = rng.normal(size=6); y[0] = 0; y /= np.linalg.norm(y); s_ = rng.uniform(-1, 1); y[1:] *= np.cosh(s_); y[0] = np.sinh(s_)
    n2, r2, R2 = y[1]**2 - y[0]**2, y[2]**2 + y[3]**2, y[4]**2 + y[5]**2; assert abs(n2 + r2 + R2 - 1) < 1e-12
    c0, c1, c2, p, q = 1.3, 0.4, -0.7, 1, 2
    K, Phi = c0*J01 + c1*J23 + c2*J45, p*J23 + q*J45
    g = lambda A, B: (A@y)@eta@(B@y)
    assert abs(g(K, Phi) - (c1*p*r2 + c2*q*R2)) < 1e-12 and abs(g(Phi, Phi) - (p*p*r2 + q*q*R2)) < 1e-12
    assert abs(g(K, K) - (-c0**2*n2 + c1**2*r2 + c2**2*R2)) < 1e-12
    assert abs(g(c0*J01 + c1*J23, J23) - c1*g(J23, J23)) < 1e-12
def kerr_rank(M, a=0.3):
    Xi = 1 + a*a; P = []; rr = np.random.default_rng(7)
    while len(P) < 60:
        r, th = rr.uniform(0.2, 0.95), rr.uniform(0.2, 2.9)
        Dr = (r*r + a*a)*(1 - r*r) - 2*M*r; Dt = 1 + a*a*np.cos(th)**2; p2 = r*r + a*a*np.cos(th)**2; s2 = np.sin(th)**2
        if Dr <= 0.02: continue                       # the static region, between the horizons
        P.append([1, -(Dr - Dt*a*a*s2)/(p2*Xi**2), a*s2*(Dr - Dt*(r*r + a*a))/(p2*Xi**2),
                  s2*(Dt*(r*r + a*a)**2 - Dr*a*a*s2)/(p2*Xi**2)])
    sv = np.linalg.svd(np.array(P), compute_uv=False); return sv[-1]/sv[0]
k0, k1, k2 = kerr_rank(0.0), kerr_rank(0.05), kerr_rank(0.15)
assert k0 < 1e-12 and k1 > 1e-3 and k2 > 1e-2
print(f"(2) frame dragging: simple rotation -> omega constant; double rotation -> 1, g_tt, g_tphi, g_phiphi dependent;"
      f" Kerr--de Sitter smallest singular value {k0:.0e} at M=0, {k1:.1e} at M=0.05, {k2:.1e} at M=0.15   OK")

t, ph, r, z = sp.symbols('t phi rho z', positive=True); Om = sp.Function('Omega')(r, z); x = [t, ph, r, z]
g = sp.Matrix([[r*Om, -r, 0, 0], [-r, 0, 0, 0], [0, 0, r**sp.Rational(-1, 2), 0], [0, 0, 0, r**sp.Rational(-1, 2)]])
gi = g.inv()
Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d])) for d in range(4))/2
         for c in range(4)] for b in range(4)] for a in range(4)]
Ric = sp.Matrix(4, 4, lambda b, c: sp.simplify(sum(sp.diff(Gam[a][b][c], x[a]) - sp.diff(Gam[a][b][a], x[c])
      + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for d in range(4)) for a in range(4))))
lap = sp.diff(Om, r, 2) + sp.diff(Om, r)/r + sp.diff(Om, z, 2)
assert sp.simplify(Ric[0, 0] + sp.sqrt(r)*r*lap/2) == 0
assert all(sp.simplify(Ric[i, j]) == 0 for i in range(4) for j in range(4) if (i, j) != (0, 0))
assert g[1, 1] == 0 and sp.simplify(g[:2, :2].det() + r**2) == 0
print("(3) van Stockum: Ricci-flat iff Omega is axisymmetric harmonic; d/dphi null everywhere, orbits Lorentzian   OK")
