"""P12 sec:strata -- THE WEYL INVARIANTS THAT KERR'S KILLING-TENSOR RULE USES FIX THE ZIPOY--VOORHEES CUT.

On the two-Killing strata the Killing data leave the angle psi of the (X4, X5) circle free (receipt
P12_in_the_two_killing_strata_the_killing_data_fix_no_cut).  For Kerr--de Sitter, Carter's Killing tensor fixes it:
X4 = r cos(theta) at every mass (receipt P12_the_killing_tensor_fixes_the_kerr_de_sitter_cut).  Zipoy--Voorhees has no
Killing tensor at gamma = 2.  Claims:

  (1) On Kerr (Lambda = 0), with Weyl's canonical coordinates rho = sqrt(Delta) sin(theta), z = (r - M) cos(theta), the
      rod of half-length sigma = sqrt(M^2 - a^2) on the axis, and the prolate coordinate y = (R+ - R-)/(2 sigma),
      R+- = sqrt(rho^2 + (z +- sigma)^2), the Killing-tensor value is X4 = r cos(theta) = z + M y: a function of the
      Komar mass, the rod and the Weyl coordinates, in which the angular momentum enters only through the rod.
  (2) Every Zipoy--Voorhees member with gamma >= 1 (Komar mass M = gamma m, rod half-length m) shares its mass, its rod
      and its Weyl coordinates with the Kerr member a = m sqrt(gamma^2 - 1).  So a rule on those invariants is fixed on
      it by Kerr's Killing tensor: at the same (rho, z), Kerr's r cos(theta), found by inverting Kerr's Weyl map, equals
      z + M y = m (x + gamma) y.
  (3) The cut with that X4 and the member's Killing norms exists for gamma = 2, 1, 1/2: X5^2 > 0 on an open region, the
      induced metric Lorentzian, stabiliser exactly so(1,1) + so(2) (dimension 2) for gamma != 1; at gamma = 1 it is the
      so(3)-fixed Schwarzschild cut, |X_{2,3,4}| = areal radius, stabiliser so(1,1) + so(3) (dimension 4).
  (4) As the mass goes to zero at fixed (rho, z), X4 -> z: the so(3)-equivariant cut of Minkowski space.
  (5) The other single-rod reading of Schwarzschild's r cos(theta), Erez--Rosen's z + m y (rod in place of mass), agrees
      at gamma = 1 and is not Kerr's value as written: on Kerr z + sigma y != r cos(theta) for a != 0.  A coefficient built
      from J that equals the mass on Kerr is the separate question of receipt
      P12_the_large_distance_areal_behaviour_fixes_the_mass_in_the_two_killing_rule_and_the_tomimatsu_sato_cut.
  (6) Kerr's own cut with X4 = r cos(theta) exists (Lambda = 0), stabiliser exactly 2.

COMPUTES: scope.  alpha = 1, kappa = 2.  (1) M = 1, a in {0.3, 0.6, 0.9}, 40 random (r, theta) outside the outer horizon
each.  (2) m = 0.1, gamma in {1.3, 2, 3}, 40 random (x, y); Kerr's (r, theta) by Newton on its Weyl map from the
member's (rho, z).  (3) m = 0.1, x in [1.5, 12] x y in [-0.95, 0.95], 120 x 77 grid; stabiliser from 30 points of the
region (finite differences h = 1e-5, rank threshold 1e-7).  (4) m -> 0 at nine (rho, z).  (6) M = 0.1, a = 0.06.
"""
import numpy as np

eta = np.diag([-1., 1, 1, 1, 1, 1])
def Kmat(A, B):
    K = np.zeros((6, 6))
    for i in range(6):
        for j in range(6): K[i, j] = (i == B)*eta[A, j] - (i == A)*eta[B, j]
    return K
GENS = [Kmat(A, B) for A in range(6) for B in range(A + 1, 6)]
KAP = 2.0
fails = []
def check(name, ok, detail=''):
    print(f"  {'OK  ' if ok else 'FAIL'} {name}{'   (' + detail + ')' if detail else ''}")
    if not ok: fails.append(name)

def prolate(rho, z, s):
    Rp, Rm = np.hypot(rho, z + s), np.hypot(rho, z - s)
    return (Rp + Rm)/(2*s), (Rp - Rm)/(2*s)

