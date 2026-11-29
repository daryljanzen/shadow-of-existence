"""P12 sec:strata -- NEITHER THE FOUR-VOLUME NOR HARMONICITY FIXES THE FREE ANGLE: THE CUTS THE RULE FIXES ARE NOT
VOLUME-STATIONARY AMONG THE CUTS WITH THEIR KILLING DATA, AND NOT HARMONIC IN THE ANGLE.

(1) THE FOUR-VOLUME.

The cuts with the Kerr--de Sitter Killing data (lapse and axial radius matched, receipt
P12_the_kerr_de_sitter_stratum_has_a_cut_with_its_isotropy_and_no_cut_carries_its_frame_dragging) differ only in the
angle psi of (X4, X5); varying psi moves the cut by delta X = (delta psi) J45 X.  The first variation of the
four-volume under it is -int H eta(delta X, n) dV, so the cut is stationary among them exactly when the mean
curvature H vanishes wherever J45 X has a normal component.  On the cut the Killing tensor fixes (X4 = r cos theta),
both H and eta(J45 X, n) are nonzero at points across the static region, for two parameter sets.

(2) HARMONICITY.

A cut with the Killing data of a stationary axisymmetric member is a map from the member's orbit space into the
orbit space of dS_5 under the boost and the rotation, with coordinates the two Killing norms and the angle psi of
(X4, X5) on its circle of squared radius R^2.  The Killing data fix the first two; the component of the harmonic-map
equation along psi is div(w R^2 grad psi) = 0 on the member's orbit space, here tested with w = 1 (two-dimensional
harmonicity, which needs only the conformal structure) and with w = sqrt(-det of the Killing Gram matrix) (the weight
the stationary axisymmetric vacuum equations carry).  In isothermal coordinates x = int dr/sqrt(Delta_r),
y = int dtheta/sqrt(Delta_theta) the divergence is sqrt(Delta_r) d_r(w R^2 Delta_r d_r psi) + sqrt(Delta_theta)
d_theta(w R^2 Delta_theta d_theta psi), up to that positive factor per term.  On the Schwarzschild--de Sitter cut
(a = 0, fixed outright by the rule) and the Kerr--de Sitter cut (fixed by the Killing tensor), alpha = 1, M = 0.1,
it is nonzero for both weights.

COMPUTES: scope.
  * (1): alpha = ell = 1; (M, a) = (0.1, 0.1) and (0.15, 0.15); six points each (three radii between the horizons, two
    values of cos theta).  Second fundamental form by finite differences (h = 1e-4 first, 1e-3 second); the normal
    oriented by its X5 component; H step-insensitive at one point.
  * (2): a = 0 and 0.1; nine points per case (three radii between the horizons, theta = 0.7, 1.2, 2.2); nested central
    differences (inner 1e-4, outer 1e-3), step-insensitive at one point (inner 2e-5, outer 5e-4).
"""
import numpy as np, sympy as sp

rr, x, Ms, aa = sp.symbols('r x M a', positive=True)
S2 = 1 - x**2; Sig = rr**2 + aa**2*x**2; Xi = 1 + aa**2
Dr = (rr**2 + aa**2)*(1 - rr**2) - 2*Ms*rr; Dth = 1 + aa**2*x**2
gtt = -(Dr - Dth*aa**2*S2)/(Sig*Xi**2); gtp = aa*S2*(Dr - (rr**2 + aa**2)*Dth)/(Sig*Xi**2)
gpp = S2*((rr**2 + aa**2)**2*Dth - Dr*aa**2*S2)/(Sig*Xi**2)
q_ = sp.lambdify((rr, x, Ms, aa), sp.cancel(Xi**2*(-gtt + gtp**2/gpp)))
p_ = sp.lambdify((rr, x, Ms, aa), sp.cancel(gpp))
eta = np.diag([-1., 1, 1, 1, 1, 1]); J45 = np.zeros((6, 6)); J45[4, 5] = -1; J45[5, 4] = 1
def H_and_normal(M, a, u, h=1e-4, hh=1e-3):
    def X(v):
        t, R_, X_, P = v; qq, pp = q_(R_, X_, M, a), p_(R_, X_, M, a); x4 = R_*X_
        return np.array([np.sqrt(qq)*np.sinh(t), np.sqrt(qq)*np.cosh(t), np.sqrt(pp)*np.cos(P), np.sqrt(pp)*np.sin(P),
                         x4, np.sqrt(1 - qq - pp - x4*x4)])
    def d(i):
        e = np.zeros(4); e[i] = h; return (-X(u + 2*e) + 8*X(u + e) - 8*X(u - e) + X(u - 2*e))/(12*h)
    def d2(i, j):
        e = np.zeros(4); e[i] = hh; f = np.zeros(4); f[j] = hh
        if i == j: return (-X(u + 2*e) + 16*X(u + e) - 30*X(u) + 16*X(u - e) - X(u - 2*e))/(12*hh*hh)
        return (X(u + e + f) - X(u + e - f) - X(u - e + f) + X(u - e - f))/(4*hh*hh)
    xv = X(u); E = np.array([d(i) for i in range(4)]); g = E@eta@E.T
    assert abs(xv@eta@xv - 1) < 1e-12 and np.linalg.det(g) < 0
    n = np.linalg.svd(np.vstack([eta@xv] + [eta@e for e in E]))[2][-1]; n /= np.sqrt(n@eta@n); n = n if n[5] > 0 else -n
    K = np.array([[d2(i, j)@eta@n for j in range(4)] for i in range(4)])
    return np.trace(np.linalg.solve(g, K)), (J45@xv)@eta@n
