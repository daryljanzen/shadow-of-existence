"""P12 sec:strata -- THE LARGE-DISTANCE AREAL BEHAVIOUR OF KERR'S CUT FIXES THE MASS IN THE TWO-KILLING RULE, AND THE
TOMIMATSU--SATO delta = 2 MEMBER HAS A CUT BY THE SAME RULE.

The rule X4 = z + M y (receipt P12_the_weyl_invariants_kerrs_killing_tensor_uses_fix_the_zipoy_voorhees_cut) agrees with
Kerr's Killing-tensor value.  Claims:

  (1) Kerr alone does not fix the coefficient of y.  On Kerr the mass equals sqrt(sigma^2 + (J/M)^2), so the rule
      X4 = z + sqrt(sigma^2 + (J/M)^2) y is also Kerr's value; on Zipoy--Voorhees (J = 0) it is z + m y, the rod in place of
      the mass, which differs from z + M y for gamma != 1.
  (2) What fixes it is the cut's behaviour far from the member.  On Kerr's cut, X4 minus the areal radius times cos(theta)
      tends to zero at large distance.  For X4 = z + c y on any member of mass M the same difference tends to
      (M - c) cos(theta): computed at R = 1e4 on Kerr, on Tomimatsu--Sato delta = 2 and on Zipoy--Voorhees gamma = 2, it is
      O(1/R) for c = M and (M - c) cos(theta) otherwise.  So the behaviour Kerr's cut has requires c = M on every member.
  (3) The Tomimatsu--Sato delta = 2 metric functions used here, f = A/B and omega = 2 M q (1 - y^2) C / A with sigma = M p/2,
      satisfy both stationary axisymmetric vacuum equations, f lap f = |grad f|^2 - f^4 |grad omega|^2 / rho^2 and
      div(f^2 rho^-1 grad omega) = 0 in (rho, z), to finite-difference accuracy, and a perturbed A does not (control).
  (4) Its cut by the same rule, lapse orthogonal to the axial circles and axial radius matched, X4 = z + M y, exists on an
      open region, is Lorentzian, and has stabiliser exactly so(1,1) + so(2) (dimension 2) at p = 0.6 and 0.9; at q = 0
      (p = 1) the metric is Zipoy--Voorhees gamma = 2 and the cut is that member's.

COMPUTES: scope.  alpha = 1, kappa = 2, M = 0.1 for the cuts; x in [1.5, 12] x y in [-0.95, 0.95], 120 x 77 grid; 30
stabiliser points per p (finite differences h = 1e-5, rank threshold 1e-7).  Field equations at four (rho, z) points,
central differences h = 1e-4, M = 1; the control adds 0.5 (x^2 - 1)(1 - y^2) to A and must miss by a
thousand times the residual of the true metrics.  Asymptotics at R = 1e4, theta = 0.7, M = 1.
"""
import numpy as np

fails = []
def check(name, ok, detail=''):
    print(f"  {'OK  ' if ok else 'FAIL'} {name}{'   (' + detail + ')' if detail else ''}")
    if not ok: fails.append(name)

def TS(x, y, p, M=1.0, pert=0.0):
    q = np.sqrt(1 - p*p); X, Y = x*x - 1, 1 - y*y
    A = p**4*X**4 + q**4*Y**4 - 2*p*p*q*q*X*Y*(2*X**2 + 2*Y**2 + 3*X*Y) + pert*X*Y
    B = (p*p*(x**4 - 1) - q*q*(1 - y**4) + 2*p*x*X)**2 + 4*q*q*y*y*(p*x*X + (p*x + 1)*Y)**2
    C = -p**3*x*X*(2*(x**4 - 1) + (x*x + 3)*Y) - p*p*X*(4*x*x*X + (3*x*x + 1)*Y) + q*q*(p*x + 1)*Y**3
    return A/B, 2*M*q*Y*C/A
def kerr(x, y, p, M=1.0):
    q = np.sqrt(1 - p*p); A = p*p*(x*x - 1) - q*q*(1 - y*y); B = (p*x + 1)**2 + q*q*y*y
    return A/B, 2*M*q*(1 - y*y)*(-p*x - 1)/A
