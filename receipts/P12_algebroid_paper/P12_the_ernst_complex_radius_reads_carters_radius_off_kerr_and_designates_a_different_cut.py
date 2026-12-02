"""P12 sec:strata -- THE ERNST COMPLEX RADIUS IS A SECOND READING OF CARTER'S RADIUS OFF KERR, AND IT DESIGNATES A
DIFFERENT ZIPOY--VOORHEES CUT FROM THE AFFINE FORM.

Every stationary axisymmetric vacuum member carries Ernst's potential E = f + i chi (f minus the norm of the timelike
Killing vector, chi the twist potential, E -> 1 at infinity).  Claims:

  (1) On Kerr, with Ernst's xi = p x + i q y and E = (xi - 1)/(xi + 1), Re E is Kerr's f = A/B, and the complex radius
      zeta = 2M/(1 - E) equals r + i a cos(theta): its real and imaginary parts are Carter's eigenvalues (M = 1, a = M q,
      r = M + sigma x).  On a static member zeta = 2M/(1 - e^{2U}) is the radius at which Schwarzschild of the same mass
      has the same lapse.  The Tomimatsu--Sato delta = 2 Ernst xi gives that member's f = A/B (check of the xi used).
  (2) The rule X4 = Re(zeta) y agrees with Kerr's cut and, at gamma = 1, with Schwarzschild's.  On Zipoy--Voorhees,
      Re(zeta) = 2 gamma m / (1 - ((x-1)/(x+1))^gamma) differs from the affine form's m (x + gamma) for every gamma != 1
      tested (0.5, 2, 3), and at large distance the difference is m (gamma^2 - 1)/(3x) + ..., nonzero for every
      gamma != 1; at gamma = 2 it is exactly m/x, so the Ernst rule is (sigma x + M + m/x) y.
  (3) Both rules have Kerr's large-distance behaviour on Zipoy--Voorhees gamma = 2 and Tomimatsu--Sato delta = 2 (the
      difference X4 - (areal radius) cos(theta) is O(1/R) at R = 1e4), and the Ernst rule gives a Lorentzian cut with
      stabiliser exactly 2 on both members.
  So the two readings of Carter's radius, affine in the rod's prolate coordinate and the real part of the Ernst complex
  radius, agree on Kerr and on Schwarzschild and designate different cuts on the other Zipoy--Voorhees members.

COMPUTES: scope.  (1) p = 0.6, 0.9 at two (x, y) each; TS at p = 0.6, 1.0.  (2) x = 1.5, 3, 10.  (3) alpha = 1,
kappa = 2, M = 0.1; 120 x 77 grid in (x, y), 30 stabiliser points (h = 1e-5, rank threshold 1e-7); far point R = 1e4,
theta = 0.7, M = 1.
"""
import numpy as np
fails = []
def check(name, ok, detail=''):
    print(f"  {'OK  ' if ok else 'FAIL'} {name}{'   (' + detail + ')' if detail else ''}")
    if not ok: fails.append(name)
def TS_fw(x, y, p, M=1.0):
    q = np.sqrt(1 - p*p); X, Y = x*x - 1, 1 - y*y
    A = p**4*X**4 + q**4*Y**4 - 2*p*p*q*q*X*Y*(2*X**2 + 2*Y**2 + 3*X*Y)
    B = (p*p*(x**4 - 1) - q*q*(1 - y**4) + 2*p*x*X)**2 + 4*q*q*y*y*(p*x*X + (p*x + 1)*Y)**2
    C = -p**3*x*X*(2*(x**4 - 1) + (x*x + 3)*Y) - p*p*X*(4*x*x*X + (3*x*x + 1)*Y) + q*q*(p*x + 1)*Y**3
    return A/B, 2*M*q*Y*C/A
def kerr_f(x, y, p):
    q = np.sqrt(1 - p*p); return (p*p*(x*x - 1) - q*q*(1 - y*y))/((p*x + 1)**2 + q*q*y*y)
def xi_TS(x, y, p):
    q = np.sqrt(1 - p*p)
    return (p*p*x**4 + q*q*y**4 - 1 - 2j*p*q*x*y*(x*x - y*y))/(2*p*x*(x*x - 1) - 2j*q*y*(1 - y*y))

worst = 0.0
for p in (0.6, 0.9):
    q = np.sqrt(1 - p*p)
    for x, y in [(1.7, .3), (4., -.6)]:
        xi = p*x + 1j*q*y; E = (xi - 1)/(xi + 1); z = 2/(1 - E)
        worst = max(worst, abs(E.real - kerr_f(x, y, p)), abs(z.real - (1 + p*x)), abs(abs(z.imag) - abs(q*y)))
for p in (0.6, 1.0):
    for x, y in [(1.7, .3), (4., -.6)]:
        xi = xi_TS(x, y, p); worst = max(worst, abs(((xi - 1)/(xi + 1)).real - TS_fw(x, y, p)[0]))
check('(1) on Kerr Re E = f and 2M/(1 - E) = r + i a cos(theta); the Tomimatsu--Sato Ernst xi gives its f', worst < 1e-12,
      f'max deviation {worst:.0e}')

xs = np.array([1.5, 3., 10.]); diffs = {}
for g in (0.5, 1.0, 2.0, 3.0):
    zeta = 2*g/(1 - ((xs - 1)/(xs + 1))**g); diffs[g] = zeta - (xs + g)