for M, a in ((0.1, 0.1), (0.15, 0.15)):
    rts = sorted(z.real for z in np.roots([-1, 0, 1 - a*a, -2*M, a*a]) if abs(z.imag) < 1e-9 and z.real > 0)
    rb, rc = rts[-2], rts[-1]; Hs, Ns = [], []
    for R_ in np.linspace(rb + 0.08, rc - 0.08, 3):
        for X_ in (-0.6, 0.3):
            H, N = H_and_normal(M, a, np.array([0.1, R_, X_, 0.7])); Hs.append(H); Ns.append(N)
    assert min(abs(v) for v in Hs) > 0.5 and max(abs(v) for v in Ns) > 0.2
    assert max(abs(h*nv) for h, nv in zip(Hs, Ns)) > 0.5
    print(f"(M, a) = ({M}, {a}): H = {', '.join(f'{v:.2f}' for v in Hs)}; eta(J45 X, n) up to {max(abs(v) for v in Ns):.2f}:"
          " the volume's first variation is nonzero   OK")
st = [H_and_normal(0.1, 0.1, np.array([0.1, 0.5, 0.3, 0.7]), h, hh)[0] for h, hh in ((1e-4, 1e-3), (5e-5, 2e-3), (2e-4, 5e-4))]
assert max(st) - min(st) < 1e-3
print(f"H at one point for three step pairs: {', '.join(f'{v:.5f}' for v in st)}   OK")

# (2) harmonicity in the free angle

def parts(M, a, r, th):
    Xi = 1 + a*a; c, s = np.cos(th), np.sin(th)
    Dr = (r*r + a*a)*(1 - r*r) - 2*M*r; Dt = 1 + a*a*c*c; S = r*r + a*a*c*c
    gtt = -(Dr - Dt*a*a*s*s)/(S*Xi**2); gtp = a*s*s*(Dr - Dt*(r*r + a*a))/(S*Xi**2)
    gpp = s*s*(Dt*(r*r + a*a)**2 - Dr*a*a*s*s)/(S*Xi**2)
    q = Xi**2*(-gtt + gtp**2/gpp); R2 = 1 - q - gpp; x4 = r*c; x5 = np.sqrt(R2 - x4*x4)
    return np.arctan2(x5, x4), R2, np.sqrt(-(gtt*gpp - gtp**2)), Dr, Dt
def divergence(M, a, r, th, weighted, e=1e-4, E=1e-3):
    P = lambda rr, tt: parts(M, a, rr, tt)
    W = lambda rr, tt: P(rr, tt)[2] if weighted else 1.0
    fr = lambda rr, tt: W(rr, tt)*P(rr, tt)[1]*P(rr, tt)[3]*(P(rr + e, tt)[0] - P(rr - e, tt)[0])/(2*e)
    ft = lambda rr, tt: W(rr, tt)*P(rr, tt)[1]*P(rr, tt)[4]*(P(rr, tt + e)[0] - P(rr, tt - e)[0])/(2*e)
    return (fr(r + E, th) - fr(r - E, th))/(2*E) + (ft(r, th + E) - ft(r, th - E))/(2*E)
for a in (0.0, 0.1):
    M = 0.1
    rts = sorted(z.real for z in np.roots([-1, 0, 1 - a*a, -2*M, a*a]) if abs(z.imag) < 1e-9 and z.real > 0)
    rb, rc = rts[-2], rts[-1]
    for weighted in (False, True):
        v = [divergence(M, a, r, th, weighted) for r in np.linspace(rb + 0.1, rc - 0.1, 3) for th in (0.7, 1.2, 2.2)]
        big = max(abs(x) for x in v); assert big > 0.15
        v1 = divergence(M, a, rc - 0.1, 2.2, weighted); v2 = divergence(M, a, rc - 0.1, 2.2, weighted, 2e-5, 5e-4)
        assert abs(v1 - v2) < 1e-3*abs(v1)
        print(f"a = {a} ({'Schwarzschild--de Sitter' if a == 0 else 'Kerr--de Sitter'}), "
              f"{'weighted' if weighted else 'w = 1'}: div(w R^2 grad psi) up to {big:.3f}, step-insensitive   OK")