def prolate(rho, z, s):
    Rp, Rm = np.hypot(rho, z + s), np.hypot(rho, z - s)
    return (Rp + Rm)/(2*s), (Rp - Rm)/(2*s)

# (3) the vacuum equations
def vacuum_residual(fun, p, delta, M=1.0, **kw):
    s = M*p/delta
    fw = lambda r_, z_: fun(*prolate(r_, z_, s), p, M, **kw)
    F = lambda r_, z_: fw(r_, z_)[0]; W = lambda r_, z_: fw(r_, z_)[1]; h = 1e-4; worst = 0.0
    for rho, z in [(1.3, 0.4), (2.0, -0.7), (0.9, 1.5), (3.0, 0.2)]:
        f = F(rho, z)
        fr, fz = (F(rho + h, z) - F(rho - h, z))/(2*h), (F(rho, z + h) - F(rho, z - h))/(2*h)
        lap = (F(rho + h, z) - 2*f + F(rho - h, z))/h**2 + fr/rho + (F(rho, z + h) - 2*f + F(rho, z - h))/h**2
        wr, wz = (W(rho + h, z) - W(rho - h, z))/(2*h), (W(rho, z + h) - W(rho, z - h))/(2*h)
        fl_r = lambda a, b: F(a, b)**2/a*(W(a + h, b) - W(a - h, b))/(2*h)
        fl_z = lambda a, b: F(a, b)**2/a*(W(a, b + h) - W(a, b - h))/(2*h)
        e1 = f*lap - (fr**2 + fz**2) + f**4/rho**2*(wr**2 + wz**2)
        e2 = (fl_r(rho + h, z) - fl_r(rho - h, z))/(2*h) + (fl_z(rho, z + h) - fl_z(rho, z - h))/(2*h)
        worst = max(worst, abs(e1), abs(e2))
    return worst
rk, rt, rz, rc = vacuum_residual(kerr, .6, 1), vacuum_residual(TS, .6, 2), vacuum_residual(TS, 1.0, 2), \
    vacuum_residual(TS, .6, 2, pert=0.5)
check('(3) Kerr, Tomimatsu--Sato delta = 2 (p = 0.6) and its q = 0 member satisfy the vacuum equations; a perturbed A does not',
      max(rk, rt, rz) < 1e-6 and rc > 1e3*max(rk, rt, rz), f'residuals {rk:.0e}, {rt:.0e}, {rz:.0e}; perturbed {rc:.1e}')

# (1) the J-built coefficient is Kerr's value too
dev_k, dev_zv = 0.0, 0.0
for p in (0.3, 0.6, 0.9):
    q = np.sqrt(1 - p*p); s = p; c2 = np.hypot(s, q)                # M = 1, J/M = q on Kerr
    dev_k = max(dev_k, abs(c2 - 1.0))
dev_zv = abs(np.hypot(0.5, 0.0) - 1.0)                             # Zipoy--Voorhees gamma = 2: sigma = M/2, J = 0
check('(1) sqrt(sigma^2 + (J/M)^2) equals the mass on every Kerr member and is the rod, not the mass, on Zipoy--Voorhees',
      dev_k < 1e-15 and dev_zv > 0.4, f'Kerr deviation {dev_k:.0e}; ZV gamma = 2 gives {np.hypot(0.5, 0):.2f} M')

# (2) the large-distance areal behaviour
def areal_gap(fun, p, delta, c, R=1e4, th=0.7, M=1.0):
    s = M*p/delta; rho, z = R*np.sin(th), R*np.cos(th); x, y = prolate(rho, z, s)
    f, w = fun(x, y, p, M); gpp = rho*rho/f - f*w*w
    return np.sqrt(gpp)/np.sin(th)*np.cos(th) - (z + c*y)