# (1) Kerr: Carter's r cos(theta) as a function of the Weyl invariants
rng = np.random.default_rng(12); worst = 0.0
for a in (0.3, 0.6, 0.9):
    M = 1.0; s = np.sqrt(M*M - a*a); rplus = M + s
    for _ in range(40):
        r, th = rng.uniform(rplus + 0.05, 8), rng.uniform(0.05, np.pi - 0.05)
        rho, z = np.sqrt(r*r - 2*M*r + a*a)*np.sin(th), (r - M)*np.cos(th)
        x, y = prolate(rho, z, s)
        worst = max(worst, abs(r*np.cos(th) - (z + M*y)), abs(x - (r - M)/s), abs(y - np.cos(th)))
check('(1) on Kerr, r cos(theta) = z + M y, with x = (r - M)/sigma and y = cos(theta) recovered from rho, z and the rod',
      worst < 1e-10, f'max deviation {worst:.1e}')

# (2) a Zipoy--Voorhees member with gamma >= 1 and the Kerr member with the same mass, rod and Weyl coordinates
def kerr_bl_from_weyl(rho, z, M, a):
    s = np.sqrt(M*M - a*a); x, y = prolate(rho, z, s)
    r, c = M + s*x, y                                         # starting point, then Newton on the Weyl map itself
    for _ in range(50):
        F = np.array([np.sqrt(r*r - 2*M*r + a*a)*np.sqrt(1 - c*c) - rho, (r - M)*c - z])
        J = np.array([[(r - M)/np.sqrt(r*r - 2*M*r + a*a)*np.sqrt(1 - c*c), -np.sqrt(r*r - 2*M*r + a*a)*c/np.sqrt(1 - c*c)],
                      [c, r - M]])
        d = np.linalg.solve(J, F); r, c = r - d[0], c - d[1]
        if np.abs(d).max() < 1e-15: break
    return r, c
m = 0.1; worst = 0.0
for g in (1.3, 2.0, 3.0):
    M, a = g*m, m*np.sqrt(g*g - 1)
    for _ in range(40):
        x, y = rng.uniform(1.2, 10), rng.uniform(-0.95, 0.95)
        rho, z = m*np.sqrt((x*x - 1)*(1 - y*y)), m*x*y
        r, c = kerr_bl_from_weyl(rho, z, M, a)
        worst = max(worst, abs(r*c - m*(x + g)*y))
check('(2) for gamma = 1.3, 2, 3 the Kerr member a = m sqrt(gamma^2 - 1) has the same mass and rod, and its Killing-tensor '
      'value at the member\'s (rho, z) is m (x + gamma) y', worst < 1e-10, f'max deviation {worst:.1e}')

# (3) the Zipoy--Voorhees cut with X4 = z + M y
def parts(x, y, g, m=0.1):
    e2U = ((x - 1)/(x + 1))**g; gpp = m*m*(x*x - 1)*(1 - y*y)/e2U; X4 = m*(x + g)*y
    return e2U, gpp, X4, 1 - e2U/KAP**2 - gpp - X4**2
def Xzv(u, g):
    t, x, y, P = u; e2U, gpp, X4, X5s = parts(x, y, g)
    return np.array([np.sqrt(e2U)/KAP*np.sinh(KAP*t), np.sqrt(e2U)/KAP*np.cosh(KAP*t), np.sqrt(gpp)*np.cos(P),
                     np.sqrt(gpp)*np.sin(P), X4, np.sqrt(X5s)])
def stabiliser(Xf, pts, rng):
    rows, sigs = [], set()
    for p in pts:
        u = np.array([rng.uniform(-.3, .3), p[0], p[1], rng.uniform(0, 6)])
        X = Xf(u); E = []
        for i in range(4):
            e = np.zeros(4); e[i] = 1e-5
            E.append((-Xf(u + 2*e) + 8*Xf(u + e) - 8*Xf(u - e) + Xf(u - 2*e))/12e-5)
        E = np.array(E); assert abs(X@eta@X - 1) < 1e-10
        sigs.add(tuple(np.sign(np.linalg.eigvalsh(E@eta@E.T)).astype(int)))
        n = np.linalg.svd(np.vstack([eta@X] + [eta@e for e in E]))[2][-1]
        rows.append([(K@X)@eta@n for K in GENS])
    sv = np.linalg.svd(np.array(rows), compute_uv=False)
    return 15 - int((sv > 1e-7*sv[0]).sum()), sigs
