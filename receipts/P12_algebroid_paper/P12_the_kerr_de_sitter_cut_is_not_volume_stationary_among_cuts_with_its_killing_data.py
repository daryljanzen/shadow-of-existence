"""P12 sec:strata -- THE KERR--DE SITTER CUT IS NOT VOLUME-STATIONARY AMONG THE CUTS WITH ITS KILLING DATA, SO THE
FOUR-VOLUME IS NOT THE DATUM THAT FIXES THE FREE ANGLE.

The cuts with the Kerr--de Sitter Killing data (lapse and axial radius matched, receipt
P12_the_kerr_de_sitter_stratum_has_a_cut_with_its_isotropy_and_no_cut_carries_its_frame_dragging) differ only in the
angle psi of (X4, X5); varying psi moves the cut by delta X = (delta psi) J45 X.  The first variation of the
four-volume under it is -int H eta(delta X, n) dV, so the cut is stationary among them exactly when the mean
curvature H vanishes wherever J45 X has a normal component.  On the cut the Killing tensor fixes (X4 = r cos theta),
both H and eta(J45 X, n) are nonzero at points across the static region, for two parameter sets.

COMPUTES: scope.
  * alpha = ell = 1; (M, a) = (0.1, 0.1) and (0.15, 0.15); six points each (three radii between the horizons, two
    values of cos theta).  Second fundamental form by finite differences (h = 1e-4 first, 1e-3 second); the normal
    oriented by its X5 component; H step-insensitive at one point.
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