ok = True; rep = []
for name, fun, p, d in (('Kerr', kerr, .6, 1), ('TS2', TS, .6, 2), ('ZV2', TS, 1.0, 2)):
    s, q = p/d, np.sqrt(1 - p*p)
    for c in (1.0, s, np.hypot(s, q)):
        g = areal_gap(fun, p, d, c); want = (1.0 - c)*np.cos(0.7)
        ok &= abs(g - want) < 1e-3
        rep.append(f'{name} c={c:.2f}: {g:+.4f}')
    ok &= abs(areal_gap(fun, p, d, 1.0)) < 1e-4
check('(2) at large distance X4 - (areal radius) cos(theta) -> (M - c) cos(theta) on Kerr, Tomimatsu--Sato and '
      'Zipoy--Voorhees; zero only for c = M', ok, '; '.join(rep))

# (4) the Tomimatsu--Sato cut
eta = np.diag([-1., 1, 1, 1, 1, 1])
def Kmat(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
GENS = [Kmat(A, B) for A in range(6) for B in range(A + 1, 6)]
KAP, Mm = 2.0, 0.1
def tsparts(x, y, p):
    s = Mm*p/2; f, w = TS(x, y, p, Mm); rho2 = s*s*(x*x - 1)*(1 - y*y); gpp = rho2/f - f*w*w
    N2 = rho2/gpp; X4 = s*x*y + Mm*y
    return N2, gpp, X4, 1 - N2/KAP**2 - gpp - X4**2
def Xts(u, p):
    t, x, y, P = u; N2, gpp, X4, X5s = tsparts(x, y, p)
    return np.array([np.sqrt(N2)/KAP*np.sinh(KAP*t), np.sqrt(N2)/KAP*np.cosh(KAP*t), np.sqrt(gpp)*np.cos(P),
                     np.sqrt(gpp)*np.sin(P), X4, np.sqrt(X5s)])
rng = np.random.default_rng(22)
for p in (0.6, 0.9):
    good = [(x, y) for x in np.linspace(1.5, 12, 120) for y in np.linspace(-0.95, 0.95, 77)
            if tsparts(x, y, p)[1] > 0 and tsparts(x, y, p)[0] > 0 and tsparts(x, y, p)[3] > 0.05]
    rows, sigs = [], set()
    for i in rng.integers(len(good), size=30):
        x, y = good[i]; u = np.array([rng.uniform(-.3, .3), x, y, rng.uniform(0, 6)])
        X = Xts(u, p); assert abs(X@eta@X - 1) < 1e-10; E = []
        for k in range(4):
            e = np.zeros(4); e[k] = 1e-5
            E.append((-Xts(u + 2*e, p) + 8*Xts(u + e, p) - 8*Xts(u - e, p) + Xts(u - 2*e, p))/12e-5)
        E = np.array(E); sigs.add(tuple(np.sign(np.linalg.eigvalsh(E@eta@E.T)).astype(int)))
        n = np.linalg.svd(np.vstack([eta@X] + [eta@e for e in E]))[2][-1]; rows.append([(K@X)@eta@n for K in GENS])
    sv = np.linalg.svd(np.array(rows), compute_uv=False); dim = 15 - int((sv > 1e-7*sv[0]).sum())
    check(f'(4) Tomimatsu--Sato delta = 2, p = {p}: cut on {len(good)} grid points, Lorentzian, stabiliser 2',
          len(good) > 1000 and sigs == {(-1, 1, 1, 1)} and dim == 2, f'stabiliser {dim}')
# q = 0 is Zipoy--Voorhees gamma = 2 (m = M/2): e^{2U} = ((x-1)/(x+1))^2
x, y = 3.3, 0.4
f0 = TS(x, y, 1.0, Mm)[0]
check('(4) at q = 0 the metric is Zipoy--Voorhees gamma = 2 and the rule gives that member\'s X4 = m(x + 2)y',
      abs(f0 - ((x - 1)/(x + 1))**2) < 1e-14 and abs(tsparts(x, y, 1.0)[2] - (Mm/2)*(x + 2)*y) < 1e-15)

print(f"\n  {'all checks hold' if not fails else 'FAILED: ' + '; '.join(fails)}")
raise SystemExit(1 if fails else 0)