xs, ys = np.linspace(1.5, 12, 120), np.linspace(-0.95, 0.95, 77)
for g, want in ((2.0, 2), (0.5, 2), (1.0, 4)):
    good = [(x, y) for x in xs for y in ys if parts(x, y, g)[3] > 0.05]
    pts = [good[i] for i in rng.integers(len(good), size=30)]
    dim, sigs = stabiliser(lambda u: Xzv(u, g), pts, rng)
    psi = [np.arctan2(np.sqrt(parts(x, y, g)[3]), parts(x, y, g)[2]) for x, y in good[::50]]
    check(f'(3) gamma = {g}: X5^2 > 0 on {len(good)} of {len(xs)*len(ys)} grid points, induced metric Lorentzian, '
          f'stabiliser {want}' + (', psi not constant' if g != 1.0 else ''),
          len(good) > 1000 and sigs == {(-1, 1, 1, 1)} and dim == want and (g == 1.0 or np.ptp(psi) > 0.1),
          f'stabiliser {dim}, signatures {sigs}')
worst = max(abs(np.sqrt(parts(x, y, 1.0)[1] + parts(x, y, 1.0)[2]**2) - 0.1*(x + 1)) for x, y in [(2, .3), (5, -.7), (9, .1)])
check('(3) gamma = 1: |X_{2,3,4}| is the Schwarzschild areal radius m (x + 1), the so(3)-fixed cut', worst < 1e-14)

# (4) the massless limit at fixed (rho, z)
worst = 0.0
for rho in (0.3, 0.8, 1.5):
    for z in (-0.6, 0.2, 1.1):
        mm = 1e-7; s = mm; x, y = prolate(rho, z, s)
        worst = max(worst, abs((z + 2.0*mm*y) - z))
check('(4) as m -> 0 at fixed (rho, z), X4 = z + M y -> z, the so(3)-equivariant cut of Minkowski space', worst < 1e-6)

# (5) the rod coefficient is not Kerr's
dev = 0.0
for a in (0.3, 0.6):
    M = 1.0; s = np.sqrt(M*M - a*a)
    r, th = 3.0, 0.8
    rho, z = np.sqrt(r*r - 2*M*r + a*a)*np.sin(th), (r - M)*np.cos(th)
    x, y = prolate(rho, z, s); dev = max(dev, abs((z + s*y) - r*np.cos(th)))
check('(5) Erez--Rosen\'s reading z + m y agrees at gamma = 1 but on Kerr z + sigma y != r cos(theta) for a != 0',
      dev > 1e-2, f'deviation {dev:.3f}')

# (6) Kerr's own cut (Lambda = 0) with X4 = r cos(theta)
Mk, ak = 0.1, 0.06
def kerr_parts(r, c):
    s2 = 1 - c*c; S = r*r + ak*ak*c*c; D = r*r - 2*Mk*r + ak*ak
    gtt = -(1 - 2*Mk*r/S); gtp = -2*Mk*ak*r*s2/S; gpp = (r*r + ak*ak + 2*Mk*ak*ak*r*s2/S)*s2
    N2 = -gtt + gtp*gtp/gpp; X4 = r*c
    return N2, gpp, X4, 1 - N2/KAP**2 - gpp - X4**2
def Xk(u):
    t, r, c, P = u; N2, gpp, X4, X5s = kerr_parts(r, c)
    return np.array([np.sqrt(N2)/KAP*np.sinh(KAP*t), np.sqrt(N2)/KAP*np.cosh(KAP*t), np.sqrt(gpp)*np.cos(P),
                     np.sqrt(gpp)*np.sin(P), X4, np.sqrt(X5s)])
rpl = Mk + np.sqrt(Mk*Mk - ak*ak)
good = [(r, c) for r in np.linspace(rpl + 0.05, 1.0, 80) for c in np.linspace(-0.95, 0.95, 61) if kerr_parts(r, c)[3] > 0.05]
dim, sigs = stabiliser(Xk, [good[i] for i in rng.integers(len(good), size=30)], rng)
check('(6) Kerr\'s Killing-tensor cut (Lambda = 0) exists, Lorentzian, stabiliser 2', len(good) > 500 and dim == 2
      and sigs == {(-1, 1, 1, 1)}, f'stabiliser {dim}, {len(good)} grid points')

print(f"\n  {'all checks hold' if not fails else 'FAILED: ' + '; '.join(fails)}")
raise SystemExit(1 if fails else 0)
