"""P12 sec:strata -- A CORRECTION OUTSIDE THE TWO-KILLING RULE'S FORM KEEPS EVERYTHING ELSE: THE FORM IS THE PREMISE.

The rule X4 = (sigma x + c) y, with c fixed to the mass by Kerr's large-distance behaviour (receipt
P12_the_large_distance_areal_behaviour_fixes_the_mass_in_the_two_killing_rule_and_the_tomimatsu_sato_cut), is fixed
once its form is.  Claims, on Zipoy--Voorhees gamma = 2 (m = 0.1, M = 0.2):

  (1) The correction X4 = (sigma x + M + k/x) y with k = kappa0 (M^2 - sigma^2 - J^2/M^2)/M vanishes on every Kerr member
      (M^2 = sigma^2 + (J/M)^2 there) and is k = 1.5 m kappa0 here; kappa0 = +-1/3 gives k = +-0.05.
  (2) For k = 0 and k = +-0.05 the cut exists on an open region, is Lorentzian, and has stabiliser exactly 2.
  (3) It is regular on the axis: at z = 0.3, off the rod, the circumference of the axial circle over 2 pi times the
      proper distance to the axis is 1 to 2e-6 within rho = 1e-3, for every k.
  (4) It has Kerr's large-distance behaviour: X4 - (areal radius) cos(theta) is O(1/R) at R = 1e4 for every k.
  So existence, isotropy, axis regularity and the large-distance behaviour do not fix the form; within the form the
  large-distance behaviour leaves no freedom, and the form is the premise the rule rests on.

COMPUTES: scope.  alpha = 1, kappa = 2.  60 x 61 grid in (rho, z) in [0.02, 0.6] x [-0.6, 0.6], points within 0.03 of a
rod end excluded; 30 stabiliser points per k (finite differences h = 1e-6, rank threshold 1e-7); axis ratio from a
2001-point quadrature over rho in [0, 1e-3]; far behaviour at R = 1e4, theta = 0.7.
"""
import numpy as np
fails = []
def check(name, ok, detail=''):
    print(f"  {'OK  ' if ok else 'FAIL'} {name}{'   (' + detail + ')' if detail else ''}")
    if not ok: fails.append(name)
eta = np.diag([-1., 1, 1, 1, 1, 1])
def Kmat(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
GENS = [Kmat(A, B) for A in range(6) for B in range(A + 1, 6)]
KAP, m, g = 2.0, 0.1, 2.0; M = g*m
def prolate(rho, z, s):
    Rp, Rm = np.hypot(rho, z + s), np.hypot(rho, z - s); return (Rp + Rm)/(2*s), (Rp - Rm)/(2*s)
def emb(t, rho, z, P, k):
    x, y = prolate(rho, z, m)
    e2U = ((x - 1)/(x + 1))**g; gpp = rho*rho/e2U; X4 = (m*x + M + k/x)*y
    X5s = 1 - e2U/KAP**2 - gpp - X4**2
    return np.array([np.sqrt(e2U)/KAP*np.sinh(KAP*t), np.sqrt(e2U)/KAP*np.cosh(KAP*t), np.sqrt(gpp)*np.cos(P),
                     np.sqrt(gpp)*np.sin(P), X4, np.sqrt(max(X5s, 0.0))]), X5s

kerr_k = max(abs((Mk**2 - (Mk**2 - a*a) - (Mk*a)**2/Mk**2)/Mk) for Mk in (0.5, 1, 2) for a in (0.1, 0.3, 0.45))
kz = (M*M - m*m - 0)/M/3
check('(1) k = kappa0 (M^2 - sigma^2 - J^2/M^2)/M vanishes on Kerr and is 0.05 on Zipoy--Voorhees gamma = 2 at kappa0 = 1/3',
      kerr_k < 1e-15 and abs(kz - 0.05) < 1e-15, f'Kerr max {kerr_k:.0e}; ZV k = {kz:.3f}')
for k in (0.0, 0.05, -0.05):
    rng = np.random.default_rng(5); rows = []; sigs = set()
    pts = [(r, z) for r in np.linspace(0.02, 0.6, 60) for z in np.linspace(-0.6, 0.6, 61)
           if emb(0, r, z, 0, k)[1] > 0.05 and np.hypot(r, abs(z) - m) > 0.03]
    for i in rng.integers(len(pts), size=30):
        r, z = pts[i]; u = np.array([rng.uniform(-.3, .3), r, z, rng.uniform(0, 6)])
        f = lambda v: emb(*v, k)[0]; X = f(u); E = []
        for j in range(4):
            e = np.zeros(4); e[j] = 1e-6
            E.append((-f(u + 2*e) + 8*f(u + e) - 8*f(u - e) + f(u - 2*e))/12e-6)
        E = np.array(E); sigs.add(tuple(np.sign(np.linalg.eigvalsh(E@eta@E.T)).astype(int)))
        nn = np.linalg.svd(np.vstack([eta@X] + [eta@e for e in E]))[2][-1]; rows.append([(K@X)@eta@nn for K in GENS])
    sv = np.linalg.svd(np.array(rows), compute_uv=False); dim = 15 - int((sv > 1e-7*sv[0]).sum())
    check(f'(2) k = {k:+.2f}: cut on {len(pts)} grid points, Lorentzian, stabiliser 2',
          len(pts) > 1000 and sigs == {(-1, 1, 1, 1)} and dim == 2, f'stabiliser {dim}')
    rs = np.linspace(0, 1e-3, 2001); Xs = np.array([emb(0, r, 0.3, 0, k)[0] for r in rs])
    d = np.diff(Xs, axis=0); s = np.sqrt(np.maximum(np.einsum('ij,jk,ik->i', d, eta, d), 0)).sum()
    ratio = Xs[-1, 2]/s
    check(f'(3) k = {k:+.2f}: axial circumference / (2 pi distance to axis) -> 1', abs(ratio - 1) < 1e-5, f'{ratio:.7f}')
    R, th = 1e4, 0.7; rho, z = R*np.sin(th), R*np.cos(th); x, y = prolate(rho, z, m)
    gap = np.sqrt(rho*rho/((x - 1)/(x + 1))**g)/np.sin(th)*np.cos(th) - (m*x + M + k/x)*y
    check(f'(4) k = {k:+.2f}: X4 - (areal radius) cos(theta) at R = 1e4 is O(1/R)', abs(gap) < 1e-4, f'{gap:.1e}')
print(f"\n  {'all checks hold' if not fails else 'FAILED: ' + '; '.join(fails)}")
raise SystemExit(1 if fails else 0)