check('(2) on Zipoy--Voorhees Re(zeta) = m(x + gamma) only at gamma = 1; at gamma = 2 the difference is m/x',
      np.abs(diffs[1.0]).max() < 1e-13 and all(np.abs(diffs[g]).min() > 1e-2 for g in (0.5, 2.0, 3.0))
      and np.allclose(diffs[2.0], 1/xs, atol=1e-13), '; '.join(f'gamma {g}: {np.round(d, 4)}' for g, d in diffs.items()))

import sympy as sp
_u, _g = sp.symbols('u gamma', positive=True)
_lead = sp.simplify(sp.series(2*_g/(1 - ((1 - _u)/(1 + _u))**_g) - (1/_u + _g), _u, 0, 2).removeO())
check('(2) at large distance Re(zeta) - m(x + gamma) = m (gamma^2 - 1)/(3x) + ..., nonzero for every gamma != 1',
      sp.simplify(_lead - _u*(_g**2 - 1)/3) == 0, f'leading term {_lead} with u = 1/x, m = 1')

def prolate(rho, z, s):
    Rp, Rm = np.hypot(rho, z + s), np.hypot(rho, z - s); return (Rp + Rm)/(2*s), (Rp - Rm)/(2*s)
def zeta_of(member, x, y, M):
    if member == 'ZV2':
        return 2*M/(1 - ((x - 1)/(x + 1))**2)
    xi = xi_TS(x, y, 0.6); return (M*(xi + 1)).real
def far(member, rule, R=1e4, th=0.7, M=1.0):
    p = 1.0 if member == 'ZV2' else 0.6; s = M*p/2
    rho, z = R*np.sin(th), R*np.cos(th); x, y = prolate(rho, z, s)
    f, w = TS_fw(x, y, p, M); gpp = rho*rho/f - f*w*w
    X4 = (s*x + M)*y if rule == 'affine' else zeta_of(member, x, y, M)*y
    return np.sqrt(gpp)/np.sin(th)*np.cos(th) - X4
gaps = {(mb, ru): far(mb, ru) for mb in ('ZV2', 'TS2') for ru in ('affine', 'ernst')}
check('(3) both rules have Kerr\'s large-distance behaviour on Zipoy--Voorhees gamma = 2 and Tomimatsu--Sato delta = 2',
      max(abs(v) for v in gaps.values()) < 1e-4, '; '.join(f'{k}: {v:.1e}' for k, v in gaps.items()))

eta = np.diag([-1., 1, 1, 1, 1, 1])
def Kmat(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
GENS = [Kmat(A, B) for A in range(6) for B in range(A + 1, 6)]
KAP, Mm = 2.0, 0.1
def parts(member, x, y):
    p = 1.0 if member == 'ZV2' else 0.6; s = Mm*p/2; f, w = TS_fw(x, y, p, Mm)
    rho2 = s*s*(x*x - 1)*(1 - y*y); gpp = rho2/f - f*w*w; N2 = rho2/gpp
    X4 = zeta_of(member, x, y, Mm)*y
    return N2, gpp, X4, 1 - N2/KAP**2 - gpp - X4**2
def Xc(u, member):
    t, x, y, P = u; N2, gpp, X4, X5s = parts(member, x, y)
    return np.array([np.sqrt(N2)/KAP*np.sinh(KAP*t), np.sqrt(N2)/KAP*np.cosh(KAP*t), np.sqrt(gpp)*np.cos(P),
                     np.sqrt(gpp)*np.sin(P), X4, np.sqrt(X5s)])
rng = np.random.default_rng(9)
for member in ('ZV2', 'TS2'):
    good = [(x, y) for x in np.linspace(1.5, 12, 120) for y in np.linspace(-0.95, 0.95, 77)
            if parts(member, x, y)[1] > 0 and parts(member, x, y)[0] > 0 and parts(member, x, y)[3] > 0.05]
    rows, sigs = [], set()
    for i in rng.integers(len(good), size=30):
        x, y = good[i]; u = np.array([rng.uniform(-.3, .3), x, y, rng.uniform(0, 6)])
        X = Xc(u, member); assert abs(X@eta@X - 1) < 1e-10; E = []
        for k in range(4):
            e = np.zeros(4); e[k] = 1e-5
            E.append((-Xc(u + 2*e, member) + 8*Xc(u + e, member) - 8*Xc(u - e, member) + Xc(u - 2*e, member))/12e-5)
        E = np.array(E); sigs.add(tuple(np.sign(np.linalg.eigvalsh(E@eta@E.T)).astype(int)))
        n = np.linalg.svd(np.vstack([eta@X] + [eta@e for e in E]))[2][-1]; rows.append([(K@X)@eta@n for K in GENS])
    sv = np.linalg.svd(np.array(rows), compute_uv=False); dim = 15 - int((sv > 1e-7*sv[0]).sum())
    check(f'(3) the Ernst rule on {member}: cut on {len(good)} grid points, Lorentzian, stabiliser 2',
          len(good) > 1000 and sigs == {(-1, 1, 1, 1)} and dim == 2, f'stabiliser {dim}')
print(f"\n  {'all checks hold' if not fails else 'FAILED: ' + '; '.join(fails)}")
raise SystemExit(1 if fails else 0)
